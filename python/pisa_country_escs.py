"""ESCS quartile gaps, means and low-performer shares for test-set countries (stage4_plan 1.1).

Two steps, so cycles can be extracted in parallel:

  python python/pisa_country_escs.py extract 2003      (one or more cycles)
      student file -> data/raw/pisa/students/reduced/testset_<year>.parquet
      and per-cycle estimates -> reduced/testset_est_<year>.csv
  python python/pisa_country_escs.py combine
      validates against the IDE and writes
      data/extract/pisa_country_escs.csv
      data/extract/pisa_country_escs_validation.csv

Estimation is that of python/pisa_tur_escs.py (functions imported from there):
all plausible values (Rubin), 80 replicate weights, Fay k = 0.5, cycle ESCS,
within-country within-cycle weighted quartiles.
Below Level 2: mathematics < 420.07, reading < 407.47 (PISA cut scores).

pisa_country_escs.csv, column `source`, describes mean / pct_below2:
  "ide"       2003-2022, taken from pisa_ide_means.csv / pisa_ide_lowperf.csv
  "microdata" 2025, computed here (D20)
gap_q4q1 always comes from the microdata. 2003-2022 rows without an IDE value
keep mean / pct_below2 empty; the microdata values of every row are in the
validation file.
Country codes are PISA CNT codes; KSV -> XKX. Sub-national codes (Q..) are
never mapped to a country.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

from pisa_tur_escs import FAY, N_REP, stats_one, wquantiles
from pisa_tur_extract import (ESCS_MISSING, STU, TEXT_FILES, WEIGHT_MISSING, find_sav,
                              parse_data_list, to_float)

ROOT = Path(__file__).resolve().parents[1]
RED = STU / "reduced"
EXT = ROOT / "data" / "extract"
SPLIT = ROOT / "data" / "processed" / "country_split.csv"
OUT = EXT / "pisa_country_escs.csv"
OUT_VAL = EXT / "pisa_country_escs_validation.csv"

YEARS = [2003, 2006, 2009, 2012, 2015, 2018, 2022, 2025]
DOMAINS = {"math": ("mathematics", 420.07), "read": ("reading", 407.47)}
CNT_TO_ISO3 = {"KSV": "XKX"}


def test_codes() -> dict[str, str]:
    """PISA CNT code -> iso3 for the test set."""
    s = pd.read_csv(SPLIT)
    test = set(s.loc[s["split"] == "test", "country_id"])
    codes = {c: c for c in test}
    codes.update({k: v for k, v in CNT_TO_ISO3.items() if v in test})
    return codes


def names(n_pv: int, rep: str) -> dict[str, str]:
    """Source variable -> output column."""
    m = {"ESCS": "escs", "W_FSTUWT": "w_fstuwt"}
    m.update({f"{rep}{i}": f"w_rep{i}" for i in range(1, N_REP + 1)})
    m.update({f"PV{i}{d.upper()}": f"pv{i}{d}" for d in DOMAINS for i in range(1, n_pv + 1)})
    return m


def read_text(year: int, codes: dict[str, str]) -> pd.DataFrame:
    data_name, ctrl_name = TEXT_FILES[year]
    pos = parse_data_list(STU / ctrl_name)
    ren = names(5, "W_FSTR")
    lost = [v for v in ["CNT", *ren] if v not in pos]
    if lost:
        raise SystemExit(f"{year}: control file lacks {lost}")
    cs, ce, _ = pos["CNT"]
    spec = [pos[v] for v in ren]
    rows, cnts = [], []
    with open(STU / data_name, "r", encoding="latin-1", newline="") as fh:
        for line in fh:
            iso = codes.get(line[cs:ce])
            if iso is None:
                continue
            cnts.append(iso)
            rows.append([to_float(line[s:e], d) for s, e, d in spec])
    df = pd.DataFrame(np.array(rows), columns=list(ren.values()))
    df.loc[df["escs"].isin(ESCS_MISSING[year]), "escs"] = np.nan
    for c in df.columns.drop("escs"):
        df.loc[df[c].isin(WEIGHT_MISSING), c] = np.nan
    df.insert(0, "iso3", cnts)
    return df


def read_sav(year: int, codes: dict[str, str]) -> pd.DataFrame:
    import pyreadstat

    path = find_sav(year)
    ren = names(10, "W_FSTURWT")
    parts = []
    for chunk, _ in pyreadstat.read_file_in_chunks(pyreadstat.read_sav, str(path), chunksize=100000,
                                                   usecols=["CNT", *ren]):
        iso = chunk["CNT"].str.strip().map(codes)
        sub = chunk[iso.notna()].rename(columns=ren)
        parts.append(sub.drop(columns="CNT").assign(iso3=iso[iso.notna()]))
    return pd.concat(parts, ignore_index=True)


def rubin(full: np.ndarray, reps: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """full: M x k, reps: M x 80 x k -> point estimates and SEs (as in pisa_tur_escs)."""
    m = len(full)
    u = (FAY * ((reps - full[:, None, :]) ** 2).sum(1)).mean(0)
    return full.mean(0), np.sqrt(u + (1 + 1 / m) * full.var(0, ddof=1))


def estimate_country(d: pd.DataFrame, year: int, iso: str) -> list[dict]:
    W = d[["w_fstuwt", *[f"w_rep{i}" for i in range(1, N_REP + 1)]]].to_numpy(float)
    x = d["escs"].to_numpy(float)
    has = ~np.isnan(x)
    quart = np.zeros(len(x), dtype=int)
    if has.any():
        cuts = wquantiles(x[has], W[has, 0])
        quart[has] = 1 + np.searchsorted(cuts, x[has], side="left")
    ok = all((quart == q).any() for q in (1, 2, 3, 4))
    out = []
    for dom, (dname, cut) in DOMAINS.items():
        pvs = [c for c in d.columns if c.startswith("pv") and c.endswith(dom)]
        Y = d[pvs].to_numpy(float)
        if np.isnan(Y).all():      # domain not released for this country
            continue
        if np.isnan(Y).any() or np.isnan(W).any():
            raise SystemExit(f"{year} {iso} {dname}: partly missing plausible values or weights")
        sw = W.sum(0)
        res = []
        for j in range(len(pvs)):
            y = Y[:, j]
            mean = y @ W / sw
            low = 100 * ((y < cut).astype(float) @ W) / sw
            gap = stats_one(y, x, has, quart, W)[:, 5] if ok else np.full(len(sw), np.nan)
            res.append(np.column_stack([mean, low, gap]))
        a = np.stack(res)
        pt, se = rubin(a[:, 0, :], a[:, 1:, :])
        out.append({"iso3": iso, "cycle": year, "domain": dname,
                    "mean": pt[0], "mean_se": se[0], "pct_below2": pt[1], "pct_below2_se": se[1],
                    "gap_q4q1": pt[2], "gap_se": se[2], "n_students": len(d), "n_pv": len(pvs),
                    "escs_missing_pct": 100 * W[~has, 0].sum() / sw[0]})
    return out


def extract(year: int) -> None:
    codes = test_codes()
    df = read_text(year, codes) if year in TEXT_FILES else read_sav(year, codes)
    RED.mkdir(parents=True, exist_ok=True)
    df.to_parquet(RED / f"testset_{year}.parquet", index=False)
    rows = [r for iso, d in df.groupby("iso3") for r in estimate_country(d, year, iso)]
    pd.DataFrame(rows).to_csv(RED / f"testset_est_{year}.csv", index=False)
    print(f"{year}: {len(df)} students, {df.iso3.nunique()} test-set countries: "
          f"{' '.join(sorted(df.iso3.unique()))}")


def combine() -> None:
    key = ["iso3", "cycle", "domain"]
    mic = pd.concat([pd.read_csv(RED / f"testset_est_{y}.csv") for y in YEARS], ignore_index=True)
    test = set(test_codes().values())

    def ide(name: str) -> pd.DataFrame:
        d = pd.read_csv(EXT / name)
        return d[d["iso3"].isin(test) & (d["variant_2015"] == 0) & d["cycle"].ge(2003)
                 & d["domain"].isin([v[0] for v in DOMAINS.values()])]

    m = ide("pisa_ide_means.csv").dropna(subset=["mean"])
    m = m[key + ["mean", "se"]].rename(columns={"mean": "ide_mean", "se": "ide_mean_se"})
    lo = ide("pisa_ide_lowperf.csv").dropna(subset=["pct_below2"])
    lo = lo[key + ["pct_below2", "se"]].rename(columns={"pct_below2": "ide_pct_below2",
                                                       "se": "ide_pct_below2_se"})
    v = mic.merge(m, on=key, how="outer", validate="1:1").merge(lo, on=key, how="left", validate="1:1")
    v["mean_diff"] = v["mean"] - v["ide_mean"]
    v["mean_se_ratio"] = v["mean_se"] / v["ide_mean_se"]
    v["pct_below2_diff"] = v["pct_below2"] - v["ide_pct_below2"]
    v["status"] = np.select(
        [v["mean"].isna(), v["cycle"] == 2025, v["ide_mean"].isna(), v["mean_diff"].abs() <= 1],
        ["no microdata", "2025 (no IDE)", "no IDE value", "match"], "MISMATCH")
    v = v.sort_values(key)
    v.to_csv(OUT_VAL, index=False, float_format="%.4f")
    print(v.groupby(["cycle", "status"]).size().unstack(fill_value=0).to_string())
    if (v["status"] == "MISMATCH").any():
        print(v[v["status"] == "MISMATCH"].to_string())
        raise SystemExit("validation failed: pisa_country_escs.csv not written")

    new = v["cycle"] == 2025
    out = v[key].copy()
    out["mean"] = v["mean"].where(new, v["ide_mean"])
    out["mean_se"] = v["mean_se"].where(new, v["ide_mean_se"])
    out["pct_below2"] = v["pct_below2"].where(new, v["ide_pct_below2"])
    out["pct_below2_se"] = v["pct_below2_se"].where(new, v["ide_pct_below2_se"])
    out["gap_q4q1"], out["gap_se"] = v["gap_q4q1"], v["gap_se"]
    out["source"] = np.where(new, "microdata", np.where(v["ide_mean"].notna(), "ide", ""))
    out.to_csv(OUT, index=False, float_format="%.4f")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(out)} rows)")


if __name__ == "__main__":
    if sys.argv[1] == "combine":
        combine()
    else:
        for a in sys.argv[2:]:
            extract(int(a))

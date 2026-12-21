"""Türkiye ESCS quartile gaps and ESCS slopes from PISA student microdata.

Input : data/raw/pisa/students/reduced/tur_<year>.parquet (pisa_tur_extract.py)
        data/raw/pisa/students/escs_trend/escs_trend.csv   (OECD trend ESCS)
Output: data/extract/pisa_tur_escs.csv

Estimation
- Every statistic is computed once per plausible value (5 PVs to 2012, 10 from
  2015) with the final student weight and with each of the 80 replicate
  weights.
- Sampling variance (Fay BRR, k = 0.5): sum_r (theta_r - theta)^2 / (80 * 0.25),
  averaged over PVs.
- Imputation variance: between-PV variance B; total = U + (1 + 1/M) * B
  (Rubin's rules). Point estimate = mean over PVs.
- ESCS quartiles: weighted quartile cut points of ESCS among Türkiye students
  of that cycle with non-missing ESCS, computed with the final student weight
  and held fixed across replicates and PVs. Q1 = lowest.
- Q4 - Q1 gap is computed within each PV x replicate, so its SE is direct.
- ESCS slope: weighted OLS of PV on ESCS (students with ESCS); R^2 is averaged
  over PVs (no SE).
- Quartile shares (q*_pct) and escs_missing_pct are weighted percentages.
- escs_version "cycle": the ESCS released with that cycle's file.
  escs_version "trend": OECD escs_trend (2022 scale) for 2012/2015/2018,
  joined on cnt + schoolid + studentid; for 2022 the cycle ESCS is already the
  trend scale, so the trend row equals the cycle row. Cycles without a trend
  ESCS (2003-2009, and 2025 unless documented on the 2022 scale) get trend rows
  with empty statistics. All statistics, quartiles included, are recomputed
  with the trend variable.
- Long format: each cycle x domain x escs_version has two rows, stat_group
  "gap" (quartile means/SEs, Q4-Q1 gap, quartile shares) and "slope"
  (escs_slope, its SE, R^2); columns of the other group are empty.
- primary = 1 for gap rows of the cycle ESCS and slope rows of the trend ESCS;
  all other rows are sensitivity estimates (primary = 0).

Usage: python python/pisa_tur_escs.py [years...]
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RED = ROOT / "data" / "raw" / "pisa" / "students" / "reduced"
TREND = ROOT / "data" / "raw" / "pisa" / "students" / "escs_trend" / "escs_trend.csv"
OUT = ROOT / "data" / "extract" / "pisa_tur_escs.csv"

YEARS = [2003, 2006, 2009, 2012, 2015, 2018, 2022, 2025]
TREND_CYCLE = {2012: "5", 2015: "6", 2018: "7"}
DOMAINS = {"math": "mathematics", "read": "reading", "scie": "science"}
N_REP = 80
FAY = 1.0 / (N_REP * (1 - 0.5) ** 2)

ID_COLS = ["cycle", "domain", "escs_version", "stat_group", "primary"]
COMMON = ["n_students", "n_pv", "n_escs", "mean", "mean_se", "escs_missing_pct"]
GAP = ["q1_mean", "q1_se", "q2_mean", "q2_se", "q3_mean", "q3_se",
       "q4_mean", "q4_se", "gap_q4q1", "gap_se", "q1_pct", "q2_pct", "q3_pct", "q4_pct"]
SLOPE = ["escs_slope", "escs_slope_se", "r2"]
COLS = ID_COLS + COMMON + GAP + SLOPE
# primary = 1: quartile/gap statistics from the cycle ESCS, slope/R^2 from the
# trend ESCS; the other version is a sensitivity estimate (primary = 0).
PRIMARY = {("gap", "cycle"): 1, ("slope", "trend"): 1}


def split_long(r: dict) -> list[dict]:
    """One wide estimate row -> a 'gap' row and a 'slope' row."""
    out = []
    for grp, keep in (("gap", GAP), ("slope", SLOPE)):
        row = {k: r.get(k) for k in ID_COLS[:3] + COMMON + keep}
        row["stat_group"] = grp
        row["primary"] = PRIMARY.get((grp, r["escs_version"]), 0)
        out.append(row)
    return out


def id_key(s: pd.Series) -> pd.Series:
    """Numeric part of a school/student id (country prefix removed if present)."""
    return pd.to_numeric(s, errors="raise").astype("int64")


def add_trend(df: pd.DataFrame, year: int) -> pd.DataFrame:
    t = pd.read_csv(TREND, dtype=str, usecols=["cycle", "cnt", "schoolid", "studentid", "escs_trend"])
    t = t[(t["cycle"] == TREND_CYCLE[year]) & (t["cnt"] == "TUR")]
    t = t.assign(_s=id_key(t["schoolid"]), _i=id_key(t["studentid"]),
                 escs_trend=pd.to_numeric(t["escs_trend"]))[["_s", "_i", "escs_trend"]]
    s, i = id_key(df["schoolid"]), id_key(df["studentid"])
    # 2015+ ids carry a 3-digit country prefix (e.g. 79200001); trend file does not.
    if year >= 2015:
        s, i = s % 100000, i % 100000
    out = df.assign(_s=s.values, _i=i.values).merge(
        t, on=["_s", "_i"], how="left", validate="1:1", indicator=True)
    n_match = int((out["_merge"] == "both").sum())
    print(f"   {year} trend join: {len(t)} TUR trend rows, {len(df)} students, "
          f"{n_match} matched; escs_trend non-missing {out['escs_trend'].notna().sum()}, "
          f"cycle escs non-missing {df['escs'].notna().sum()}")
    if n_match != len(df) or len(t) != len(df):
        raise SystemExit(f"{year}: trend join incomplete")
    return out.drop(columns=["_s", "_i", "_merge"])


def wquantiles(x: np.ndarray, w: np.ndarray, qs=(0.25, 0.5, 0.75)) -> np.ndarray:
    o = np.argsort(x, kind="mergesort")
    x, w = x[o], w[o]
    cw = np.cumsum(w) / w.sum()
    return np.array([x[np.searchsorted(cw, q, side="left")] for q in qs])


def stats_one(y: np.ndarray, x: np.ndarray, has: np.ndarray, quart: np.ndarray,
              W: np.ndarray) -> np.ndarray:
    """Return array [n_weights, 8]: mean, q1..q4 means, gap, slope, r2 for each weight column."""
    sw = W.sum(0)
    mean = (W * y[:, None]).sum(0) / sw
    qm = []
    for q in range(1, 5):
        m = quart == q
        Wq = W[m]
        qm.append((Wq * y[m, None]).sum(0) / Wq.sum(0))
    gap = qm[3] - qm[0]
    Wh, yh, xh = W[has], y[has], x[has]
    s = Wh.sum(0)
    mx = (Wh * xh[:, None]).sum(0) / s
    my = (Wh * yh[:, None]).sum(0) / s
    dx = xh[:, None] - mx
    dy = yh[:, None] - my
    sxx = (Wh * dx * dx).sum(0)
    sxy = (Wh * dx * dy).sum(0)
    syy = (Wh * dy * dy).sum(0)
    slope = sxy / sxx
    r2 = sxy * sxy / (sxx * syy)
    return np.column_stack([mean, *qm, gap, slope, r2])


def estimate(df: pd.DataFrame, year: int, escs_col: str, version: str) -> list[dict]:
    rep_cols = [f"w_rep{i}" for i in range(1, N_REP + 1)]
    W = df[["w_fstuwt", *rep_cols]].to_numpy(float)
    x = df[escs_col].to_numpy(float)
    has = ~np.isnan(x)
    w0 = W[:, 0]
    cuts = wquantiles(x[has], w0[has])
    quart = np.zeros(len(x), dtype=int)
    quart[has] = 1 + np.searchsorted(cuts, x[has], side="left")  # x<=c1 ->1 ... x>c3 ->4
    tot = w0.sum()
    miss_pct = 100 * w0[~has].sum() / tot
    q_pct = [100 * w0[quart == q].sum() / w0[has].sum() for q in range(1, 5)]

    rows = []
    for d, dname in DOMAINS.items():
        pvs = sorted([c for c in df.columns if c.startswith("pv") and c.endswith(d)],
                     key=lambda c: int(c[2:-len(d)]))
        M = len(pvs)
        ests = np.stack([stats_one(df[p].to_numpy(float), x, has, quart, W) for p in pvs])
        full = ests[:, 0, :]                 # M x 8
        reps = ests[:, 1:, :]                # M x 80 x 8
        point = full.mean(0)
        U = (FAY * ((reps - full[:, None, :]) ** 2).sum(1)).mean(0)
        B = full.var(0, ddof=1)
        se = np.sqrt(U + (1 + 1 / M) * B)
        rows.append({
            "cycle": year, "domain": dname, "n_students": len(df),
            "mean": point[0], "mean_se": se[0],
            "q1_mean": point[1], "q1_se": se[1], "q2_mean": point[2], "q2_se": se[2],
            "q3_mean": point[3], "q3_se": se[3], "q4_mean": point[4], "q4_se": se[4],
            "gap_q4q1": point[5], "gap_se": se[5],
            "escs_slope": point[6], "escs_slope_se": se[6], "r2": point[7],
            "escs_missing_pct": miss_pct, "escs_version": version,
            "q1_pct": q_pct[0], "q2_pct": q_pct[1], "q3_pct": q_pct[2], "q4_pct": q_pct[3],
            "n_pv": M, "n_escs": int(has.sum()),
        })
    return rows


def main(years: list[int]) -> None:
    rows = []
    no_trend = []
    for y in years:
        p = RED / f"tur_{y}.parquet"
        if not p.exists():
            print(f"{y}: no reduced file, skipped")
            continue
        df = pd.read_parquet(p)
        rows += estimate(df, y, "escs", "cycle")
        if y in TREND_CYCLE:
            df = add_trend(df, y)
            rows += estimate(df, y, "escs_trend", "trend")
        elif y == 2022:
            rows += estimate(df, y, "escs", "trend")
        else:
            no_trend.append(y)
            rows += [{"cycle": y, "domain": d, "escs_version": "trend"} for d in DOMAINS.values()]
    rows = [lr for r in rows for lr in split_long(r)]
    print(f"cycles without trend ESCS (empty trend rows): {no_trend}")
    out = pd.DataFrame(rows, columns=COLS)
    out = out.sort_values(["stat_group", "escs_version", "domain", "cycle"], kind="stable")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, float_format="%.4f")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(out)} rows)")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or YEARS)

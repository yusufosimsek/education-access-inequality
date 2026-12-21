"""Extract Türkiye (CNT == "TUR") student records from PISA student files.

2003-2012: fixed-width text files. Column positions are read from the SPSS
DATA LIST control file; the text file is streamed line by line and only TUR
lines are parsed, so the full file is never loaded into memory.
2015-2025: SPSS .sav files, read with pyreadstat in row chunks.

Output: data/raw/pisa/students/reduced/tur_<year>.parquet with columns
cycle, cnt, schoolid, studentid, oecd, escs, w_fstuwt, w_rep1..w_rep80,
pv{1..K}math, pv{1..K}read, pv{1..K}scie.

Usage:
  python python/pisa_tur_extract.py 2003 2006 2009 2012
  python python/pisa_tur_extract.py 2015 2018 2022 2025
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STU = ROOT / "data" / "raw" / "pisa" / "students"
OUT = STU / "reduced"

TEXT_FILES = {
    2003: ("INT_stui_2003_v2.txt", "PISA2003_SPSS_student.txt"),
    2006: ("INT_Stu06_Dec07.txt", "PISA2006_SPSS_student.txt"),
    2009: ("INT_STQ09_DEC11.txt", "PISA2009_SPSS_student.txt"),
    2012: ("INT_STU12_DEC03.txt",
           "SPSS syntax to read in student questionnaire data file.txt"),
}

# ESCS missing codes declared in each control file's MISSING VALUES block.
ESCS_MISSING = {
    2003: {999.0},
    2006: {997.0, 999.0},
    2009: {9997.0, 9998.0, 9999.0},
    2012: {9997.0, 9998.0, 9999.0},
}
WEIGHT_MISSING = {9997.0}  # 2003 control file declares 9997 for PVs/weights

DL_RE = re.compile(r"^\s*/?\s*([A-Za-z_][A-Za-z0-9_]*)\s+(\d+)\s*-\s*(\d+)\s*(\(([^)]*)\))?")
DOMAINS = ("math", "read", "scie")


def parse_data_list(ctrl: Path) -> dict[str, tuple[int, int, int]]:
    """Return {VARNAME_UPPER: (start0, end0_exclusive, implied_decimals)}."""
    pos: dict[str, tuple[int, int, int]] = {}
    in_block = False
    for line in ctrl.read_text(encoding="latin-1").splitlines():
        if re.match(r"^\s*DATA LIST", line, re.I):
            in_block = True
            continue
        if not in_block:
            continue
        m = DL_RE.match(line)
        if m:
            name, s, e, fmt = m.group(1).upper(), int(m.group(2)), int(m.group(3)), m.group(5)
            dec = 0
            if fmt:
                dm = re.search(r",\s*(\d+)", fmt)
                if dm:
                    dec = int(dm.group(1))
            pos[name] = (s - 1, e, dec)
            if line.rstrip().endswith("."):
                break
        elif pos and line.strip().startswith("."):
            break
        elif pos and re.match(r"^\s*(EXECUTE|VARIABLE|FORMATS|\*)", line, re.I):
            break
    return pos


def to_float(raw: str, dec: int) -> float:
    s = raw.strip()
    if not s:
        return np.nan
    if "." not in s and dec:
        return float(s) / (10 ** dec)
    return float(s)


def extract_text(year: int) -> pd.DataFrame:
    data_name, ctrl_name = TEXT_FILES[year]
    pos = parse_data_list(STU / ctrl_name)
    n_pv = 5
    stid = "STIDSTD"
    rep = [f"W_FSTR{i}" for i in range(1, 81)]
    pvs = [f"PV{i}{d.upper()}" for d in DOMAINS for i in range(1, n_pv + 1)]
    needed = ["CNT", "SCHOOLID", stid, "OECD", "ESCS", "W_FSTUWT", *rep, *pvs]
    missing = [v for v in needed if v not in pos]
    if missing:
        raise SystemExit(f"{year}: control file lacks {missing}")
    cs, ce, _ = pos["CNT"]
    rows = []
    with open(STU / data_name, "r", encoding="latin-1", newline="") as fh:
        for line in fh:
            if line[cs:ce] != "TUR":
                continue
            rec = {
                "cnt": "TUR",
                "schoolid": line[slice(*pos["SCHOOLID"][:2])].strip(),
                "studentid": line[slice(*pos[stid][:2])].strip(),
            }
            for v in ["OECD", "ESCS", "W_FSTUWT", *rep, *pvs]:
                s, e, d = pos[v]
                rec[v] = to_float(line[s:e], d)
            rows.append(rec)
    df = pd.DataFrame(rows)
    df = df.rename(columns={"OECD": "oecd", "ESCS": "escs", "W_FSTUWT": "w_fstuwt",
                            **{f"W_FSTR{i}": f"w_rep{i}" for i in range(1, 81)},
                            **{p: p.lower() for p in pvs}})
    df.loc[df["escs"].isin(ESCS_MISSING[year]), "escs"] = np.nan
    wcols = ["w_fstuwt", *[f"w_rep{i}" for i in range(1, 81)], *[p.lower() for p in pvs]]
    for c in wcols:
        df.loc[df[c].isin(WEIGHT_MISSING), c] = np.nan
    df.insert(0, "cycle", year)
    return df


# --- .sav cycles (2015+) ------------------------------------------------------

def find_sav(year: int) -> Path:
    pats = {2015: "*CMB_STU_QQQ*.sav", 2018: "*STU_QQQ*.sav",
            2022: "*STU_QQQ*.sav", 2025: "*STU*.sav"}
    hits = sorted(STU.rglob(pats[year]))
    hits = [h for h in hits if "reduced" not in h.parts]
    if year == 2022:
        hits = [h for h in hits if "2022" in h.name or "CY08" in h.name.upper()]
    if year == 2018:
        hits = [h for h in hits if "CY07" in h.name.upper()]
    if year == 2015:
        hits = [h for h in hits if "CY6" in h.name.upper()]
    if year == 2025:
        hits = [h for h in hits if "CY09" in h.name.upper()]
    if len(hits) != 1:
        raise SystemExit(f"{year}: expected one .sav, found {[str(h) for h in hits]}")
    return hits[0]


def extract_sav(year: int) -> tuple[pd.DataFrame, dict]:
    import pyreadstat

    path = find_sav(year)
    _, meta = pyreadstat.read_sav(str(path), metadataonly=True)
    cols = {c.upper(): c for c in meta.column_names}
    labels = dict(zip(meta.column_names, meta.column_labels))

    def pick(*cands):
        for c in cands:
            if c.upper() in cols:
                return cols[c.upper()]
        return None

    cnt = pick("CNT")
    sch = pick("CNTSCHID", "SCHOOLID")
    stu = pick("CNTSTUID", "STIDSTD")
    oecd = pick("OECD")
    escs = pick("ESCS")
    wt = pick("W_FSTUWT")
    reps = [pick(f"W_FSTURWT{i}", f"W_FSTR{i}") for i in range(1, 81)]
    pv_map = {}
    for d in DOMAINS:
        for i in range(1, 11):
            pv_map[f"pv{i}{d}"] = pick(f"PV{i}{d.upper()}")
    chosen = {"cnt": cnt, "schoolid": sch, "studentid": stu, "oecd": oecd,
              "escs": escs, "w_fstuwt": wt,
              **{f"w_rep{i}": r for i, r in enumerate(reps, 1)}, **pv_map}
    absent = [k for k, v in chosen.items() if v is None]
    if absent:
        raise SystemExit(f"{year}: cannot find {absent} in {path.name}")

    parts = []
    usecols = list(dict.fromkeys(chosen.values()))
    reader = pyreadstat.read_file_in_chunks(pyreadstat.read_sav, str(path),
                                            chunksize=50000, usecols=usecols)
    for chunk, _ in reader:
        sub = chunk[chunk[cnt].astype(str).str.strip() == "TUR"]
        if len(sub):
            parts.append(sub)
    df = pd.concat(parts, ignore_index=True)
    df = df.rename(columns={v: k for k, v in chosen.items()})
    df["cnt"] = df["cnt"].astype(str).str.strip()
    for c in ("schoolid", "studentid"):
        df[c] = df[c].map(lambda x: str(int(x)) if isinstance(x, float) and not np.isnan(x) else str(x).strip())
    df.insert(0, "cycle", year)
    info = {k: (v, labels.get(v)) for k, v in chosen.items()
            if not k.startswith("w_rep") or k in ("w_rep1", "w_rep80")}
    info["_file"] = path.name
    return df, info


def main(years: list[int]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for y in years:
        if y in TEXT_FILES:
            df = extract_text(y)
            info = None
        else:
            df, info = extract_sav(y)
        df.to_parquet(OUT / f"tur_{y}.parquet", index=False)
        print(f"{y}: {len(df)} TUR students, {df['schoolid'].nunique()} schools, "
              f"escs missing {df['escs'].isna().sum()}, "
              f"pv1math mean(unw) {df['pv1math'].mean():.1f}")
        if info:
            for k, v in info.items():
                print(f"   {k}: {v}")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])

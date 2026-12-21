"""Convert PISA International Data Explorer (IDE) Excel exports into long-format CSV.

IDE export layout (one sheet per domain):
  row 9   title, e.g. "Averages for age 15 years PISA mathematics scale: ..."  -> domain
  row 11  column-group labels (e.g. "All students", proficiency levels, ESCS quartiles); blank cells
          continue the label to their left
  row 12  column labels: "Year/Study" (B), "Jurisdiction" (C), then value / "Standard Error" pairs
  row 13+ data: year in B only on the first row of each year block, jurisdiction in C
  bottom  footnotes (‡ / — / † legend, NOTE, SOURCE) -> dropped

Cell markers: "—" not available, "†" not applicable, "‡" reporting standards not met,
"#" rounds to zero. The numeric part is kept (NaN if none; 0 for "#") and the marker is written to a
flag column; "‡" rows are kept.

Domain: proficiency-level reports ("... by PISA Reading Proficiency Levels [BMREAD] ...") take the
domain from the levels variable, not from the "PISA mathematics scale" dependent variable.

usage:
  python python/parse_pisa_ide.py <input.xls> [<input2.xls> ...] <output.csv> [--report A|B]
                                  [--lowperf <lowperf.csv>]
      --report A : means; columns iso3, jurisdiction, cycle, domain, mean, se, flag,
                   variant_2015, is_subnational
      --report B : proficiency levels; columns iso3, jurisdiction, cycle, domain, level, pct, se, flag,
                   variant_2015, is_subnational
      --lowperf  : (report B) share below Level 2 per jurisdiction x cycle x domain
      (default)  : generic long format with a `group` column for multi-column reports
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import xlrd

TITLE_ROW, GROUP_ROW, LABEL_ROW = 8, 10, 11          # 0-based: Excel rows 9, 11, 12
YEAR_COL, JUR_COL = 1, 2                             # Excel columns B, C
MARKERS = ("—", "†", "‡", "#")
DROP_JURISDICTIONS = {"Selected countries and jurisdictions"}
DOMAIN_RE = re.compile(r"PISA\s+(\w+)\s+scale", re.I)
LEVELS_DOMAIN_RE = re.compile(r"by PISA\s+(\w+)\s+Proficiency Levels", re.I)
BELOW2_RE = re.compile(r"^(Below Level|Level 1)", re.I)

ROOT = Path(__file__).resolve().parents[1]
COUNTRY_META = ROOT / "data" / "extract" / "country_meta.csv"

# IDE name -> ISO3 where the panel (World Bank) name differs.
NAME_TO_ISO3 = {
    "Türkiye": "TUR", "Korea": "KOR", "Russia": "RUS", "Czech Republic": "CZE", "Slovak Republic": "SVK",
    "Hong Kong (China)": "HKG", "Macao (China)": "MAC", "Kosovo": "XKX", "Palestinian Authority": "PSE",
    "Moldova": "MDA", "North Macedonia": "MKD", "Viet Nam": "VNM", "Brunei Darussalam": "BRN",
    "United States": "USA", "United Kingdom": "GBR", "International Average (OECD)": "OECD_AVG",
}
# Jurisdictions that are not whole countries and have no panel code: iso3 empty, is_subnational = 1.
# Chinese provinces are deliberately NOT mapped to CHN.
SUBNATIONAL = {"B-S-J-G (China)", "B-S-J-Z (China)", "Baku (Azerbaijan)", "Ukraine (18 of 27 Regions)",
               "Chinese Taipei"}
VARIANT_2015 = re.compile(r"^(.*) \(2015\)$")    # "Albania (2015)" etc.


def split_cell(x):
    """Return (number or NaN, marker or '')."""
    if isinstance(x, (int, float)) and x != "":
        return float(x), ""
    s = str(x).strip()
    if s == "":
        return np.nan, ""
    flag = "".join(m for m in MARKERS if m in s)
    num = re.sub("[" + "".join(MARKERS) + r"\s]", "", s)
    try:
        val = float(num) if num else np.nan
    except ValueError:
        val = np.nan
    if "#" in flag and np.isnan(val):
        val = 0.0                                     # "#" = rounds to zero
    return val, flag


def parse_sheet(sh):
    title = str(sh.cell_value(TITLE_ROW, 1))
    m = LEVELS_DOMAIN_RE.search(title) or DOMAIN_RE.search(title)
    domain = m.group(1).lower() if m else title
    groups = sh.row_values(GROUP_ROW)
    labels = sh.row_values(LABEL_ROW)
    # forward-fill group labels across columns
    cur, gfill = "", []
    for g in groups:
        cur = str(g).strip() or cur
        gfill.append(cur)
    # value / SE column pairs
    pairs, c = [], JUR_COL + 1
    while c < sh.ncols:
        lab = str(labels[c]).strip()
        if lab and not lab.lower().startswith("standard error"):
            se_c = c + 1 if c + 1 < sh.ncols and str(labels[c + 1]).strip().lower().startswith("standard error") else None
            pairs.append((gfill[c] or "All students", lab, c, se_c))
            c += 2 if se_c else 1
        else:
            c += 1
    rows, year = [], None
    for r in range(LABEL_ROW + 1, sh.nrows):
        v = sh.row_values(r)
        y = str(v[YEAR_COL]).strip()
        jur = str(v[JUR_COL]).strip()
        if y:
            if re.fullmatch(r"\d{4}(\.0)?", y):
                year = int(float(y))
            else:
                break                                 # footnote block reached
        if not jur or jur in DROP_JURISDICTIONS or year is None:
            continue
        for group, stat, vc, sc in pairs:
            val, vflag = split_cell(v[vc])
            se, sflag = split_cell(v[sc]) if sc is not None else (np.nan, "")
            rows.append({"jurisdiction": jur, "cycle": year, "domain": domain, "group": group, "stat": stat,
                         "value": val, "se": se, "value_flag": vflag, "se_flag": sflag})
    return pd.DataFrame(rows)


def parse_workbook(path):
    book = xlrd.open_workbook(str(path))
    return pd.concat([parse_sheet(sh) for sh in book.sheets()], ignore_index=True)


def low_performers(levels):
    """Share below Level 2 (sum of "Below Level ..." and "Level 1x") per jurisdiction x cycle x domain.

    - lowest level flagged "‡" while Level 2 has a value -> counted as 0, imputed_zero = 1
    - no value at Level 2 or any level below it -> pct_below2 empty
    - SE = sqrt(sum of squared level SEs), se_approx = 1 (no "Below Level 2" column in the export)
    """
    keys = ["iso3", "jurisdiction", "cycle", "domain", "variant_2015", "is_subnational"]
    out, problems = [], []
    for k, g in levels.groupby(keys, sort=False, dropna=False):
        below = g[g.level.str.match(BELOW2_RE)]
        lvl2 = g[g.level == "Level 2"]
        rec = dict(zip(keys, k))
        rec.update(pct_below2=np.nan, se=np.nan, imputed_zero=0, se_approx=np.nan, rounding_note="")
        if lvl2.pct.notna().any() and len(below):
            pct, se = below.pct.copy(), below.se.copy()
            lowest = below.index[0]
            if np.isnan(pct[lowest]) and below.flag[lowest] == "‡":
                pct[lowest], se[lowest] = 0.0, 0.0
                rec["imputed_zero"] = 1
            if pct.notna().all():
                rec.update(pct_below2=pct.sum(), se=float(np.sqrt((se.fillna(0) ** 2).sum())), se_approx=1,
                           rounding_note="integer-rounded inputs")
            else:
                problems.append((k[1], k[2], k[3], dict(zip(below.level, below.flag))))
        out.append(rec)
    return pd.DataFrame(out), problems


def add_codes(df):
    meta = pd.read_csv(COUNTRY_META)
    by_name = dict(zip(meta.country_name, meta.country_id))
    panel = set(meta.country_id)
    iso, var, sub, unmatched = [], [], [], set()
    for j in df.jurisdiction:
        m = VARIANT_2015.match(j)
        base, is_var = (m.group(1), 1) if m else (j, 0)
        code = NAME_TO_ISO3.get(base) or by_name.get(base)
        if base in SUBNATIONAL or (code is None and base not in NAME_TO_ISO3):
            if base not in SUBNATIONAL:
                unmatched.add(j)
            code = None
        if code is not None and code != "OECD_AVG" and code not in panel:
            unmatched.add(j)
            code = None
        iso.append(code)
        var.append(is_var)
        sub.append(1 if code is None and base in SUBNATIONAL else 0)
    out = df.assign(iso3=iso, variant_2015=var, is_subnational=sub)
    return out, sorted(unmatched)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+", help="input workbook(s) followed by the output CSV")
    ap.add_argument("--report", default=None)
    ap.add_argument("--lowperf", default=None)
    a = ap.parse_args(argv)
    *inputs, output = a.paths
    df, unmatched = add_codes(pd.concat([parse_workbook(p) for p in inputs], ignore_index=True))
    df["flag"] = np.where(df.value_flag != "", df.value_flag, df.se_flag)
    if a.report == "A":
        df = df.rename(columns={"value": "mean"})
        cols = ["iso3", "jurisdiction", "cycle", "domain", "mean", "se", "flag", "variant_2015", "is_subnational"]
    elif a.report == "B":
        df = df.rename(columns={"value": "pct", "group": "level"})
        cols = ["iso3", "jurisdiction", "cycle", "domain", "level", "pct", "se", "flag", "variant_2015",
                "is_subnational"]
    else:
        cols = ["iso3", "jurisdiction", "cycle", "domain", "group", "stat", "value", "se", "flag",
                "variant_2015", "is_subnational"]
    df = df.sort_values(["domain", "cycle", "jurisdiction"], ascending=[True, False, True], kind="stable")
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    df[cols].to_csv(output, index=False, encoding="utf-8")
    print(f"wrote {output}: {len(df)} rows")
    if a.lowperf:
        lp, problems = low_performers(df[cols])
        lp.to_csv(a.lowperf, index=False, encoding="utf-8")
        print(f"wrote {a.lowperf}: {len(lp)} rows, {int(lp.pct_below2.notna().sum())} with pct_below2, "
              f"{int(lp.imputed_zero.sum())} imputed_zero")
        for pr in problems:
            print("  below-2 level missing, left empty:", pr)
    print("unmatched jurisdiction names:", unmatched if unmatched else "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())

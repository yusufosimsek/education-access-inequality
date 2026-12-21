"""PISA Coverage Index 3 by country x cycle.

Sources (raw files under data/raw/pisa/, not committed):
- 2003-2022: OECD (2023), PISA 2022 Results (Volume I), Annex A2,
  Table I.A2.2 "Change in the enrolment of 15-year-olds in grade 7 and above
  (PISA 2003 through PISA 2022)", StatLink https://stat.link/hpg9nd
  -> coverage/cov2022_I.A2.xlsx. Covers the countries/economies that took
  part in PISA 2022 only. Where the table marks "Revised data", the source
  column says so (population estimates realigned with 2018 sources).
- 2006-2018, jurisdiction x cycle pairs missing from Table I.A2.2 (countries
  that did not take part in 2022, or "m" there): each cycle's own Volume I,
  Annex A2, Table A2.1 / I.A2.1 (StatLink Excel files in coverage/). Values
  already in Table I.A2.2 are never overwritten.
- 2003 is not supplemented: the 2003 report's "Coverage index 3" is the share
  of the enrolled population, a different definition.
- 2025: OECD (2026), PISA 2025 Technical Report, Annex tables chapter 14,
  Table 14.A.1 -> PISA_2025_Technical_Report.zip
  ("Excel Files/14-PISA-2025-Technical Report-AnnexTables_14092026.xlsx").

Country codes use the same mapping as python/parse_pisa_ide.py; sub-national
jurisdictions get an empty iso3.

Output: data/extract/pisa_coverage.csv
        (iso3, jurisdiction, cycle, coverage_index_3, source)
"""
from __future__ import annotations

import io
import zipfile
from pathlib import Path

import openpyxl
import pandas as pd

import parse_pisa_ide
from parse_pisa_ide import add_codes

# 2025-only names: country spelling and extra sub-national jurisdictions.
parse_pisa_ide.NAME_TO_ISO3.setdefault("Kyrgyzstan", "KGZ")
parse_pisa_ide.SUBNATIONAL.update({"Dushanbe (Tajikistan)", "Kurdistan Region (Iraq)",
                                   "Ukrainian regions (17 of 27)", "Dubai (UAE)",
                                   "Shanghai (China)"})

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "pisa"
F2022 = RAW / "coverage" / "cov2022_I.A2.xlsx"
F2025_ZIP = RAW / "PISA_2025_Technical_Report.zip"
F2025_MEMBER = "Excel Files/14-PISA-2025-Technical Report-AnnexTables_14092026.xlsx"
OUT = ROOT / "data" / "extract" / "pisa_coverage.csv"

SRC_2022 = "OECD (2023) PISA 2022 Results Vol. I, Annex A2, Table I.A2.2 (https://stat.link/hpg9nd)"
SRC_2025 = "OECD (2026) PISA 2025 Technical Report, Table 14.A.1"

# Each cycle's own Annex A2 table: (file, sheet, StatLink, report)
OWN_TABLES = {
    2018: ("cov2018_I.A2.1.xlsx", "Table I.A2.1", "https://doi.org/10.1787/888934028862",
           "PISA 2018 Results Vol. I, Annex A2, Table I.A2.1"),
    2015: ("cov2015_A2.1.xlsx", "Table A2.1", "https://doi.org/10.1787/888933433129",
           "PISA 2015 Results Vol. I, Annex A2, Table A2.1"),
    2012: ("cov2012_A2.1.xls", "Table A2.1", "https://doi.org/10.1787/888932937092",
           "PISA 2012 Results Vol. I (revised 2014), Annex A2, Table A2.1"),
    2009: ("cov2009_A2.1.xls", "TAB A2.1", "https://doi.org/10.1787/888932343190",
           "PISA 2009 Results Vol. I, Annex A2, Table A2.1"),
    2006: ("cov2006_A2.1.xls", "TA2.1", "https://doi.org/10.1787/142050165315",
           "PISA 2006 Vol. 1, Annex A2, Table A2.1"),
}
OLD_NAMES = {"Russian Federation": "Russia", "Turkey": "Türkiye", "Macao-China": "Macao (China)",
             "Hong Kong-China": "Hong Kong (China)", "Shanghai-China": "Shanghai (China)",
             "Republic of Moldova": "Moldova", "FYROM": "North Macedonia",
             "Former Yugoslav Republic of Macedonia": "North Macedonia",
             "Kyrgyz Republic": "Kyrgyzstan", "Vietnam": "Viet Nam", "Slovak Republic": "Slovak Republic"}

# Names in these tables that differ from the IDE names used by add_codes.
RENAME = {"Ukrainian regions (18 of 27)": "Ukraine (18 of 27 Regions)"}
CYCLES_I_A2_2 = [2022, 2018, 2015, 2012, 2009, 2006, 2003]
GROUP_ROWS = {"OECD", "Partners", "Country/economy"}


def clean_name(x: str) -> str:
    s = " ".join(str(x).split()).rstrip("*").strip()  # 2025 footnote markers
    s = s.replace("T\ufffdrkiye", "Türkiye")
    return RENAME.get(s, s)


def read_2003_2022() -> pd.DataFrame:
    ws = openpyxl.load_workbook(F2022, read_only=True, data_only=True)["Table I.A2.2"]
    rows = list(ws.iter_rows(values_only=True))
    cyc_row, var_row = rows[7], rows[8]
    # locate the CI3 column (and the optional "Revised data" column) of each cycle block
    blocks, cur = {}, None
    for j, (c, v) in enumerate(zip(cyc_row, var_row)):
        if isinstance(c, str) and c.startswith("PISA "):
            cur = int(c.split()[1])
            blocks[cur] = {}
        if cur is None or not isinstance(v, str):
            continue
        if v.startswith("Coverage index 3"):
            blocks[cur]["ci3"] = j
        elif v.startswith("Revised data"):
            blocks[cur]["rev"] = j
    assert sorted(blocks) == sorted(CYCLES_I_A2_2), blocks
    out = []
    for r in rows[12:]:
        name = r[0]
        if not isinstance(name, str) or name in GROUP_ROWS:
            continue
        if name.startswith(("Information", "Notes", "For ", "Note")):
            break
        for cyc, b in blocks.items():
            v = r[b["ci3"]]
            if not isinstance(v, (int, float)):
                continue  # "m" = missing / did not participate
            src = SRC_2022
            if "rev" in b and r[b["rev"]] == "Yes":
                src += "; revised data"
            out.append({"jurisdiction": clean_name(name), "cycle": cyc,
                        "coverage_index_3": float(v), "source": src})
    return pd.DataFrame(out)


def read_own_tables() -> pd.DataFrame:
    import re
    out = []
    for cyc, (fname, sheet, link, rep) in OWN_TABLES.items():
        d = pd.read_excel(RAW / "coverage" / fname, sheet_name=sheet, header=None)
        hit = [(i, j) for i in range(40) for j in range(d.shape[1])
               if isinstance(d.iat[i, j], str) and re.search(r"coverage index 3", d.iat[i, j], re.I)]
        hi, jc = hit[0]
        for r in range(hi + 1, len(d)):
            v = d.iat[r, jc]
            names = [x for x in d.iloc[r, :3] if isinstance(x, str) and x.strip()
                     and x.strip() not in ("OECD", "Partners", "Partner countries/economies")]
            if not names or not isinstance(v, (int, float)) or pd.isna(v):
                continue
            name = re.sub(r"[\s\d,]+$", "", " ".join(names[-1].split()))  # drop footnote marks
            name = OLD_NAMES.get(name, name)
            out.append({"jurisdiction": clean_name(name), "cycle": cyc,
                        "coverage_index_3": float(v), "source": f"OECD {rep} ({link})"})
    return pd.DataFrame(out)


def read_2025() -> pd.DataFrame:
    with zipfile.ZipFile(F2025_ZIP) as z:
        data = z.read(F2025_MEMBER)
    ws = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)["T14.A.1"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = rows[4]
    j_name = hdr.index("Country/economy")
    j_ci3 = hdr.index("Coverage Index 3")
    out = []
    for r in rows[5:]:
        name, v = r[j_name], r[j_ci3]
        if not isinstance(name, str) or not isinstance(v, (int, float)):
            continue
        out.append({"jurisdiction": clean_name(name), "cycle": 2025,
                    "coverage_index_3": float(v), "source": SRC_2025})
    return pd.DataFrame(out)


def main() -> None:
    main_ = pd.concat([read_2003_2022(), read_2025()], ignore_index=True)
    main_, unmatched = add_codes(main_)
    own, unmatched_own = add_codes(read_own_tables())
    key = lambda d: d["iso3"].fillna(d["jurisdiction"]) + "|" + d["cycle"].astype(str)
    own = own[~key(own).isin(set(key(main_)))]
    print(f"supplemented from own-cycle tables: {len(own)} rows")
    print(own.groupby("cycle").jurisdiction.apply(lambda s: ", ".join(sorted(s))).to_string())
    df = pd.concat([main_, own], ignore_index=True)
    unmatched = sorted(set(unmatched) | set(unmatched_own))
    df = df[["iso3", "jurisdiction", "cycle", "coverage_index_3", "source"]]
    df = df.sort_values(["jurisdiction", "cycle"], kind="stable")
    df.to_csv(OUT, index=False, float_format="%.6f")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(df)} rows, "
          f"{df.jurisdiction.nunique()} jurisdictions")
    print(df.groupby("cycle").size().to_string())
    if unmatched:
        print("no iso3 (not sub-national):", unmatched)


if __name__ == "__main__":
    main()

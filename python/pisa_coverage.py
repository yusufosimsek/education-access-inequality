"""PISA Coverage Index 3 by country x cycle.

Sources (raw files under data/raw/pisa/, not committed):
- 2003-2022: OECD (2023), PISA 2022 Results (Volume I), Annex A2,
  Table I.A2.2 "Change in the enrolment of 15-year-olds in grade 7 and above
  (PISA 2003 through PISA 2022)", StatLink https://stat.link/hpg9nd
  -> coverage/cov2022_I.A2.xlsx. Covers the countries/economies that took
  part in PISA 2022 only. Where the table marks "Revised data", the source
  column says so (population estimates realigned with 2018 sources).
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
                                   "Ukrainian regions (17 of 27)"})

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "pisa"
F2022 = RAW / "coverage" / "cov2022_I.A2.xlsx"
F2025_ZIP = RAW / "PISA_2025_Technical_Report.zip"
F2025_MEMBER = "Excel Files/14-PISA-2025-Technical Report-AnnexTables_14092026.xlsx"
OUT = ROOT / "data" / "extract" / "pisa_coverage.csv"

SRC_2022 = "OECD (2023) PISA 2022 Results Vol. I, Annex A2, Table I.A2.2 (https://stat.link/hpg9nd)"
SRC_2025 = "OECD (2026) PISA 2025 Technical Report, Table 14.A.1"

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
    df = pd.concat([read_2003_2022(), read_2025()], ignore_index=True)
    df, unmatched = add_codes(df)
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

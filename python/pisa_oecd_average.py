"""OECD average-23 (same 23 countries in every cycle) of mean scores, 2003-2025.

Raw file: data/raw/pisa/link_errors/sl_mrq53f.xlsx (not committed), OECD (2026)
PISA 2025 Results Vol. I, Tables I.B1.2a.37-38, https://stat.link/mrq53f
Output: data/extract/pisa_oecd_average.csv (domain, cycle, mean, se, source).
Used only as descriptive context for H3 (stage4_plan 5).
"""
import re
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
wb = openpyxl.load_workbook(ROOT / "data/raw/pisa/link_errors/sl_mrq53f.xlsx", read_only=True, data_only=True)
out = []
for dom, tab in (("mathematics", 38), ("reading", 37)):
    rows = list(wb[f"Table I.B1.2a.{tab}"].iter_rows(values_only=True))
    r = next(r for r in rows if r[0] == "OECD average-23")
    for j, c in enumerate(rows[7]):
        if isinstance(c, str) and "\n" not in c and (y := int(re.search(r"\d{4}", c)[0])) >= 2003:
            out.append(dict(domain=dom, cycle=y, mean=float(r[j]), se=float(r[j + 1]),
                            source=f"OECD (2026) PISA 2025 Results Vol. I, Table I.B1.2a.{tab} (https://stat.link/mrq53f)"))
df = pd.DataFrame(out)
df.to_csv(ROOT / "data/extract/pisa_oecd_average.csv", index=False, float_format="%.4f")
print(df.drop(columns="source").to_string())

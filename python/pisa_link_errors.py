"""PISA link errors between each cycle and a reference cycle (stage4_plan 1.2).

Raw files (data/raw/pisa/link_errors/, not committed):
- sl_48f0zo.xlsx  OECD (2023) PISA 2022 Results Vol. I, Table I.A7.1
                  https://stat.link/48f0zo  -> reference cycle 2022, published.
- sl_mrq53f.xlsx  OECD (2026) PISA 2025 Results Vol. I, Tables I.B1.2a.36-38
                  https://stat.link/mrq53f  -> reference cycle 2025, derived.

The pairwise link errors to 2025 are in the PISA 2025 Technical Report, ch. 15,
which is not published yet. The change tables of Volume I report, for every
country, SE(change) = sqrt(SE_t^2 + SE_2025^2 + LE^2). LE is recovered from it
and must be the same for all countries (spread < 0.002), otherwise the script stops.

Output: data/extract/pisa_link_errors.csv
        (domain, cycle, reference_cycle, link_error, type, n_countries, source)
"""
import re
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "pisa" / "link_errors"
OUT = ROOT / "data" / "extract" / "pisa_link_errors.csv"
CYCLES = [2003, 2006, 2009, 2012, 2015, 2018, 2022, 2025]      # Türkiye's cycles
SRC22 = "OECD (2023) PISA 2022 Results Vol. I, Table I.A7.1 (https://stat.link/48f0zo)"
SRC25 = "OECD (2026) PISA 2025 Results Vol. I, Table I.B1.2a.{} (https://stat.link/mrq53f)"


def year(c) -> int:
    return int(re.search(r"\d{4}", c)[0])


def published_2022() -> list[dict]:
    ws = openpyxl.load_workbook(RAW / "sl_48f0zo.xlsx", data_only=True)["Table I.A7.1"]
    rows = list(ws.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if "Reading" in r and "Mathematics" in r)
    out = []
    for r in rows[h + 1:]:
        if not (isinstance(r[0], str) and r[0].startswith("PISA ")):
            continue
        for dom in ("Mathematics", "Reading", "Science"):
            v = r[rows[h].index(dom)]
            try:
                v = float(v)
            except (TypeError, ValueError):
                continue
            out.append(dict(domain=dom.lower(), cycle=year(r[0]), reference_cycle=2022,
                            link_error=v, type="published", n_countries=None, source=SRC22))
    return out


def derived_2025() -> list[dict]:
    wb = openpyxl.load_workbook(RAW / "sl_mrq53f.xlsx", read_only=True, data_only=True)
    out = []
    for dom, tab in (("science", 36), ("reading", 37), ("mathematics", 38)):
        rows = list(wb[f"Table I.B1.2a.{tab}"].iter_rows(values_only=True))
        heads = [(j, c) for j, c in enumerate(rows[7]) if isinstance(c, str)]
        level = {year(c): j for j, c in heads if "\n" not in c}
        change = {year(c): j for j, c in heads if "\n" in c}
        for y, j in change.items():
            le = []
            for r in rows[9:]:
                try:
                    d, a, b = float(r[j + 1]), float(r[level[y] + 1]), float(r[level[2025] + 1])
                except (TypeError, ValueError):
                    continue
                le.append((d * d - a * a - b * b) ** 0.5)
            s = pd.Series(le)
            if s.max() - s.min() > 0.002:
                raise SystemExit(f"{dom} {y}: link error not constant ({s.min()}-{s.max()})")
            out.append(dict(domain=dom, cycle=y, reference_cycle=2025, link_error=s.median(),
                            type="derived", n_countries=len(s), source=SRC25.format(tab)))
    return out


df = pd.DataFrame(published_2022() + derived_2025())
df = df[df["cycle"].isin(CYCLES)].astype({"n_countries": "Int64"})
df = df.sort_values(["reference_cycle", "domain", "cycle"])
df.to_csv(OUT, index=False, float_format="%.3f")
print(df.pivot(index="cycle", columns=["reference_cycle", "domain"], values="link_error").round(3).to_string())

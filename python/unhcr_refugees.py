"""Refugee population by country of asylum from the UNHCR Refugee Data Finder API.

Endpoint: https://api.unhcr.org/population/v1/population/
          ?yearFrom=Y&yearTo=Y&coa_all=true&limit=1000&page=N
One row per country of asylum and year (all origins summed by UNHCR).

Columns
- refugees: refugees under UNHCR's mandate ("refugees" field).
- oip: other people in need of international protection ("oip" field;
  reported for a few countries from 2018, mainly Latin American hosts of
  Venezuelans; "-" -> empty).
- iso3 "UNK" is UNHCR's "unknown" country of asylum; AIA and MSR are not in
  the country panel. They are kept as delivered.

Output: data/processed/unhcr_refugees_long.csv (iso3, year, refugees, oip, source)
The raw JSON pages are kept in data/raw/unhcr/ (not committed).
"""
from __future__ import annotations

import json
import time
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "unhcr"
OUT = ROOT / "data" / "processed" / "unhcr_refugees_long.csv"
API = "https://api.unhcr.org/population/v1/population/"
YEARS = range(2000, 2026)
SOURCE = "UNHCR Refugee Data Finder API (api.unhcr.org/population/v1/population, coa_all=true)"


def fetch(url: str) -> dict:
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "sdg4-data-prep"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if attempt == 4:
                raise
            print(f"   retry {attempt + 1}: {e}")
            time.sleep(3 * (attempt + 1))


def num(x):
    if x in (None, "-", ""):
        return None
    return float(x)


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    rows = []
    for y in YEARS:
        page, items = 1, []
        while True:
            url = f"{API}?yearFrom={y}&yearTo={y}&coa_all=true&limit=1000&page={page}"
            d = fetch(url)
            (RAW / f"population_{y}_p{page}.json").write_text(json.dumps(d), encoding="utf-8")
            items += d["items"]
            if page >= int(d.get("maxPages") or 1):
                break
            page += 1
        for it in items:
            rows.append({"iso3": it["coa_iso"], "year": int(it["year"]),
                         "refugees": num(it["refugees"]), "oip": num(it.get("oip")),
                         "source": SOURCE})
        print(f"{y}: {len(items)} countries of asylum")
    df = pd.DataFrame(rows)
    dup = df.duplicated(["iso3", "year"]).sum()
    if dup:
        raise SystemExit(f"{dup} duplicate iso3-year rows")
    df = df.sort_values(["iso3", "year"])
    df.to_csv(OUT, index=False, float_format="%.0f")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(df)} rows, {df.iso3.nunique()} countries")


if __name__ == "__main__":
    main()

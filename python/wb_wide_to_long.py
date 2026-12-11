"""
wb_wide_to_long.py
Purpose : Convert World Bank WDI bulk-download CSVs (wide: one column per year)
          into simple long CSVs that SQL Server can BULK INSERT without problems.
          This is a FORMAT step only - no values are changed or derived here.

Usage   : python wb_wide_to_long.py <wdi_zip_or_csv> [<another> ...] --out data/processed
          Example:
          python wb_wide_to_long.py data/raw/API_NY.GDP.PCAP.PP.KD_DS2_en_csv_v2_256929.zip ^
                                    data/raw/API_SE.PRM.AGES_DS2_en_csv_v2_257795.zip ^
                                    data/raw/API_SE.PRM.DURA_DS2_en_csv_v2_XXXXXX.zip ^
                                    --out data/processed

Output  : wb_<indicator>_long.csv   columns: country_id, indicator_code, year, value
          wb_country_meta.csv        columns: country_id, country_name, region, income_group, is_aggregate
"""
import argparse
import io
import zipfile
from pathlib import Path

import pandas as pd


def read_members(path: Path) -> dict:
    """Return {'data': DataFrame, 'meta': DataFrame or None} from a WDI zip or CSV."""
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            data_name = next(n for n in names if n.startswith("API_"))
            meta_name = next((n for n in names if n.startswith("Metadata_Country")), None)
            data = pd.read_csv(io.BytesIO(z.read(data_name)), skiprows=4, encoding="utf-8-sig")
            meta = pd.read_csv(io.BytesIO(z.read(meta_name)), encoding="utf-8-sig") if meta_name else None
    else:
        data = pd.read_csv(path, skiprows=4, encoding="utf-8-sig")
        meta = None
    return {"data": data, "meta": meta}


def wide_to_long(df: pd.DataFrame) -> pd.DataFrame:
    year_cols = [c for c in df.columns if str(c).isdigit()]
    long = df.melt(
        id_vars=["Country Code", "Indicator Code"],
        value_vars=year_cols,
        var_name="year",
        value_name="value",
    ).dropna(subset=["value"])
    long = long.rename(columns={"Country Code": "country_id", "Indicator Code": "indicator_code"})
    long["year"] = long["year"].astype(int)
    return long.sort_values(["country_id", "year"])[["country_id", "indicator_code", "year", "value"]]


def clean_meta(meta: pd.DataFrame) -> pd.DataFrame:
    m = meta.rename(
        columns={
            "Country Code": "country_id",
            "TableName": "country_name",
            "Region": "region",
            "IncomeGroup": "income_group",
        }
    )[["country_id", "country_name", "region", "income_group"]]
    # In WDI files, rows without an income group are regional/income aggregates, not countries.
    m["is_aggregate"] = m["income_group"].isna().astype(int)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, default=Path("data/processed"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    meta_written = False
    for f in args.files:
        parts = read_members(f)
        long = wide_to_long(parts["data"])
        code = long["indicator_code"].iloc[0].replace(".", "_").lower()
        out_file = args.out / f"wb_{code}_long.csv"
        long.to_csv(out_file, index=False)
        print(f"{f.name} -> {out_file.name}: {len(long):,} rows, "
              f"{long['country_id'].nunique()} areas, {long['year'].min()}-{long['year'].max()}")
        if parts["meta"] is not None and not meta_written:
            meta = clean_meta(parts["meta"])
            meta.to_csv(args.out / "wb_country_meta.csv", index=False)
            print(f"country metadata -> wb_country_meta.csv: {len(meta)} rows, "
                  f"{(meta['is_aggregate'] == 0).sum()} countries")
            meta_written = True


if __name__ == "__main__":
    main()

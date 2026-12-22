"""Analysis panel for H1 (stage4_plan 1.3). Data step only: no model is estimated.

One row per test-set country x PISA cycle (2003-2025) in which the country took
part (it has an outcome or a coverage index).

  mean_*, low_*, gap_*   pisa_country_escs.csv
  access                 100 - rofst_2 (cohort_features, stage test_window, window median)
  coverage               Coverage Index 3 x 100
  log_gdp                ln GDP per capita PPP (NY.GDP.PCAP.PP.KD) in the PISA year
Sensitivity: access_cr2 (cr_2, same window), log1p_refugees (UNHCR), share_estimated
(share of UIS estimates in the rofst_2 window), escs_missing_pct.
Panama 2009 is excluded: its values cannot be validated against the OECD (D23).

Outputs: data/extract/h1_panel.csv, data/extract/h1_panel_counts.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EXT, PROC = ROOT / "data" / "extract", ROOT / "data" / "processed"
KEY = ["iso3", "cycle"]
CYCLES = [2003, 2006, 2009, 2012, 2015, 2018, 2022, 2025]

split = pd.read_csv(PROC / "country_split.csv")
test = set(split.loc[split["split"] == "test", "country_id"])

e = pd.read_csv(EXT / "pisa_country_escs.csv")
EXCLUDE = [("PAN", 2009)]                                       # D23
e["d"] = e["domain"].map({"mathematics": "math", "reading": "read"})
w = e.pivot(index=KEY, columns="d", values=["mean", "pct_below2", "gap_q4q1"])
w.columns = [f"{ {'mean': 'mean', 'pct_below2': 'low', 'gap_q4q1': 'gap'}[a] }_{b}" for a, b in w.columns]

c = pd.read_csv(EXT / "pisa_coverage.csv").dropna(subset=["iso3"])
c = c[c["iso3"].isin(test) & c["cycle"].isin(CYCLES)]
c = c.assign(coverage=100 * c["coverage_index_3"]).set_index(KEY)[["coverage"]]
p = w.join(c, how="outer", validate="1:1").drop(index=EXCLUDE).reset_index()
m = e.groupby(KEY, as_index=False)["escs_missing_pct"].first()     # same for both domains
p = p.merge(m, on=KEY, how="left", validate="1:1")

f = pd.read_csv(EXT / "cohort_features.csv")
f = f[f["stage"] == "test_window"].rename(columns={"country_id": "iso3", "cycle_year": "cycle"})
r = f[f["var_name"] == "rofst_2"].assign(access=lambda d: 100 - d["value_median"])
p = p.merge(r[KEY + ["access", "share_estimated"]], on=KEY, how="left", validate="1:1")
r = f[f["var_name"] == "cr_2"].rename(columns={"value_median": "access_cr2"})
p = p.merge(r[KEY + ["access_cr2"]], on=KEY, how="left", validate="1:1")

g = pd.read_csv(PROC / "wb_ny_gdp_pcap_pp_kd_long.csv").rename(columns={"country_id": "iso3", "year": "cycle"})
g["log_gdp"] = np.log(g["value"])
p = p.merge(g[KEY + ["log_gdp"]], on=KEY, how="left", validate="1:1")
u = pd.read_csv(PROC / "unhcr_refugees_long.csv").rename(columns={"year": "cycle"})
u["log1p_refugees"] = np.log1p(u["refugees"])
p = p.merge(u[KEY + ["log1p_refugees"]], on=KEY, how="left", validate="1:1")

cols = KEY + ["mean_math", "mean_read", "low_math", "low_read", "gap_math", "gap_read", "access",
              "coverage", "log_gdp", "access_cr2", "log1p_refugees", "share_estimated",
              "escs_missing_pct"]
p = p[cols].sort_values(KEY)
assert p["iso3"].isin(test).all() and not p.duplicated(KEY).any()
p.to_csv(EXT / "h1_panel.csv", index=False, float_format="%.6f")

rows = []
for y in cols[2:8]:
    for m, x in (("M1", ["access", "log_gdp"]), ("M2", ["access", "coverage", "log_gdp"])):
        d = p.dropna(subset=[y] + x)
        n = d.groupby("iso3").size()
        rows.append({"outcome": y, "model": m, "n_outcome": int(p[y].notna().sum()),
                     "n_country_cycles": len(d), "n_countries": len(n),
                     "n_countries_2plus": int((n >= 2).sum()),
                     **{str(k): int((d["cycle"] == k).sum()) for k in CYCLES}})
t = pd.DataFrame(rows)
t.to_csv(EXT / "h1_panel_counts.csv", index=False)
print(f"h1_panel: {len(p)} rows, {p.iso3.nunique()} countries")
print(p.groupby("cycle")[cols[2:]].count().to_string())
print(t.to_string(index=False))
print("missing primary covariates (rows with an outcome):")
q = p[p[cols[2:8]].notna().any(axis=1)]
for v in ("access", "coverage", "log_gdp"):
    print(" ", v, [f"{a}-{b}" for a, b in q.loc[q[v].isna(), KEY].values])

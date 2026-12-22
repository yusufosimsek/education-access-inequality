"""Türkiye: % below Level 2, mathematics and reading, 2003-2025 (D24).

2003-2022: pisa_ide_lowperf.csv (integer-rounded, stage4_plan 5), source = "ide".
2025: not in the IDE; computed from the microdata (reduced/tur_2025.parquet) with
the estimation rules of pisa_country_escs.py, source = "microdata".
Columns pct_below2_micro / se_micro hold the microdata estimate of every cycle,
for comparison only.
Output: data/extract/pisa_tur_lowperf.csv
"""
import numpy as np
import pandas as pd

from pisa_country_escs import DOMAINS, EXT, N_REP, RED, YEARS, rubin

rows = []
for year in YEARS:
    d = pd.read_parquet(RED / f"tur_{year}.parquet")
    W = d[["w_fstuwt", *[f"w_rep{i}" for i in range(1, N_REP + 1)]]].to_numpy(float)
    for dom, (name, cut) in DOMAINS.items():
        Y = d[[c for c in d.columns if c.startswith("pv") and c.endswith(dom)]].to_numpy(float)
        assert Y.shape[1] in (5, 10) and not np.isnan(Y).any() and not np.isnan(W).any()
        a = np.stack([100 * ((y < cut).astype(float) @ W) / W.sum(0) for y in Y.T])[:, :, None]
        pt, se = rubin(a[:, 0, :], a[:, 1:, :])
        rows.append({"cycle": year, "domain": name, "pct_below2_micro": pt[0], "se_micro": se[0]})
m = pd.DataFrame(rows)
i = pd.read_csv(EXT / "pisa_ide_lowperf.csv")
i = i[(i.iso3 == "TUR") & (i.variant_2015 == 0)][["cycle", "domain", "pct_below2", "se"]]
o = m.merge(i, on=["cycle", "domain"], how="left", validate="1:1")
new = o.cycle == 2025
assert o.pct_below2.isna().equals(new)
o["source"] = np.where(new, "microdata", "ide")
o["pct_below2"], o["se"] = o.pct_below2.where(~new, o.pct_below2_micro), o.se.where(~new, o.se_micro)
o = o[["cycle", "domain", "pct_below2", "se", "source", "pct_below2_micro", "se_micro"]].sort_values(["domain", "cycle"])
o.to_csv(EXT / "pisa_tur_lowperf.csv", index=False, float_format="%.4f")
print(o.to_string(index=False))

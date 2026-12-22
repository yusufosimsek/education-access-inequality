"""Collect the family tables of 08a-08d into two overview tables (no estimation).

Outputs (outputs/hypotheses/tables/):
  stage4_summary.csv                one row per test: estimate, 95% CI, raw p, Holm p, CI type, normality, decision
  stage4_sensitivity_conflicts.csv  sensitivity analyses whose decision differs from the main one
"""
from pathlib import Path

import pandas as pd

TAB = Path(__file__).resolve().parents[1] / "outputs" / "hypotheses" / "tables"
UNIT = {"H1-A": "points per 10 pp access", "H1-B": "pp per 10 pp access", "H1-C": "points per 10 pp access",
        "H2": "WPIA per year", "H3-A": "points per year", "H3-B": "points per year"}
COLS = ["family", "test", "unit", "estimate", "ci_low", "ci_high", "p_raw", "p_holm", "ci_type", "normality", "decision"]


def read(name, test, family=None):
    d = pd.read_csv(TAB / name)
    d["test"] = d[test] if "effect" not in d else d["test"] + ": " + d["effect"]
    if family:
        d["family"] = family
    d["unit"] = d["family"].map(UNIT)
    return d


s = pd.concat([read(f"h1_summary_{k}.csv", "outcome") for k in "abc"] + [read("h2_summary.csv", "test", "H2")]
              + [read(f"h3_summary_{k}.csv", "domain") for k in "ab"], ignore_index=True)
extra = ["ci90_low", "ci90_high", "p_tost"]
s[COLS + extra].to_csv(TAB / "stage4_summary.csv", index=False)
c = pd.concat([read("h1_sensitivity_conflicts.csv", "outcome"), read("h2_sensitivity_conflicts.csv", "test", "H2"),
               read("h3_sensitivity_conflicts.csv", "domain")], ignore_index=True)
c = c[["family", "test", "analysis", "estimate", "ci_low", "ci_high", "p_raw", "p_holm", "ci_type", "main_decision", "decision"]]
c.to_csv(TAB / "stage4_sensitivity_conflicts.csv", index=False)
print(s[COLS].to_string())
print(c.to_string())

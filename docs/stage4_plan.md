# Stage 4 Plan — Hypothesis Tests (H1–H3)

**Status:** pre-registered. Written and committed **before** any stage 4 model is estimated.
**Parent plan:** [`analysis_plan.md`](analysis_plan.md) §6.2–6.5, §7. This file makes those rules executable; where it differs, the difference is recorded in [`DEVIATIONS.md`](../DEVIATIONS.md) (D20–D22).
**Data already prepared (branch `stage4-wip`):** `pisa_ide_means.csv`, `pisa_ide_lowperf.csv`, `pisa_tur_escs.csv`, `pisa_coverage.csv`, `cohort_features.csv`, `panel_derived.csv`, `wb_se_prm_durs_long.csv`, `unhcr_refugees_long.csv`, `country_split.csv`.

---

## 0. What has and has not been seen

- Seen: descriptive PISA tables (means, low-performer shares, coverage index) and Türkiye's ESCS quartile gaps by cycle. These were needed to validate the data.
- Not seen: any relationship between access and learning, any WPIA trend on the test set, any trend test for Türkiye.
- Rules below are fixed now. Changes after results are seen are allowed only with an entry in `DEVIATIONS.md` that says the results had been seen.

---

## 1. Data step (before any model)

### 1.1 Country ESCS gaps and 2025 means for H1 (D20)
The PISA Data Explorer offers no ESCS grouping variable and has no 2025 data. Therefore, using the student files already downloaded (`data/raw/pisa/students/`) and the same code as `python/pisa_tur_escs.py`:

- For every **test-set** country in every cycle 2003–2025: Q4 − Q1 score gap (within-country, within-cycle ESCS quartiles, cycle ESCS), mathematics and reading.
- For every test-set country in 2025: mean score and % below Level 2 (mathematics, reading).
- Same estimation rules: all plausible values (Rubin), 80 replicate weights, Fay k = 0.5.
- Validation: for 2003–2022, means reproduced from microdata must match `pisa_ide_means.csv` within 1 point for every test-set country × cycle. Any mismatch stops the step.
- Output: `data/extract/pisa_country_escs.csv` (iso3, cycle, domain, mean, mean_se, pct_below2, pct_below2_se, gap_q4q1, gap_se, source = "ide" or "microdata").

### 1.2 Link errors (for H3)
- Collect the OECD link errors between each Türkiye cycle and the reference cycle for mathematics, reading and science from the PISA technical reports (2025 Technical Report and earlier). Output: `data/extract/pisa_link_errors.csv`.
- If a link error cannot be found, H3 uses sampling SEs only for that pair and the gap is listed in the results.

### 1.3 Analysis panel for H1
`data/extract/h1_panel.csv`: one row per test-set country × PISA cycle (2003–2025) with
- outcomes: `mean_math`, `mean_read`, `low_math`, `low_read`, `gap_math`, `gap_read`;
- exposure: `access` = cohort lower-secondary **out-of-school rate** (`rofst_2`, stage `test_window` in `cohort_features.csv`), entered as **access = 100 − rofst_2** so that a higher value means more access;
- mediator: `coverage` = Coverage Index 3 × 100;
- confounder: `log_gdp` (log GDP per capita PPP, value in the PISA year);
- sensitivity covariates: `refugees_per_1000_youth` is not available (no population data loaded), so `log1p(refugees)` from UNHCR is used (D21).

Rows with any missing primary variable are dropped model by model; the number of countries and country-cycles per model is reported.

---

## 2. Common rules

- α = 0.05. All estimates with 95% CIs.
- One access indicator per model (D11). The primary indicator is `rofst_2`; `cr_2` (lower-secondary completion) is a sensitivity analysis.
- **Normality rule (project rule, applied to model residuals):** Kolmogorov–Smirnov → skewness/kurtosis within ±3 → shape and CLT. If residuals are accepted as normal, the model-based CI is the primary result; if not, the **country-cluster bootstrap percentile CI (2,000 resamples, seed 2026)** is the primary result and the model-based CI is reported beside it. The report states which one was used (D22).
- Holm correction within each family listed below; families are fixed here.
- Science is descriptive only (its trend starts in 2006 and it is not part of the hypotheses).

---

## 3. H1 — Expansion of access and learning (test set)

**Units:** 42 test-set countries with PISA data; country × cycle, 2003–2025.

**Models** (linear mixed model, random intercept by country, cycle fixed effects):
- M1 total: `outcome ~ access + log_gdp + C(cycle) + (1 | country)`
- M2 direct: `outcome ~ access + coverage + log_gdp + C(cycle) + (1 | country)`
- Indirect (composition) effect = β_access(M1) − β_access(M2); 95% CI by country-cluster bootstrap (2,000).
- Within-country version (main reading of "as access expands"): access and coverage are split into the country mean and the within-country deviation (Mundlak / within–between); **the within coefficient is the tested effect.**

**Families and decision rules**

| Family | Tests | Supported if |
|---|---|---|
| H1-A (average learning) | direct within effect of access on `mean_math`, `mean_read` (M2) | coefficient < 0, Holm CI excludes 0 |
| H1-B (low performers, secondary) | direct within effect on `low_math`, `low_read` | coefficient > 0, Holm CI excludes 0 |
| H1-C (learning gap) | total within effect on `gap_math`, `gap_read` (M1) | coefficient > 0, Holm CI excludes 0 |

- If only M1 (total) is significant in H1-A and M2 (direct) is not, the conclusion is **composition, not quality decline**.
- H1 is supported on average learning if H1-A holds; on the gap if H1-C holds; both are reported separately. Effects are reported per 10 percentage points of access.

**Sensitivity (does not change decisions):** `cr_2` as access; nearest-year access instead of window median; models without GDP; logit of `low_*`; without 2025; with `log1p(refugees)`; excluding country-cycles where `share_estimated` > 0.5.

---

## 4. H2 — Wealth gap by education level (test set)

**Units:** test-set countries with survey-based completion by wealth quintile (`panel_derived.csv`), long by level (primary, lower secondary, upper secondary), survey years only, no imputation.

**Model:** `wpia ~ year_c × edu_level + log_gdp + (1 + year_c | country)`, `year_c = year − 2015`.

| Family | Test | Rule |
|---|---|---|
| H2-A | primary slope of WPIA | > 0, CI excludes 0 → "narrows at primary" |
| H2-B | upper-secondary slope − primary slope | < 0, CI excludes 0 |
| H2-C | upper-secondary slope equivalence (TOST) | 90% CI within ±0.005 WPIA per year → "persists" |

- Full support: H2-A and (H2-B and H2-C). Partial support: H2-A alone, or H2-B and H2-C without H2-A.
- Holm applies within H2-A/H2-B (two tests); TOST is not Holm-corrected (it is an equivalence test with its own error control).
- **Moderator (MMI):** add `q5_saturated × year_c` by level; reported, not part of the decision.
- **Secondary measure:** same model with `gap_abs` (Q5 − Q1, percentage points); reported beside WPIA.
- Countries need at least two survey years at a level to contribute a slope; the number contributing is reported.

---

## 5. H3 — Türkiye (all cycles, no split)

**Data:** `pisa_tur_escs.csv` (8 cycles 2003–2025 for mathematics and reading), `pisa_ide_lowperf.csv`, `pisa_coverage.csv`, `pisa_link_errors.csv`.

**Trend model:** weighted least squares of the cycle estimate on `year_c` (= year − 2003), weights 1/(SE² + LE²). n = 8 → classical SE with t distribution, df = 6 (D15).

| Family | Test | Rule |
|---|---|---|
| H3-A (achievement rises) | slope of mean score, mathematics and reading | > 0, Holm CI excludes 0 |
| H3-B (gap does not narrow) | slope of Q4 − Q1 gap (cycle ESCS, `primary = 1`), mathematics and reading | slope not significantly < 0 **and** 90% CI within ±2 points per year (TOST) |

- **Composition-adjusted trend** (pre-specified second estimand, never selected by significance): mean_adj(t) = mean(t) − β_cov × (coverage(t) − coverage(2003)), β_cov = the coverage coefficient of H1 M2 for the same domain. The difference between total and adjusted slopes is the size of the composition effect.
- **Secondary:** ESCS slope with trend ESCS (2012–2022 only; four cycles) is descriptive. Cycle-ESCS slopes for 2003–2009 and 2025 are descriptive only (different ESCS scales).
- **Low performers:** trend of % below Level 2 reported as a secondary description.

**Sensitivity:** without 2015 (computer-based testing mode change); without 2025 (sampling frame change: open education schools and vocational training centres not in the 2025 frame, Technical Report ch. 18); Q4 − Q1 with trend ESCS for 2012–2022; OLS without link errors.

**Context (descriptive):** OECD average trend over the same cycles; Türkiye's coverage index 2003–2025.

---

## 6. Precedence check (assumption test, not a hypothesis)

- RI-CLPM on test-set countries with at least three cycles: `access` and `coverage`. R `lavaan` preferred, Python `semopy` otherwise.
- Expected path: access(t) → coverage(t+1) positive.
- If the model does not converge or has fewer than 30 countries, a cross-lagged panel model without random intercepts is estimated and labelled as weaker evidence.
- Result is reported as a check of the mediator assumption; roles are not changed.

---

## 7. Outputs

- Notebooks: `08a_h1_access_learning.ipynb`, `08b_h2_wealth_gap.ipynb`, `08c_h3_turkiye.ipynb`, `08d_precedence_check.ipynb`, each starting with a Turkish "Bu sayfada" cell; interpretation cells are left empty until results are reviewed.
- Tables: `outputs/hypotheses/tables/` (CSV); one summary table per family with estimate, 95% CI, raw p, Holm p, CI type (model / bootstrap), decision.
- Figures: `outputs/hypotheses/figures/`; report figures in `figures/` named `fig_x`, `fig_y`, `fig_z`, then `fig_za`, `fig_zb`, …
- Nothing is committed after this plan until results are reviewed, except the data step (§1) and its validation.

---

## 8. Limitations to report

- H1 rests on 42 test-set countries with a median of six PISA cycles; power is limited.
- PISA tests only enrolled 15-year-olds; the coverage index is the measure of this, and itself has measurement error.
- Within-country associations are not causal effects.
- Türkiye's trend rests on eight cycles; the 2015 mode change and the 2025 sampling frame change are handled as sensitivity analyses only.
- Data Explorer percentages are integer-rounded (low-performer shares carry about ±0.6 points of rounding error).
- UIS revised Türkiye's 2023 values after the February 2026 release used here (D19).

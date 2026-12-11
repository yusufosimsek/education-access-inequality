# Analysis Plan — SDG 4 Education Analysis

**Project:** `sdg-4EducationAnalysis`
**Author:** Yusuf Onur Şimşek
**Status:** Pre-analysis plan. Written and committed **before** any hypothesis test is run.
**Date:** 2026-12-11

> **Instruction for anyone executing this plan (including AI coding assistants):**
> Do not change research questions, hypotheses, variable roles, decision rules or
> thresholds after seeing results. If a change is unavoidable (e.g. a variable turns
> out to be unavailable), do not silently adapt: record it in `DEVIATIONS.md` with
> the date, what changed, why, and whether results had been seen at that point.

---

## 1. Research questions

**RQ-G (global):** Is access to education increasing over time?
**RQ-T (Türkiye):** Is access to education in Türkiye increasing over time?

**Sub-questions**

| ID | Sub-question |
|---|---|
| SQ1 | Is the increase in access distributed equally across household wealth groups? |
| SQ2 | How do learning outcomes change as access expands? |
| SQ3 | Where does Türkiye stand relative to OECD and upper-middle-income countries on these trends? |

**Theoretical framing (short).** Main frame: reproduction theory (Bourdieu & Passeron), with
Maximally Maintained Inequality (Raftery & Hout, 1993) and Effectively Maintained Inequality
(Lucas, 2001) as the operational predictions. Rival frame: human capital / modernisation
(expansion closes gaps by itself). The Marxist reading (Bowles & Gintis, 1976) is used in the
discussion only (see GDP in §5).

---

## 2. Hypotheses

| ID | Hypothesis | Answers |
|---|---|---|
| **H1** | As access expands, average learning outcomes fall and the learning gap widens. | SQ2 |
| **H2** | The wealth gap in completion narrows at primary level but persists at upper secondary and above. | SQ1 |
| **H3** | In Türkiye, average achievement rises while the socioeconomic achievement gap does not narrow. | RQ-T, SQ3 |

RQ-G and RQ-T themselves are answered descriptively plus with the trend models in §6.1.

---

## 3. Data

### 3.1 Sources

| Source | Content | Status |
|---|---|---|
| UNESCO UIS SDG 4 bulk data, Feb 2026 | Access, equity and learning indicators, country-year | Loaded (SQL) |
| World Bank WDI `NY.GDP.PCAP.PP.KD` | GDP per capita, PPP, constant intl $ | Loaded (SQL) |
| World Bank WDI `SE.PRM.AGES` | Official primary entry age | Loaded (SQL) |
| World Bank WDI `SE.PRM.DURA` | Primary duration | **To download** |
| World Bank WDI country metadata | Region, current income group, aggregate flag | Loaded (SQL) |
| OECD PISA student files, 2000–2025 | Plausible values, ESCS, weights | **To download and reduce** |
| OECD PISA technical reports | Coverage Index 3 per country-cycle | **To collect** (not in student files) |

### 3.2 SQL outputs (schema `an`, database `SDG4`)

| Table / view | Grain | Use |
|---|---|---|
| `an.sdg_long` | country × year × variable (1990–2025) | Source for all SDG 4 values, with `is_estimate`, `is_true_zero` |
| `an.panel_wide` | country × year (2000–2025) | Main country-year panel incl. GDP |
| `an.v_panel_derived` | country × year | Panel + derived variables (gaps, saturation, periods, log GDP) |
| `an.country_var_stats` | country × variable | Coverage, real-observation counts, `expansion_rate` |
| `an.tur_position` | variable × year | Türkiye vs all countries, OECD, UMIC |
| `an.cohort_map` | country × PISA cycle | Birth year, entry year, primary end, lower-secondary mid-year |
| `an.cohort_features` | country × cycle × stage × variable | Window medians linked to each PISA cohort |

### 3.3 PISA processing rules

- Read only: `CNT`, `ESCS` (and the trend-comparable ESCS where provided), `PV1–PV10` for MATH/READ/SCIE, `W_FSTUWT`, `W_FSTURWT1–80`, sex.
- Every PISA estimate uses **all 10 plausible values** (Rubin's rules) and **80 replicate weights with Fay's adjustment (k = 0.5)**.
- Trend comparisons between cycles add the OECD **link error** to the standard error.
- Validation step: the reproduced country means for Türkiye and the OECD average must match the published OECD values (±1 score point). If not, stop and fix before any test.
- Trend comparability by domain: reading from 2000, mathematics from 2003, science from 2006. Earlier values of a domain are not used in trends.
- Türkiye participates from 2003.
- ESCS was rescaled across cycles. Use the trend-comparable ESCS where OECD provides it; otherwise record the limitation in `DEVIATIONS.md`.

---

## 4. Design rules

### 4.1 Exploration / test split (global hypotheses H1, H2)
- Countries are split 50/50 into `exploration` and `test`, stratified by `income_group`, random seed **2026**. The split is saved to `data/processed/country_split.csv` and committed before any analysis.
- Exploratory analysis and any new hypothesis use the exploration set only.
- **Confirmatory tests of H1 and H2 use the test set only.**
- Hypotheses generated during exploration are labelled `exploratory` and may be tested on the test set; they are reported separately from H1–H3.
- H3 is a single-country hypothesis and does not use the split.
- Known limitation: PISA covers ~80 countries, so the H1 test set has ~40 countries. Report this as a power limitation.

### 4.2 Linking PISA to SDG 4 (cohort logic)
Implemented in SQL script 05. For each country × cycle *t*:
`birth_year = t − 16`; `entry_year = birth_year + start_age`; `primary_end_year = entry_year + primary_dur − 1`; `lowsec_mid_year = primary_end_year + 2`.
Each stage value = **median** of SDG 4 values in a ±1-year window, stored with `n_obs_window`, `n_real_window`, `share_estimated`.
Sensitivity: nearest single year instead of window median.

### 4.3 Missing data and imputation (global descriptive time series only)
- Impute only **between** two observed values (interpolation). No extrapolation.
- Maximum gap: 4 years. Minimum: 5 real (non-estimate) observations per country-variable.
- Survey-based indicators (`cr_*`, equity breakdowns) are **never** imputed to annual series.
- Every value carries a source flag: `observed` / `uis_estimate` / `our_imputed`.
- Global means: unweighted country means with **country-level bootstrap 95% CIs** (2,000 resamples). Population weighting is optional and needs UN WPP data (not loaded).
- Validation: compare our global series with UIS regional aggregates.

### 4.4 Inference conventions
- α = 0.05, two-sided unless stated. Report effect sizes with 95% CIs, not only p-values.
- Multiple testing: Holm correction within each hypothesis family.
- Standard errors clustered by country (or random effects by country) in all panel models.
- Bounded outcomes (0–100 rates): main model on percentage points for interpretability; robustness on logit-transformed outcome.

---

## 5. Variables

Type = numeric / categorical. Scale = nominal, ordinal, interval, ratio. Roles: **DV** dependent, **IV** independent, **MED** mediator, **MOD** moderator, **CONF** confounder, **TECH** technical (filter, weight, sensitivity), **DESC** descriptive only.

### 5.1 Access (UIS)

| Variable | Description | Type | Scale | Notes | Role |
|---|---|---|---|---|---|
| `rofst_1/2/3` | Out-of-school rate: primary / lower sec / upper sec age | numeric, continuous | ratio | 0–100; lower is better; annual admin data | DV (RQ trend); IV (H1, via cohort) |
| `cr_1/2/3` | Completion rate by level | numeric, continuous | ratio | 0–100; survey-based, sparse | DV (RQ trend) |
| `ger_tertiary` | Tertiary gross enrolment ratio | numeric, continuous | ratio | Can exceed 100 | DV (RQ trend) |
| `ea_upsec_25plus` | Share 25+ with at least upper secondary | numeric, continuous | ratio | Stock measure | DESC |

### 5.2 Equity (UIS)

| Variable | Description | Type | Scale | Notes | Role |
|---|---|---|---|---|---|
| `cr_x_q1`, `cr_x_q5` | Completion, poorest / richest quintile | numeric, continuous | ratio | Inputs for gaps | input |
| `cr_x_wpia` | Adjusted wealth parity index | numeric, continuous | **interval** | Bounded 0–2, symmetric around 1; no ratio statements | **DV (H2, primary measure)** |
| `cr_3_gpia`, `cr_3_lpia` | Gender / location parity | numeric, continuous | interval | | DESC |
| `gap_abs_x` | `cr_x_q5 − cr_x_q1` (pp) | numeric, continuous | interval | Can be negative | DV (H2, secondary measure) |
| `ineq_shift` | `cr_1_wpia − cr_3_wpia` | numeric, continuous | interval | Positive = inequality larger at upper sec | DESC / exploratory |
| `q5_saturated_x` | Richest quintile completion ≥ 95 | categorical, binary | nominal | MMI saturation | MOD (H2) |

### 5.3 Learning

| Variable | Description | Type | Scale | Notes | Role |
|---|---|---|---|---|---|
| `pisa_math/read/sci` | PISA country mean | numeric, continuous | **interval** | Arbitrary scale (mean 500, SD 100) | DV (H1, H3) |
| `pisa_low_math/read` | % below Level 2 | numeric, continuous | ratio | | DV (H1, H3) |
| `escs_q4_q1_gap` | Score gap, top vs bottom ESCS quarter | numeric, continuous | interval | Computed from microdata | DV (H1 gap part, H3) |
| `escs_gradient` | Score change per 1 unit ESCS | numeric, continuous | interval | | DV (H3, secondary) |
| `prof_*_prim/lowsec` | UIS minimum proficiency rates | numeric, continuous | ratio | Sparse | DESC / robustness for H1 |
| `learning_adj_cr_*` | `cr_2 × prof_x_lowsec / 100` | numeric, continuous | ratio | | DESC |
| `pisa_coverage` | Coverage Index 3: share of 15-year-olds represented | numeric, continuous | ratio | 0–1 | **MED (H1); composition adjustment (H3)** |

### 5.4 Economy, timing and groups

| Variable | Description | Type | Scale | Notes | Role |
|---|---|---|---|---|---|
| `gdp_pc_ppp` / `log_gdp_pc_ppp` | GDP per capita PPP (log in models) | numeric, continuous | ratio | Skewed → log | **CONF (H1, H2)** |
| `year`, `cycle_year` | Calendar year / PISA cycle | numeric, discrete | interval | | IV (trend models, H3) |
| `edu_level` | primary < lowsec < upsec | categorical | ordinal | | IV (H2, interaction with year) |
| `income_group` | WB income group (current) | categorical | ordinal | Current classification applied to all years | MOD (RQ trend); split stratifier |
| `region` | WB region | categorical | nominal | | DESC |
| `country_id` | Country | categorical | nominal | Grouping factor (random effect / cluster) | — |
| `post_sdg`, `covid` | Year ≥ 2015; year ∈ {2020, 2021} | categorical, binary | nominal | | CONF / sensitivity |
| `start_age`, `primary_dur` | Entry age, primary duration | numeric, discrete | ratio | Few values | input (cohort timing) |
| `tur_percentile` | Türkiye's percentile rank | categorical | **ordinal** | Distances between ranks not meaningful | DESC only |
| `expansion_rate` | OLS slope of variable on year (pp/yr) | numeric, continuous | interval | Real observations only, ≥ 5 obs | DESC / exploratory |

### 5.5 Technical

| Variable | Type | Scale | Role |
|---|---|---|---|
| `is_estimate`, `is_true_zero` | categorical, binary | nominal | TECH (sensitivity: exclude estimates) |
| `n_obs_window`, `n_real_window`, `n_obs_real` | numeric, discrete | ratio | TECH (filters, reliability flags) |
| `share_estimated` | numeric, continuous | ratio | TECH |
| `split` | categorical, binary | nominal | TECH |

### 5.6 Role decisions and their reasons

- **`pisa_coverage` is a mediator, used as a rival explanation.** Coverage rises *because* access expands, so it comes after the cause and cannot be a confounder. In H1 it represents the composition explanation (a wider tested pool lowers the mean without any change in school quality). H1's "quality decline" reading is supported **only if the direct effect remains after removing the composition path**. Controlling for coverage therefore makes H1 harder, not easier, to support.
- **GDP is a confounder** in all main models (prevailing approach). In a Marxist reading GDP would be a mediator (economic structure shapes educational expansion); this is shown in the discussion by comparing models with and without GDP (§7).
- **Roles are fixed by theory and temporal order, not by which model is significant.** The precedence check in §6.5 tests the assumed order; it does not re-assign roles.

---

## 6. Tests

### 6.1 RQ-G / RQ-T: access trends
- **Data:** `an.panel_wide`, 2000–2025; test set for confirmatory global estimates, all countries for description.
- **Model:** linear mixed model per access variable: `value ~ year + (1 + year | country_id)`; second model adds `year × income_group`.
- **Answer rule:** access is increasing if the fixed `year` slope is in the improving direction (`rofst` negative, `cr`/`ger` positive) and its 95% CI excludes 0.
- **Türkiye:** own OLS trend on real observations with 95% CI, plus `an.tur_position` descriptives (gap to OECD and UMIC means).
- **Global series:** imputed annual means with bootstrap CIs (§4.3).

### 6.2 H1: expansion and learning
- **Data:** PISA country × cycle panel (test-set countries) joined to `an.cohort_features` (stage `lower_secondary`, `rofst_2`) and GDP.
- **Outcomes:** `pisa_math`, `pisa_read` (primary); `pisa_low_*` (secondary); `escs_q4_q1_gap` (gap part).
- **Models (mixed, country random intercept, cycle fixed effects):**
  1. Total effect: `outcome ~ access + log_gdp + cycle`
  2. Direct effect: `outcome ~ access + pisa_coverage + log_gdp + cycle`
  3. Indirect (composition) effect = total − direct, 95% CI by country-cluster bootstrap (2,000 resamples).
- **Decision rules:**
  - "Average learning falls as access expands" is supported if the **direct** effect of expansion on mean scores is negative with 95% CI excluding 0 (Holm-corrected across math and reading).
  - If only the total effect is significant, the conclusion is **composition, not quality decline**.
  - "Learning gap widens" is supported if expansion has a positive effect on `escs_q4_q1_gap` with 95% CI excluding 0.
- **Robustness:** UIS `prof_*_lowsec` as outcome; window median vs nearest year; without GDP; logit outcome for `pisa_low_*`.

### 6.3 H2: wealth gap by level
- **Data:** `an.v_panel_derived`, long by level (primary, lower sec, upper sec), test-set countries, survey years only (no imputation).
- **Model:** mixed model `wpia ~ year × edu_level + log_gdp + (1 + year | country_id)`.
- **Decision rules:**
  - "Narrows at primary": primary `year` slope of WPIA is positive (toward 1) with 95% CI excluding 0.
  - "Persists at upper secondary": upper-secondary slope is smaller than the primary slope (interaction test) **and** an equivalence test (TOST) shows the upper-secondary slope lies within ±0.005 WPIA points per year (≈ 0.1 over 20 years).
  - Both conditions needed for full support; one = partial support.
- **Moderator (MMI):** add `q5_saturated × year`; MMI predicts narrowing mainly after saturation.
- **Secondary measure:** same model with `gap_abs_x`; report both, WPIA is primary.
- **Optional extension (if time allows):** survival analysis of time until `q5_saturated_3 = 1` (Kaplan-Meier; Cox model with log GDP), then test whether the upper-secondary gap starts narrowing after the saturation year.

### 6.4 H3: Türkiye
- **Data:** PISA microdata, Türkiye, 2003–2025 (domain comparability rules in §3.3).
- **Estimates per cycle:** mean score, % below Level 2, `escs_q4_q1_gap`, `escs_gradient` (PV + BRR + link error).
- **Two pre-specified estimands (both reported, neither selected by significance):**
  - **Total trend:** observed change across cycles.
  - **Composition-adjusted trend:** total trend adjusted with Türkiye's `pisa_coverage`, using the coverage coefficient estimated in H1 (model 2).
  - The difference between the two is the size of the composition effect.
- **Decision rules:**
  - "Average achievement rises": linear trend of mean score across cycles is positive with 95% CI excluding 0 (math and reading, Holm-corrected).
  - "Gap does not narrow": the trend of `escs_q4_q1_gap` is not significantly negative **and** TOST shows it lies within ±2 score points per year.
- **Context:** compare with OECD average trend; note OECD-wide declines 2018–2022.

### 6.5 Precedence check (assumption test, not a hypothesis)
- **Question:** Does expansion of access precede rising coverage (supporting the mediator assumption in H1)?
- **Method:** Random-Intercept Cross-Lagged Panel Model (RI-CLPM; Hamaker et al., 2015) on the PISA country × cycle panel, variables: cohort access (`rofst_2`, test window) and `pisa_coverage`. Software: R `lavaan` (preferred) or Python `semopy`.
- **Use of result:** reported as a check of the causal-order assumption. If the expected path (access → later coverage) is not found, H1 mediation results are reported with that caveat. **Roles are not re-assigned.**
- Known limitation: few waves per country; results are supportive evidence only.

---

## 7. Sensitivity analyses (all hypotheses)
1. Exclude UIS/national estimates (`is_estimate = 1`).
2. Nearest-year values instead of ±1-year window medians.
3. Models without GDP (also serves the Marxist reading in the discussion).
4. Logit-transformed bounded outcomes.
5. Exclude COVID years (2020–2021) where relevant.

---

## 8. Limitations to report
- SDG 4 values describe all children of an age group in a year, not the tested PISA cohort itself.
- Income group and OECD membership are current classifications applied to all years.
- Survey-based indicators are sparse and tied to national survey years.
- PISA tests only 15-year-olds enrolled in school; coverage varies strongly across countries and time.
- PISA 2015 moved to computer-based testing (mode effect relevant to Türkiye's 2015 dip).
- Country-level associations do not imply individual-level relationships (ecological fallacy).
- Small number of PISA waves limits the precedence check.

---

## 9. Out of scope
Spatial analysis and maps; Markov transition models; population-weighted global means (unless UN WPP is added later).

## 10. Outputs
- SQL scripts `sql/01–06`, notebooks per stage (`01_description`, `02_inference`, `03_modelling`), `DEVIATIONS.md`.
- Final report (PDF): executive summary first; short theory frame; methods and results as the body; theory discussion (Bourdieu, Marxist reading, human capital) at the end.

## References
Bourdieu, P. & Passeron, J.-C. (1977). *Reproduction in Education, Society and Culture.*
Bowles, S. & Gintis, H. (1976). *Schooling in Capitalist America.*
Hamaker, E. L., Kuiper, R. M. & Grasman, R. P. P. P. (2015). A critique of the cross-lagged panel model. *Psychological Methods*, 20(1), 102–116.
Holtz-Eakin, D., Newey, W. & Rosen, H. S. (1988). Estimating vector autoregressions with panel data. *Econometrica*, 56(6), 1371–1395.
Lucas, S. R. (2001). Effectively maintained inequality. *American Journal of Sociology*, 106(6), 1642–1690.
Raftery, A. E. & Hout, M. (1993). Maximally maintained inequality. *Sociology of Education*, 66(1), 41–62.

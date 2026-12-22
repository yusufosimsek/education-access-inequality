# Hypothesis Tests Report (Confirmatory)
## Education Access & Inequality Analytics: SDG 4, 2000–2025

**Author:** Yusuf Onur Şimşek
**Date:** 22 December 2026
**Stage:** 4 of 4 (H1–H3, test set and Türkiye)
*[Türkçe sürüm](04_hypotheses_report.tr.md) · [Stage 1](01_descriptive_report.en.md) · [Stage 2](02_bivariate_report.en.md) · [Stage 3](03_timeseries_report.en.md)*

---

## Summary

This report tests the project's three hypotheses under rules recorded before the analysis. **H1 is not supported:** across 42 test-set countries, wider access to lower secondary education is not associated with a significant deterioration in average PISA scores, in the share of low performers or in the rich–poor score gap; some sensitivity analyses even show reading improving as access widens. **H2 is partly supported:** wealth parity in completion rises significantly at primary level; at upper secondary, proportional parity also rises, but more slowly, while the absolute gap widens. **H3 gives a mixed result:** Türkiye's mathematics mean rose by about 1.7 points a year over 2003–2025, but this finding depends on the 2025 cycle; the rise in reading is not significant. It could not be reliably shown that the socioeconomic gap fails to narrow; in reading, the data point towards narrowing.

---

## 1. Method

**Confirmatory analysis.** The hypotheses and decision rules were written and committed to [`docs/analysis_plan.md`](../docs/analysis_plan.md) and [`docs/stage4_plan.md`](../docs/stage4_plan.md) before any analysis. H1 and H2 were tested on the test set, H3 on all of Türkiye's cycles. Every deviation from the plan is recorded in [`DEVIATIONS.md`](../DEVIATIONS.md), together with whether results had been seen (Section 6).

**Data.**
- **PISA:** Country means and shares of low performers (below Level 2) were computed from the student files, using all plausible values and 80 replicate weights. All reproduced means match the PISA Data Explorer and OECD's published values exactly (2003–2022: 374 values; 2025: 37 countries).
- **Rich–poor gap:** In each country and cycle, students were split into four groups by the ESCS (economic, social and cultural status) index, and the score gap between the top and bottom quarter (Q4 − Q1) was computed.
- **Coverage index (Coverage Index 3):** the share of a country's total population of 15-year-olds that the PISA sample represents.
- **Access:** derived from the lower-secondary out-of-school rate of the cohort that sat PISA (access = 100 − out-of-school rate).
- **Wealth parity (H2):** the adjusted wealth parity index for completion (WPIA); 1 means full parity, 0 means the poorest do not complete at all.

**Common rules.** The significance level is 0.05. Holm correction is applied within each hypothesis family. Following the project rule, the model-based confidence interval is used when residuals are accepted as normal, and a country-cluster bootstrap interval (2,000 resamples) otherwise. Science is reported descriptively only, because its trend starts in 2006.

---

## 2. H1: Does learning fall as access expands?

**Hypothesis:** As access expands, average learning falls and the learning gap widens.

**Sample:** 42 test-set countries with PISA data, 2003–2025 (192–197 country-cycles; on average 4–5 cycles per country).

**Model.** Mixed model with a country random intercept and cycle fixed effects. Access and coverage are split into each country's own mean and the deviation from it. **The tested quantity is the within-country effect:** how a country's outcomes change when its access rises relative to its own level. Two models are compared: the total effect (M1) and the direct effect that remains once coverage is controlled (M2).

![Figure X. Within-country effect of access to lower secondary education](../figures/fig_x_h1_access_effects.png)

| Family | Outcome | Model | Effect (per 10-point rise in access) | 95% CI | Holm p | Decision |
|---|---|---|---|---|---|---|
| H1-A | Mathematics mean | M2 | −2.4 points | [−12.1; 7.3] | 0.673 | Not supported |
| H1-A | Reading mean | M2 | +5.3 points | [−5.5; 16.1] | 0.673 | Not supported |
| H1-B | Mathematics, below Level 2 | M2 | +1.0 points | [−3.0; 4.6]* | 0.606 | Not supported |
| H1-B | Reading, below Level 2 | M2 | −2.4 points | [−6.1; 1.3] | 0.415 | Not supported |
| H1-C | Mathematics Q4 − Q1 gap | M1 | −0.4 points | [−8.4; 7.6] | 1.000 | Not supported |
| H1-C | Reading Q4 − Q1 gap | M1 | −1.3 points | [−9.4; 6.8] | 1.000 | Not supported |

*\* Bootstrap interval, because residuals were not accepted as normal.*

![Figure Y. Within-country change in access and in scores](../figures/fig_y_h1_within_scatter.png)

**Interpretation.** In none of the six tests is wider access associated with a significant deterioration in learning. The direction of the effects is not consistent either: slightly down for the mathematics mean, slightly up for reading. Confidence intervals are wide (about ±10 points per 10-point rise in access), so the result should be read not as "there is no effect" but as **"a decline cannot be shown with these data"**.

**Sensitivity analyses.** When access is measured by the lower-secondary completion rate, reading turns **significant in the opposite direction**: a 10-point rise in completion goes with a 12.7-point rise in the reading mean and a 4.2-point fall in the share of students below Level 2. In the model that does not split access and coverage into within- and between-country parts, the share of reading low performers is also significant in the opposite direction (−3.8 points [−7.0; −0.5], Holm p = 0.044). The other sensitivity analyses do not change the main decision.

**Coverage and composition.** Contrary to expectation, the within-country coefficient of coverage is **positive**: a 1-point rise in coverage goes with a 0.82-point rise in the mathematics mean and 0.77 in reading. In other words, widening the tested population did not lower the means; countries that expanded coverage also raised their scores. The composition (indirect) effect therefore does not point towards lower means and is not significant (mathematics +3.7 [−0.7; 9.5]; reading +3.5 [−0.6; 7.2]).

**Precedence check.** H1 assumes that coverage is a consequence of expanding access. This was tested with an RI-CLPM, which examines which variable's change comes first (33 countries). The expected path "access (t) → coverage (t+1)" was not found (−0.02 [−0.45; 0.42], p = 0.93), while the reverse direction is significant. This weakens the treatment of coverage as a mediator in H1; since H1's main result is non-significant anyway, the decision does not change.

![Figure ZE. Precedence check: cross-lagged paths](../figures/fig_ze_precedence_paths.png)

---

## 3. H2: Does the wealth gap narrow at primary and persist at upper secondary?

**Hypothesis:** The wealth gap in completion narrows at primary level but persists at upper secondary and above.

**Sample:** 59 test-set countries with household-survey data, 2000–2024; survey years only, no imputation.

**Model:** WPIA ~ year × level + log GDP, with a country random intercept and slope.

![Figure Z. Wealth parity in completion, by level](../figures/fig_z_h2_wpia_trends.png)

| Test | Estimate (WPIA/year) | 95% CI | p | Decision |
|---|---|---|---|---|
| H2-A: primary slope | +0.0055 | [0.0029; 0.0082] | < 0.001 (Holm) | **Gap narrowing** |
| H2-B: upper-secondary slope − primary slope | −0.0024 | [−0.0049; 0.0000] | 0.055 (Holm) | Not significant |
| H2-C: upper-secondary slope, equivalence (TOST, ±0.005) | +0.0031 | 90% CI [0.0008; 0.0054] | 0.084 | Equivalence not shown |

![Figure ZA. Slopes by level and the equivalence bound](../figures/fig_za_h2_slopes_tost.png)

**Interpretation.** At primary level wealth parity rises by 0.0055 a year, about 0.11 over 20 years. The first half of the hypothesis is confirmed. At upper secondary, the parity index also rises significantly (+0.0031 a year). The equivalence test (TOST) asks whether the slope is practically zero; because the upper-secondary slope does not stay within ±0.005, "the gap persists at upper secondary" could not be shown. That upper secondary improves more slowly than primary is borderline (p = 0.055); it becomes significant in the model without GDP and when 2020–2021 are excluded. The hypothesis is **partly** supported.

**Secondary measure: the absolute gap.** When the same model uses the percentage-point gap in completion between the richest and poorest quintiles, the picture changes. At primary level the absolute gap **narrows** by 0.46 points a year, while at upper secondary it **widens** by 0.56 points a year (both significant). Rising proportional parity together with a widening absolute gap points to an expansion in which the poor improve from a low base while the rich keep improving too. At upper secondary, the average WPIA is still 0.29: the poorest young people complete upper secondary at about a third of the rate of the richest.

**Saturation (MMI).** Maximally Maintained Inequality (MMI) predicts that inequality declines only once the top group is saturated. In the data, rising parity is concentrated in observations where the richest group is not yet saturated (completion < 95%); in saturated observations the slope is close to zero. Because WPIA is already close to 1 after saturation, this may also be a ceiling effect; MMI's prediction cannot be tested directly with these data.

---

## 4. H3: Does Türkiye's achievement rise while the socioeconomic gap does not narrow?

**Hypothesis:** In Türkiye, average achievement rises while the socioeconomic achievement gap does not narrow.

**Data:** Türkiye's 8 PISA cycles, 2003–2025. Trends are estimated by regression weighted by each cycle's standard error and the between-cycle linking error (8 observations, df = 6).

![Figure ZB. Türkiye's PISA means, 2003–2025](../figures/fig_zb_h3_mean_trends.png)

| Family | Domain | Slope (points/year) | 95% CI | Holm p | Decision |
|---|---|---|---|---|---|
| H3-A: achievement rises | Mathematics | +1.66 | [0.43; 2.90] | 0.033 | **Supported** |
| H3-A: achievement rises | Reading | +0.93 | [−0.92; 2.79] | 0.265 | Not supported |

**Achievement trend.** The mathematics mean rose from 423 in 2003 to 462 in 2025; this gain of about 1.7 points a year is significant. In reading, the rise is not significant. The mathematics finding is fragile: without the 2025 cycle the slope becomes non-significant (+1.50 [−0.18; 3.18]).

**Coverage-adjusted trend.** H1 found a positive within-country coefficient of coverage. Türkiye's coverage rose from 36% in 2003 to 74% in 2022. Removing the change expected with this rise in coverage, using that coefficient, leaves slopes that cannot be distinguished from zero: mathematics +0.72 [−0.72; 2.16], reading +0.07 [−1.97; 2.11]. Türkiye's gain thus largely matches what the cross-country pattern predicts for a country that expanded coverage this much. This is a reading of where the gain comes from, not evidence of a decline.

![Figure ZC. Socioeconomic gap in Türkiye (Q4 − Q1)](../figures/fig_zc_h3_escs_gap.png)

| Family | Domain | Slope (points/year) | 90% CI | Raw p | Holm p | Decision |
|---|---|---|---|---|---|---|
| H3-B: gap does not narrow | Mathematics | −0.37 | [−2.05; 1.32] | 0.687 | 0.687 | Inconclusive |
| H3-B: gap does not narrow | Reading | −1.06 | [−1.87; −0.25] | 0.043 | 0.087 | Supported by the plan's rule (fragile) |

**Socioeconomic gap.** The decision rule has two conditions: the slope must not be significantly negative **and** its 90% CI must lie within ±2 points a year (equivalence test). In mathematics, the lower end of the interval is −2.05, so equivalence is missed by a very small margin; the result is inconclusive.

In reading, the plan's rule is met, but the decision is fragile and must be read with care. The raw test shows the gap **narrowing significantly** by 1.06 points a year (p = 0.043); it is the Holm correction that turns the decision towards "does not narrow". Holm is designed to guard against false positives; here, where the hypothesis rests on a non-significant result, the correction makes it easier to support the hypothesis. This is a weakness in the plan's design, and the rule was not changed after results were seen. Without 2015, the reading gap narrows significantly (−1.20 [−1.86; −0.55]). The evidence in reading therefore points, contrary to the hypothesis, towards a narrowing gap.

**H3 as a whole.** Achievement rises in mathematics, but this finding depends on 2025; there is no significant rise in reading. There is no reliable evidence that the socioeconomic gap fails to narrow. H3 gives a **mixed** result.

![Figure ZD. Türkiye and the OECD average, with the coverage index](../figures/fig_zd_h3_context.png)

**Context.** The OECD average fell over the same period (mathematics: 502 in 2003, 469 in 2025). Türkiye's distance to the OECD average shrank from 79 to 8 points in mathematics and from 56 points to below zero in reading; in 2025 Türkiye is 6 points above the OECD average in reading. A large part of this convergence comes from the fall in the OECD average.

---

## 5. Overall assessment

| Hypothesis | Decision | Key evidence |
|---|---|---|
| H1: learning falls as access expands | **Not supported** | None of six tests significant; some sensitivity analyses in the opposite direction |
| H2: wealth gap narrows at primary, persists at upper secondary | **Partly supported** | Proportional parity rises at primary; it also rises at upper secondary, more slowly; the absolute gap widens at upper secondary |
| H3: Türkiye's achievement rises, the gap does not narrow | **Mixed** | Rise in mathematics (depends on 2025); a non-narrowing gap could not be shown; reading points to narrowing |

**Theoretical assessment.** Bourdieu and Passeron's reproduction thesis predicts that educational expansion will preserve class inequality in new forms. The findings support the thesis only in part. In proportional terms there is clear convergence at primary and slow convergence at upper secondary, and Türkiye's socioeconomic gap in reading tends to narrow. Yet the widening absolute gap at upper secondary, and the fact that the poorest young people complete upper secondary at only a third of the rate of the richest, fit the Effectively Maintained Inequality (EMI) argument that inequality moves up to higher levels. The common concern that quality falls as access widens is not confirmed by these data; as the human capital view would predict, access and learning appear to have risen together.

---

## 6. Deviations from the plan

| No | Change | Results seen? |
|---|---|---|
| D20 | Country Q4 − Q1 gaps and 2025 means and low-performer shares computed from student files (the Data Explorer has no ESCS grouping and no 2025 data) | No |
| D21 | Refugee sensitivity covariate taken as log(1 + UNHCR refugees) (no population data loaded) | No |
| D22 | Normality rule applied to mixed-model residuals; bootstrap CI primary when residuals are not accepted as normal | No |
| D23 | Low-performer shares taken from microdata in all cycles (Data Explorer values are integer-rounded); Panama 2009 dropped (does not match OECD); H3 linking-error reference 2025; new sensitivity analysis for observations with more than 10% missing ESCS | No (after data validation, before any model) |
| D24 | logit(WPIA) sensitivity skipped (WPIA is 0 or above 1 in some observations); Türkiye's 2025 low-performer share added to the descriptive series | Yes; changes no decision |

---

## 7. Limitations

- H1 rests on 42 countries with 4–5 cycles each on average; power is limited and confidence intervals are wide.
- Within-country associations are not causal effects. The precedence check did not support the assumption that coverage follows access.
- PISA tests only enrolled 15-year-olds; the coverage index measures this and carries measurement error itself.
- Türkiye's trends rest on 8 cycles. In 2015 testing moved from paper to computer; in 2025 open education schools and vocational training centres were not in the sampling frame. These cycles are excluded only in sensitivity analyses.
- In H3-B's decision rule, the Holm correction makes it easier to support the "gap does not narrow" hypothesis. This is stated openly; the rule was not changed.
- The ESCS scale changed in 2015. The quartile gap relies on within-country ranking and is largely unaffected; the ESCS slope is comparable only for 2012–2022 and is reported descriptively.
- UNESCO revised Türkiye's 2023 values in its November 2026 release (D19); the 2024 value suggests the 2023 jump seen in stage 3 was a one-year measurement artefact. The analyses use the pre-specified February 2026 release.

---

## Appendix A. Measures used

| Measure | Explanation |
|---|---|
| **Within-country effect** | How the outcome changes when a variable departs from the country's own average. It removes lasting differences between countries (for example, rich versus poor countries) from the estimate. |
| **Total and direct effect** | The total effect is the whole effect of access on the outcome. The direct effect is what remains once coverage is controlled. The difference is the indirect (composition) effect. |
| **Coverage index (Coverage Index 3)** | The share of a country's total population of 15-year-olds that the PISA sample represents. |
| **Q4 − Q1 gap** | The difference in mean scores between students in the top and bottom quarter of the ESCS index. |
| **WPIA** | Adjusted wealth parity index for completion. 1 means full parity; values towards 0 mean inequality against the poor. |
| **TOST (two one-sided tests)** | An equivalence test showing that an effect lies within a pre-set bound, i.e. is practically negligible. Equivalence is shown when the 90% CI lies inside the bound. |
| **Linking error** | Extra uncertainty from linking PISA scales across cycles; added to the standard error in between-cycle comparisons. |
| **RI-CLPM** | Random-intercept cross-lagged panel model. It separates lasting differences between countries and examines which variable's change comes first. |
| **Bootstrap CI** | A confidence interval from resampling countries (2,000 times); it does not assume normality. |
| **Holm correction** | The p-values of a family are sorted from smallest to largest; the smallest is multiplied by the number of tests, the second by one less, and so on. |
| **MMI / EMI** | Maximally Maintained Inequality: inequality does not decline until the top group is saturated. Effectively Maintained Inequality: after saturation, inequality moves to higher levels or to quality. |

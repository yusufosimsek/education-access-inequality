# Time-Series Inference Report (Confirmatory)
## Education Access & Inequality Analytics: SDG 4, 2000–2025

**Author:** Yusuf Onur Şimşek
**Date:** 18 December 2026
**Stage:** 3 of 4 (time-series inference, test set)
*[Türkçe sürüm](03_timeseries_report.tr.md) · [Stage 1 report](01_descriptive_report.en.md) · [Stage 2 report](02_bivariate_report.en.md)*

---

## Summary

This report tests the question "Is access to education increasing over time?" on the 107 countries of the held-out test set, using rules recorded before the analysis. Over 2000–2025, six of the seven access indicators improved significantly. Completion rates rose by about 0.6–0.9 points per year, tertiary enrolment by about 0.9 points, and the upper-secondary out-of-school rate fell by about 0.5 points per year. Small as these yearly changes look, they add up to a 15–22-point rise in completion rates over the period. Progress has, however, slowed since 2015: the yearly gain in primary completion fell from 0.86 to 0.16 points, and the decline in lower- and upper-secondary out-of-school rates has almost stopped. Trends differ across income groups only at primary level; because high-income countries have reached saturation there, progress is concentrated in low- and lower-middle-income countries. In Türkiye, access to upper secondary and tertiary education grew significantly faster than in the upper-middle-income group. Completion rates also point upwards, but with only five observations the difference from the group cannot be confirmed.

---

## 1. Method

**Confirmatory analysis.** Unlike stage 2, the tests in this stage are confirmatory: the questions and decision rules were written and committed to [`docs/stage3_plan.md`](../docs/stage3_plan.md) before any analysis, and the tests were run on the test set, whose results had never been seen. Every change made after results were seen is recorded with its reason in [`DEVIATIONS.md`](../DEVIATIONS.md) (Section 8).

**Data set.** The 107 test-set countries, 2000–2025. Depending on the indicator, 77–98 countries and 557–1,807 country-year observations were used. Out-of-school rates and tertiary enrolment are annual series in which short gaps were filled by interpolation; completion rates come from household surveys and were not filled (median of 5 observations per country).

**Indicators.** Out-of-school rate (primary, lower secondary, upper secondary), completion rate (primary, lower secondary, upper secondary) and gross tertiary enrolment ratio. Because the indicators are very highly correlated, each model uses a single indicator.

**Models.**
- **M1 (main model):** Fractional logit GEE. Suited to rates between 0 and 1, the model treats the years of a country as a cluster and adjusts standard errors accordingly. Results are reported as the **average marginal effect (AME)**, the change in percentage points per year.
- **M2 (reference):** Linear mixed model with a country-specific starting level and slope. Because tertiary enrolment can exceed 100, M2 is the main model for this indicator.
- **M3 (break):** Piecewise model allowing the slope to change in 2015 (start of the SDG period).
- **M4 (income group):** M1 with a time × income group interaction.

**Multiple testing.** The three main questions form three Holm families: global trend (TS-A), 2015 break (TS-B) and difference across income groups (TS-C), each with seven tests. The significance level is 0.05.

**Normality.** M1 does not assume normality. M2 residuals were not accepted as normal for any of the seven indicators (Kolmogorov-Smirnov p < 0.001, kurtosis 4.5–22.8). Following the project rule, the main decision for tertiary enrolment rests on the non-parametric sign test, with M2 given as supporting evidence. For the other indicators, M2 is only a reference.

---

## 2. Is access increasing over time? (TS-A)

![Figure Q. Estimated trends of the access indicators, test set](../figures/fig_q_predicted_trends.png)

| Indicator | Countries | Yearly change (AME, points) | 95% CI | Holm p | Decision |
|---|---|---|---|---|---|
| Out of school, primary | 98 | −0.15 | [−0.27; −0.02] | 0.021 | Improving |
| Out of school, lower secondary | 94 | −0.13 | [−0.27; +0.01] | 0.064 | No significant trend |
| Out of school, upper secondary | 96 | −0.48 | [−0.63; −0.34] | < 0.001 | Improving |
| Completion, primary | 77 | +0.62 | [+0.48; +0.75] | < 0.001 | Improving |
| Completion, lower secondary | 77 | +0.82 | [+0.67; +0.98] | < 0.001 | Improving |
| Completion, upper secondary | 81 | +0.89 | [+0.73; +1.05] | < 0.001 | Improving |
| Tertiary enrolment | 97 | +0.88 | [+0.66; +1.11] | < 0.001 | Improving |

*For out-of-school rates a negative value means improvement. The tertiary estimate comes from M2; by the sign test, 93% of countries have a positive slope (Holm p < 0.001, median Theil-Sen slope +0.61 points per year).*

![Figure R. Average marginal effects and 95% confidence intervals](../figures/fig_r_ame_forest.png)

**Interpretation.** Access improved significantly on six of the seven indicators. Growth is faster at higher levels: upper-secondary completion and tertiary enrolment rose by about 0.9 points a year, while the primary out-of-school rate fell by only 0.15 points a year. An important reason is that in many countries the primary out-of-school rate is already close to zero. The decline at lower secondary is borderline.

---

## 3. Did progress change after 2015? (TS-B)

![Figure S. Yearly change before and after 2015](../figures/fig_s_piecewise_slopes.png)

| Indicator | 2000–2014 (points/yr) | 2015–2025 (points/yr) | Holm p | Decision |
|---|---|---|---|---|
| Out of school, primary | −0.29 | +0.11 | 0.055 | No difference (borderline) |
| Out of school, lower secondary | −0.33 | +0.20 | 0.013 | **Slowed** |
| Out of school, upper secondary | −0.71 | −0.11 | 0.045 | **Slowed** |
| Completion, primary | +0.86 | +0.16 | < 0.001 | **Slowed** |
| Completion, lower secondary | +0.95 | +0.61 | 0.627 | No difference |
| Completion, upper secondary | +0.91 | +0.85 | 0.850 | No difference |
| Tertiary enrolment | +0.98 | +0.70 | 0.055 | No difference (borderline) |

**Interpretation.** In all three significant indicators, progress slowed after 2015; no indicator accelerated. Post-2015 slopes of the out-of-school rates cannot be distinguished from zero, which means that progress at the basic levels has in practice stopped. This confirms on the test set the stage 1 pattern that most progress happened before 2008. Upper-secondary completion is the only indicator that keeps rising without slowing. The start of the SDG period did not bring an acceleration in access.

---

## 4. Do income groups progress at different speeds? (TS-C)

![Figure T. Estimated trends by income group](../figures/fig_t_income_trends.png)

| Indicator | Wald χ² (df = 3) | Holm p | Low | Lower-middle | Upper-middle | High |
|---|---|---|---|---|---|---|
| Out of school, primary | 13.42 | 0.023 | −0.77 | −0.38 | +0.07 | +0.01 |
| Out of school, lower secondary | 10.03 | 0.091 | −0.56 | −0.44 | +0.10 | −0.08 |
| Out of school, upper secondary | 0.70 | 0.955 | −0.62 | −0.54 | −0.54 | −0.37 |
| Completion, primary | 15.35 | 0.011 | +0.88 | +0.93 | +0.55 | +0.07 |
| Completion, lower secondary | 4.22 | 0.955 | +0.73 | +1.10 | +0.86 | +0.26 |
| Completion, upper secondary | 3.93 | 0.955 | +0.44 | +1.04 | +1.08 | +0.51 |
| Tertiary enrolment | 3.60 | 0.955 | +0.52 | +0.65 | +1.13 | +0.94 |

*The income-group columns give each group's yearly change (AME, points per year).*

**Interpretation.** Trends differ across income groups only at primary level. There, low- and lower-middle-income countries progress quickly while slopes in upper-middle- and high-income countries are close to zero. This is a **ceiling effect** rather than a convergence process: primary completion in high-income countries is above 97%, so there is no room left to grow. At higher levels, all income groups progress at similar speeds. The level gaps in the figure are largely preserved over the period; for example, upper-secondary completion in low-income countries in 2025 has not reached the level of high-income countries in 2000.

---

## 5. Country-level trends and robustness

![Figure U. Direction and significance of within-country trends (Mann-Kendall)](../figures/fig_u_country_trends_mk.png)

Each country's own trend was examined with the non-parametric Mann-Kendall test. For completion rates and tertiary enrolment, 49–75% of countries show significant improvement, and no country shows a decline in upper-secondary completion. The picture for out-of-school rates is more mixed: the rate **rose** significantly in 24% of countries at primary and 17% at lower secondary.

| Check | Result |
|---|---|
| M2 (mixed model) | Same direction for all seven indicators; confidence intervals overlap with M1 |
| AR(1) working correlation | Same decisions except lower-secondary out-of-school (already non-significant) |
| Real observations only | Improvement in primary out-of-school becomes non-significant (−0.11, Holm p 0.42); others unchanged |
| Leave-one-country-out | For primary out-of-school, removing Burkina Faso raises Holm p to 0.052; for lower secondary, removing any of eight countries changes the decision; for the other indicators no single country changes the decision |
| Sign test | Improving countries form a significant majority on all seven indicators (62–95%) |

**Interpretation.** The upper-secondary, completion and tertiary findings are robust to all checks. The improvement in the primary out-of-school rate is fragile: it depends on interpolated years and on a single country. At lower secondary the main model is non-significant, yet most countries show a small improvement; the average effect is too small to reach significance.

---

## 6. Türkiye

Türkiye was analysed regardless of the country split. For each indicator, a linear regression on year was fitted, using autocorrelation-robust (HAC) standard errors when there are at least 15 observations and classical standard errors otherwise (D15).

![Figure V. Türkiye's access indicators and the upper-middle-income trend](../figures/fig_v_turkiye_trends.png)

| Indicator | n | Yearly change (points) | 95% CI | Holm p | Decision |
|---|---|---|---|---|---|
| Out of school, primary | 11 | −0.04 | [−0.16; +0.09] | 0.511 | No significant trend |
| Out of school, lower secondary | 11 | −0.08 | [−0.15; −0.01] | 0.144 | No significant trend |
| Out of school, upper secondary | 23 | −2.08 | [−2.26; −1.90] | < 0.001 | Improving |
| Completion, primary | 5 | +0.42 | [−0.00; +0.85] | 0.151 | No significant trend |
| Completion, lower secondary | 5 | +1.33 | [−0.03; +2.70] | 0.151 | No significant trend |
| Completion, upper secondary | 5 | +1.43 | [+0.51; +2.34] | 0.079 | No significant trend |
| Tertiary enrolment | 23 | +5.30 | [+4.55; +6.04] | < 0.001 | Improving |

A non-significant result for completion rates does not mean there was no increase; all three rates point upwards, but five survey observations (df = 3) are not enough to confirm a trend. At primary and lower secondary, out-of-school rates are below 1%, leaving no room to fall.

**2015 break.** Only the two indicators with at least four observations in each period could be tested. The decline in the upper-secondary out-of-school rate slowed from −2.40 to −1.31 points a year (p < 0.001); since the rate has fallen to 6%, this is largely a floor effect. The tertiary slope did not change (p = 0.44).

**Comparison with the upper-middle-income group.**

![Figure W. Slope difference between Türkiye and the upper-middle-income group](../figures/fig_w_turkiye_vs_umic.png)

| Indicator | Difference (points/yr) | 95% CI | Result |
|---|---|---|---|
| Out of school, upper secondary | −1.54 | [−1.86; −1.22] | Türkiye improves faster |
| Tertiary enrolment | +4.17 | [+3.31; +5.03] | Türkiye improves faster |
| Out of school, lower secondary | −0.18 | [−0.35; −0.00] | Türkiye faster (borderline) |
| Out of school, primary | −0.11 | [−0.30; +0.09] | Difference uncertain |
| Completion, primary | −0.13 | [−0.65; +0.40] | Difference uncertain |
| Completion, lower secondary | +0.47 | [−0.96; +1.90] | Difference uncertain |
| Completion, upper secondary | +0.35 | [−0.63; +1.32] | Difference uncertain |

*Difference = Türkiye slope − upper-middle-income AME. A negative difference for out-of-school rates and a positive one for the other indicators means Türkiye improves faster. These comparisons are descriptive.*

**Interpretation.** Türkiye stands apart from the upper-middle-income group mainly at upper secondary and tertiary level: the upper-secondary out-of-school rate fell about four times as fast as in the group, and tertiary enrolment rose about five times as fast. The lower-secondary difference is borderline and comes from the group's flat slope rather than from Türkiye's speed. For completion rates, the difference is uncertain because Türkiye has only five observations.

**2023 data.** From 2022 to 2023, tertiary enrolment fell from 127.6 to 105.9 (8.7 standard deviations outside earlier yearly changes), the upper-secondary out-of-school rate moved from 6.0% to 0.8% and the lower-secondary rate from 0.10% to 0.87%. These jumps are thought to stem from a change in measurement or population estimates, but this cannot be verified because the UIS metadata file was not available. Excluding 2023 makes only the lower-secondary out-of-school trend significant (Holm p 0.002); no other decision changes.

> **Note (stage 4):** The UIS metadata file holds only a source note for Türkiye's 2021–2024 values and no note on a change of method. However, UNESCO's November 2026 release revises the 2023 values (tertiary 109.5; upper-secondary out-of-school rate 0.12%), and in 2024 the upper-secondary out-of-school rate returns to 6.6%. This suggests the 2023 jump was a one-year measurement artefact. The analyses keep using the pre-specified February 2026 release (D19).

---

## 7. Overall assessment

| Finding | Support | Basis |
|---|---|---|
| Access grew over 2000–2025 (completion, upper secondary, tertiary) | Very strong | Sections 2 and 5; robust to all checks |
| The primary out-of-school rate fell | Weak | Sections 2 and 5; sensitive to real observations and a single country |
| Progress slowed after 2015 | Strong | Section 3; significant for three indicators, none accelerated |
| Trends differ across income groups only at primary (ceiling effect) | Strong | Section 4 |
| Level gaps between income groups persist | Descriptive | Figure T |
| Türkiye progressed faster than its group at upper secondary and tertiary | Very strong | Section 6 |
| Completion rates are rising in Türkiye | Consistent direction, not confirmed | Section 6; 5 observations |

**Answers to the research questions.** For the global question (RQ-G), the answer is **yes**: on the test set, most access indicators improved significantly and robustly. This improvement has not kept its pace, however, and has come to a near halt at the basic levels since 2015. For the Türkiye question (RQ-T), the answer is also **yes**: access to upper secondary and tertiary education both rose significantly and progressed clearly faster than in the upper-middle-income group.

Read together with the stage 2 inequality findings, these results show that access keeps expanding but that progress is increasingly concentrated at higher levels. How the expansion of access affects inequality and learning (H1–H3) will be tested in stage 4.

---

## 8. Deviations from the plan

Changes made before or after seeing results are recorded in detail in [`DEVIATIONS.md`](../DEVIATIONS.md):

| No | Change | Results seen? |
|---|---|---|
| D12 | AIC/QIC are not compared between GEE and the mixed model; M2 is a reference only | No |
| D13 | M2 estimated on the percentage scale instead of 0–1 because of convergence failure (estimates are unaffected) | M1 seen, M2 not seen |
| D14 | ρ in the AR(1) model estimated by grid search because the default method failed | No |
| D15 | Small-sample rule for Türkiye: classical standard errors if n < 15; at least 4 observations in each period for the piecewise model | Yes; the rule is based on sample size, not on the direction of results |
| D16 | Türkiye–group comparison based on the slope difference and its confidence interval instead of the point estimate | Yes |
| D17 | Because M2 residuals are not normal, the main decision for tertiary enrolment rests on the sign test | Yes; the decision did not change |

---

## 9. Limitations

- Completion rates come from household surveys, so there are few observations per country (median 5); in Türkiye this prevents trends from being confirmed.
- About 30% of out-of-school observations are UIS estimates and 8–10% are interpolated in this study; the primary-level finding is sensitive to these values.
- Means are unweighted and describe the typical country; the weight of populous countries is not reflected.
- Income groups use current classifications for all years.
- The 2015 break is a single, theoretically chosen point; a break in another year (for example 2008) is not ruled out.
- The source of the jump in Türkiye's 2023 data could not be verified from the metadata; UNESCO's later release suggests it was a one-year artefact (see the note in Section 6).

---

## 10. Next steps

1. **Check:** Verify the source of Türkiye's 2022–2023 change with the UIS metadata file.
2. **Stage 4:** Test H1–H3 on the test set. H1 (access and learning) will use PISA student data, the coverage index and two World Bank indicators (`SE.PRM.DURA`, `SM.POP.REFG`); H2 wealth-quintile trends; and H3 Türkiye's PISA data.
3. **Final report:** A combined English and Turkish report bringing together the findings of all four stages.

---

## Appendix A. Measures used

| Measure | Explanation |
|---|---|
| **GEE (generalised estimating equations)** | A model that treats repeated observations from the same unit (country) as a cluster. It describes the dependence between observations with a working correlation structure and computes robust standard errors. It does not assume normality. |
| **Fractional logit** | A logit-link model for rates between 0 and 1; it keeps predictions within that range. |
| **Exchangeable and AR(1) correlation** | Exchangeable assumes the same correlation between all years of a country. AR(1) assumes that nearby years are more alike than distant ones. |
| **AME (average marginal effect)** | Because a logit coefficient cannot be read directly, the average over all observations of the change in the rate produced by one year. Its unit is percentage points per year. |
| **Linear mixed model** | A model that gives each country a random effect for its own starting level and slope. |
| **Piecewise model** | A model that lets the slope change at a given point (here 2015). The slope difference (β_post) shows the change in speed between the two periods. |
| **Wald test** | Tests whether several coefficients are jointly zero; used here to test in one step whether the slopes of the four income groups are equal. |
| **Mann-Kendall test** | A rank-based, non-parametric test of whether a single series rises or falls steadily over time. |
| **Theil-Sen slope** | The median of the slopes between all pairs of points; a slope estimate robust to outliers. |
| **Sign test** | Tests whether the share of countries whose slope points towards improvement differs significantly from one half. |
| **HAC (Newey-West) standard error** | A standard error that allows the errors of consecutive years to be correlated. Because it artificially narrows confidence intervals in small samples, it was used only when n ≥ 15. |
| **Leave-one-country-out** | Removing each country in turn to check whether a result depends on a single country. |
| **Holm correction** | The p-values of a family are sorted from smallest to largest; the smallest is multiplied by the number of tests, the second by one less, and so on. |

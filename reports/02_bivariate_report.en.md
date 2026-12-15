# Bivariate Inferential Analysis Report (Exploratory)
## Education Access & Inequality Analytics: SDG 4, 2000–2025

**Author:** Yusuf Onur Şimşek
**Date:** 15 December 2026
**Stage:** 2 of 4 (bivariate inferential analysis, exploratory)
*[Türkçe sürüm](02_bivariate_report.tr.md) · [Stage 1 report](01_descriptive_report.en.md)*

---

## Summary

This report tests the patterns seen in the descriptive analysis with bivariate tests on the exploration set. The strongest finding is that wealth inequality grows with education level: the completion gap between the richest and poorest 20% rises steadily from primary to upper secondary, and relative inequality is larger at upper secondary than at primary in every one of the 57 countries examined. The share of countries where the richest quintile has reached full completion (saturation) rises with income, and the saturation threshold moves one income step up at each level. The poor catch up quickly at primary, but there is no convergence at upper secondary. The absolute wealth gap at upper secondary has an inverted-U relationship with GDP per capita, peaking at around 5,500 dollars (PPP). These patterns are consistent with the predictions of Maximally Maintained Inequality (MMI). Girls are ahead of boys at every level, and the gender gap varies more among the poorest households. The relationship between progress in access and learning outcomes could not be tested at this stage for lack of observations.

All findings are **exploratory**. Hypothesis tests (H1–H3) will be run on the test set in stage 4.

---

## 1. Method

**Exploratory vs confirmatory analysis.** This stage is inferential: it uses p-values, confidence intervals and hypothesis tests. However, some of the tests build on patterns noticed in the descriptive analysis and are run on the exploration set. The findings therefore suggest new hypotheses but do not confirm them. Confirmatory tests of the pre-registered hypotheses (H1–H3) will be run on the test set, whose results have not yet been seen.

**Data set.** All analyses use the exploration set only (110 countries). For wealth-disaggregated indicators, 55–58 countries have data depending on the test.

**Unit of analysis.** Observations from different years of the same country are not independent, so each country is represented by a single value: the 2015–2025 period median for level questions, and the linear slope based on at least five real observations for change questions.

**Test selection.** Normality was judged on the quantity each test actually uses (group distributions, differences or slopes), in three steps: the Kolmogorov-Smirnov test, whether skewness and kurtosis fall within ±3, and the shape of the distribution together with the central limit theorem. Where normality was accepted, the parametric test is the main result and the non-parametric test a sensitivity analysis. Where it was not, only the non-parametric test was used. The main test is stated next to every result.

**Multiple testing and effect sizes.** Holm correction was applied within each family of tests, with α = 0.05. All results are reported with effect sizes and 95% confidence intervals. The measures used are explained in Appendix A.

The rules were recorded in `docs/stage2_plan.md` before testing.

---

## 2. Richest-quintile saturation and income group (chi-square family)

A level is considered **saturated** in a country when completion among the richest 20% reaches 95%. The main definition uses the latest observation in 2015–2025; the sensitivity definition asks whether saturation was reached in any year of the period.

![Figure 1. Share of countries where the richest 20% have reached saturation, by income group](../figures/fig_a_saturation_by_income.png)

| Level | Saturation rate (Low / Lower-middle / Upper-middle / High) | Main test | Holm p | Cramér's V [95% CI] |
|---|---|---|---|---|
| Primary | 0% / 40% / 95% / 100% | Fisher-Freeman-Halton | < 0.001 | 0.76 [0.67; 0.86] |
| Lower secondary | 0% / 10% / 82% / 100% | Fisher-Freeman-Halton | < 0.001 | 0.80 [0.67; 0.93] |
| Upper secondary | 0% / 0% / 10% / 57% | Fisher-Freeman-Halton | 0.001 | 0.59 [0.35; 0.87] |

*n = 57 countries (7 high-income at upper secondary, 5 at the other levels). More than 20% of cells had expected counts below 5, so the exact test was used at all three levels.*

Income group and saturation are strongly associated at all three levels. The linear trend test shows that saturation rises with income (Holm p < 0.001; 0.0006 at upper secondary). The sensitivity definition does not change the results (V = 0.65 at upper secondary).

![Figure 2. Adjusted standardised residuals in the income group × saturation tables](../figures/fig_b_adjusted_residuals.png)

**Interpretation.** The saturation threshold moves one income step up at each level. At primary and lower secondary, the break lies between the lower-middle and upper-middle-income groups; at upper secondary it moves up to between upper-middle and high income. According to the residuals, only the high-income group departs from expectation at upper secondary; saturation is almost absent in the other three groups. Upper-secondary saturation is today a feature of rich countries only. That the richest quintile has not reached saturation at upper secondary in most countries means the precondition MMI sets for inequality to persist at this level is in place.

The high-income group consists of only 5–7 countries, which have household surveys and are probably not typical of high-income countries.

---

## 3. Differences across income groups and levels (ANOVA family)

### 3.1 Level of inequality at upper secondary

![Figure 3. Upper-secondary wealth inequality by income group, country-level 2015–2025 medians](../figures/fig_d_level_by_income.png)

| | Absolute gap (A1) | WPIA (A2) |
|---|---|---|
| Group medians (Low / Lower-middle / Upper-middle / High) | 39.1 / 46.8 / 43.3 / 13.0 pts | 0.06 / 0.18 / 0.47 / 0.84 |
| Normality | All groups normal; homogeneous variances (Levene p = 0.735) | Low-income group not normal |
| Main test | Classic ANOVA | Kruskal-Wallis |
| Result | F(3, 53) = 3.77; Holm p = 0.016 | H(3) = 29.01; Holm p < 0.001 |
| Effect size | η² = 0.18; Cohen's f = 0.46 | ε² = 0.51 |
| Sensitivity | Kruskal-Wallis p = 0.073 (disagrees) | — |
| Trend | Quadratic contrast p = 0.006 (Holm 0.012), inverted-U direction | Jonckheere-Terpstra: increases with income (Holm p < 0.001) |
| Significant pairs | High < Lower-middle, High < Upper-middle | Low and Lower-middle < Upper-middle and High |

**Relative equality rises with income.** WPIA is 0.06 in low-income countries and 0.84 in high-income countries; the effect is very large.

**The absolute gap tells a different story.** ANOVA is significant, but the non-parametric sensitivity test is not. Following the rule, the ANOVA result is the main one, but the finding is fragile. Pairwise comparisons show the difference comes only from the high-income group being markedly lower; the low-income group does not differ from the middle groups. The significant quadratic contrast supports an inverted U, but at the income-group level only its "downward arm" is clearly visible. The same relationship emerges more clearly with GDP as a continuous variable in Section 5.1.

### 3.2 Pace of progress

![Figure 4. Slopes of the out-of-school rate by income group](../figures/fig_e_slopes_by_income.png)

| Level | n | Main test (reason) | Result | Holm p | Effect |
|---|---|---|---|---|---|
| Primary (B1) | 67 | Kruskal-Wallis (lower-middle group not normal) | H(3) = 5.55 | 0.271 | ε² = 0.08 |
| Lower secondary (B2) | 60 | Welch ANOVA (normal; heterogeneous variances) | F(3; 18.8) = 0.31 | 0.816 | η² = 0.01 |
| Upper secondary (B3) | 63 | Kruskal-Wallis (low-income group not normal) | H(3) = 8.85 | 0.094 | ε² = 0.14 |

The pace of progress in out-of-school rates does not differ significantly across income groups; variation within groups exceeds variation between them. The positive median slope of high-income countries at primary (+0.13 points a year) is consistent with the increase observed in the descriptive analysis.

### 3.3 Inequality grows across levels

![Figure 5. Wealth gap from level to level, within countries](../figures/fig_f_gap_by_level.png)

In the same 55 countries, the median completion gap between the richest and poorest 20% is 13.0 points at primary, 32.2 at lower secondary and 42.3 at upper secondary.

- **Main test:** Repeated-measures ANOVA (all three level differences normal). Sphericity was violated (Mauchly p < 0.001), so the Greenhouse-Geisser correction was applied: F(1.35; 72.76) = 25.10; Holm p < 0.001; partial η² = 0.32; Cohen's f = 0.68.
- **Sensitivity:** Friedman χ²(2) = 35.67; p < 0.001 (consistent).
- **Ordered increase:** Page test L = 717; p < 0.001.
- **Pairwise comparisons (Holm):** primary → lower secondary +12.3 points (p < 0.001); primary → upper secondary +17.4 (p < 0.001); lower → upper secondary +5.1 (p = 0.037).

Wealth inequality growing in order from primary to upper secondary is strongly supported.

---

## 4. Paired comparisons (t-test family)

### 4.1 Pace of progress of the rich and the poor

![Figure 6. Completion slopes of the poorest and richest 20% within the same country](../figures/fig_h_slopes_q1_q5.png)

Difference = slope of the richest 20% − slope of the poorest 20% (points per year). A negative value means the poor progress faster. Differences were normal at all three levels and the t test is the main result.

| Level | n | Mean difference [95% CI] | t (df) | Holm p | Cohen's dz |
|---|---|---|---|---|---|
| Primary | 26 | **−0.74** [−1.02; −0.45] | −5.39 (25) | < 0.001 | −1.06 |
| Lower secondary | 27 | −0.49 [−1.01; 0.04] | −1.89 (26) | 0.139 | −0.36 |
| Upper secondary | 27 | +0.16 [−0.47; 0.80] | 0.53 (26) | 0.602 | 0.10 |

At primary the poor catch up quickly (large effect); at lower secondary catching up weakens and is not significant; at upper secondary both quintiles progress at the same pace. The gap does not widen at upper secondary, but it does not close either. Wilcoxon tests give the same results.

### 4.2 Shift of inequality across levels

![Figure 7. Inequality shift (primary WPIA − upper-secondary WPIA)](../figures/fig_i_ineq_shift.png)

The mean difference between primary and upper-secondary WPIA is 0.40 [0.35; 0.45]. The variable was accepted as normal under the ±3 rule and the one-sample t test is the main result: t(56) = 17.35; Holm p < 0.001; Cohen's d = 2.30. The Wilcoxon statistic is W = 0, meaning that in **all 57 countries** relative inequality is larger at upper secondary than at primary. Together with the absolute-gap finding in Section 3.3, inequality concentrating at higher levels is supported by two different measures and two different tests.

### 4.3 Gender

![Figure 8. Completion rates of girls and boys by country](../figures/fig_j_sex_completion.png)

Difference = girls' completion − boys' completion (points).

| Level | n | Normality | Mean difference [95% CI] | Holm p | Cohen's dz |
|---|---|---|---|---|---|
| Primary | 73 | Normal under ±3 rule | +1.8 [0.8; 2.8] | 0.001 | 0.42 |
| Lower secondary | 75 | Normal | +2.5 [1.1; 3.8] | 0.001 | 0.42 |
| Upper secondary | 77 | Normal | +3.7 [2.1; 5.3] | < 0.001 | 0.52 |

Girls are ahead at all three levels, and the gap grows with level. Effects are small to medium. Differences computed within countries are much smaller than the descriptive period medians (13 points at upper secondary); those medians could come from different country sets for girls and boys, so the paired results are more reliable.

### 4.4 Variability of the gender gap in the poorest and richest quintiles

![Figure 9. Spread of the gender gap in the poorest and richest quintiles](../figures/fig_k_gender_gap_spread.png)

The same countries appear in both quintiles, so tests designed for dependent samples were used.

| Level | Main test (reason) | Spread ratio (Q1 / Q5) [95% CI] | Holm p |
|---|---|---|---|
| Primary | MAD ratio, bootstrap (Q1 difference not normal) | 3.89 [2.05; 6.95] | 0.001 |
| Lower secondary | Pitman-Morgan (both normal) | 1.65 [1.20; 2.46] | < 0.001 |
| Upper secondary | Pitman-Morgan (both normal) | 1.01 [0.83; 1.29] | 0.893 |

At primary, the spread of the gender gap in the poorest quintile is about four times that in the richest. The ratio falls to 1.65 at lower secondary, and at upper secondary there is no difference between quintiles. At lower secondary the non-parametric sensitivity test is not significant (p = 0.128), so that result should be read with caution. Gender inequality at lower levels varies most among the poor; at upper secondary it also varies markedly across countries among rich households.

---

## 5. Relationships (correlation family)

### 5.1 Economic level and upper secondary

![Figure 10. GDP per capita (ln, PPP) and upper-secondary indicators](../figures/fig_m_gdp_upper_secondary.png)

Both variables were normal in all four tests and Pearson correlation is the main result.

| With log GDP | n | r [95% CI] | Holm p | Quadratic check | Without influential cases |
|---|---|---|---|---|---|
| Out-of-school rate (upper sec.) | 91 | −0.79 [−0.85; −0.69] | < 0.001 | Slight curve (floor effect) | Unchanged |
| Completion (upper sec.) | 75 | +0.84 [0.76; 0.90] | < 0.001 | Linear | Unchanged |
| WPIA (upper sec.) | 57 | +0.76 [0.63; 0.85] | < 0.001 | Linear | No influential cases |
| Absolute gap (upper sec.) | 56 | −0.33 [−0.55; −0.08] | 0.012 | **Inverted U** (p < 0.001; R² 0.11 → 0.29) | r = −0.22; p = 0.12 |

Access and relative equality are very strongly tied to economic level: GDP per capita shares 71% of the variation in upper-secondary completion and 62% of that in the out-of-school rate.

**The absolute wealth gap at upper secondary, however, follows an inverted U rather than a line.** The linear correlation is weak and loses significance when four influential countries (Canada, Korea, the United States, Chad) are removed. The quadratic model nearly triples the explained variance. The peak lies at log GDP 8.62, about **5,500 dollars** per capita (PPP), within the data range. The gap grows up to this level and shrinks thereafter. This is consistent with the MMI prediction that advantage accumulates in the top group as education starts to expand, and that the gap begins to close as the top group approaches saturation. Türkiye (about 36,000 dollars per capita) sits on the downward arm.

Whether the quadratic model holds without the influential cases has not yet been tested; this check is the next step.

### 5.2 Progress in access and learning

![Figure 11. Slope of the out-of-school rate vs slope of minimum proficiency](../figures/fig_n_access_learning_slopes.png)

| | n | Main test | Coefficient [95% CI] | Holm p | Partial, controlling for GDP |
|---|---|---|---|---|---|
| Reading | 9 | Spearman (access slope not normal) | ρ = +0.27 [−0.61; 0.86] | 0.98 | ρ = +0.15; p = 0.74 |
| Maths | 10 | Pearson | r = +0.16 [−0.52; 0.72] | 0.98 | r = −0.07; p = 0.86 |

Only 9–10 countries in the exploration set have at least five real observations on both access and proficiency, so the confidence intervals cover almost every possible value and no conclusion can be drawn. This matters for planning: **H1 cannot be tested with UIS proficiency data; PISA student data are the only suitable source.**

### 5.3 Relationships between indicators

![Figure 12. Spearman correlations of the main country-level variables](../figures/fig_o_spearman_heatmap.png)

Correlations among access indicators and GDP are mostly between 0.70 and 0.95. Using more than one access indicator in the same model would therefore create serious multicollinearity; in stage 4, each model will use a single access indicator and VIF values will be checked (`DEVIATIONS.md`, D11). The absolute wealth gap at upper secondary is only weakly related to access indicators (|ρ| < 0.25): inequality carries information independent of the level of access and must be treated as a separate variable.

---

## 6. Overall assessment

| Finding | Support | Basis |
|---|---|---|
| Wealth inequality grows in order from primary to upper secondary | Very strong | Sections 3.3 and 4.2 (all 57 countries) |
| Relative equality (WPIA) rises with income | Strong | Sections 3.1 and 5.1 |
| Richest-quintile saturation rises with income; the threshold moves up at each level | Strong | Section 2 |
| The poor catch up quickly at primary | Strong | Section 4.1 |
| No convergence at upper secondary | Moderate | Section 4.1 (difference near zero) |
| Upper-secondary absolute gap follows an inverted U with GDP (peak ≈ 5,500 dollars) | Moderate | Sections 5.1 and 3.1; sensitive to influential cases |
| Girls ahead at every level (2–4 points) | Strong | Section 4.3 |
| Gender gap more variable among the poor | Strong at primary, fragile at lower secondary, absent at upper secondary | Section 4.4 |
| Pace of access progress differs by income group | Not significant | Section 3.2 |
| Link between progress in access and learning | Not testable | Section 5.2 |

Taken together, the findings show that educational expansion has not eliminated inequality but moved it up to higher levels. At primary, the richest quintile has reached saturation and the poor have caught up quickly. At lower secondary, catching up continues but has weakened. At upper secondary, the richest quintile has not yet reached saturation in most countries, both quintiles progress at the same pace, and the gap is not closing. The same process is visible at three stages across the three levels. This picture fits reproduction theory and MMI, which expect advantaged groups to keep their lead by moving it to higher levels, better than human-capital and modernisation approaches, which expect gaps to close as education expands. The confirmatory test of this assessment will be carried out on the test set under H2 in the analysis plan.

---

## 7. Corrections to the stage 1 report

The stage 2 results require two statements in the descriptive report to be corrected:

1. **"The rich progress faster at upper secondary."** The descriptive report stated, based on slopes for all countries, that at upper secondary the richest quintile gains +1.21 points a year and the poorest +0.93. In the within-country comparison on the exploration set, the difference is +0.16 points and not significant. The more defensible statement is that there is **no convergence** at upper secondary.
2. **Peak of the inverted U.** The descriptive report stated that the upper-secondary absolute gap peaks in the upper-middle-income group. In the exploration-set 2015–2025 medians, the highest value is in the lower-middle-income group, and in the quadratic model with GDP the peak falls at about 5,500 dollars per capita, within the lower-middle-income range.

Notes referring to this report have been added at the relevant places in the stage 1 report.

---

## 8. Limitations

- All findings are exploratory; some patterns were tested after being noticed in the descriptive analysis.
- Wealth breakdowns come from household surveys, so the high-income group is represented by 5–7 countries that may not be typical.
- Income groups use the current classification for all years.
- Findings are at country level and may not hold for households or individuals within countries (ecological fallacy).
- The inverted-U finding is sensitive to influential cases; a robustness check is pending.
- The link between access and learning could not be tested for lack of observations.

---

## 9. Next steps

1. **Checks:** Re-testing the inverted U without influential cases; examining Türkiye's 2022–2023 break, the rise in primary out-of-school rates in high-income countries, and outliers.
2. **Stage 3:** Time-series inference for access indicators (test set; linear models and piecewise models with a break in 2015).
3. **Stage 4:** Testing H1–H3 on the test set. H1 requires PISA student data, the coverage index and two World Bank indicators (`SE.PRM.DURA`, `SM.POP.REFG`).

---

## Appendix A. Measures used

| Measure | Explanation |
|---|---|
| **Holm correction** | p-values within a family are sorted from smallest to largest; the smallest is multiplied by the number of tests, the next by one fewer, and so on. Limits the false-positive risk from multiple testing. |
| **Fisher-Freeman-Halton test** | Extension of Fisher's exact test to tables with more than two rows. Computes, without approximation, the probability of the observed table and of more extreme ones; used when expected counts are small. |
| **Cramér's V** | Strength of association between categorical variables (0–1). Equal to Cohen's w for two-column tables. Thresholds: 0.1 small, 0.3 medium, 0.5 large. |
| **Adjusted standardised residual** | Observed minus expected count in a cell, divided by its standard error. Approximately standard normal, so |z| > 1.96 is used as a descriptive flag; not a hypothesis test. |
| **η², ω², ε²** | Share of variation explained by groups. ω² corrects for bias; ε² is the Kruskal-Wallis counterpart. |
| **Cohen's f** | ANOVA effect size: √(η² / (1 − η²)). Thresholds: 0.10 small, 0.25 medium, 0.40 large. |
| **Cohen's dz** | In paired tests, mean difference divided by the standard deviation of the differences. Thresholds: 0.2 small, 0.5 medium, 0.8 large. |
| **Quadratic contrast** | Tests whether middle groups differ from the ends (U or inverted U). |
| **Jonckheere-Terpstra and Page tests** | Non-parametric tests for a steady increase or decrease across ordered groups or levels. |
| **Pitman-Morgan test** | Tests equality of variances of two measures taken on the same units. |
| **MAD** | Median absolute deviation; a spread measure robust to outliers. |
| **Pearson r and Spearman ρ** | Linear and rank-based correlation coefficients (−1 to +1). The CI for Pearson r uses the Fisher z transformation. |
| **Cook's distance** | How much a single observation affects the result; values above 4/n were treated as influential. |

## Appendix B. Summary of effect sizes

![Figure B1. ANOVA family effect sizes](../figures/fig_g_effect_sizes.png)

![Figure B2. t-test family effect sizes](../figures/fig_l_effect_sizes.png)

![Figure B3. Correlation coefficients](../figures/fig_p_correlations_forest.png)

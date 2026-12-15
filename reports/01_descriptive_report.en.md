# Descriptive Analysis Report
## Education Access & Inequality Analytics: SDG 4, 2000–2025

**Author:** Yusuf Onur Şimşek
**Date:** 11 December 2026
**Stage:** 1 of 4 (descriptive analysis)
*[Türkçe sürüm](01_descriptive_report.tr.md)*

---

## Summary

This report presents a descriptive analysis of access, inequality and learning indicators in 217 countries from 2000 to 2025. Access to education has expanded, but progress slowed markedly after 2008. The gap between the richest and poorest households has closed at primary and lower-secondary level but widened at upper secondary, a pattern consistent with the Maximally Maintained Inequality (MMI) hypothesis. As access expanded, reading proficiency at lower-secondary level declined. In Türkiye, the upper-secondary out-of-school rate fell from 52% to 6%, while adult educational attainment remains well below comparison groups.

All findings in this report are descriptive. Hypothesis tests (H1–H3) will be run on the test set according to the pre-registered analysis plan.

---

## 1. Scope and reading notes

- **Data set:** Descriptive statistics were computed on all countries (see `DEVIATIONS.md`, D1). Gender analyses use the exploration set only (110 countries).
- **Status of findings:** Results labelled "exploratory finding" are not used to test H1–H3.
- **Averages:** Unless stated otherwise, averages are unweighted country means and describe the *typical country*.
- **Survey indicators:** Completion rates and wealth breakdowns are not converted into annual series; they are summarised as five-year period medians.
- **Exploration and test sets:** Countries were split, stratified by income group, into 110 (exploration) and 107 (test) countries; income groups are balanced across the two sets.

---

## 2. Data coverage

Missingness at country-year level varies strongly by indicator:

| Indicator group | Missing country-years | Countries |
|---|---|---|
| Out-of-school rate (`rofst_*`) | 42–50% | ~195 |
| Completion rate (`cr_*`) | ~78% | ~165 |
| Wealth breakdowns (Q1, Q5, WPIA) | ~88% | ~125 |
| Minimum proficiency (`prof_*`) | 91–95% | 94–126 |

Wealth breakdowns come mainly from household surveys such as DHS and MICS, so only 13–14 high-income countries have observations. Findings on inequality are therefore taken to apply to low- and middle-income countries; high-income averages may carry selection bias. Indeed, the lower-secondary WPIA mean in this group (0.664) is below that of the upper-middle-income group (0.671).

Lower-secondary proficiency data are almost absent for low-income countries (0 observations in reading, 3 in maths). Since PISA also mainly covers middle- and high-income countries, findings on learning cannot be generalised to the poorest countries.

The median cohort window rests on a single real observation, and on average 25% of the values are estimates. Cohort variables in H1 will therefore carry substantial measurement error.

Of all UIS values, 15% are estimates (11.4% national estimates, 3.6% UIS estimates). For out-of-school rates the share rises to 37%.

---

## 3. Distributions and homogeneity of variance

**Normality.** Distributions were assessed in three steps: the Kolmogorov-Smirnov test, then whether skewness and kurtosis fall within ±3, and finally the central limit theorem and the shape of the distribution. Normality was accepted under the ±3 rule for 27 variables. It was not met for four (`rofst_1`, `rofst_2`, `cr_1_q5`, `gdp_pc_ppp`). These are summarised with median and interquartile range; at the inferential stage, bounded rates are modelled with fractional logit and GDP is log-transformed (see `DEVIATIONS.md`, D2). After log transformation, GDP meets the criterion (skewness −0.21, kurtosis −0.85).

Non-normality stems mainly from boundary effects: out-of-school rates pile up at zero (floor effect), and richest-quintile primary completion piles up at 100% (ceiling effect). In model residuals, skewness largely disappears but high kurtosis (heavy tails) remains.

**Homogeneity of variance.** Across income groups, variances are homogeneous for `gap_abs_3` (Levene p = 0.338) but not for `prof_read_lowsec` (p < 0.001). Because Levene's test flags small differences in large samples, variance ratios are also reported (1.9 and 2.3). Models use country-clustered standard errors, so heterogeneity does not prevent inference.

---

## 4. Access

### 4.1 Overall trend

*Figure 1. Overall trend: annual administrative indicators (all countries)*

![Figure 1. Overall trend: annual administrative indicators (all countries)](../figures/fig_c1_overall_admin.png)


| Indicator | 2000 | 2024 | Linear slope (per year) |
|---|---|---|---|
| Out-of-school rate, primary (%) | 16.6 | 8.0 | −0.23 |
| Out-of-school rate, lower secondary (%) | 20.3 | 13.0 | −0.22 |
| Out-of-school rate, upper secondary (%) | 44.2 | 26.8 | −0.57 |
| Tertiary gross enrolment (%) | 20.1 | 51.7 | +1.30 |

Average annual change per country rises with level: completion grows by +0.60 percentage points a year at primary, +0.77 at lower secondary and +0.83 at upper secondary. Descriptively, the main research question is answered in the affirmative.

The shape of the trend, however, is not linear. At primary and lower secondary, most progress occurred between 2000 and 2008; the lower-secondary out-of-school rate has stayed at around 12% since 2010. At primary, a slight rise is visible after 2020 (from 6.6% to 8.0%). At upper secondary, the decline continued until 2019 and then stopped. Tertiary growth is nearly linear.

The slowdown appears to have two different sources. In high- and upper-middle-income countries, out-of-school rates have fallen to 2–6%, close to saturation. In low-income countries, stagnation reflects what the literature calls the "last mile" problem: the easy-to-reach children are already in school, and those remaining live in conflict areas, have disabilities, belong to mobile populations or are the poorest. At lower and upper secondary, material conditions, interest in education and family culture are likely to matter; of these, only material conditions (wealth quintiles) can be measured with the current data.

### 4.2 By education level

*Figure 2. Trend by education level (all countries)*

![Figure 2. Trend by education level (all countries)](../figures/fig_c3_level.png)


Based on five-year period medians, completion rose from 59% to 97% at primary, from 35% to 89% at lower secondary and from 20% to 68% at upper secondary. Period medians come from different sets of countries in each period, so part of the low initial values may reflect composition.

### 4.3 By income group

*Figure 3. Trend by income group: annual administrative indicators*

![Figure 3. Trend by income group: annual administrative indicators](../figures/fig_c2_income_admin.png)


- **Low-income countries:** The primary out-of-school rate fell from 48% to 25% between 2000 and 2009, then stalled for about 15 years. At lower secondary it fell from 52% to 39%, at upper secondary from 73% to 63%. Two out of three upper-secondary-age children in these countries are still out of school.
- **High-income countries:** The primary out-of-school rate shows a slight increase (from 2.6% to 4.6%). Whether this unexpected pattern is a measurement artefact will be examined in the exploration set.
- **Tertiary:** High- and upper-middle-income countries progressed by about 1.2 points a year, low-income countries by only 0.26. The gap between high- and low-income groups widened from 41 to 65 percentage points. Country groups that converge at lower levels diverge at the top, which can be read as the country-group analogue of MMI.

---

## 5. Inequality by household wealth

*Figure 4. Trends by wealth quintile: Q1 and Q5, absolute gap, WPIA (all countries)*

![Figure 4. Trends by wealth quintile: Q1 and Q5, absolute gap, WPIA (all countries)](../figures/fig_c4_wealth.png)


| Level | Q1 (poorest 20%) | Q5 (richest 20%) | Absolute gap (pts) | WPIA |
|---|---|---|---|---|
| Primary | 33 → 86 | 89 → 98 | 38 → 11 | 0.44 → 0.87 |
| Lower secondary | 13 → 64 | 65 → 93 | 42 → 31 | 0.22 → 0.65 |
| Upper secondary | 4 → 23 | 45 → 82 | 34 → 40 | 0.14 → 0.32 |

*Values are 2000–04 and 2020–25 period medians.*

The three levels appear to be at three stages of the same process:

- **Primary (late stage):** The richest quintile reached saturation (95%) in 2005–09; the poorest then caught up quickly and the gap fell from 38 to 11 points.
- **Lower secondary (middle stage):** The gap peaked in 2005–09 (44 points) and began to close as the richest group approached 90%.
- **Upper secondary (early stage):** The richest are advancing quickly (from 68% to 82% in the last period), while the poorest rose from 13% to 23%. The gap is widening.

This is consistent with the core prediction of MMI: inequality at a level declines only after the advantaged group has reached saturation at that level. At upper secondary, the richest quintile is saturated in only 7.5% of country-years.

**Absolute and relative gaps diverge.** At upper secondary the absolute gap widens while WPIA rises from 0.14 to 0.32, i.e. the relative gap narrows. The divergence arises because the poorest start from a very low level: their rate rose about six-fold, the richest group's less than two-fold. Country-level annual slopes show the same picture: at upper secondary the richest quintile gains +1.21 points a year and the poorest +0.93, while WPIA improves by about +0.010 a year.

> **Note (stage 2):** In the within-country paired comparison on the exploration set, the difference between richest- and poorest-quintile slopes at upper secondary is +0.16 points a year and not significant (Holm p = 0.602). The conclusion is not that the rich progress faster but that there is no convergence at upper secondary. See [Stage 2 report, Section 4.1](02_bivariate_report.en.md#41-pace-of-progress-of-the-rich-and-the-poor).

Given the plan's primary measure (WPIA) and persistence bound (±0.005 per year), the "persists at upper secondary" part of H2 may not be supported on the primary measure but may be supported on the secondary measure (absolute gap). This is not a test result; decision rules will not be changed, and the divergence of the two measures will be discussed in the final report.

**Supporting observations.** The mean absolute gap grows with level (23, 35 and 41 points at primary, lower and upper secondary). The inequality shift (`ineq_shift`) is positive in almost all observations (mean 0.41): inequality is larger at upper secondary than at primary in nearly every country. The upper-secondary absolute gap follows an inverted U across income groups: 28 points in low-income, 39 in lower-middle-income and 46 in upper-middle-income countries. The gap grows once expansion begins and peaks in the upper-middle-income group, to which Türkiye belongs.

> **Note (stage 2):** In the exploration-set 2015–2025 medians, the upper-secondary absolute gap peaks in the lower-middle-income group. The quadratic model with GDP per capita confirms the inverted U, with the peak at about 5,500 dollars per capita (PPP), within the lower-middle-income range. Türkiye sits on the downward arm. See [Stage 2 report, Section 5.1](02_bivariate_report.en.md#51-economic-level-and-upper-secondary).

---

## 6. Group-level series: unweighted vs population-weighted means (exploratory finding)

*Figure 5. Income-group series: official UIS aggregate vs unweighted country mean*

![Figure 5. Income-group series: official UIS aggregate vs unweighted country mean](../figures/fig_b3_group_series.png)


UIS population-weighted group averages diverge noticeably from unweighted country means:

- The upper-middle-income tertiary series rises quickly to 64% after 2015 in the UIS data but stays around 50% in the unweighted series. China is likely the main driver.
- In low-income countries, the lower-secondary out-of-school rate rises from 35% to 42% after 2013 in the UIS series but stays flat in the unweighted series. In population-weighted terms, the share of out-of-school children in these countries is rising, likely driven by rapid population growth and conflict-affected countries.
- UIS series are much smoother because missing years are filled with UIS models.

The two series answer different questions: the unweighted mean describes the *typical country*, the population-weighted mean the *typical child*. Group-level findings may not hold for individual countries (ecological fallacy).

---

## 7. Learning

Minimum reading proficiency at lower secondary declines by 0.14 percentage points a year on average (SE 0.07); maths shows no clear change (−0.01). Primary maths shows an increase (+0.47), but this rests on only 25 countries. Declining lower-secondary reading while access expands is consistent with H1, but the composition effect has not yet been controlled and the period includes the OECD-wide decline.

---

## 8. Gender (exploratory finding, exploration set)

*Figure 6. Trends by sex (exploration set, 110 countries)*

![Figure 6. Trends by sex (exploration set, 110 countries)](../figures/fig_c5_sex.png)

*Figure 7. Sex × wealth intersection: girl − boy completion gap (exploration set)*

![Figure 7. Sex × wealth intersection: girl − boy completion gap (exploration set)](../figures/fig_b2_intersection.png)


At primary, the gender parity index stays around 1.0 throughout. At lower and upper secondary, girls started behind (GPIA 0.92 and 0.94) and later overtook boys (1.01 and 1.03). In the latest period, upper-secondary completion is 63% for girls and 50% for boys. International efforts since 2000 to increase girls' participation appear to have paid off, but the picture has since turned against boys. This "reverse gender gap" is usually explained in the literature by boys entering work early (the opportunity cost of staying in school) and by differences in school achievement.

In the intersection analysis, gender gaps in the richest quintile cluster in a narrow range, while in the poorest quintile they spread up to ±20 points. Gender inequality is far more variable among the poor. Observations where boys lead in both quintiles are concentrated in low-income countries. The global "girls ahead" picture hides a reversed situation in the poorest countries.

---

## 9. Türkiye

*Figure 8. Türkiye: time series and comparison averages*

![Figure 8. Türkiye: time series and comparison averages](../figures/fig_d3_series.png)

*Figure 9. Türkiye's position among countries (ordinal bands)*

![Figure 9. Türkiye's position among countries (ordinal bands)](../figures/fig_d2_position_bands.png)


### 9.1 Access

- **The upper-secondary out-of-school rate** fell from 52% in 2000 to 6% in 2022. The sharpest drop, from 25% to 16% between 2012 and 2013, coincides with Law 6287 (the "4+4+4" reform), which extended compulsory education to 12 years. This coincidence is not evidence of causation.
- **At lower secondary**, the rate has been near zero since 2018; Türkiye has been below the OECD average since 2012.
- **Ranking:** On out-of-school indicators, Türkiye moved from the bottom and middle thirds in the 2000s to the top third in the 2010s.
- **Tertiary gross enrolment** reached 127% in 2022, far above the OECD average. This level is likely driven largely by open-education enrolment. Direct explanations for the rise include the opening of a university in every province in 2006–2008, open-education enrolment and the abolition of tuition fees at public universities.

### 9.2 Adult attainment

The share of adults (25+) with at least upper-secondary education rose from 13% to 41% but remains well below the upper-middle-income (56%) and OECD (76%) averages. On this indicator Türkiye is in the bottom third almost every year. Rapid progress among the young is feeding through slowly into the adult population.

### 9.3 Learning

Lower-secondary minimum maths proficiency rose steadily from 33% to 60%, exceeding the upper-middle-income average from 2019 and closing the gap with the OECD. Reading shows a sharp drop in 2015 (from 78% to 60%) followed by recovery; the drop coincides with PISA's switch to computer-based testing.

### 9.4 Gender

Türkiye's gender parity ranking is mostly in the bottom third between 2004 and 2022. While girls moved ahead globally, girls in Türkiye remained relatively behind compared with the ranked countries. The ranking, however, covers countries with household surveys, mostly developing countries, and the number of ranked countries changes from year to year (from 23 to 71). The finding is therefore treated as an observation suited to abductive reasoning, not a firm conclusion.

---

## 10. Abductive hypotheses

The following are proposed as the most plausible explanations for unexpected findings that cannot be tested with the current data. They are not confirmatory.

1. **Stalled progress in low-income countries.** Possible explanations: rapid growth of the school-age population (enrolment rises but the rate stays flat), conflict, and changes in international aid to education.
2. **Rising primary out-of-school rates in high-income countries.** A measurement artefact must be ruled out first: if migrant children are counted in population estimates but not in enrolment data, the rate rises artificially. An abductive explanation will follow only after this check.
3. **Cohort effect of campaigns.** In Türkiye, the "Haydi Kızlar Okula" campaign launched by the Ministry of National Education and UNICEF in 2003 and the "Baba Beni Okula Gönder" mobilisation run by the Aydın Doğan Foundation between 2005 and 2015 targeted primary-age girls. Girls aged 6–14 in 2003–2008 reached university age in 2010–2020, so the campaigns may have affected tertiary participation indirectly, through cohorts. Testing this requires adding the sex breakdown of tertiary enrolment to the data.
4. **Labour-market effect of Syrian refugees.** The sharp 2012–2013 break may be explained by the 4+4+4 reform, and the continued decline of the upper-secondary out-of-school rate after 2014 partly by Syrian refugees entering the low-skill labour market. The literature supports this: Tümen (2018) finds that high-school enrolment among native youth rose by 2.7–3.6 percentage points in refugee-receiving regions, mostly among young males from families with lower parental education. The proposed mechanism is that increased competition for low-skill jobs makes staying in school more attractive. An additional mechanism proposed here is that native workers moved up to positions such as foreman, and white-collar careers became more meaningful for the next generation. Tümen (2021) also examines the effect of refugee inflows on PISA scores; part of Türkiye's rising PISA performance may therefore be linked to migration, which will be discussed under H3. The direct effect of migration on the data may run the other way: if Syrian children enter population estimates but not enrolment, the out-of-school rate rises. The 2016 spike in Türkiye's primary series (1.8%) may reflect this.

---

## 11. Items to verify

1. **Türkiye's 2022–2023 break:** The upper-secondary out-of-school rate fell from 6% to 0.7% and tertiary gross enrolment from 127% to 106%. Whether this one-year jump stems from a change in method or population estimates will be checked in `SDG_METADATA`. The change will not be interpreted before this check.
2. **Rising primary out-of-school rates in high-income countries:** The countries driving the increase will be identified in the exploration set.
3. **Outliers:** Excess kurtosis of `rofst_1` in the upper-middle-income group is 28. The country-years behind these outliers will be identified and reported, not removed. The maximum tertiary gross enrolment value (166) will be examined in the same way.

---

## 12. Implications for the next stages

1. **Non-linear trends:** Given the slowdown, a piecewise model with a break in 2015 will be added as a sensitivity analysis alongside the linear trend model and recorded in `DEVIATIONS.md` before hypothesis testing.
2. **Migration variable:** Refugee population by country of asylum will be added to the H1 sensitivity analysis and recorded before testing.
3. **Weighting:** Unweighted and population-weighted means will be presented together in the final report as two perspectives.
4. **Survival analysis:** Only 52 country-years show richest-quintile saturation at upper secondary; the optional survival analysis in the plan will have few events.

---

## References

Aydın Doğan Vakfı (2015). *2005–2015 10. Yılında Baba Beni Okula Gönder Seferberliği: Okuyan Kızlar Aydınlık Yarınlar.*
Bourdieu, P. & Passeron, J.-C. (1977). *Reproduction in Education, Society and Culture.* London: Sage.
Deaton, A. (1985). Panel data from time series of cross-sections. *Journal of Econometrics*, 30(1–2), 109–126.
Lucas, S. R. (2001). Effectively maintained inequality. *American Journal of Sociology*, 106(6), 1642–1690.
Raftery, A. E. & Hout, M. (1993). Maximally maintained inequality. *Sociology of Education*, 66(1), 41–62.
Tümen, S. (2018). *The Impact of Low-Skill Refugees on Youth Education.* IZA Discussion Paper No. 11869.
Tümen, S. (2021). *The Effect of Refugees on Native Adolescents' Test Scores: Quasi-Experimental Evidence from PISA.* IZA Discussion Paper No. 14039.
UNICEF Türkiye & Ministry of National Education. *Haydi Kızlar Okula! Campaign in Support of Girls' Schooling.*

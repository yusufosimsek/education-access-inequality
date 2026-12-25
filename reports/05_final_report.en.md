# Who Gains from Educational Expansion? Final Report
## Education Access & Inequality Analytics: SDG 4, 2000–2025

**Author:** Yusuf Onur Şimşek
**Date:** 22 December 2026
**Stage:** Final report (combines stages 1–4)
*[Türkçe sürüm](05_final_report.tr.md) · Stage reports: [1](01_descriptive_report.en.md) · [2](02_bivariate_report.en.md) · [3](03_timeseries_report.en.md) · [4](04_hypotheses_report.en.md)*

---

## Executive summary

This project asks whether access to education is increasing, who benefits from the increase, and whether more access has meant less learning. It covers 217 countries from 2000 to 2025, using UNESCO's SDG 4 indicators, World Bank economic data and PISA student-level data. Hypotheses were written down before any test and tested on a held-out half of the countries.

1. **Access has expanded, but progress has slowed.** On the held-out countries, six of seven access indicators improved significantly. Completion rates rose by 0.6–0.9 points a year, adding up to 15–22 points over the period. Since 2015, however, gains at primary and lower secondary have almost stopped, and low-income countries have been stuck at the "last mile" since about 2009.
2. **Inequality has moved up the education ladder.** The completion gap between the richest and poorest 20% of households closed from 38 to 11 points at primary, but widened from 34 to 40 points at upper secondary. The poorest young people complete upper secondary at about a third of the rate of the richest.
3. **There is no evidence that wider access lowered learning.** In 42 countries with PISA data, rising access to lower secondary education was not followed by lower scores, more low performers or a wider socioeconomic gap. Some checks show reading improving as access widens.
4. **Türkiye has made some of the fastest gains in access.** Its upper-secondary out-of-school rate fell from 52% to 6%, about four times as fast as the upper-middle-income average. PISA mathematics rose by about 1.7 points a year (2003–2025), though this depends on the 2025 cycle. The socioeconomic gap in reading tends to narrow. Adult attainment still lags well behind comparison groups.
5. **The policy frontier is upper secondary and the quality of learning,** not primary enrolment.

---

## 1. The question

Access to education has expanded worldwide over the last quarter century. Two questions follow from this expansion. First, **who has benefited**: has expansion closed the gap between rich and poor, or have advantaged groups kept their lead? Second, **at what cost**: when school systems take in children who were previously left out, does average learning fall?

| ID | Question | Answered by |
|---|---|---|
| RQ-G | Is access to education increasing worldwide? | Stages 1 and 3 |
| RQ-T | Is access to education increasing in Türkiye? | Stages 1 and 3 |
| H1 | As access expands, average learning falls and the learning gap widens. | Stage 4 |
| H2 | The wealth gap in completion narrows at primary but persists at upper secondary. | Stage 4 |
| H3 | In Türkiye, average achievement rises while the socioeconomic achievement gap does not narrow. | Stage 4 |

**Theoretical frame.** Two views give opposite predictions. The **human capital and modernisation view** expects expansion to close gaps by itself: as schooling becomes universal, family background matters less. **Reproduction theory** (Bourdieu & Passeron, 1977) expects advantaged groups to preserve their lead in new forms. Two hypotheses make this testable. **Maximally Maintained Inequality** (MMI; Raftery & Hout, 1993) predicts that the gap at a level closes only after the richest group has reached near-full participation there. **Effectively Maintained Inequality** (EMI; Lucas, 2001) predicts that once a level is saturated, inequality moves to the next level or to quality.

---

## 2. Data and approach

| Source | Content |
|---|---|
| UNESCO UIS SDG 4 (February 2026 release) | Out-of-school rates, completion rates, tertiary enrolment, wealth breakdowns from household surveys |
| World Bank WDI | GDP per capita (PPP), school entry age and primary duration, income groups |
| OECD PISA 2003–2025 | Student-level scores (10 plausible values, 80 replicate weights) and the socioeconomic index (ESCS) |
| UNHCR | Refugee population (sensitivity analysis only) |

**How the analysis guards against false findings.**
- **Pre-registration.** Hypotheses, variables and decision rules were committed to the repository before any test ([`analysis_plan.md`](../docs/analysis_plan.md)). Every later change is logged in [`DEVIATIONS.md`](../DEVIATIONS.md), together with whether results had been seen.
- **Exploration and test sets.** Countries were split in half, stratified by income group (110 and 107 countries). Ideas came from the exploration half; hypotheses were tested only on the other half. Türkiye was analysed regardless of the split.
- **Cohort linking.** Each PISA cohort was linked to the access conditions it actually experienced, using country-specific school entry ages and durations.
- **Correction for multiple tests.** Holm correction was applied within each family of tests.

| Stage | Question | Main methods | Status |
|---|---|---|---|
| 1. Descriptive | What do the trends look like? | Period medians, country slopes, distribution checks | Descriptive |
| 2. Bivariate | Which patterns are worth testing? | Chi-square, ANOVA, t-tests, correlations, with non-parametric checks | Exploratory |
| 3. Time series | Is access increasing? | Fractional logit GEE, piecewise regression, Mann–Kendall, Theil–Sen | Confirmatory |
| 4. Hypotheses | H1–H3 | Mixed models with within/between decomposition, cluster bootstrap mediation, RI-CLPM, equivalence tests (TOST), weighted regression | Confirmatory |

The full list of methods is in the [README](../README.md#statistical-methods); each stage report explains its measures in an appendix.

---

## 3. Findings

### 3.1 Access has expanded, but progress has slowed

![Estimated trends of the access indicators, test set](../figures/fig_q_predicted_trends.png)

On the test set, six of seven access indicators improved significantly over 2000–2025 (stage 3). Growth was fastest at higher levels: upper-secondary completion and tertiary enrolment rose by about 0.9 points a year, while the primary out-of-school rate fell by only 0.15 points a year, mostly because it was already close to zero in many countries.

The pace has not held. After 2015 the yearly gain in primary completion fell from 0.86 to 0.16 points, and the decline in secondary out-of-school rates almost stopped; no indicator accelerated. The slowdown has two sources. Richer countries are close to saturation. Low-income countries, where the primary out-of-school rate fell from 48% to 25% by 2009 and has not moved since, face the "last mile": the children still out of school are the hardest to reach.

**Typical country or typical child?** Most figures in this project are unweighted country means and describe the *typical country*. UNESCO's population-weighted aggregates describe the *typical child*, and the two can differ sharply. In low-income countries, for example, the lower-secondary out-of-school rate is flat in the country mean but rises from 35% to 42% after 2013 in the weighted series, because the countries with the fastest-growing school-age populations are falling behind. Both views are needed: the first for comparing policies, the second for counting children.

### 3.2 Inequality has moved up the education ladder

![Trends by wealth quintile](../figures/fig_c4_wealth.png)

| Level | Poorest 20% | Richest 20% | Absolute gap (points) | Wealth parity (WPIA) |
|---|---|---|---|---|
| Primary | 33 → 86 | 89 → 98 | 38 → 11 | 0.44 → 0.87 |
| Lower secondary | 13 → 64 | 65 → 93 | 42 → 31 | 0.22 → 0.65 |
| Upper secondary | 4 → 23 | 45 → 82 | 34 → 40 | 0.14 → 0.32 |

*Completion rates (%), 2000–04 and 2020–25 period medians, all countries with household-survey data.*

The three levels look like three stages of one process. At primary, the gap closed once the richest group reached near-full completion. At lower secondary, the gap began to close as the richest approached 90%. At upper secondary, the richest are still advancing quickly and the gap is widening.

The exploratory tests (stage 2) supported this pattern. In all 57 countries with data, proportional inequality was larger at upper secondary than at primary. The poorest caught up faster than the richest at primary but not at upper secondary. Across countries, the upper-secondary gap rose with income up to about 5,500 dollars of GDP per capita (PPP) and then fell.

The confirmatory test (H2, 59 test-set countries) refined the picture:

- **Primary:** wealth parity rises clearly (+0.0055 a year), and the absolute gap narrows by 0.46 points a year.
- **Upper secondary:** proportional parity also rises, but more slowly (+0.0031 a year), while the absolute gap **widens** by 0.56 points a year. The average parity index is 0.29.
- **Decision:** H2 is **partly supported**. The gap narrows at primary, but "persists at upper secondary" could not be shown on the primary measure, because parity there is improving slowly rather than standing still.

The two measures answer different questions. Proportional parity asks how the poor are doing *relative to* the rich; the absolute gap asks how many points separate them. At upper secondary the poor improve from a very low base while the rich keep improving too, so both statements are true at once: the poor are catching up in relative terms, and the distance in points is growing.

**Gender.** Girls are ahead of boys in completion at every level, and the gender gap varies more among the poorest households than among the richest (stage 2, exploratory).

### 3.3 Wider access has not lowered learning

![Within-country effect of access on PISA outcomes](../figures/fig_x_h1_access_effects.png)

A common concern is that expansion brings in weaker students and pulls down average achievement. H1 tested this on 42 test-set countries with PISA data (2003–2025). The tested quantity was the **within-country effect**: how a country's outcomes change when its access rises relative to its own average, which removes lasting differences between rich and poor countries.

| Outcome | Effect of a 10-point rise in access | 95% CI |
|---|---|---|
| Mathematics mean | −2.4 points | [−12.1; 7.3] |
| Reading mean | +5.3 points | [−5.5; 16.1] |
| Share below Level 2, mathematics | +1.0 points | [−3.0; 4.6] |
| Share below Level 2, reading | −2.4 points | [−6.1; 1.3] |
| Socioeconomic gap (Q4 − Q1), mathematics | −0.4 points | [−8.4; 7.6] |
| Socioeconomic gap (Q4 − Q1), reading | −1.3 points | [−9.4; 6.8] |

None of the six tests was significant, and the effects do not point in one direction. **H1 is not supported.** Where sensitivity analyses do give a significant result, it runs the other way: measured by completion, a 10-point rise in access goes with a 12.7-point rise in reading. The intervals are wide, so the right reading is "a decline cannot be shown", not "there is no effect".

The share of 15-year-olds that PISA represents (the coverage index) also rose in many countries. Contrary to expectation, countries that widened coverage also raised their scores, and a precedence check (RI-CLPM; Hamaker et al., 2015) found no sign that coverage follows access. The composition effect that H1 assumed did not appear in the data.

### 3.4 Türkiye

![Türkiye's access indicators and the upper-middle-income trend](../figures/fig_v_turkiye_trends.png)

**Access.** Türkiye's upper-secondary out-of-school rate fell from 52% in 2000 to 6% in 2022, and its tertiary enrolment rose by 5.3 points a year. Both trends were about four to five times as fast as the upper-middle-income average (stage 3). Completion rates also point upwards, but five survey observations are too few to confirm the trend.

**Adult attainment.** The share of adults (25+) with at least upper-secondary education rose from 13% to 41%, still well below the upper-middle-income (56%) and OECD (76%) averages. Fast gains among the young will take decades to reach the adult population.

![Türkiye's PISA means, 2003–2025](../figures/fig_zb_h3_mean_trends.png)

**Learning (H3).** Türkiye's mathematics mean rose from 423 in 2003 to 462 in 2025, about 1.7 points a year, which is significant; without the 2025 cycle it is not. The rise in reading is not significant. Over the same period the share of 15-year-olds represented by PISA doubled, from 36% to 74%. Taking this into account, using the cross-country pattern from H1, Türkiye's gain largely matches what would be expected of a country that widened coverage this much. Part of the narrowing distance to the OECD average also comes from the OECD's own decline (mathematics: 502 in 2003, 469 in 2025).

![Socioeconomic gap in Türkiye (Q4 − Q1)](../figures/fig_zc_h3_escs_gap.png)

**The socioeconomic gap.** In mathematics the evidence is inconclusive. In reading, the plan's decision rule was formally met, but only because the correction for multiple tests weakened a significant narrowing; without 2015, the reading gap narrows significantly. The evidence therefore points, against the hypothesis, towards a narrowing gap. **H3 gives a mixed result.**

---

## 4. Discussion: what the theories say

**Reproduction theory is supported only in part.** Bourdieu and Passeron expect expansion to preserve class inequality. In proportional terms, the data show clear convergence at primary and slow convergence at upper secondary, and Türkiye's reading gap tends to narrow. Expansion has not simply reproduced inequality.

**MMI and EMI describe the upper-secondary pattern well.** The widening absolute gap at upper secondary, and the fact that the poorest complete it at a third of the rate of the richest, fit the argument that inequality persists until the top group is saturated and then moves up a level. The inverted U across GDP per capita points the same way: the gap grows as a country's upper-secondary system starts to expand and shrinks once the richest group approaches saturation. MMI's core prediction, that convergence begins only after saturation, could not be tested directly, because saturated observations are rare and parity is already close to 1 once saturation is reached.

**The human capital view is right about learning, not about inequality.** The concern that quality falls as access widens is not confirmed: access and learning rose together. But expansion has not closed gaps by itself at the higher levels.

**A Marxist reading: the role of the economy.** Bowles and Gintis (1976) argue that schooling follows the structure of the economy. The main models treat GDP per capita as a confounder; read the Marxist way, GDP is a mediator through which economic change shapes education. When GDP is removed from the H2 model, the yearly rise in wealth parity grows from 0.0055 to 0.0091 at primary and from 0.0031 to 0.0066 at upper secondary. In other words, roughly 40% of the narrowing at primary and about half at upper secondary goes together with economic growth. Removing GDP from the H1 models does not change any learning result. Economic development thus accompanies much of the equalisation in access, while the link between access and learning does not depend on it. This is consistent with a Marxist reading, but also with modernisation theory; these data cannot separate the two.

---

## 5. Implications

| Stakeholder | Implication |
|---|---|
| **International development organisations** | The equity frontier has moved to upper secondary. Programmes that target only primary enrolment address a largely closed gap. In low-income countries, progress stalled around 2009; the remaining children need different approaches, not more of the same. |
| **Governments** | Track learning and equity alongside enrolment. Expansion did not lower learning in the countries studied, so fear of a quality drop is not a reason to slow access. |
| **Türkiye's policymakers** | Access is no longer the main problem. The next frontiers are adult attainment and the quality and equity of learning. Türkiye's PISA gains should be read together with the rise in coverage. |
| **Private-sector education stakeholders and consultants** | Growth is concentrated in upper secondary and tertiary participation, especially in middle-income countries, where the rich–poor gap is also largest. |

---

## 6. How strong is the evidence?

| Finding | Status | Strength |
|---|---|---|
| Access grew over 2000–2025 | Confirmatory (stage 3) | Very strong |
| Progress slowed after 2015 | Confirmatory (stage 3) | Strong |
| Wealth parity rises at primary | Confirmatory (H2) | Strong |
| Upper-secondary parity rises more slowly; absolute gap widens | Confirmatory (H2) | Moderate (difference in slopes borderline, p = 0.055) |
| Inequality is larger at upper secondary in every country | Exploratory (stage 2) | Strong, not tested on the test set |
| Inverted U between GDP and the upper-secondary gap | Exploratory (stage 2) | Moderate, sensitive to influential cases |
| No evidence that access lowers learning | Confirmatory (H1) | Moderate (wide intervals) |
| Türkiye's access grew faster than its peers' | Confirmatory (stage 3) | Very strong |
| Türkiye's mathematics rose | Confirmatory (H3) | Weak (depends on 2025) |
| Türkiye's reading gap narrows | Confirmatory (H3), against the hypothesis | Weak to moderate |

---

## 7. Limitations

- **Coverage.** Wealth breakdowns come from household surveys and exist mostly for low- and middle-income countries; findings on inequality apply mainly to them. PISA covers mostly middle- and high-income countries.
- **Associations, not causes.** Within-country effects remove lasting differences between countries but are not causal effects.
- **Power.** H1 rests on 42 countries with 4–5 PISA cycles each; Türkiye's trends rest on 8 cycles. Intervals are wide.
- **Measurement changes.** PISA moved to computer-based testing in 2015; in 2025 Türkiye's open education schools and vocational training centres were not in the sampling frame (OECD, 2026). UNESCO revised Türkiye's 2023 values in November 2026; the analysis keeps the pre-specified February 2026 release.
- **A design weakness.** In H3's rule for the socioeconomic gap, the correction for multiple tests made the "does not narrow" hypothesis easier to support. This is stated openly; the rule was not changed after results were seen.
- **Out of scope.** Spatial analysis and population-weighted global means were excluded by design.

---

## 8. Reproducibility

All code, plans and deviation logs are in this repository. Raw data is not included; download steps are in the [README](../README.md#reproduce). The 24 recorded deviations (D1–D24) and whether each was made after results were seen are listed in [`DEVIATIONS.md`](../DEVIATIONS.md).

---

## 9. AI use statement

This project used Anthropic's Claude model (Opus 5.5) and the Claude Code tool.

- **Research design:** The research questions, hypotheses, theoretical frame, analysis plan and statistical methods were refined in discussion with Claude. Claude offered proposals and criticism; all final decisions were made by the author.
- **Data and code:** The SQL scripts and Python code were written and run by Claude Code. The author obtained the data and accepted the data providers' terms of use.
- **Writing:** The Turkish and English text of the reports was written by Claude, then reviewed, corrected and approved by the author.
- **Verification:** The author checked every piece of code, every test and every report; no output was committed to the repository without review. Hypotheses and decision rules were recorded before the corresponding tests were run (pre-registration), and every later change is documented in `DEVIATIONS.md`. Claude Code compared the PISA estimates with the values published by the OECD and checked the figures in the reports against the source tables.
- **Responsibility:** The author is responsible for the findings and interpretations.

---

## References

Bourdieu, P. & Passeron, J.-C. (1977). *Reproduction in Education, Society and Culture.* London: Sage.

Bowles, S. & Gintis, H. (1976). *Schooling in Capitalist America.* New York: Basic Books.

Hamaker, E. L., Kuiper, R. M. & Grasman, R. P. P. P. (2015). A critique of the cross-lagged panel model. *Psychological Methods*, 20(1), 102–116.

Lucas, S. R. (2001). Effectively maintained inequality. *American Journal of Sociology*, 106(6), 1642–1690.

OECD (2026). *PISA 2025 Technical Report.* Paris: OECD Publishing.

Raftery, A. E. & Hout, M. (1993). Maximally maintained inequality. *Sociology of Education*, 66(1), 41–62.

# Education Access & Inequality Analytics: SDG 4, 2000–2025

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-T--SQL-CC2927?logo=microsoftsqlserver&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-notebooks-F37626?logo=jupyter&logoColor=white)
![Data](https://img.shields.io/badge/data-UNESCO%20UIS%20%7C%20World%20Bank%20%7C%20OECD%20PISA-0072BC)
![Stage](https://img.shields.io/badge/status-complete-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

*[Türkçe sürüm: README.tr.md](README.tr.md)*

An end-to-end analysis of how access to education, inequality and learning have changed across 217 countries since 2000, with a dedicated module on Türkiye. Built on UNESCO's official SDG 4 data, World Bank indicators and OECD PISA.

> **Status:** Complete. **Read the [final report](reports/05_final_report.en.md)** ([PDF](reports/05_final_report.en.pdf)) for the combined findings; the four stage reports hold the technical detail.
> Stage 3 and stage 4 results are **confirmatory** (pre-registered rules, held-out countries); the other insights are **descriptive** or **exploratory**.

---

## The question

Access to education has expanded worldwide over the last 25 years. But **where has progress slowed, who is being left behind, and does more access mean more learning?**

## Who this is for

| Stakeholder | What this analysis answers |
|---|---|
| **International development organisations** | Where has progress stalled, and where should resources go next? |
| **Government officials** | How does my country compare with its peers, and which groups are falling behind? |
| **Private-sector education stakeholders** | At which levels and in which country groups is participation growing fastest? |
| **Consultants advising companies** | How is the educational profile of the future workforce changing? |

---

## Key insights (descriptive)

![Trends by wealth quintile: Q1 and Q5, absolute gap and WPIA (all countries)](figures/fig_c4_wealth.png)

**1. Access expanded, but progress has slowed.**
The out-of-school rate for primary-age children fell from 16.6% (2000) to 8.0% (2024), but most of the gain came before 2008. At lower-secondary level the rate has been flat at around 12% since 2010. Tertiary enrolment rose steadily from 20% to 52%.
*(Unweighted country means; see note on weighting below.)*

**2. Low-income countries have stalled at the "last mile".**
Primary out-of-school rates in low-income countries fell from 48% to 25% by 2009, then stopped improving. Two out of three upper-secondary-age children in these countries are still out of school.

**3. Inequality has moved up the education ladder.**
The completion gap between the richest and poorest 20% of households:

| Level | 2000–04 | 2020–25 | Direction |
|---|---|---|---|
| Primary | 38 pts | 11 pts | Closing |
| Lower secondary | 42 pts | 31 pts | Closing |
| Upper secondary | 34 pts | 40 pts | **Widening** |

The pattern is consistent with one process at three stages: the gap closes only after the richest group approaches full completion. At upper secondary, it has not yet.

**4. Country groups are converging at the bottom and diverging at the top.**
At tertiary level, the enrolment gap between high- and low-income countries widened from 41 to 65 percentage points.

**5. More access has not meant more learning.**
While access expanded, the share of lower-secondary students reaching minimum reading proficiency fell by 0.14 points per year on average. *(Stage 4 found no evidence that wider access caused this decline; see below.)*

**6. Türkiye: rapid gains in access, slower gains in adult attainment.**
- Upper-secondary out-of-school rate: **52% (2000) → 6% (2022)**; Türkiye moved from the bottom/middle third to the top third of countries.
- Lower-secondary maths proficiency rose from 33% to 60%, above the upper-middle-income average.
- Adults (25+) with at least upper-secondary education: 13% → 41%, still well below the upper-middle-income (56%) and OECD (76%) averages.

> **Weighting matters.** Unweighted means describe the *typical country*; population-weighted UIS aggregates describe the *typical child*. They can diverge sharply (e.g. China drives the upper-middle-income tertiary series). Both are reported.

### What the exploratory tests added (stage 2)

- **Inequality grows at every step up the ladder.** In all 57 countries with data, proportional inequality is larger at upper secondary than at primary.
- **The poor catch up at primary, not at upper secondary.** At primary, the poorest 20% gained faster than the richest; at upper secondary there is no sign of convergence.
- **Middle-income countries carry the widest gap.** The rich–poor gap at upper secondary peaks at around $5,500 GDP per capita (PPP), a lower-middle-income level.

Full results: [stage 2 report](reports/02_bivariate_report.en.md).

### Confirmed on held-out countries (stage 3)

- **Access is rising, but progress has slowed since 2015.** Six of seven access indicators improved over 2000–2025 (completion +0.6 to +0.9 points a year). After 2015 the gains in primary completion and the fall in secondary out-of-school rates nearly stopped; no indicator accelerated.
- **Income groups differ in pace only at primary,** where high-income countries have hit the ceiling. At higher levels all groups move at a similar speed and the level gaps persist.
- **Türkiye outpaces its peers at upper secondary and tertiary level:** its upper-secondary out-of-school rate fell about four times, and tertiary enrolment rose about five times, as fast as the upper-middle-income average.

Full results: [stage 3 report](reports/03_timeseries_report.en.md).

### Hypothesis tests (stage 4)

- **No evidence that wider access lowered learning (H1 not supported).** Across 42 held-out countries, rising access to lower secondary education was not linked to lower PISA scores, more low performers or a wider rich–poor gap; some checks show reading improving as access widens.
- **The wealth gap narrows, but less at upper secondary (H2 partly supported).** Wealth parity in completion rises clearly at primary and slowly at upper secondary, where the absolute gap is still widening and the poorest complete at about a third of the rate of the richest.
- **Türkiye: rising scores, no evidence of a frozen gap (H3 mixed).** Mathematics rose by about 1.7 points a year (2003–2025, driven partly by 2025); the socioeconomic gap in reading tends to narrow rather than persist.

Full results: [stage 4 report](reports/04_hypotheses_report.en.md).

## Implications

- **The frontier has moved to upper secondary.** Equity efforts targeting only primary education are addressing a largely closed gap.
- **Low-income countries need a different approach.** The remaining out-of-school children are the hardest to reach; continuing the same strategies is unlikely to restart progress.
- **Track learning, not only enrolment.** Expansion without learning gains is a quality risk.
- **For Türkiye,** the next frontier is adult attainment and the quality and equity of learning, not access.

---

## Deliverables

| Output | Status |
|---|---|
| Clean country-year panel (2000–2025) and PISA cohort linkage table | Done |
| SQL data pipeline (load, map, derive, link, check) | Done |
| Descriptive notebooks and figures | Done |
| Bivariate exploratory tests and report | Done |
| Time-series inference and report | Done |
| Hypothesis tests and models (H1–H3) and report | Done |
| Combined final report, English and Turkish (Markdown and PDF) | Done |

## Data

| Source | Content | Version |
|---|---|---|
| [UNESCO UIS SDG 4 bulk data](https://databrowser.uis.unesco.org/resources) | Access, equity and learning indicators | Feb 2026 release |
| [World Bank WDI](https://data.worldbank.org) | GDP per capita (PPP), school entry age, primary duration, income groups | Nov 2026 |
| [OECD PISA](https://www.oecd.org/en/about/programmes/pisa/pisa-data.html) | Student-level scores and socio-economic index | 2000–2025 cycles |

Raw data is **not** included in this repository. See [Reproduce](#reproduce) for download steps.

**Coverage caveat:** wealth breakdowns come from household surveys (DHS, MICS) and exist for ~125 countries, mostly low- and middle-income. Findings on inequality apply mainly to these countries.

## Approach

- **Theory in brief:** The analysis tests whether educational expansion reduces inequality by itself (human capital view) or whether advantaged groups keep their lead by moving it to higher levels (Bourdieu's reproduction theory; Maximally and Effectively Maintained Inequality). Details are in the report.
- **Pre-registration:** Hypotheses, variable roles and decision rules were written and committed before any test ([`docs/analysis_plan.md`](docs/analysis_plan.md)). Every change is logged in [`DEVIATIONS.md`](DEVIATIONS.md).
- **Exploration / test split:** Countries are split 50/50 (stratified by income group). New ideas come from the exploration half; hypotheses are tested only on the other half.
- **Cohort linking:** Each PISA cohort is linked to the education conditions it actually experienced (school entry, end of primary, lower secondary), using country-specific entry ages and durations.
- **Models:** Fractional logit (GEE) for bounded rates, mixed models for continuous outcomes, survey-correct PISA estimation (10 plausible values, 80 replicate weights).

## Statistical methods

| Purpose | Methods |
|---|---|
| Assumption checks | Kolmogorov–Smirnov, skewness and kurtosis, central limit theorem |
| Categorical association | Fisher–Freeman–Halton exact test, adjusted standardised residuals, Cramér's V |
| Group differences | One-way and Welch ANOVA, Tukey and Games–Howell, Kruskal–Wallis and Dunn, polynomial contrasts, Jonckheere–Terpstra |
| Repeated measures | Repeated-measures ANOVA (Greenhouse–Geisser), Friedman, Page trend test |
| Paired comparisons | Paired t-test, Wilcoxon signed-rank, Pitman–Morgan test, MAD bootstrap |
| Relationships | Pearson (Fisher z CI), Spearman, partial correlation, quadratic fit, Cook's distance |
| Trends over time | Fractional logit GEE (average marginal effects), linear mixed models, piecewise regression, Mann–Kendall, Theil–Sen, sign test, HAC (Newey–West) standard errors |
| Error control and effect sizes | Holm correction, bootstrap confidence intervals, Cohen's d / dz / f, η², ε², rank-biserial |
| Hypothesis tests | Mixed models with within–between decomposition, mediation with cluster bootstrap, equivalence tests (TOST), RI-CLPM, PISA plausible values with replicate weights (Fay BRR), linking errors |

## Tools

SQL Server · Python (pandas, statsmodels, SciPy, pingouin) · Jupyter

## Repository structure

```
├── sql/                    # 01_create_and_load.sql … 06_quality_checks.sql (SQL Server)
├── python/                 # wb_wide_to_long.py (World Bank wide → long conversion)
├── notebooks/              # 00_export_sql, 00_country_split, 01_descriptive_statistics,
│                           # 02_normality_homogeneity, 03_exploratory_pivot_gender_group,
│                           # 04_trends, 05_turkiye,
│                           # 06a–06d bivariate tests, 07a–07b time series, 08a–08d hypotheses (.ipynb)
├── data/
│   ├── extract/            # analysis tables exported from SQL Server (CSV)
│   └── processed/          # country_split.csv, World Bank long-format inputs (raw data not included)
├── outputs/                # notebook outputs: descriptives/, assumptions/, exploratory/, trends/, turkiye/
├── figures/                # figures used in the README and reports
├── docs/                   # analysis_plan.md, plan_update_2026-12-11.md
├── reports/                # 01–04 stage reports, 05 final report (.en.md / .tr.md, final report also .pdf)
├── DEVIATIONS.md
├── LICENSE
├── README.md
└── README.tr.md
```

## Reproduce

1. Download the UIS SDG 4 bulk file and the World Bank indicators listed above into `data/raw/`.
2. Run `python/wb_wide_to_long.py` on the World Bank files.
3. Run `sql/01` to `sql/06` in order on SQL Server (set the folder paths at the top of `01`).
4. Run the notebooks in numerical order.

## Roadmap

| Stage | Content | Status |
|---|---|---|
| 1 | Data pipeline and descriptive analysis | ✅ |
| 2 | Bivariate exploratory analysis (exploration set) | ✅ |
| 3 | Time-series inference (test set) | ✅ |
| 4 | Hypothesis tests and models (test set, Türkiye) | ✅ |
| 5 | Combined final report | ✅ |

## Limitations

- Country-level patterns do not necessarily hold for individuals within countries (ecological fallacy).
- SDG 4 indicators describe all children of an age group in a given year, not the tested PISA cohort itself.
- Income groups and OECD membership use current classifications for all years.
- PISA tests only 15-year-olds in school; coverage differs strongly across countries and over time.

## AI use

This project used Anthropic's Claude model (Opus 5.5) and the Claude Code tool.

- **Research design:** The research questions, hypotheses, theoretical frame, analysis plan and statistical methods were refined in discussion with Claude. Claude offered proposals and criticism; all final decisions were made by the author.
- **Data and code:** The SQL scripts and Python code were written and run by Claude Code. The author obtained the data and accepted the data providers' terms of use.
- **Writing:** The Turkish and English text of the reports was written by Claude, then reviewed, corrected and approved by the author.
- **Verification:** The author checked every piece of code, every test and every report; no output was committed to the repository without review. Hypotheses and decision rules were recorded before the corresponding tests were run (pre-registration), and every later change is documented in `DEVIATIONS.md`. Claude Code compared the PISA estimates with the values published by the OECD and checked the figures in the reports against the source tables.
- **Responsibility:** The author is responsible for the findings and interpretations.

## Contact

**Yusuf Onur Şimşek** · [GitHub](https://github.com/yusufosimsek) · [LinkedIn](https://linkedin.com/in/yusuf-onur-simsek)

## License

Code is released under the [MIT License](LICENSE). Source data remains subject to the terms of UNESCO UIS, the World Bank and the OECD.

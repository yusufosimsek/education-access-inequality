# DEVIATIONS

Deviations from [`docs/analysis_plan.md`](docs/analysis_plan.md) (2026-12-11). Source of D1–D6: [`docs/plan_update_2026-12-11.md`](docs/plan_update_2026-12-11.md), section A. Rule (plan, preamble): every change records the date,
what changed, why, and whether results had been seen at that point.

| # | Date | Change | Reason | Results seen at that point |
|---|---|---|---|---|
| D1 | 2026-12-11 | Descriptive statistics were computed on **all countries**, not only on the exploration set (plan §4.1). | Execution order. | Descriptives only. No hypothesis test. No decision rule changed afterwards. |
| D2 | 2026-12-11 | Bounded 0–100 outcomes (`rofst_*`, `cr_*`, `prof_*`) are modelled with **fractional logit** (binomial family, logit link, GEE with exchangeable correlation, clusters = countries) as the **main** model. The normal linear mixed model is kept as the **reference** model and reported as a sensitivity analysis. Plan §4.4 had the reverse (linear main, logit robustness). | Residual diagnostics showed boundary effects (floor at 0, ceiling at 100) and heavy tails. | Descriptives and residual diagnostics only. No hypothesis test. |
| D3 | 2026-12-11 | Model comparison rule added: main vs reference model are compared on AIC/QIC and residual diagnostics. **The choice is never made on the basis of hypothesis-test results.** If both models agree in direction and significance, the finding is reported as robust; if they disagree, both are reported and discussed. | Author's strategy: normal model as reference, alternative distributions evaluated against it. | As D2. |
| D4 | 2026-12-11 | Exploratory analyses added (plan_update section B): level × income pivot, gender (inductive), group-level (pseudo-panel) series. Labelled exploratory, kept separate from H1–H3. | Author's request after descriptives. | Descriptives only. |
| D5 | 2026-12-11 | Descriptive trend extraction added for all dimensions and for Türkiye (plan_update sections C–D). | Author's request. | Descriptives only. |
| D6 | 2026-12-11 | Normality and Levene homogeneity tests were added to the descriptive stage (not in the plan). Rules used are documented inside the normality notebook by the author. | Author's request. | — |
| D7 | 2026-12-11 | A piecewise (segmented) model with a break in 2015 was added to the linear trend models as a sensitivity analysis. | Descriptive trends showed that progress has slowed. | Descriptives only. |
| D8 | 2026-12-11 | The World Bank variable "Refugee population by country of asylum" (SM.POP.REFG) was added to H1 as a sensitivity analysis. | Abductive hypothesis on Türkiye (Tümen, 2018). | Descriptives only. |
| D9 | 2026-12-15 | [`docs/stage2_plan.md`](docs/stage2_plan.md) added for stage 2 (unit definition, normality rule applied to the quantity each test uses, Holm correction). Written before the tests. | Fixing the stage 2 rules before any bivariate test. | Descriptives only. |
| D10 | 2026-12-15 | [`docs/stage2_plan.md`](docs/stage2_plan.md) extended with the 06b (ANOVA), 06c (t-tests and variance comparison) and 06d (correlations) sections: tests, decision flow, sensitivity analyses and Holm families. Each section was written before its own tests were run. | Fixing the rules of each test family before running it. | Yes, for earlier families only: 06a results were seen before 06b was written, 06a–06b before 06c, 06a–06c before 06d. No section's own results were seen before it was written. |
| D11 | 2026-12-15 | Stage 4 models (H1–H3) will use **one access indicator per model** (out-of-school rate, completion rate or gross enrolment, never together). VIF values will be checked and reported for every model. Ek (3. aşama planı): Göstergeler arasındaki yüksek korelasyon (r = .70–.95) nedeniyle faktör analizi yapılmaz; göstergeler birbirine mekanik olarak bağlıdır ve hipotezler tek tek göstergelerin katsayılarını gerektirir. | Stage 2 correlations (06d, `corr_spearman_matrix.csv`) showed that access indicators and log GDP are strongly correlated (mostly \|ρ\| 0.70–0.95), so using more than one access indicator in a model would cause serious multicollinearity. | Yes: stage 2 exploration-set results had been seen. Test-set results had not; the H1–H3 hypotheses, outcomes and decision rules are unchanged. |
| D12 | 2026-12-18 | AIC/QIC değerleri GEE ve karma modeller arasında karşılaştırılamaz (GEE yarı olabilirlik kullanır, karma model tam olabilirlik). Sınırlı oranlar için ana model fractional logit GEE'dir. Doğrusal karma model, model seçimi için değil, sonuçların tutarlılığını görmek için referans olarak raporlanır. Bu madde D3'ün bilgi ölçütleriyle model karşılaştırması kısmının yerini alır. | 3. aşama planı ([`docs/stage3_plan.md`](docs/stage3_plan.md)) yazılırken D3'teki AIC/QIC karşılaştırmasının iki model ailesi arasında geçersiz olduğu görüldü. | Keşif seti (2. aşama) sonuçları görülmüştü; 3. aşama zaman serisi sonuçları ve test seti sonuçları görülmemişti. |

## Exploratory hypotheses

Any new hypothesis that comes out of the exploratory notebooks (plan_update B) is written here
**before** it is checked on the test set.

| # | Date | Hypothesis | Source (notebook / figure) | Checked on test set? |
|---|---|---|---|---|
| | | | | |

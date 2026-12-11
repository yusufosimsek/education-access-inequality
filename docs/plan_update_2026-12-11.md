# Plan Update — 2026-12-11

**Applies to:** `analysis_plan.md` (2026-12-11). This file does **not** replace it; it adds to it.
**Status at time of writing:** Descriptive statistics, normality and homogeneity checks have been run.
**No hypothesis test (H1–H3) has been run.** No decision rule, threshold or variable role in
`analysis_plan.md` is changed by this file.

Instructions for the executor (incl. AI coding assistants):
1. Copy section A into `DEVIATIONS.md` (create it if missing).
2. Implement sections B–E.
3. Section F contains interpretation text written by the author. Insert it **verbatim** into the
   descriptive notebook, each block under the table or figure it refers to. Do not rephrase it.
   Where a number in F differs from the notebook output, keep the notebook number and flag the
   difference to the author instead of silently editing the text.
4. Notebook narrative language: Turkish (as in the existing notebooks). Code, variable names
   and file names: English.

---

## A. Entries for `DEVIATIONS.md`

| # | Date | Change | Reason | Results seen at that point |
|---|---|---|---|---|
| D1 | 2026-12-11 | Descriptive statistics were computed on **all countries**, not only on the exploration set (plan §4.1). | Execution order. | Descriptives only. No hypothesis test. No decision rule changed afterwards. |
| D2 | 2026-12-11 | Bounded 0–100 outcomes (`rofst_*`, `cr_*`, `prof_*`) are modelled with **fractional logit** (binomial family, logit link, GEE with exchangeable correlation, clusters = countries) as the **main** model. The normal linear mixed model is kept as the **reference** model and reported as a sensitivity analysis. Plan §4.4 had the reverse (linear main, logit robustness). | Residual diagnostics showed boundary effects (floor at 0, ceiling at 100) and heavy tails. | Descriptives and residual diagnostics only. No hypothesis test. |
| D3 | 2026-12-11 | Model comparison rule added: main vs reference model are compared on AIC/QIC and residual diagnostics. **The choice is never made on the basis of hypothesis-test results.** If both models agree in direction and significance, the finding is reported as robust; if they disagree, both are reported and discussed. | Author's strategy: normal model as reference, alternative distributions evaluated against it. | As D2. |
| D4 | 2026-12-11 | Exploratory analyses added (section B): level × income pivot, gender (inductive), group-level (pseudo-panel) series. Labelled exploratory, kept separate from H1–H3. | Author's request after descriptives. | Descriptives only. |
| D5 | 2026-12-11 | Descriptive trend extraction added for all dimensions and for Türkiye (sections C–D). | Author's request. | Descriptives only. |
| D6 | 2026-12-11 | Normality and Levene homogeneity tests were added to the descriptive stage (not in the plan). Rules used are documented inside the normality notebook by the author. | Author's request. | — |

---

## B. Exploratory analyses (not hypotheses)

All outputs in this section carry the label **"Keşifsel bulgu"** in the notebook. Nothing here is
used to confirm H1–H3. Any new hypothesis that comes out of this section is written into
`DEVIATIONS.md` as an exploratory hypothesis **before** it is checked on the test set.

### B1. Level × income-group pivot (descriptive, all countries)
One table per indicator family; rows = level, columns = income group (Low, Lower-middle, Upper-middle, High).

| Level | Cells contain |
|---|---|
| Primary, Lower secondary, Upper secondary | `rofst`, `cr`, `cr_q1`, `cr_q5`, `gap_abs`, `wpia`: median, IQR, n countries, n country-years |
| Tertiary | `ger_tertiary` only (no wealth breakdown exists) |

- Mark every cell based on fewer than 20 countries with a dagger (†) and a footnote. This affects the wealth breakdowns of the High-income group (13–14 countries).
- Use median and IQR for variables that did not meet the normality rule; mean and SD for those that did.

### B2. Gender (inductive, **exploration set only**)
Add to `an.indicator_map` (run `sql/02_indicator_map.sql` discovery first; **remove the line
`AND l.indicator_id NOT LIKE '%.[FM]'`** so sex-specific codes are listed):

| var_name | Guessed code (verify) | Description |
|---|---|---|
| `cr_1_f`, `cr_1_m` | `CR.1.F`, `CR.1.M` | Primary completion, girls / boys |
| `cr_2_f`, `cr_2_m` | `CR.2.F`, `CR.2.M` | Lower secondary completion |
| `cr_3_f`, `cr_3_m` | `CR.3.F`, `CR.3.M` | Upper secondary completion |
| `cr_1_gpia`, `cr_2_gpia` | `CR.1.GPIA`, `CR.2.GPIA` | Gender parity, primary / lower secondary |
| `cr_x_q1_f`, `cr_x_q1_m` | `CR.x.Q1.F`, `CR.x.Q1.M` | Poorest quintile by sex (intersection), x = 1, 2, 3 |
| `cr_x_q5_f`, `cr_x_q5_m` | `CR.x.Q5.F`, `CR.x.Q5.M` | Richest quintile by sex |

Questions to describe:
1. GPIA by level and income group.
2. Intersection: is the gender gap different in the poorest vs the richest quintile? (e.g. `cr_3_q1_f − cr_3_q1_m` vs `cr_3_q5_f − cr_3_q5_m`)
3. Trend of GPIA by level (section C rules).

### B3. Group-level series (pseudo-panel; Deaton, 1985)
Unit of analysis = income group × year, independent of individual countries.
1. Load `SDG_DATA_REGIONAL.csv` into `raw.sdg_regional` (same 6 columns as the national file). List distinct region IDs and keep the World Bank income-group aggregates (IDs start with `WB:`; verify exact names).
2. For each access and equity variable, build two series per income group:
   - **UIS official aggregate** (population-weighted; group membership as defined by UIS).
   - **Our unweighted country mean** (group membership fixed to the current WB classification).
3. Plot both on the same axes. The gap between them answers: how much do small countries and changing group membership move the picture?
4. Descriptive only (4 groups per year: no inference). State the ecological-fallacy caveat under every figure.

---

## C. Descriptive trend extraction (time series)

Purpose: describe the direction and shape of change. **No forecasting, no ARIMA, no extrapolation.**

### C1. Rules by data type
| Data type | Variables | Series construction | Trend shown |
|---|---|---|---|
| Annual administrative | `rofst_*`, `ger_tertiary` | Annual mean across countries, 2000–2025. Interpolation rules of plan §4.3 apply; every point flagged `observed` / `uis_estimate` / `our_imputed`. 95% CI by country-level bootstrap (2,000 resamples). | OLS slope (pp/year) + LOESS curve |
| Survey-based (sparse) | `cr_*`, wealth and gender breakdowns, `wpia`, `gap_abs_*` | **No annual series, no imputation.** Five-year periods: 2000–04, 2005–09, 2010–14, 2015–19, 2020–25. Period median + IQR, with n countries per period. Also scatter of all observed points with LOESS. | Period-to-period change + LOESS |
| Learning | `prof_*`, PISA | Assessment years only. | Points + LOESS; slope only where ≥ 4 time points |

### C2. Dimensions
1. Overall (all countries).
2. By income group (4 lines per figure).
3. By education level (primary → tertiary on one figure for `rofst`/`cr`).
4. By wealth quintile: Q1 vs Q5 per level, with the absolute gap and WPIA as separate panels (see F3 for why both are needed).
5. By sex (exploration set only, B2).
6. Group-level: UIS aggregate vs our unweighted mean (B3).

Each trend figure gets a short caption: direction, size of change (start → end), n countries, share of estimated/imputed points.

---

## D. Türkiye module (descriptive)

### D1. Descriptives
For every variable with Türkiye data: n observations, first and last year, number of real vs estimated values, latest value, value in 2000 (or first available), change.

### D2. Breakdowns
- Wealth: Q1 vs Q5 by level, absolute gap, WPIA (survey years only).
- Sex: GPIA by level, plus the wealth × sex intersection if available.
- Location: LPIA (upper secondary).
- Position: `tur_gap_oecd`, `tur_gap_umic` by year; `tur_percentile` shown as an **ordinal** band (e.g. bottom / middle / top third), never as a continuous line.

### D3. Time series
- Türkiye's own series with OECD and upper-middle-income means on the same axes (unweighted country means, Türkiye excluded from the benchmarks, as in `an.tur_position`).
- Mark **2012** (Law 6287, "4+4+4", 12-year compulsory education) with a vertical line. Descriptive marker only; no interrupted-time-series test (not in the plan).
- Mark **2015** (PISA mode change to computer-based testing) on PISA figures.
- Note in the text: `SE.PRM.AGES` shows Türkiye's entry age as 6 in all years; the 2012 change to 66 months is not reflected in the WDI series.
- PISA (2003–2025): added when the microdata step is done (plan §3.3).

---

## E. Notebook conventions

1. **Every notebook starts with a markdown cell titled "Bu sayfada"** containing:
   - Amaç (purpose, 1–2 sentences)
   - Girdiler (input tables/files)
   - Adımlar (numbered list of what the notebook does)
   - Çıktılar (figures/tables/files produced)
   - Veri seti kapsamı: `tüm ülkeler` / `keşif seti` / `test seti`
   - İlgili plan bölümü (e.g. "analysis_plan §6.3", "plan_update B2")
2. Every table and figure is followed by a markdown interpretation cell. Where section F provides the text, use it; otherwise leave a cell with `> Yorum: (yazar tarafından eklenecek)`.
3. Exploratory outputs are labelled "Keşifsel bulgu"; confirmatory outputs (test set) are labelled "Doğrulayıcı test".
4. Suggested notebook order:
   `01_descriptive_statistics` → `02_normality_homogeneity` → `03_exploratory_pivot_gender_group` → `04_trends` → `05_turkiye` → `06_inference` → `07_modelling`.

---

## F. Interpretation text (insert verbatim, Turkish)

> Not: Aşağıdaki yorumlar tüm ülkeler üzerinden hesaplanmış tanımlayıcı istatistiklere dayanmaktadır. Hipotez testi niteliği taşımamakta, doğrulayıcı değerlendirmeler test seti üzerinde yapılacaktır.

### F1. Veri kapsamı
Ülke-yıl düzeyindeki eksiklik `rofst_*` göstergelerinde %42–50, tamamlama oranlarında yaklaşık %78, gelir kırılımlı göstergelerde ise yaklaşık %88'dir. Gelir kırılımlı veriler büyük ölçüde DHS ve MICS gibi hane anketlerinden geldiğinden yüksek gelirli ülkelerden yalnızca 13–14'ünde gözlem bulunmaktadır. Bu nedenle H2'ye ilişkin bulguların düşük ve orta gelirli ülkeler için geçerli olduğu kabul edilmekte, yüksek gelir grubuna ait ortalamaların seçim yanlılığı taşıyabileceği göz önünde bulundurulmaktadır. Nitekim bu gruptaki ortaokul WPIA ortalaması (0,664), üst-orta gelir grubunun ortalamasının (0,671) altında kalmaktadır.

Düşük gelirli ülkelerde ortaokul düzeyi yeterlilik verisi neredeyse bulunmamaktadır (okumada 0, matematikte 3 gözlem). PISA da ağırlıklı olarak orta ve yüksek gelirli ülkeleri kapsadığından H1'e ilişkin bulgular en yoksul ülkelere genellenemez.

Kohort pencerelerinin medyanı tek bir gerçek gözleme dayanmakta, değerlerin ortalama %25'i ise tahmin niteliği taşımaktadır. Bu durum, H1'deki kohort değişkenlerinin ölçüm hatasının yüksek olacağına işaret etmektedir.

### F2. Erişim
Ülke başına ortalama yıllık değişim (yalnızca gerçek gözlemler):

| | İlkokul | Ortaokul | Lise | Yükseköğretim |
|---|---|---|---|---|
| Tamamlama oranı (yüzde puan/yıl) | +0,60 | +0,77 | +0,83 | +0,96 (brüt kayıt) |
| Okul dışında kalma oranı (yüzde puan/yıl) | −0,12 | −0,27 | −0,58 | – |

Kademe yükseldikçe ilerlemenin hızlandığı görülmektedir. İlkokuldaki görece yavaş değişimin, pek çok ülkenin bu kademede tavana yaklaşmış olmasından kaynaklandığı düşünülmektedir. Gelir grupları arasındaki fark belirgindir: lise çağındaki çocukların okul dışında kalma oranı düşük gelirli ülkelerde %67, yüksek gelirli ülkelerde ise %12'dir. Bu tablo, ana araştırma sorusuna betimsel düzeyde olumlu yanıt vermektedir.

### F3. Eşitsizlik
Gelir dilimlerine göre tamamlama oranlarının ortalama yıllık değişimi:

| | En yoksul %20 (Q1) | En zengin %20 (Q5) | WPIA |
|---|---|---|---|
| İlkokul | +1,04 | +0,37 | +0,010 |
| Ortaokul | +1,30 | +0,88 | +0,012 |
| Lise | +0,93 | +1,21 | +0,010 |

İlkokul ve ortaokulda en yoksul dilim daha hızlı ilerlerken lisede en zengin dilimin daha hızlı ilerlediği görülmektedir. Lisede en zengin dilimin doyuma (%95) ulaştığı ülke-yılların oranının yalnızca %7,5 olması, bu örüntünün azami korunan eşitsizlik (MMI) yaklaşımının öngörüsüyle uyumlu olduğunu düşündürmektedir.

Buna karşın WPIA üç kademede de yılda yaklaşık 0,01 iyileşmektedir. Mutlak fark ile oransal fark arasındaki bu ayrışma, en yoksul dilimin lisede düşük bir başlangıç düzeyinden (ortalama %26) yükselmesinden kaynaklanmaktadır: oransal fark daralırken puan farkı büyüyebilmektedir. Plandaki ana ölçüt (WPIA) ve kalıcılık sınırı (yılda ±0,005) göz önüne alındığında, H2'nin "lisede kalıcıdır" bileşeninin ana ölçütle desteklenmeyebileceği, ikincil ölçütle (mutlak fark) ise desteklenebileceği öngörülmektedir. Bu bir test sonucu değildir; karar kuralları değiştirilmeyecek, iki ölçütün ayrışması raporda tartışılacaktır.

Ortalama mutlak fark kademe yükseldikçe büyümektedir: ilkokulda 23, ortaokulda 35, lisede 41 yüzde puan. Eşitsizlik kayması (`ineq_shift`) neredeyse tüm gözlemlerde pozitiftir (ortalama 0,41, en düşük değer −0,03); yani eşitsizlik lisede ilkokula göre hemen her ülkede daha büyüktür.

Lisedeki mutlak fark gelir gruplarına göre ters U biçimi çizmektedir: düşük gelirli ülkelerde 28, alt-orta gelirlilerde 39, üst-orta gelirlilerde 46 yüzde puan. Farkın, eğitimin yayılmaya başlamasıyla birlikte büyüdüğü ve en yüksek düzeye Türkiye'nin de içinde bulunduğu üst-orta gelir grubunda ulaştığı görülmektedir.

### F4. Öğrenme
Ortaokul düzeyinde okuma yeterliliği yılda ortalama 0,14 yüzde puan (SH 0,07) gerilemekte, matematikte ise belirgin bir değişim gözlenmemektedir (−0,01). İlkokul matematiğinde artış (+0,47) görülmekle birlikte bu değer yalnızca 25 ülkeye dayanmaktadır. Erişim artarken ortaokul okuma becerilerinin gerilemesi H1 ile uyumlu bir görüntü sunmaktadır; ancak bileşim etkisi henüz kontrol edilmemiş, incelenen dönem OECD genelindeki düşüşü de kapsamaktadır.

### F5. Cinsiyet
Lise tamamlamada cinsiyet eşitlik endeksinin medyanı 1,05'tir; küresel düzeyde kızların bir miktar önde olduğu görülmektedir. Bu tablonun en yoksul dilimde tersine dönüp dönmediği keşifsel analizde (B2) incelenecektir.

### F6. Varyans homojenliği
Gelir grupları arasında varyans homojenliği `gap_abs_3` için sağlanmış (Levene p = 0,338), `prof_read_lowsec` için sağlanamamıştır (p < 0,001). Büyük örneklemlerde Levene testi küçük farkları da anlamlı bulduğundan varyans oranları da raporlanmıştır (sırasıyla 1,9 ve 2,3). Modellerde ülke düzeyinde kümelenmiş standart hatalar kullanıldığından heterojenlik çıkarımı engellememekte, yalnızca raporda belirtilmektedir.
*(Executor: state in the notebook whether "oran" is the ratio of the largest to the smallest **variance** or **standard deviation**.)*

### F7. Diğer gözlemler
- Üst-orta gelir grubunda `rofst_1` dağılımının fazlalık basıklığı 28'dir; birkaç uç değerin varlığına işaret eden bu durumun çatışma yaşayan ülkelerden kaynaklandığı düşünülmektedir. Uç değerler analizden çıkarılmamakta, keşif setinde adlandırılarak raporlanmaktadır. *(Executor: list the country-years with |z| > 3 for `rofst_1` and `rofst_2`, exploration set only.)*
- Yükseköğretim brüt kayıt oranında en yüksek değer 166'dır. Bu tür değerlerin yabancı öğrenci oranı yüksek küçük ülkelerden kaynaklandığı düşünülmektedir. *(Executor: name the country.)*
- Keşif seti 110, test seti 107 ülkeden oluşmakta; gelir grupları iki sete dengeli dağılmaktadır.
- Lisede en zengin dilimin doyuma ulaştığı ülke-yıl sayısı 52'dir. Planda isteğe bağlı olarak yer alan sağkalım analizi için olay sayısının sınırlı kalacağı öngörülmektedir.

## Reference
Deaton, A. (1985). Panel data from time series of cross-sections. *Journal of Econometrics*, 30(1–2), 109–126.

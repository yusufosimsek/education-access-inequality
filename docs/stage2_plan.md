# Aşama 2 planı: iki değişkenli keşifsel çıkarım

**Tarih:** 2026-12-15
**Durum:** Testler çalıştırılmadan önce yazıldı. Bu dosyadaki kurallar sonuçlara bakılarak değiştirilmez; değişiklik zorunlu olursa `DEVIATIONS.md`'ye kaydedilir.
**İlişkili kayıt:** `DEVIATIONS.md`, D9.

## Genel kurallar

1. **Birim: ülke.** Her ülke tek satırdır. Düzey soruları için 2015–2025 dönem değeri, değişim soruları için eğim kullanılır.
2. **Normallik kararı testin kullandığı büyüklük üzerinden verilir** (grup dağılımları, farklar ya da eğimler). Kural: KS testi → çarpıklık ve basıklık ±3 → şekil ve merkezi limit teoremi. Normal kabul edilirse parametrik test ana sonuç, non-parametrik test duyarlılık analizidir; kabul edilmezse yalnızca non-parametrik test kullanılır.
3. **Çoklu test:** Her test ailesi içinde Holm düzeltmesi, α = 0,05.
4. Her sonuçta **etki büyüklüğü ve %95 güven aralığı** raporlanır.
5. Tüm sonuçlar **"Keşifsel bulgu"** olarak etiketlenir.

Veri seti: yalnızca keşif seti (`data/processed/country_split.csv`, `split = exploration`). Test setine dokunulmaz.

## 06a: Gelir grubu × en zengin dilimin doyumu (ki-kare ailesi)

**Değişkenler**
- Bağımsız: `income_group`, sıralı (Low < Lower middle < Upper middle < High).
- Bağımlı (her kademe ayrı test): `q5_saturated_1`, `q5_saturated_2`, `q5_saturated_3` (`cr_x_q5 >= 95` → 1).

**Ülke düzeyine indirgeme**
- Ana tanım: 2015–2025 arasında doyum değişkeninin gözlendiği en son yıldaki değer.
- Duyarlılık tanımı: 2015–2025 arasında en az bir yıl 1 ise 1.
- Bu dönemde gözlemi olmayan ülkeler dışarıda kalır; her test için n raporlanır.

**Testler** (her kademe için ana tanımla, sonra duyarlılık tanımıyla)
- Pearson ki-kare bağımsızlık testi (süreklilik düzeltmesi yok).
- Beklenen değeri 5'in altında olan hücrelerin oranı %20'yi aşarsa ana sonuç Fisher-Freeman-Halton kesin testidir (r×c); Pearson yine raporlanır.
- Gelir grubu sıralı olduğu için ek olarak doğrusal eğilim testi (linear-by-linear association).
- Etki büyüklüğü: Cramér's V, bootstrap %95 güven aralığı (2.000 tekrar, seed 2026).
- Düzeltilmiş standartlaştırılmış artıklar, |z| > 1,96 işaretli.
- Holm ailesi: ana tanımın üç kademe testi.

**Bu dosya yazılırken belirlenen uygulama ayrıntıları** (kullanıcı metninde belirtilmeyen noktalar; sonuç görülmeden sabitlendi)
- Gelir grubu `country_split.csv`'deki sınıflamadan alınır (bugünkü sınıflama, bütün yıllar için).
- Holm'a giren p değeri, kurala göre seçilen ana testin (Pearson ya da Fisher-Freeman-Halton) ham p değeridir.
- Fisher-Freeman-Halton p değeri: kenar toplamları sabit tüm tabloların tam sayımıyla, olasılığı gözlenen tablonunkine eşit ya da ondan küçük tabloların olasılıkları toplanır (göreli tolerans 1e-7).
- Doğrusal eğilim testi: M² = (N − 1) r², gelir grubu puanları 1–4, doyum 0/1; sd = 1, iki yönlü p. Üç eğilim testi ayrı bir Holm ailesidir. Duyarlılık tanımının üç ana testi ve üç eğilim testi de kendi içlerinde ayrı Holm aileleridir. Duyarlılık sonuçları karar için değil, ana sonucun sağlamlığını göstermek için raporlanır.
- Bootstrap: ülkeler gelir grubu içinde iadeli yeniden örneklenir (satır toplamları sabit), yüzdelik güven aralığı. Bir sütunu boş kalan yeniden örneklemlerde V = 0 alınır ve sayısı raporlanır.
- Hiç ülkesi olmayan gelir grubu satırı tablodan çıkarılır ve raporlanır. Bir sütun tamamen boşsa test hesaplanmaz.
- Genel kural 2 (normallik) bu ailede uygulanmaz: testler kategorik sayımlar üzerindedir, sürekli bir büyüklük yoktur.

## 06b: ANOVA ailesi

**Eklenme tarihi:** 2026-12-15, testler çalıştırılmadan önce. Genel kurallar (birim, normallik, Holm, etki büyüklüğü, "Keşifsel bulgu" etiketi) bu aile için de geçerlidir.

**Bağımsız değişken:** `income_group`, sıralı (Low < Lower middle < Upper middle < High), `country_split.csv`'deki sınıflama.

### Testler ve ülke düzeyine indirgeme

| Aile | Test | Bağımlı değişken | Ülke değeri |
|---|---|---|---|
| A (düzey) | A1 | `gap_abs_3` | 2015–2025 gözlemlerinin medyanı (`panel_derived`) |
| A (düzey) | A2 | `cr_3_wpia` | 2015–2025 gözlemlerinin medyanı |
| B (ilerleme hızı) | B1 | `expansion_rate[rofst_1]` | `country_var_stats`, `n_obs_real >= 5` |
| B (ilerleme hızı) | B2 | `expansion_rate[rofst_2]` | aynı |
| B (ilerleme hızı) | B3 | `expansion_rate[rofst_3]` | aynı |
| C (kademeler arası) | C1 | `gap_abs_1`, `gap_abs_2`, `gap_abs_3` | 2015–2025 medyanları; yalnızca üç kademede de değeri olan ülkeler |

**Küçük grup kuralı:** n < 5 olan gelir grupları omnibus testten, post hoc testlerden ve kontrast/eğilim testlerinden çıkarılır; tablolarda ve grafiklerde betimsel olarak gösterilir. Çıkarılan gruplar raporlanır.

### Karar akışı (A ve B)

1. **Normallik:** Omnibus testine giren her gelir grubunda ANOVA artıkları (ülke değeri − grup ortalaması) üzerinden: Lilliefors düzeltmeli KS p ≥ 0,05 → normal; değilse çarpıklık ve fazla basıklık (yanlılık düzeltmeli) ikisi de ±3 içinde → normal kabul; değilse normal değil. 06b'de bu iki adımın kararı otomatik verilir. Üçüncü adım (şekil ve merkezi limit teoremi) için her grubun Q-Q grafiği notebook'ta gösterilir; yazar farklı karar verirse `USER_LABELS` ile geçersiz kılar ve bu, `DEVIATIONS.md`'ye kaydedilir. Normal kabul için **bütün** gruplar kuralı sağlamalıdır.
2. **Normal kabul edilirse:** Levene (medyan merkezli, Brown-Forsythe) p ≥ 0,05 → klasik tek yönlü ANOVA + Tukey HSD; p < 0,05 → Welch ANOVA + Games-Howell. Duyarlılık: Kruskal-Wallis.
3. **Normal kabul edilmezse:** yalnızca Kruskal-Wallis + Dunn testi (test içinde Holm düzeltmeli).
4. **Sıralı gelir grubu:**
   - Parametrik yolda doğrusal ve kuadratik polinom kontrastları. Katsayılar, teste giren grupların sıra numaraları (1–4) için ağırlıksız ortogonal polinomlardır (4 grup: doğrusal −3, −1, 1, 3; kuadratik 1, −1, −1, 1). Homojen yolda havuzlanmış MSE ve sd = N − k; Welch yolunda grup varyanslarıyla SE ve Welch-Satterthwaite sd. İki yönlü p. Kuadratik kontrast tahmini negatifse ters U yönündedir (A1'in betimsel gözlemi).
   - Parametrik olmayan yolda Jonckheere-Terpstra eğilim testi: iki yönlü, permütasyon p değeri (10.000 permütasyon, seed 2026). Parametrik yolda da duyarlılık olarak hesaplanır.
5. **Etki büyüklüğü:** ANOVA için η² ve ω² (klasik kareler toplamından), Kruskal-Wallis için ε² = H (N + 1) / (N² − 1). Bootstrap %95 GA: ülkeler gelir grubu içinde iadeli yeniden örneklenir (2.000 tekrar, seed 2026), yüzdelik aralık.

### Karar akışı (C)

1. **Normallik:** Kademeler arası üç fark (ortaokul − ilkokul, lise − ortaokul, lise − ilkokul) üzerinden, aynı kural; üçü de sağlamalıdır.
2. **Normal kabul edilirse:** tekrarlı ölçümler ANOVA; Mauchly küresellik testi p < 0,05 ise Greenhouse-Geisser düzeltmeli p. Post hoc: eşleştirilmiş t testleri. Duyarlılık: Friedman.
3. **Normal kabul edilmezse:** yalnızca Friedman + Conover post hoc.
4. **Page eğilim testi:** öngörülen sıra ilkokul < ortaokul < lise (fark liseye doğru büyür), tek yönlü (scipy varsayılanı).
5. **Etki büyüklüğü:** tekrarlı ölçümler ANOVA için kısmi η², Friedman için Kendall's W. Bootstrap %95 GA: ülkeler iadeli yeniden örneklenir (2.000 tekrar, seed 2026).

### Holm aileleri

| Aile | İçerik |
|---|---|
| A | A1 ve A2'nin ana yol omnibus testi |
| B | B1, B2, B3'ün ana yol omnibus testi |
| C | C1'in ana yol omnibus testi ve ana yolun üç ikili karşılaştırması (eşleştirilmiş t ya da Conover) |
| A-eğilim, B-eğilim | Her ailede ana yola ait kontrast (doğrusal, kuadratik) ya da Jonckheere-Terpstra testleri |
| A-duyarlılık, B-duyarlılık | Parametrik yoldaki testlerin Kruskal-Wallis sonuçları; parametrik yoldaki testlerin Jonckheere-Terpstra sonuçları ayrı bir duyarlılık-eğilim ailesidir |
| C-duyarlılık | Parametrik yol seçilirse Friedman |

- Page testi tek testtir, düzeltme uygulanmaz.
- Tukey HSD ve Games-Howell kendi aile içi düzeltmelerini kullanır; Dunn testi test içinde Holm ile düzeltilir.
- Duyarlılık sonuçları karar için değil, ana sonucun sağlamlığını göstermek için raporlanır. "Uyuşma": ana ve duyarlılık testinin Holm düzeltilmiş p değerleri α = 0,05'in aynı tarafında mı.

## 06c: t-testleri ve varyans karşılaştırması

**Eklenme tarihi:** 2026-12-15, testler çalıştırılmadan önce. Genel kurallar bu aile için de geçerlidir. Bütün testler iki yönlüdür; farkın yönü ayrıca raporlanır.

### Testler ve ülke düzeyine indirgeme

| Aile | Test | Karşılaştırma | Ülke değeri |
|---|---|---|---|
| T-A | TA1–TA3 | `expansion_rate[cr_x_q5]` − `expansion_rate[cr_x_q1]`, eşleştirilmiş (x = 1, 2, 3) | `country_var_stats`, her iki eğimde `n_obs_real >= 5`; yalnızca iki eğimi de olan ülkeler. Pozitif fark: zenginler daha hızlı ilerliyor |
| T-B | TB1 | `ineq_shift` (= `cr_1_wpia` − `cr_3_wpia`), tek örneklem, referans 0 | 2015–2025 medyanı |
| T-C | TC1–TC3 | `cr_x_f` − `cr_x_m`, eşleştirilmiş | 2015–2025 döneminde ikisinin de gözlendiği yıllardan her birinin medyanı |
| V | V1–V3 | (`cr_x_q1_f` − `cr_x_q1_m`) ile (`cr_x_q5_f` − `cr_x_q5_m`) farklarının yayılımı, bağımlı örneklemler | Fark her ülke-yılda (iki bileşen de gözlenmişse) hesaplanır, 2015–2025 medyanı alınır; iki dilimde de değeri olan ülkeler |

### Karar akışı (T-A, T-B, T-C)

1. **Normallik:** eşleştirilmiş testlerde farklar, tek örneklem testinde değişkenin kendisi üzerinden; 06b ile aynı uygulama (Lilliefors düzeltmeli KS p ≥ 0,05 → normal; değilse çarpıklık ve fazla basıklık ±3 içinde → normal kabul; değilse normal değil). Q-Q grafikleri notebook'ta; yazar `USER_LABELS` ile geçersiz kılabilir (DEVIATIONS kaydıyla).
2. **Normal kabul edilirse:** t testi ana sonuç, Wilcoxon işaretli sıra testi duyarlılık.
3. **Normal kabul edilmezse:** yalnızca Wilcoxon işaretli sıra testi.
4. **Wilcoxon uygulaması:** `scipy.stats.wilcoxon`, sıfır farklar atılır (`zero_method="wilcox"`), p yöntemi scipy varsayılanı (küçük örneklemde kesin, aksi hâlde normal yaklaşım).
5. **Etki büyüklüğü:** t için Cohen's dz = ortalama fark / farkların SS'si; Wilcoxon için sıra-çift serisi korelasyonu r = (W⁺ − W⁻) / (W⁺ + W⁻). Bootstrap %95 GA: ülkeler (çiftler) iadeli yeniden örneklenir, 2.000 tekrar, seed 2026, yüzdelik aralık.
6. **Orijinal birimde fark:** t yolunda ortalama fark ve t tabanlı %95 GA; Wilcoxon yolunda medyan fark ve bootstrap %95 GA. İkisi de her testte raporlanır; ana yolunki ana sonuçtur.

### Karar akışı (V)

1. **Normallik:** Q1 ve Q5 cinsiyet farklarının her biri için aynı kural. İkisi de normal kabul edilirse Pitman-Morgan testi ana sonuç, MAD oranı bootstrap testi duyarlılık; aksi hâlde yalnızca MAD oranı bootstrap testi (genel kural 2).
2. **Pitman-Morgan:** S = Q1 + Q5 ve D = Q1 − Q5 arasındaki korelasyon r; t = r √(n − 2) / √(1 − r²), sd = n − 2. Etki büyüklüğü: SS oranı (Q1 / Q5), bootstrap %95 GA.
3. **MAD oranı:** MAD normal-tutarlı ölçekte (×1,4826). Oran = MAD(Q1) / MAD(Q5); ülkeler iadeli yeniden örneklenir (2.000 tekrar, seed 2026), yüzdelik %95 GA. p değeri bootstrap dağılımından: p = 2 · min(P(log oran ≤ 0), P(log oran ≥ 0)), en küçük değer 1 / 2.000 ile sınırlanır. Oran > 1: cinsiyet farkı en yoksul dilimde daha değişken.
4. Fig K için SS ve MAD değerlerinin GA'ları da aynı bootstrap'tan alınır.

### Holm aileleri

| Aile | İçerik |
|---|---|
| T-A | TA1–TA3'ün ana yol testi |
| T-B | TB1 (tek test) |
| T-C | TC1–TC3'ün ana yol testi |
| V | V1–V3'ün ana yol testi |
| Duyarlılık | Her ailede parametrik yoldaki testlerin Wilcoxon (V'de MAD bootstrap) sonuçları ayrı bir Holm ailesidir |

"Uyuşma": ana ve duyarlılık testinin Holm düzeltilmiş p değerleri α = 0,05'in aynı tarafında mı ve fark aynı yönde mi.

## 06d: Korelasyonlar

**Eklenme tarihi:** 2026-12-15, testler çalıştırılmadan önce. Genel kurallar bu aile için de geçerlidir. Bütün testler iki yönlüdür.

### Testler

| Aile | Test | x | y | Ülke değeri |
|---|---|---|---|---|
| R-G | RG1 | `log_gdp_pc_ppp` | `rofst_3` | 2015–2025 medyanları (`panel_derived`; `log_gdp_pc_ppp` = ln(`gdp_pc_ppp`), yıllık değerlerin medyanı) |
| R-G | RG2 | `log_gdp_pc_ppp` | `cr_3` | aynı |
| R-G | RG3 | `log_gdp_pc_ppp` | `cr_3_wpia` | aynı |
| R-G | RG4 | `log_gdp_pc_ppp` | `gap_abs_3` | aynı |
| R-H | RH1 | `expansion_rate[rofst_2]` | `expansion_rate[prof_read_lowsec]` | `country_var_stats`, her iki eğimde `n_obs_real >= 5` |
| R-H | RH2 | `expansion_rate[rofst_2]` | `expansion_rate[prof_math_lowsec]` | aynı |

Her testte yalnızca iki değeri de olan ülkeler kullanılır. `rofst_2` eğimi negatifse erişim genişliyor demektir; bu yüzden R-H'de negatif korelasyon "erişim daha hızlı genişleyen ülkelerde yeterlilik daha hızlı artıyor" anlamına gelir.

### Karar akışı

1. **Normallik:** x ve y'nin her biri için 06b/06c ile aynı uygulama (Lilliefors düzeltmeli KS p ≥ 0,05 → normal; değilse çarpıklık ve fazla basıklık ±3 içinde → normal kabul; değilse normal değil). Q-Q grafikleri notebook'ta; yazar `USER_LABELS` ile geçersiz kılabilir (DEVIATIONS kaydıyla).
2. **İkisi de normal kabul edilirse:** Pearson r ana sonuç, Spearman ρ duyarlılık. **Biri bile normal değilse:** yalnızca Spearman ρ.
3. **Güven aralıkları:** Pearson için Fisher z; Spearman için ülkeler (çiftler) iadeli yeniden örneklenerek bootstrap yüzdelik aralığı (2.000 tekrar, seed 2026). Spearman p değeri `scipy.stats.spearmanr` (t yaklaşımı).
4. **Etki büyüklüğü:** r ya da ρ ve karesi. Eşikler |katsayı|: < 0,1 önemsiz, 0,1 küçük, 0,3 orta, 0,5 büyük.

### Ek kontroller (sonucu değiştirmez, yalnızca raporlanır)

- **Doğrusal olmama:** Her RG testi için y ~ x ve y ~ x + x² (x ortalamadan arındırılmış) OLS uyumları; R², R² farkı ve kuadratik terimin t testi p değeri. Betimsel kontroldür, Holm uygulanmaz.
- **Etkili gözlemler:** y ~ x doğrusal OLS uyumunda Cook's distance > 4/n olan ülkeler listelenir; ana yolun katsayısı bu ülkeler çıkarılarak yeniden hesaplanır. Bu duyarlılık sonuçları her ailede ayrı bir Holm ailesidir; "uyuşma" = aynı işaret ve Holm kararının aynı olması.
- **Kısmi korelasyon (R-H):** `log_gdp_pc_ppp` (2015–2025 medyanı) kontrol edilerek; ilgili RH testinin yolu normal ise kısmi Pearson (Fisher z GA, sd düzeltmeli; `pingouin.partial_corr`), değilse kısmi Spearman (bootstrap GA). Üç değişkeni de olan ülkeler. Holm ailesi: "R-H kısmi" (RH1, RH2).

### Holm aileleri

| Aile | İçerik |
|---|---|
| R-G | RG1–RG4'ün ana yol testi |
| R-H | RH1–RH2'nin ana yol testi |
| R-H kısmi | RH1–RH2'nin kısmi korelasyonu |
| Duyarlılık | Her ailede Spearman duyarlılık testleri ayrı bir aile; etkili gözlemler çıkarılmış sonuçlar ayrı bir aile |

"Uyuşma": ana ve duyarlılık sonucunun aynı işarette olması ve Holm kararlarının α = 0,05'in aynı tarafında kalması.

### Betimsel ısı haritası (Fig O)

Ülke düzeyinde 2015–2025 medyanlarıyla `rofst_1–3`, `cr_1–3`, `ger_tertiary`, `cr_3_wpia`, `gap_abs_3`, `prof_read_lowsec`, `prof_math_lowsec`, `log_gdp_pc_ppp` arasında ikili Spearman korelasyonları (çift bazında eksik değer atılır). Test yok, p değeri gösterilmez; hücrelerde ρ ve n. n < 10 olan çiftlerde katsayı gösterilmez.

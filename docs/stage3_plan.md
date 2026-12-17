# Üçüncü aşama planı: zaman serisi çıkarımları

**Tarih:** 18 Aralık 2026
**Durum:** Analizlerden **önce** yazılmıştır ve "Stage 3 plan: time-series inference rules (pre-registered)" commit'iyle kaydedilmiştir.
Sonuçlar görüldükten sonra bu kurallar değiştirilmez. Değişiklik gerekirse önce yazara sorulur ve [`DEVIATIONS.md`](../DEVIATIONS.md) dosyasına
tarih, değişiklik, gerekçe ve "sonuçlar görülmüş müydü" bilgisiyle yazılır.

İlgili kayıtlar: [`analysis_plan.md`](analysis_plan.md) §4.3, §4.4 ve §6.1; `DEVIATIONS.md` D2, D3, D7, D11 (ek) ve D12.

---

## 1. Soru

Test setindeki ülkelerde 2000–2025 döneminde erişim göstergeleri iyileşme yönünde değişmiş midir? Değişimin hızı 2015'ten (SDG başlangıcı)
sonra farklılaşmış mıdır? Eğilim gelir gruplarına göre farklılaşmakta mıdır? Türkiye'nin eğilimi kendi gelir grubunun eğilimiyle uyumlu mudur?

## 2. Göstergeler ve sütunlar

Kaynak: `data/extract/sdg_long.csv` (değer, `is_estimate`, `qualifier` bayraklarıyla birlikte). Sütun adları `panel_derived.csv` ile aynıdır.

| Gösterge | Sütun | UIS göstergesi | Veri türü | İyileşme yönü | Ölçek (modelde) |
|---|---|---|---|---|---|
| Okul dışı oranı, ilkokul | `rofst_1` | ROFST.1.CP | idari, yıllık | azalma | 0–1 |
| Okul dışı oranı, ortaokul | `rofst_2` | ROFST.2.CP | idari, yıllık | azalma | 0–1 |
| Okul dışı oranı, lise | `rofst_3` | ROFST.3.CP | idari, yıllık | azalma | 0–1 |
| Tamamlama oranı, ilkokul | `cr_1` | CR.1 | anket, seyrek | artış | 0–1 |
| Tamamlama oranı, ortaokul | `cr_2` | CR.2 | anket, seyrek | artış | 0–1 |
| Tamamlama oranı, lise | `cr_3` | CR.3 | anket, seyrek | artış | 0–1 |
| Yükseköğretim brüt okullaşma | `ger_tertiary` | GER.5T8 | idari, yıllık | artış | yüzde (100'ü aşabilir) |

`D11 (ek)` gereği her modelde tek bir gösterge bağımlı değişkendir; göstergeler birbirinin açıklayıcısı olarak kullanılmaz, faktör analizi yapılmaz.

## 3. Veri kuralları

1. **Ülkeler:** Yalnızca test seti (`data/processed/country_split.csv`, `split = test`, 107 ülke). Keşif setine bu aşamada dokunulmaz.
   Türkiye (keşif setinde) yalnızca 07b'de ve ayrımdan bağımsız olarak incelenir; 07a'daki modellere girmez.
2. **Dönem ve zaman:** 2000–2025; `t = yıl − 2000`.
3. **Gelir grubu:** `country_split.csv` içindeki güncel Dünya Bankası sınıflaması (tüm yıllar için sabit). Gelir grubu eksik ülke olursa M4'ten çıkarılır ve raporlanır.
4. **Ölçek:** `rofst_*` ve `cr_*` 100'e bölünerek 0–1 aralığına çevrilir. 0 ve 1 değerleri olduğu gibi kalır (fractional logit bunlara izin verir).
   `ger_tertiary` yüzde olarak bırakılır.
5. **Ana veri (M1–M4):**
   - Gözlenen değerler ve UIS/ulusal tahminler (`is_estimate = 1`) birlikte kullanılır.
   - İdari göstergelerde (`rofst_*`, `ger_tertiary`) analysis_plan §4.3'teki interpolasyon, 04_trends'teki uygulamasıyla aynen uygulanır:
     yalnızca iki bilinen değer arasında doğrusal interpolasyon, dışdeğerleme yok, en çok 4 ardışık eksik yıl, ülke-gösterge başına en az 5 gerçek
     (tahmin olmayan) gözlem. Bu koşulu sağlamayan ülkelerin mevcut değerleri interpolasyonsuz olarak kullanılır.
   - Anket göstergelerinde (`cr_*`) §4.3 gereği **hiç** interpolasyon yapılmaz; yalnızca anket yılları kullanılır.
   - Her değer `observed` / `uis_estimate` / `our_imputed` bayrağı taşır; payları raporlanır.
6. **Yalnızca gerçek gözlem verisi (duyarlılık):** `is_estimate = 0` olan değerler; tahmin ve interpolasyon yok.
7. **Çoklu test:** α = 0,05, iki yönlü. Holm düzeltmesi her aile içinde ayrı uygulanır. Güven aralıkları düzeltilmemiş %95 aralıklardır.
8. PISA verisi bu aşamada kullanılmaz.

## 4. Modeller (her gösterge için ayrı)

### M1: ana model, fractional logit GEE
- `y ~ t`; binomial aile, logit bağlantı, küme = ülke, exchangeable çalışma korelasyonu, robust (sandviç) standart hata.
- Raporlanan: logit ölçeğinde zaman katsayısı β_t ve %95 GA; **ortalama marjinal etki (AME)**, yılda yüzde puan:
  AME = 100 · ortalama[β_t · p̂ (1 − p̂)], gözlemler üzerinden. AME'nin %95 GA'sı delta yöntemiyle, robust kovaryans matrisinden hesaplanır.
- Test: H0: β_t = 0 (robust Wald z). β_t ve AME'nin işareti aynıdır.
- **Karar (analysis_plan §6.1):** Erişim iyileşiyor = zaman etkisi iyileşme yönünde (`rofst` negatif, `cr` pozitif) **ve** Holm p < 0,05.
  Holm p < 0,05 ama yön tersse "kötüleşiyor"; Holm p ≥ 0,05 ise "anlamlı eğilim yok".
- **`ger_tertiary` istisnası:** Bu gösterge 100'ü aşabildiği için fractional logit kullanılamaz. `ger_tertiary` için ana model M2'dir
  (doğrusal karma model); zaman etkisi = sabit `t` katsayısı (yüzde puan/yıl). TS-A ailesine bu sonuçla girer.

### M2: referans model, doğrusal karma model
- `y ~ t + (1 + t | ülke)`; REML, ülke için rastgele kesişim ve rastgele eğim (aralarında kovaryans serbest).
- Oranlar 0–1 ölçeğinde kestirilir, eğim 100 ile çarpılarak yüzde puan/yıl olarak raporlanır (AME ile aynı birim).
- Yakınsama: sırasıyla `lbfgs`, `bfgs`, `powell`, `nm` optimizasyonları denenir; ilk yakınsayan raporlanır. Hiçbiri yakınsamazsa en iyi
  olabilirlikli uyum "yakınsama uyarısı" bayrağıyla raporlanır. Rastgele eğim modelden **çıkarılmaz**.
- **Kalıntıların normalliği (proje kuralı):** koşullu kalıntılar üzerinde (1) Lilliefors-KS p ≥ 0,05 → normal; (2) değilse çarpıklık ve
  fazla basıklık mutlak değerce ≤ 3 → normal kabul; (3) değilse normal değil; şekil Q-Q grafiğiyle ve küme sayısı üzerinden merkezi limit teoremiyle
  yorumlanır. Sonuç tabloda raporlanır; M2 referans olduğu için normallik kararı hiçbir sonucu değiştirmez.
- **D12:** AIC/QIC değerleri GEE ile karma model arasında karşılaştırılmaz. M2, model seçimi için değil tutarlılık için raporlanır.

### M3: 2015 kırılmalı parçalı model
- `y ~ t + post`, `post = max(0, t − 15)`. Model ailesi M1 ile aynıdır (`ger_tertiary` için M2 ailesi, rastgele kısım `(1 + t | ülke)`).
- Eğim farkı = β_post (logit ölçeğinde; `ger_tertiary` için yüzde puan/yıl). Test: H0: β_post = 0.
- Raporlanan: β_post ve %95 GA; iki dönemin AME'leri (2000–2014 gözlemleri üzerinden β_t, 2015–2025 gözlemleri üzerinden β_t + β_post ile)
  ve AME farkı, delta yöntemli %95 GA'larla.
- **Karar:** Holm p < 0,05 ise 2015 sonrası eğim öncekinden farklıdır; yön AME farkının işaretiyle (iyileşme hızlandı / yavaşladı) okunur.

### M4: gelir grubu etkileşimi
- `y ~ t × gelir_grubu` (referans: düşük gelir). Model ailesi M1 ile aynı (`ger_tertiary` için M2 ailesi).
- Test: üç etkileşim teriminin toplu robust Wald testi (sd = 3; `ger_tertiary` için sabit etkiler üzerinden Wald χ²).
- Raporlanan: Wald χ², sd, p; her gelir grubunun AME'si (o grubun gözlemleri üzerinden) ve %95 GA. M4, 07b'de Türkiye karşılaştırması için de kullanılır.
- **Karar:** Holm p < 0,05 ise eğilim gelir gruplarına göre farklılaşmaktadır.

### Holm aileleri

| Aile | İçerik | Test sayısı |
|---|---|---|
| TS-A | Küresel eğilim: M1'de zaman etkisi (`ger_tertiary` için M2) | 7 |
| TS-B | 2015 kırılması: M3'te eğim farkı (β_post) | 7 |
| TS-C | Gelir grupları arası eğilim farkı: M4'te toplu Wald testi | 7 |

Bir göstergede model kurulamazsa (ör. yeterli ülke yoksa) aile o testsiz düzeltilir ve durum raporlanır.

## 5. Duyarlılık analizleri

Duyarlılık analizleri ayrı Holm aileleri oluşturur (TS-A-AR1, TS-A-GERCEK) ya da betimseldir. Ana kararı değiştirmezler; ana sonuçla çeliştikleri yerler
ayrıca listelenir. **Çelişki** tanımı: karar kategorisinin (iyileşiyor / anlamlı eğilim yok / kötüleşiyor) değişmesi ya da etkinin işaretinin dönmesi.

1. **AR(1) çalışma korelasyonu:** M1, exchangeable yerine AR(1) çalışma korelasyonuyla (zaman aralıkları `t` üzerinden, düzensiz aralıklara izin
   verilerek). `ger_tertiary` için karşılığı Gauss aileli, kimlik bağlantılı GEE'dir (AR(1)). Holm ailesi: TS-A-AR1.
2. **Yalnızca gerçek gözlemler:** M1, `is_estimate = 0` değerleriyle, interpolasyonsuz (`ger_tertiary` için M2). Holm ailesi: TS-A-GERCEK.
3. **M1–M2 karşılaştırması:** her göstergede AME (M1) ile M2 sabit eğimi yön ve büyüklük olarak karşılaştırılır (oran ve fark).
   `ger_tertiary` için M2 ana model olduğundan karşılaştırma Gauss aileli exchangeable GEE ile yapılır. Betimseldir, test yoktur.
4. **Etkili ülkeler:** her ülke sırayla çıkarılarak M1 yeniden kestirilir (`ger_tertiary` için M2); AME'deki değişim (yüzde puan/yıl ve tam modele göre %)
   hesaplanır. En çok etkileyen 5 ülke listelenir ve tek bir ülke çıkarıldığında kararın değişip değişmediği raporlanır.
5. **Parametrik olmayan kontrol:**
   - Her ülke için Mann-Kendall testi (bağ düzeltmeli, iki yönlü, α = 0,05, ülke içinde düzeltme yok) ve Theil-Sen eğimi (yüzde puan/yıl), ana veri üzerinde.
   - Yalnızca en az 5 gözlemi olan ülkeler.
   - Raporlanan: iyileşme yönünde anlamlı eğilim gösteren ülkelerin oranı, kötüleşme yönünde anlamlı olanların oranı; Theil-Sen eğimi iyileşme yönünde
     olan ülkelerin oranı ve buna **işaret testi** (iki yönlü binom testi, p = 0,5; eğimi tam 0 olan ülkeler çıkarılır). İşaret testleri ayrı bir Holm ailesidir (TS-A-ISARET).

## 6. Türkiye (07b)

1. Türkiye ülke ayrımına bağlı değildir. Yedi göstergenin hepsi incelenir.
2. **Veri:** analysis_plan §6.1 gereği yalnızca gerçek gözlemler (`is_estimate = 0`), interpolasyonsuz, 2000–2025, yüzde ölçeği.
   Bir göstergede 5'ten az gerçek gözlem varsa model kurulmaz, durum raporlanır.
3. **Eğilim:** `y ~ t` OLS, Newey-West (HAC) standart hata; gecikme = ⌊4 (n/100)^(2/9)⌋.
4. **2023 kırılması:** iki sürüm raporlanır: (a) 2023 dahil (ana), (b) 2023 hariç (2000–2022). Veri 2023'te bittiği için (b), 2023 ve sonrasını dışlar.
   Ayrıca `tur_break_check.csv` tablosu: her gösterge için 2021, 2022, 2023, 2024 değerleri, 2022→2023 değişimi ve bu değişimin önceki yıllık
   değişimlerin ortalamasından kaç standart sapma uzakta olduğu (z = (Δ2023 − ortalama Δ) / SS Δ, 2000–2022 ardışık yıllar).
5. **Metadata notu:** Kırılmanın kaynağı (yöntem değişikliği, nüfus tahmini güncellemesi ya da gerçek değişim) UIS metadata dosyası bu aşamada
   erişilebilir olmadığından doğrulanamamıştır; iki sürüm birlikte raporlanır.
6. **Parçalı model:** `y ~ t + post` (`post = max(0, t − 15)`), OLS + HAC; eğim farkı ve iki dönemin eğimleri. 2015 öncesi ya da sonrası
   2'den az gözlem olan göstergelerde kurulmaz.
7. **Grupla karşılaştırma:** Türkiye'nin OLS eğimi (yüzde puan/yıl, 2023 dahil ve hariç) üst-orta gelir grubunun M4 AME'si ve %95 GA'sıyla
   karşılaştırılır (`ger_tertiary` için M4'ün karma model sürümündeki grup eğimi). Rapor: Türkiye eğimi grup GA'sının içinde mi, üstünde mi, altında mı.
   Bu karşılaştırma betimseldir; test edilmez. Grup eğimi test setinden geldiği için Türkiye bu tahmine katılmamıştır.
8. **Holm aileleri:** TR-A (yedi göstergenin eğilim testi, 2023 dahil sürüm), TR-B (2015 eğim farkı). 2023 hariç sürüm duyarlılıktır.

## 7. Çıktılar

- Notebook'lar: `notebooks/07a_timeseries_global.ipynb`, `notebooks/07b_timeseries_turkiye.ipynb`. Her birinin başında "Bu sayfada" bölümü,
  her test sonucunun altında Türkçe sade bir yorum hücresi.
- Tablolar: `outputs/timeseries/tables/` (CSV). Özet tablo `ts_summary.csv`: gösterge, model, tahmin, %95 GA, ham p, Holm p, karar.
- Grafikler: `outputs/timeseries/figures/`; raporda kullanılacaklar ayrıca `figures/` altında, `fig_q` harfinden başlayarak.
- Bütün sonuçlar test setinden gelir; ancak bu aşamadaki sorular analysis_plan §6.1'deki (RQ-G / RQ-T) erişim eğilimleridir. H1–H3 bu aşamada test edilmez.

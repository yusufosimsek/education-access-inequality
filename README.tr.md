# Eğitime Erişim ve Eşitsizlik Analitiği: SDG 4, 2000–2025

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-T--SQL-CC2927?logo=microsoftsqlserver&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-notebooks-F37626?logo=jupyter&logoColor=white)
![Data](https://img.shields.io/badge/veri-UNESCO%20UIS%20%7C%20Dünya%20Bankası%20%7C%20OECD%20PISA-0072BC)
![Stage](https://img.shields.io/badge/durum-tamamlandı-brightgreen)
![License](https://img.shields.io/badge/lisans-MIT-green)

*[English version: README.md](README.md)*

2000'den bu yana 217 ülkede eğitime erişimin, eşitsizliğin ve öğrenmenin nasıl değiştiğini inceleyen uçtan uca bir veri analizi. Türkiye için ayrı bir modül içerir. UNESCO'nun resmî SDG 4 verisine, Dünya Bankası göstergelerine ve OECD PISA verisine dayanır.

> **Durum:** Tamamlandı. Bütünleşik bulgular için **[nihai raporu](reports/05_final_report.tr.md)** ([PDF](reports/05_final_report.tr.pdf)) okuyun; teknik ayrıntılar dört aşama raporunda yer alıyor.
> 3. ve 4. aşamaların bulguları **doğrulayıcıdır** (önceden kaydedilmiş kurallar, ayrılmış ülke kümesi); diğer bulgular **betimsel** ya da **keşifseldir**.

---

## Soru

Son 25 yılda eğitime erişim dünya genelinde genişledi. Peki **ilerleme nerede yavaşladı, kimler geride kalıyor ve daha fazla erişim daha fazla öğrenme anlamına geliyor mu?**

## Kimler için?

| Paydaş | Analizin yanıtladığı soru |
|---|---|
| **Uluslararası kalkınma kuruluşları** | İlerleme nerede durdu, kaynaklar bundan sonra nereye yönlendirilmeli? |
| **Hükümet yetkilileri** | Ülkem benzer ülkelere göre nerede, hangi gruplar geride kalıyor? |
| **Özel sektördeki eğitim paydaşları** | Katılım hangi kademelerde ve hangi ülke gruplarında en hızlı artıyor? |
| **Şirketlere danışmanlık verenler** | Geleceğin işgücünün eğitim profili nasıl değişiyor? |

---

## Temel bulgular (betimsel)

![Servet dilimine göre trend: Q1 ve Q5, mutlak fark ve WPIA (tüm ülkeler)](figures/fig_c4_wealth.png)

**1. Erişim genişledi, ama ilerleme yavaşladı.**
İlkokul çağındaki çocukların okul dışında kalma oranı %16,6'dan (2000) %8,0'a (2024) düştü, ancak kazanımın büyük kısmı 2008'den önce gerçekleşti. Ortaokulda oran 2010'dan bu yana %12 civarında sabit. Yükseköğretimde brüt kayıt oranı ise %20'den %52'ye düzenli olarak yükseldi.
*(Ağırlıksız ülke ortalamaları; ağırlıklandırma notu aşağıda.)*

**2. Düşük gelirli ülkeler "son kilometrede" takıldı.**
Bu ülkelerde ilkokulda okul dışında kalma oranı 2009'a kadar %48'den %25'e indi, sonra ilerleme durdu. Lise çağındaki her üç çocuktan ikisi hâlâ okul dışında.

**3. Eşitsizlik eğitim basamaklarında yukarı taşındı.**
En zengin ve en yoksul %20'lik hane grupları arasındaki tamamlama farkı:

| Kademe | 2000–04 | 2020–25 | Yön |
|---|---|---|---|
| İlkokul | 38 puan | 11 puan | Kapanıyor |
| Ortaokul | 42 puan | 31 puan | Kapanıyor |
| Lise | 34 puan | 40 puan | **Açılıyor** |

Örüntü, aynı sürecin üç farklı aşamasına işaret ediyor: Fark ancak en zengin grup tam tamamlamaya yaklaştıktan sonra kapanıyor. Lisede bu eşiğe henüz ulaşılmadı.

**4. Ülke grupları alt kademelerde yakınsıyor, üst kademelerde ayrışıyor.**
Yükseköğretim kayıt oranında yüksek ve düşük gelirli ülkeler arasındaki fark 41 yüzde puandan 65 yüzde puana açıldı.

**5. Daha fazla erişim daha fazla öğrenme getirmedi.**
Erişim genişlerken ortaokul düzeyinde asgari okuma yeterliliğine ulaşan öğrencilerin oranı yılda ortalama 0,14 puan geriledi. *(4. aşamada bu düşüşün erişimin genişlemesinden kaynaklandığına dair kanıt bulunmadı; aşağıya bakın.)*

**6. Türkiye: erişimde hızlı ilerleme, yetişkin eğitim düzeyinde yavaş ilerleme.**
- Lise çağında okul dışında kalma oranı: **%52 (2000) → %6 (2022)**. Türkiye ülkeler arasında alt ve orta üçte birden üst üçte bire geçti.
- Ortaokulda asgari matematik yeterliliği %33'ten %60'a yükseldi ve üst-orta gelir ortalamasını geçti.
- 25 yaş üstünde en az lise mezunu olanların oranı %13'ten %41'e çıktı, ancak üst-orta gelir (%56) ve OECD (%76) ortalamalarının belirgin biçimde altında kalıyor.

> **Ağırlıklandırmanın önemi.** Ağırlıksız ortalama *tipik bir ülkeyi*, UIS'in nüfus ağırlıklı ortalamaları ise *tipik bir çocuğu* betimler. İkisi belirgin biçimde ayrışabilir (örneğin üst-orta gelir grubunun yükseköğretim serisini büyük ölçüde Çin belirliyor). İki bakış da raporlanmaktadır.

### Keşifsel testlerin kattıkları (2. aşama)

- **Eşitsizlik her kademede büyüyor.** Verisi olan 57 ülkenin tamamında oransal eşitsizlik lisede ilkokuldan daha büyük.
- **Yoksullar ilkokulda yetişiyor, lisede yetişemiyor.** İlkokulda en yoksul %20 en zengin %20'den daha hızlı ilerlemiş; lisede ise yakınsamaya dair bir işaret yok.
- **En geniş fark orta gelirli ülkelerde.** Lisedeki zengin–yoksul farkı kişi başına yaklaşık 5.500 dolarda (SGP), yani alt-orta gelir düzeyinde en yüksek noktaya ulaşıyor.

Tüm sonuçlar: [2. aşama raporu](reports/02_bivariate_report.tr.md).

### Ayrılmış ülkelerde doğrulananlar (3. aşama)

- **Erişim artıyor, ama ilerleme 2015'ten beri yavaşladı.** 2000–2025 döneminde yedi erişim göstergesinin altısı iyileşti (tamamlama oranları yılda +0,6 ile +0,9 puan). 2015 sonrasında ilkokul tamamlamadaki artış ve ortaöğretimde okul dışı kalma oranlarındaki düşüş neredeyse durdu; hızlanan gösterge yok.
- **Gelir grupları yalnızca ilkokulda farklı hızda ilerliyor;** bu kademede yüksek gelirli ülkeler tavana ulaştı. Üst kademelerde tüm gruplar benzer hızda ilerliyor ve seviye farkları sürüyor.
- **Türkiye lise ve yükseköğretimde grubunu geride bırakıyor:** lisede okul dışı kalma oranı üst-orta gelir ortalamasının yaklaşık dört katı hızla düştü, yükseköğretim okullaşması yaklaşık beş katı hızla arttı.

Tüm sonuçlar: [3. aşama raporu](reports/03_timeseries_report.tr.md).

### Hipotez testleri (4. aşama)

- **Erişimin genişlemesinin öğrenmeyi düşürdüğüne dair kanıt yok (H1 desteklenmedi).** Ayrılmış 42 ülkede ortaokula erişimin artması PISA puanlarında düşüş, düşük başarılı öğrenci oranında artış ya da zengin–yoksul farkında büyümeyle ilişkili bulunmadı; bazı kontroller erişim arttıkça okumanın da iyileştiğini gösteriyor.
- **Servet farkı kapanıyor, ama lisede daha az (H2 kısmen desteklendi).** Tamamlamada servet eşitliği ilkokulda belirgin, lisede yavaş artıyor; lisede mutlak fark hâlâ büyüyor ve en yoksullar liseyi en zenginlerin yaklaşık üçte biri oranında tamamlıyor.
- **Türkiye: puanlar artıyor, farkın donduğuna dair kanıt yok (H3 karışık).** Matematik 2003–2025 döneminde yılda yaklaşık 1,7 puan arttı (kısmen 2025'e bağlı); okumadaki sosyoekonomik fark sürmekten çok daralma eğiliminde.

Tüm sonuçlar: [4. aşama raporu](reports/04_hypotheses_report.tr.md).

## Çıkarımlar

- **Sınır liseye taşındı.** Yalnızca ilkokulu hedefleyen eşitlik politikaları büyük ölçüde kapanmış bir farka odaklanıyor.
- **Düşük gelirli ülkeler farklı bir yaklaşım gerektiriyor.** Okul dışında kalan çocuklar ulaşılması en zor gruplardan oluşuyor; aynı stratejilerin sürdürülmesi ilerlemeyi yeniden başlatmayabilir.
- **Yalnızca kaydı değil, öğrenmeyi de izleyin.** Öğrenme kazanımı olmadan genişleme bir kalite riski taşıyor.
- **Türkiye için** bir sonraki sınır erişim değil; yetişkinlerin eğitim düzeyi ile öğrenmenin kalitesi ve eşitliği.

---

## Çıktılar

| Çıktı | Durum |
|---|---|
| Temiz ülke-yıl paneli (2000–2025) ve PISA kohort eşleştirme tablosu | Tamamlandı |
| SQL veri hattı (yükleme, eşleştirme, türetme, bağlama, kontrol) | Tamamlandı |
| Tanımlayıcı analiz notebook'ları ve grafikler | Tamamlandı |
| İki değişkenli keşifsel testler ve rapor | Tamamlandı |
| Zaman serisi çıkarımları ve rapor | Tamamlandı |
| Hipotez testleri, modeller (H1–H3) ve rapor | Tamamlandı |
| Bütünleşik nihai rapor, Türkçe ve İngilizce (Markdown ve PDF) | Tamamlandı |

## Veri

| Kaynak | İçerik | Sürüm |
|---|---|---|
| [UNESCO UIS SDG 4 toplu verisi](https://databrowser.uis.unesco.org/resources) | Erişim, eşitlik ve öğrenme göstergeleri | Şubat 2026 |
| [Dünya Bankası WDI](https://data.worldbank.org) | Kişi başına GSYH (SGP), okula başlama yaşı, ilkokul süresi, gelir grupları | Kasım 2026 |
| [OECD PISA](https://www.oecd.org/en/about/programmes/pisa/pisa-data.html) | Öğrenci düzeyinde puanlar ve sosyoekonomik endeks | 2000–2025 döngüleri |

Ham veri bu depoda **yer almıyor**. İndirme adımları için bkz. [Yeniden üretme](#yeniden-üretme).

**Kapsam uyarısı:** Gelir kırılımları hane anketlerinden (DHS, MICS) geliyor ve çoğunluğu düşük ve orta gelirli olmak üzere yaklaşık 125 ülke için mevcut. Eşitsizliğe ilişkin bulgular öncelikle bu ülkeler için geçerlidir.

## Yaklaşım

- **Kısaca kuram:** Analiz, eğitimin genişlemesinin eşitsizliği kendiliğinden azaltıp azaltmadığını (beşerî sermaye yaklaşımı) ya da avantajlı grupların üstünlüklerini daha üst kademelere taşıyarak koruyup korumadığını (Bourdieu'nün yeniden üretim kuramı; azami ve etkili biçimde korunan eşitsizlik) sınar. Ayrıntılar raporda yer almaktadır.
- **Önceden kayıt:** Hipotezler, değişken rolleri ve karar kuralları hiçbir test yapılmadan önce yazılıp kaydedildi ([`docs/analysis_plan.md`](docs/analysis_plan.md)). Her değişiklik [`DEVIATIONS.md`](DEVIATIONS.md) dosyasında kayıt altında.
- **Keşif ve test ayrımı:** Ülkeler gelir gruplarına göre tabakalanarak ikiye ayrıldı. Yeni fikirler keşif yarısından çıkıyor; hipotezler yalnızca diğer yarıda test ediliyor.
- **Kohort eşleştirme:** Her PISA kohortu, ülkeye özgü okula başlama yaşı ve ilkokul süresi kullanılarak gerçekte deneyimlediği eğitim koşullarıyla (okula giriş, ilkokul sonu, ortaokul) eşleştiriliyor.
- **Modeller:** Sınırlı oranlar için kesirli logit (GEE), sürekli sonuçlar için karma modeller, PISA için anket yöntemine uygun tahmin (10 olası değer, 80 replikasyon ağırlığı).

## İstatistiksel yöntemler

| Amaç | Yöntemler |
|---|---|
| Varsayım kontrolleri | Kolmogorov–Smirnov, çarpıklık ve basıklık, merkezi limit teoremi |
| Kategorik ilişki | Fisher–Freeman–Halton kesin testi, düzeltilmiş standartlaştırılmış artıklar, Cramér's V |
| Grup farkları | Tek yönlü ve Welch ANOVA, Tukey ve Games–Howell, Kruskal–Wallis ve Dunn, polinom karşıtlıklar, Jonckheere–Terpstra |
| Tekrarlı ölçümler | Tekrarlı ölçümler ANOVA (Greenhouse–Geisser), Friedman, Page eğilim testi |
| Eşleştirilmiş karşılaştırmalar | Eşleştirilmiş t-testi, Wilcoxon işaretli sıra, Pitman–Morgan testi, MAD bootstrap |
| İlişkiler | Pearson (Fisher z güven aralığı), Spearman, kısmi korelasyon, ikinci dereceden uyum, Cook uzaklığı |
| Zaman içindeki eğilimler | Kesirli logit GEE (ortalama marjinal etkiler), doğrusal karma modeller, parçalı regresyon, Mann–Kendall, Theil–Sen, işaret testi, HAC (Newey–West) standart hataları |
| Hata kontrolü ve etki büyüklüğü | Holm düzeltmesi, bootstrap güven aralıkları, Cohen d / dz / f, η², ε², sıra-iki serili korelasyon |
| Hipotez testleri | Ülke içi–ülkeler arası ayrıştırmalı karma modeller, küme bootstrap'lı aracılık analizi, eşdeğerlik testleri (TOST), RI-CLPM, replikasyon ağırlıklarıyla PISA olası değerleri (Fay BRR), link error |

## Araçlar

SQL Server · Python (pandas, statsmodels, SciPy, pingouin) · Jupyter

## Depo yapısı

```
├── sql/                    # 01_create_and_load.sql … 06_quality_checks.sql (SQL Server)
├── python/                 # wb_wide_to_long.py (Dünya Bankası geniş → uzun format dönüşümü)
├── notebooks/              # 00_export_sql, 00_country_split, 01_descriptive_statistics,
│                           # 02_normality_homogeneity, 03_exploratory_pivot_gender_group,
│                           # 04_trends, 05_turkiye,
│                           # 06a–06d iki değişkenli testler, 07a–07b zaman serisi, 08a–08d hipotezler (.ipynb)
├── data/
│   ├── extract/            # SQL Server'dan dışa aktarılan analiz tabloları (CSV)
│   └── processed/          # country_split.csv, Dünya Bankası uzun format girdileri (ham veri dahil değil)
├── outputs/                # notebook çıktıları: descriptives/, assumptions/, exploratory/, trends/, turkiye/
├── figures/                # README'de ve raporlarda kullanılan grafikler
├── docs/                   # analysis_plan.md, plan_update_2026-12-11.md
├── reports/                # 01–04 aşama raporları, 05 nihai rapor (.en.md / .tr.md; nihai rapor ayrıca .pdf)
├── DEVIATIONS.md
├── LICENSE
├── README.md
└── README.tr.md
```

## Yeniden üretme

1. UIS SDG 4 toplu dosyasını ve yukarıdaki Dünya Bankası göstergelerini `data/raw/` klasörüne indirin.
2. Dünya Bankası dosyalarını `python/wb_wide_to_long.py` ile dönüştürün.
3. SQL Server'da `sql/01`'den `sql/06`'ya kadar betikleri sırayla çalıştırın (`01`'in başındaki klasör yollarını kendinize göre ayarlayın).
4. Notebook'ları numara sırasıyla çalıştırın.

## Yol haritası

| Aşama | İçerik | Durum |
|---|---|---|
| 1 | Veri hattı ve tanımlayıcı analiz | ✅ |
| 2 | İki değişkenli keşifsel analiz (keşif seti) | ✅ |
| 3 | Zaman serisi çıkarımları (test seti) | ✅ |
| 4 | Hipotez testleri ve modeller (test seti, Türkiye) | ✅ |
| 5 | Bütünleşik nihai rapor | ✅ |

## Sınırlılıklar

- Ülke düzeyindeki örüntüler, ülkelerin içindeki bireyler için geçerli olmayabilir (ekolojik yanılgı).
- SDG 4 göstergeleri bir yaş grubundaki tüm çocukları betimler, test edilen PISA kohortunun kendisini değil.
- Gelir grupları ve OECD üyeliği tüm yıllar için bugünkü sınıflandırmaya göre alınmıştır.
- PISA yalnızca okula kayıtlı 15 yaşındakileri test eder; kapsam ülkeden ülkeye ve zaman içinde büyük farklılık gösterir.

## Yapay zekâ kullanımı

Bu projede Anthropic'in Claude modeli (Opus 5.5) ve Claude Code aracı kullanılmıştır.

- **Araştırma tasarımı:** Araştırma soruları, hipotezler, kuramsal çerçeve, analiz planı ve istatistiksel yöntemler Claude ile tartışılarak netleştirilmiştir. Claude öneri ve eleştiri sunmuş, nihai kararlar yazar tarafından verilmiştir.
- **Veri ve kod:** SQL betikleri ve Python kodları Claude Code tarafından yazılmış ve çalıştırılmıştır. Verilerin edinilmesi ve veri sağlayıcıların kullanım koşullarının kabulü yazar tarafından yapılmıştır.
- **Yazım:** Raporların Türkçe ve İngilizce metinleri Claude tarafından yazılmış, yazar tarafından incelenip düzeltilerek onaylanmıştır.
- **Doğrulama:** Tüm kodlar, testler ve raporlar yazar tarafından tek tek kontrol edilmiştir; incelenmeden depoya işlenen bir çıktı yoktur. Hipotezler ve karar kuralları ilgili testler yapılmadan önce kayda geçirilmiş (ön kayıt), sonradan yapılan her değişiklik `DEVIATIONS.md` dosyasında belgelenmiştir. PISA tahminleri Claude Code ile OECD'nin yayımladığı değerlerle karşılaştırılmış, raporlardaki sayılar kaynak tablolarla denetlenmiştir.
- **Sorumluluk:** Bulguların ve yorumların sorumluluğu yazara aittir.

## İletişim

**Yusuf Onur Şimşek** · [GitHub](https://github.com/yusufosimsek) · [LinkedIn](https://linkedin.com/in/yusuf-onur-simsek)

## Lisans

Kod [MIT Lisansı](LICENSE) ile yayımlanmaktadır. Kaynak veriler UNESCO UIS, Dünya Bankası ve OECD'nin kullanım koşullarına tabidir.

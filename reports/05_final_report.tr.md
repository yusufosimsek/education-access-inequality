# Eğitimin Genişlemesinden Kim Kazanıyor? Nihai Rapor
## Eğitime Erişim ve Eşitsizlik Analitiği: SDG 4, 2000–2025

**Yazar:** Yusuf Onur Şimşek
**Tarih:** 22 Aralık 2026
**Aşama:** Nihai rapor (1–4. aşamaları birleştirir)
*[English version](05_final_report.en.md) · Aşama raporları: [1](01_descriptive_report.tr.md) · [2](02_bivariate_report.tr.md) · [3](03_timeseries_report.tr.md) · [4](04_hypotheses_report.tr.md)*

---

## Yönetici özeti

Bu projede eğitime erişimin artıp artmadığı, artıştan kimlerin yararlandığı ve erişimin genişlemesinin öğrenmeyi düşürüp düşürmediği sorgulanmaktadır. Çalışma 2000–2025 döneminde 217 ülkeyi kapsamakta; UNESCO'nun SDG 4 göstergeleri, Dünya Bankası'nın ekonomik verileri ve PISA öğrenci düzeyi verileri kullanılmaktadır. Hipotezler herhangi bir test yapılmadan önce kayda geçirilmiş ve ülkelerin ayrılmış yarısında sınanmıştır.

1. **Erişim genişlemiş ancak ilerleme yavaşlamıştır.** Test setindeki ülkelerde yedi erişim göstergesinden altısı anlamlı biçimde iyileşmiştir. Tamamlama oranları yılda 0,6–0,9 puan artmış, bu artış dönem boyunca 15–22 puana ulaşmıştır. Ne var ki 2015'ten bu yana ilkokul ve ortaokuldaki kazanımlar neredeyse durmuş, düşük gelirli ülkeler de yaklaşık 2009'dan beri "son kilometre"de takılı kalmıştır.
2. **Eşitsizlik eğitim basamaklarında yukarı taşınmıştır.** En zengin ve en yoksul %20'lik hane grupları arasındaki tamamlama farkı ilkokulda 38 puandan 11 puana inmiş, lisedeyse 34 puandan 40 puana çıkmıştır. En yoksul gençler liseyi en zenginlerin yaklaşık üçte biri oranında tamamlamaktadır.
3. **Erişimin genişlemesinin öğrenmeyi düşürdüğüne dair kanıt yoktur.** PISA verisi olan 42 ülkede ortaokula erişimin artmasının ardından puanlarda düşüş, düşük performanslı öğrenci payında artış ya da sosyoekonomik farkta genişleme görülmemiştir. Bazı duyarlılık analizlerinde erişim genişledikçe okumanın iyileştiği görülmektedir.
4. **Türkiye erişimde en hızlı ilerleyen ülkeler arasındadır.** Lise çağında okul dışında kalma oranı %52'den %6'ya inmiş; bu düşüş üst-orta gelir grubu ortalamasından yaklaşık dört kat hızlı gerçekleşmiştir. PISA matematik ortalaması 2003–2025 döneminde yılda yaklaşık 1,7 puan artmış ancak bu bulgu 2025 döngüsüne bağlı kalmıştır. Okumadaki sosyoekonomik fark daralma eğilimindedir. Yetişkinlerin eğitim düzeyiyse karşılaştırma gruplarının oldukça gerisindedir.
5. **Politikanın yeni sınırı ilkokula kayıt değil, lise ve öğrenmenin niteliğidir.**

---

## 1. Soru

Son çeyrek yüzyılda eğitime erişim dünya genelinde genişlemiştir. Bu genişleme iki soruyu beraberinde getirmektedir. Birincisi **kimin yararlandığıdır**: genişleme zengin ile yoksul arasındaki farkı kapatmış mıdır yoksa avantajlı gruplar önlerini korumuş mudur? İkincisi **bedelin ne olduğudur**: daha önce dışarıda kalan çocuklar okula alındığında ortalama öğrenme düşmekte midir?

| Kod | Soru | Yanıtlandığı aşama |
|---|---|---|
| RQ-G | Eğitime erişim dünya genelinde artmakta mıdır? | 1. ve 3. aşama |
| RQ-T | Eğitime erişim Türkiye'de artmakta mıdır? | 1. ve 3. aşama |
| H1 | Erişim genişledikçe ortalama öğrenme düşer ve öğrenme farkı açılır. | 4. aşama |
| H2 | Tamamlamadaki servet farkı ilkokulda daralır, lisede sürer. | 4. aşama |
| H3 | Türkiye'de ortalama başarı artarken sosyoekonomik başarı farkı daralmaz. | 4. aşama |

**Kuramsal çerçeve.** İki yaklaşım birbirine karşıt öngörülerde bulunmaktadır. **Beşeri sermaye ve modernleşme yaklaşımı** genişlemenin farkları kendiliğinden kapatacağını öngörmektedir: okullaşma evrenselleştikçe aile kökeninin etkisi azalır. Buna karşılık **yeniden üretim kuramı** (Bourdieu ve Passeron, 1977) avantajlı grupların üstünlüklerini yeni biçimlerde koruyacağını öne sürmektedir. Bu öngörü iki hipotezle sınanabilir hâle gelmektedir. **Azami Ölçüde Korunan Eşitsizlik** (MMI; Raftery ve Hout, 1993) bir kademedeki farkın ancak en zengin grup o kademede neredeyse tam katılıma ulaştıktan sonra kapanacağını öngörmektedir. **Etkin Biçimde Korunan Eşitsizlik** (EMI; Lucas, 2001) da bir kademe doyuma ulaştığında eşitsizliğin bir üst kademeye ya da niteliğe taşınacağını öne sürmektedir.

---

## 2. Veri ve yaklaşım

| Kaynak | İçerik |
|---|---|
| UNESCO UIS SDG 4 (Şubat 2026 sürümü) | Okul dışında kalma oranları, tamamlama oranları, yükseköğretime kayıt, hane anketlerinden servet kırılımları |
| Dünya Bankası WDI | Kişi başına GSYH (SAGP), okula başlama yaşı ve ilkokul süresi, gelir grupları |
| OECD PISA 2003–2025 | Öğrenci düzeyinde puanlar (10 olası değer, 80 yineleme ağırlığı) ve sosyoekonomik endeks (ESCS) |
| UNHCR | Mülteci nüfusu (yalnızca duyarlılık analizinde) |

**Yanlış bulgulara karşı alınan önlemler.**
- **Ön kayıt.** Hipotezler, değişkenler ve karar kuralları herhangi bir testten önce depoya kaydedilmiştir ([`analysis_plan.md`](../docs/analysis_plan.md)). Sonraki her değişiklik sonuçların görülüp görülmediği bilgisiyle birlikte [`DEVIATIONS.md`](../DEVIATIONS.md) dosyasına işlenmiştir.
- **Keşif ve test setleri.** Ülkeler gelir grubuna göre tabakalanarak ikiye ayrılmıştır (110 ve 107 ülke). Fikirler keşif yarısından çıkarılmış, hipotezler yalnızca diğer yarıda sınanmıştır. Türkiye bu ayrımdan bağımsız olarak incelenmiştir.
- **Kohort bağlantısı.** Her PISA kohortu ülkeye özgü okula başlama yaşları ve kademe süreleri kullanılarak fiilen yaşadığı erişim koşullarına bağlanmıştır.
- **Çoklu test düzeltmesi.** Her test ailesinde Holm düzeltmesi uygulanmıştır.

| Aşama | Soru | Başlıca yöntemler | Statü |
|---|---|---|---|
| 1. Betimsel | Eğilimler nasıl görünmektedir? | Dönem medyanları, ülke eğimleri, dağılım kontrolleri | Betimsel |
| 2. İki değişkenli | Hangi örüntüler sınanmaya değerdir? | Ki-kare, ANOVA, t-testleri, korelasyonlar; parametrik olmayan kontrollerle | Keşifsel |
| 3. Zaman serisi | Erişim artmakta mıdır? | Kesirli logit GEE, parçalı regresyon, Mann–Kendall, Theil–Sen | Doğrulayıcı |
| 4. Hipotezler | H1–H3 | Ülke içi ve ülkeler arası ayrıştırmalı karma modeller, küme bootstrap'lı aracılık analizi, RI-CLPM, eşdeğerlik testleri (TOST), ağırlıklı regresyon | Doğrulayıcı |

Yöntemlerin tam listesi [README](../README.tr.md) dosyasında yer almakta, her aşama raporunda kullanılan ölçüler ekte açıklanmaktadır.

---

## 3. Bulgular

### 3.1 Erişim genişlemiş ancak ilerleme yavaşlamıştır

![Erişim göstergelerinin tahmini eğilimleri, test seti](../figures/fig_q_predicted_trends.png)

Test setinde yedi erişim göstergesinden altısı 2000–2025 döneminde anlamlı biçimde iyileşmiştir (3. aşama). Artış üst kademelerde daha hızlı gerçekleşmiştir: lise tamamlama ve yükseköğretime kayıt yılda yaklaşık 0,9 puan artarken ilkokulda okul dışında kalma oranı yılda yalnızca 0,15 puan düşmüştür. Bunun temel nedeni bu oranın pek çok ülkede zaten sıfıra yakın olmasıdır.

İlerlemenin hızı korunamamıştır. 2015 sonrasında ilkokul tamamlamadaki yıllık kazanım 0,86 puandan 0,16 puana inmiş, ortaöğretimde okul dışında kalma oranlarındaki düşüş de neredeyse durmuştur; hızlanan hiçbir gösterge yoktur. Yavaşlamanın iki kaynağı bulunmaktadır. Zengin ülkeler doyuma yaklaşmıştır. Düşük gelirli ülkelerdeyse ilkokulda okul dışında kalma oranı 2009'a kadar %48'den %25'e inmiş ve o tarihten bu yana yerinde saymaktadır; bu ülkeler "son kilometre" sorunuyla karşı karşıyadır: okul dışında kalan çocuklar ulaşılması en güç olanlardır.

**Tipik ülke mi, tipik çocuk mu?** Bu projedeki rakamların çoğu ağırlıksız ülke ortalamalarıdır ve *tipik ülkeyi* betimlemektedir. UNESCO'nun nüfus ağırlıklı toplamlarıysa *tipik çocuğu* betimlemekte, iki seri arasında belirgin farklar oluşabilmektedir. Örneğin düşük gelirli ülkelerde ortaokul çağında okul dışında kalma oranı ülke ortalamasında yatay seyrederken ağırlıklı seride 2013 sonrasında %35'ten %42'ye yükselmektedir; bunun nedeni okul çağı nüfusu en hızlı artan ülkelerin geride kalmasıdır. Her iki bakış da gereklidir: ilki politikaları karşılaştırmak, ikincisi çocukları saymak içindir.

### 3.2 Eşitsizlik eğitim basamaklarında yukarı taşınmıştır

![Servet dilimlerine göre eğilimler](../figures/fig_c4_wealth.png)

| Kademe | En yoksul %20 | En zengin %20 | Mutlak fark (puan) | Servet eşitlik endeksi (WPIA) |
|---|---|---|---|---|
| İlkokul | 33 → 86 | 89 → 98 | 38 → 11 | 0,44 → 0,87 |
| Ortaokul | 13 → 64 | 65 → 93 | 42 → 31 | 0,22 → 0,65 |
| Lise | 4 → 23 | 45 → 82 | 34 → 40 | 0,14 → 0,32 |

*Tamamlama oranları (%), 2000–04 ve 2020–25 dönem medyanları; hane anketi verisi olan tüm ülkeler.*

Üç kademe aynı sürecin üç evresi gibi görünmektedir. İlkokulda fark en zengin grup neredeyse tam tamamlamaya ulaştıktan sonra kapanmıştır. Ortaokulda fark en zenginler %90'a yaklaştıkça kapanmaya başlamıştır. Lisedeyse en zenginler hâlâ hızla ilerlemekte, fark da açılmaktadır.

Keşifsel testler (2. aşama) bu örüntüyü desteklemiştir. Verisi olan 57 ülkenin tamamında oransal eşitsizlik lisede ilkokuldakinden büyüktür. En yoksullar ilkokulda en zenginlerden daha hızlı ilerlemiş, lisedeyse böyle bir yakınsama görülmemiştir. Ülkeler arasında lisedeki fark kişi başına GSYH yaklaşık 5.500 dolara (SAGP) ulaşana kadar artmış, bu düzeyden sonra azalmıştır.

Doğrulayıcı test (H2, test setinden 59 ülke) tabloyu netleştirmiştir:

- **İlkokul:** servet eşitliği belirgin biçimde artmakta (yılda +0,0055), mutlak fark da yılda 0,46 puan daralmaktadır.
- **Lise:** oransal eşitlik burada da artmakta ancak daha yavaş ilerlemektedir (yılda +0,0031); mutlak farksa yılda 0,56 puan **açılmaktadır**. Ortalama eşitlik endeksi 0,29'dur.
- **Karar:** H2 **kısmen desteklenmiştir**. Fark ilkokulda daralmaktadır; ancak lisede eşitlik yerinde saymayıp yavaş da olsa iyileştiğinden, birincil ölçüde "lisede sürer" önermesi gösterilememiştir.

İki ölçü farklı sorulara yanıt vermektedir. Oransal eşitlik yoksulların zenginlere *göre* durumunu; mutlak farksa ikisini kaç puanın ayırdığını ölçmektedir. Lisede yoksullar çok düşük bir başlangıç düzeyinden ilerlerken zenginler de ilerlemeyi sürdürmekte, bu yüzden iki ifade aynı anda doğru olmaktadır: yoksullar oransal olarak yetişmekte, puan cinsinden mesafeyse büyümektedir.

**Cinsiyet.** Kızlar her kademede tamamlamada erkeklerin önündedir; cinsiyet farkı en yoksul hanelerde en zengin hanelerdekinden daha fazla değişkenlik göstermektedir (2. aşama, keşifsel).

### 3.3 Erişimin genişlemesi öğrenmeyi düşürmemiştir

![Erişimin PISA çıktıları üzerindeki ülke içi etkisi](../figures/fig_x_h1_access_effects.png)

Genişlemenin okula daha zayıf öğrencileri getirerek ortalama başarıyı aşağı çekeceği sıkça dile getirilen bir kaygıdır. H1, bu kaygıyı PISA verisi olan 42 test seti ülkesinde (2003–2025) sınamıştır. Sınanan büyüklük **ülke içi etkidir**: bir ülkenin erişimi kendi ortalamasına göre arttığında çıktılarının nasıl değiştiği. Bu yaklaşımla zengin ve yoksul ülkeler arasındaki kalıcı farklar tahminden arındırılmaktadır.

| Çıktı | Erişimde 10 puanlık artışın etkisi | %95 GA |
|---|---|---|
| Matematik ortalaması | −2,4 puan | [−12,1; 7,3] |
| Okuma ortalaması | +5,3 puan | [−5,5; 16,1] |
| 2. düzeyin altındaki pay, matematik | +1,0 puan | [−3,0; 4,6] |
| 2. düzeyin altındaki pay, okuma | −2,4 puan | [−6,1; 1,3] |
| Sosyoekonomik fark (Q4 − Q1), matematik | −0,4 puan | [−8,4; 7,6] |
| Sosyoekonomik fark (Q4 − Q1), okuma | −1,3 puan | [−9,4; 6,8] |

Altı testin hiçbiri anlamlı değildir ve etkiler tek bir yönü göstermemektedir. **H1 desteklenmemiştir.** Duyarlılık analizlerinde anlamlı sonuç çıktığında bu sonuç ters yöndedir: erişim tamamlama oranıyla ölçüldüğünde 10 puanlık artış okumada 12,7 puanlık artışla birlikte görülmektedir. Güven aralıkları geniş olduğundan sonuç "etki yoktur" olarak değil, "düşüş gösterilememiştir" olarak okunmalıdır.

PISA örnekleminin temsil ettiği öğrencilerin ülkedeki tüm 15 yaş nüfusuna oranı (kapsam endeksi) de pek çok ülkede artmıştır. Beklenenin aksine kapsamı genişleten ülkeler puanlarını da yükseltmiş, öncelik denetimi (RI-CLPM; Hamaker vd., 2015) de kapsamın erişimi izlediğine dair bir işaret bulmamıştır. H1'in varsaydığı kompozisyon etkisi verilerde görülmemiştir.

### 3.4 Türkiye

![Türkiye'nin erişim göstergeleri ve üst-orta gelir grubu eğilimi](../figures/fig_v_turkiye_trends.png)

**Erişim.** Türkiye'de lise çağında okul dışında kalma oranı 2000'de %52'den 2022'de %6'ya inmiş, yükseköğretime kayıt yılda 5,3 puan artmıştır. Her iki eğilim de üst-orta gelir grubu ortalamasından yaklaşık dört ila beş kat hızlıdır (3. aşama). Tamamlama oranları da yukarı yönlüdür ancak beş anket gözlemi eğilimi doğrulamaya yetmemektedir.

**Yetişkinlerin eğitim düzeyi.** En az lise mezunu yetişkinlerin (25 yaş ve üstü) payı %13'ten %41'e çıkmış ancak üst-orta gelir grubu (%56) ve OECD (%76) ortalamalarının oldukça altında kalmıştır. Gençlerdeki hızlı kazanımların yetişkin nüfusa yansıması onlarca yıl alacaktır.

![Türkiye'nin PISA ortalamaları, 2003–2025](../figures/fig_zb_h3_mean_trends.png)

**Öğrenme (H3).** Türkiye'nin matematik ortalaması 2003'te 423'ten 2025'te 462'ye, yani yılda yaklaşık 1,7 puan yükselmiş ve bu artış anlamlı bulunmuştur; 2025 döngüsü çıkarıldığındaysa anlamlılık kaybolmaktadır. Okumadaki artış anlamlı değildir. Aynı dönemde PISA örnekleminin temsil ettiği 15 yaş nüfusunun payı %36'dan %74'e çıkarak ikiye katlanmıştır. H1'deki ülkeler arası örüntü kullanılarak bu artış hesaba katıldığında Türkiye'nin kazanımı kapsamını bu ölçüde genişleten bir ülkeden beklenenle büyük ölçüde örtüşmektedir. OECD ortalamasıyla aradaki mesafenin kapanmasının bir kısmı da OECD'nin kendi düşüşünden kaynaklanmaktadır (matematik: 2003'te 502, 2025'te 469).

![Türkiye'de sosyoekonomik fark (Q4 − Q1)](../figures/fig_zc_h3_escs_gap.png)

**Sosyoekonomik fark.** Matematikte kanıt sonuçsuzdur. Okumada planın karar kuralı biçimsel olarak karşılanmış ancak bu yalnızca çoklu test düzeltmesinin anlamlı bir daralmayı zayıflatması sayesinde gerçekleşmiştir; 2015 çıkarıldığında okumadaki fark anlamlı biçimde daralmaktadır. Dolayısıyla kanıtlar hipotezin aksine daralan bir farka işaret etmektedir. **H3 karma bir sonuç vermiştir.**

---

## 4. Tartışma: kuramlar ne söylemektedir?

**Yeniden üretim kuramı yalnızca kısmen desteklenmektedir.** Bourdieu ve Passeron genişlemenin sınıf eşitsizliğini koruyacağını öngörmektedir. Oransal olarak bakıldığında veriler ilkokulda belirgin, lisedeyse yavaş bir yakınsama göstermekte, Türkiye'nin okumadaki farkı da daralma eğilimi taşımaktadır. Genişleme eşitsizliği olduğu gibi yeniden üretmemiştir.

**MMI ve EMI, lisedeki örüntüyü iyi betimlemektedir.** Lisede açılan mutlak fark ve en yoksulların liseyi en zenginlerin üçte biri oranında tamamlaması eşitsizliğin üst grup doyuma ulaşana kadar sürdüğü, ardından bir üst kademeye taşındığı savıyla uyumludur. Kişi başına GSYH ile kurulan ters U da aynı yönü göstermektedir: bir ülkenin lise sistemi genişlemeye başladığında fark büyümekte, en zengin grup doyuma yaklaştığında küçülmektedir. Yakınsamanın ancak doyumdan sonra başlayacağına ilişkin temel MMI öngörüsü doğrudan sınanamamıştır çünkü doyuma ulaşmış gözlemler azdır ve doyuma ulaşıldığında eşitlik endeksi zaten 1'e yakındır.

**Beşeri sermaye yaklaşımı öğrenme konusunda haklı, eşitsizlik konusunda haksız çıkmaktadır.** Erişim genişledikçe niteliğin düşeceği kaygısı doğrulanmamıştır: erişim ve öğrenme birlikte artmıştır. Ancak genişleme üst kademelerde farkları kendiliğinden kapatmamıştır.

**Marksist okuma: ekonominin rolü.** Bowles ve Gintis (1976) okullaşmanın ekonominin yapısını izlediğini öne sürmektedir. Ana modellerde kişi başına GSYH karıştırıcı değişken olarak ele alınmıştır; Marksist okumadaysa GSYH, ekonomik değişimin eğitimi biçimlendirdiği bir aracı değişkendir. H2 modelinden GSYH çıkarıldığında servet eşitliğindeki yıllık artış ilkokulda 0,0055'ten 0,0091'e, lisede 0,0031'den 0,0066'ya yükselmektedir. Başka bir deyişle ilkokuldaki daralmanın kabaca %40'ı, lisedekininse yaklaşık yarısı ekonomik büyümeyle birlikte gerçekleşmektedir. GSYH'nin H1 modellerinden çıkarılmasıysa öğrenmeye ilişkin hiçbir sonucu değiştirmemektedir. Böylece erişimdeki eşitlenmenin önemli bir kısmına ekonomik kalkınma eşlik etmekte, erişim ile öğrenme arasındaki ilişkiyse ona bağlı görünmemektedir. Bu bulgu Marksist okumayla uyumludur ancak modernleşme kuramıyla da uyumludur; bu verilerle ikisi birbirinden ayrılamamaktadır.

---

## 5. Çıkarımlar

| Paydaş | Çıkarım |
|---|---|
| **Uluslararası kalkınma kuruluşları** | Eşitlikte sınır liseye taşınmıştır. Yalnızca ilkokula kaydı hedefleyen programlar büyük ölçüde kapanmış bir farka yönelmektedir. Düşük gelirli ülkelerde ilerleme 2009 civarında durmuştur; geride kalan çocuklar için aynı stratejilerin sürdürülmesi değil, farklı yaklaşımlar gerekmektedir. |
| **Hükümetler** | Kayıtla birlikte öğrenme ve eşitlik de izlenmelidir. İncelenen ülkelerde genişleme öğrenmeyi düşürmemiştir; dolayısıyla nitelik kaybı kaygısı erişimi yavaşlatmak için bir gerekçe değildir. |
| **Türkiye'deki politika yapıcılar** | Erişim artık temel sorun değildir. Yeni sınırlar, yetişkinlerin eğitim düzeyi ile öğrenmenin niteliği ve eşitliğidir. Türkiye'nin PISA kazanımları kapsamdaki artışla birlikte okunmalıdır. |
| **Özel sektördeki eğitim paydaşları ve danışmanlar** | Büyüme özellikle orta gelirli ülkelerde lise ve yükseköğretime katılımda yoğunlaşmaktadır; zengin–yoksul farkı da en çok bu ülkelerde büyüktür. |

---

## 6. Kanıtlar ne kadar güçlüdür?

| Bulgu | Statü | Güç |
|---|---|---|
| Erişim 2000–2025 döneminde artmıştır | Doğrulayıcı (3. aşama) | Çok güçlü |
| İlerleme 2015 sonrasında yavaşlamıştır | Doğrulayıcı (3. aşama) | Güçlü |
| Servet eşitliği ilkokulda artmaktadır | Doğrulayıcı (H2) | Güçlü |
| Lisede eşitlik daha yavaş artmakta, mutlak fark açılmaktadır | Doğrulayıcı (H2) | Orta (eğim farkı sınırda, p = 0,055) |
| Eşitsizlik her ülkede lisede daha büyüktür | Keşifsel (2. aşama) | Güçlü; test setinde sınanmamıştır |
| GSYH ile lisedeki fark arasında ters U | Keşifsel (2. aşama) | Orta; etkili gözlemlere duyarlı |
| Erişimin öğrenmeyi düşürdüğüne dair kanıt yoktur | Doğrulayıcı (H1) | Orta (geniş aralıklar) |
| Türkiye'nin erişimi akranlarından hızlı artmıştır | Doğrulayıcı (3. aşama) | Çok güçlü |
| Türkiye'nin matematik ortalaması yükselmiştir | Doğrulayıcı (H3) | Zayıf (2025'e bağlı) |
| Türkiye'de okumadaki fark daralmaktadır | Doğrulayıcı (H3), hipotezin aksine | Zayıf ile orta arası |

---

## 7. Sınırlılıklar

- **Kapsam.** Servet kırılımları hane anketlerinden gelmekte ve çoğunlukla düşük ve orta gelirli ülkeler için bulunmaktadır; eşitsizlik bulguları esas olarak bu ülkeler için geçerlidir. PISA'ysa çoğunlukla orta ve yüksek gelirli ülkeleri kapsamaktadır.
- **Nedensellik değil, ilişki.** Ülke içi etkiler ülkeler arasındaki kalıcı farkları ayıklamakta ancak nedensel etki anlamına gelmemektedir.
- **Güç.** H1 her biri 4–5 PISA döngüsüne sahip 42 ülkeye, Türkiye eğilimleriyse 8 döngüye dayanmaktadır. Güven aralıkları geniştir.
- **Ölçüm değişiklikleri.** PISA 2015'te bilgisayar tabanlı uygulamaya geçmiştir; 2025'te Türkiye'deki açık öğretim okulları ile mesleki eğitim merkezleri örneklem çerçevesine alınmamıştır (OECD, 2026). UNESCO, Türkiye'nin 2023 değerlerini Kasım 2026'da revize etmiştir; analizlerde önceden belirlenen Şubat 2026 sürümü korunmuştur.
- **Tasarım zayıflığı.** H3'ün sosyoekonomik fark kuralında çoklu test düzeltmesi "daralmaz" hipotezinin desteklenmesini kolaylaştırmıştır. Bu durum açıkça belirtilmiş, kural sonuçlar görüldükten sonra değiştirilmemiştir.
- **Kapsam dışı.** Mekânsal analiz ve nüfus ağırlıklı küresel ortalamalar tasarım gereği dışarıda bırakılmıştır.

---

## 8. Yeniden üretilebilirlik

Tüm kodlar, planlar ve sapma kayıtları bu depoda yer almaktadır. Ham veri depoya dahil edilmemiştir; indirme adımları [README](../README.tr.md) dosyasındadır. Kayda geçirilen 24 sapma (D1–D24) ve her birinin sonuçlar görüldükten sonra yapılıp yapılmadığı [`DEVIATIONS.md`](../DEVIATIONS.md) dosyasında listelenmektedir.

---

## 9. Yapay zekâ kullanım beyanı

Bu projede Anthropic'in Claude modeli (Opus 5.5) ve Claude Code aracı kullanılmıştır.

- **Araştırma tasarımı:** Araştırma soruları, hipotezler, kuramsal çerçeve, analiz planı ve istatistiksel yöntemler Claude ile tartışılarak netleştirilmiştir. Claude öneri ve eleştiri sunmuş, nihai kararlar yazar tarafından verilmiştir.
- **Veri ve kod:** SQL betikleri ve Python kodları Claude Code tarafından yazılmış ve çalıştırılmıştır. Verilerin edinilmesi ve veri sağlayıcıların kullanım koşullarının kabulü yazar tarafından yapılmıştır.
- **Yazım:** Raporların Türkçe ve İngilizce metinleri Claude tarafından yazılmış, yazar tarafından incelenip düzeltilerek onaylanmıştır.
- **Doğrulama:** Tüm kodlar, testler ve raporlar yazar tarafından tek tek kontrol edilmiştir; incelenmeden depoya işlenen bir çıktı yoktur. Hipotezler ve karar kuralları ilgili testler yapılmadan önce kayda geçirilmiş (ön kayıt), sonradan yapılan her değişiklik `DEVIATIONS.md` dosyasında belgelenmiştir. PISA tahminleri Claude Code ile OECD'nin yayımladığı değerlerle karşılaştırılmış, raporlardaki sayılar kaynak tablolarla denetlenmiştir.
- **Sorumluluk:** Bulguların ve yorumların sorumluluğu yazara aittir.

---

## Kaynakça

Bourdieu, P. ve Passeron, J.-C. (1977). *Reproduction in Education, Society and Culture.* London: Sage.

Bowles, S. ve Gintis, H. (1976). *Schooling in Capitalist America.* New York: Basic Books.

Hamaker, E. L., Kuiper, R. M. ve Grasman, R. P. P. P. (2015). A critique of the cross-lagged panel model. *Psychological Methods*, 20(1), 102–116.

Lucas, S. R. (2001). Effectively maintained inequality. *American Journal of Sociology*, 106(6), 1642–1690.

OECD (2026). *PISA 2025 Technical Report.* Paris: OECD Publishing.

Raftery, A. E. ve Hout, M. (1993). Maximally maintained inequality. *Sociology of Education*, 66(1), 41–62.

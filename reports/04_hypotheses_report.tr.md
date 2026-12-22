# Hipotez Testleri Raporu (Doğrulayıcı)
## Eğitime Erişim ve Eşitsizlik Analitiği: SDG 4, 2000–2025

**Yazar:** Yusuf Onur Şimşek
**Tarih:** 22 Aralık 2026
**Aşama:** 4 / 4 (H1–H3, test seti ve Türkiye)
*[English version](04_hypotheses_report.en.md) · [1. aşama](01_descriptive_report.tr.md) · [2. aşama](02_bivariate_report.tr.md) · [3. aşama](03_timeseries_report.tr.md)*

---

## Özet

Bu raporda projenin üç hipotezi, kuralları analizlerden önce kaydedilmiş biçimde sınanmıştır. **H1 desteklenmemiştir:** test setindeki 42 ülkede ortaokula erişimin artması, ortalama PISA puanlarında, düşük başarılı öğrenci oranında ya da zengin–yoksul puan farkında anlamlı bir kötüleşmeyle ilişkili bulunmamıştır; bazı duyarlılık analizleri tersine, erişim arttıkça okuma başarısının da arttığını göstermektedir. **H2 kısmen desteklenmiştir:** tamamlamada servet eşitliği ilkokulda anlamlı biçimde artmaktadır; lisede de oransal eşitlik artmakta, ancak daha yavaş, mutlak fark ise büyümektedir. **H3'ün sonucu karışıktır:** Türkiye'nin matematik ortalaması 2003–2025 döneminde yılda yaklaşık 1,7 puan artmıştır, ancak bu bulgu 2025 dönemine dayanmaktadır; okumada artış anlamlı değildir. Zengin–yoksul farkının kapanmadığı güvenilir biçimde gösterilememiştir; okumada veri farkın daraldığına işaret etmektedir.

---

## 1. Yöntem

**Doğrulayıcı analiz.** Hipotezler ve karar kuralları [`docs/analysis_plan.md`](../docs/analysis_plan.md) ve [`docs/stage4_plan.md`](../docs/stage4_plan.md) dosyalarında, analizlerden önce yazılmış ve kaydedilmiştir. H1 ve H2 test setinde, H3 Türkiye'nin tüm dönemlerinde sınanmıştır. Plandan her sapma [`DEVIATIONS.md`](../DEVIATIONS.md) dosyasında, sonuçların görülüp görülmediğiyle birlikte kayıtlıdır (Bölüm 6).

**Veri.**
- **PISA:** Ülke ortalamaları ve düşük başarılı öğrenci oranları (2. düzeyin altı) öğrenci dosyalarından, tüm olası değerler ve 80 replikasyon ağırlığıyla hesaplanmıştır. Hesaplanan ortalamaların tamamı PISA Data Explorer ve OECD'nin yayımladığı değerlerle birebir eşleşmiştir (2003–2022: 374 değer; 2025: 37 ülke).
- **Zengin–yoksul farkı:** Her ülkede ve dönemde öğrenciler ESCS (ekonomik, sosyal ve kültürel statü) endeksine göre dört gruba ayrılmış, en üst ve en alt çeyrek arasındaki puan farkı (Q4 − Q1) hesaplanmıştır.
- **Kapsam endeksi (Coverage Index 3):** PISA örnekleminin temsil ettiği öğrencilerin ülkedeki tüm 15 yaş nüfusuna oranı.
- **Erişim:** PISA'ya giren kuşağın ortaokul çağındaki okul dışı oranından türetilmiştir (erişim = 100 − okul dışı oranı).
- **Servet eşitliği (H2):** Tamamlama oranında servet eşitlik endeksi (WPIA); 1 tam eşitlik, 0 yoksulların hiç tamamlamaması anlamına gelir.

**Ortak kurallar.** Anlamlılık düzeyi 0,05'tir. Her hipotez ailesi içinde Holm düzeltmesi uygulanmıştır. Proje kuralı gereği model kalıntıları normal kabul edildiğinde model güven aralığı, edilmediğinde ülke düzeyinde bootstrap güven aralığı (2.000 yeniden örnekleme) esas alınmıştır. Fen, dönemler arası karşılaştırması 2006'da başladığından yalnızca betimsel olarak raporlanmıştır.

---

## 2. H1: Erişim genişledikçe öğrenme düşüyor mu?

**Hipotez:** Erişim genişledikçe ortalama öğrenme düşer ve öğrenme farkı büyür.

**Örneklem:** Test setinde PISA'ya katılmış 42 ülke, 2003–2025 (192–197 ülke × dönem; ülke başına ortalama 4–5 dönem).

**Model.** Karma model; ülke rastgele kesişimi ve dönem sabit etkileriyle kurulmuştur. Erişim ve kapsam, ülkenin kendi ortalaması ve bu ortalamadan sapma olarak ikiye ayrılmıştır. **Test edilen, ülke içi etkidir:** bir ülkede erişim kendi düzeyine göre arttığında o ülkenin sonuçlarının nasıl değiştiği. İki model karşılaştırılmıştır: toplam etki (M1) ve kapsam kontrol edildikten sonra kalan doğrudan etki (M2).

![Şekil X. Ortaokula erişimin ülke içi etkisi](../figures/fig_x_h1_access_effects.png)

| Aile | Sonuç değişkeni | Model | Etki (erişimde 10 puanlık artış başına) | %95 GA | Holm p | Karar |
|---|---|---|---|---|---|---|
| H1-A | Matematik ortalaması | M2 | −2,4 puan | [−12,1; 7,3] | 0,673 | Desteklenmiyor |
| H1-A | Okuma ortalaması | M2 | +5,3 puan | [−5,5; 16,1] | 0,673 | Desteklenmiyor |
| H1-B | Matematikte 2. düzeyin altı | M2 | +1,0 puan | [−3,0; 4,6]* | 0,606 | Desteklenmiyor |
| H1-B | Okumada 2. düzeyin altı | M2 | −2,4 puan | [−6,1; 1,3] | 0,415 | Desteklenmiyor |
| H1-C | Matematikte Q4 − Q1 farkı | M1 | −0,4 puan | [−8,4; 7,6] | 1,000 | Desteklenmiyor |
| H1-C | Okumada Q4 − Q1 farkı | M1 | −1,3 puan | [−9,4; 6,8] | 1,000 | Desteklenmiyor |

*\* Kalıntılar normal kabul edilmediği için bootstrap güven aralığı.*

![Şekil Y. Ülke içi erişim değişimi ve puan değişimi](../figures/fig_y_h1_within_scatter.png)

**Yorum.** Altı testin hiçbirinde erişim artışı öğrenmede anlamlı bir kötüleşmeyle ilişkili bulunmamıştır. Etkilerin yönü de tutarlı değildir: matematik ortalamasında hafif düşüş, okumada hafif artış yönündedir. Güven aralıkları geniştir (erişimde 10 puanlık artış başına yaklaşık ±10 puan); bu nedenle sonuç "etki yoktur" değil, **"bu veriyle bir düşüş gösterilememektedir"** biçiminde okunmalıdır.

**Duyarlılık analizleri.** Erişim ortaokul tamamlama oranıyla ölçüldüğünde okumada sonuç **ters yönde anlamlı** çıkmaktadır: tamamlamada 10 puanlık artış, okuma ortalamasında 12,7 puanlık artış ve 2. düzeyin altındaki öğrenci oranında 4,2 puanlık düşüşle ilişkilidir. Erişim ve kapsamın ülke içi ve ülkeler arası olarak ayrılmadığı modelde de okumada 2. düzeyin altındaki oran ters yönde anlamlıdır (−3,8 puan [−7,0; −0,5], Holm p = 0,044). Diğer duyarlılık analizleri ana kararı değiştirmemektedir.

**Kapsam ve kompozisyon.** Kapsamın ülke içi katsayısı beklenenin tersine **pozitiftir**: kapsamdaki 1 puanlık artış, matematik ortalamasında 0,82, okumada 0,77 puanlık artışla ilişkilidir. Yani test edilen öğrenci kitlesinin genişlemesi ortalamaları düşürmemiş; kapsamı genişleyen ülkeler aynı zamanda puanlarını da artırmıştır. Bu nedenle kompozisyon (dolaylı) etkisi de ortalamaları düşüren yönde değildir ve anlamlı değildir (matematik +3,7 [−0,7; 9,5]; okuma +3,5 [−0,6; 7,2]).

**Öncelik kontrolü.** H1, kapsamın erişim genişlemesinin bir sonucu olduğunu varsaymaktadır. Bu varsayım, değişkenlerden hangisindeki değişimin diğerinden önce geldiğine bakan bir RI-CLPM modeliyle sınanmıştır (33 ülke). Beklenen "erişim (t) → kapsam (t+1)" yolu bulunamamıştır (−0,02 [−0,45; 0,42], p = 0,93); ters yön ise anlamlıdır. Bu bulgu, kapsamın H1'de ara değişken olarak ele alınmasını zayıflatmaktadır; H1'in ana sonucu zaten anlamsız olduğundan karar değişmemektedir.

![Şekil ZE. Öncelik kontrolü: çapraz gecikmeli yollar](../figures/fig_ze_precedence_paths.png)

---

## 3. H2: Servet farkı ilkokulda kapanıyor, lisede sürüyor mu?

**Hipotez:** Tamamlamada servet farkı ilkokulda kapanır, lise ve üstünde sürer.

**Örneklem:** Test setinde hane anketi verisi olan 59 ülke, 2000–2024; yalnızca anket yılları, doldurma yapılmamıştır.

**Model:** WPIA ~ yıl × kademe + log GSYH, ülke için rastgele kesişim ve eğim.

![Şekil Z. Tamamlamada servet eşitliği, kademelere göre](../figures/fig_z_h2_wpia_trends.png)

| Test | Tahmin (WPIA/yıl) | %95 GA | p | Karar |
|---|---|---|---|---|
| H2-A: ilkokul eğimi | +0,0055 | [0,0029; 0,0082] | < 0,001 (Holm) | **Fark kapanıyor** |
| H2-B: lise eğimi − ilkokul eğimi | −0,0024 | [−0,0049; 0,0000] | 0,055 (Holm) | Anlamlı değil |
| H2-C: lise eğimi, eşdeğerlik (TOST, ±0,005) | +0,0031 | %90 GA [0,0008; 0,0054] | 0,084 | Eşdeğerlik gösterilemedi |

![Şekil ZA. Kademelere göre eğimler ve eşdeğerlik sınırı](../figures/fig_za_h2_slopes_tost.png)

**Yorum.** İlkokulda servet eşitliği yılda 0,0055 artmaktadır; 20 yılda bu yaklaşık 0,11'lik bir iyileşme demektir. Hipotezin ilk yarısı doğrulanmıştır. Lisede ise eşitlik endeksi de anlamlı biçimde artmaktadır (yılda +0,0031). Eşdeğerlik testi (TOST), eğimin pratikte sıfır olup olmadığını sorar; lisedeki eğim ±0,005 sınırının içinde kalmadığından "lisede fark sürüyor" gösterilememiştir. Lisedeki artışın ilkokuldakinden yavaş olduğu ise sınırdadır (p = 0,055); GSYH'siz modelde ve 2020–2021 çıkarıldığında bu fark anlamlı hâle gelmektedir. Hipotez **kısmen** desteklenmiştir.

**İkincil ölçü: mutlak fark.** Aynı model, en zengin ve en yoksul beşte birlik grubun tamamlama oranları arasındaki yüzde puan farkıyla kurulduğunda tablo değişmektedir. İlkokulda mutlak fark yılda 0,46 puan **daralırken** lisede yılda 0,56 puan **büyümektedir** (her ikisi de anlamlı). Oransal eşitliğin artarken mutlak farkın büyümesi, yoksulların tamamlama oranı düşük bir düzeyden artarken zenginlerin de artmaya devam ettiği bir genişleme sürecine işaret etmektedir. Lisede WPIA'nın ortalama düzeyi hâlâ 0,29'dur; yani en yoksul gençlerin liseyi tamamlama oranı en zenginlerinkinin yaklaşık üçte biridir.

**Doyum (MMI).** Maksimum Sürdürülen Eşitsizlik (MMI) yaklaşımı, eşitsizliğin ancak üst grup doyuma ulaştıktan sonra azalacağını öngörür. Verilerde eşitlik artışı ağırlıklı olarak en zengin grubun henüz doyuma ulaşmadığı (tamamlama < %95) gözlemlerde görülmektedir; doyuma ulaşılmış gözlemlerde eğim sıfıra yakındır. Doyum sonrasında WPIA zaten 1'e yakın olduğundan bu bulgu tavan etkisiyle de açıklanabilir; MMI'nin öngörüsü bu veriyle doğrudan sınanamamaktadır.

---

## 4. H3: Türkiye'de başarı artarken sosyoekonomik fark kapanmıyor mu?

**Hipotez:** Türkiye'de ortalama başarı artar, sosyoekonomik başarı farkı kapanmaz.

**Veri:** Türkiye'nin 2003–2025 arasındaki 8 PISA dönemi. Eğilimler, her dönemin standart hatası ve dönemler arası karşılaştırma hatası (link error) ile ağırlıklandırılmış regresyonla tahmin edilmiştir (8 gözlem, sd = 6).

![Şekil ZB. Türkiye'nin PISA ortalamaları, 2003–2025](../figures/fig_zb_h3_mean_trends.png)

| Aile | Alan | Eğim (puan/yıl) | %95 GA | Holm p | Karar |
|---|---|---|---|---|---|
| H3-A: başarı artıyor | Matematik | +1,66 | [0,43; 2,90] | 0,033 | **Destekleniyor** |
| H3-A: başarı artıyor | Okuma | +0,93 | [−0,92; 2,79] | 0,265 | Desteklenmiyor |

**Başarı eğilimi.** Matematik ortalaması 2003'te 423 iken 2025'te 462'ye çıkmıştır; yılda yaklaşık 1,7 puanlık bu artış anlamlıdır. Okumada artış anlamlı değildir. Matematikteki bulgu kırılgandır: 2025 dönemi çıkarıldığında eğim anlamsızlaşmaktadır (+1,50 [−0,18; 3,18]).

**Kapsama göre düzeltilmiş eğilim.** H1'de kapsamın ülke içi katsayısı pozitif bulunmuştu. Türkiye'nin kapsamı 2003'te %36'dan 2022'de %74'e yükselmiştir. Bu katsayı kullanılarak kapsam artışıyla birlikte beklenen değişim çıkarıldığında eğimler sıfırdan ayırt edilememektedir: matematikte +0,72 [−0,72; 2,16], okumada +0,07 [−1,97; 2,11]. Yani Türkiye'nin başarı artışı, kapsamını bu kadar genişleten bir ülkede ülkeler arası örüntüye göre beklenecek artışla büyük ölçüde örtüşmektedir. Bu bulgu bir düşüş değil, artışın kaynağına dair bir yorumdur.

![Şekil ZC. Türkiye'de sosyoekonomik fark (Q4 − Q1)](../figures/fig_zc_h3_escs_gap.png)

| Aile | Alan | Eğim (puan/yıl) | %90 GA | Ham p | Holm p | Karar |
|---|---|---|---|---|---|---|
| H3-B: fark kapanmıyor | Matematik | −0,37 | [−2,05; 1,32] | 0,687 | 0,687 | Belirsiz |
| H3-B: fark kapanmıyor | Okuma | −1,06 | [−1,87; −0,25] | 0,043 | 0,087 | Plan kuralına göre destekleniyor (kırılgan) |

**Sosyoekonomik fark.** Karar kuralı iki koşul içermektedir: eğim anlamlı biçimde negatif olmamalı **ve** %90 güven aralığı yılda ±2 puan içinde kalmalıdır (eşdeğerlik testi). Matematikte güven aralığının alt ucu −2,05 olduğundan eşdeğerlik çok küçük bir farkla gösterilememiştir; sonuç belirsizdir.

Okumada plan kuralı karşılanmaktadır, ancak bu karar kırılgandır ve dikkatli okunmalıdır. Ham test farkın yılda 1,06 puan **anlamlı biçimde daraldığını** göstermektedir (p = 0,043); kararı "kapanmıyor" yönüne çeviren, Holm düzeltmesidir. Holm düzeltmesi yanlış pozitif bulguları önlemek için tasarlanmıştır; hipotezin anlamsız bir sonuca dayandığı bu durumda ise düzeltme hipotezi desteklemeyi kolaylaştırmaktadır. Bu, plan tasarımına ait bir zayıflıktır ve kural sonuçlar görüldükten sonra değiştirilmemiştir. 2015 dönemi çıkarıldığında okumada fark anlamlı biçimde daralmaktadır (−1,20 [−1,86; −0,55]). Bu nedenle okumadaki kanıt, hipotezin aksine farkın kapandığı yönündedir.

**Bütün olarak H3.** Matematikte başarı artmaktadır ancak bu bulgu 2025'e dayanmaktadır; okumada anlamlı bir artış yoktur. Sosyoekonomik farkın kapanmadığına dair güvenilir bir kanıt bulunmamaktadır. H3 **karışık** bir sonuç vermiştir.

![Şekil ZD. Türkiye ve OECD ortalaması, kapsam endeksiyle birlikte](../figures/fig_zd_h3_context.png)

**Bağlam.** OECD ortalaması aynı dönemde düşmüştür (matematikte 2003'te 502, 2025'te 469). Türkiye'nin OECD ortalamasıyla farkı matematikte 79 puandan 8 puana, okumada 56 puandan sıfırın altına inmiştir; 2025'te Türkiye okumada OECD ortalamasının 6 puan üzerindedir. Bu daralmanın önemli bir bölümü OECD ortalamasındaki düşüşten kaynaklanmaktadır.

---

## 5. Bütünleşik değerlendirme

| Hipotez | Karar | Temel kanıt |
|---|---|---|
| H1: erişim genişledikçe öğrenme düşer | **Desteklenmedi** | Altı testin hiçbiri anlamlı; bazı duyarlılık analizleri ters yönde |
| H2: servet farkı ilkokulda kapanır, lisede sürer | **Kısmen desteklendi** | İlkokulda oransal eşitlik artıyor; lisede de artıyor ama yavaş; mutlak fark lisede büyüyor |
| H3: Türkiye'de başarı artar, fark kapanmaz | **Karışık** | Matematikte artış (2025'e bağlı); farkın kapanmadığı gösterilemedi, okumada kapanma yönünde kanıt |

**Kuramsal değerlendirme.** Bourdieu ve Passeron'un yeniden üretim tezi, eğitimin genişlemesinin sınıfsal eşitsizliği yeni biçimlerde koruyacağını öngörür. Bu çalışmanın bulguları tezi ancak kısmen desteklemektedir. Oransal ölçülerle bakıldığında ilkokulda açık, lisede yavaş bir yakınsama vardır; Türkiye'de okumadaki sosyoekonomik fark da daralma eğilimindedir. Ancak lisede mutlak farkın büyümesi ve en yoksul gençlerin liseyi tamamlama oranının en zenginlerin üçte biri düzeyinde kalması, eşitsizliğin üst kademelere taşındığı yönündeki Etkili Olarak Sürdürülen Eşitsizlik (EMI) argümanıyla uyumludur. Erişimin genişlemesiyle kalitenin düştüğü yönündeki yaygın kaygı ise bu veride doğrulanmamıştır; insan sermayesi yaklaşımının öngördüğü gibi, erişim ve öğrenme birlikte artmış görünmektedir.

---

## 6. Plan sapmaları

| No | Değişiklik | Sonuçlar görülmüş müydü? |
|---|---|---|
| D20 | Ülkelerin Q4 − Q1 farkları ile 2025 ortalamaları ve düşük başarı oranları öğrenci dosyalarından hesaplandı (Data Explorer'da ESCS grubu ve 2025 verisi yok) | Hayır |
| D21 | Sığınmacı duyarlılık değişkeni log(1 + UNHCR sığınmacı sayısı) olarak alındı (nüfus verisi yüklü değil) | Hayır |
| D22 | Normallik kuralı karma model kalıntılarına uygulandı; normal kabul edilmezse bootstrap güven aralığı esas alındı | Hayır |
| D23 | Düşük başarı oranları tüm dönemlerde mikroveriden alındı (Data Explorer değerleri tam sayıya yuvarlanmış); OECD'yle eşleşmeyen Panama 2009 çıkarıldı; H3 link error referansı 2025; ESCS eksikliği %10'u aşan gözlemler için yeni bir duyarlılık analizi eklendi | Hayır (veri doğrulamasından sonra, modellerden önce) |
| D24 | logit(WPIA) duyarlılığı atlandı (WPIA bazı gözlemlerde 0 ya da 1'in üstünde); Türkiye'nin 2025 düşük başarı oranı betimsel seriye eklendi | Evet; hiçbir kararı değiştirmiyor |

---

## 7. Sınırlılıklar

- H1, ülke başına ortalama 4–5 dönemi olan 42 ülkeye dayanmaktadır; testlerin gücü sınırlıdır ve güven aralıkları geniştir.
- Ülke içi ilişkiler nedensel etki değildir. Öncelik kontrolü, kapsamın erişimin sonucu olduğu varsayımını desteklememiştir.
- PISA yalnızca okula kayıtlı 15 yaşındakileri ölçmektedir; kapsam endeksi bunun ölçüsüdür ve kendisi de ölçüm hatası taşımaktadır.
- Türkiye'nin eğilimleri 8 döneme dayanmaktadır. 2015'te kâğıttan bilgisayara geçilmiş, 2025'te açık öğretim okulları ve mesleki eğitim merkezleri örneklem çerçevesine alınmamıştır; bu dönemler yalnızca duyarlılık analizlerinde çıkarılmıştır.
- H3-B'nin karar kuralında Holm düzeltmesi, "fark kapanmıyor" hipotezini desteklemeyi kolaylaştıracak biçimde çalışmaktadır. Bu durum raporda açıkça belirtilmiş, kural değiştirilmemiştir.
- ESCS'nin ölçeği 2015'te değişmiştir. Çeyrek farkı ülke içi sıralamaya dayandığı için bu değişimden büyük ölçüde etkilenmez; ESCS eğimi ise yalnızca 2012–2022 için karşılaştırılabilir olduğundan betimsel olarak raporlanmıştır.
- UNESCO, Kasım 2026 sürümünde Türkiye'nin 2023 değerlerini revize etmiştir (D19); 2024 verisi, 3. aşamada görülen 2023 sıçramasının tek yıllık bir ölçüm sapması olduğunu düşündürmektedir. Analizlerde önceden belirlenen Şubat 2026 sürümü kullanılmıştır.

---

## Ek A. Kullanılan ölçüler

| Ölçü | Açıklama |
|---|---|
| **Ülke içi etki** | Bir ülkede değişken kendi ortalamasından saptığında sonucun nasıl değiştiği. Ülkeler arasındaki kalıcı farkları (örneğin zengin–yoksul ülke farkını) modelden ayırır. |
| **Toplam ve doğrudan etki** | Toplam etki, erişimin sonuç üzerindeki bütün etkisidir. Doğrudan etki, kapsam kontrol edildikten sonra kalan kısımdır. Aradaki fark dolaylı (kompozisyon) etkidir. |
| **Kapsam endeksi (Coverage Index 3)** | PISA örnekleminin temsil ettiği öğrencilerin ülkedeki tüm 15 yaş nüfusuna oranı. |
| **Q4 − Q1 farkı** | ESCS endeksine göre en üst ve en alt çeyrekteki öğrencilerin ortalama puanları arasındaki fark. |
| **WPIA** | Tamamlama oranında düzeltilmiş servet eşitlik endeksi. 1 tam eşitlik, 0'a yaklaştıkça yoksullar aleyhine eşitsizlik. |
| **TOST (iki tek yönlü test)** | Bir etkinin önceden belirlenmiş bir sınırın içinde, yani pratikte önemsiz olduğunu göstermeye yarayan eşdeğerlik testi. %90 güven aralığı sınırın içindeyse eşdeğerlik gösterilmiş sayılır. |
| **Link error** | PISA ölçeklerinin dönemler arasında bağlanmasından kaynaklanan ek belirsizlik; dönemler arası karşılaştırmalarda standart hataya eklenir. |
| **RI-CLPM** | Rastgele kesişimli çapraz gecikmeli panel modeli. Ülkeler arasındaki kalıcı farkları ayırarak, iki değişkenden hangisindeki değişimin diğerinden önce geldiğini inceler. |
| **Bootstrap güven aralığı** | Ülkeler yeniden örneklenerek (2.000 kez) elde edilen güven aralığı; normallik varsayımı gerektirmez. |
| **Holm düzeltmesi** | Aynı ailedeki p değerleri küçükten büyüğe sıralanır; en küçüğü test sayısıyla, ikincisi bir eksiğiyle çarpılır. |
| **MMI / EMI** | Maksimum Sürdürülen Eşitsizlik: eşitsizlik, üst grup doyuma ulaşana kadar azalmaz. Etkili Olarak Sürdürülen Eşitsizlik: doyumdan sonra da eşitsizlik daha üst kademelere ya da niteliğe taşınır. |

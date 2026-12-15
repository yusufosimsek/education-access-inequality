# Tanımlayıcı Analiz Raporu
## Eğitime Erişim ve Eşitsizlik Analitiği: SDG 4, 2000–2025

**Yazar:** Yusuf Onur Şimşek
**Tarih:** 11 Aralık 2026
**Aşama:** 1 / 4 (tanımlayıcı analiz)
*[English version](01_descriptive_report.en.md)*

---

## Özet

Bu raporda 2000–2025 döneminde 217 ülkede eğitime erişim, eşitsizlik ve öğrenme göstergelerinin tanımlayıcı analizi sunulmaktadır. Bulgular, eğitime erişimin genişlediğini ancak ilerlemenin 2008 sonrasında belirgin biçimde yavaşladığını göstermektedir. Gelir dilimleri arasındaki eşitsizliğin ilkokul ve ortaokulda kapandığı, lisede ise açıldığı görülmektedir. Bu örüntü, azami korunan eşitsizlik (MMI) yaklaşımının öngörüsüyle uyumludur. Erişim genişlerken ortaokul düzeyinde okuma becerilerinin gerilediği gözlenmektedir. Türkiye'de lise çağında okul dışında kalma oranı %52'den %6'ya düşmüş, ancak yetişkinlerin eğitim düzeyi karşılaştırma gruplarının belirgin biçimde altında kalmıştır.

Bu rapordaki tüm bulgular betimseldir. Hipotez testleri (H1–H3) önceden kaydedilmiş analiz planına göre test seti üzerinde yapılacaktır.

---

## 1. Kapsam ve okuma notları

- **Veri seti:** Tanımlayıcı istatistikler tüm ülkeler üzerinden hesaplanmıştır (bkz. `DEVIATIONS.md`, D1). Cinsiyete ilişkin analizler yalnızca keşif setinde (110 ülke) yapılmıştır.
- **Bulguların statüsü:** "Keşifsel bulgu" olarak etiketlenen sonuçlar H1–H3'ün sınanmasında kullanılmamaktadır.
- **Ortalamalar:** Aksi belirtilmedikçe ortalamalar ağırlıksız ülke ortalamalarıdır, yani *tipik bir ülkeyi* betimler.
- **Anket göstergeleri:** Tamamlama oranları ve gelir kırılımları yıllık seriye dönüştürülmemiş, beş yıllık dönem medyanlarıyla özetlenmiştir.
- **Keşif ve test setleri:** Ülkeler gelir gruplarına göre tabakalanarak 110 (keşif) ve 107 (test) ülkeye ayrılmış, gelir grupları iki sete dengeli dağılmıştır.

---

## 2. Veri kapsamı

Ülke-yıl düzeyindeki eksiklik göstergelere göre büyük farklılık göstermektedir:

| Gösterge grubu | Eksik ülke-yıl oranı | Ülke sayısı |
|---|---|---|
| Okul dışında kalma oranı (`rofst_*`) | %42–50 | ~195 |
| Tamamlama oranı (`cr_*`) | ~%78 | ~165 |
| Gelir kırılımları (Q1, Q5, WPIA) | ~%88 | ~125 |
| Asgari yeterlilik (`prof_*`) | %91–95 | 94–126 |

Gelir kırılımlı veriler büyük ölçüde DHS ve MICS gibi hane anketlerinden geldiğinden yüksek gelirli ülkelerden yalnızca 13–14'ünde gözlem bulunmaktadır. Bu nedenle eşitsizliğe ilişkin bulguların düşük ve orta gelirli ülkeler için geçerli olduğu kabul edilmekte, yüksek gelir grubuna ait ortalamaların seçim yanlılığı taşıyabileceği göz önünde bulundurulmaktadır. Nitekim bu gruptaki ortaokul WPIA ortalaması (0,664), üst-orta gelir grubunun ortalamasının (0,671) altında kalmaktadır.

Düşük gelirli ülkelerde ortaokul düzeyi yeterlilik verisi neredeyse bulunmamaktadır (okumada 0, matematikte 3 gözlem). PISA da ağırlıklı olarak orta ve yüksek gelirli ülkeleri kapsadığından öğrenmeye ilişkin bulgular en yoksul ülkelere genellenemez.

Kohort pencerelerinin medyanı tek bir gerçek gözleme dayanmakta, değerlerin ortalama %25'i tahmin niteliği taşımaktadır. Bu durum, H1'deki kohort değişkenlerinin ölçüm hatasının yüksek olacağına işaret etmektedir.

UIS değerlerinin %15'i tahmindir (%11,4 ulusal tahmin, %3,6 UIS tahmini). Okul dışında kalma oranlarında bu pay %37'ye yükselmektedir.

---

## 3. Dağılım ve varyans homojenliği

**Normallik.** Değişkenlerin dağılımı üç adımda değerlendirilmiştir: önce Kolmogorov-Smirnov testi, ardından çarpıklık ve basıklığın ±3 aralığında kalıp kalmadığı, son olarak merkezi limit teoremi ve dağılımın şekli. Değişkenlerin 27'sinde normallik varsayımı ±3 ölçütüyle sağlanmıştır. Dört değişkende (`rofst_1`, `rofst_2`, `cr_1_q5`, `gdp_pc_ppp`) varsayım sağlanamamıştır. Bu değişkenler tanımlayıcı düzeyde medyan ve çeyrekler arası aralıkla özetlenmekte, çıkarımsal aşamada ise sınırlı oranlar için kesirli logit, GSYH için logaritmik dönüşüm kullanılmaktadır (bkz. `DEVIATIONS.md`, D2). Logaritmik dönüşüm sonrasında GSYH dağılımı ölçütü karşılamaktadır (çarpıklık −0,21, basıklık −0,85).

Normal olmayan dağılımların kaynağı büyük ölçüde sınır etkileridir: okul dışında kalma oranları sıfıra (taban etkisi), en zengin dilimin ilkokul tamamlama oranı ise %100'e yığılmaktadır (tavan etkisi). Model artıklarında çarpıklık büyük ölçüde ortadan kalkmakta, ancak yüksek basıklık (kalın kuyruklar) sürmektedir.

**Varyans homojenliği.** Gelir grupları arasında varyans homojenliği `gap_abs_3` için sağlanmış (Levene p = 0,338), `prof_read_lowsec` için sağlanamamıştır (p < 0,001). Büyük örneklemlerde Levene testi küçük farkları da anlamlı bulduğundan varyans oranları da raporlanmıştır (sırasıyla 1,9 ve 2,3). Modellerde ülke düzeyinde kümelenmiş standart hatalar kullanıldığından heterojenlik çıkarımı engellememektedir.

---

## 4. Erişim

### 4.1 Genel eğilim

*Şekil 1. Genel trend: yıllık idari göstergeler (tüm ülkeler)*

![Şekil 1. Genel trend: yıllık idari göstergeler (tüm ülkeler)](../figures/fig_c1_overall_admin.png)


| Gösterge | 2000 | 2024 | Doğrusal eğim (yıllık) |
|---|---|---|---|
| Okul dışında kalma, ilkokul (%) | 16,6 | 8,0 | −0,23 |
| Okul dışında kalma, ortaokul (%) | 20,3 | 13,0 | −0,22 |
| Okul dışında kalma, lise (%) | 44,2 | 26,8 | −0,57 |
| Yükseköğretim brüt kayıt (%) | 20,1 | 51,7 | +1,30 |

Ülke başına ortalama yıllık değişim, kademe yükseldikçe ilerlemenin hızlandığını göstermektedir: tamamlama oranı ilkokulda yılda +0,60, ortaokulda +0,77, lisede +0,83 yüzde puan artmaktadır. Bu tablo, ana araştırma sorusuna betimsel düzeyde olumlu yanıt vermektedir.

Ancak eğilimin şekli doğrusal değildir. İlkokul ve ortaokulda ilerlemenin büyük kısmı 2000–2008 arasında gerçekleşmiş; ortaokulda okul dışında kalma oranı 2010'dan bu yana %12 civarında sabit kalmıştır. İlkokulda 2020 sonrasında hafif bir yükseliş görülmektedir (%6,6'dan %8,0'a). Lisede düşüş 2019'a kadar sürmüş, ardından durmuştur. Yükseköğretimde ise artış neredeyse doğrusaldır.

Yavaşlamanın iki farklı kaynağı bulunduğu düşünülmektedir. Yüksek ve üst-orta gelirli ülkelerde okul dışında kalma oranı %2–6 düzeyine inmiş, yani bir doyum noktasına yaklaşılmıştır. Düşük gelirli ülkelerde ise durağanlık doyumdan değil, literatürde "son kilometre" sorunu olarak adlandırılan durumdan kaynaklanmaktadır: ulaşılması kolay çocuklar okula kazandırılmış, geriye çatışma bölgelerinde yaşayanlar, engelliler, göçerler ve en yoksullar kalmıştır. Lise ve ortaokulda ise maddi koşullar, eğitime yönelik ilgi ve aile kültürü gibi etkenlerin belirleyici olduğu düşünülmektedir. Bu etkenlerden yalnızca maddi koşullar (gelir dilimleri) mevcut veriyle ölçülebilmekte, diğerleri kuramsal yorum düzeyinde kalmaktadır.

### 4.2 Kademeye göre

*Şekil 2. Kademeye göre trend (tüm ülkeler)*

![Şekil 2. Kademeye göre trend (tüm ülkeler)](../figures/fig_c3_level.png)


Beş yıllık dönem medyanlarına göre tamamlama oranı ilkokulda %59'dan %97'ye, ortaokulda %35'ten %89'a, lisede %20'den %68'e yükselmiştir. Dönem medyanları her dönemde farklı ülke kümelerinden hesaplandığından ilk dönemdeki düşük değerlerin bir kısmının bileşimden kaynaklanabileceği göz önünde bulundurulmalıdır.

### 4.3 Gelir grubuna göre

*Şekil 3. Gelir grubuna göre trend: yıllık idari göstergeler*

![Şekil 3. Gelir grubuna göre trend: yıllık idari göstergeler](../figures/fig_c2_income_admin.png)


- **Düşük gelirli ülkeler:** İlkokulda okul dışında kalma oranı 2000–2009 arasında %48'den %25'e düşmüş, ardından yaklaşık 15 yıl boyunca yerinde saymıştır. Ortaokulda oran %52'den %39'a, lisede %73'ten %63'e inmiştir. Bu ülkelerde lise çağındaki her üç çocuktan ikisi hâlâ okul dışındadır.
- **Yüksek gelirli ülkeler:** İlkokulda okul dışında kalma oranı hafif bir artış göstermektedir (%2,6'dan %4,6'ya). Beklenmedik olan bu örüntünün ölçüm kaynaklı olup olmadığı keşif setinde incelenecektir.
- **Yükseköğretim:** Yüksek ve üst-orta gelirli ülkeler yılda yaklaşık 1,2 puan ilerlerken düşük gelirli ülkelerin ilerlemesi yılda 0,26 puanda kalmıştır. Yüksek ve düşük gelir grupları arasındaki fark 41 yüzde puandan 65 yüzde puana açılmıştır. Alt kademelerde yakınsayan ülke gruplarının üst kademede ayrıştığı görülmektedir. Bu örüntü, MMI'nin ülke grupları düzeyindeki karşılığı olarak yorumlanabilir.

---

## 5. Gelir dilimine göre eşitsizlik

*Şekil 4. Servet dilimine göre trend: Q1 ve Q5, mutlak fark, WPIA (tüm ülkeler)*

![Şekil 4. Servet dilimine göre trend: Q1 ve Q5, mutlak fark, WPIA (tüm ülkeler)](../figures/fig_c4_wealth.png)


| Kademe | Q1 (en yoksul %20) | Q5 (en zengin %20) | Mutlak fark (puan) | WPIA |
|---|---|---|---|---|
| İlkokul | 33 → 86 | 89 → 98 | 38 → 11 | 0,44 → 0,87 |
| Ortaokul | 13 → 64 | 65 → 93 | 42 → 31 | 0,22 → 0,65 |
| Lise | 4 → 23 | 45 → 82 | 34 → 40 | 0,14 → 0,32 |

*Değerler 2000–04 ve 2020–25 dönem medyanlarıdır.*

Üç kademenin aynı sürecin üç farklı evresinde bulunduğu görülmektedir:

- **İlkokul (son evre):** En zengin dilim 2005–09 döneminde doyuma (%95) ulaşmış, ardından en yoksul dilim hızla yetişmiş ve fark 38 puandan 11 puana inmiştir.
- **Ortaokul (orta evre):** Fark 2005–09 döneminde zirveye ulaşmış (44 puan), en zengin dilimin oranı %90'a yaklaştıkça kapanmaya başlamıştır.
- **Lise (ilk evre):** En zengin dilim hızla ilerlemekte (son dönemde %68'den %82'ye), en yoksul dilimin oranı ise %13'ten %23'e çıkmaktadır. Fark açılmaktadır.

Bu örüntü, MMI'nin temel öngörüsüyle uyumludur: bir kademedeki eşitsizlik ancak üst tabaka o kademede doyuma ulaştıktan sonra azalmaktadır. Lisede en zengin dilimin doyuma ulaştığı ülke-yıl oranı yalnızca %7,5'tir.

**Mutlak ve oransal fark ayrışması.** Lisede mutlak fark açılırken WPIA 0,14'ten 0,32'ye yükselmekte, yani oransal fark daralmaktadır. Bu ayrışma, en yoksul dilimin çok düşük bir başlangıç düzeyinden yükselmesinden kaynaklanmaktadır: en yoksulların oranı yaklaşık altı katına çıkarken en zenginlerinki iki katına ulaşmamıştır. Ülke başına yıllık eğimler de aynı tabloyu göstermektedir: lisede en zengin dilim yılda +1,21, en yoksul dilim +0,93 puan ilerlerken WPIA yılda yaklaşık +0,010 iyileşmektedir.

> **Not (ikinci aşama):** Keşif setinde aynı ülkeler içinde yapılan eşleştirilmiş karşılaştırmada lisede en zengin ve en yoksul dilimin eğimleri arasındaki fark +0,16 puan/yıl olup anlamlı değildir (Holm p = 0,602). Lisede zenginlerin daha hızlı ilerlediği değil, yakınsamanın gerçekleşmediği sonucuna ulaşılmıştır. Bkz. [İkinci aşama raporu, Bölüm 4.1](02_bivariate_report.tr.md#41-zengin-ve-yoksulun-ilerleme-hızı).

Analiz planındaki ana ölçüt (WPIA) ve kalıcılık sınırı (yılda ±0,005) göz önüne alındığında, H2'nin "lisede kalıcıdır" bileşeninin ana ölçütle desteklenmeyebileceği, ikincil ölçütle (mutlak fark) ise desteklenebileceği öngörülmektedir. Bu bir test sonucu değildir; karar kuralları değiştirilmeyecek, iki ölçütün ayrışması nihai raporda tartışılacaktır.

**Destekleyici gözlemler.** Ortalama mutlak fark kademe yükseldikçe büyümektedir (ilkokulda 23, ortaokulda 35, lisede 41 puan). Eşitsizlik kayması (`ineq_shift`) neredeyse tüm gözlemlerde pozitiftir (ortalama 0,41); eşitsizlik lisede ilkokula göre hemen her ülkede daha büyüktür. Lisedeki mutlak fark gelir gruplarına göre ters U biçimi çizmektedir: düşük gelirli ülkelerde 28, alt-orta gelirlilerde 39, üst-orta gelirlilerde 46 puan. Farkın, eğitimin yayılmaya başlamasıyla büyüdüğü ve en yüksek düzeye Türkiye'nin de içinde bulunduğu üst-orta gelir grubunda ulaştığı görülmektedir.

> **Not (ikinci aşama):** Keşif setindeki 2015–2025 medyanlarında lisedeki mutlak fark en yüksek düzeye alt-orta gelir grubunda ulaşmaktadır. Kişi başına GSYH ile kurulan ikinci dereceden modelde ters U örüntüsü doğrulanmış, tepe noktası kişi başına yaklaşık 5.500 dolara (SGP), yani alt-orta gelir aralığına düşmüştür. Türkiye eğrinin inen kolunda yer almaktadır. Bkz. [İkinci aşama raporu, Bölüm 5.1](02_bivariate_report.tr.md#51-ekonomik-düzey-ve-lise).

---

## 6. Grup düzeyinde seriler: ağırlıksız ve nüfus ağırlıklı ortalamalar (keşifsel bulgu)

*Şekil 5. Gelir grubu düzeyinde seriler: UIS resmî agregası ve ağırlıksız ülke ortalaması*

![Şekil 5. Gelir grubu düzeyinde seriler: UIS resmî agregası ve ağırlıksız ülke ortalaması](../figures/fig_b3_group_series.png)


UIS'in nüfus ağırlıklı grup ortalamaları ile ağırlıksız ülke ortalamaları belirgin biçimde ayrışmaktadır:

- Üst-orta gelir grubunun yükseköğretim serisi UIS'te 2015 sonrasında hızla %64'e yükselirken ağırlıksız seride %50 düzeyinde kalmaktadır. Bu farkın büyük ölçüde Çin'den kaynaklandığı düşünülmektedir.
- Düşük gelirli ülkelerde ortaokulda okul dışında kalma oranı UIS serisinde 2013 sonrasında %35'ten %42'ye yükselirken ağırlıksız seride sabit kalmaktadır. Nüfus ağırlıklı bakışla bu ülkelerde okul dışında kalan çocukların oranı artmaktadır; bunun hızlı nüfus artışı ve çatışma yaşayan ülkelerden kaynaklandığı düşünülmektedir.
- UIS serileri, eksik yıllar UIS modelleriyle tamamlandığından çok daha düzgün bir seyir izlemektedir.

İki seri iki farklı soruya yanıt vermektedir: ağırlıksız ortalama *tipik bir ülkenin*, nüfus ağırlıklı ortalama *tipik bir çocuğun* durumunu betimlemektedir. Grup düzeyindeki bulguların tek tek ülkeler için geçerli olmayabileceği (ekolojik yanılgı) göz önünde bulundurulmalıdır.

---

## 7. Öğrenme

Ortaokul düzeyinde asgari okuma yeterliliği yılda ortalama 0,14 yüzde puan (SH 0,07) gerilemekte, matematikte belirgin bir değişim gözlenmemektedir (−0,01). İlkokul matematiğinde artış (+0,47) görülmekle birlikte bu değer yalnızca 25 ülkeye dayanmaktadır. Erişim artarken ortaokul okuma becerilerinin gerilemesi H1 ile uyumlu bir görüntü sunmaktadır; ancak bileşim etkisi henüz kontrol edilmemiş, incelenen dönem OECD genelindeki düşüşü de kapsamaktadır.

---

## 8. Cinsiyet (keşifsel bulgu, keşif seti)

*Şekil 6. Cinsiyete göre trend (keşif seti, 110 ülke)*

![Şekil 6. Cinsiyete göre trend (keşif seti, 110 ülke)](../figures/fig_c5_sex.png)

*Şekil 7. Cinsiyet × servet kesişimi: tamamlamada kız − erkek farkı (keşif seti)*

![Şekil 7. Cinsiyet × servet kesişimi: tamamlamada kız − erkek farkı (keşif seti)](../figures/fig_b2_intersection.png)


İlkokulda cinsiyet eşitlik endeksi dönem boyunca 1,0 civarında kalmıştır. Ortaokul ve lisede ise kızlar başlangıçta geride iken (GPIA sırasıyla 0,92 ve 0,94) sonradan erkekleri geçmiştir (1,01 ve 1,03). Son dönemde lise tamamlama oranı kızlarda %63, erkeklerde %50'dir. Kızların eğitime katılımına yönelik 2000 sonrası uluslararası çabaların olumlu sonuç verdiği, ancak tablonun zamanla erkeklerin aleyhine döndüğü görülmektedir. Literatürde ters cinsiyet farkı olarak adlandırılan bu durum genellikle erkeklerin erken yaşta çalışma hayatına girmesi (okulda kalmanın fırsat maliyeti) ve okul başarısındaki farklarla açıklanmaktadır.

Kesişim analizinde en zengin dilimdeki cinsiyet farklarının dar bir aralıkta toplandığı, en yoksul dilimde ise ±20 puana kadar dağıldığı görülmektedir. Cinsiyet eşitsizliği yoksullar arasında çok daha değişkendir. İki dilimde de erkeklerin önde olduğu gözlemler ağırlıklı olarak düşük gelirli ülkelerde yoğunlaşmaktadır. Küresel düzeydeki "kızlar önde" tablosu, en yoksul ülkelerdeki tersine durumu gizlemektedir.

---

## 9. Türkiye

*Şekil 8. Türkiye: zaman serileri ve karşılaştırma ortalamaları*

![Şekil 8. Türkiye: zaman serileri ve karşılaştırma ortalamaları](../figures/fig_d3_series.png)

*Şekil 9. Türkiye'nin ülkeler arasındaki konumu (sıralı bant)*

![Şekil 9. Türkiye'nin ülkeler arasındaki konumu (sıralı bant)](../figures/fig_d2_position_bands.png)


### 9.1 Erişim

- **Lise çağında okul dışında kalma oranı** 2000'de %52 iken 2022'de %6'ya inmiştir. En sert düşüş 2012'den 2013'e (%25'ten %16'ya) gerçekleşmiş ve 6287 sayılı Kanunla (4+4+4) zorunlu eğitimin 12 yıla çıkarılmasıyla eşzamanlıdır. Bu eşzamanlılık bir nedensellik kanıtı değildir.
- **Ortaokulda** oran 2018'den bu yana sıfıra yakındır; Türkiye 2012'den beri OECD ortalamasının altındadır.
- **Sıralama:** Okul dışında kalma göstergelerinde Türkiye 2000'lerde alt ve orta üçte birde iken 2010'larda üst üçte bire geçmiştir.
- **Yükseköğretim brüt kayıt oranı** 2022'de %127'ye ulaşmış ve OECD ortalamasının çok üzerine çıkmıştır. Bu düzeyin büyük ölçüde açıköğretim kayıtlarından kaynaklandığı tahmin edilmektedir. Artışın doğrudan açıklamaları arasında 2006–2008 döneminde her ile üniversite açılması, açıköğretim kayıtları ve devlet üniversitelerinde harçların kaldırılması sayılabilir.

### 9.2 Yetişkinlerin eğitim düzeyi

25 yaş üstünde en az lise mezunu olanların oranı %13'ten %41'e yükselmiş, ancak üst-orta gelir (%56) ve OECD (%76) ortalamalarının belirgin biçimde altında kalmıştır. Bu göstergede Türkiye hemen her yıl alt üçte birdedir. Gençlerdeki hızlı ilerlemenin yetişkin nüfusa yavaş yansıdığı görülmektedir.

### 9.3 Öğrenme

Ortaokulda asgari matematik yeterliliği %33'ten %60'a düzenli olarak artmış, 2019'dan itibaren üst-orta gelir ortalamasını geçmiş ve OECD ortalamasıyla aradaki fark kapanmaktadır. Okumada ise 2015'te sert bir düşüş (%78'den %60'a) ve ardından toparlanma görülmektedir. Bu düşüş PISA'nın bilgisayar tabanlı uygulamaya geçtiği yıla denk gelmektedir.

### 9.4 Cinsiyet

Türkiye'nin cinsiyet eşitlik endeksi sıralaması 2004–2022 arasında çoğunlukla alt üçte birdedir. Küresel düzeyde kızların öne geçtiği bir dönemde Türkiye'de kızların karşılaştırılan ülkelere göre görece geride kaldığı görülmektedir. Ancak sıralama hane anketi yapılan, çoğunluğu gelişmekte olan ülkeler arasında yapılmakta ve karşılaştırılan ülke sayısı yıldan yıla değişmektedir (23'ten 71'e). Bu nedenle bulgu kesin bir sonuç değil, abdüktif değerlendirmeye uygun bir gözlem olarak ele alınmaktadır.

---

## 10. Abdüktif hipotezler

Aşağıdaki açıklamalar, mevcut veriyle test edilemeyen beklenmedik bulgular için önerilen en makul açıklamalardır. Doğrulayıcı nitelik taşımamaktadır.

1. **Düşük gelirli ülkelerde ilerlemenin durması.** Okul çağındaki nüfusun hızlı büyümesi (okullaşma artsa da oranın yerinde sayması), çatışmalar ve eğitime yönelik uluslararası yardımlardaki değişimler olası açıklamalardır.
2. **Yüksek gelirli ülkelerde ilkokulda okul dışında kalmanın artması.** Öncelikle ölçüm kaynaklı olup olmadığı incelenmelidir: göçmen çocukların nüfus tahminlerine dahil edilip kayıt verilerine edilmemesi oranı yapay olarak yükseltebilir. Ölçüm hatası elendikten sonra abdüktif bir açıklamaya geçilecektir.
3. **Kampanyaların kohort etkisi.** Türkiye'de 2003'te MEB ve UNICEF tarafından başlatılan "Haydi Kızlar Okula" kampanyası ile Aydın Doğan Vakfı'nın 2005–2015 arasında yürüttüğü "Baba Beni Okula Gönder" seferberliği ilköğretim çağındaki kız çocuklarını hedeflemiştir. 2003–2008 arasında 6–14 yaşında olan kızlar 2010–2020 arasında üniversite çağına geldiğinden kampanyaların yükseköğretime katılımı kohortlar aracılığıyla dolaylı olarak etkilemiş olabileceği düşünülmektedir. Bu hipotezin incelenmesi için yükseköğretim kaydının cinsiyet kırılımının veriye eklenmesi gerekmektedir.
4. **Suriyeli göçmenlerin işgücü piyasası etkisi.** 2012–2013'teki sert kırılmanın 4+4+4 reformuyla, 2014 sonrasında lise çağındaki okul dışı oranının düşmeye devam etmesinin ise kısmen Suriyeli göçmenlerin düşük vasıflı işgücü piyasasına katılmasıyla açıklanabileceği düşünülmektedir. Bu açıklama literatürde desteklenmektedir: Tümen (2018), göç alan bölgelerde yerli gençlerin lise kayıt oranının 2,7–3,6 yüzde puan arttığını ve artışın büyük kısmının ebeveyn eğitimi düşük ailelerden gelen genç erkeklerden kaynaklandığını bulmuştur. Önerilen mekanizma, düşük vasıflı işlerde artan rekabetin okulda kalmayı daha cazip hâle getirmesidir. Yerli işçilerin ustalık gibi konumlara yükselmesi ve beyaz yakalı işlerin gelecek nesiller için daha anlamlı hâle gelmesi ise ek bir mekanizma olarak önerilmektedir. Tümen (2021), göçmen akınının PISA puanları üzerindeki etkisini de incelemiştir; bu nedenle Türkiye'nin PISA puanlarındaki yükselişin bir kısmının göçle ilişkili olabileceği H3 tartışmasında ele alınacaktır. Göçün veriye doğrudan etkisi ise ters yönde olabilir: Suriyeli çocuklar nüfus tahminlerine girip okula kaydolmadığında okul dışı oranı yükselir. Türkiye'nin ilkokul serisindeki 2016 sıçraması (%1,8) bu etkiyle ilişkili olabilir.

---

## 11. Doğrulanması gerekenler

1. **Türkiye'nin 2022–2023 kırılması:** Lisede okul dışı oranı %6'dan %0,7'ye, yükseköğretim brüt kayıt oranı %127'den %106'ya düşmüştür. Tek yıllık bu sıçramanın yöntem veya nüfus tahmini değişikliğinden kaynaklanıp kaynaklanmadığı `SDG_METADATA` tablosunda incelenecektir. Bu kontrol yapılmadan söz konusu değişim yorumlanmayacaktır.
2. **Yüksek gelirli ülkelerde ilkokul okul dışı oranındaki artış:** Artışı hangi ülkelerin yarattığı keşif setinde incelenecektir.
3. **Uç değerler:** Üst-orta gelir grubunda `rofst_1` dağılımının basıklığı 28'dir. Uç değerlerin hangi ülke-yıllara ait olduğu belirlenecek, analizden çıkarılmayacak ancak raporlanacaktır. Yükseköğretim brüt kayıt oranının en yüksek değeri (166) de aynı şekilde incelenecektir.

---

## 12. Sonraki aşamalar için çıkarımlar

1. **Doğrusal olmayan eğilim:** İlerlemenin yavaşlayıp durduğu göz önüne alınarak doğrusal eğilim modelinin yanına 2015'te kırılan parçalı bir model duyarlılık analizi olarak eklenecek ve hipotez testlerinden önce `DEVIATIONS.md` dosyasına kaydedilecektir.
2. **Göç değişkeni:** Sığınılan ülkeye göre mülteci nüfusu, H1 için duyarlılık analizine eklenecek ve testlerden önce kaydedilecektir.
3. **Ağırlıklandırma:** Ağırlıksız ve nüfus ağırlıklı ortalamalar nihai raporda iki ayrı bakış açısı olarak birlikte sunulacaktır.
4. **Sağkalım analizi:** Lisede en zengin dilimin doyuma ulaştığı ülke-yıl sayısı 52'dir; planda isteğe bağlı olarak yer alan sağkalım analizi için olay sayısının sınırlı kalacağı öngörülmektedir.

---

## Kaynakça

Aydın Doğan Vakfı (2015). *2005–2015 10. Yılında Baba Beni Okula Gönder Seferberliği: Okuyan Kızlar Aydınlık Yarınlar.*
Bourdieu, P. ve Passeron, J.-C. (1977). *Reproduction in Education, Society and Culture.* London: Sage.
Deaton, A. (1985). Panel data from time series of cross-sections. *Journal of Econometrics*, 30(1–2), 109–126.
Lucas, S. R. (2001). Effectively maintained inequality. *American Journal of Sociology*, 106(6), 1642–1690.
Raftery, A. E. ve Hout, M. (1993). Maximally maintained inequality. *Sociology of Education*, 66(1), 41–62.
Tümen, S. (2018). *The Impact of Low-Skill Refugees on Youth Education.* IZA Discussion Paper No. 11869.
Tümen, S. (2021). *The Effect of Refugees on Native Adolescents' Test Scores: Quasi-Experimental Evidence from PISA.* IZA Discussion Paper No. 14039.
UNICEF Türkiye ve MEB. *Haydi Kızlar Okula! Kız Çocuklarının Okullulaşmasına Destek Kampanyası.*

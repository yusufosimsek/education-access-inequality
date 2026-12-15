# İki Değişkenli Çıkarımsal Analiz Raporu (Keşifsel)
## Eğitime Erişim ve Eşitsizlik Analitiği: SDG 4, 2000–2025

**Yazar:** Yusuf Onur Şimşek
**Tarih:** 15 Aralık 2026
**Aşama:** 2 / 4 (iki değişkenli çıkarımsal analiz, keşifsel)
*[English version](02_bivariate_report.en.md) · [Birinci aşama raporu](01_descriptive_report.tr.md)*

---

## Özet

Bu raporda, tanımlayıcı analizde gözlenen örüntüler keşif setindeki ülkeler üzerinde iki değişkenli testlerle sınanmıştır. En güçlü bulgu, servet eşitsizliğinin eğitim kademesi yükseldikçe büyümesidir: en zengin ve en yoksul %20 arasındaki tamamlama farkı ilkokuldan liseye düzenli biçimde artmakta, oransal eşitsizlik ise incelenen 57 ülkenin tamamında lisede ilkokuldan daha büyük bulunmaktadır. En zengin dilimin tam tamamlamaya ulaştığı (doyum) ülkelerin oranı gelirle birlikte artmakta, doyum eşiği ise her kademede bir gelir basamağı yukarı kaymaktadır. İlkokulda yoksulların zenginlere hızla yetiştiği, lisede ise bir yakınsamanın gerçekleşmediği görülmektedir. Lisedeki mutlak gelir farkı kişi başına GSYH ile ters U biçiminde bir ilişki göstermekte ve kişi başına yaklaşık 5.500 dolarda (SGP) en yüksek düzeye ulaşmaktadır. Bu örüntüler azami korunan eşitsizlik (MMI) yaklaşımının öngörüleriyle uyumludur. Kızların her kademede erkeklerin önünde olduğu, cinsiyet farkının ise en yoksul dilimde daha değişken olduğu belirlenmiştir. Erişimdeki ilerleme ile öğrenme çıktıları arasındaki ilişki, yeterli gözlem bulunmadığından bu aşamada sınanamamıştır.

Tüm bulgular **keşifsel** niteliktedir. Hipotez testleri (H1–H3) dördüncü aşamada test seti üzerinde yapılacaktır.

---

## 1. Yöntem

**Keşifsel ve doğrulayıcı analiz.** Bu aşamada p değerleri, güven aralıkları ve hipotez testleri kullanıldığından analiz çıkarımsaldır. Ancak testlerin bir kısmı tanımlayıcı analizde fark edilen örüntülere dayanmakta ve keşif setinde yapılmaktadır. Bu nedenle bulgular yeni hipotezler önermekte, ancak onları doğrulamamaktadır. Doğrulayıcı testler, önceden kaydedilmiş hipotezler (H1–H3) için sonuçları henüz görülmemiş test setinde yapılacaktır.

**Veri seti.** Analizler yalnızca keşif setinde (110 ülke) yapılmıştır. Gelir kırılımlı göstergelerde veri bulunan ülke sayısı testlere göre 55–58 arasında değişmektedir.

**Analiz birimi.** Aynı ülkenin farklı yıllarına ait gözlemler birbirinden bağımsız olmadığından her ülke tek bir değerle temsil edilmiştir: düzey sorularında 2015–2025 dönem medyanı, değişim sorularında en az beş gerçek gözleme dayanan doğrusal eğim kullanılmıştır.

**Test seçimi.** Normallik kararı, testin kullandığı büyüklük (grup dağılımları, farklar ya da eğimler) üzerinden üç adımda verilmiştir: Kolmogorov-Smirnov testi, çarpıklık ve basıklığın ±3 aralığında olup olmadığı, dağılımın şekli ve merkezi limit teoremi. Normal kabul edilen büyüklüklerde parametrik test esas alınmış, parametrik olmayan test duyarlılık analizi olarak raporlanmıştır. Normal kabul edilmeyen büyüklüklerde yalnızca parametrik olmayan test kullanılmıştır. Her sonucun yanında esas alınan test belirtilmektedir.

**Çoklu test ve etki büyüklüğü.** Aynı aileye ait testlerde Holm düzeltmesi uygulanmış, anlamlılık düzeyi 0,05 olarak alınmıştır. Tüm sonuçlar etki büyüklüğü ve %95 güven aralığıyla birlikte verilmiştir. Kullanılan ölçüler Ek A'da açıklanmaktadır.

Kurallar testlerden önce `docs/stage2_plan.md` dosyasına kaydedilmiştir.

---

## 2. En zengin dilimin doyumu ve gelir grubu (ki-kare ailesi)

Bir ülkede en zengin %20'nin tamamlama oranı %95'e ulaşmışsa o kademede **doyum** olduğu kabul edilmiştir. Ana tanımda 2015–2025 arasındaki en son gözlem, duyarlılık tanımında dönem içinde herhangi bir yılda doyuma ulaşılıp ulaşılmadığı esas alınmıştır.

![Şekil 1. En zengin %20'nin tamamlamada doyuma ulaştığı ülkelerin oranı, gelir grubuna göre](../figures/fig_a_saturation_by_income.png)

| Kademe | Doyum oranı (Düşük / Alt-orta / Üst-orta / Yüksek) | Esas test | Holm p | Cramér's V [%95 GA] |
|---|---|---|---|---|
| İlkokul | %0 / %40 / %95 / %100 | Fisher-Freeman-Halton | < 0,001 | 0,76 [0,67; 0,86] |
| Ortaokul | %0 / %10 / %82 / %100 | Fisher-Freeman-Halton | < 0,001 | 0,80 [0,67; 0,93] |
| Lise | %0 / %0 / %10 / %57 | Fisher-Freeman-Halton | 0,001 | 0,59 [0,35; 0,87] |

*n = 57 ülke (lisede yüksek gelir grubunda 7, diğer kademelerde 5 ülke). Beklenen değeri 5'in altında olan hücrelerin oranı %20'yi aştığından üç kademede de kesin test kullanılmıştır.*

Üç kademede de gelir grubu ile doyum arasında güçlü bir ilişki bulunmuştur. Doğrusal eğilim testi, gelir yükseldikçe doyum oranının arttığını göstermektedir (Holm p < 0,001; lisede 0,0006). Duyarlılık tanımı sonuçları değiştirmemektedir (lisede V = 0,65).

![Şekil 2. Gelir grubu × doyum çapraz tablolarında düzeltilmiş standartlaştırılmış artıklar](../figures/fig_b_adjusted_residuals.png)

**Yorum.** Doyum eşiğinin her kademede bir gelir basamağı yukarı kaydığı görülmektedir. İlkokul ve ortaokulda kırılma alt-orta ile üst-orta gelir grupları arasında gerçekleşirken lisede üst-orta ile yüksek gelir grupları arasına taşınmaktadır. Artık ısı haritasına göre lisede yalnızca yüksek gelir grubu beklenenden farklılaşmakta, diğer üç grupta doyum neredeyse hiç görülmemektedir. Lisede doyum bugün yalnızca zengin ülkelere özgü bir durumdur. Ülkelerin büyük çoğunluğunda en zengin dilimin lisede doyuma ulaşmamış olması, MMI'ye göre bu kademedeki eşitsizliğin sürmesi için gereken ön koşulun sağlandığına işaret etmektedir.

Yüksek gelir grubunun 5–7 ülkeden oluştuğu ve bu ülkelerin hane anketi yapılan, büyük olasılıkla tipik olmayan yüksek gelirli ülkeler olduğu göz önünde bulundurulmalıdır.

---

## 3. Gelir grupları ve kademeler arası farklar (ANOVA ailesi)

### 3.1 Lisede eşitsizliğin düzeyi

![Şekil 3. Gelir grubuna göre lisede servet eşitsizliği, ülke düzeyi 2015–2025 medyanı](../figures/fig_d_level_by_income.png)

| | Mutlak fark (A1) | WPIA (A2) |
|---|---|---|
| Grup medyanları (Düşük / Alt-orta / Üst-orta / Yüksek) | 39,1 / 46,8 / 43,3 / 13,0 puan | 0,06 / 0,18 / 0,47 / 0,84 |
| Normallik | Tüm gruplar normal; varyanslar homojen (Levene p = 0,735) | Düşük gelir grubu normal değil |
| Esas test | Klasik ANOVA | Kruskal-Wallis |
| Sonuç | F(3, 53) = 3,77; Holm p = 0,016 | H(3) = 29,01; Holm p < 0,001 |
| Etki büyüklüğü | η² = 0,18; Cohen's f = 0,46 | ε² = 0,51 |
| Duyarlılık | Kruskal-Wallis p = 0,073 (uyuşmuyor) | — |
| Eğilim | Kuadratik kontrast p = 0,006 (Holm 0,012), ters U yönünde | Jonckheere-Terpstra: gelir arttıkça artıyor (Holm p < 0,001) |
| Anlamlı ikili farklar | Yüksek < Alt-orta, Yüksek < Üst-orta | Düşük ve Alt-orta < Üst-orta ve Yüksek |

**Oransal eşitlik gelirle birlikte artmaktadır.** WPIA düşük gelirli ülkelerde 0,06 iken yüksek gelirli ülkelerde 0,84'e ulaşmaktadır; etki çok büyüktür.

**Mutlak farkta tablo farklıdır.** ANOVA anlamlı bulunmuş, ancak parametrik olmayan duyarlılık testi anlamlılık düzeyine ulaşmamıştır. Kurala uygun olarak ANOVA sonucu esas alınmakla birlikte bulgunun kırılgan olduğu belirtilmelidir. İkili karşılaştırmalar, farkın yalnızca yüksek gelir grubunun belirgin biçimde düşük olmasından kaynaklandığını göstermektedir; düşük gelir grubu ile ortadaki gruplar arasındaki fark anlamlı değildir. Kuadratik kontrastın anlamlı olması ters U örüntüsünü desteklemekle birlikte, bu örüntünün gelir grupları düzeyinde yalnızca "inen kolu" açık biçimde gözlenmektedir. Aynı ilişki sürekli bir değişken olan GSYH ile Bölüm 5.1'de daha net biçimde ortaya çıkmaktadır.

### 3.2 İlerleme hızı

![Şekil 4. Gelir grubuna göre okul dışında kalma oranının eğimi](../figures/fig_e_slopes_by_income.png)

| Kademe | n | Esas test (neden) | Sonuç | Holm p | Etki |
|---|---|---|---|---|---|
| İlkokul (B1) | 67 | Kruskal-Wallis (alt-orta grup normal değil) | H(3) = 5,55 | 0,271 | ε² = 0,08 |
| Ortaokul (B2) | 60 | Welch ANOVA (normal; varyanslar heterojen) | F(3; 18,8) = 0,31 | 0,816 | η² = 0,01 |
| Lise (B3) | 63 | Kruskal-Wallis (düşük gelir grubu normal değil) | H(3) = 8,85 | 0,094 | ε² = 0,14 |

Okul dışında kalma oranındaki ilerleme hızının gelir gruplarına göre anlamlı biçimde farklılaşmadığı görülmektedir. Gruplar içindeki farklılık gruplar arasındaki farktan büyüktür. İlkokulda yüksek gelirli ülkelerin medyan eğiminin pozitif olması (+0,13 puan/yıl), tanımlayıcı analizde gözlenen artışla tutarlıdır.

### 3.3 Eşitsizliğin kademeler boyunca büyümesi

![Şekil 5. Servet farkı kademeden kademeye, ülke içinde](../figures/fig_f_gap_by_level.png)

Aynı 55 ülkede en zengin ve en yoksul %20 arasındaki tamamlama farkının medyanı ilkokulda 13,0, ortaokulda 32,2, lisede 42,3 puandır.

- **Esas test:** Tekrarlı ölçümler ANOVA (üç kademe farkı da normal). Küresellik varsayımı ihlal edildiğinden (Mauchly p < 0,001) Greenhouse-Geisser düzeltmesi uygulanmıştır: F(1,35; 72,76) = 25,10; Holm p < 0,001; kısmi η² = 0,32; Cohen's f = 0,68.
- **Duyarlılık:** Friedman χ²(2) = 35,67; p < 0,001 (uyumlu).
- **Sıralı artış:** Page testi L = 717; p < 0,001.
- **İkili karşılaştırmalar (Holm):** İlkokul → ortaokul +12,3 puan (p < 0,001); ilkokul → lise +17,4 puan (p < 0,001); ortaokul → lise +5,1 puan (p = 0,037).

Servet eşitsizliğinin ilkokuldan liseye doğru sıralı biçimde büyüdüğü güçlü biçimde desteklenmektedir.

---

## 4. Eşleştirilmiş karşılaştırmalar (t-testleri ailesi)

### 4.1 Zengin ve yoksulun ilerleme hızı

![Şekil 6. Aynı ülkede en yoksul ve en zengin %20'nin tamamlama oranı eğimleri](../figures/fig_h_slopes_q1_q5.png)

Fark = en zengin %20'nin eğimi − en yoksul %20'nin eğimi (puan/yıl). Negatif değer, yoksulların daha hızlı ilerlediğini gösterir. Üç kademede de farklar normal kabul edilmiş ve t testi esas alınmıştır.

| Kademe | n | Ortalama fark [%95 GA] | t (sd) | Holm p | Cohen's dz |
|---|---|---|---|---|---|
| İlkokul | 26 | **−0,74** [−1,02; −0,45] | −5,39 (25) | < 0,001 | −1,06 |
| Ortaokul | 27 | −0,49 [−1,01; 0,04] | −1,89 (26) | 0,139 | −0,36 |
| Lise | 27 | +0,16 [−0,47; 0,80] | 0,53 (26) | 0,602 | 0,10 |

İlkokulda yoksulların zenginlere hızla yetiştiği (büyük etki), ortaokulda yetişmenin zayıfladığı ve anlamlılık düzeyine ulaşmadığı, lisede ise iki dilimin aynı hızda ilerlediği görülmektedir. Lisede fark açılmamakta, ancak kapanmamaktadır da. Wilcoxon testleri aynı sonuçları vermektedir.

### 4.2 Eşitsizliğin kademeye göre kayması

![Şekil 7. Eşitsizlik kayması (ilkokul WPIA − lise WPIA)](../figures/fig_i_ineq_shift.png)

İlkokul ile lise WPIA'sı arasındaki farkın ortalaması 0,40'tır [0,35; 0,45]. Değişken ±3 ölçütüyle normal kabul edilmiş ve tek örneklem t testi esas alınmıştır: t(56) = 17,35; Holm p < 0,001; Cohen's d = 2,30. Wilcoxon testinde W = 0 bulunmuştur; yani **57 ülkenin tamamında** lisedeki oransal eşitsizlik ilkokuldakinden büyüktür. Bölüm 3.3'teki mutlak fark bulgusuyla birlikte değerlendirildiğinde, eşitsizliğin üst kademelerde yoğunlaştığı iki farklı ölçüt ve iki farklı testle desteklenmektedir.

### 4.3 Cinsiyet

![Şekil 8. Kız ve erkeklerin tamamlama oranları, ülke bazında](../figures/fig_j_sex_completion.png)

Fark = kızların tamamlama oranı − erkeklerin tamamlama oranı (puan).

| Kademe | n | Normallik | Ortalama fark [%95 GA] | Holm p | Cohen's dz |
|---|---|---|---|---|---|
| İlkokul | 73 | ±3 ölçütüyle normal | +1,8 [0,8; 2,8] | 0,001 | 0,42 |
| Ortaokul | 75 | Normal | +2,5 [1,1; 3,8] | 0,001 | 0,42 |
| Lise | 77 | Normal | +3,7 [2,1; 5,3] | < 0,001 | 0,52 |

Kızların üç kademede de önde olduğu ve farkın kademe yükseldikçe arttığı görülmektedir. Etki küçük ile orta arasındadır. Aynı ülkeler içinde hesaplanan farklar, tanımlayıcı analizdeki dönem medyanlarına göre (lisede 13 puan) belirgin biçimde küçüktür; tanımlayıcı medyanlar kızlar ve erkekler için farklı ülke kümelerinden gelebildiğinden eşleştirilmiş sonuçlar daha güvenilirdir.

### 4.4 Cinsiyet farkının en yoksul ve en zengin dilimdeki değişkenliği

![Şekil 9. En yoksul ve en zengin dilimde cinsiyet farkının yayılımı](../figures/fig_k_gender_gap_spread.png)

Aynı ülkeler iki dilimde de yer aldığından bağımlı örneklemler için tasarlanmış testler kullanılmıştır.

| Kademe | Esas test (neden) | Yayılım oranı (Q1 / Q5) [%95 GA] | Holm p |
|---|---|---|---|
| İlkokul | MAD oranı, bootstrap (Q1 farkı normal değil) | 3,89 [2,05; 6,95] | 0,001 |
| Ortaokul | Pitman-Morgan (ikisi de normal) | 1,65 [1,20; 2,46] | < 0,001 |
| Lise | Pitman-Morgan (ikisi de normal) | 1,01 [0,83; 1,29] | 0,893 |

İlkokulda cinsiyet farkının yayılımı en yoksul dilimde en zengin dilimdekinin yaklaşık dört katıdır. Bu oran ortaokulda 1,65'e iner, lisede ise iki dilim arasında fark kalmaz. Ortaokulda parametrik olmayan duyarlılık testi anlamlılık düzeyine ulaşmadığından (p = 0,128) bu kademedeki sonuç temkinle değerlendirilmelidir. Bulgu, cinsiyet eşitsizliğinin alt kademelerde en çok yoksullar arasında değişkenlik gösterdiğine, lisede ise zengin hanelerde de ülkeden ülkeye belirgin biçimde farklılaştığına işaret etmektedir.

---

## 5. İlişkiler (korelasyon ailesi)

### 5.1 Ekonomik düzey ve lise

![Şekil 10. Kişi başına GSYH (ln, SGP) ile lise göstergeleri](../figures/fig_m_gdp_upper_secondary.png)

Dört testte de iki değişken normal kabul edilmiş ve Pearson korelasyonu esas alınmıştır.

| Log GSYH ile | n | r [%95 GA] | Holm p | Kuadratik kontrol | Etkili gözlemler çıkarıldığında |
|---|---|---|---|---|---|
| Okul dışında kalma (lise) | 91 | −0,79 [−0,85; −0,69] | < 0,001 | Hafif eğri (taban etkisi) | Değişmiyor |
| Tamamlama (lise) | 75 | +0,84 [0,76; 0,90] | < 0,001 | Doğrusal | Değişmiyor |
| WPIA (lise) | 57 | +0,76 [0,63; 0,85] | < 0,001 | Doğrusal | Etkili gözlem yok |
| Mutlak fark (lise) | 56 | −0,33 [−0,55; −0,08] | 0,012 | **Ters U** (p < 0,001; R² 0,11 → 0,29) | r = −0,22; p = 0,12 |

Erişim ve oransal eşitlik göstergeleri ekonomik düzeyle çok güçlü biçimde ilişkilidir: lise tamamlama oranındaki değişkenliğin %71'i, okul dışında kalma oranındakinin %62'si kişi başına GSYH ile ortaktır.

**Lisedeki mutlak gelir farkı ise doğrusal değil, ters U biçiminde bir ilişki göstermektedir.** Doğrusal korelasyon zayıftır ve dört etkili ülke (Kanada, Kore, ABD, Çad) çıkarıldığında anlamlılığını yitirmektedir. Buna karşın ikinci dereceden model açıklanan varyansı yaklaşık üç katına çıkarmaktadır. Eğrinin tepe noktası log GSYH 8,62, yani kişi başına yaklaşık **5.500 dolardır** (SGP) ve veri aralığı içinde yer almaktadır. Lisedeki gelir farkının bu düzeye kadar büyüdüğü, ardından küçüldüğü görülmektedir. Bu örüntü, eğitimin yayılmaya başladığı aşamada avantajın üst tabakada biriktiği, üst tabakanın doyuma yaklaşmasıyla birlikte ise farkın kapanmaya başladığı yönündeki MMI öngörüsüyle uyumludur. Türkiye (kişi başına yaklaşık 36.000 dolar) eğrinin inen kolunda yer almaktadır.

Kuadratik modelin etkili gözlemler çıkarıldığında da korunup korunmadığı henüz sınanmamıştır; bu kontrol bir sonraki adımda yapılacaktır.

### 5.2 Erişimdeki ilerleme ve öğrenme

![Şekil 11. Okul dışında kalma eğimi ile asgari yeterlilik eğimi](../figures/fig_n_access_learning_slopes.png)

| | n | Esas test | Katsayı [%95 GA] | Holm p | GSYH kontrollü kısmi |
|---|---|---|---|---|---|
| Okuma | 9 | Spearman (erişim eğimi normal değil) | ρ = +0,27 [−0,61; 0,86] | 0,98 | ρ = +0,15; p = 0,74 |
| Matematik | 10 | Pearson | r = +0,16 [−0,52; 0,72] | 0,98 | r = −0,07; p = 0,86 |

Keşif setinde hem erişimde hem yeterlilikte en az beş gerçek gözlemi bulunan yalnızca 9–10 ülke olduğundan güven aralıkları neredeyse tüm olası değerleri kapsamaktadır ve bir sonuca ulaşılamamaktadır. Bu bulgu planlama açısından önemlidir: **H1, UIS'in yeterlilik verisiyle sınanamaz; PISA öğrenci verisi bu hipotez için tek uygun kaynaktır.**

### 5.3 Göstergeler arasındaki ilişkiler

![Şekil 12. Ülke düzeyindeki ana değişkenlerin Spearman korelasyonları](../figures/fig_o_spearman_heatmap.png)

Erişim göstergeleri ile GSYH arasındaki korelasyonlar çoğunlukla 0,70 ile 0,95 arasındadır. Bu durum, aynı modelde birden fazla erişim göstergesinin kullanılmasının ciddi çoklu doğrusallık yaratacağını göstermektedir; bu nedenle dördüncü aşamada her modelde tek bir erişim göstergesi kullanılacak ve VIF değerleri denetlenecektir (`DEVIATIONS.md`, D11). Lisedeki mutlak gelir farkı ise erişim göstergeleriyle zayıf ilişkilidir (|ρ| < 0,25). Eşitsizlik erişim düzeyinden bağımsız bilgi taşımakta ve ayrı bir değişken olarak ele alınmayı gerektirmektedir.

---

## 6. Bütünleşik değerlendirme

| Bulgu | Destek | Dayanak |
|---|---|---|
| Servet eşitsizliği ilkokuldan liseye sıralı biçimde büyüyor | Çok güçlü | Bölüm 3.3 ve 4.2 (57 ülkenin tamamında) |
| Gelir arttıkça oransal eşitlik (WPIA) artıyor | Güçlü | Bölüm 3.1 ve 5.1 |
| En zengin dilimin doyumu gelirle artıyor; eşik her kademede yukarı kayıyor | Güçlü | Bölüm 2 |
| İlkokulda yoksullar zenginlere hızla yetişiyor | Güçlü | Bölüm 4.1 |
| Lisede yakınsama yok | Orta | Bölüm 4.1 (fark sıfıra yakın) |
| Lisedeki mutlak fark GSYH ile ters U çiziyor (tepe ≈ 5.500 dolar) | Orta | Bölüm 5.1 ve 3.1; etkili gözlemlere duyarlı |
| Kızlar her kademede önde (2–4 puan) | Güçlü | Bölüm 4.3 |
| Cinsiyet farkı yoksullarda daha değişken | İlkokulda güçlü, ortaokulda kırılgan, lisede yok | Bölüm 4.4 |
| Erişimin ilerleme hızı gelir gruplarına göre farklılaşmıyor | Anlamlı değil | Bölüm 3.2 |
| Erişimdeki ilerleme ile öğrenme ilişkisi | Sınanamadı | Bölüm 5.2 |

Bulgular bir bütün olarak değerlendirildiğinde, eğitimin genişlemesinin eşitsizliği ortadan kaldırmadığı, eşitsizliği daha üst kademelere taşıdığı görülmektedir. İlkokulda en zengin dilim doyuma ulaşmış ve yoksullar hızla yetişmiştir. Ortaokulda yetişme sürmekle birlikte zayıflamıştır. Lisede ise en zengin dilim ülkelerin büyük çoğunluğunda henüz doyuma ulaşmamış, iki dilim aynı hızda ilerlemekte ve fark kapanmamaktadır. Aynı süreç üç kademede üç farklı evrede gözlenmektedir. Bu tablo, eğitimin genişlemesiyle farkların kendiliğinden kapanacağını öngören beşerî sermaye ve modernleşme yaklaşımlarından çok, avantajlı grupların üstünlüklerini daha üst kademelere taşıyarak koruduğunu öngören yeniden üretim kuramı ve MMI ile uyumludur. Bu değerlendirmenin doğrulayıcı sınaması, analiz planındaki H2 kapsamında test seti üzerinde yapılacaktır.

---

## 7. Birinci aşama raporuna ilişkin düzeltmeler

İkinci aşama sonuçları, tanımlayıcı rapordaki iki ifadenin düzeltilmesini gerektirmiştir:

1. **Lisede zenginlerin daha hızlı ilerlediği ifadesi.** Tanımlayıcı raporda tüm ülkelerin eğimlerine dayanarak lisede en zengin dilimin yılda +1,21, en yoksul dilimin +0,93 puan ilerlediği belirtilmiştir. Keşif setinde aynı ülkeler içinde yapılan karşılaştırmada fark +0,16 puan olup anlamlı değildir. Daha savunulabilir ifade, lisede **yakınsamanın gerçekleşmediğidir**.
2. **Ters U örüntüsünün tepe noktası.** Tanımlayıcı raporda lisedeki mutlak farkın en yüksek düzeye üst-orta gelir grubunda ulaştığı belirtilmiştir. Keşif setindeki 2015–2025 medyanlarında en yüksek değer alt-orta gelir grubunda görülmekte, GSYH ile kurulan ikinci dereceden modelde tepe noktası kişi başına yaklaşık 5.500 dolara, yani alt-orta gelir aralığına düşmektedir.

Birinci aşama raporunda ilgili yerlere bu rapora gönderme yapan notlar eklenmiştir.

---

## 8. Sınırlılıklar

- Tüm bulgular keşifseldir; örüntülerin bir kısmı tanımlayıcı analizde fark edildikten sonra sınanmıştır.
- Gelir kırılımlı veriler hane anketlerinden geldiğinden yüksek gelir grubu 5–7 ülkeyle temsil edilmektedir ve bu ülkeler tipik olmayabilir.
- Gelir grupları tüm yıllar için bugünkü sınıflandırmaya göre alınmıştır.
- Bulgular ülke düzeyindedir; ülkelerin içindeki hane ya da bireyler için geçerli olmayabilir (ekolojik yanılgı).
- Ters U bulgusu etkili gözlemlere duyarlıdır; sağlamlık kontrolü sürmektedir.
- Erişim ile öğrenme arasındaki ilişki yetersiz gözlem nedeniyle sınanamamıştır.

---

## 9. Sonraki adımlar

1. **Kontroller:** Ters U'nun etkili gözlemler çıkarılarak yeniden sınanması; Türkiye'nin 2022–2023 kırılmasının, yüksek gelirli ülkelerde ilkokul okul dışı oranındaki artışın ve uç değerlerin incelenmesi.
2. **Üçüncü aşama:** Erişim göstergeleri için zaman serisi çıkarımları (test seti; doğrusal ve 2015'te kırılan parçalı modeller).
3. **Dördüncü aşama:** H1–H3'ün test setinde sınanması. H1 için PISA öğrenci verisi, kapsam endeksi ve iki Dünya Bankası göstergesi (`SE.PRM.DURA`, `SM.POP.REFG`) gerekmektedir.

---

## Ek A. Kullanılan ölçüler

| Ölçü | Açıklama |
|---|---|
| **Holm düzeltmesi** | Aynı ailedeki p değerleri küçükten büyüğe sıralanır; en küçüğü test sayısıyla, ikincisi bir eksiğiyle çarpılır ve bu şekilde devam edilir. Çoklu testten kaynaklanan yanlış pozitif riskini sınırlar. |
| **Fisher-Freeman-Halton testi** | Fisher kesin testinin iki satırdan fazla tablolara genişletilmiş hâli. Yaklaşım kullanmadan, gözlenen tablo kadar ya da ondan daha uç tabloların olasılığını hesaplar; beklenen değerler küçük olduğunda kullanılır. |
| **Cramér's V** | Kategorik değişkenler arasındaki ilişkinin gücü (0–1). İki sütunlu tablolarda Cohen's w'ye eşittir. Eşikler: 0,1 küçük, 0,3 orta, 0,5 büyük. |
| **Düzeltilmiş standartlaştırılmış artık** | Bir hücredeki gözlenen ve beklenen değer farkının standart hatasına oranı. Yaklaşık standart normal dağıldığından |z| > 1,96 betimsel bir işaret olarak kullanılmıştır; bir hipotez testi değildir. |
| **η², ω², ε²** | Değişkenliğin gruplarla açıklanan oranı. ω² yanlılığı düzeltilmiş ölçü, ε² Kruskal-Wallis karşılığıdır. |
| **Cohen's f** | ANOVA için etki büyüklüğü: √(η² / (1 − η²)). Eşikler: 0,10 küçük, 0,25 orta, 0,40 büyük. |
| **Cohen's dz** | Eşleştirilmiş testlerde ortalama farkın farkların standart sapmasına oranı. Eşikler: 0,2 küçük, 0,5 orta, 0,8 büyük. |
| **Kuadratik kontrast** | Ortadaki grupların uçtakilerden farklı olup olmadığını (U ya da ters U) sınar. |
| **Jonckheere-Terpstra ve Page testleri** | Sıralı gruplar ya da kademeler boyunca düzenli bir artış veya azalış olup olmadığını sınayan parametrik olmayan testler. |
| **Pitman-Morgan testi** | Aynı birimlerden gelen iki ölçümün varyanslarının eşitliğini sınar. |
| **MAD** | Medyan mutlak sapma; uç değerlere dayanıklı bir yayılım ölçüsü. |
| **Pearson r ve Spearman ρ** | Doğrusal ve sıralara dayalı ilişki katsayıları (−1 ile +1). Pearson r'nin güven aralığı Fisher z dönüşümüyle hesaplanmıştır. |
| **Cook's distance** | Tek bir gözlemin sonucu ne kadar etkilediği; 4/n eşiğini aşanlar etkili gözlem sayılmıştır. |

## Ek B. Etki büyüklüklerinin özeti

![Şekil B1. ANOVA ailesi etki büyüklükleri](../figures/fig_g_effect_sizes.png)

![Şekil B2. t-testleri ailesi etki büyüklükleri](../figures/fig_l_effect_sizes.png)

![Şekil B3. Korelasyon katsayıları](../figures/fig_p_correlations_forest.png)

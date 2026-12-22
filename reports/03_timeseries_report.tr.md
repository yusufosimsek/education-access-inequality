# Zaman Serisi Çıkarımları Raporu (Doğrulayıcı)
## Eğitime Erişim ve Eşitsizlik Analitiği: SDG 4, 2000–2025

**Yazar:** Yusuf Onur Şimşek
**Tarih:** 18 Aralık 2026
**Aşama:** 3 / 4 (zaman serisi çıkarımları, test seti)
*[English version](03_timeseries_report.en.md) · [Birinci aşama raporu](01_descriptive_report.tr.md) · [İkinci aşama raporu](02_bivariate_report.tr.md)*

---

## Özet

Bu raporda "Eğitime erişim zamanla artıyor mu?" sorusu, analize hiç girmemiş test setindeki 107 ülke üzerinde, önceden kaydedilmiş kurallarla sınanmıştır. 2000–2025 döneminde yedi erişim göstergesinin altısında anlamlı bir iyileşme bulunmuştur. Tamamlama oranları yılda ortalama 0,6–0,9 puan, yükseköğretim okullaşması yaklaşık 0,9 puan artmış, lisede okul dışı kalma oranı yılda yaklaşık 0,5 puan düşmüştür. Yıllık değişim küçük görünse de dönem boyunca tamamlama oranlarında 15–22 puanlık bir artışa karşılık gelmektedir. Ancak ilerleme 2015 sonrasında yavaşlamıştır: ilkokul tamamlamada yıllık artış 0,86 puandan 0,16 puana inmiş, ortaokul ve lisede okul dışı kalma oranlarındaki düşüş neredeyse durmuştur. Gelir grupları arasındaki eğilim farkı yalnızca ilkokulda anlamlıdır; bu kademede yüksek gelirli ülkeler doyuma ulaştığından ilerleme düşük ve alt-orta gelirli ülkelerde yoğunlaşmıştır. Türkiye'de lise ve yükseköğretime erişim, üst-orta gelir grubundan anlamlı ölçüde daha hızlı artmıştır. Tamamlama oranlarında da artış yönünde bir eğilim görülmekteyse de beş gözleme dayandığından grupla fark doğrulanamamaktadır.

---

## 1. Yöntem

**Doğrulayıcı analiz.** İkinci aşamadan farklı olarak bu aşamanın testleri doğrulayıcıdır: sorular ve karar kuralları analizlerden önce [`docs/stage3_plan.md`](../docs/stage3_plan.md) dosyasına yazılıp kaydedilmiş, testler sonuçları daha önce hiç görülmemiş test setinde yapılmıştır. Sonuçlar görüldükten sonra yapılan her değişiklik gerekçesiyle [`DEVIATIONS.md`](../DEVIATIONS.md) dosyasına işlenmiştir (Bölüm 8).

**Veri seti.** Test setindeki 107 ülke, 2000–2025 dönemi. Göstergeye göre 77–98 ülke ve 557–1.807 ülke-yıl gözlemi kullanılmıştır. Okul dışı oranları ve yükseköğretim okullaşması yıllık seriler olup kısa boşluklar interpolasyonla doldurulmuştur; tamamlama oranları hane anketlerinden geldiği için doldurulmamıştır (ülke başına medyan 5 gözlem).

**Göstergeler.** Okul dışı kalma oranı (ilkokul, ortaokul, lise), tamamlama oranı (ilkokul, ortaokul, lise) ve yükseköğretim brüt okullaşma oranı. Göstergeler birbiriyle çok yüksek korelasyonlu olduğundan her model tek bir göstergeyle kurulmuştur.

**Modeller.**
- **M1 (ana model):** Fractional logit GEE. 0–1 arasındaki oranlar için uygun olan bu model, aynı ülkenin yıllarını bir küme olarak ele alır ve standart hataları buna göre düzeltir. Sonuç, yılda kaç yüzde puanlık değişim olduğunu gösteren **ortalama marjinal etki (AME)** olarak raporlanmıştır.
- **M2 (referans):** Ülkeye özgü başlangıç düzeyi ve eğime izin veren doğrusal karma model. Yükseköğretim oranı 100'ü aşabildiğinden bu göstergede ana model M2'dir.
- **M3 (kırılma):** 2015'te (SDG döneminin başlangıcı) eğimin değişmesine izin veren parçalı model.
- **M4 (gelir grubu):** M1'e zaman × gelir grubu etkileşimi eklenmiş model.

**Çoklu test.** Üç ana soru üç Holm ailesi oluşturmaktadır: küresel eğilim (TS-A), 2015 kırılması (TS-B) ve gelir grupları arası fark (TS-C); her ailede yedi test vardır. Anlamlılık düzeyi 0,05'tir.

**Normallik.** M1 normallik varsayımı gerektirmez. M2'nin kalıntıları yedi göstergenin hiçbirinde normal kabul edilmemiştir (Kolmogorov-Smirnov p < 0,001, basıklık 4,5–22,8). Proje kuralı gereği yükseköğretimde esas karar parametrik olmayan işaret testine dayandırılmış, M2 sonucu destekleyici olarak verilmiştir. Diğer göstergelerde M2 yalnızca referanstır.

---

## 2. Erişim zamanla artıyor mu? (TS-A)

![Şekil Q. Erişim göstergelerinin tahmin edilen eğilimi, test seti](../figures/fig_q_predicted_trends.png)

| Gösterge | Ülke | Yıllık değişim (AME, puan) | %95 GA | Holm p | Karar |
|---|---|---|---|---|---|
| Okul dışı, ilkokul | 98 | −0,15 | [−0,27; −0,02] | 0,021 | İyileşiyor |
| Okul dışı, ortaokul | 94 | −0,13 | [−0,27; +0,01] | 0,064 | Anlamlı eğilim yok |
| Okul dışı, lise | 96 | −0,48 | [−0,63; −0,34] | < 0,001 | İyileşiyor |
| Tamamlama, ilkokul | 77 | +0,62 | [+0,48; +0,75] | < 0,001 | İyileşiyor |
| Tamamlama, ortaokul | 77 | +0,82 | [+0,67; +0,98] | < 0,001 | İyileşiyor |
| Tamamlama, lise | 81 | +0,89 | [+0,73; +1,05] | < 0,001 | İyileşiyor |
| Yükseköğretim okullaşma | 97 | +0,88 | [+0,66; +1,11] | < 0,001 | İyileşiyor |

*Okul dışı oranlarında negatif değer iyileşme anlamına gelir. Yükseköğretimde tahmin M2'den alınmıştır; işaret testine göre ülkelerin %93'ünde eğim pozitiftir (Holm p < 0,001, medyan Theil-Sen eğimi +0,61 puan/yıl).*

![Şekil R. Ortalama marjinal etkiler ve %95 güven aralıkları](../figures/fig_r_ame_forest.png)

**Yorum.** Erişim yedi göstergenin altısında anlamlı biçimde artmıştır. Artış üst kademelerde daha hızlıdır: lise tamamlama ve yükseköğretim okullaşması yılda yaklaşık 0,9 puan artarken ilkokulda okul dışı kalma oranı yılda yalnızca 0,15 puan düşmüştür. Bunun önemli bir nedeni, birçok ülkede ilkokulda okul dışı oranının zaten sıfıra yakın olmasıdır. Ortaokulda okul dışı oranındaki düşüş sınırda kalmaktadır.

---

## 3. 2015 sonrasında ilerleme değişti mi? (TS-B)

![Şekil S. 2015 öncesi ve sonrası yıllık değişim](../figures/fig_s_piecewise_slopes.png)

| Gösterge | 2000–2014 (puan/yıl) | 2015–2025 (puan/yıl) | Holm p | Karar |
|---|---|---|---|---|
| Okul dışı, ilkokul | −0,29 | +0,11 | 0,055 | Fark yok (sınırda) |
| Okul dışı, ortaokul | −0,33 | +0,20 | 0,013 | **Yavaşladı** |
| Okul dışı, lise | −0,71 | −0,11 | 0,045 | **Yavaşladı** |
| Tamamlama, ilkokul | +0,86 | +0,16 | < 0,001 | **Yavaşladı** |
| Tamamlama, ortaokul | +0,95 | +0,61 | 0,627 | Fark yok |
| Tamamlama, lise | +0,91 | +0,85 | 0,850 | Fark yok |
| Yükseköğretim okullaşma | +0,98 | +0,70 | 0,055 | Fark yok (sınırda) |

**Yorum.** Anlamlı çıkan üç göstergenin üçünde de ilerleme 2015 sonrasında yavaşlamıştır; hızlanan bir gösterge yoktur. Okul dışı kalma oranlarında 2015 sonrası eğimler sıfırdan ayırt edilememektedir, yani temel kademelerde ilerleme pratikte durmuştur. Bu bulgu, birinci aşamada gözlenen "ilerlemenin büyük bölümü 2008'den önce gerçekleşti" örüntüsünü test setinde doğrulamaktadır. Lise tamamlama ise yavaşlamadan artmaya devam eden tek göstergedir. SDG döneminin başlangıcı erişimde bir hızlanma getirmemiştir.

---

## 4. Gelir grupları farklı hızda mı ilerliyor? (TS-C)

![Şekil T. Gelir grubuna göre tahmin edilen eğilimler](../figures/fig_t_income_trends.png)

| Gösterge | Wald χ² (sd = 3) | Holm p | Düşük | Alt-orta | Üst-orta | Yüksek |
|---|---|---|---|---|---|---|
| Okul dışı, ilkokul | 13,42 | 0,023 | −0,77 | −0,38 | +0,07 | +0,01 |
| Okul dışı, ortaokul | 10,03 | 0,091 | −0,56 | −0,44 | +0,10 | −0,08 |
| Okul dışı, lise | 0,70 | 0,955 | −0,62 | −0,54 | −0,54 | −0,37 |
| Tamamlama, ilkokul | 15,35 | 0,011 | +0,88 | +0,93 | +0,55 | +0,07 |
| Tamamlama, ortaokul | 4,22 | 0,955 | +0,73 | +1,10 | +0,86 | +0,26 |
| Tamamlama, lise | 3,93 | 0,955 | +0,44 | +1,04 | +1,08 | +0,51 |
| Yükseköğretim okullaşma | 3,60 | 0,955 | +0,52 | +0,65 | +1,13 | +0,94 |

*Gelir grubu sütunları, her grubun yıllık değişimidir (AME, puan/yıl).*

**Yorum.** Gelir grupları arasındaki eğilim farkı yalnızca ilkokulda anlamlıdır. Bu kademede düşük ve alt-orta gelirli ülkeler hızla ilerlerken üst-orta ve yüksek gelirli ülkelerde eğim sıfıra yakındır. Bu bir yakınsama sürecinden çok **tavan etkisidir**: yüksek gelirli ülkelerde ilkokul tamamlama oranı %97'nin üzerinde olduğundan artacak yer kalmamıştır. Üst kademelerde ise tüm gelir grupları benzer hızda ilerlemektedir. Grafikteki seviye farkları dönem boyunca büyük ölçüde korunmaktadır; örneğin lise tamamlamada düşük gelirli ülkeler 2025'te bile yüksek gelirli ülkelerin 2000'deki düzeyine ulaşamamaktadır.

---

## 5. Ülke düzeyinde eğilimler ve sonuçların sağlamlığı

![Şekil U. Ülke içi eğilimin yönü ve anlamlılığı (Mann-Kendall)](../figures/fig_u_country_trends_mk.png)

Her ülkenin kendi eğilimi parametrik olmayan Mann-Kendall testiyle incelenmiştir. Tamamlama oranlarında ve yükseköğretimde ülkelerin %49–75'inde anlamlı iyileşme görülmekte, lise tamamlamada kötüleşen ülke bulunmamaktadır. Okul dışı kalma oranlarında tablo daha karışıktır: ilkokulda ülkelerin %24'ünde, ortaokulda %17'sinde oran anlamlı biçimde **artmıştır**.

| Kontrol | Sonuç |
|---|---|
| M2 (karma model) | Yedi göstergenin hepsinde yön aynı, güven aralıkları M1 ile örtüşüyor |
| AR(1) çalışma korelasyonu | Ortaokul okul dışı oranı dışında kararlar aynı (bu gösterge zaten anlamsız) |
| Yalnızca gerçek gözlemler | İlkokul okul dışı oranında iyileşme anlamsızlaşıyor (−0,11, Holm p 0,42); diğerleri aynı |
| Tek ülke çıkarma | İlkokul okul dışı oranında Burkina Faso çıkarılınca Holm p 0,052'ye çıkıyor; ortaokulda sekiz ülkeden biri çıkarılınca karar değişiyor; diğer göstergelerde hiçbir ülke kararı değiştirmiyor |
| İşaret testi | Yedi göstergenin hepsinde iyileşen ülkeler anlamlı çoğunlukta (%62–95) |

**Yorum.** Lise, tamamlama ve yükseköğretim bulguları tüm kontrollere dayanıklıdır. İlkokulda okul dışı oranındaki iyileşme ise kırılgandır: interpolasyonla doldurulan yıllara ve tek bir ülkeye duyarlıdır. Ortaokulda ana model anlamsız olsa da ülkelerin çoğunda küçük bir iyileşme vardır; ortalama etki küçük olduğundan anlamlılığa ulaşmamaktadır.

---

## 6. Türkiye

Türkiye ülke ayrımından bağımsız olarak incelenmiştir. Her gösterge için yıl üzerine doğrusal regresyon kurulmuş, gözlem sayısı 15 ve üzerindeyse otokorelasyona dayanıklı (HAC) standart hata, altındaysa klasik standart hata kullanılmıştır (D15).

![Şekil V. Türkiye'nin erişim göstergeleri ve üst-orta gelir grubunun eğilimi](../figures/fig_v_turkiye_trends.png)

| Gösterge | n | Yıllık değişim (puan) | %95 GA | Holm p | Karar |
|---|---|---|---|---|---|
| Okul dışı, ilkokul | 11 | −0,04 | [−0,16; +0,09] | 0,511 | Anlamlı eğilim yok |
| Okul dışı, ortaokul | 11 | −0,08 | [−0,15; −0,01] | 0,144 | Anlamlı eğilim yok |
| Okul dışı, lise | 23 | −2,08 | [−2,26; −1,90] | < 0,001 | İyileşiyor |
| Tamamlama, ilkokul | 5 | +0,42 | [−0,00; +0,85] | 0,151 | Anlamlı eğilim yok |
| Tamamlama, ortaokul | 5 | +1,33 | [−0,03; +2,70] | 0,151 | Anlamlı eğilim yok |
| Tamamlama, lise | 5 | +1,43 | [+0,51; +2,34] | 0,079 | Anlamlı eğilim yok |
| Yükseköğretim okullaşma | 23 | +5,30 | [+4,55; +6,04] | < 0,001 | İyileşiyor |

Tamamlama oranlarında anlamlı sonuç çıkmaması artış olmadığı anlamına gelmemektedir; üç oranın hepsi artış yönündedir, ancak beş anket gözlemiyle (sd = 3) bir eğilimi doğrulamak mümkün değildir. İlkokul ve ortaokulda okul dışı oranları %1'in altında olduğundan düşecek yer kalmamıştır.

**2015 kırılması.** Yalnızca her iki dönemde en az dört gözlemi olan iki gösterge test edilebilmiştir. Lisede okul dışı oranındaki düşüş yılda −2,40 puandan −1,31 puana yavaşlamıştır (p < 0,001); oran %6'ya indiğinden bu büyük ölçüde taban etkisidir. Yükseköğretimde eğim değişmemiştir (p = 0,44).

**Üst-orta gelir grubuyla karşılaştırma.**

![Şekil W. Türkiye ile üst-orta gelir grubu arasındaki eğim farkı](../figures/fig_w_turkiye_vs_umic.png)

| Gösterge | Fark (puan/yıl) | %95 GA | Sonuç |
|---|---|---|---|
| Okul dışı, lise | −1,54 | [−1,86; −1,22] | Türkiye daha hızlı iyileşiyor |
| Yükseköğretim okullaşma | +4,17 | [+3,31; +5,03] | Türkiye daha hızlı iyileşiyor |
| Okul dışı, ortaokul | −0,18 | [−0,35; −0,00] | Türkiye daha hızlı (sınırda) |
| Okul dışı, ilkokul | −0,11 | [−0,30; +0,09] | Fark belirsiz |
| Tamamlama, ilkokul | −0,13 | [−0,65; +0,40] | Fark belirsiz |
| Tamamlama, ortaokul | +0,47 | [−0,96; +1,90] | Fark belirsiz |
| Tamamlama, lise | +0,35 | [−0,63; +1,32] | Fark belirsiz |

*Fark = Türkiye eğimi − üst-orta gelir grubunun AME'si. Okul dışı oranlarında negatif, diğerlerinde pozitif fark Türkiye'nin daha hızlı iyileştiğini gösterir. Karşılaştırmalar betimseldir.*

**Yorum.** Türkiye'nin üst-orta gelir grubundan ayrıştığı asıl alan lise ve yükseköğretimdir: lisede okul dışı oranı grubun yaklaşık dört katı hızla düşmüş, yükseköğretim okullaşması yaklaşık beş katı hızla artmıştır. Ortaokuldaki fark sınırdadır ve Türkiye'nin hızından çok grubun eğiminin düz olmasından kaynaklanmaktadır. Tamamlama oranlarında fark, Türkiye'nin beş gözlemi nedeniyle belirsizdir.

**2023 verisi.** 2022'den 2023'e yükseköğretim okullaşması 127,6'dan 105,9'a düşmüş (önceki yıllık değişimlerin 8,7 standart sapma dışında), lisede okul dışı oranı %6,0'dan %0,8'e, ortaokulda %0,10'dan %0,87'ye değişmiştir. Bu sıçramaların ölçüm ya da nüfus tahmini değişikliğinden kaynaklandığı düşünülmekte, ancak UIS metadata dosyasına erişilemediğinden doğrulanamamaktadır. 2023 çıkarıldığında yalnızca ortaokul okul dışı oranındaki eğilim anlamlı hâle gelmekte (Holm p 0,002), diğer kararlar değişmemektedir.

> **Not (4. aşama):** UIS metadata dosyasında Türkiye'nin 2021–2024 değerleri için yalnızca kaynak notu bulunmakta, yöntem değişikliğine dair bir açıklama yer almamaktadır. Ancak UNESCO'nun Kasım 2026 sürümünde 2023 değerleri revize edilmiştir (yükseköğretim 109,5; lise okul dışı oranı %0,12) ve 2024'te lise okul dışı oranı %6,6'ya dönmektedir. Bu, 2023 sıçramasının tek yıllık bir ölçüm sapması olduğunu düşündürmektedir. Analizlerde önceden belirlenen Şubat 2026 sürümü kullanılmaya devam edilmiştir (D19).

---

## 7. Bütünleşik değerlendirme

| Bulgu | Destek | Dayanak |
|---|---|---|
| Erişim 2000–2025 döneminde arttı (tamamlama, lise, yükseköğretim) | Çok güçlü | Bölüm 2 ve 5; tüm kontrollere dayanıklı |
| İlkokulda okul dışı oranı düştü | Zayıf | Bölüm 2 ve 5; gerçek gözlemlere ve tek ülkeye duyarlı |
| İlerleme 2015 sonrasında yavaşladı | Güçlü | Bölüm 3; üç göstergede anlamlı, hızlanan gösterge yok |
| Gelir grupları arasında eğilim farkı yalnızca ilkokulda var (tavan etkisi) | Güçlü | Bölüm 4 |
| Gelir grupları arasındaki seviye farkları sürüyor | Betimsel | Şekil T |
| Türkiye lise ve yükseköğretimde grubundan daha hızlı ilerledi | Çok güçlü | Bölüm 6 |
| Türkiye'de tamamlama oranları artıyor | Yön tutarlı, doğrulanamadı | Bölüm 6; 5 gözlem |

**Araştırma sorularının yanıtı.** Küresel soru (RQ-G) için yanıt **evettir**: test setinde erişim göstergelerinin büyük bölümü anlamlı ve sağlam biçimde iyileşmiştir. Ancak bu iyileşme hızını korumamış, 2015 sonrasında temel kademelerde durma noktasına gelmiştir. Türkiye sorusu (RQ-T) için de yanıt **evettir**: lise ve yükseköğretime erişim hem anlamlı biçimde artmış hem de üst-orta gelir grubundan belirgin biçimde hızlı ilerlemiştir.

Bu bulgular, ikinci aşamadaki eşitsizlik bulgularıyla birlikte okunduğunda, erişimin genişlemesinin sürdüğünü ancak ilerlemenin giderek üst kademelerde yoğunlaştığını göstermektedir. Erişimin genişlemesinin eşitsizliği ve öğrenmeyi nasıl etkilediği (H1–H3) dördüncü aşamada sınanacaktır.

---

## 8. Plan sapmaları

Sonuçlar görülmeden ya da görüldükten sonra yapılan değişiklikler [`DEVIATIONS.md`](../DEVIATIONS.md) dosyasında ayrıntılı olarak kayıtlıdır:

| No | Değişiklik | Sonuçlar görülmüş müydü? |
|---|---|---|
| D12 | AIC/QIC, GEE ile karma model arasında karşılaştırılmaz; M2 yalnızca referanstır | Hayır |
| D13 | M2, yakınsama sorunu nedeniyle 0–1 yerine yüzde ölçeğinde kestirildi (tahminleri değiştirmez) | M1 görülmüştü, M2 görülmemişti |
| D14 | AR(1) modelinde ρ, varsayılan yöntem başarısız olduğu için ızgara aramasıyla kestirildi | Hayır |
| D15 | Türkiye'de küçük örneklem kuralı: n < 15 ise klasik standart hata; parçalı modelde her iki dönemde en az 4 gözlem | Evet; kural sonuçların yönüne değil, gözlem sayısına göre konuldu |
| D16 | Türkiye–grup karşılaştırması, nokta tahmini yerine eğim farkı ve güven aralığıyla yapıldı | Evet |
| D17 | M2 kalıntıları normal olmadığından yükseköğretimde esas karar işaret testine dayandırıldı | Evet; karar değişmedi |

---

## 9. Sınırlılıklar

- Tamamlama oranları hane anketlerinden geldiğinden ülke başına gözlem sayısı azdır (medyan 5); Türkiye'de bu, eğilimlerin doğrulanmasını engellemektedir.
- Okul dışı oranlarında gözlemlerin yaklaşık %30'u UIS tahmini, %8–10'u bu çalışmadaki interpolasyondur; ilkokul bulgusu bu değerlere duyarlıdır.
- Ortalamalar ağırlıksızdır, yani tipik ülkeyi betimler; nüfusu büyük ülkelerin ağırlığı yansıtılmamıştır.
- Gelir grupları tüm yıllar için bugünkü sınıflandırmaya göre alınmıştır.
- 2015 kırılması kuramsal olarak seçilmiş tek bir noktadır; ilerlemenin başka bir yılda (örneğin 2008) kırılmış olması dışlanmamaktadır.
- Türkiye'nin 2023 verisindeki sıçramanın kaynağı metadata ile doğrulanamamıştır; UNESCO'nun sonraki sürümü bunun tek yıllık bir sapma olduğunu düşündürmektedir (bkz. Bölüm 6 notu).

---

## 10. Sonraki adımlar

1. **Kontrol:** UIS metadata dosyasıyla Türkiye'nin 2022–2023 değişiminin kaynağının doğrulanması.
2. **Dördüncü aşama:** H1–H3'ün test setinde sınanması. H1 (erişim ve öğrenme) için PISA öğrenci verisi, kapsam endeksi ve iki Dünya Bankası göstergesi (`SE.PRM.DURA`, `SM.POP.REFG`), H2 için servet dilimi eğilimleri, H3 için Türkiye PISA verisi kullanılacaktır.
3. **Nihai rapor:** Dört aşamanın bulgularını birleştiren Türkçe ve İngilizce rapor.

---

## Ek A. Kullanılan ölçüler

| Ölçü | Açıklama |
|---|---|
| **GEE (genelleştirilmiş tahmin denklemleri)** | Aynı birimden (ülkeden) gelen tekrarlı gözlemleri bir küme olarak ele alan model. Gözlemler arasındaki bağımlılığı bir çalışma korelasyon yapısıyla tanımlar ve standart hataları buna dayanıklı (robust) biçimde hesaplar. Normallik varsayımı gerektirmez. |
| **Fractional logit** | 0 ile 1 arasındaki oranlar için logit bağlantılı model. Tahminlerin 0'ın altına ya da 1'in üstüne çıkmasını engeller. |
| **Exchangeable ve AR(1) korelasyon** | Exchangeable, bir ülkenin tüm yılları arasında aynı korelasyonu varsayar. AR(1), birbirine yakın yılların uzak yıllardan daha fazla benzediğini varsayar. |
| **AME (ortalama marjinal etki)** | Logit katsayısı doğrudan okunamadığından, her gözlem için bir yıllık değişimin oranda yarattığı farkın ortalaması. Birimi yüzde puan/yıldır. |
| **Doğrusal karma model** | Her ülkeye kendi başlangıç düzeyi ve eğimi için rastgele etki tanıyan model. |
| **Parçalı model** | Belirli bir noktada (burada 2015) eğimin değişmesine izin veren model. Eğim farkı (β_post), iki dönem arasındaki hız farkını gösterir. |
| **Wald testi** | Birden fazla katsayının birlikte sıfır olup olmadığını sınar. Burada dört gelir grubunun eğimlerinin eşitliğini tek seferde sınamak için kullanılmıştır. |
| **Mann-Kendall testi** | Tek bir serinin zaman içinde düzenli olarak artıp azalmadığını sınayan, sıralara dayalı, parametrik olmayan test. |
| **Theil-Sen eğimi** | Tüm nokta çiftleri arasındaki eğimlerin medyanı; uç değerlere dayanıklı bir eğim tahmini. |
| **İşaret testi** | Eğimi iyileşme yönünde olan ülkelerin oranının yarıdan anlamlı biçimde farklı olup olmadığını sınar. |
| **HAC (Newey-West) standart hata** | Ardışık yılların hatalarının ilişkili olabileceğini hesaba katan standart hata. Küçük örneklemlerde güven aralıklarını yapay olarak daralttığından yalnızca n ≥ 15 olduğunda kullanılmıştır. |
| **Tek ülke çıkarma** | Her ülke sırayla analizden çıkarılarak sonucun tek bir ülkeye bağlı olup olmadığının kontrol edilmesi. |
| **Holm düzeltmesi** | Aynı ailedeki p değerleri küçükten büyüğe sıralanır; en küçüğü test sayısıyla, ikincisi bir eksiğiyle çarpılır ve bu şekilde devam edilir. |

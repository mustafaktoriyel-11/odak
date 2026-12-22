G=r"""Düz formül sorusu YAZMA; ZATEN VAR'daki aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma (12. sınıf ve Mezun sorularını da tara). Üç adımı geçen uzun işlem YOK.
Eğriyi Python ifadesiyle ver; çizilen eğri kökteki kuralla AYNI olsun, asimptotu `kesik` ile çiz. Şekil cevabı yazmasın. Kökte verilen değeri şekilde yineleme. Şekil süs olmasın: soru şekil olmadan çözülüyorsa şekil koyma. Grafikten okunacak her değer ızgara noktasında olsun. İki grafik aynı düzlemdeyse hangisinin $f$, hangisinin $g$ olduğu ŞEKİLDEN belli olsun (üzerindeki adlı noktalarla: kökte "A noktasından geçen $f$" gibi). "Asimptot" yerine "grafiğin yaklaştığı ama kesmediği doğru" yaz. $\ln x$ geçen kökte "$e$ tabanında logaritma" diye kısaca açıkla; $\log x$ onluk logaritmadır.
Gerçek yaşam sorularında model kökte verilsin, sayılar gerçekçi ve sonuç tam/kolay olsun; gereken yaklaşık logaritma değeri kökte ya da tabloda verilsin. "Kaçıncı adımda hata" sorusunda tek ve kesin bir hatalı adım olsun.
Tanım kümesi sorusunda "en geniş tanım kümesi" de. Bütün partide YOK: mutlak değer, parçalı KURALLI fonksiyon (doğru parçalarından oluşan grafik serbest), dizi, limit, türev, integral, $n$ kez bileşke, birim/etkisiz fonksiyon adı.
Harman sorularında `konu` ilk yazılan asıl konu, `konular` iki kimlikli liste. Geçerli kimlikler: 11.1.1, 11.1.2, 11.2.1, 11.2.2, 11.2.3, 11.2.4, 11.2.5, 11.3.1, 11.3.2, 11.4.1, 11.4.2, 11.4.3, 11.4.4, 11.5.1, 11.5.2. İki konu da çözüm için GEREKLİ olsun.
"""
L={
'A':(['11.5.1','11.4.4','11.3.2','12.1.3'],r"""# Tip listesi A: 11. sınıf, 56 soru (bileşke ikinci tur 24 + denklem/eşitsizlik ikinci tur 12 + eski konular 6 + harman 14). "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil ("koor", "tablo", "birim") olsun.
"""+G+r"""SINIR (56 soru): fonksiyonlarda dört işlem ($f+g$, $f-g$, $f\cdot g$, $\dfrac fg$ adıyla yeni fonksiyon kurma) YOK, 24 Mayıs'ta açılıyor ve öbür yazarda.
## 11.5.1 Bileşke fonksiyonlar, İKİNCİ tur (24 soru, `konu` "11.5.1"). Yapıca ilk turdan (ZATEN VAR) farklı olsun.
Bileşenler doğrusal, karesel, karekök, rasyonel, sin/cos, üstel, logaritmik ya da tablo/grafikle verilen fonksiyonlardır. $(f\circ g)(x)=f(g(x))$. YOK: üçten çok fonksiyon, özyineleme, periyodik $f$ için genel sonuç, keyfî $f$ ve $g$ için $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ kuralı.
Hatalar: sırayı ters alma; $f(g(x))$'i çarpım sanma; tanım kümesini yalnız sadeleşmiş kurala bakarak bulma; içtekinin görüntüsünün dıştakinin tanım kümesinde olması gerektiğini unutma; girdi ile çıktıyı karıştırma; azalanla azalanın bileşkesini azalan sanma; $f^{-1}$'i $\frac1f$ sanma; ötelemenin yönü.
- H1 | z 1,1,1,2 | Değer ve ters yönde okuma: bileşkenin tablosunu tamamlama, $f(g(a))$ verilince $a$'yı grafikten bulma, bileşkenin hangi noktadan geçtiği.
- H2 | z 1,1,2,2 | Bileşkenin grafiği: $f$'nin grafiği verilip $f(x+2)$, $f(-x)$, $f(2x)$, $3-f(x)$ gibi bileşkelerin grafiğinden nokta, sıfır, aralık bulma; grafiği verilen bileşkenin hangisi olduğu.
- H3 | z 1,2,3 | Tanımlı olma koşulu: yeni kurguda (içteki fonksiyon grafikle, dıştaki $\sqrt{\ }$/$\log$/rasyonel; parametre ile tanım kümesi).
- H4 | z 1,2,2 | Kural bulma: $f(3x-2)$ gibi verilen ifadeden $f(x)$; $f\circ g$ ve $g$ verilince $f$; $f\circ g$ ve $f$ verilince $g$ (iki olası $g$'den koşulu sağlayan).
- H5 | z 1,2,2,3 | Nitel özellik: işaret tablosu, sıfır sayısı, artan/azalan aralık, en büyük-en küçük değer; içteki ve dıştaki ayrı ayrı grafik/tabloyla.
- H6 | z 2,3 | Muhakeme: bileşke hakkında varsayım ve karşı örnek; öğrencinin çözümünde ilk hatalı adım.
- H7 | z 1,2,2,3 | Gerçek yaşam, DÖRT AYRI yeni bağlam (ör. fırın sıcaklığı-pişme süresi, ışık-bitki büyümesi, döviz-gümrük, yarıçapı büyüyen su halkasının alanı, eğim-hız, tuzluluk-kaldırma): bileşkenin anlamı, sırası, belirli değere ulaşma anı.
## 11.4.4 Üstel/logaritmik denklem ve eşitsizlik, İKİNCİ tur (12 soru, `konu` "11.4.4")
YOK: bilinmeyenin tabanda olduğu logaritma, $x^{\log x}$, trigonometrik üs. Hatalar: tanım koşulunu denetlememe; $t=a^x$'te negatif $t$'yi alma; $0<a<1$'de yönü çevirmeme; yukarı/aşağı yuvarlama; yüzde değişimde çarpan yerine artışı alma.
- J1 | z 1,1,2 | Üstel ve logaritmik denklem: yeni kurgu (iki bilinmeyenli küçük sistem, köklü taban, ortak çarpan).
- J2 | z 1,2,2 | Eşitsizlik: tam sayı çözüm sayısı, tanım koşuluyla kesişim, parametre.
- J3 | z 2,3 | Grafikten: kesişim, çözüm aralığı, parametreye göre kök sayısı.
- J4 | z 1,2,2,3 | Gerçek yaşam, DÖRT AYRI yeni bağlam (ZATEN VAR'dakiler DIŞINDA; ör. ışığın suda azalması, pil doluluğu, orman alanı, haber yayılması, ikinci el araç değeri).
## Eski konuların yeni turu (6 soru)
- K1 | z 1,2,2 | `konu` "11.3.2" Trigonometrik denklem (yalnız birinci kuvvet, aralık kökte; toplam-fark formülü yok). Kök sayısını sayısal da doğrula.
- K2 | z 1,1,2 | `konu` "11.3.1", "11.4.1", "11.4.3" (birer soru) Nitel özellik ya da grafikten sabit bulma.
## Harman (14 soru, `konular` ZORUNLU)
- N1 | z 1,2,2,3 | `konu` "11.5.1", `konular` ["11.5.1","11.3.1"] Trigonometrik fonksiyonla bileşke: görüntü kümesi, sıfır, işaret, grafik.
- N2 | z 1,2,2 | `konu` "11.4.3", `konular` ["11.4.3","11.3.1"] Logaritma/üstel ile sin, cos değerleri: ör. $\log_2(\sin\alpha)$'nın tanımlı olduğu bölgeler, en büyük değeri (bileşke gösterimi olmadan).
- N3 | z 2,2,3 | `konu` "11.4.4", `konular` ["11.4.4","11.3.2"] ya da ["11.4.4","11.5.1"] Dönüşümle birbirine bağlanan denklem.
- N4 | z 1,2,3,3 | `konu` "11.5.1", `konular` ["11.5.1","11.4.1"] ya da ["11.5.1","11.4.3"] Üstel/logaritmik fonksiyonla bileşke: tanım kümesi, artanlık, ters.
"""),
'B':(['11.5.2','11.2.1','11.2.2','11.2.3','11.2.4','11.2.5','11.1.1','11.1.2'],r"""# Tip listesi B: 11. sınıf, 56 soru (11.5.2 fonksiyonlarda dört işlem 34 + bununla harman 6 + 1. dönem harmanı 16). "z" sütunundaki her sayı bir soru demektir. En az 28 soruda şekil ("koor", "tablo", "geo", "birim") olsun.
"""+G+r"""## 11.5.2 Fonksiyonlarda dört işlem (34 soru, `konu` "11.5.2")
Resmî kapsam: dört işlemin YAPILABİLME koşulları (tanım kümelerinin kesişimi, bölmede paydanın sıfır olmaması), toplama ve çıkarmanın hem cebirsel hem GRAFİKLE, çarpma ve bölmenin cebirsel (tablo ya da tek noktadaki grafik değeriyle de) gösterimi, oluşan fonksiyonun $f$ ve $g$'ye göre değişiminin sözle açıklanması. $(f+g)(x)=f(x)+g(x)$, $\left(\dfrac fg\right)(x)=\dfrac{f(x)}{g(x)}$.
Bileşenler doğrusal, karesel, karekök, rasyonel, sin/cos, üstel, logaritmik ya da tablo, sıralı ikili kümesi, grafikle verilen fonksiyonlardır. YOK: "değişme, birleşme, dağılma, etkisiz eleman, ters eleman" adları; polinom bölmesi; bileşkenin dört işlem üzerine dağılma kuralı.
Hatalar: tanım kümelerinin birleşimini alma; bölmede paydayı sıfır yapan $x$'i çıkarmama; sadeleşen kuralda gizli kalan koşulu unutma ($\dfrac{x^2-4}{x-2}$); $f-g$'de parantezi açarken işaret; tabloda $x$ değerlerini de toplama/çarpma; $(f\cdot g)(x)$ ile $(f\circ g)(x)$'i karıştırma; $f+g$'nin en büyük değerini en büyük değerlerin toplamı sanma; grafikte $f-g$'yi $g-f$ alma; $2f(x)$ ile $f(2x)$'i karıştırma; artan ile artanın çarpımını hep artan sanma.
- P1 | z 1,1,1,1,2 | Tek noktada değer: tablo, sıralı ikililer, iki grafik, kural + grafik; $2f-3g$, $f\cdot g$, $\dfrac fg$; verilen toplam ve farktan $f(a)$, $g(a)$.
- P2 | z 1,1,2,2,2,3 | Tanım kümesi: küme/tablo ile verilenlerde kesişim; $\sqrt{\ }$, $\log$, rasyonel; bölmede çıkarılan değerler; sadeleşince gizlenen koşul; grafikle verilen paydanın sıfırları; eleman sayısı ya da tam sayı sayısı.
- P3 | z 1,1,2,2,2,3 | Toplama-çıkarma grafikle: doğru parçalarından oluşan $f$ ve $g$'den $f+g$ ya da $f-g$'nin grafiğinden geçen nokta, hangi aralıkta sabit olduğu, $f-g$'nin sıfırının kesişim noktası olması, grafiği verilen $f+g$ ile $f$'den $g$.
- P4 | z 1,2,2,2 | Kural bulma: $f+g$ ve $f-g$'den $f\cdot g$; $f\cdot g$ ile $f$'den $g$; eşitlik her $x$ için sağlanınca parametre.
- P5 | z 1,2,2,3 | İşaret ve sıfır: $f\cdot g$ ve $\dfrac fg$'nin işareti, sıfırları, tanımsız olduğu yer ($f$ ve $g$'nin işaret tablosu ya da grafiğinden); $f\cdot g$'nin negatif olduğu aralık.
- P6 | z 2,2,3 | Muhakeme: "iki artan fonksiyonun toplamı artandır" doğru, "çarpımı artandır" yanlış gibi önermeler, tek/çift fonksiyonların toplamı ve çarpımı, karşı örnek seçme, öğrenci çözümünde ilk hatalı adım.
- P7 | z 1,1,2,2,2,3 | Gerçek yaşam, ALTI AYRI bağlam: gelir-gider-kâr, depoya giren-çıkan su, nüfus x kişi başı tüketim, toplam yol/süre, iki kaynağın gücü, birim maliyet $\dfrac{C(n)}{n}$. Hangi işlemin anlamlı olduğu ya da değeri; biri grafik, biri tablo ile.
## 11.5.2 ile harman (6 soru, `konu` "11.5.2")
- R1 | z 2,2,3 | `konular` ["11.5.2","11.5.1"] Dört işlem ile bileşke bir arada; sırayı ve $\circ$ ile $\cdot$ ayrımını yoklasın.
- R2 | z 1,2,2 | `konular` ["11.5.2","11.4.3"], ["11.5.2","11.4.1"], ["11.5.2","11.3.1"] (birer soru) Logaritma, üstel, trigonometrik bileşenlerle toplam/çarpım/bölüm.
## 1. ve 2. dönem harmanı (16 soru; dört işlem kavramı ve gösterimi BURADA YOK, `konular` ZORUNLU)
SINIR: yamukta orta taban, kirişler dörtgeni, orta noktalar dörtgeni, eğilim doğrusu, regresyon, $r$'yi formülle hesaplama, sinüs/kosinüs teoremi, $\dfrac12ab\sin C$, "benzerlik oranının karesi" ezberi yok; yalnız dışbükey dörtgen. BSO kullanan kökte $n_1$-$n_4$ tanımlansın. Verilen ölçülerle şeklin gerçekten kurulduğunu kodla denetle; "geo" şeklini gerçek ölçüyle çiz.
- T1 | z 1,2,2,3 | `konu` "11.2.1", `konular` ["11.2.1","11.2.4"] ya da ["11.2.1","11.2.5"] Düzgün çokgenin içinde/yanında özel dörtgen: açı ya da uzunluk.
- T2 | z 1,2,2 | `konu` "11.2.2" ya da "11.2.3", `konular` ["11.2.2","11.2.3"], ["11.2.2","11.2.5"], ["11.2.3","11.2.4"] Sınıflandırma ve açı birlikte.
- T3 | z 1,2,2 | `konu` "11.2.4", `konular` ["11.2.4","11.3.1"] Düzgün çokgenin merkez açısı ile radyan, birim çember üzerindeki köşelerin koordinatı, işaret.
- T4 | z 1,2,2 | `konu` "11.2.5", `konular` ["11.2.5","11.4.1"] ya da ["11.2.5","11.4.4"] İç içe büyüyen/küçülen çokgenlerde çevre ya da alanın üstel değişimi.
- T5 | z 1,2,2 | `konu` "11.1.1" ya da "11.1.2", `konular` ["11.1.1","11.4.1"], ["11.1.1","11.3.1"], ["11.1.2","11.4.3"] Serpme diyagramının doğrusal olmayan ilişkiyi (üstel, dönemli) göstermesi; ilişki yorumu.
""")}

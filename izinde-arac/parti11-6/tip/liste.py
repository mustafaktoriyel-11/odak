G=r"""Bu sorular 3 - 25 Haziran'da, yılın SON üç haftasında sorulacak; bütün konular işlenmiş. Banka dolu (690 soru): yeni sayı yetmez, yeni YAPI bul (ters yönden sorma, eksik veriyi tamamlama, iki gösterimi eşleme, koşulu sağlayanı seçme, karşılaştırma). Düz formül sorusu YAZMA; ZATEN VAR'daki aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma (12. sınıf ve Mezun sorularını da tara). Üç adımı geçen uzun işlem YOK.
Eğriyi Python ifadesiyle ver; çizilen eğri kökteki kuralla AYNI olsun, asimptotu `kesik` ile çiz. Şekil cevabı yazmasın. Kökte verilen değeri şekilde yineleme. Şekil süs olmasın: soru şekil olmadan çözülüyorsa şekil koyma. Grafikten okunacak her değer ızgara noktasında olsun. İki grafik aynı düzlemdeyse hangisinin $f$, hangisinin $g$ olduğu ŞEKİLDEN belli olsun (üzerindeki adlı noktalarla: kökte "A noktasından geçen $f$" gibi). "Asimptot" yerine "grafiğin yaklaştığı ama kesmediği doğru" yaz. $\ln x$ geçen kökte "$e$ tabanında logaritma" diye kısaca açıkla; $\log x$ onluk logaritmadır.
Gerçek yaşam sorularında model kökte verilsin, sayılar gerçekçi ve sonuç tam/kolay olsun. "Kaçıncı adımda hata" sorusunda tek ve kesin bir hatalı adım olsun (dosyada en çok 2 tane).
"En geniş tanım kümesi" de. Bütün partide YOK: mutlak değer, parçalı KURALLI fonksiyon (doğru parçalarından oluşan grafik serbest), dizi, limit, türev, integral, $n$ kez bileşke, birim/etkisiz fonksiyon adı, toplam-fark/yarım açı formülü, çarpanlara ayrılan ya da $\sin^2x$'li trigonometrik denklem, sekant, kosekant, arcsin.
Harman sorularında `konu` ilk yazılan asıl konu, `konular` iki kimlikli liste. Geçerli kimlikler: 11.1.1, 11.1.2, 11.2.1, 11.2.2, 11.2.3, 11.2.4, 11.2.5, 11.3.1, 11.3.2, 11.4.1, 11.4.2, 11.4.3, 11.4.4, 11.5.1, 11.5.2. İki konu da çözüm için GEREKLİ olsun.
"""
L={
'A':(['11.5.2','11.5.1','11.4.4','12.1.3'],r"""# Tip listesi A: 11. sınıf, 46 soru (11.5.2 ikinci tur 24 + bununla harman 9 + 11.5.1 7 + 11.4.4 6). "z" sütunundaki her sayı bir soru demektir. En az 20 soruda şekil ("koor", "tablo") olsun.
"""+G+r"""## 11.5.2 Fonksiyonlarda dört işlem, İKİNCİ tur (24 soru, `konu` "11.5.2")
Resmî kapsam: dört işlemin YAPILABİLME koşulları (tanım kümelerinin kesişimi, bölmede paydanın sıfır olmaması), toplama ve çıkarmanın hem cebirsel hem GRAFİKLE, çarpma ve bölmenin cebirsel (tablo ya da tek noktadaki grafik değeriyle de) gösterimi, oluşan fonksiyonun $f$ ve $g$'ye göre değişiminin sözle açıklanması.
Bileşenler doğrusal, karesel, karekök, rasyonel, sin/cos, üstel, logaritmik ya da tablo, sıralı ikili kümesi, grafikle verilen fonksiyonlardır. YOK: "değişme, birleşme, dağılma, etkisiz eleman, ters eleman" adları; polinom bölmesi; bileşkenin dört işlem üzerine dağılma kuralı.
Hatalar: tanım kümelerinin birleşimini alma; paydayı sıfır yapan $x$'i çıkarmama; sadeleşen kuralda gizli koşulu unutma; $f-g$'de parantez işareti; tabloda $x$'leri de toplama; $\cdot$ ile $\circ$'yi karıştırma; en büyük değerlerin toplamını toplamın en büyük değeri sanma; $f-g$'yi $g-f$ alma; $2f(x)$ ile $f(2x)$; eğimleri toplarken işareti yitirme.
- P1 | z 1,1,1,2 | Tek noktada değer, YENİ yapı: $f$, $g$, $f+g$, $f\cdot g$ satırlarından bazı hücreleri boş tabloyu tamamlama; $\dfrac fg$ ve $f+g$'nin değerinden $f(a)$; $f$ ve $f\cdot g$'nin grafiklerinin geçtiği noktalardan $g$'nin geçtiği nokta.
- P2 | z 1,2,2,3 | Tanım kümesi: $\dfrac fg$ ile $\dfrac gf$'nin tanım kümelerini karşılaştırma; $f+g$'nin tanım kümesi verilen aralık olsun diye parametre; sıralı ikili kümesinde $\dfrac fg$'nin eleman sayısı; grafikte uçları açık/kapalı iki parçanın ortak tanım aralığı.
- P3 | z 1,2,2,3 | Grafikle toplama-çıkarma, YENİ yapı: aynı $x$'teki iki nokta arasındaki düşey uzaklığın $f-g$ oluşu; iki doğrunun toplamının eğimi ve kesim noktası; $f+g$ ile $f$ verilince $g$'nin bir aralıktaki eğimi; $f+g$'nin artan olduğu aralık.
- P4 | z 1,2,2 | Kural ve parametre: $f+g$'nin sabit, doğrusal ya da çift olması için parametre; $f-g$'nin grafiğinin $x$ eksenine değmesi; $f\cdot g$'nin verilen noktadan geçmesi.
- P5 | z 1,2,3 | İşaret/sıfır: $\dfrac fg>1$ ile $f$, $g$ sıralaması arasındaki ilişki; $f\cdot g$'nin sıfırlarından $f$ ve $g$'nin sıfırları; tabloda $f-g$'nin işaret değiştirdiği ardışık tam sayılar.
- P6 | z 2,2,3 | Muhakeme: artan $f$, azalan $g$ için hangisi KESİN ($f-g$ artan); tek/çift fonksiyonların çarpımı ve bölümü; $f+g$ bire bir olmayabilir (karşı örnek); öğrenci çözümünde ilk hatalı adım.
- P7 | z 1,2,2 | Gerçek yaşam, ÜÇ AYRI bağlam (mum atölyesi, su deposu, kentin suyu, ortalama hız, güneş-rüzgâr gücü, birim maliyet DIŞINDA; ör. seyirci sayısı x bilet fiyatı, hektar x hektar başına verim, karbon salımı - ağaçların tuttuğu). Biri grafik, biri tablo ile.
## 11.5.2 ile harman (9 soru, `konu` "11.5.2")
- R1 | z 1,2,2,3 | `konular` ["11.5.2","11.5.1"] Dört işlem ile bileşke bir arada (grafik, tablo, kural); hangi bağlamda çarpım, hangisinde bileşke gerektiği.
- R2 | z 2,2,3 | `konular` ["11.5.2","11.4.1"], ["11.5.2","11.4.3"], ["11.5.2","11.4.4"] (birer soru).
- R3 | z 1,2 | `konular` ["11.5.2","11.3.1"] sin/cos bileşenli toplam, çarpım ya da bölüm: tanım kümesi, işaret, tek/çift.
## 11.5.1 Bileşke fonksiyonlar, ÜÇÜNCÜ tur (7 soru, `konu` "11.5.1"; son 3'ünde `konular`)
YOK: üçten çok fonksiyon, keyfî $f$ ve $g$ için $(f\circ g)^{-1}$ kuralı. Bankada 72 bileşke sorusu var; yapısı onlardan farklı olsun.
- H1 | z 1,2,2,3 | Ör. ok diyagramı yerine iki sıralı ikili kümesinden bileşkenin tanımlı olduğu elemanlar; $f\circ g=g\circ f$ olması için parametre; bileşkenin sabit olması; birim dönüştürme zinciri; iki tablodan bileşkenin görüntü kümesi.
- H2 | z 1,2,3 | `konular` ["11.5.1","11.4.1"], ["11.5.1","11.4.3"], ["11.5.1","11.3.1"] (birer soru).
## 11.4.4 Üstel/logaritmik denklem ve eşitsizlik, ÜÇÜNCÜ tur (6 soru, `konu` "11.4.4")
YOK: bilinmeyenin tabanda olduğu logaritma, $x^{\log x}$, trigonometrik üs.
- J1 | z 1,1,2 | Denklem: yeni kurgu (kökün verilip katsayının sorulması; aynı köke sahip iki denklem; tabloda verilen değerlerle).
- J2 | z 2,2,3 | Eşitsizlik (tanım koşuluyla kesişim; tam sayı çözüm sayısından sınır bulma) ve bir gerçek yaşam bağlamı (ZATEN VAR'dakiler DIŞINDA).
"""),
'B':(['11.2.1','11.2.2','11.2.3','11.2.4','11.2.5','11.1.1','11.1.2','11.3.1','11.3.2','11.4.1','11.4.2','11.4.3'],r"""# Tip listesi B: 11. sınıf YIL TEKRARI, 46 soru (geometri 23 + veri 7 + trigonometri 9 + üstel ve logaritma 7). "z" sütunundaki her sayı bir soru demektir. En az 26 soruda şekil ("geo", "koor", "birim", "tablo") olsun.
"""+G+r"""## Geometri (23 soru)
Bilinen: açı, benzerlik, Pisagor, $30^\circ$-$45^\circ$-$60^\circ$ üçgenleri, sinüs ve kosinüs teoremi, $\frac12ab\sin C$, özel dörtgenlerin özellikleri, dışbükey çokgende açı ve köşegen sayısı. YOK: yamukta orta taban, kirişler dörtgeni, orta noktalar dörtgeni, çevre açı/teğet, koordinatla alan formülü, "benzerlik oranının karesi" ezberi. Yamuğun tanımına bağlı (paralelkenar yamuk mudur) soru yazma.
Şekli "geo" ile gerçek ölçüsünde çiz; paralel, dik, eş denilen şekilde öyle çıksın; ölçülerin mümkün olduğunu kodla denetle. Köşe harfleri çizgiye binmesin. 3-4-5 ve 5-12-13 üçlülerini toplam en çok 3 kez kullan. Hatalar: köşegeni her dörtgende açıortay sanma; ikizkenar yamukta köşegenleri birbirini ortalar sanma; iç açı yerine dış açıyı alma; köşegen sayısında ikiye bölmeyi unutma; alanda yüksekliği yan kenar sanma.
- T1 | z 1,1,2,2,2,3 | `konu` "11.2.1" Dörtgende açı, uzunluk, alan: farklı dörtgenler; ör. paralelkenarın içindeki noktadan kenarlara uzaklıklar, aynı tabanlı iki paralelkenar, dikdörtgenin köşegenine paralel çizilen doğru, kareye dıştan eklenen üçgen, deltoidde köşegen üzerindeki nokta.
- T2 | z 1,2,2,3 | `konu` "11.2.2" Sınıflandırma ilişkileri: iki koşuldan hangisinin fazlalık olduğu; Venn/tablo ile küme ilişkisi; bir dörtgeni dönüştürme (kenar uzatma, kesip çevirme) sonucu tür; verilen köşegen ölçülerinden tür ve uzunluk.
- T3 | z 1,2,2 | `konu` "11.2.3" İçbükey/dışbükey: şekilden bir köşeyi taşıyınca türün değişmesi; içbükey çokgende açı; en az kaç dışbükey parçaya ayrıldığı (şekille, tek kesin cevap).
- T4 | z 1,2,2,2,3 | `konu` "11.2.4" Dışbükey çokgen: açı ve köşegen sayısı koşullarından kenar sayısı; düzgün çokgende farklı uzunlukta köşegen, simetri ekseni, dönme açısı; iki düzgün çokgenin ortak kenarla birleşmesi; biri eksik toplanan iç açı.
- T5 | z 1,2,2,2,3 | `konu` "11.2.5" Çokgen problemleri: BEŞ AYRI yeni bağlam (ör. çadır yüzü, bal peteği rafı, yelken, saat kadranı, bahçe yolu, vitray): alan, çevre, kesim, döşeme.
## Veri (7 soru)
Var: serpme diyagramı, yön/güç, aykırı değer, BSO, $r$'nin YORUMU, ilişki-neden farkı, ortak değişken, genelleme. YOK: eğilim doğrusu (sözü bile), regresyon, $r$'nin formülle hesabı, standart sapma. BSO kullanan kökte tanımla: ortalama doğruları grafiği dört bölgeye ayırır; BSO $=\dfrac{n_1+n_3-n_2-n_4}{n}$, $n_1$-$n_4$: I-IV. bölgedeki nokta sayıları. Ortalama doğruları `kesik`, üzerinde nokta olmasın; ortalamaları Python'la doğrula.
- V1 | z 1,2,2,3 | `konu` "11.1.1" Ör. bir noktanın yeri düzeltilince BSO'nun değişimi, iki değişken çiftinden hangisinin serpme diyagramı olduğu, eksik koordinatı ortalamadan bulup bölgesini söyleme.
- V2 | z 1,2,2 | `konu` "11.1.2" Başkasının yorumunu değerlendirme; karar grafikte SAYARAK ya da hesapla verilsin; doğru şık en uzun şık OLMASIN.
## Trigonometri (9 soru)
$\sin(\pi-x)$ gibi eşitlikler birim çember simetrisiyle; ezber formül adı yok. Denklemde yalnız birinci kuvvet, aralık HER kökte yazılı, kök sayısını sayısal da doğrula.
- U1 | z 1,1,2,2,3 | `konu` "11.3.1" Birim çember, işaret, periyot, dönüştürülmüş grafikten sabitler, bir gerçek yaşam modeli (dönme dolap, gelgit, su derinliği DIŞINDA).
- U2 | z 1,2,2,3 | `konu` "11.3.2" Grafikle kök, köklerin toplamı, parametre, bir bağlam (ZATEN VAR'dakiler dışında).
## Üstel ve logaritma (7 soru)
- W1 | z 1,2,3 | `konu` "11.4.1" Üstel fonksiyon: grafikten sabit, iki modeli karşılaştırma, değişmeyen özellik.
- W2 | z 1,2 | `konu` "11.4.2" Ters ve logaritmanın tanımı.
- W3 | z 1,3 | `konu` "11.4.3" Grafik ve işlem özellikleri.
""")}

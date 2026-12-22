ORT=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Her soruyu Python'da veriden GERÇEKTEN hesapla; yanlış şıkkın sayısı, hata cümlesindeki yanlışı yapınca çıkan sayı olsun.
- Şekil cevabı göstermesin; şekildeki değer köke yinelenmesin. Uzun veri listesini köke değil tabloya ya da grafiğe koy.
- Aynı düşünceyi iki soruda yineleme; aynı veri kümesini ya da aynı kök kalıbını yeniden kullanma. Her soru başka cümleyle başlasın. Bağlamlar çeşitli ve gerçekçi olsun (spor, ulaşım, sağlık, hava, üretim, okul; hepsi "sınav puanı" olmasın), alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın. Sözel şıklarda tek doğru, tartışmasız doğru olsun; "en iyi/en uygun" sorularında öbür dördü açık bir nedenle yanlış olsun.
'''
IST=r'''İSTATİSTİK TANIMLARI (hep böyle kullan):
- Ortanca: sıralı verinin ortasındaki değer; veri sayısı çiftse ortadaki iki değerin ortalaması. Tepe değer: en çok yinelenen değer. Açıklık: en büyük eksi en küçük.
- Alt çeyrek $Ç_1$: sıralı verinin alt yarısının ortancası; üst çeyrek $Ç_3$: üst yarısının ortancası; çeyrekler açıklığı $Ç_3-Ç_1$. Çeyrek hesabı isteyen her soruda VERİ SAYISI ÇİFT olsun. Formülde "Ç" kullanma: çeyrekleri kökte sözcükle yaz.
- Histogramda gruplar eşit genişliktedir; her grupta sol uç dâhil, sağ uç dâhil değil. Buna bağlı soruda kökte yaz.
- Kutu grafiği: en küçük, alt çeyrek, ortanca, üst çeyrek, en büyük değer. Kutu grafiğinden ortalama ve veri sayısı OKUNAMAZ; "her bölümde verilerin yaklaşık dörtte biri" bulunur. Tam sayı isteyen soruda veriler birbirinden farklı ve sayıları 4'ün katı desin.
- Standart sapma FORMÜLLE HESAPLANMAZ (resmî sınır): değeri hazır verilir ya da "ortalamadan uzaklıklara bakarak" karşılaştırılır.
SINIR (9.6.1): Var: nokta grafiği, histogram, kutu grafiği; aritmetik ortalama, ortanca, tepe değer, açıklık, çeyrekler açıklığı, standart sapma (kavram); araştırma sorusu, evren, örneklem, değişebilirlik. YOK: standart sapma/varyans formülü ve hesabı, ortalama mutlak sapma, kök-yaprak, "aykırı değer", "çarpık/simetrik dağılım", yüzdelik, normal dağılım, tabakalı/küme/sistematik örnekleme adları, histogramda grup genişliği formülü, iki değişken arasındaki ilişki, OLASILIK. "Çarpıklık" gerekiyorsa "bir uçtaki çok büyük değer" de.
'''
SEC=('9-0205','9-0257')
G=r'''SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon, dizi/toplam sembolü, olasılık hesabı YOK.
'''
L={
'A':(['9.6.1'],r'''# Tip listesi A: 9.6.1 Tek nicel değişkenli veri dağılımları, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 40'ında şekil olsun ("nokta", "noktalar", "histogram", "kutu", "tablo").
'''+G+ORT+IST+r'''
Her soruda `konu` "9.6.1" ve ayrıca `kazanim` alanı: A tiplerinde "9.6.1-1", B tiplerinde "9.6.1-2", C tiplerinde "9.6.1-3". SIRA KURALI: öğrenci A sorularını grafik ve ortalama konusu işlenmeden, B sorularını çeyrek/kutu grafiği işlenmeden çözer. A'da yalnız ortaokul bilgisi (ortalama, açıklık) gerekebilir; A ve B'de çeyrek, kutu grafiği, standart sapma; C'de standart sapma GEÇMEZ.
Hatalar: sıralamadan ortanca alma; ortalamada kişi sayısı yerine farklı değer sayısına bölme; tepe değer yerine en yüksek sıklığı yazma; histogramda sütun yüksekliğini veri değeri sanma; açıklığı eksenin uçlarından alma; ortancayı en küçük ile en büyüğün ortası sanma; gönüllülerden ya da kolay ulaşılanlardan evrene genelleme; kutuda uzun bölümde daha çok veri var sanma; ortancayı kutunun tam ortası sanma.
## A: Araştırma süreci (12 soru; en çok 4 şekil, tablo olabilir)
- A1 | z 1,1,2 | İstatistiksel araştırma sorusu: cevabı değişen, nicel veri toplamayı gerektiren soru hangisidir; betimleme ile karşılaştırma sorusunu ayırma.
- A2 | z 1,2,2 | Evren ve örneklem: örneklemi evreni temsil etmeyen plan, rastgele seçim, sonucun hangi gruba genellenebileceği.
- A3 | z 1,2,3 | Değişebilirliğin kaynağı: doğal, ölçümden, müdahaleden, örneklemden. Türün ne demek olduğunu kökte bir cümleyle hatırlat.
- A4 | z 2,2,3 | Veri toplama planı: hangi değişken, ölçme aracı/birim karışıklığı, veriyi analize hazırlama (yanlış girilmiş kayıt, eksik veri), planın hangi soruyu yanıtlayamayacağı.
## B: Nokta grafiği, histogram, merkez ve açıklık (28 soru)
- B1 | z 1,1,2,2 | Nokta grafiğinden ortanca, tepe değer, ortalama, açıklık; grafiği verilen özeti sağlayacak biçimde tamamlama.
- B2 | z 1,1,2,2 | Histogram okuma: grup sayımı, toplam, belli sınırdan az/çok olanların oranı; hangi bilgi histogramdan OKUNAMAZ.
- B3 | z 1,2,2 | Veriden histogram: sınır değerinin hangi gruba gireceği, bilinmeyen sıklık, tabloyla uyuşan histogram.
- B4 | z 1,2,3 | Histogramdan ortancanın hangi grupta olduğu; ortalamanın ya da açıklığın alabileceği değerler için sınır.
- B5 | z 1,2,2,3 | Aritmetik ortalama: eksik veri, bir veri eklenince/çıkınca, farklı büyüklükte iki grubun birleşik ortalaması.
- B6 | z 1,2,2,3 | Ortancayı ve tepe değeri değiştiren/değiştirmeyen değişiklik; ortancası belli olan verideki bilinmeyen; iki şartı birden sağlayan veri.
- B7 | z 1,2,2 | Hangi özet uygun: bir uçta çok büyük değer varken ortalama ile ortanca; ortalama neden kimsenin değeri olmayabilir; tepe değerin işe yaradığı karar.
- B8 | z 1,2,3 | Her değere aynı sayının eklenmesi ya da aynı sayıyla çarpılması (birim çevirme) ortalama, ortanca, açıklığı nasıl değiştirir; yanlış girilmiş bir verinin düzeltilmesi.
## C: Çeyrekler ve kutu grafiği (16 soru)
- C1 | z 1,1,2 | Veriden (en çok 12 değer) alt/üst çeyrek ve çeyrekler açıklığı; nokta grafiğinden çeyrek.
- C2 | z 1,1,2 | Kutu grafiği okuma: açıklık, çeyrekler açıklığı, bir değerin üstünde/altında kalanların yaklaşık oranı.
- C3 | z 1,2,2 | Veriye ait kutu grafiğini kurma ya da seçme: şıklarda beş sayı; şekildeki kutunun hangi veriye ait olabileceği.
- C4 | z 2,2,3 | Kutu grafiğinden kesin söylenebilen ve söylenemeyen; bölümün uzunluğu ile içindeki veri sayısı farkı.
- C5 | z 2,2,3,3 | Bir verinin değişmesi/eklenmesiyle beş sayının hangisi değişir; bilinmeyen verileri çeyreklerden bulma; aynı veri için histogram ile kutu grafiğini eşleştirme.
'''),
'B':(['9.5.1','9.5.2','harman'],r'''# Tip listesi B: 9. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 36'sında şekil olsun.
'''+G+ORT+IST+r'''
Algoritma sorularında: adımlar "kod" ya da "akis" şeklinde olsun, kökte yinelenmesin; dil "n sayısını al", "T ← 0", "n > 0 olduğu sürece tekrarla:", "Eğer ... ise ...", "değilse ...", "T değerini yaz"; programlama sözcüğü (print, while, mod, %, ==, dizi) YOK; kökte "(← : sağdaki değer soldakine yazılır.)" açıklaması; algoritma sonlansın, elle yürütme en çok 7 tur; giriş kümesi açık olsun. Akış şemasında her karardan "Evet" ve "Hayır" çıksın.
## 9.6.1 Standart sapma (12 soru) | `konu` "9.6.1", `kazanim` "9.6.1-4"
Hatalar: ortalaması büyük olanın standart sapmasını büyük sanma; açıklıkları eşit olanların standart sapmalarını eşit sanma; her veriye sayı eklenince artar sanma; 0 standart sapmayı "ortalama 0" sanma; küçük standart sapmayı "daha iyi sonuç" sanma.
- S1 | z 1,1,2 | Anlam: standart sapması 0 olan veri; ortalamadan uzaklık; değer hazır verilince ne söylenir.
- S2 | z 1,2,2,3 | Grafikten karşılaştırma ("noktalar", "histogram", tablo): ortalaması aynı olan verilerden hangisinin standart sapması daha büyük/küçük; açıklık aynı ama yayılma farklı. Fark gözle açık olsun, kodla da denetle.
- S3 | z 1,2 | Her değere aynı sayının eklenmesi, bir verinin ortalamaya yaklaştırılması ya da uzaklaştırılması.
- S4 | z 2,2,3 | Ortalama ve standart sapma birlikte verilen seçenekler arasında ölçüte göre karar (makine, sporcu, ulaşım); "ortalama ± bir standart sapma" aralığını verilen tanımla kullanma.
## 9.6.1 Karşılaştırma ve karar (10 soru) | `konu` "9.6.1", `kazanim` "9.6.1-5"
- D1 | z 1,2,2 | İki/üç kutu grafiğinin karşılaştırılması ("kutu"): ortanca, orta yarının yayılması, kesin doğru cümle.
- D2 | z 1,2,3 | İki nokta grafiği ya da iki histogramın karşılaştırılması; farklı sayıda verisi olan gruplarda oranla karşılaştırma.
- D3 | z 1,2 | Araştırma sorusuna uygun grafik ve özet seçimi.
- D4 | z 2,3 | Veriye dayalı karar: verilen özet ölçülerden hangi sonuç çıkar, hangisi verinin ötesine geçer.
## 9.5.1 Algoritma, ikinci tur (8 soru) | `konu` "9.5.1"
- K1 | z 1,2,2 | "kod" yürütme ya da boş satır tamamlama; yeni düşünceler (rakamları işleyen, iki sayacı birlikte değiştiren, hedefe ulaşınca duran).
- K2 | z 1,2,3 | "akis": çok çıkışlı şema, hangi girişler aynı çıktıyı verir, ücret/tarife kuralını şemaya çevirme.
- K3 | z 2,3 | "cizge" (en kısa yol, bütün yolları kodla denetle, tek olsun) ya da ikili sistem/şifreleme.
## 9.5.2 Mantık bağlaçları, ikinci tur (8 soru) | `konu` "9.5.2", `kazanim` "9.5.3"
"veya": en az biri; "ya da": yalnız biri (kökte hatırlat). YOK: doğruluk tablosu, mantık sembolleri, önerme harfleri, De Morgan, "ancak ve ancak".
- M1 | z 1,1,2,2 | Bağlaçlı koşulu olan algoritma ya da kural: koşulu sağlayanlar, kuralı bozan durum, aynı anlama gelen koşul.
- M2 | z 1,2,2,3 | "Her/bazı" cümleleri: karşıt örnek, kısa ispatta eksik ya da ilk hatalı adım, cümlelerin doğruluğu.
## HARMAN: 18 soru
Her biri konulardan EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `tip` "H1" ... "H18"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2; `zorluk` ile karıştırma). GEÇERLİ kimlikler: 9.1.1, 9.1.2, 9.1.3, 9.1.4, 9.2.1, 9.2.2, 9.2.3, 9.3.1, 9.4.1, 9.4.2, 9.4.3, 9.4.4, 9.4.5, 9.5.1, 9.5.2, 9.6.1.
- İstatistik + eski konu (10 soru, H1-H10) | z 1,1,2,2,2,2,2,2,3,3 | `konu` hepsinde "9.6.1"; `kazanim`: çeyrek ya da kutu grafiği varsa "9.6.1-3" (3 soru), yoksa "9.6.1-2" (7 soru); standart sapma GEÇMEZ. İkinci konular çeşitli olsun: 9.2.3 (ortalaması bilinen veride denklem/eşitsizlik), 9.1.2 (ortancanın alabileceği değerler aralığı), 9.2.2 (mutlak değer), 9.1.1 (köklü/üslü verinin sıralanması), 9.5.1 (ortanca, açıklık ya da ortalama bulan algoritma, 2 soru), 9.5.2 ("her/bazı"), 9.2.1 (birim çeviren doğrusal fonksiyon), 9.1.4, 9.3.1.
- Eski konular (8 soru, H11-H18; 9.6.1 KULLANILMAZ, `kazanim` YAZMA) | z 1,1,1,2,2,2,3,3 | Asıl konu: 9.4.4 (2), 9.4.3 (1), 9.4.5 (1), 9.2.1 (1), 9.2.2 (1), 9.1.1 (1), 9.3.1 (1).
Konu bilgisi: 9.1.1 üslü-köklü, eşlenik; 9.1.2 aralık ve küme işlemleri; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme; 9.4.2 eşlik/benzerlik koşulları; 9.4.3 paralelle benzer üçgen; 9.4.4 Tales, Öklid, Pisagor. Alan oranı, açıortay/kenarortay teoremi, bileşke/ters fonksiyon, küp özdeşliği, sonsuz iç içe kök, "a*b" işlem tanımı YOK.
Geometri şekillerinde uzunluğu kökte adıyla ver ($|AB|=10$ cm); açılar "aci", dik açı "dik" ile; şekil ölçülerle orantılı, üçgen gerçekten kurulabilir olsun.
'''),
}

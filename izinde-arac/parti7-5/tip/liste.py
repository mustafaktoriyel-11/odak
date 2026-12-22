SEC=('7-0397','7-0405','8-0134')
ORT='''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun. Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın. Uzunluk ölçüsünü şekle değil köke yaz (|AB|=10 cm).
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. Alakasız hikâye olmasın.
- Kök tek başına okunduğunda belirsiz kalmasın. Günlük hayat durumunda orantılılığın dayanağını söyle ("hep aynı hızla", "her kilogramı aynı ücret").
- ZATEN VAR listesindeki soruların durumunu ve düşünme yolunu tekrarlama.
'''
L={
'A':(['7.6.3','7.9.1','7.9.2','7.9.3','harman'],'''# Tip listesi A: 7. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 34'ünde şekil, grafik ya da tablo olsun.
SINIR (hepsi): denklem kurma-çözme, harfli ifadeyle işlem (3x + 2x gibi), üslü sayı, koordinat ikilisi (x, y), Pisagor, benzerlik, eşlik kuralları, daire alanı, yamuk alanı YOK. Bilinmeyen birim oranla, çarpanla (kaç katı), eş parçayla, tabloyla ya da işlemi tersine çevirerek bulunur; çözümde de öyle.
'''+ORT+'''
## 7.6.3 Doğru orantı problemleri (ikinci tur)
İçerik: doğru orantılı iki niceliği belirleme, tablo ve grafiğe dönüştürme, temsilin bağlamdaki anlamı, birden çok strateji. "Ters orantı", bileşik orantı YOK; yüzde yalnız "100'de kaç" anlamıyla ve kolay sayılarla. Hatalar: farkı koruyup toplamsal ilerleme; birim oranı ters bölme; birimleri çevirmeme; istenen ek miktar yerine toplamı verme.
- D1 | z 1,1,2 | Birim oranla ya da çarpanla problem; tam katı olmayan değer; yeni bağlam.
- D2 | z 1,2,2 | Tablo: eksik iki değer, iki tablonun aynı ilişkiyi anlatıp anlatmadığı.
- D3 | z 1,2,3 | Grafik ("koor", pozitif bölge, "xad","yad"): okunan bir noktadan başka değere geçme, iki grafikte aynı değere ulaşma farkı.
- D4 | z 2,2 | Ölçekli çizim/maket ya da birim dönüşümü gerektiren durum.
- D6 | z 2,3,3 | Çok adımlı: iki ilişki art arda, kalan/ek miktar, kısıtlı malzemeyle en çok kaç; plan değişince ne olur.
## 7.9.1 Bir olayın ve tümleyeninin olasılığı (ikinci tur)
SINIR (7.9.* hepsi): TEK deney, TEK seçim. İki zar, iki para, art arda çekme, geri koyma, Venn, küme gösterimi, P(A) gösterimi, birleşim/kesişim formülü, deneysel olasılık/göreli sıklık YOK. "Hileli" araç YOK; topların renkleri dışında özdeş, seçimin rastgele olduğunu kökte söyle. Değer kesir, ondalık ya da yüzde. Hatalar: olumluyu olumsuza oranlama; tümleyeni "karşıt uç" sanma; 1'i asal sayma; sınır değeri unutma.
- E1 | z 1,2 | Tek deneyde olasılık; doğru çıktı sayma (yeni durum: takvim yaprağı, sözcüğün harfleri, tablo).
- E2 | z 1,2 | Tümleyeni sözle belirleme ve olasılığını bulma.
- E3 | z 2,3 | Olasılıktan sayıya dönme; iki olasılık birlikte verilince üçüncü grubun sayısı.
- E4 | z 2,3 | Ekleme/çıkarma sonrası olasılığın değişmesi; iddia değerlendirme.
## 7.9.2 Eşit olasılıklı olaylar (ikinci tur)
Hatalar: "iki seçenek var, öyleyse yarı yarıya"; renk sayısı kadar eşit pay verme; eşit olasılıklı olayların aynı çıktılardan oluştuğunu sanma.
- F1 | z 1,2 | Hangi olay çifti eşit olasılıklıdır.
- F2 | z 1,2 | Eşit olasılıklı olması için ne değişmeli.
- F3 | z 2,2,3 | Adil oyun ve iddia değerlendirme; farklı büyüklükte dilimli çark ("daire").
## 7.9.3 Ayrık ve ayrık olmayan olaylar (ikinci tur)
Hatalar: ayrıklığı eşit olasılıkla karıştırma; ayrık her çifti tümleyen sanma; 2'nin hem çift hem asal olduğunu unutma.
- G1 | z 1,1 | Verilen olay çiftlerinden ayrık olanı/olmayanı bulma.
- G2 | z 2,2 | Ortak çıktılar; ayrık olması için hangi çıktı çıkarılmalı ya da koşul nasıl değişmeli.
- G3 | z 2,2,3 | Ayrık/tümleyen/eşit olasılıklı kavramlarını birlikte ayırma; koşulları sağlayan olayı seçme.
## Harman: 20 soru | z 1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,3,3,3,3 |
Her soru işlenmiş EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H1" ... "H20"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi. EN AZ 14'ünde ASIL konu GEOMETRİ olsun: 7.2.1 eş küp yapıları/görünümler; 7.2.2 prizma yüzey alanı; 7.2.3 eş küple hacim; 7.2.4 hacim; 7.2.5 hacim-sıvı ölçüleri; 7.2.6 alan-hacim problemleri; 7.4.1 yansıma; 7.4.2 orta dikme/açıortay; 7.5.1 kenarortay, açıortay, yükseklik; 7.5.2 kenarortay inşası. Öbür konu: 7.6.1 oran; 7.6.2 orantılı durum; 7.6.3 doğru orantı; 7.9.1-7.9.3 olasılık; 7.3.1 ortalama, ortanca, grafik; 7.1.3, 7.1.4 rasyonel sayılar. Kalan 6'sı aynı listeden cebirsiz sayı/veri/olasılık birleşimi. Her asıl konu en çok 2 kez. Üçgende ağırlık merkezi 2:1 ve açıortay teoremi YOK. Fikirler: boyanmış küpün küçük küplerinden biri seçilince olasılık; sabit hızla dolan prizma kapta su yüksekliği-süre; maket ile gerçek arasında yüzey alanı; veri kümesinden rastgele seçilen değerin ortalamadan büyük olması; sütun grafiğinden seçilen öğrenci; açıları orana göre verilen üçgende yükseklik.
'''),
'B':(['7.7.1'],'''# Tip listesi B: 7. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 26'sında şekil, grafik ya da tablo olsun.
SINIR (hepsi): DENKLEM KURMA ve ÇÖZME, eşitsizlik YOK (bu konular daha sonra işlenir): kökte "= 17 ise x kaçtır" gibi bir koşul olmasın, çözüm de denkleme dayanmasın; harfe değer verip sonucu hesaplamak serbest. Üslü harf ($x^2$), iki harfli ifadenin çarpımı ($x(x+2)$, $ab$), özdeşlik, çarpanlara ayırma, harfle bölme YOK. Çarpma ve bölme yalnız bir rasyonel sayıyladır. En çok iki farklı harf. Daire/çember, yamuk alanı, Pisagor, koordinat ikilisi, genel terim/örüntü kuralı YOK. Alan sorusunda kenarlardan biri SAYI olsun (ör. $4$ ve $2x+3$).
'''+ORT+r'''- Harfin neyi gösterdiğini kökte açıkça yaz ("$x$ TL", "$n$ sayfa"); uzunluklar pozitif, çıkarılan miktar mümkün olsun.
- Doğru şık en sade biçimde yazılsın ve başka HİÇBİR şık ona denk olmasın (denkliği Python'da birkaç değerle denetle). Kökte "aşağıdakilerden hangisidir" ile ifade iste; "eşittir" yerine "denktir" ayrımına dikkat et.
- 40 sorunun yalnız işlem isteyenleri en çok 10 olsun; gerisi yorum, model, hata bulma ya da gerçek durum istesin.

## 7.7.1 Cebirsel ifadelerle toplama, çıkarma ve bir rasyonel sayıyla çarpma
İçerik: terim, katsayı, sabit terim, benzer terim; benzer terimleri toplama/çıkarma; değişme, birleşme, dağılma özelliği; bir rasyonel sayıyla çarpma (önce tam sayı, sonra kesir ve ondalık); işlemle sonucun denkliği, denkliği değer vererek sınama; ortak katsayıya toplama ($3x+5x=(3+5)x$). Hatalar: benzer olmayan terimleri toplama ($3x+4=7x$); çıkarmada parantezin yalnız ilk teriminin işaretini değiştirme; dağılmada sayıyı yalnız ilk terimle çarpma; eksiyle çarpımda işaret; $x$'in katsayısını $0$ sanma; terimin işaretini katsayıya katmama; tek değerle denk çıkan ifadeleri her zaman denk sanma.
- C1 | z 1,1,1,2 | Terim, katsayı, sabit terim, benzer terim tanıma; işaretli ve kesirli katsayı.
- C2 | z 1,1,2,2,3 | Toplama ve çıkarma; parantez önünde eksi; hangi özelliğin kullanıldığı.
- C3 | z 1,1,2,2,3 | Bir tam sayıyla, kesirle, ondalıkla çarpma; dağılma özelliği.
- C4 | z 1,2,2,3 | Denklik: hangi ifade denktir/denk DEĞİLDİR; tek bir değerle sınamanın yetip yetmediği.
- C5 | z 1,1,2,2,3 | Model: çevre, bir kenarı sayı olan dikdörtgenin alanı ("alan" ya da "geo"), eş parçalı şerit, birleşik şekil, kesilip çıkarılan parça.
- C6 | z 1,2,2,3 | Gerçek yaşam: ücret, kalan miktar, indirim, iki kişinin toplamı/farkı, birden çok gün; ifadeyi sadeleştirip ne anlattığını yorumlama.
- C7 | z 1,2,2 | Öğrencinin adım adım çözümünde YANLIŞ adımı bulma (hatalı adım tek ve kesin olsun) ya da işlemin adımlarındaki özellikleri eşleme.
- C8 | z 2,2,3 | Sayı piramidi, toplam tablosu, işlem şeması (tablo): kutulara cebirsel ifade yerleştirme.
- C9 | z 2,2,3 | Eksik terim ya da katsayı: hangi ifade eklenirse/çıkarılırsa sonuç elde edilir (işlemi tersine çevirerek, denklem çözmeden).
- C10 | z 2,2,2,3 | Sadeleştirip harfe verilen değer için hesaplama (negatif, kesirli değer); iki ifadenin farkının harfe bağlı olmadığını görme.
## Harman: 16 soru | z 1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3 |
Her soru cebirsel ifadelerle işlemi (7.7.1) daha önce işlenmiş EN AZ BİR konuyla tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H21" ... "H36"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (içinde "7.7.1" her zaman var). EN AZ 11'inde ASIL konu GEOMETRİ olsun: 7.2.2 prizma ayrıt uzunlukları toplamı/yüzey alanı (iki ayrıt sayı, biri harfli); 7.2.4 hacim (iki ayrıt sayı); 7.2.5 hacim-sıvı ölçüleri; 7.4.1 yansıma (görüntünün kenarı, çevre, karşılıklı noktalar arası uzaklık); 7.4.2 orta dikme (eşit uzaklık), açıortay (açılar harfli); 7.5.1 kenarortay/yükseklik/açıortay ile çevre, alan, açı; 7.5.2 kenarortay inşası. Kalan 5'i: 7.1.4 rasyonel sayı problemi, 7.3.1 ortalama (değerler harfli), 7.6.1 oran (eş parça $2k$, $3k$), 7.6.2/7.6.3 doğru orantı ya da açılış ücretli tarife (olasılık kullanma). Her asıl konu en çok 2 kez. Yine denklem YOK: sonuç bir cebirsel ifade ya da verilen değer için sayıdır.
'''),
}

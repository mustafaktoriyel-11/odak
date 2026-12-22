SEC=('7-0397','7-0405','8-0134')
ORT='''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun. Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın. Uzunluk ölçüsünü şekle değil köke yaz (|AB|=10 cm).
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. Alakasız hikâye olmasın.
- Kök tek başına okunduğunda belirsiz kalmasın. Günlük hayat durumunda orantılılığın dayanağını söyle ("hep aynı hızla", "her kilogramı aynı ücret").
- ZATEN VAR listesindeki soruların durumunu ve düşünme yolunu tekrarlama.
'''
L={
'A':(['7.4.1','7.4.2','7.5.1','7.5.2','7.6.1','7.6.2','harman'],'''# Tip listesi A: 7. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 34'ünde şekil, grafik ya da tablo olsun.
SINIR (hepsi): denklem kurma-çözme, harfli ifadeyle işlem, üslü sayı, koordinat ikilisi (x, y), Pisagor, benzerlik, eşlik kuralları, ağırlık merkezinin 2:1 bölmesi, açıortay teoremi, olasılık YOK. "İçler dışlar çarpımı", ters orantı, doğru orantı problemi (7.6.3) ve ölçek YOK; bilinmeyen eş parçayla, birim değerle ya da işlemi tersine çevirerek bulunur. Üçgenin iç açıları, ikizkenar/eşkenar üçgen, yöndeş/iç ters açı, üçgenin alanı BİLİNİR.
'''+ORT+'''
## 7.4.1 Yansıma dönüşümü (ikinci tur)
SINIR: yansıma doğrusu yatay, dikey ya da kareli zeminde 45 derece eğik; öteleme, dönme YOK.
- T1 | z 2,3 | Kareli zeminde yansıma doğrusu verilmeden, bir köşe ile görüntüsünden doğruyu bulup BAŞKA köşenin görüntüsünü belirleme; doğru üstünde kalan nokta.
- T2 | z 1,2 | Şekil ile görüntüsü arasında korunan/değişen özellikler; doğruya uzaklıklardan karşılıklı noktalar arası uzunluk.
## 7.4.2 Orta dikme ve açıortay inşası (ikinci tur)
- O1 | z 1,2 | İnşanın neden işe yaradığı (eşit yarıçap -> uçlara eşit uzaklık); açıortay üzerindeki noktanın kollara uzaklığı.
- O2 | z 2,3 | İki koşulu birlikte sağlayan yer (iki noktaya eşit uzakta ve verilen doğru üzerinde gibi); açıortayla açı bulma, yeni kurgu.
## 7.5.1 Üçgende kenarortay, açıortay, yükseklik (ikinci tur)
Hatalar: yüksekliği hep içeride sanma; kenarortayı açıortay sanma; alanda eğik kenarı yükseklik alma.
- Y1 | z 1,1,2 | Tanıma ve özellik eşleme: verilen uzunluk/açı bilgilerinden hangi doğru parçasının hangi eleman olduğu (şekil ya da tablo).
- Y2 | z 1,2,2 | Açı hesabı: açıortay ile yükseklik ya da iki açıortay, ZATEN VAR'dakilerden farklı bilinmeyen (ör. verilen kesişim açısından üçgenin açısına dönme).
- Y3 | z 2,2,3 | Alan ve çevre: kenarortayın eş alanlı parçaları, aynı alanı iki tabanla yazma, yeni kurgu.
## 7.5.2 Kenarortay inşası (ikinci tur)
- K1 | z 1,2,3 | Orta dikmeden kenarortaya geçiş: yapılan inşadan ne çıkar/çıkmaz; iki öğrencinin inşasını karşılaştırma; inşa sonucundan uzunluk/alan.
## 7.6.1 Oran ilişkileri (ikinci tur)
İçerik: toplamsal ve çarpımsal karşılaştırma; birimli/birimsiz oran; denk oran; birim oran; oran tablosu, çubuk diyagramı, çift sayı doğrusu. Hatalar: farkı oran sanma; sırayı ters yazma; parça-parça oranını parça-bütün sanma; iki terime aynı sayıyı ekleyince oran korunur sanma; birim oranı ters bölme.
- Q1 | z 1,1,1 | Toplamsal/çarpımsal ayrımı bir tablo ya da cümle üzerinde; oranı doğru sırayla yazma; sade oran.
- Q2 | z 1,2,2 | Birim dönüştürerek oranlama; birimsiz/birimli ayrımını kullanma.
- Q3 | z 1,2,2 | Birim oranla karşılaştırma (yakıt, yazma hızı, su akışı, kütle-hacim); iki yönlü birim oran (1 TL'ye kaç g / 1 g kaç TL).
- Q4 | z 2,2,3 | Parça-parça ve parça-bütün oranı arasında geçiş; fark ya da toplamdan miktar; üç parçalı bölüştürme.
- Q5 | z 2,3 | Değişen oran: bir terim artınca/azalınca; iki karışımı birleştirince oran; iddia değerlendirme.
## 7.6.2 Orantılı durumları yorumlama (ikinci tur)
Hatalar: birlikte artan her iki niceliği orantılı sanma; sabit farkı orantı sanma; başlangıç değerini göz ardı etme; doğrusal her grafiği orantılı sanma. "Ters orantı" adı geçmez.
- P1 | z 1,1,2 | Tablo: orantılı olan/olmayan; oranı sabit tutacak eksik değer (tablo).
- P2 | z 1,2,2 | Gerçek durumlar: hangi bilgi eklenirse ya da değişirse durum orantılı olur; öğrenci yorumu değerlendirme.
- P3 | z 2,2,3 | Grafik ("koor", yalnız pozitif bölge, "xad","yad" ile): başlangıç noktasından geçme, bir noktanın bağlamdaki anlamı, iki doğrunun karşılaştırılması.
- P4 | z 3 | Birden çok bilgi (tablo + cümle) birleştirerek orantılılığa karar verme.
## Harman: 12 soru | z 1,1,1,1,2,2,2,2,2,2,3,3 |
Her soru işlenmiş EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H1" ... "H12"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi. EN AZ 8'inde 7.6.1 ya da 7.6.2 (oran) bulunsun, öbür konu 1. dönemden: 7.1.1 mutlak değer/sayı doğrusu; 7.1.2 devirli ondalık; 7.1.3 sıralama; 7.1.4 rasyonel sayılarla problemler; 7.2.2 prizma yüzey alanı; 7.2.4 hacim; 7.2.5 hacim-sıvı ölçüleri; 7.3.1 ortalama, ortanca, grafik; 7.4.2 orta dikme/açıortay; 7.5.1 yardımcı elemanlar. Her asıl konu en çok 2 kez. Fikirler: küp ayrıtları oranı ile hacim oranının farklılığı; iki kabın su hacimleri oranı; grafikten oran; açıların orana göre paylaşımı ile açıortay.
'''),
'B':(['7.6.2','7.6.3','7.9.1','7.9.2','7.9.3'],'''# Tip listesi B: 7. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 32'sinde şekil, grafik ya da tablo olsun.
SINIR (hepsi): denklem kurma-çözme, harfli ifadeyle işlem, üslü sayı, koordinat ikilisi (x, y) YOK; bilinmeyen birim oranla, çarpanla (kaç katı), tabloyla ya da işlemi tersine çevirerek bulunur; çözümde de öyle.
'''+ORT+'''
## 7.6.3 Doğru orantı problemleri
İçerik: doğru orantılı iki niceliği belirleme, tablo ve grafiğe dönüştürme, temsilin bağlamdaki anlamı, birden çok strateji (birim oran, çarpan, toplayarak ilerleme), çözümü başka yolla doğrulama, stratejiyi genelleme. "Ters orantı", bileşik orantı YOK; yüzde yalnız "100'de kaç" anlamıyla ve kolay sayılarla. Hatalar: farkı koruyup toplamsal ilerleme; birim oranı ters bölme; birimleri çevirmeme; açılış ücretini yok sayma; istenen ek miktar yerine toplamı verme; tabloda satır atlayınca toplamsal artırma.
- D1 | z 1,1,1,2 | Birim oranla ya da çarpanla tek adımlı problem; tam katı olmayan değer (ör. 6 için verilen, 15 için istenen).
- D2 | z 1,2,2,2 | Tabloyu tamamlama ya da tabloda hatalı değeri bulma; ▲ ve ■ gibi iki bilinmeyen.
- D3 | z 1,2,2,3 | Grafik ("koor", pozitif bölge, "xad","yad"): başka değeri bulma, iki grafiğin karşılaştırılması, bağlamdaki anlam.
- D4 | z 2,2,3 | Ölçekli çizim, harita, maket; tarif büyütme; birim dönüşümü gerektiren durum.
- D5 | z 1,2,3 | Strateji değerlendirme: öğrencinin çözümü doğru mu, hata hangi adımda; hangi işlem AYNI sonucu verir.
- D6 | z 2,2,3,3 | Çok adımlı: iki doğru orantılı ilişki art arda (malzeme -> ürün -> ücret); kalan/ek miktar; kısıtlı malzemeyle en çok kaç.
## 7.9.1 Bir olayın ve tümleyeninin olasılığı
İçerik: örnek uzay, olasılık = olaya ait çıktı sayısı / tüm çıktı sayısı, olay ile tümleyeninin olasılıkları toplamı 1; değer kesir, ondalık ya da yüzde; tümleyenin sözle doğru ifade edilmesi. SINIR (7.9.* hepsi): TEK deney, TEK seçim. İki zar, iki para, art arda çekme, geri koyma, Venn, küme gösterimi, P(A) gösterimi, birleşim/kesişim formülü, deneysel olasılık/göreli sıklık YOK. "Hileli" araç YOK; topların özdeş, seçimin rastgele olduğunu kökte söyle. Hatalar: olumluyu olumsuza oranlama (3/5 yerine 3/2); tümleyeni "karşıt uç" sanma ("en büyük"ün tümleyeni "en küçük"); 1'i asal sayma; sınır değeri unutma.
- E1 | z 1,1,1,2 | Tek deneyde olasılık: sayı küpü, numaralı kart, torba, çark; doğru çıktı sayma.
- E2 | z 1,2,2 | Tümleyeni sözle belirleme ("en az", "en çok", "küçük değil") ve olasılığını bulma.
- E3 | z 1,2,2,3 | Olasılıktan sayıya dönme: olasılık ve bir renk sayısı verilince toplam/öbür renkler; olasılığın yüzde ya da ondalık verilmesi.
- E4 | z 2,3,3 | Torbaya ekleme/çıkarma sonrası olasılığın istenen değere gelmesi; iddia değerlendirme; tablodan (sınıf listesi) seçme.
## 7.9.2 Eşit olasılıklı olaylar
İçerik: aynı deneye ait iki olayın olasılıklarını hesaplayıp eşit olup olmadığına karar verme; ölçüt çıktı sayısının eşitliği. Hatalar: "iki seçenek var, öyleyse yarı yarıya" yanılgısı; renk sayısı kadar eşit pay verme; olayların aynı çıktılardan oluşması gerektiğini sanma.
- F1 | z 1,1,2 | Hangi olay çifti eşit olasılıklıdır (sayı küpü, kartlar, çark).
- F2 | z 1,2,2 | Eşit olasılıklı olması için ne değişmeli (top ekleme/çıkarma, çarkta dilim boyama).
- F3 | z 2,2,3,3 | Adil oyun ve iddia değerlendirme: iki oyuncunun kazanma koşulları, "iki sonuç var" yanılgısı, farklı büyüklükte dilimli çark ("daire").
## 7.9.3 Ayrık ve ayrık olmayan olaylar
İçerik: ortak çıktısı olmayan olaylar ayrıktır; en az bir ortak çıktı varsa ayrık değildir; olay ile tümleyeni ayrıktır ama her ayrık çift tümleyen değildir. Hatalar: ayrık olmayı eşit olasılıklı olmakla karıştırma; ayrık her çifti tümleyen sanma; 2'nin hem çift hem asal olduğunu unutma; ortak çıktıyı iki kez sayma.
- G1 | z 1,1,2 | Verilen olay çiftlerinden ayrık olanı/olmayanı bulma (sayı küpü, 1-12 numaralı kart ya da çark, harfli kart).
- G2 | z 1,2,2 | Ortak çıktıları bulma; "ayrık olması için hangi kart çıkarılmalı"; ortak çıktı sayısı.
- G3 | z 2,2,3,3 | Ayrık/tümleyen/eşit olasılıklı kavramlarını birlikte ayırma; tablo ile sınıflandırma; iki koşulu sağlayan olayı seçme.
'''),
}

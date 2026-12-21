ORT='''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun (koordinatları verilen uzunluk/açıdan hesapla). Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın.
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. İçinde alakasız hikâye olmasın.
- Kök tek başına okunduğunda belirsiz kalmasın: "doğru parçası", "uzunluk", "kapalı/açık", "iç/dış" açıkça yazılsın.
'''
L={
'A':(['7.4.1','7.4.2','7.5.1','7.5.2'],'''# Tip listesi A: 7. sınıf geometri, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 38'inde şekil olsun ("geo" ya da "kareli").
SINIR (hepsi): Pisagor, benzerlik, eşlik kuralları (KAK, AKA), oran-orantı, denklem kurma-çözme, koordinat ikilisi (x, y), çember açıları, ağırlık merkezinin 2:1 bölmesi, açıortay teoremi YOK. Üçgenin iç açıları toplamı 180 derece, ikizkenar ve eşkenar üçgenin özellikleri, yöndeş/iç ters açılar, üçgenin alanı (taban x yükseklik / 2) BİLİNİR.
Şekilde açı yazmak için "yazi", açı yayı için "yay", dik açı için "dik" kullan.
'''+ORT+'''
## 7.4.1 Yansıma dönüşümü
SINIR: yansıma doğrusu yatay, dikey ya da kareli zeminde 45 derece eğik; öteleme, dönme YOK. Hatalar: doğruya uzaklığı korumama; kaydırılmışı yansıma sanma; eğik doğruda yatay sayma; görüntü ile kendisi arasındaki uzaklığı doğruya uzaklık sanma.
- T1 | z 1,1,2 | Kareli zeminde çokgenin ya da noktanın görüntüsü: hangi köşe nereye gelir, eğik doğruda sayma; doğru üzerindeki nokta yerinde kalır.
- T2 | z 1,2,2,3 | Şekil ile görüntüsü birlikte düşünülünce oluşan şeklin çevresi/alanı (ör. bir kenarı doğru üzerinde olan üçgenin yansımasıyla birleşimi); korunanlar.
- T3 | z 2,2,3 | Verilen iki eş şeklin bir doğruya göre simetrik olup olmadığına karar verme; simetri doğrusunu iki nokta çiftinden belirleme.
- T4 | z 1,2,2,3 | Simetrik şekli tamamlama: harf/levha/karo deseni; en az kaç kare boyanırsa şekil verilen doğruya göre simetrik olur ("kareli" ile, boyalı kare = 1x1 çokgen); kağıt katlayıp kesince açılmış hâli.
## 7.4.2 Orta dikme ve açıortay inşası
SINIR: pergel-cetvel inşası ve simetri özelliği; üçgende kenarortay/yükseklik adı geçmez. Hatalar: pergeli yarıdan az açma; açıklığı iki yayda değiştirme; açıortayı ışın uzunluğuyla belirleme; orta noktadan geçen her doğruyu orta dikme sanma.
- O1 | z 1,1,2 | İnşa adımlarının sırası, gerekçesi ya da eksik adımı (şekilde yaylar).
- O2 | z 1,2,2,2 | Orta dikme üzerindeki noktanın uçlara uzaklığı; dörtgen/üçgen çevresi, iki noktaya eşit uzaklıkta yer seçme (iki köye eşit uzakta durak gibi).
- O3 | z 2,2,3 | Açıortayla açı bulma: komşu, bütünler, tümler açıların açıortayları; art arda açıortay çizerek elde edilebilen açılar.
- O4 | z 1,3 | Orta dikme ve açıortay birlikte; inşayla hangi ölçülerin elde edileceği (90 -> 45 -> 22,5; 60 dereceden 30 gibi).
## 7.5.1 Üçgende kenarortay, açıortay, yükseklik
Hatalar: yüksekliği hep üçgenin içinde sanma; kenarortayı açıortay sanma; açıortayın karşı kenarı ortaladığını sanma; yüksekliği karşı kenara değil başka kenara çizme; alanda eğik kenarı yükseklik alma.
- Y1 | z 1,1,1 | Tanıma: şekilde/kareli zeminde verilen doğru parçasının hangi yardımcı eleman olduğu; hangi köşeye/kenara ait.
- Y2 | z 1,2,2 | Yüksekliğin yeri: dar, dik, geniş açılı üçgende içeride, kenar üzerinde, dışarıda; üç yüksekliğin durumu.
- Y3 | z 2,2,2,3 | Açı hesabı: yükseklik ile açıortayın arasındaki açı, iki açıortayın kesişimindeki açı, dış bölgede yükseklik.
- Y4 | z 1,2,2,3 | Kenarortayın karşı kenarı iki eş parçaya ayırması: çevre farkı, eş alanlı parçalar (taban ve yükseklik aynı), kenarortayın kenarortayı.
- Y5 | z 2,2,3 | Aynı üçgenin alanını iki farklı yükseklikle yazıp bilinmeyen yüksekliği bulma; hangi kenara ait yükseklik en uzun.
- Y6 | z 1,2,3 | İkizkenar ve eşkenar üçgende tepeden inen üçünün çakışması; "ikisi çakışıyorsa..." çıkarımı; iddia değerlendirme.
## 7.5.2 Kenarortay inşası (orta dikme inşasından)
Hatalar: orta dikmenin kendisini kenarortay sanma; orta noktayı bulmadan köşeyi yay kesişimiyle birleştirme; yanlış kenarın orta dikmesi.
- K1 | z 1,1,2 | [AB]'nin ya da [BC]'nin orta dikmesi çizilmiş üçgende kenarortayı tamamlayacak adım; hangi köşeyle birleştirilir.
- K2 | z 1,2,2 | Verilen inşada hatalı adımı bulma; pergel açıklığı en az ne kadar olmalı (kenarın yarısından büyük), kaç inşa yeter.
- K3 | z 2,3 | Orta dikme ile kenarortayın aynı doğru olduğu durum ve gerekçesi (ikizkenar); hangi üçgende hangi kenar için.
- K4 | z 2,3 | İnşa edilen şekilde uzunluk/çevre/alan bulma (orta dikme üzerindeki noktanın uçlara eşit uzaklığı + kenarortay).
'''),
'B':(['7.3.2','7.6.1','7.6.2'],'''# Tip listesi B: 7. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 28'inde şekil, grafik ya da tablo olsun.
SINIR (hepsi): denklem kurma-çözme, harfli ifadeyle işlem, üslü sayı, koordinat ikilisi YOK; bilinmeyen, modelle, birim değerle ya da işlemi tersine çevirerek bulunur.
'''+ORT+'''
## 7.3.2 Başkalarının istatistiksel sonuç ve yorumlarını tartışma
SINIR: grafikte eksen sıfırdan başlamıyorsa ya da aralık eşit değilse bunu kökte SÖYLE (çizici ekseni sıfırdan başlatır). Oran-orantı dili yok; ortalama mutlak sapma bilinir. Hatalar: küçük/taraflı gruptan herkese genelleme; yüzdeyi kişi sayısı sanma; iki olayın birlikte artmasını sebep-sonuç sanma.
- I1 | z 1,2,2 | Bir haber başlığı/iddia ile veri tablosu ya da grafik uyuşuyor mu; hangi veri iddiayı çürütür.
- I2 | z 1,2 | Araştırmanın yanlılığı: kime, ne zaman, kaç kişiye sorulduğu; düzeltmek için ne değişmeli.
- I3 | z 2,3 | İki kişinin aynı veriden farklı ölçü (ortalama, ortanca, tepe değer) seçerek çıkardığı sonuçları karşılaştırma.
- I4 | z 2 | Farklı büyüklükte grupların yüzdelerini kişi sayısıyla karşılaştırma.
## Harman (1. dönem tekrarı): 26 soru | z 1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3 |
Her soru 1. dönemde işlenmiş EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın, yapay yan yana koyma olmasın. JSON'da `tip` "H1" ... "H26"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi. ORAN-ORANTI YOK (daha işlenmemiş olacak).
Asıl konu olarak kaç soru: 7.1.1 mutlak değer, sayı doğrusu (3); 7.1.2 sonlu/devirli ondalık (2); 7.1.3 sıralama (3); 7.1.4 rasyonel sayılarla işlem problemleri (4); 7.2.1 eş küp yapıları (2); 7.2.2 dikdörtgenler prizması yüzey alanı (2); 7.2.4 hacim (2); 7.2.5 hacim-sıvı ölçüleri (2); 7.2.6 yüzey alanı-hacim problemleri (2); 7.3.1 grafik, ortalama, ortanca, açıklık, ortalama mutlak sapma (4). Yardımcı konu olarak 7.4.1 yansıma ve 7.4.2 orta dikme/açıortay da kullanılabilir (ör. sayı doğrusunda bir noktaya göre simetrik nokta + rasyonel sayı).
Yazılmış harmanlara benzetme: ZATEN VAR'ın "harman" bölümüne bak.
## 7.6.1 Oran ilişkileri
İçerik: toplamsal (mutlak) ve çarpımsal (bağıl) karşılaştırma ayrımı; birimli ve birimsiz oran; denk oran; birim oran; oran tablosu, çubuk diyagramı, çift sayı doğrusu. "Orantı", içler-dışlar çarpımı ve ters orantı YOK. Hatalar: farkı oran sanma; oranın sırasını ters yazma; parça-parça oranını parça-bütün sanma; iki terime aynı sayıyı EKLEYİNCE oran korunur sanma; birim oranı ters bölme.
- Q1 | z 1,1 | Toplamsal mı çarpımsal mı karşılaştırma; oranı doğru sırayla yazma.
- Q2 | z 1,2,2 | Birimli/birimsiz oran; birim dönüştürüp oranlama.
- Q3 | z 1,2,2 | Birim oranla karşılaştırma (fiyat, hız, yoğunluk): hangisi daha hesaplı/koyu/hızlı.
- Q4 | z 2,2,3 | Denk oran: oran tablosunda eksik, çubuk modelinde parça-bütün; toplam ya da fark verilince miktarlar (eş parçayla).
- Q5 | z 2,3,3 | Oranı değiştirme: ekleyip çıkarınca oran nasıl değişir; iki oranı ortak nicelikten birleştirme; iddia değerlendirme.
## 7.6.2 Orantılı durumları yorumlama
İçerik: iki durumun orantılı olup olmadığını tablo, çift sayı doğrusu ve grafikten anlama; orantı kavramı. Ters orantı adı geçmez, "orantılı değildir" denir. Hatalar: birlikte artan her iki niceliği orantılı sanma; sabit farkı orantı sanma; başlangıç ücretini göz ardı etme; doğrusal her grafiği orantılı sanma (başlangıç noktasından geçmeli).
- P1 | z 1,1,2 | Tablodan orantılı/orantısız ayrımı (grafik "tablo").
- P2 | z 1,2 | Gerçek durum: açılış ücretli tarife, yaş, kare kenarı-çevresi-alanı, sabit hız.
- P3 | z 2,3 | Grafik ("koor", yalnız pozitif bölge, "xad","yad" ile): başlangıç noktasından geçme, bir noktanın anlamı.
- P4 | z 3 | Orantılı olması için bir değeri düzeltme ya da iki koşulu birlikte sağlama.
'''),
}

S='''SINIR (hepsi): kesirlerle ve ondalıklarla toplama, çıkarma, çarpma, bölme YOK (kökte de çözümde de); "geriye kalan" yalnız eş parça ya da yüzlük kart kare sayısıyla bulunur. İçler dışlar çarpımı, EKOK/EBOB, oran-orantı, devirli ondalık, yuvarlama, basamak adı (onda birler, yüzde birler), negatif sayı, %100'den büyük yüzde, indirim/KDV hesabı YOK.
Ondalık gösterim en çok 2 basamak. Ondalık/yüzdeye çevrilen kesrin paydası 2, 4, 5, 10, 20, 25, 50 ya da 100; yol: paydayı 10 ya da 100 yapan denk kesir. Doğal sayılarla dört işlem serbest. Harfli denklem yok (boş kutu olur).
Şekiller çizilen kesri doğrudan yazmasın; şekli bakınca cevap yazılı olarak görünmesin. En çok 3 soru "Kim yanlış yapmıştır / hangi öğrenci" kalıbında olsun. Aynı sayı çiftleri (3/4=0,75=%75, 2/5=0,4) iki sorudan çok kullanılmasın. Kesirlerle kurulan bağlamlar çeşitli olsun: pizza/pasta en çok 2.
'''
L={
'A':(['5.1.3'],'''# Tip listesi A: 5. sınıf, 56 soru, konu "5.1.3". "z" sütunundaki her sayı bir soru demektir. En az 26'sında şekil ("yuzluk", "serit", "pay", "dogru", "kareli", az sayıda "tablo") olsun.
'''+S+'''Bu dosyada KARŞILAŞTIRMA/SIRALAMA sorusu yazma ("hangisi büyük", "sırala"): o konu daha sonra işleniyor, başka yazar yazıyor. Aynı çokluğun iki gösterimi eşit mi sorusu olur.
## 5.1.3 Kesirlerin farklı gösterimleri (bileşik, tam sayılı, denk, ondalık, yüzde)
Hatalar: bütünü parça sayısının toplamı sanma (2 bütün x 4 parça = 8'de); tam sayılı kesirde tam kısmı payla çarpma; yalnız payı genişletme; 3/5'i 0,35 yazma; 7/100'ü 0,7 yazma; 0,4'ü %4 sanma; boyalı/boyasız parça oranını kesir sanma; sayı doğrusunda parça yerine çizgi sayma; eş olmayan parçaları sayma.
- A1 | z 1,1,1,2,2 | Birim kesir ve bütün; bileşik-tam sayılı kesir modelle ("pay", "serit").
- A2 | z 1,2,2,2,3 | Sayı doğrusunda bileşik/tam sayılı kesir ("dogru"); aralığın bölünüşünü kendisi bulur.
- A3 | z 1,2,2,3 | Eşit paylaştırma ya da ölçekle ölçme: kalan bütünün parçalanması, sonucu tam sayılı kesirle anlatma; kaç bardak/kepçe.
- A4 | z 1,1,1,2,2,2,3 | Denk kesir: genişletme, sadeleştirme, aynı alanı başka sayıda parçaya bölme, en sade biçim, koşula uyan denk kesir.
- A5 | z 1,1,1,2,2,2,3 | Paydası 10 ve 100 olan kesir - ondalık gösterim; yüzlük kart; 0,4 ile 0,40 aynı alan; 1'den büyük ondalık.
- A6 | z 1,2,2,2,3 | Paydası 2, 4, 5, 20, 25, 50 olan kesrin ondalık gösterimi; ondalıktan en sade kesre.
- A7 | z 1,1,1,2,2,3 | Yüzdenin anlamı; yüzlük kart; 100'den az eş parçalı modelden yüzde.
- A8 | z 1,2,2,2,3,3 | Üç gösterim arasında gidip gelme: eşleme, tabloda boş/yanlış satır, diğerlerinden farklı olan gösterim.
- A9 | z 1,2,2,2,2,3 | Sayımdan (anket, takım maçı, dolu koltuk) kesir ve yüzde; bütünün tamamlanması; bütün değişince aynı parçanın yüzdesi.
- A10 | z 2,2,2,3,3 | Modeli yorumlama ve seçme: hangi model bu değeri gösterir/gösteremez, hatalı modelin hatası, verilen bölünmüş şekilde bir değeri göstermek için kaç parça boyanır.
'''),
'B':(['5.1.4'],'''# Tip listesi B: 5. sınıf, 56 soru, konu "5.1.4". "z" sütunundaki her sayı bir soru demektir. En az 20'sinde şekil ("dogru", "serit", "yuzluk", "pay", "tablo") olsun.
'''+S+'''Karşılaştırma yolları: eşit payda, eşit pay, yarıma/bütüne yakınlık, denk kesir (biri diğerinin katı olan ya da 10/100'e tamamlanan paydalar), ondalık/yüzdeye çevirme, sayı doğrusu, model. Bunlarla çözülemeyen ikili (ör. 5/7 ile 8/11) sorma. Yalnız gösterim çevirten soru yazma (başka yazar yazıyor); her soru büyüklük karşılaştırsın.
## 5.1.4 Farklı gösterimlerle verilen kesirleri karşılaştırma ve sıralama
Hatalar: paydası büyük olanı büyük sanma; pay ve payda farkına bakma (5/6 ile 7/8'i eşit sanma); 0,35 > 0,4 sanma (basamak sayısı); 0,5 ile %5'i eşit sanma; farklı büyüklükteki bütünleri kesirle karşılaştırma; tam kısma bakmama; sıralamayı ters yazma; "en erken/en hızlı"da küçük olanı seçmeyi unutma.
- B1 | z 1,1,1,1,2,2 | Eşit paydalı, eşit paylı kesirler, birim kesir; neden büyük olduğunun gerekçesi.
- B2 | z 1,1,2,2,2,3 | Yarıma ve bütüne göre yer; "yarımdan büyük" olanlar; bütüne eksik kalan parça (1/6 mı 1/8 mi).
- B3 | z 1,1,2,2,2,3 | Denk kesirle karşılaştırma; tam sayılı-bileşik; iki model.
- B4 | z 1,1,1,2,2,2,3 | Ondalık gösterimleri karşılaştırma (2,3 ile 2,30 ile 2,28 gibi); süre, uzunluk, kütle ölçümleri.
- B5 | z 1,1,2,2,2,3 | İki farklı gösterim (kesir-yüzde, yüzde-ondalık, tam sayılı-ondalık).
- B6 | z 1,1,2,2,2,2,3 | Üç-dört değeri sıralama; ortadaki, ikinci büyük; sembolle sıralama.
- B7 | z 1,1,2,2,2,3,3 | Sayı doğrusunda yer; iki değer arasında olan; hangisi verilen değere daha yakın (birim parça sayarak); yakınlaştırılmış aralık ("yazi" ile uç).
- B8 | z 2,2,2,3,3 | Eksik pay, payda ya da rakam; koşula uyan kaç doğal sayı var.
- B9 | z 2,2,3 | Gerçek yaşam kararı: farklı gösterimlerle yazılmış veriler, tablo; bütünler farklıysa yalnız kesirle karar verilemez.
- B10 | z 2,2,3 | Genelleme: "her zaman doğru mu", karşı örnek, iddiayı sayı doğrusu ya da modelle çürütme.
''')}

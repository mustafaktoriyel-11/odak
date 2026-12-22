S='''SINIR (hepsi): kesirlerle ve ondalıklarla toplama, çıkarma, çarpma, bölme YOK (kökte de çözümde de); "fark" yalnız eş parça sayısıyla söylenir. İçler dışlar çarpımı, EKOK/EBOB, oran-orantı, devirli ondalık, yuvarlama, basamak adı (onda birler), negatif sayı, %100'den büyük yüzde YOK. Doğal sayılarla dört işlem serbest. Harfli denklem yok (boş kutu $\\square$ olur).
"Kim yanlış yapmıştır" kalıbı dosyada en çok 2. Aynı kesir iki soruda cevap olmasın. Bağlamlar çeşitli olsun (atölye, bahçe, spor, kitap, yol, müzik, kargo...); pizza/pasta/pide en çok 1. Kişi adları çeşitli olsun.
Şekil cevabı yazılı göstermesin; şekilli kökte "eş parça/eş dilim" denmiş ve neyin bir bütün olduğu belli olsun. Şekildeki bilgi soru için GEREKLİ olsun (süs şekil yok).
Her soru başka bir düşünme yolu istesin: yalnız sayıları ya da bağlamı değişmiş ikiz soru yazma.
'''
L={
'A':(['5.1.3','5.1.4'],'''# Tip listesi A: 5. sınıf, 42 soru. "z" sütunundaki her sayı bir soru demektir. En az 20'sinde şekil olsun ("pay", "serit", "dogru", "kareli", "yuzluk", "tablo"; tablo en çok 4).
'''+S+'''## K tipleri: konu "5.1.4", eşit paydalı kesirleri karşılaştırma (16 soru)
HAFTA SINIRI (çok önemli): öğrenci bu hafta YALNIZ paydaları EŞİT kesirleri karşılaştırmayı öğrendi (basit, bileşik, tam sayılı). Kökte, şıklarda ve çözümde paydası farklı iki kesir karşılaştırılmaz (payda eşitleme de yok); yarıma/1'e yakınlık, sayı doğrusu, ondalık, yüzde YOK. Doğal sayı ile karşılaştırma, doğal sayı aynı paydayla yazılarak yapılabilir (2 = 14/7).
Hatalar: tam kısma bakmadan paylara bakma; 2 3/7'yi 6/7 ya da 5/7 sanma; sıralamayı ters yazma; sınır değeri de sayma ya da unutma; boyasız parçayı sayma; süre/derecede küçük olanın iyi olduğunu unutma.
- K1 | z 1,1,1 | Aynı bütünün eş parçaları: model ya da durumdan iki-üç kesri karşılaştırma; boyasız kısımları karşılaştırınca sonucun tersine dönmesi.
- K2 | z 1,1,2,2 | Tam sayılı ve bileşik kesirler (paydalar eşit): en büyük, en küçük, sondan ikinci, sıraya yeni sayı ekleme.
- K3 | z 2,2,3 | Boş kutu: pay ya da tam kısım eksik, iki yanlı koşul; kaç doğal sayı uyar; en büyük/en küçük değer.
- K4 | z 2,2 | Tablo ya da durum: tur, bardak, sayfa, kablo; başta/sonda olan, iki koşulu birden sağlayan.
- K5 | z 2,2 | Akıl yürütme: paylara 1 eklenince/pay iki katına çıkınca sıra değişir mi; verilen ipuçlarından gizli kesri bulma.
- K6 | z 3,3 | Birden çok adım: rakam kartlarıyla koşula uyan kesir kurma; dört kişinin sırası ipuçlarıyla.
## R tipleri: konu "5.1.3", genel tekrar (26 soru)
Bütün gösterimler (birim, bileşik, tam sayılı, denk, ondalık en çok 2 basamak, yüzde) serbest; çevrilen payda 2, 4, 5, 10, 20, 25, 50, 100. KARŞILAŞTIRMA/SIRALAMA ("hangisi büyük", "sırala", "arasında") YOK.
R1-R4'te `konular` alanına köşeli ayraçtaki kimliği listeyle yaz (ör. "konular":["5.4.2"]); soru iki konuyu gerçekten birleştirsin. `konu` yine "5.1.3".
- R1 | z 1,2,2,3 | [5.4.2] Dikdörtgenin alanı ve kesir: alanın belirli kesri kaç birim kare; bahçenin bölümleri (kareli zemin); kenarlar bölününce oluşan eş parçalar.
- R2 | z 2,2,3 | [5.4.1] Çevre ve kesir: çevrenin bir kenara düşen kısmı en sade kesirle ya da yüzdeyle; tel, çit, şerit.
- R3 | z 1,2,2 | [5.3.3] Açı ve kesir: dik açının/doğru açının/tam açının eş bölünmesi (90, 180, 360 derece); akrep-yelkovanın taradığı kısım.
- R4 | z 1,2,2,3 | [5.1.2] Dört işlemli problem: üretim, bilet, okuma planı; önce doğal sayı işlemi, sonra sonucun bütünün hangi kesri/yüzdesi olduğu ya da bütünün bir kesrinin kaç tane olduğu.
- R5 | z 1,1,2,2 | Gösterimler arası bağ: aynı çokluğun üç yazımı; hangi iki kart eşittir; bir modelin söylemediği yazım.
- R6 | z 1,1,2,3 | Sayı doğrusu, cetvel, gösterge (yakıt, pil, termos): eş aralıktan okuma, tersinden bölünüşü bulma.
- R7 | z 1,1,2,2 | Modelin kendisi değişince: yeniden bölme, birleştirme, iki modeli tek bütün yapma, yüzlük kartta bölge taşıma.
'''),
'B':(['5.1.4'],'''# Tip listesi B: 5. sınıf, 42 soru, konu "5.1.4". "z" sütunundaki her sayı bir soru demektir. En az 24'ünde şekil olsun ("dogru", "serit", "pay", "kareli", "tablo"; tablo en çok 4).
'''+S+'''Ondalık gösterim ve yüzde bu dosyada HİÇ GEÇMEZ (kök, şık, çözüm, hata, şekil): sonraki haftanın konusu. Paydalar en çok 20.
## Y tipleri: 0'a, yarıma ve 1'e yakınlıkla karşılaştırma (21 soru)
HAFTA SINIRI (çok önemli): kullanılabilecek bilgi: eşit paydalı karşılaştırma, denk kesir, bir kesrin 0'a / yarıma / 1'e yakınlığı. Sayı doğrusu YOK (kök, şekil, çözüm). İki kesir ancak şu yollardan biriyle karşılaştırılabiliyorsa sorulur: paydaları eşit; biri yarımdan küçük öbürü büyük; biri 1'den küçük öbürü büyük; ikisi de 1'e (ya da yarıma, ya da 0'a) bir birim kesir uzakta (5/6 ile 8/9; birim kesirde payda büyüdükçe parça küçülür). 5/7 ile 8/11 gibi ikili YOK. Payda eşitleme istenmesin.
Hatalar: pay ve paydası büyük olanı büyük sanma; pay-payda farkı aynıysa eşit sanma; yarımı payın 5 olmasıyla karıştırma; tek paydada yarımı yanlış bulma (7'nin yarısını 4 sanma); 1'e yakınlığı 1'den küçük olmak sanma; yarımdan uzaklığın yönüne bakmama; tam kısmı unutma.
- Y1 | z 1,1,1 | Modele ya da duruma bakıp kesri 0, yarım ya da 1'e en yakın olarak yerleştirme.
- Y2 | z 1,1,2,2 | Yarıma göre: payın paydanın yarısıyla karşılaştırılması; tek paydalar; tam sayılı kesirde (3 4/9, 3 buçuktan küçük).
- Y3 | z 1,2,2 | 1'e (ya da bir doğal sayıya) eksik/fazla kalan birim kesirle karşılaştırma; 1'i aşanlar (8/7 ile 10/9).
- Y4 | z 2,2,3 | Üç-dört kesri 0, yarım, 1 yardımıyla sıralama; ortadaki; sıraya yeni kesir sokma.
- Y5 | z 2,2,3 | Boş kutu: pay ya da payda eksik; "yarımdan büyük ve 1'den küçük" koşulu; kaç doğal sayı.
- Y6 | z 2,2 | Karar: hangi kap, hangi ip, hangi depo; yaklaşık doluluk; eş bütünler olduğu söylensin.
- Y7 | z 2,3,3 | Gerekçe: iki öğrencinin farklı yolu, "her zaman/bazen/hiçbir zaman", karşı örnek, ipuçlarından gizli kesir.
## D tipleri: sayı doğrusunda karşılaştırma ve sıralama (21 soru)
HAFTA SINIRI: Y'deki her bilgi + sayı doğrusu. Paydaları farklı kesirler, aynı sayı doğrusunun eş aralıklarına oturuyorsa (ör. 12 eş aralıkta 1/3, 3/4, 5/6) yer bularak karşılaştırılabilir; payda eşitleme işlemi istenmez.
Hatalar: aralık yerine çizgi sayma; 0'dan değil 1'den saymaya başlama; sağdaki sayının büyük olduğunu ters düşünme; bütünü sayı doğrusunun tamamı sanma (0-2 arası); tam kısmı unutma; harflerin alfabe sırasını sıralama sanma.
- D1 | z 1,1,1,1 | Noktaların gösterdiği sayıları karşılaştırma, en küçük/en büyük, 1'den ya da yarımdan büyük olanlar.
- D2 | z 1,2,2 | Verilen kesir hangi iki nokta/iki işaret arasına düşer; hangi noktanın solunda kalır.
- D3 | z 2,2,3 | İki kesrin arasında kalan sayı ya da eş aralıklardaki sayı adedi; iki noktaya eşit uzaklıktaki sayı (aralık sayarak).
- D4 | z 2,2 | Uzaklık: hangisi 1'e, yarıma ya da verilen noktaya daha yakın (aralık sayarak); aynı uzaklıktaki iki sayı.
- D5 | z 1,2,3 | Bölünüşü verilmeyen ya da yalnız iki noktanın değeri bilinen sayı doğrusu: önce eş aralığın değeri bulunur, sonra karşılaştırılır.
- D6 | z 2,2,2 | Yol, parkur, ip, zaman çizelgesi: konumları kesirle verilen yerlerin sırası; ileri-geri hareketten sonra kimin önde olduğu (aralık sayısıyla).
- D7 | z 2,3,3 | İddiayı sayı doğrusuyla sınama; ipuçlarından noktaların sırası; yanlış yerleştirilmiş nokta.
''')}

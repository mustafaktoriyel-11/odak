S='''SINIR (hepsi): kesirlerle ve ondalıklarla toplama, çıkarma, çarpma, bölme YOK (kökte de çözümde de); "geriye kalan" yalnız eş parça ya da yüzlük kart kare sayısıyla bulunur. İçler dışlar çarpımı, EKOK/EBOB, oran-orantı, devirli ondalık, yuvarlama, basamak adı (onda birler, yüzde birler), negatif sayı, %100'den büyük yüzde, indirim/KDV hesabı YOK. Doğal sayılarla dört işlem serbest. Harfli denklem yok (boş kutu $\\square$ olur).
KARŞILAŞTIRMA/SIRALAMA sorusu YOK ("hangisi büyük", "sırala", "arasında"): sonraki konu.
Şekil kesri doğrudan yazmasın, cevap şekilde yazılı görünmesin; şekli olan kökte "eş parça" ya da "eş dilim" denmiş ve neyin bir bütün olduğu belli olsun. "Kim yanlış yapmıştır" kalıbı dosyada en çok 2. Aynı sayı iki soruda cevap olmasın. Bağlamlar çeşitli olsun; pizza/pasta en çok 1.
HAFTA SINIRI (çok önemli; soru, o hafta açılır, sonraki bölümün bilgisi kökte, şıklarda, çözümde GEÇMEZ):
'''
L={
'A':(['5.1.3'],'''# Tip listesi A: 5. sınıf, 31 soru, konu "5.1.3". "z" sütunundaki her sayı bir soru demektir. En az 15'inde şekil ("pay", "serit", "dogru", "kareli", "yuzluk", az sayıda "tablo") olsun.
'''+S+'''- C tipleri: yalnız birim kesir, bileşik ve tam sayılı kesir. Denk kesir, sadeleştirme, ondalık, yüzde YOK (cevap sadeleştirme de istemesin: 6/4 çıkıyorsa sayıları değiştir).
- D tipleri: ondalık ve denk kesir var; yüzde sözcüğü ve % işareti YOK. Ondalık en çok 2 basamak; çevrilen payda 2, 4, 5, 10, 20, 25, 50, 100.
## Tam sayılı ve bileşik kesir
Hatalar: bütünü parça sayılarının toplamı sanma; tam kısmı payla çarpma ya da paya ekleme; bölümde kalanı pay yerine payda yazma; sayı doğrusunda çizgi sayma; tam olan bütünü saymama.
- C1 | z 1,1,2 | Birim kesirleri sayarak kesir kurma: "9 tane 1/4"; sayma dizisinde (1/3, 2/3, 1, 1 1/3 ...) atlanan ya da bilmem kaçıncı terim; bir bütünden önceki/sonraki birim kesir adımı.
- C2 | z 1,2,2 | Bileşik kesri tam sayılıya, tam sayılıyı bileşiğe çevirme; kaç bütün tamamlanır, kaç parça artar; son bütünün tamamlanması için kaç parça gerekir (bağlamlı).
- C3 | z 2,2,3 | Boş kutu: pay, payda ya da tam kısım eksik; koşula uyan pay sayısı (ör. paydası 6 olan ve doğal sayıya eşit olan kesirler; 2 ile 3 arasında demeden kur).
- C4 | z 1,2,2 | Ölçme: cetvel/metre/dereceli kap/saat (çeyrek saat, 1/6 saat = 10 dakika) sonucunu tam sayılı kesirle okuma; eş adımlarla yürünen yol.
- C5 | z 2,2,3 | Parçadan bütüne: boyalı parça bütünün verilen kesri (bileşik de olur), bütünü ya da başka bir kesrini bulma; aynı parça sayısı, farklı bütün seçimi (iki şerit tek bütün sayılırsa / her şerit bir bütünse).
- C6 | z 2,3 | Paylaştırma-paketleme kararı: sonucun tam sayılı kesir mi, bölüm mü, yukarı tamamlanan sayı mı olması gerektiği.
## Ondalık gösterim
Hatalar: 3/5'i 0,35 yazma; 7/100'ü 0,7 yazma; 1 3/4'ü 1,34 yazma; 0,5 ile 0,05'i karıştırma; yalnız payı genişletme; sayı doğrusunda çizgi sayma.
- D1 | z 1,1,2 | Kesir - ondalık çevirme, tam sayılı kesirle (2 3/20 gibi); söylenen ya da modellenen sayıyı yazma.
- D2 | z 1,2,2,3 | Ölçü birimleri: 100 cm = 1 m, 1000 yerine 100'lük birimler; kuruş-lira, cm-m; birimi kesirle ve ondalıkla yazma.
- D3 | z 2,2,3 | Sayı doğrusunda ondalık: bölünüşü 2, 4 ya da 5 parça olan birim aralık; "yazi" ile yakınlaştırılmış aralık (0,1'lik aralık 5 ya da 10 eş parça).
- D4 | z 2,2,3,3 | Ondalık gösterimden geri gitme: eş parçalı modelde kaç parça boyanmalı; aynı ondalığa eşit olan/olmayan kesirler; eksik pay-payda; rakam değişince kaç kare fark eder (kare sayısıyla).
'''),
'B':(['5.1.3'],'''# Tip listesi B: 5. sınıf, 25 soru, konu "5.1.3". "z" sütunundaki her sayı bir soru demektir. En az 12'sinde şekil ("serit", "kareli", "pay", "yuzluk", "dogru", az sayıda "tablo") olsun.
'''+S+'''- E tipleri: denk kesir, birim/bileşik/tam sayılı kesir. Ondalık gösterim ve yüzde YOK.
- F tipleri: her şey var. Yüzdeye çevrilen payda 2, 4, 5, 10, 20, 25, 50, 100.
## Denk kesir
Hatalar: pay ve paydaya aynı sayıyı EKLEME; yalnız payı ya da yalnız paydayı genişletme/sadeleştirme; sadeleştirmeyi yarıda bırakma; boyalı/boyasız oranını kesir sanma; eş olmayan parçaları sayma.
- E1 | z 1,1,2 | Modelde denk kesir: aynı şerit/dikdörtgen/daire ikiye, üçe bölünerek yeniden parçalanınca parça sayısı; komşu parçalar birleştirilince kalan parça sayısı.
- E2 | z 1,1,2,2 | Genişletme ve sadeleştirme: kaçla genişletilmiş; en sade biçimde olan; denk OLMAYAN; doğal sayının ya da tam sayılı kesrin denk yazımı.
- E3 | z 2,2,2,3 | Denk kesirde eksik sayı (üç kesirli eşitlik); koşula uyan denk kesir (pay ile paydanın farkı, payı iki basamaklı en küçük, kaç tane vardır).
- E4 | z 2,2,3 | Bağlam: aynı yemek tarifi/ölçek/bahçe farklı bölünmüş; hangi ölçü kabıyla tam ölçülür; bir kümenin (24 kişi, 30 bilye) kesri en sade biçimde ve o kesre denk başka küme.
- E5 | z 2,2,3 | Yargı ve hata bulma: pay ve paydaya aynı sayı eklenince ne olur (örnekle), farklı görünümlü iki boyama aynı kesri gösterir mi (kareli zeminde), hatalı işlem adımı.
## Yüzde
Hatalar: 1/5'i %5 yazma; %7'yi 0,7 yazma; sayıyı (kişi) yüzde sanma; bütünü yanlış seçme; kalanı değil verileni işaretleme; 0,4'ü %4 sanma.
- F1 | z 1,1 | Yüzdenin anlamı, 100'den az eş parçalı modelden yüzde.
- F2 | z 2,2 | Üç gösterim arasında geçiş, sayı doğrusunda (0 ile 1 arası 4, 5, 10 ya da 20 eş parça) yüzde okuma.
- F3 | z 2,2,3,3 | Sayımdan yüzde: iki aşamalı durum, bütünün tamamlanması, bütün değişince aynı parçanın yüzdesi, istenen yüzdeye ulaşmak için kaç eş parça daha (kare/koltuk sayısıyla).
''')}

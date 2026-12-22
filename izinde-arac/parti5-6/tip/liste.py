S='''Her soru başka bir düşünme yolu istesin: yalnız sayıları ya da bağlamı değişmiş ikiz soru yazma. "Kim yanlış yapmıştır" kalıbı dosyada en çok 4. Bağlamlar ve kişi adları çeşitli olsun. Şekildeki bilgi soru için GEREKLİ olsun (süs şekil yok); şekil cevabı yazılı göstermesin.
HARFLE GÖSTERİM YOK: $n$, $x$, $a$ gibi değişken, "denklem", "genel terim" yok. Bilinmeyen sayı için boş kutu $\\square$ ya da eş ağırlıklı kutular kullanılır. Negatif sayı, ortalama, oran-orantı, EKOK/EBOB, kesirle işlem YOK. İşlemler doğal sayılarla; sonuçlar doğal sayı çıksın, bölmeler kalansız olsun.
'''
L={
'A':(['5.2.1','5.2.2'],'''# Tip listesi A: 5. sınıf, 66 soru. "z" sütunundaki her sayı bir soru demektir. En az 30'unda şekil olsun ("terazi" en az 7, "alan" en az 5, "kareli", "tablo" en çok 8, "sutun", "kod").
'''+S+'''## E tipleri: konu "5.2.1", eşitliğin korunumu ve işlem özellikleri (22 soru)
SINIR: eşitliğin iki yanına aynı sayı eklenir/çıkarılır, iki yan aynı sayıyla (sıfır dışında) çarpılır/bölünür. Toplama ve çarpmada değişme, birleşme; çarpmanın toplama ve çıkarma üzerine dağılması. İŞLEM ÖNCELİĞİ KURALI VE ÜSLÜ İFADE HENÜZ İŞLENMEDİ: parantezsiz karışık işlem yazma ($3+4\\times 5$ gibi); dağılmada çarpımları parantezle ayır: $(6\\times 20)+(6\\times 3)$.
Hatalar: yalnız bir yana ekleme; eşit işaretini "sonuç" sanma ($8+4=\\square+5$ için $12$); dağılmada yalnız ilk terimi çarpma; çıkarma/bölmede değişme ve birleşme var sanma; bir yana ekleyip öbüründen çıkarma; $6\\times 23$'ü $(6\\times 2)+(6\\times 3)$ yapma.
- E1 | z 1,1,2,2,3 | Terazi: dengeyi koruyan/bozan işlem, kutunun ağırlığı, iki kefeden aynı parçayı alma, yarıya bölme, iki ayrı tartıdan sonuç.
- E2 | z 1,1,2,2 | Hesap yapmadan eşitlik: $\\square$'lı sayı cümlesi, bir yandaki sayı değişince öbür yanda ne değişmeli, eşitliği verilen iki ifadeden yenisini çıkarma.
- E3 | z 1,1,2,2 | Değişme/birleşme: hangi özellik kullanıldı, özellikle kolay hesap ($25\\times 37\\times 4$ gibi), çıkarma ve bölmede neden olmaz (karşı örnek).
- E4 | z 1,2,2,2,3 | Dağılma: bölünmüş dikdörtgen ("alan"), $\\square$ bulma, $99$ ya da $102$ ile çarpmayı kolaylaştırma, yanlış dağıtımı bulma.
- E5 | z 2,2,3,3 | Her zaman/bazen/hiçbir zaman; bir öğrencinin çözümünde ilk yanlış adım; iki özelliğin art arda kullanımı; hangi önerme hangi örnekle çürür.
## EH tipleri: konu "5.2.1", harman (6 soru), `konular` alanına köşeli ayraçtaki kimlik
- EH1 | z 2,3 | ["5.4.2"] dikdörtgenin alanını parçalayarak iki yoldan yazma.
- EH2 | z 1,2 | ["5.1.2"] alışveriş/üretim: iki ayrı planın eşit olduğunu özellikle görme.
- EH3 | z 2,3 | ["5.4.1"] çevre ile eşitliğin korunumu; ["5.5.1"] grafikteki iki grubun toplamını eşitleme (birer soru).
## P tipleri: konu "5.2.2", işlem önceliği (30 soru)
SINIR: önce parantez, sonra kare/küp, sonra çarpma-bölme (soldan sağa), sonra toplama-çıkarma (soldan sağa). Üslü ifade YALNIZ bir doğal sayının karesi ve küpü ($5^2$, $2^3$). İç içe parantez yok. Bir ifadede en çok 4 işlem.
Hatalar: baştan sona soldan sağa yapma; çarpmayı bölmeden, toplamayı çıkarmadan hep önce yapma ($20-6+4=10$, $24:4\\times 2=3$); $5^2=10$, $2^3=6$ sanma; parantezi atma; parantezi yalnız ilk terime uygulama.
- P1 | z 1,1,1,2 | İfadenin değeri; hangi işlem ÖNCE yapılır.
- P2 | z 1,1,2,2,3 | Kare ve küp içeren ifadeler; kare/küp modelinden ifadeye; iki ifadeyi karşılaştırma.
- P3 | z 1,2,2,2,3 | Parantezin etkisi: parantez nereye konursa eşitlik doğru olur, hangi parantez sonucu DEĞİŞTİRMEZ, parantez kaldırılınca fark.
- P4 | z 1,1,2,2,2,3 | Günlük durumu tek ifadeyle yazma ya da ifadeye uygun problemi bulma (fatura, bilet, koli, tablo).
- P5 | z 2,2,3,3 | Hata bulma: çözümdeki ilk yanlış adım ("kod" ile adımlar verilebilir), yanlış sırayla hesaplayanın bulduğu sayıdan geri dönme, soldan sağa yapanın sonucuyla doğru sonucun farkı.
- P6 | z 2,2,2,3,3,3 | İşlem işareti ya da sayı yerleştirme ($\\square$), verilen kartlarla en büyük/en küçük değer, hedef sayı.
## PH tipleri: konu "5.2.2", harman (8 soru)
- PH1 | z 1,2 | ["5.4.2"] bileşik şeklin alanını tek ifadeyle yazma (kareli ya da ölçüsü kökte).
- PH2 | z 2,2 | ["5.4.1"] çevre ya da çit hesabını parantezli ifadeyle.
- PH3 | z 1,3 | ["5.5.1"] grafik/şekil grafiğinden okunanla tek ifade yazma.
- PH4 | z 2,3 | ["5.2.1"] dağılma özelliği ile işlem önceliği birlikte: hangi ifadeler eşittir.
'''),
'B':(['5.2.3','5.2.4','5.6.1'],'''# Tip listesi B: 5. sınıf, 66 soru. "z" sütunundaki her sayı bir soru demektir. En az 42'sinde şekil olsun ("oruntu" en az 13, "tablo" en çok 9, "akis" ve "kod" toplam en az 9, "torba", "cark", "spektrum" toplam en az 7).
'''+S+'''## O tipleri: konu "5.2.3", sayı ve şekil örüntüleri (34 soru)
SINIR: yalnız SABİT artışlı (ya da sabit azalan) örüntüler. Kural sözle ya da "adım sayısı" ile yazılır: "adım sayısının $3$ katının $1$ fazlası", $(3\\times \\text{adım})+1$ yerine düz sözle; $n$ harfi yok. Yakın ve uzak adım (50. adım) sorulabilir. Çarpılarak büyüyen, kare sayı, Fibonacci örüntüsü sorulmaz (yalnız "sabit artışlı değildir" diye ayırt ettirilebilir). İşlem önceliği işlendi, parantez kullanılabilir.
Hatalar: 50. adımı 5. adımın 10 katı sanma; artışı doğrudan adımla çarpıp başlangıcı unutma; $49$ yerine $50$ artış sayma; ilk terimi artış sanma; adım sayısı ile terimi karıştırma; ortak kenarı iki kez sayma (kibrit çöpü); azalanda ekleme.
- O1 | z 1,1,1,2,2 | Sayı örüntüsü: eksik terim (baştan, ortadan), hatalı terim, azalan örüntü, geriye doğru ilk terim.
- O2 | z 1,1,2,2,2,2 | Kural: verilen örüntünün kuralı hangisi; kurala uyan örüntü; iki öğrencinin iki farklı ama eşdeğer kuralı; kuralın yalnız ilk terimde tutması.
- O3 | z 1,1,1,2,2,2,3 | Şekil örüntüsü (kare, daire): sonraki adımdaki parça, kurala bağlama, her adımda DEĞİŞMEYEN parça, hangi şekil kurala uyar.
- O4 | z 1,2,2,3 | Kibrit çöpü örüntüsü ("cop"): çöp sayısı, eldeki çöple kaçıncı adım, artan çöp.
- O5 | z 2,2,2,3,3 | Uzak adım ve tersi: 40. adım, hangi adımda $97$, verilen sayı örüntüde var mı, iki terimden artışı bulma.
- O6 | z 1,2,2,3 | Tablo ve günlük durum: birikim, masa-sandalye, basamak, koltuk sırası; iki örüntünün aynı değere geldiği adım.
- O7 | z 2,3,3 | Muhakeme: "her zaman/bazen", yanlış varsayımı çürüten adım, iki örüntünün toplamı da sabit artışlı mı.
## OH tipleri: konu "5.2.3", harman (12 soru), `konular` alanına köşeli ayraçtaki kimlik
- OH1 | z 1,2,2,3 | ["5.4.1"] (iki soru) ve ["5.4.2"] (iki soru): büyüyen dikdörtgenlerin çevresi/alanı (kareli, oruntu; alan sabit artmalı).
- OH2 | z 1,2,2,3 | ["5.2.2"] kuralın parantezli/parantezsiz yazımı, hangi ifade 10. adımı verir.
- OH3 | z 1,2 | ["5.5.1"] sütun grafiğinde günlere göre sabit artış.
- OH4 | z 2,3 | ["5.1.2"] iki tarifeyi, iki birikimi karşılaştırma.
## A tipleri: konu "5.2.4", algoritmalar (10 soru)
SINIR: doğal dil, sözde kod (başla, gir, hesapla, yazdır, bitir) ve akış şeması; tek karar kutusu ve tekrarlı olay (geri dönüş) olabilir. "Değişken", "döngü", "koşul" sözcükleri ve harfli atama ($A=A+1$) YOK. Adımlar aritmetik işleme, tabloya ya da sözlü ifadeye çevrilir. Karar kutusundaki soru ve tekrarın nerede bittiği tartışmasız olsun.
Hatalar: işlem sırasını ters çalıştırma; bir adımı atlama; tekrarı bir eksik/bir fazla yapma; başlangıç sayısını kullanma; çıkan sayı yerine tekrar sayısını (ya da tersini) verme.
- A1 | z 1,1,2 | Algoritmanın çıktısı ("kod" ya da doğrusal "akis"); hangi işlem ifadesine eşit.
- A2 | z 1,2,2 | Boş/eksik adım, hatalı adım, adımların sırası değişince sonuç, çıktıdan girilen sayıya dönme.
- A3 | z 2,2,3,3 | Tekrarlı çıkarma ile bölme, tekrarlı toplama, örüntü üreten akış şeması; tablo temsili; kaçıncı tekrarda biter.
## S tipleri: konu "5.6.1", olasılık spektrumu (10 soru)
SINIR: ÖZNEL olasılık. İstenen/tüm durum formülü ve kesin olasılık HESABI YOK. Bir olayın olasılığı 0 (imkânsız, $\\%0$) ile 1 (kesin, $\\%100$) arasındadır; tahmin kesir, ondalık ya da yüzdeyle yazılır ve gösterimler birbirine çevrilir; olaylar spektrumda yerleştirilir. "Eşit olasılıklı" yerine "olma ve olmama olasılığı aynı" de. Yalnız cevabı tartışmasız olaylar kullan (torba, çark, zar, takvim, sayı); "yarın yağmur yağar mı" gibi kişiye bağlı olayı ancak verilen yüzdeyle sor.
Hatalar: %100'den büyük olasılık; $0{,}9$ ile $\\%9$'u karıştırma; olası olayı kesin sanma; az olasılıklıyı imkânsız sanma; top sayısının çokluğuna bakma, içindeki paya bakmama.
- S1 | z 1,1,1,2 | İmkânsız/kesin olay seçme; torba ya da çarkta hangi olay kesin; olasılık olarak yazılAMAYACAK sayı.
- S2 | z 1,2,2 | Spektrumda nokta: hangi olay hangi noktaya uyar; farklı gösterimlerle verilen üç tahmini sıraya koyma; hangi nokta kesine daha yakın.
- S3 | z 2,3,3 | Değişiklik: torbaya hangi top eklenirse olay kesin olur/olasılığı artar; koşulları sağlayan torba/çark; hatalı yorumu bulma.
'''),
}

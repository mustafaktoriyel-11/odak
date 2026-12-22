ORT=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun (koordinatları verilen uzunluk/açıdan hesapla, imkânsız üçgen verme). Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın.
- Uzunluklar KÖKTE adıyla verilsin ($|AB|=10$ cm); şekildeki etiket hangi parçanın belli olmuyor. Şekle uzunluk etiketi yalnız hangi parça olduğu apaçıksa konur. Açılar "aci", dik açı "dik" ile.
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. Aynı sayı takımını (3-4-5, 6-8-10, 5-12-13 gibi) iki soruda kullanma. Alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın: noktaların hangi kenar üzerinde olduğu, "eş/benzer" yazımında köşe sırası, hangi açıların eşit olduğu açıkça yazılsın. Gerçek durumda dik ve paralel olanlar söylensin (direk yere dik, güneş ışınları paralel).
- Gerçek durum sayıları akla uygun olsun (ağaç 3-25 m, insan 1,5-1,9 m, merdiven 2-8 m).
- Aynı kök kalıbını yineleme; her soru başka cümleyle başlasın.
'''
SEC=('9-0205','9-0257','9-0268')
G=r'''SINIR (hepsi): 9. sınıf. Trigonometri, sinüs/kosinüs teoremi, ikinci dereceden denklem çözümü (çarpım $=0$ ve $x^2=k$ dışında), iki nokta arası uzaklık formülü, eğim formülü, çemberde açı/teğet, vektör, ALAN ORANI ($k^2$), açıortay ve kenarortay teoremleri, ağırlık merkezi, homoteti YOK. Üçgenin ve dörtgenlerin alanı (taban x yükseklik), 8. sınıf Pisagor, üçgende açı-kenar özellikleri, paralel doğrularda açılar BİLİNİR.
'''
L={
'A':(['9.4.5','9.4.2','9.4.3','9.4.4'],r'''# Tip listesi A: 9. sınıf geometri, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 44'ünde şekil olsun ("geo" ağırlıklı).
'''+G+ORT+r'''
## 9.4.5 Eşlik ve benzerlik problemleri (40 soru)
Var: eşlik ve benzerlik koşulları ile Tales, Öklid ve Pisagor teoremlerini gerektiren problemler; gerçek durumu şekle çevirme; hangi stratejinin işe yaradığını, hangisinin yaramadığını görme; çözümü denetleme.
Hatalar: gölgede boy/gölge oranını ters kurma; göz hizası yüksekliğini eklemeyi unutma; küçük üçgeni bütün yerine kalan parçayla oranlama; katlamada eşit parçaları görmeme; en kısa yolu kenarlar boyunca toplama; Pisagor'da kareleri toplayıp karekökü unutma; Öklid'de $h=p\cdot k$ alma; benzerliği denetlemeden orantı kurma.
- P1 | z 1,1,1,2,2 | Dolaylı ölçme: gölge, ayna (gelme = yansıma açısı), göz hizası, ırmak genişliği, ölçme çubuğu. Beşi beş ayrı düzenek.
- P2 | z 1,1,2,2,3 | Pisagor ile gerçek durum: kayan merdiven, iki yönde yürüme, ekran köşegeni, kapıdan geçirilen levha, çadır, iki direğin tepeleri arası.
- P3 | z 1,2,2,3 | Kâğıt katlama: dikdörtgen ya da üçgen kâğıt; katlanan parçaların EŞ olması + Pisagor ya da benzerlik.
- P4 | z 1,2,2,2,3 | Bir şeklin içine yerleştirme: üçgende kare/dikdörtgen, iki kare yan yana, dik üçgende paralel raf, yamukta kesit.
- P5 | z 1,2,2,3 | Öklid + Pisagor: dik köşeden inen yol/kiriş, dikdörtgende köşeden köşegene dikme, çatı makası.
- P6 | z 1,1,2,2 | Eşliği kullanma: ulaşılamayan uzaklığı eş üçgen kurarak ölçme, simetrik parçalar, eşit uzaklık; eşlikten açı.
- P7 | z 2,2,2,3 | Hareketli/karşılaştırmalı: gölge boyunun uzaklıkla değişmesi, iki kablonun kesiştiği yükseklik, benzer iki parselin çevresi, ölçekli plan.
- P8 | z 2,2,3 | Cisim üzerinde: dikdörtgenler prizmasında köşegen, açınımda en kısa yol, silindir çevresine sarılan şerit ya da eğik rampa ("prizma" ya da "geo").
- P9 | z 1,2,2 | Strateji: çözümün ilk hatalı adımı (hangi adımdaki cümle YANLIŞTIR, tek adım yanlış olsun), problemi doğru anlatan orantı/eşitlik, verilen bilgilerden hangisi gereksiz ya da eksik.
- P10 | z 2,3,3 | Aynı problemi iki yoldan (benzerlik ve Pisagor/alan) bağlama; koşula uyan tam sayı değer; en büyük/en küçük.
## 9.4.2 Eşlik ve benzerlik koşulları, ikinci tur (8 soru)
Var: eşlikte KKK, KAK, AKA; benzerlikte AA, KAK, KKK; köşe eşlemesi, oran, çevre oranı. Tales, Öklid adı KULLANILMAZ.
- E5 | z 1,1,2 | Köşe eşlemesini ya da koşulu verilen işaretlerden okuma; yeterli olmayan bilgi.
- E6 | z 1,1,2,2,3 | Ortak kenar/açı ile eşlik ya da benzerlik; karşılıklı kenarı doğru eşleme; çevre oranı; iki eşlemenin iki cevap vermesi.
## 9.4.3 Bir üçgenden benzer üçgenler oluşturma, ikinci tur (8 soru)
Var: kenara paralel ya da dikme ile benzer üçgen; paralelin uzantıda kalması (kelebek); orta noktalar; oran ve çevre.
- F5 | z 1,1,1 | Paralel ya da dikme çiziminde oluşan benzer üçgenler ve oran.
- F6 | z 1,2,2,2,3 | Kelebek + iç paralel, art arda paraleller, yamukta köşegen, orta noktalarla kurulan üçgen.
'''),
'B':(['9.4.4','harman'],r'''# Tip listesi B: 9. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 36'sında şekil olsun (9.4.4'ün en az 17'sinde "geo").
'''+G+ORT+r'''
## 9.4.4 Tales, Öklid ve Pisagor teoremleri, ikinci tur (20 soru)
Var: Tales (en az üç paralel doğrunun iki kesende ayırdığı parçalar orantılı; üçgende paralel); Öklid: dik üçgende hipotenüse inen yükseklik $h^2=p\cdot k$, $b^2=k\cdot a$, $c^2=p\cdot a$; Pisagor ve sonucu: en uzun kenar $a$ için $a^2<b^2+c^2$ dar, $a^2>b^2+c^2$ geniş açılı; ispat adımları.
Hatalar: Tales'te parçayı bütünle eşleme, paralel parça uzunluklarını kesendeki parçalarla orantılı sanma; Öklid'de $h=p\cdot k$, $b^2=p\cdot k$ alma, dik kenarı uzak parçayla çarpma; Pisagor'da hipotenüsü yanlış seçme, karekökü unutma.
- G6 | z 1,1,2,2 | Tales: kesenleri kesişen durum, dört paralel, bilinmeyenli parçalar, eşit aralık.
- G7 | z 1,1,2,2,3 | Öklid: parça oranı verilen; yükseklik ile kenardan hipotenüs; tersinden: $h^2=p\cdot k$ ise açı diktir.
- G8 | z 1,1,2,2,3 | Pisagor ve sonucu: kenar türünden açı türü, köklü kenarlar, iki dik üçgen art arda, dikdörtgen/ikizkenar üçgen içinde.
- G9 | z 1,2,2 | İspat: hangi benzerlikten hangi eşitlik çıkar, alan parçalamada boş bırakılan ifade.
- G10 | z 2,3,3 | İki teoremi birleştirme.
## HARMAN: 36 soru
Her biri konulardan EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın, yapay yan yana koyma olmasın. `tip` "H1" ... "H36"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2). 9.4.5 kimliği KULLANILMAZ.
- Geometri + cebir (16 soru, H1-H16) | z 1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3 | Asıl konu 9.4.2 (5), 9.4.3 (4), 9.4.4 (7); yanına 9.1.1 köklü/üslü, 9.1.2 aralık, 9.1.3 sayı kümeleri, 9.1.4 özdeşlik, 9.2.1 doğrusal fonksiyon, 9.2.3 denklem-eşitsizlik, 9.3.1 üçgen eşitsizliği/açı-kenar ya da 9.4.1 dönüşüm. Örnek düşünceler: benzer üçgenin çevresi kenarın doğrusal fonksiyonu; dar açılı olma koşulunun aralığı; dik kenarları $a-b$ ile $2\sqrt{ab}$ olan üçgen; yansımayla oluşan eş üçgen.
- 1. dönem tekrarı (20 soru, H17-H36) | z 1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,3,3,3 | Asıl konu: 9.1.1 (3), 9.1.2 (3), 9.1.3 (2), 9.1.4 (3), 9.2.1 (3), 9.2.2 (2), 9.2.3 (2), 9.3.1 (1), 9.4.1 (1). Bunlarda eşlik ve benzerlik KULLANILMAZ.
Konu bilgisi: 9.1.1 üslü-köklü, eşlenik, bilimsel gösterim; 9.1.2 aralık ve küme işlemleri; 9.1.3 sayı kümeleri, kapalılık, yoğunluk, karşıt örnek; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, işlem özellikleri, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme.
"a*b" gibi yeni işlem tanımı, sonsuz iç içe kök, küp özdeşliği, bileşke/ters fonksiyon, ikinci derece fonksiyon, iki mutlak değer toplamı YOK. En az 18 harmanda şekil ("geo", "koor", "aralik", "alan", "tablo").
'''),
}

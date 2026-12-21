G=r'''SINIR (hepsi): negatif sayı, üslü gösterim, karekök YOK. Harfli denklem kurma/çözme YOK (değişken martın ortasında başlıyor): bilinmeyen, tersten işlem ya da "eş parça" düşüncesiyle bulunur; $x$ yalnız aranan açının ADI olabilir ($2x$, $x+10$ YAZMA). İkizkenar üçgenin taban açıları, benzerlik, Pisagor, paralelkenar/üçgen ALANI, "karşı durumlu açı" ve "iç yan açı" adları, köşegenin açıortay olması YOK.
Geometri şekli çizimle doğru oranda olur; şekildeki değer kökte yinelenmez; şekil cevabı ELE VERMEZ (aranan değeri, "eşit" işaretini koyma).
'''
L={
'A':(['6.6.1','6.6.2','6.6.3'],'# Tip listesi A: 6. sınıf geometri, 54 soru. "z" sütunundaki her sayı bir soru demektir. En az 36\'sında şekil olsun ("paralel" ya da "geo").\n'+G+r'''
Ön bilgi (kullanılabilir): ters, komşu, tümler, bütünler açılar; dar/dik/geniş açı; dik doğrular; dikdörtgen ve karenin kenar-açı özellikleri.
## 6.6.1 İki paralel doğru ve bir kesen (yöndeş, iç ters, dış ters)
SINIR: bu konuda üçgen/dörtgen iç açı toplamı KULLANILMAZ (sonraki hafta). Yalnız paralel doğrular, kesen, ters ve komşu bütünler.
Hatalar: her açı çiftini eş sanma (eş yerine bütünler ya da tersi); yöndeş ile iç tersi karıştırma; "iç"i kesenin aynı yanı sanma; paralel olmayan doğrularda da eşitlik kullanma.
- A1 | z 1,1,1,1,1 | Numaralı açılardan istenen türde çifti tanıma/adlandırma (yöndeş, iç ters, dış ters); bir ölçüden tek adımla başka açı.
- A2 | z 1,1,2,2,2 | İki adımlı açı bulma (ters/komşu + paralellik); döndürülmüş şekil; dik kesen; 8 açıdan kaçının eş olduğu.
- A3 | z 2,2,2,2 | Gerçek durum (merdiven, yol, park çizgisi, raylar, kemer), iki kesen ama üçgen toplamı gerektirmeden; açı farkı/katı verilen iki bütünler açı (eş parça düşüncesi).
- A4 | z 2,2 | Önermelerin doğruluğu; öğrencinin çözümündeki hatayı bulma; doğruların paralel olup olmadığını açıdan anlama.
- A5 | z 3,3,3,3 | Paraleller arasında kırık çizgi (köşeden yardımcı paralel çizilir); üç paralel doğru; iki farklı kesenin birlikte kullanımı.
## 6.6.2 Üçgenin açıları (iki paralel doğru + iki kesenden doğan üçgen)
İç açılar toplamı $180^\circ$, dış açı = komşu olmayan iki iç açının toplamı, dış açılar toplamı $360^\circ$.
Hatalar: toplamı $360^\circ$ alma; dış açıyı iç açı sanma; dış açı için komşu iç açıyı toplama; tek açıyı bulunca durma.
- A6 | z 1,1,1,1,1 | Üçüncü açı; dik üçgen; dış açı; verilen üç ölçüyle üçgen çizilir mi.
- A7 | z 2,2,2,2 | Açılar arasında kat/fark (eş parça); dış açıdan iç açıya; açılarına göre üçgen türü.
- A8 | z 2,2,2,2 | Paralel doğrular + üçgen birlikte; iki üçgenin ortak köşesi/kenarı; dış açıların toplamı.
- A9 | z 3,3,3,3 | Çok adımlı: iki kesenin paraleller arasında/üstünde kesişmesi, iç içe üçgenler, önermeden sonuca, katlama.
## 6.6.3 Yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, kare (kenar ve açı)
İç açı toplamı $360^\circ$; yamukta paralel kenarlar arasındaki ardışık iki açı bütünler; paralelkenarda karşılıklı açılar eş, ardışık açılar bütünler, karşılıklı kenarlar eş. Köşegen YOK (sonraki hafta).
SINIR: "yamuk" için tanım tartışmasına (paralelkenar da yamuk mudur) GİRME; bunu soran ya da buna bağlı soru yazma. İkizkenar/dik yamuk adı yok (dik açılı yamuk çizilebilir).
Hatalar: yamukta karşılıklı açıları eş sanma; ardışık açıları eş sanma; her eşkenar dörtgeni kare sanma; toplamı $180^\circ$ alma.
- A10 | z 1,1,1,1,1 | Özellikten şekli tanıma; tek adımla açı ya da kenar.
- A11 | z 2,2,2,2 | Kapsama ilişkisi (her kare bir dikdörtgendir gibi) ve önerme; çevre + kenar özelliği; açı farkı/katı.
- A12 | z 2,2,2,2 | Dörtgen + üçgen (bir köşeden çizilen doğru parçası), yan yana dörtgenler, gerçek nesne (masa, uçurtma DEĞİL, karo).
- A13 | z 3,3,3,3 | Çok adımlı; kesip yapıştırma; hangi bilgi yeterli; koşulları sağlayan dörtgen.
'''),
'B':(['6.6.3','6.6.4','6.1.1','6.1.2','6.1.3','6.1.4','6.2.1','6.2.2','6.2.3','6.2.4','6.2.5','6.3.1','6.3.2','6.3.3','6.4.1','6.4.2','6.4.3','6.4.4'],'# Tip listesi B: 6. sınıf, 58 soru. "z" sütunundaki her sayı bir soru demektir. 6.6.4\'ün en az 13\'ünde, genel tekrarın en az 10\'unda şekil/tablo olsun.\n'+G+r'''
## 6.6.4 Dörtgenlerde köşegen (kazanım 6.3.3) ve açı problemleri (kazanım 6.3.4)
Her 6.6.4 sorusuna `kazanim` alanı koy: B1-B3'te "6.3.3", B4'te "6.3.4". Paralelkenar ailesinde köşegenler birbirini ortalar; dikdörtgen ve karede köşegen uzunlukları eşit; eşkenar dörtgen ve karede köşegenler dik kesişir. Üçgende iç açı toplamı ve dış açı, dörtgende $360^\circ$, paralelkenarda karşılıklı/ardışık açılar biliniyor. Yamuğun köşegen özelliği SORULMAZ.
Hatalar: her paralelkenarda köşegenleri eşit ya da dik sanma; köşegenin yarısı ile bütününü karıştırma; "dik + ortalayan" için hemen kare deme; köşegenin açıyı ikiye böldüğünü her dörtgende varsayma.
- B1 | z 1,1,1,1 | Köşegen özelliğinden dörtgeni tanıma; yarım köşegenden bütün köşegen.
- B2 | z 2,2,2,2 | İki çubuk/ip orta noktalarından birleştirilince oluşan dörtgen; köşegen parçalarıyla çevre (üçgenin kenarları verilmiş); önerme.
- B3 | z 2,3,3,3 | Köşegen özelliklerini birleştirme; koşullardan hangisi yeterli/eksik; kareli zeminde köşe tamamlama ("kareli").
- B4 | z 2,2,3,3,3,3 | Üçgen, yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, karenin iç içe/yan yana geldiği açı problemleri; kâğıt katlama; gerçek yaşam. Eşkenar dörtgende köşegen dikliği + üçgen toplamı kullanılabilir.
## Genel tekrar: 40 soru, HEPSİ en az iki konuyu birleştirir
`tip` "H1", "H2"...; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (asıl dahil, en az 2). Yapay yan yana koyma değil: ikinci bilgi, birincisi olmadan kullanılamasın. Zorluk toplamı: 13 tane 1, 19 tane 2, 8 tane 3 (kolayda iki konu birer kısa adım). Bağlamlar çeşitli olsun, aynı kurgu ikinci kez kullanılmasın. Asıl konuya göre sayılar:
6.1.1 çarpan-kat (2); 6.1.2 bölünebilme (3); 6.1.3 asal (2); 6.1.4 ortak bölen/kat, aralarında asal (3); 6.2.1 veri türü (2); 6.2.2 araştırma, sıklık tablosu, sütun/nokta grafiği (3); 6.2.3 ortalama, ortanca, tepe değer, açıklık (4); 6.2.4 kök-yaprak (3); 6.2.5 hatalı/yanlı yorum (3); 6.3.1 deneysel olasılık (2); 6.3.2 göreli sıklık ve tahmin (2); 6.3.3 olasılık değerini yorumlama (2); 6.4.1 kesir-ondalık-yüzde problemi (4); 6.4.2 ondalık çözümleme (1); 6.4.3 kesir-bölme, devirli (2); 6.4.4 uzunluk (2).
SINIR: en büyük ortak bölen/en küçük ortak kat açık adıyla; bölünebilme yalnız 2,3,4,5,6,9,10; iki olayın "ve/veya"sı yok; geometri konuları genel tekrara girmez; asal çarpanlar $2\cdot2\cdot3$ gibi yazılır.
''')}

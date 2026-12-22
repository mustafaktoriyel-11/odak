SEC=('8-0134','8-0158','7-0232')
G=r'''SINIR (hepsi): negatif sayı, üslü gösterim, karekök YOK. Harfli denklem kurma/çözme YOK (değişken konusu bu soruların günlerinde yeni başlıyor): bilinmeyen, tersten işlem ya da "eş parça" düşüncesiyle bulunur; $x$ yalnız aranan açının/uzunluğun ADI olabilir ($2x$, $x+10$ YAZMA). İkizkenar ya da eşkenar üçgenin açıları, benzerlik, Pisagor, paralelkenar/üçgen/yamuk ALANI, çember, "karşı durumlu açı" ve "iç yan açı" adları, köşegenin açıortay olması, algoritma ve örüntü kuralı YOK. "Yamuk" için tanım tartışmasına (paralelkenar da yamuk mudur) girme; ikizkenar/dik yamuk adı yok. "Uçurtma", "deltoid" adı yok.
Geometri şekli gerçek ölçülerle çizilir; şekildeki değer kökte yinelenmez; şekil cevabı ELE VERMEZ (aranan değeri, "eşit" işaretini koyma). Köşegen ya da parça uzunluğunda ölçünün HANGİ parçaya ait olduğu tartışmalıysa ölçüyü köke yaz ($AO=7$ cm gibi), şekle değil. Verilen uzunluklar mümkün olsun (üçgen eşitsizliğini Python'la denetle).
Bu, aynı konuların İKİNCİ partisidir: "ZATEN VAR" listesini önce baştan sona oku; aynı şekil + aynı soru, sayısı değişmiş biçimde yazılırsa soru atılır. Her tip için önerilen yeni kurguları kullan, kendin de yeni kurgu bul.
'''
L={
'A':(['6.6.1','6.6.2','6.6.3','6.6.4'],'# Tip listesi A: 6. sınıf geometri, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 36\'sında şekil olsun ("paralel", "geo", "kareli", "tablo").\n'+G+r'''
Ön bilgi: ters, komşu, tümler, bütünler açılar; dar/dik/geniş açı; dikdörtgen ve karenin özellikleri.
## 6.6.1 İki paralel doğru ve kesen (yöndeş, iç ters, dış ters)
SINIR: burada üçgen/dörtgen iç açı toplamı KULLANILMAZ.
Hatalar: eş yerine bütünler alma ya da tersi; yöndeş ile iç tersi karıştırma; paralel olmayan doğrularda da eşitlik kullanma; tek açıyı bulunca durma.
- A1 | z 1,1,1 | Yeni kurgular: harf içinde iç ters/yöndeş arama (Z, F, N, E, H harflerinin çizgileri; paralellik kökte söylenir), tarif edilen konumdan açı türü ("ikisi de paralel doğruların dışında, kesenin farklı yanında"), verilen açı çiftlerinden türü FARKLI olan.
- A2 | z 2,2,2,2,2 | Üç paralel doğru ve bir kesen; bir açının yöndeşinin tersinin ölçüsü gibi zincir; toplamları verilen iç ters iki açıdan geniş açı; ölçüsü verilen açı çiftlerinden hangisi paralelliği GÖSTERMEZ; günlük nesne (makas asansör, panjur, ütü masası, çit).
- A3 | z 3,3 | Paralel iki aynadan/bilardo bandından eş açıyla yansıma (kural kökte verilir); üç köşeli kırık çizgi ya da köşesi paralellerin DIŞINDA kalan kırık çizgi (yardımcı paralel).
## 6.6.2 Üçgenin açıları
İç açılar toplamı $180^\circ$; dış açı = komşu olmayan iki iç açının toplamı; dış açılar toplamı $360^\circ$.
Hatalar: toplamı $360^\circ$ alma; dış açıyı iç açı sanma; dış açı için komşu iç açıyı katma; tek açıyı bulunca durma.
- A4 | z 1,1,1,1 | Üç köşesi yırtılıp yan yana konan kâğıt üçgen; iki iç açının toplamından üçüncü köşedeki dış açı; "bir üçgende en çok kaç geniş açı olur" türü muhakeme; ölçüm yapan öğrencilerden hangisi yanlış ölçmüştür.
- A5 | z 2,2,2,2,2,2,2 | Kesir/oranla verilen açılar (eş parça); iki dış açıdan üçüncü dış açı; bir köşeden çizilen parça ile ayrılan iki üçgen (alttaki açılar verilir, tepe istenir); rampa, çatı makası, gönye ikilisi (30-60-90 ve 45-45-90 gönyelerin açıları KÖKTE verilir) üst üste konması; öğrencinin çözümündeki hatayı bulma; açılardan birinin en çok/en az tam sayı değeri; iki üçgenin yan yana gelmesi.
- A6 | z 3,3,3 | Üçgenin içindeki bir noktadan iki köşeye çizilen parçalar; beş köşeli yıldızın iki üçgenine dış açı uygulama; yön/rota sorusu (dönüş açıları dış açıdır); açılar tam sayı ve koşullu, kaç farklı üçgen.
## 6.6.3 Yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, kare (kenar ve açı; köşegen YOK)
İç açı toplamı $360^\circ$; yamukta paralel kenarlar arasındaki ardışık açılar bütünler; paralelkenarda karşılıklı açılar eş, ardışıklar bütünler, karşılıklı kenarlar eş.
Hatalar: yamukta karşılıklı açıları eş sanma; ardışık açıları eş sanma; her eşkenar dörtgeni kare sanma; toplamı $180^\circ$ alma; çevrede iki kenarı unutma.
- A7 | z 1,1,1,1,1 | Açı üçlüsünden dördüncü; "hangisi kesinlikle doğru/her zaman" özellik tanıma; çevreden kenar; verilen dört açı ölçüsünden paralelkenar olabilecek olan; çubuklardan (uzunluk listesi) paralelkenar kurma.
- A8 | z 2,2,2,2,2,2,2 | İki eş paralelkenarın yan yana/üst üste konması ve yeni şeklin çevresi; ortak kenarlı kare + eşkenar dörtgen çevresi; akış/"evet-hayır" sorularıyla dörtgen bulma; dört önermeden kaçı doğru; esneyen çerçeve (kenarlar aynı, açı değişiyor: ne değişmez); yamuğun iki açısı arasındaki fark; kareli zeminde dördüncü köşe ("kareli").
- A9 | z 3,3 | Eşkenar dörtgenlerden oluşan kenar süsü (n parça, çevre); paralelkenar içine kenarlara paralel çizilen doğrularla oluşan küçük şekiller.
## 6.6.4 Köşegen (kazanım 6.3.3) ve açı problemleri (kazanım 6.3.4)
Her 6.6.4 sorusuna `kazanim` alanı koy: A10-A11'de "6.3.3", A12-A14'te "6.3.4". Paralelkenar ailesinde köşegenler birbirini ortalar; dikdörtgen ve karede köşegenler eşit; eşkenar dörtgen ve karede dik kesişir. Yamuğun köşegen özelliği SORULMAZ.
Hatalar: her paralelkenarda köşegenleri eşit ya da dik sanma; yarım ile bütün köşegeni karıştırma; dik kesişince hemen kare deme.
- A10 | z 1,1,1 | Köşegen bilgisi yanlış verilen kart/öğrenci iddiası; dört parça uzunluğundan ($AO,BO,CO,DO$) dörtgen türü; özellik tablosunda hatalı hücre.
- A11 | z 2,2,2,3 | Kapı/pencere çerçevesinin dik açılı olduğunu köşegenle denetleme; bir köşegeni ve çevresi verilen dörtgende küçük üçgenin çevresi; köşegen parçalarının toplamı/farkı; köşegenlerin oluşturduğu iki komşu küçük üçgenin çevre farkı.
- A12 | z 1,1 | Tek şekilde iki kısa adım (dikdörtgende köşegenle kenar arasındaki açı; paralelkenarda bir kenarın uzantısı).
- A13 | z 2,2,2,2,2,2 | Yan yana kare + üçgen, yamuk + üçgen, paralelkenar + dikdörtgen; bayrak, raf, köprü ayağı, pencere kepengi gibi gerçek durum; kâğıt şeridi katlama (şeridin kenarları paralel).
- A14 | z 3,3,3 | Paralelkenar içinden iki köşeden çizilen parçaların kesişmesi; eğik duran dikdörtgen ve yatay zemin; üst üste binmiş iki şerit.
'''),
'B':(['harman','6.1.1','6.1.2','6.1.3','6.1.4','6.2.1','6.2.2','6.2.3','6.2.4','6.2.5','6.3.1','6.3.2','6.3.3','6.4.1','6.4.2','6.4.3','6.4.4','6.6.1','6.6.2','6.6.3','6.6.4'],'# Tip listesi B: 6. sınıf karma tekrar, 56 soru, HEPSİ en az iki konuyu birleştirir. "z" sütunundaki her sayı bir soru demektir. En az 28\'inde şekil/tablo/grafik olsun.\n'+G+r'''
Her soruda: `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (asıl dahil, en az 2). Yapay yan yana koyma değil: ikinci bilgi, birincisi olmadan kullanılamasın. Kolayda iki konu birer kısa adım. Bağlamlar çeşitli olsun, aynı kurguyu ikinci kez kullanma.
SINIR: "en büyük ortak bölen/en küçük ortak kat" açık adıyla; bölünebilme yalnız 2,3,4,5,6,9,10; iki olayın "ve/veya"sı yok; asal çarpanlar $2\cdot2\cdot3$ gibi yazılır. Olasılık YALNIZ yapılmış deneyin göreli sıklığı/deneysel olasılıktır; eş olasılıklı kuramsal hesap ("torbada 3 kırmızı var, olasılık kaçtır") YAZMA. Çözümde eşitlik kurma, eş parça ya da ters işlem kullan.
## Konular (kimlikler)
6.1.1 çarpan-kat; 6.1.2 bölünebilme; 6.1.3 asal, asal çarpan; 6.1.4 ortak bölen/kat, aralarında asal; 6.2.1 kategorik/nicel kesikli veri; 6.2.2 araştırma, sıklık tablosu, sütun/nokta grafiği; 6.2.3 ortalama, ortanca, tepe değer, açıklık; 6.2.4 kök-yaprak; 6.2.5 hatalı/yanlı yorum; 6.3.1 deneysel olasılık; 6.3.2 göreli sıklık ve tahmin; 6.3.3 olasılık değerini yorumlama; 6.4.1 kesir-ondalık-yüzde problemi; 6.4.2 ondalık çözümleme; 6.4.3 kesir-bölme, devirli ondalık; 6.4.4 uzunluk birimleri; 6.6.1 paralel doğrular ve kesen (yöndeş, iç ters, dış ters); 6.6.2 üçgenin iç ve dış açıları; 6.6.3 yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, kare: kenar ve açı; 6.6.4 bu dörtgenlerde köşegen.
## Geometri + 1. dönem: 30 soru (asıl konu geometri)
İkinci konu her zaman 6.1.*, 6.2.*, 6.3.* ya da 6.4.*'ten gelsin ve dağılsın (en çok 9'unda 6.4.1).
- B1 | z 1,1,2,2,3 | konu 6.6.1. Ör. açı ölçüsü bölünebilme/asal koşuluyla belirlenir; yüzdeyle küçülen açı; bir kesenin sekiz açı ölçüsünden oluşan verinin ortancası.
- B2 | z 1,1,2,2,2,2,3,3 | konu 6.6.2. Ör. açılar asal sayı; açıların ortalaması; açılar kesirle ya da ondalıkla verilmiş; ölçülen üçgenlerin türlerinin sıklık tablosu ve göreli sıklığı; ortak bölen koşullu açılar.
- B3 | z 1,1,1,2,2,2,2,2,3,3 | konu 6.6.3. Ör. çevre + uzunluk birimi dönüştürme; kenarlar doğal sayı ve çevre verilmiş, kaç farklı dörtgen (çarpan); kenarları ortak kat ile döşeme; kenarın yüzdeyle uzaması; dörtgen türlerinin sütun grafiği.
- B4 | z 1,1,2,2,2,2,3 | konu 6.6.4. `kazanim` alanı KOYMA. Ör. köşegen uzunluğu ondalık/kesirli; köşegen parçaları için ortak bölen; köşegen ölçümlerinin tablosundan ortalama ya da tür sıklığı.
## 1. dönem harmanı: 26 soru (geometri yok)
Asıl konuya göre: 6.1.1 (2), 6.1.2 (2), 6.1.3 (1), 6.1.4 (2), 6.2.1 (1), 6.2.2 (2), 6.2.3 (3), 6.2.4 (2), 6.2.5 (2), 6.3.1 (1), 6.3.2 (2), 6.3.3 (1), 6.4.1 (2), 6.4.2 (1), 6.4.3 (1), 6.4.4 (1).
- B5 | z 1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3 | yukarıdaki sayılara göre; asıl konu başına kolay/orta/zor karışsın.
''')}

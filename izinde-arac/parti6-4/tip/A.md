# Tip listesi A: 6. sınıf geometri, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 36'sında şekil olsun ("paralel", "geo", "kareli", "tablo").
SINIR (hepsi): negatif sayı, üslü gösterim, karekök YOK. Harfli denklem kurma/çözme YOK (değişken konusu bu soruların günlerinde yeni başlıyor): bilinmeyen, tersten işlem ya da "eş parça" düşüncesiyle bulunur; $x$ yalnız aranan açının/uzunluğun ADI olabilir ($2x$, $x+10$ YAZMA). İkizkenar ya da eşkenar üçgenin açıları, benzerlik, Pisagor, paralelkenar/üçgen/yamuk ALANI, çember, "karşı durumlu açı" ve "iç yan açı" adları, köşegenin açıortay olması, algoritma ve örüntü kuralı YOK. "Yamuk" için tanım tartışmasına (paralelkenar da yamuk mudur) girme; ikizkenar/dik yamuk adı yok. "Uçurtma", "deltoid" adı yok.
Geometri şekli gerçek ölçülerle çizilir; şekildeki değer kökte yinelenmez; şekil cevabı ELE VERMEZ (aranan değeri, "eşit" işaretini koyma). Köşegen ya da parça uzunluğunda ölçünün HANGİ parçaya ait olduğu tartışmalıysa ölçüyü köke yaz ($AO=7$ cm gibi), şekle değil. Verilen uzunluklar mümkün olsun (üçgen eşitsizliğini Python'la denetle).
Bu, aynı konuların İKİNCİ partisidir: "ZATEN VAR" listesini önce baştan sona oku; aynı şekil + aynı soru, sayısı değişmiş biçimde yazılırsa soru atılır. Her tip için önerilen yeni kurguları kullan, kendin de yeni kurgu bul.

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

## ZATEN VAR (bunlara benzer yazma)
- Şekilde $d \parallel l$ olup $k$ doğrusu bu doğruları kesmektedir. Aşağıdaki numaralı açı çiftlerinden hangisi yöndeş açılardır?
- Şekilde $d \parallel l$ ve $k$ kesendir. $3$ ve $5$ numaralı açılar hangi tür açı çiftidir?
- Şekilde $d \parallel l$ olduğuna göre $x$ açısı kaç derecedir?
- Birbirine paralel $d$ ve $l$ doğrularını bir $k$ doğrusu kesiyor. $d$ üzerinde oluşan dar açılardan biri $47^\circ$ olduğuna göre $l$ üzerinde oluşan geniş açılardan biri
- Şekilde $d \parallel l$ ve $k$ kesendir. $2$ numaralı açının dış ters açısı kaç numaralı açıdır?
- Şekilde $d \parallel l$'dir. Oluşan $8$ açı içinde, ölçüsü yazılı açının kendisi DIŞINDA, ona eş kaç açı daha vardır?
- $d$ ve $l$ doğruları paraleldir. Bunları kesen $k$ doğrusu $d$ doğrusuna diktir. $k$ ile bu iki doğrunun oluşturduğu açılardan kaç tanesi dik açıdır?
- Şekildeki $d$ ve $l$ doğruları birbirine paraleldir. $x$ kaç derecedir?
- Şekilde $d \parallel l$'dir. $x$ ile $y$ açılarının ölçüleri arasındaki fark kaç derecedir?
- $d \parallel l$ olan iki doğruyu $k$ doğrusu kesiyor. $d$ üzerinde oluşan açılardan biri $108^\circ$'dir. $l$ üzerinde oluşan dört açıdan kaç tanesi $72^\circ$'dir?
- Birbirine paralel iki tren rayını düz bir yol kesiyor. Yolun birinci rayla yaptığı komşu iki açıdan geniş olanı, dar olanının $3$ katıdır. Yolun ikinci rayla yaptığı dar 
- Bir otoparkta park çizgileri birbirine paraleldir ve düz kaldırım kenarı hepsini keser. Bir çizginin kaldırımla yaptığı komşu iki açıdan geniş olanı, dar olanından $36^\c
- Şekilde paralel iki caddeyi ($d$ ve $l$) iki düz sokak ($k$ ve $m$) kesiyor. $x+y$ kaç derecedir?
- Bir merdivenin basamakları birbirine paraleldir, düz yan kolu hepsini keser. Bir basamakla kol arasındaki komşu iki açıdan küçüğünün ölçüsü, büyüğünün ölçüsünün $\dfrac{4
- Şekilde $d \parallel l$'dir. Can, “Yazılı açı ile $x$ iç ters açılardır. İç ters açıların toplamı $180^\circ$ olduğundan $x=76^\circ$ olur.” diyor. Can'ın hatasını hangis
- Bir $k$ doğrusu $a$, $b$ ve $c$ doğrularını kesiyor. Kesişimlerde $a$ için sağ üstteki açı $73^\circ$, $b$ için sağ alttaki açı $107^\circ$, $c$ için sol üstteki açı $73^
- Şekilde $d \parallel l$'dir. $APB$ açısının ölçüsü olan $x$ kaç derecedir?
- Şekilde $d \parallel l$'dir. $BP$ doğru parçasının $l$ doğrusuyla yaptığı $x$ açısı kaç derecedir?
- Şekilde $d$, $e$ ve $f$ doğruları paraleldir. $k$ ve $m$ doğruları $e$ üzerindeki $P$ noktasında kesişiyor. $x$ açısı kaç derecedir?
- Şekilde $d \parallel l$ olup $A$ ile $B$ noktaları $P$ ve $Q$ köşelerinden geçen kırık bir çizgiyle birleştirilmiştir. $x$ açısı kaç derecedir?
- Şekildeki $ABC$ üçgeninde $x$ açısı kaç derecedir?
- Şekildeki dik üçgende $x$ açısı kaç derecedir?
- Şekilde $A$, $B$ ve $D$ noktaları doğrusaldır. $x$ açısı kaç derecedir?
- Aşağıdaki açı ölçüsü üçlülerinden hangisi bir üçgenin iç açıları olabilir?
- Bir üçgenin bir köşesindeki iç açısı $83^\circ$'dir. Aynı köşedeki dış açısı kaç derecedir?
- Bir üçgenin ikinci açısı birinci açısının $2$ katı, üçüncü açısı birinci açısının $3$ katıdır. Bu üçgenin en büyük açısı kaç derecedir?
- Şekildeki $ABC$ üçgeninde $A$ açısı $B$ açısından $14^\circ$ büyüktür. $x$ açısı kaç derecedir?
- Şekilde $A$, $B$ ve $D$ doğrusaldır. $ABC$ üçgeninde $C$ açısı $x$ açısının $2$ katıdır. $x$ kaç derecedir?
- Bir üçgenin iki köşesindeki dış açıları $143^\circ$ ve $127^\circ$'dir. Bu üçgen açılarına göre hangi türdendir?
- Şekilde $C$ noktasından geçen $d$ doğrusu $AB$'ye paraleldir. $x$ açısı kaç derecedir?
- Şekilde $AD$ ve $BE$ doğru parçaları $C$ noktasında kesişiyor. $x$ açısı kaç derecedir?
- Şekilde $ABC$ üçgeninin her köşesinde birer dış açı gösterilmiştir. $x$ açısı kaç derecedir?
- Şekilde $d \parallel l$; $B$ ve $C$ noktaları $l$ üzerinde, $A$ noktası $d$ üzerindedir. $x$ açısı kaç derecedir?
- Şekilde $d \parallel l$'dir. $AD$ ve $BC$ doğru parçaları $P$ noktasında kesişiyor. $x$ açısı kaç derecedir?
- Şekilde $D$ noktası $BC$ kenarı üzerindedir. $x$ açısı kaç derecedir?
- Bir üçgenin bir açısı, diğer iki açısının toplamına eşittir. Açılarından biri $34^\circ$ olduğuna göre en büyük açısı ile en küçük açısının farkı kaç derecedir?
- $ABC$ üçgeni biçimindeki kâğıt $DE$ boyunca katlanınca $A$ köşesi $A'$ noktasına geliyor. Kesikli çizgiler kâğıdın eski yerini gösteriyor. $x$ açısı kaç derecedir?
- Karşılıklı kenarları paralel, dört kenarı eş ve bir açısı $70^\circ$ olan şekil hangisidir?
- Şekildeki $ABCD$ paralelkenarında $x$ açısı kaç derecedir?
- Çevresi $52$ cm olan bir eşkenar dörtgenin bir kenarı kaç cm'dir?
- Şekildeki $ABCD$ paralelkenarının çevresi kaç cm'dir?
- Şekildeki $ABCD$ yamuğunda $AB \parallel DC$'dir. $x$ açısı kaç derecedir?
- Dörtgenlerle ilgili aşağıdaki ifadelerden hangisi YANLIŞTIR?
- Çevresi $46$ cm olan bir paralelkenarın uzun kenarı, kısa kenarından $5$ cm uzundur. Uzun kenar kaç cm'dir?
- Bir eşkenar dörtgende ardışık iki açıdan birinin ölçüsü diğerinin $5$ katıdır. Küçük açı kaç derecedir?
- Şekildeki $ABCD$ yamuğunda $AB \parallel DC$'dir. $C$ açısı, $B$ açısının $3$ katından $20^\circ$ eksiktir. $x$ açısı kaç derecedir?
- Şekildeki $ABCD$ dikdörtgeninde $E$ noktası $DC$ kenarı üzerindedir. $x$ açısı kaç derecedir?
- Şekildeki $ABCD$ paralelkenarında $E$ noktası $DC$ kenarı üzerindedir. $x$ açısı kaç derecedir?
- Bir zemin süsünde bir kare karo ile üç eşkenar dörtgen karo bir noktada boşluksuz ve üst üste binmeden birleşiyor. Alttaki iki karonun bu noktadaki açıları eştir. $x$ açı
- Üst tabla kenarları sırasıyla $60$ cm (kısa paralel kenar), $120$ cm (uzun paralel kenar), $60$ cm ve $60$ cm olan yamuk biçimli üç eş masa, ortadaki ters çevrilip şekild
- Şekildeki paralelkenar biçimli kâğıttan $ADH$ üçgeni $DH$ boyunca kesiliyor ve $AD$ kenarı $BC$ ile çakışacak biçimde sağa yapıştırılıyor. Oluşan dikdörtgenin çevresi, pa
- Bir paralelkenarın kare olduğunu kesin söylemek için aşağıdaki bilgilerden hangisi yeterlidir?
- Şekildeki $ABCD$ yamuğunda $AB \parallel DC$'dir. $AB$ üzerindeki $E$ noktası için $CE \parallel AD$ veriliyor. $x$ açısı kaç derecedir?
- $ABCD$ dikdörtgeni biçimindeki kâğıdın $B$ köşesi $EF$ boyunca katlanınca $B'$ noktasına geliyor. Kesikli çizgiler köşenin eski yerini gösteriyor. $x$ açısı kaç derecedir
- Aşağıdaki dörtgenlerden hangisinin köşegenleri birbirini her zaman ortalar, uzunlukları ise farklı olabilir?
- Şekildeki $ABCD$ paralelkenarında köşegenler $O$ noktasında kesişiyor. $AO=7$ cm ve $BO=4$ cm olduğuna göre $AC$ ve $BD$ köşegenlerinin uzunlukları toplamı kaç cm'dir?
- Şekildeki $ABCD$ dikdörtgeninde köşegenler $O$ noktasında kesişiyor. $AO=6$ cm olduğuna göre $BD$ köşegeni kaç cm'dir?
- Bir $ABCD$ dörtgeninin köşegenleri $O$ noktasında kesişiyor. Yapılan ölçümler tabloda verilmiştir. Bu dörtgen aşağıdakilerden hangisidir?
- Şekildeki iki çubuk, orta noktalarından birbirine dik olacak biçimde tutturuluyor. Uçları birleştirilince bir kare oluşması için uzun çubuğun her iki ucundan eşit olarak 
- Şekildeki $ABCD$ paralelkenarında $AC=18$ cm, $BD=12$ cm'dir ve köşegenler $O$ noktasında kesişiyor. Buna göre $AOB$ üçgeninin çevresi kaç cm'dir?
- Şekildeki $ABCD$ dikdörtgeninde köşegenler $O$ noktasında kesişiyor. $AOD$ üçgeninin çevresi $31$ cm olduğuna göre $AC$ kaç cm'dir?
- Şekildeki gibi iki ip orta noktalarından birbirine bağlanıp gergin tutuluyor ve uçları sırayla birleştiriliyor. Oluşan dörtgenle ilgili aşağıdakilerden hangisi YANLIŞTIR?
- Kareli zeminde $A$, $B$, $C$ noktaları veriliyor. Köşeleri sırasıyla $A$, $B$, $C$, $D$ olan dörtgenin köşegenleri birbirini ortaladığına göre $D$ köşesi hangi noktadır?
- $ABCD$ paralelkenarında köşegenler $O$ noktasında kesişiyor ve uzunlukları toplamı $28$ cm'dir. $AOB$ üçgeninin çevresi $26$ cm, $BOC$ üçgeninin çevresi $22$ cm olduğuna 
- Bir paralelkenarın köşegenleri için I. Uzunlukları eşittir. II. Dik kesişirler. III. Birbirini ortalarlar. bilgileri veriliyor. Paralelkenarın kare olduğunu göstermek içi
- Dikdörtgen biçimindeki bir bahçenin köşeden köşeye uzanan iki düz yolu birbirini dik kesiyor. Bahçenin bir kenarı $12$ m olduğuna göre bahçenin çevresine $3$ sıra tel çek
- Şekildeki $ABCD$ eşkenar dörtgeninde köşegenler $O$ noktasında kesişiyor. Buna göre $x$ ile gösterilen $BAC$ açısı kaç derecedir?
- Şekildeki $ABCD$ yamuğunda $AB$ kenarı $DC$ kenarına paraleldir. Verilenlere göre $x$ ile gösterilen $ADB$ açısı kaç derecedir?
- Şekildeki $ABCD$ paralelkenarında $DH$ doğru parçası $AB$ kenarına diktir. $x$ ile gösterilen $ABC$ açısı kaç derecedir?
- Şekildeki $ABCD$ paralelkenarında $A$, $E$, $F$ noktaları ile $B$, $C$, $F$ noktaları doğrusaldır. $E$ noktası $DC$ kenarı üzerindedir. $x$ açısı kaç derecedir?
- Şekildeki $ABCD$ paralelkenarında $E$ noktası $DC$ kenarı üzerindedir. Verilenlere göre $x$ ile gösterilen $AEB$ açısı kaç derecedir?
- Şekildeki $ABCD$ eşkenar dörtgeninde köşegenler $O$ noktasında kesişiyor ve $E$ noktası $OB$ üzerindedir. Buna göre $x$ ile gösterilen $OAE$ açısı kaç derecedir?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "$A$ makinesi her $12$ dakikada, $B$ makinesi her $18$ dakikada bir sinyal verir. Belirli bir anda $A$'nın son sinyalinin üzerinden $4$ dakika, $B$'nin son sinyalinin üzerinden $10$ dakika geçmiştir. Bu andan itibaren $100$ dakika içinde ($100.$ dakika dahil) iki makine kaç kez aynı anda sinyal verir?", "o": ["4", "3", "2", "5"], "dogru": "3", "hata": ["$100\\div36$ sonucunu yukarı yuvarlayıp ($3$) başlangıç anını da ekleyerek $4$ bulur.", "DOĞRU", "İlk ortak sinyali ($8.$ dakika) atlar, yalnız $36$'nın katlarını ($36$ ve $72$) sayar.", "Yalnız $B$ makinesine bakar ($100\\div18$ işleminin tam kısmı $5$)."], "a": "$A$ $12-4=8$, $B$ $18-10=8$ dakika sonra sinyal verir; ilk ortak sinyal $8.$ dakikadadır. Sonra ortak sinyaller $12$ ve $18$'in en küçük ortak katı olan $36$ dakikada bir gelir: $8,\\ 44,\\ 80$ ($116>100$). Toplam $3$ kez."}
{"s": "Bir torbada yalnızca sarı, yeşil ve kırmızı toplam 12 top vardır. Her renkten en az bir top vardır. Sarı top sayısı yeşil top sayısından, yeşil top sayısı kırmızı top sayısından fazladır. Torbada en çok kaç sarı top olabilir?", "o": ["11", "10", "8", "9"], "dogru": "9", "hata": ["Yeşil topun hiç olmayabileceğini düşünmüş.", "Yeşilin kırmızıdan fazla olması koşulunu atlayıp ikisini 1 almış.", "Yeşili kırmızıdan 2 fazla alarak gereğinden fazla top ayırmış.", "DOĞRU"], "a": "Sarı en çok olsun diye diğerleri en az olmalı: kırmızı 1, yeşil 2. Sarı $12-1-2=9$ olur; $9>2>1$ koşulu sağlanır."}
{"s": "Bozuk bir musluk her saniye $1$ damla su damlatmaktadır. $20$ damla suyun hacmi $1$ mL olduğuna göre bu musluktan bir günde kaç litre su boşa akar?", "o": ["$4\\,320$", "$432$", "$4{,}32$", "$43{,}2$"], "dogru": "$4{,}32$", "hata": ["Sonucu mL olarak bırakır, litreye çevirmez.", "$1$ litreyi $10$ mL sanır.", "DOĞRU", "$1$ litreyi $100$ mL sanır."], "a": "Bir günde $24\\cdot60\\cdot60=86\\,400$ damla akar. $86\\,400\\div20=4\\,320$ mL su eder. $1$ litre $1\\,000$ mL olduğundan $4\\,320$ mL $=4{,}32$ litredir."}

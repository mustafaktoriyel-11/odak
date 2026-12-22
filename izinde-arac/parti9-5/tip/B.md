# Tip listesi B: 9. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 36'sında şekil olsun.
SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon, dizi/toplam sembolü, olasılık hesabı YOK.
Ek kurallar (önceki partilerde çıkan hatalar):
- Her soruyu Python'da veriden GERÇEKTEN hesapla; yanlış şıkkın sayısı, hata cümlesindeki yanlışı yapınca çıkan sayı olsun.
- Şekil cevabı göstermesin; şekildeki değer köke yinelenmesin. Uzun veri listesini köke değil tabloya ya da grafiğe koy.
- Aynı düşünceyi iki soruda yineleme; aynı veri kümesini ya da aynı kök kalıbını yeniden kullanma. Her soru başka cümleyle başlasın. Bağlamlar çeşitli ve gerçekçi olsun (spor, ulaşım, sağlık, hava, üretim, okul; hepsi "sınav puanı" olmasın), alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın. Sözel şıklarda tek doğru, tartışmasız doğru olsun; "en iyi/en uygun" sorularında öbür dördü açık bir nedenle yanlış olsun.
İSTATİSTİK TANIMLARI (hep böyle kullan):
- Ortanca: sıralı verinin ortasındaki değer; veri sayısı çiftse ortadaki iki değerin ortalaması. Tepe değer: en çok yinelenen değer. Açıklık: en büyük eksi en küçük.
- Alt çeyrek $Ç_1$: sıralı verinin alt yarısının ortancası; üst çeyrek $Ç_3$: üst yarısının ortancası; çeyrekler açıklığı $Ç_3-Ç_1$. Çeyrek hesabı isteyen her soruda VERİ SAYISI ÇİFT olsun. Formülde "Ç" kullanma: çeyrekleri kökte sözcükle yaz.
- Histogramda gruplar eşit genişliktedir; her grupta sol uç dâhil, sağ uç dâhil değil. Buna bağlı soruda kökte yaz.
- Kutu grafiği: en küçük, alt çeyrek, ortanca, üst çeyrek, en büyük değer. Kutu grafiğinden ortalama ve veri sayısı OKUNAMAZ; "her bölümde verilerin yaklaşık dörtte biri" bulunur. Tam sayı isteyen soruda veriler birbirinden farklı ve sayıları 4'ün katı desin.
- Standart sapma FORMÜLLE HESAPLANMAZ (resmî sınır): değeri hazır verilir ya da "ortalamadan uzaklıklara bakarak" karşılaştırılır.
SINIR (9.6.1): Var: nokta grafiği, histogram, kutu grafiği; aritmetik ortalama, ortanca, tepe değer, açıklık, çeyrekler açıklığı, standart sapma (kavram); araştırma sorusu, evren, örneklem, değişebilirlik. YOK: standart sapma/varyans formülü ve hesabı, ortalama mutlak sapma, kök-yaprak, "aykırı değer", "çarpık/simetrik dağılım", yüzdelik, normal dağılım, tabakalı/küme/sistematik örnekleme adları, histogramda grup genişliği formülü, iki değişken arasındaki ilişki, OLASILIK. "Çarpıklık" gerekiyorsa "bir uçtaki çok büyük değer" de.

Algoritma sorularında: adımlar "kod" ya da "akis" şeklinde olsun, kökte yinelenmesin; dil "n sayısını al", "T ← 0", "n > 0 olduğu sürece tekrarla:", "Eğer ... ise ...", "değilse ...", "T değerini yaz"; programlama sözcüğü (print, while, mod, %, ==, dizi) YOK; kökte "(← : sağdaki değer soldakine yazılır.)" açıklaması; algoritma sonlansın, elle yürütme en çok 7 tur; giriş kümesi açık olsun. Akış şemasında her karardan "Evet" ve "Hayır" çıksın.
## 9.6.1 Standart sapma (12 soru) | `konu` "9.6.1", `kazanim` "9.6.1-4"
Hatalar: ortalaması büyük olanın standart sapmasını büyük sanma; açıklıkları eşit olanların standart sapmalarını eşit sanma; her veriye sayı eklenince artar sanma; 0 standart sapmayı "ortalama 0" sanma; küçük standart sapmayı "daha iyi sonuç" sanma.
- S1 | z 1,1,2 | Anlam: standart sapması 0 olan veri; ortalamadan uzaklık; değer hazır verilince ne söylenir.
- S2 | z 1,2,2,3 | Grafikten karşılaştırma ("noktalar", "histogram", tablo): ortalaması aynı olan verilerden hangisinin standart sapması daha büyük/küçük; açıklık aynı ama yayılma farklı. Fark gözle açık olsun, kodla da denetle.
- S3 | z 1,2 | Her değere aynı sayının eklenmesi, bir verinin ortalamaya yaklaştırılması ya da uzaklaştırılması.
- S4 | z 2,2,3 | Ortalama ve standart sapma birlikte verilen seçenekler arasında ölçüte göre karar (makine, sporcu, ulaşım); "ortalama ± bir standart sapma" aralığını verilen tanımla kullanma.
## 9.6.1 Karşılaştırma ve karar (10 soru) | `konu` "9.6.1", `kazanim` "9.6.1-5"
- D1 | z 1,2,2 | İki/üç kutu grafiğinin karşılaştırılması ("kutu"): ortanca, orta yarının yayılması, kesin doğru cümle.
- D2 | z 1,2,3 | İki nokta grafiği ya da iki histogramın karşılaştırılması; farklı sayıda verisi olan gruplarda oranla karşılaştırma.
- D3 | z 1,2 | Araştırma sorusuna uygun grafik ve özet seçimi.
- D4 | z 2,3 | Veriye dayalı karar: verilen özet ölçülerden hangi sonuç çıkar, hangisi verinin ötesine geçer.
## 9.5.1 Algoritma, ikinci tur (8 soru) | `konu` "9.5.1"
- K1 | z 1,2,2 | "kod" yürütme ya da boş satır tamamlama; yeni düşünceler (rakamları işleyen, iki sayacı birlikte değiştiren, hedefe ulaşınca duran).
- K2 | z 1,2,3 | "akis": çok çıkışlı şema, hangi girişler aynı çıktıyı verir, ücret/tarife kuralını şemaya çevirme.
- K3 | z 2,3 | "cizge" (en kısa yol, bütün yolları kodla denetle, tek olsun) ya da ikili sistem/şifreleme.
## 9.5.2 Mantık bağlaçları, ikinci tur (8 soru) | `konu` "9.5.2", `kazanim` "9.5.3"
"veya": en az biri; "ya da": yalnız biri (kökte hatırlat). YOK: doğruluk tablosu, mantık sembolleri, önerme harfleri, De Morgan, "ancak ve ancak".
- M1 | z 1,1,2,2 | Bağlaçlı koşulu olan algoritma ya da kural: koşulu sağlayanlar, kuralı bozan durum, aynı anlama gelen koşul.
- M2 | z 1,2,2,3 | "Her/bazı" cümleleri: karşıt örnek, kısa ispatta eksik ya da ilk hatalı adım, cümlelerin doğruluğu.
## HARMAN: 18 soru
Her biri konulardan EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `tip` "H1" ... "H18"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2; `zorluk` ile karıştırma). GEÇERLİ kimlikler: 9.1.1, 9.1.2, 9.1.3, 9.1.4, 9.2.1, 9.2.2, 9.2.3, 9.3.1, 9.4.1, 9.4.2, 9.4.3, 9.4.4, 9.4.5, 9.5.1, 9.5.2, 9.6.1.
- İstatistik + eski konu (10 soru, H1-H10) | z 1,1,2,2,2,2,2,2,3,3 | `konu` hepsinde "9.6.1"; `kazanim`: çeyrek ya da kutu grafiği varsa "9.6.1-3" (3 soru), yoksa "9.6.1-2" (7 soru); standart sapma GEÇMEZ. İkinci konular çeşitli olsun: 9.2.3 (ortalaması bilinen veride denklem/eşitsizlik), 9.1.2 (ortancanın alabileceği değerler aralığı), 9.2.2 (mutlak değer), 9.1.1 (köklü/üslü verinin sıralanması), 9.5.1 (ortanca, açıklık ya da ortalama bulan algoritma, 2 soru), 9.5.2 ("her/bazı"), 9.2.1 (birim çeviren doğrusal fonksiyon), 9.1.4, 9.3.1.
- Eski konular (8 soru, H11-H18; 9.6.1 KULLANILMAZ, `kazanim` YAZMA) | z 1,1,1,2,2,2,3,3 | Asıl konu: 9.4.4 (2), 9.4.3 (1), 9.4.5 (1), 9.2.1 (1), 9.2.2 (1), 9.1.1 (1), 9.3.1 (1).
Konu bilgisi: 9.1.1 üslü-köklü, eşlenik; 9.1.2 aralık ve küme işlemleri; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme; 9.4.2 eşlik/benzerlik koşulları; 9.4.3 paralelle benzer üçgen; 9.4.4 Tales, Öklid, Pisagor. Alan oranı, açıortay/kenarortay teoremi, bileşke/ters fonksiyon, küp özdeşliği, sonsuz iç içe kök, "a*b" işlem tanımı YOK.
Geometri şekillerinde uzunluğu kökte adıyla ver ($|AB|=10$ cm); açılar "aci", dik açı "dik" ile; şekil ölçülerle orantılı, üçgen gerçekten kurulabilir olsun.

## ZATEN VAR (bunlara benzer yazma)
- Şekildeki algoritma yürütülürse yazılan $x$ ve $y$ değerleri hangisidir? ($\leftarrow$ : sağdaki değer soldakine yazılır.)
- Verilen sözde kodda sayının rakamları sağdan başlayarak tek tek inceleniyor. Kod çalıştırılınca yazılan $s$ değeri kaçtır?
- Aşağıdaki algoritmanın sonunda ekrana hangi $T$ değeri yazılır?
- Şekildeki sözde kodda $a$ ve $b$ her turda birbirini kullanarak güncelleniyor. Yazılan $b$ değeri kaçtır?
- Bir öğrenci şekildeki algoritmayı elle yürütüyor. Öğrenci doğru yürüttüyse en sonda hangi sayıyı yazar?
- Şekildeki algoritmaya bir pozitif tam sayı girildiğinde $n=127$ ve $s=4$ yazılıyor. Girilen sayı kaçtır?
- Akış şemasındaki algoritma önce $x=10$, sonra $x=14$ için çalıştırılıyor. Yazılan iki $y$ değerinin toplamı kaçtır?
- Şekildeki akış şemasında çıktı $9$ olmuştur. Bu çıktıyı veren bütün pozitif tam sayı girişlerinin toplamı kaçtır?
- Akış şemasına pozitif bir $n$ tam sayısı giriliyor. Sonunda yazılan $s$ değeri her girişte neyi gösterir?
- $x=7$ girişiyle başlatılan akışta, algoritma bitene kadar karar kutusundan toplam kaç kez geçilir?
- Aşağıdakilerden hangisi şemaya $a$ olarak girildiğinde çıktı "Eşit" olur?
- Akış şemasındaki algoritmada "Az" çıktısını veren en küçük pozitif tam sayı girişi kaçtır?
- Şekildeki algoritma adımlarını tek bir cebirsel ifadeyle göstermek istersek, $x$ girdisi için yazılan $c$ aşağıdakilerden hangisidir?
- Algoritmanın, girilen sayının karesinin $2$ katının $7$ eksiğini yazması isteniyor. Şekilde boş bırakılan adım hangisi olmalıdır?
- Algoritma $f(x)=ax+b$ $(a\neq0)$ fonksiyonunun sıfırını buluyor. $f(x)=10-4(x-2)$ için girilmesi gereken $a$, $b$ ve yazılan $x$ hangisidir?
- Akış şemasının her gerçek sayı girdisi için yazdığı $y$, aşağıdaki fonksiyonlardan hangisiyle aynıdır?
- Bir sayının tek mi çift mi olduğunu bulmak için şekildeki algoritma yazılmıştır. Hangi giriş için algoritma YANLIŞ sonuç verir?
- Şekildeki algoritmadan $1$'den $n$'ye kadar ($n$ dahil) tam sayıların toplamını yazması bekleniyor. Her pozitif $n$ için doğru çalışması için hangi değişiklik yapılmalıdı
- Aşağıdaki girişlerden hangisi için şekildeki algoritma hiç sona ermez?
- Algoritma, $2$'den $100$'e kadar her tam sayı için ayrı ayrı çalıştırılıyor. Yanlış sonuç aldığı girişlerin toplamı kaçtır?
- Art arda çıkarma ile bölme yapan şekildeki algoritmaya $a=83$ ve $b=9$ girilirse ne yazılır?
- $a=8q+r$ ve $0\le r<8$ olacak biçimde bölüm ve kalan bulan bir algoritma, girilen doğal sayı için $q=6$ yazıyor. Girilmiş olabilecek en büyük $a$ kaçtır?
- $1$'den $123$'e numaralı kartlar sırayla beş kişiye dağıtılıyor. Kartın sahibi, numarasının $5$ ile bölümünden kalana göre tablodaki gibidir. Kaan'ın son kartının numaras
- Algoritmaya dört basamaklı $7\square 86$ sayısı girildiğinde çıktı $2$ oluyor. $\square$ yerindeki rakam kaçtır?
- Şekildeki algoritma $1$'den $100$'e kadar olan tam sayıları sırayla deniyor. Yazdığı bütün sayıların toplamı kaçtır?
- $84$ sayısı için asal çarpan bulma algoritması çalıştırılıyor. Ekrana sırasıyla hangi sayılar gelir?
- İki sayının aralarında asal olup olmadığını bulan şekildeki algoritmaya $14$ ve $15$ giriliyor. $k$ sayısının kaç farklı değeri için ortak bölen kontrolü yapılır?
- Bir sayı, en küçük asaldan başlayarak bölme algoritmasıyla asal çarpanlarına ayrılıyor. Tabloda her adımda bölünen $n$ ve bölen $k$ yazılmıştır. 1. adımda $\square$ yerin
- Şekildeki algoritma bir giriş için $s=3$ ve $k=5$ yazmıştır. Algoritmaya girilmiş olabilecek bütün $n$ sayılarının toplamı kaçtır?
- $2$'den $100$'e kadar sayılara şekildeki Eratosthenes kalburu uygulanıyor. $91$ sayısı hangi sayının katları silinirken listeden ilk kez çıkar?
- Eratosthenes kalburunda yalnız $2$'nin ve $3$'ün katları (kendileri hariç) silinmiştir. Aşağıdakilerden hangisi listede durduğu halde asal DEĞİLDİR?
- $2$'den $50$'ye kadar sayılarla kalbur yapılırken önce $2$'nin, sonra $3$'ün katları (kendileri hariç) siliniyor. $3$'ün katları silinirken listeden ilk kez çıkan kaç say
- $2$'den $N$'ye kadar kalburda asalların katları küçükten büyüğe siliniyor. $7$'nin katları silinirken en az bir sayının ilk kez silinmesi için $N$ en az kaç olmalıdır?
- $2$'den $100$'e kadar kalbur uygulanıyor. $5$ adımında ilk kez silinen en büyük sayı ile $7$ adımında ilk kez silinen en büyük sayının toplamı kaçtır?
- Onluk sistemdeki $22$ sayısı bu adımlarla ikilik sisteme çevrildiğinde hangi sonuç elde edilir?
- Beş lambalı bir göstergede açık lambaların değerleri toplanarak sayı okunuyor. Tablodaki durum hangi sayıyı gösterir?
- $(1101)_2$ sayısının sağına iki tane $0$ yazılarak yeni bir ikilik sayı elde ediliyor. Sayının değeri kaç artar?
- Akış şemasına bir pozitif tam sayı giriliyor. $n\div 2$ işleminde yalnız bölüm alınıyor, kalan atılıyor. Çıktının $6$ olmasını sağlayan kaç farklı giriş vardır?
- $16$'dan $31$'e kadar (dahil) bütün sayılar tek tek şekildeki adımlardan geçiriliyor. Kaç sayı için "Aynı" yazılır?
- Her harf, A, B, C, Ç, D, E, F, G sırasında kendisinden $3$ sonraki harfle değiştirilerek şifreleniyor. "BACA" sözcüğünün şifresi hangisidir?
- Tablodaki harf numaraları, "numaranın $3$ katından $2$ çıkar" kuralıyla şifreleniyor. "KAR" sözcüğünün şifresi hangisidir?
- Bir harfin numarası $x$, şekildeki algoritmayla $y$ şifresine dönüştürülüyor. Şifreden numarayı geri veren adım hangisidir?
- Bir şifrelemede numara önce sabit bir sayıyla çarpılıyor, sonra sabit bir sayı ekleniyor. Tabloda üç örnek verilmiştir. Şifresi $39$ olan numara kaçtır?
- Harf numarası $4$ basamaklı ikilik yazılıp her basamak $1010$ anahtarıyla karşılaştırılıyor: aynıysa $0$, farklıysa $1$ yazılıyor. Gelen şifre sırayla $0111$ ve $0010$ is
- Çizgede noktalar durakları, kenarlardaki sayılar yol uzunluklarını (km) gösteriyor. $A$'dan $F$'ye en kısa yol kaç km'dir?
- Bir kurye $A$'dan çıkıp $F$'ye gidecek ve yolda $C$ noktasına mutlaka uğrayacaktır. Çizgedeki sayılar dakikadır. Kuryenin yolculuğu en az kaç dakika sürer?
- Çizgedeki sayılar km cinsinden yol uzunluklarıdır. $D$ ile $E$ arasındaki yol kapanırsa $A$'dan $F$'ye en kısa yol kaç km uzar?
- Çizgede $x$ bir pozitif tam sayıdır. $A$'dan $F$'ye tek bir en kısa yol olması ve bu yolun $x$ uzunluklu kenardan geçmesi için $x$ en çok kaç olabilir?
- Altı oyunculu turnuvada her iki oyuncu tam bir maç yapacaktır. Çizgedeki her kenar, oynanmış bir maçı gösteriyor. Daha kaç maç oynanmalıdır?
- Çizgede kenarlar tanışan kişileri birleştiriyor. $A$ ile tanışmayan fakat $A$'nın en az bir tanıdığıyla tanışan kaç kişi vardır?
- Çizgede kenarlar, birbirine doğrudan haber verebilen kişileri birleştiriyor. Haberi bilen herkes her gün tüm komşularına iletiyor. Haberin herkese en kısa sürede ulaşması
- Bir buluşmaya tablodaki aileler katılıyor. Herkes, kendi ailesinden olmayan her kişiyle tam bir kez tokalaşıyor. Toplam kaç tokalaşma olur?
- Görünüşü aynı $9$ paradan biri diğerlerinden hafiftir. Eşit kollu teraziyle, ağırlık kullanmadan, hafif parayı her durumda kesin bulmak için en az kaç tartım yeterlidir?
- Zeynep $1$'den $60$'a kadar bir sayı tutuyor. Ali yalnız “evet” ya da “hayır” ile cevaplanan sorular soracak. Tutulan sayıyı her durumda kesin belirlemek için en az kaç s
- $6$ kilidin her birini $6$ anahtardan yalnız biri açıyor ve anahtarlar karışmıştır. En kötü durumda, her anahtarın kilidini belirlemek için en az kaç deneme yeterlidir?
- Bir oyunda bilgisayar $1$ ile $N$ arasında (ikisi de dâhil) bir tam sayı tutuyor. Her tahmine "Doğru", "Daha büyük" ya da "Daha küçük" yanıtı veriyor. Sayıyı her durumda 
- Şekildeki algoritmaya $8$, $15$ ve $24$ sayıları ayrı ayrı giriliyor. Yazılan üç $T$ değerinin toplamı kaçtır? (← : sağdaki değer soldakine yazılır.)
- Şekildeki algoritmaya $4$, $6$, $7$, $8$, $9$, $12$, $15$, $18$ ve $20$ sayıları tek tek giriliyor. Kaç tanesi için "Seçildi" yazılır? ("ya da": yalnız biri)
- Şekildeki algoritma aşağıdaki $(a, b)$ ikililerinden hangisi için "Uygun" yazar?
- Şekildeki algoritmada "veya" yerine "ve" yazılırsa, yazılan $T$ değeri kaç azalır? (← : sağdaki değer soldakine yazılır.)
- $1$'den $20$'ye kadar (ikisi de dâhil) her doğal sayı şekildeki algoritmaya giriliyor. Kaç tanesi için "Evet" yazılır? ("ya da": yalnız biri)
- $k$ bir doğal sayıdır. $1$'den $30$'a kadar sayılar şekildeki algoritmaya girildiğinde $18$ tanesi için "Evet" yazılıyor. "veya" yerine "ya da" (yalnız biri) yazılırsa ka
- Kartlara uygulanan kural şudur: "Kartın rengi kırmızı ise üzerindeki sayı çifttir." Tablodaki kartlardan hangisi bu kuralı bozar?
- "Bir doğal sayının rakamları toplamı $9$'dan büyük ise o sayı çifttir." kuralını aşağıdaki sayılardan hangisi bozar?
- Bir depoda "Etiketi A olan kutuda çift sayıda parça vardır." kuralı denetlenecek. Tabloda "?" bilinmeyen bilgiyi gösteriyor. Kuralı denetlemek için hangi kutulara bakmak 
- Şekildeki algoritmaya önce $9$, sonra $24$ giriliyor. Yazılan iki $T$ değerinin toplamı kaçtır? (← : sağdaki değer soldakine yazılır.)
- Şekildeki algoritma bir sayı listesi için hangi soruyu yanıtlar? (← : sağdaki değer soldakine yazılır.)
- Şekildeki algoritma $12$, $8$, $9$, $4$, $15$, $3$, $7$ listesine bu sırayla uygulanıyor. Algoritma durana kadar kaç sayı denetlenir?
- Şekildeki algoritma aşağıdaki listelerden hangisi için $A$ ve $B$ değerlerinin ikisini de "Doğru" yazar? (← : sağdaki değer soldakine yazılır.)
- K algoritması listedeki her sayı $3$ ile bölünüyorsa, L algoritması ise listedeki bazı sayılar $3$ ile bölünüyorsa "Evet" yazıyor; ikisi de öbür durumlarda "Hayır" yazıyo
- Şekildeki algoritma $9$, $15$, $21$, $x$ listesini tarıyor ve $H$ için "Hayır", $B$ için "Evet" yazıyor. $x$, $40$'tan büyük olmayan bir pozitif tam sayı olduğuna göre ka
- Şekildeki akış şemasına $12$, $25$, $31$, $36$, $40$, $47$, $51$ ve $58$ sayıları ayrı ayrı giriliyor. Kaç tanesi için "B" yazılır?
- $1$'den $40$'a kadar (ikisi de dâhil) her doğal sayı şekildeki akış şemasına bir kez giriliyor. Kaç sayı için "L" yazılır?
- Aşağıdaki sayı dörtlülerinden hangisi şekildeki akış şemasına tek tek girildiğinde K, L, M, N harflerinin dördü de birer kez yazılır?
- "Birler basamağı $3$ olan her doğal sayı asaldır." cümlesinin yanlış olduğunu aşağıdaki sayılardan hangisi gösterir?
- "Bazı tam kare doğal sayıların rakamları toplamı da tam karedir." cümlesinin doğru olduğunu gösteren sayı hangisidir?
- I. Ardışık iki doğal sayının toplamı her zaman tektir.
II. Bazı asal sayılar çifttir.
III. İki irrasyonel sayının çarpımı her zaman irrasyoneldir.
Bu cümlelerden hangiler
- "Her $x$, $y$ gerçek sayısı için $x<y$ ise $x^2<y^2$'dir." cümlesinin yanlış olduğunu gösteren $(x, y)$ ikilisi hangisidir?
- Aşağıdaki cümlelerden hangisi YANLIŞTIR?
- "İki çift tam sayının toplamı çifttir." cümlesinin ispatı tabloda verilmiştir. $m$ ve $n$ birer tam sayıdır. "?" yerine hangisi yazılmalıdır?
- Tabloda "Ardışık iki tek sayının toplamı $4$'ün katıdır." cümlesi ($k$ tam sayı) ispatlanmak istenmiştir. İlk hatalı adım hangisidir?
- Şekildeki algoritma çalıştırıldığında hiçbir $n$ için "Bozuldu" yazmıyor. Yalnız bu sonuca göre aşağıdakilerden hangisi söylenebilir?
- $5$ ile bölümünden $2$ kalan bir doğal sayının karesinin $5$ ile bölümünden $4$ kaldığı gösterilecektir. $k$ doğal sayı olmak üzere $(5k+2)^2=25k^2+20k+4=5\cdot(\;?\;)+4$
- Şekildeki sayı doğrusunda $A$ aralığı verilmiştir. Bir $x$ gerçek sayısı için "$x$, $A$'dadır" koşuluyla aynı anlama gelen hangisidir?
- "$n$ doğal sayısı hem $4$ ile hem $6$ ile bölünür." koşulu aşağıdakilerden hangisiyle aynı anlama gelir?
- Bir atölyede boyu $x$ mm olan parça, "$x<48$ veya $x>52$" ise ayrılıyor. Ayrılan parçaları tam olarak belirten koşul hangisidir?
- Şekilde $A$ ve $B$ aralıkları verilmiştir. Bir algoritma, $x$ sayısı $A$'da ya da $B$'de (yalnız birinde) ise "Evet" yazıyor. Kaç tam sayı için "Evet" yazar?
- Bir $x$ gerçek sayısı için $|x-1|<6$ ve $|x-7|<4$ koşullarının ikisi birlikte isteniyor. Aşağıdakilerden hangisi aynı anlama gelir?
- Şekildeki algoritmaya $x=-4$ girilirse yazılan $y$ değeri kaç olur? (← : sağdaki değer soldakine yazılır.)
- Şekildeki algoritmanın sonunda yazılan nokta hangisidir?
- Şekildeki akış şemasına, $a\le b\le c$ olacak biçimde üç pozitif uzunluk giriliyor. Şemanın her üçlü için doğru sonucu vermesi için "?" yerine hangi soru yazılmalıdır?
- Şekildeki algoritmaya her gerçek sayı girilebilmektedir. Yazılabilecek bütün $y$ değerlerinin kümesi aşağıdakilerden hangisidir? (← : sağdaki değer soldakine yazılır.)
- Şekildeki algoritmanın yazdığı $T$ sayısı kaçtır? (← : sağdaki değer soldakine yazılır.)
- $n$ pozitif bir tam sayıdır. Şekildeki algoritma $48$ yazdığına göre $n$ kaçtır? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki $ABC$ ve $DEF$ üçgenleri için $\triangle ABC\cong\triangle DEF$'dir. $|AB|=(3x-2)$ cm ve $|DE|=(x+8
- (harman) Şekildeki $ABC$ üçgeninin kenar uzunlukları $3$ cm, $5$ cm ve $6$ cm'dir. $ABC$'ye benzer $DEF$ üçgeninin en 
- (harman) Şekildeki dik üçgenin dik kenarları $|AB|=\sqrt{18}$ cm ve $|AC|=\sqrt{32}$ cm'dir. Buna göre hipotenüs $|BC|
- (harman) Şekilde $f(x)=7-\dfrac{7x}{24}$ fonksiyonunun grafiği verilmiştir. Grafik $y$ eksenini $A$, $x$ eksenini $B$ 
- (harman) Şekilde $ABC$ üçgeninin $BC$ doğrusuna göre yansıması $A'BC$ üçgenidir. $|AB|=7$ cm, $|AC|=9$ cm ve $|BC|=8$ 
- (harman) Kenar uzunlukları $8$ cm, $15$ cm ve $x$ cm olan üçgende $x\ge 15$'tir. Bu üçgen dar açılı olduğuna göre $x$'
- (harman) Şekildeki üçgenlerde $\triangle ABC\cong\triangle DEF$, $m(\widehat{A})=(3x+5)^\circ$, $m(\widehat{E})=70^\ci
- (harman) Şekildeki üçgenlerde $\triangle ABC\sim\triangle DEF$'dir. $x>2$ olmak üzere $|AB|=(x-2)$ cm, $|BC|=(x^2-4)$ 
- (harman) Dik kenarlarının uzunlukları toplamı $49$ m, alanı $180$ m$^2$ olan dik üçgen biçimindeki bir arsanın en uzun
- (harman) Şekildeki üçgenlerde $\triangle ABC\cong\triangle DEF$, $|AB|=5$ cm ve $|EF|=9$ cm'dir. $|DF|$ santimetre cin
- (harman) Şekildeki $ABC$ üçgeninde $[DE]\parallel[BC]$, $D\in[AB]$, $E\in[AC]$'dir. $|AD|=4$ cm, $|DB|=6$ cm, $|DE|=(2
- (harman) Şekilde $d_1 \parallel d_2 \parallel d_3$'tür; $k$ doğrusu bunları $A$, $B$, $C$'de, $m$ doğrusu $D$, $E$, $F
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $[AH]\perp[BC]$'dir. $|BH|=\sqrt2$ cm ve $|HC|=\sqrt8$ cm olduğuna g
- (harman) Şekildeki $ABC$ üçgeninde $D$, $E\in[BC]$, $|AB|=|AC|$ ve $|AD|=|AE|$'dir. $|BD|=(3x-5)$ cm, $|CE|=(x+7)$ cm 
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $|AB|=9$ cm, $|AC|=6$ cm'dir. $ADEF$ bir dikdörtgen; $D\in[AB]$, $E\
- (harman) Şekildeki $ABC$ üçgeninde $[AH]\perp[BC]$, $|BH|=6$ cm ve $|HC|=15$ cm'dir. $[AC]$ kenarı $[AB]$ kenarından $
- (harman) $\sqrt{75}$ sayısı aşağıdakilerden hangisiyle çarpılırsa sonuç bir rasyonel sayı olur?
- (harman) $\left[-\sqrt5,\ \sqrt{17}\right]$ kapalı aralığında kaç tane tam sayı vardır?
- (harman) $\sqrt{85^2-84^2}$ ifadesinin değeri kaçtır?
- (harman) Şekildeki doğrusal grafik, bir depodaki su miktarının zamana göre değişimini göstermektedir. Depoda $80$ L su
- (harman) $f(x)=|x-3|+2$ fonksiyonu veriliyor. $f(x)=7$ eşitliğini sağlayan $x$ değerlerinin çarpımı kaçtır?
- (harman) İki kenarının uzunluğu $6$ cm ve $11$ cm olan bir üçgenin çevresinin santimetre cinsinden alabileceği bütün g
- (harman) $8^{x-1}=4^{x+2}$ olduğuna göre $x$ kaçtır?
- (harman) Şekilde $A$ aralığı verilmiştir. $B$ kümesi $5-2x<1$ eşitsizliğinin gerçek sayılardaki çözüm kümesi olduğuna 
- (harman) Aşağıdakilerden hangisi $\sqrt3$ ile $\sqrt5$ arasında bulunan bir irrasyonel sayıdır?
- (harman) $(2x-1)^2=(x+4)^2$ denklemini sağlayan $x$ gerçek sayılarının toplamı kaçtır?
- (harman) Şekilde $f(x)=2x+1$ ve $g(x)=7-x$ fonksiyonlarının grafikleri verilmiştir. $f(x)>g(x)>0$ koşulunu sağlayan $x
- (harman) $20$'den büyük olmayan doğal sayılardan kaç tanesi $|x-7|\ge 4$ eşitsizliğini sağlar?
- (harman) Şekildeki doğrusal $f$ fonksiyonunun grafiği orijin etrafında $180^\circ$ döndürülerek $g$ fonksiyonunun graf
- (harman) $a=\sqrt7-2$ olduğuna göre aşağıdaki ifadelerden hangisi bir rasyonel sayıdır?
- (harman) Doğrusal bir $f$ fonksiyonu için $f(1)=5$'tir ve her $x$ gerçek sayısı için $f(x+2)-f(x)=6$ olmaktadır. $f(x)
- (harman) Boyları $30$ cm ve $20$ cm olan iki mum aynı anda yakılıyor. Uzun mum dakikada $3$ cm, kısa mum dakikada $1$ 
- (harman) $f(x)=|x-1|+2$ fonksiyonunun grafiği $3$ birim sola ve $5$ birim aşağı ötelenerek $g$ fonksiyonunun grafiği e
- (harman) $x=3+2\sqrt2$ olduğuna göre $\sqrt{x}+\dfrac{1}{\sqrt{x}}$ ifadesinin değeri kaçtır?
- (harman) $m$ bir tam sayı, $A=(-\infty,\,2m-1]$ ve $B=[m+3,\,\infty)$'dur. $A\cap B$ kümesinde tam olarak $3$ tam sayı
- (harman) $x$ pozitif bir gerçek sayı ve $x-\dfrac1x=3$ olduğuna göre $x^2-\dfrac{1}{x^2}$ ifadesinin değeri kaçtır?
- (harman) İkizkenar bir üçgenin iki kenarının uzunluğu $\sqrt{12}$ cm ve $\sqrt{48}$ cm'dir. Bu üçgenin çevresi kaç cm'
- (harman) Şekildeki üçgende uzunluklar cm cinsindendir. $x$'in alabileceği gerçek sayı değerlerinin kümesi $B$ ve $A=[5
- (harman) $f(x)=\sqrt3\,x$ fonksiyonunda aşağıdaki $x$ değerlerinden hangisi için $f(x)$ bir rasyonel sayı olur?
- (harman) $(x-4)\cdot(|x+1|-6)=0$ denklemini sağlayan farklı $x$ değerlerinin toplamı kaçtır?
- (harman) $f(x)=(x+3)^2-(x-3)^2$ fonksiyonunun en sade biçimi aşağıdakilerden hangisidir?
- (harman) Şekilde doğrusal $f$ fonksiyonunun grafiği verilmiştir. $f(x)>0$ olan $x$ değerlerinin kümesi aşağıdakilerden
- (harman) $A$, $m(x)=3-|x-1|$ fonksiyonunun görüntü kümesi ve $B=[-2,\,\infty)$ olduğuna göre $A\cap B$ aşağıdakilerden
- (harman) $f(x)=2x-1$ fonksiyonunun grafiği $x$ ekseni boyunca $3$ birim sağa ötelenirse hangi fonksiyonun grafiği elde
- (harman) $\dfrac{\sqrt7+\sqrt3}{\sqrt7-\sqrt3}+\dfrac{\sqrt7-\sqrt3}{\sqrt7+\sqrt3}$ toplamının değeri kaçtır?
- (harman) $6{,}4\cdot10^{10}$ baytlık bir bellek kartının $1{,}2\cdot10^{10}$ baytı doludur. Her biri $2{,}5\cdot10^{8}
- (harman) $n$, $100$'den küçük veya $100$'e eşit bir pozitif tam sayıdır. $\sqrt{12n}$ sayısı doğal sayı olacak biçimde
- (harman) $A$ kümesi $|x-1|\le4$ eşitsizliğinin çözüm kümesi, $B$ kümesi ise şekilde gösterilen aralıktır. $A\setminus 
- (harman) $f(x)=5-2x$ fonksiyonunun tanım kümesi şekildeki $A$ aralığıdır. Görüntü kümesindeki pozitif tam sayıların to
- (harman) “$a$ ve $b$ irrasyonel sayılar ise $(a+b)^2$ de irrasyoneldir.” önermesinin YANLIŞ olduğunu gösteren örnek aş
- (harman) $A$, $|2x-3|\le5$ eşitsizliğinin gerçek sayılardaki çözüm kümesidir. I. $A$'da $6$ tam sayı vardır. II. $A$'d
- (harman) Şekildeki üçgende $x$, $(x-6)(x-9)=0$ denklemini sağlamaktadır. Uzunluklar cm cinsinden olduğuna göre üçgenin
- (harman) Şekildeki ikizkenar üçgende taban açılarından her biri $x^\circ$, tepe açısı $y^\circ$'dir. $y=f(x)$ fonksiyo
- (harman) Şekilde $f(x)=3x+6$ fonksiyonunun grafiği verilmiştir. Bu grafiğin $y$ eksenine göre yansıması çiziliyor. İki
- (harman) Şekilde $m$ mutlak değer fonksiyonunun grafiği verilmiştir. Grafik önce $x$ eksenine göre yansıtılıp sonra $4
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{A})=(2x+10)^\circ$ ve $|BC|>|AC|$'dir. Buna göre $x$ kaç farklı tam say
- (harman) $P(a,\,2)$ noktası $y$ eksenine göre yansıtılıp sonra $8$ birim sağa ötelenince $P'$ noktası elde ediliyor. $
- (harman) $a$ bir tam sayı, $A=\{x\in\mathbb{R}: |x-a|<5\}$ ve $B=[4,\,\infty)$'dur. $A\cap B$ kümesinde tam olarak $2$
- (harman) $a$ ve $b$ pozitif gerçek sayılar, $a-b=2\sqrt7$ ve $ab=18$'dir. Buna göre $a^2-b^2$ kaçtır?
- (harman) $f(x)=(12-2k)x+k+2$ doğrusal fonksiyonu artandır ve grafiği I., II. ve III. bölgelerden geçmektedir. Bu koşul
- (harman) Şekildeki doğrular, $A$ ve $B$ firmalarının $x$ saatlik hizmet ücretlerini (TL) gösteriyor: $A(x)=50+6x$, $B(
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{C})<m(\widehat{B})<m(\widehat{A})$'dır. Uzunluklar cm cinsindendir. $|A
- (harman) Koordinat düzlemindeki $A(\sqrt2,\,0)$ noktası $\sqrt{18}$ birim sağa öteleniyor. Elde edilen noktanın apsisi
- (harman) Şekildeki ikizkenar üçgende $|AB|=|AC|$'dir. $|BC|<|AB|$ olduğuna göre $A$ açısının derece ölçüsü $x$ hangi a
- (harman) $a$ sayısı $(a-4)(a+2)=0$ eşitliğini sağlıyor. $P(a,\,a+1)$ noktasının $y$ eksenine göre yansıması olan $P'$ 
- (harman) Şekildeki $P$ noktası $x$ eksenine göre yansıtılarak $P'$ noktası elde ediliyor. $|P'R|$ kaç birimdir?
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı diktir. $|AC|=8$ cm, $|AB|=x$ cm ve $|BC|=(x+2)$ cm olduğuna göre $|BC|$ 
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $|AB|=6$ cm ve $|AC|=8$ cm'dir. $D$ noktası $[BC]$ üzerinde hareket 
- (harman) Şekildeki $ABCD$ dörtgeninde eş kenarlar ve eş açılar işaretlenmiştir. $|AB|=7$ cm, $|BC|=(2x+1)$ cm ve $|CD|
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik ve $[DE]\parallel[BC]$'dir. $|AD|=3$ cm, $|AE|=4$ cm ve $|DB|=6$ cm o
- (harman) Azalan doğrusal bir $f$ fonksiyonunun tanım kümesi $[1,\,5]$, görüntü kümesi $[2,\,10]$'dur. $f(2)$ kaçtır?
- (harman) $f(x)=|x-2|-4$ fonksiyonunun tanım kümesi $[-1,\,7]$'dir. $f$'nin görüntü kümesi aşağıdakilerden hangisidir?
- (harman) $f(x)=|x-1|$ fonksiyonunun grafiği $k$ birim sağa ve $2$ birim aşağı ötelenerek $g$ fonksiyonu elde ediliyor 
- (harman) Şekildeki $A$ ve $B$ noktaları verilmiştir. $x$ ekseni üzerindeki $P$ noktası için $|AP|+|PB|$ toplamı en küç
- (harman) Şekildeki algoritmaya $x=-4$ girilirse yazılan $y$ değeri kaç olur? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmanın sonunda yazılan nokta hangisidir?
- (harman) Şekildeki akış şemasına, $a\le b\le c$ olacak biçimde üç pozitif uzunluk giriliyor. Şemanın her üçlü için doğ
- (harman) Şekildeki algoritmaya her gerçek sayı girilebilmektedir. Yazılabilecek bütün $y$ değerlerinin kümesi aşağıdak
- (harman) Şekildeki algoritmanın yazdığı $T$ sayısı kaçtır? (← : sağdaki değer soldakine yazılır.)
- (harman) $n$ pozitif bir tam sayıdır. Şekildeki algoritma $48$ yazdığına göre $n$ kaçtır? (← : sağdaki değer soldakine
- (harman) Şekildeki algoritmanın yazdığı $x$ değeri aşağıdakilerden hangisidir? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritma sonunda hangi $T$ değerini yazar? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmanın yazdığı bütün $(x, y)$ noktaları doğrusal bir $f$ fonksiyonunun grafiği üzerindedir. $
- (harman) Mutlak değer kullanan şekildeki döngü bittiğinde $T$ hangi sayıya eşit olur? (← : sağdaki değer soldakine yaz
- (harman) Şekildeki algoritma bir $ABC$ üçgeninin açılarını (derece) belirliyor. Bu üçgenin kenar uzunluklarının doğru 
- (harman) Şekildeki algoritmada $O$ başlangıç noktasıdır ve döndürme saat yönünün tersinedir. Yazılan nokta aşağıdakile
- (harman) $\left(\sqrt{12}-\sqrt3\right)^2$ ifadesinin değeri kaçtır?
- (harman) $f(x)=x+2$ fonksiyonunun tanım kümesi $A=[-1,3)$, görüntü kümesi $B$ olduğuna göre $A\cap B$ aşağıdakilerden 
- (harman) İki kenarının uzunluğu $\sqrt{18}$ cm ve $\sqrt{2}$ cm olan bir üçgenin üçüncü kenarının uzunluğu kaç cm olab
- (harman) $-2<3x+1\le10$ eşitsizliğini sağlayan $x$ tam sayılarının toplamı kaçtır?
- (harman) $f$ doğrusal fonksiyonu için $f(2)=-6$ ve $f(5)=3$'tür. $f$'nin grafiği eksenlerle birlikte bir üçgen oluştur
- (harman) Bir üçgenin kenar uzunlukları $5$ cm, $8$ cm ve $|x-4|$ cm'dir. Buna göre $x$ kaç farklı tam sayı değeri alab
- (harman) $ABC$ üçgeninde $m(\widehat A)=(x+20)^\circ$, $m(\widehat B)=(2x-10)^\circ$ ve $m(\widehat C)=(3x+20)^\circ$'
- (harman) $f(x)=|x-1|-3$ fonksiyonunun grafiği eksenleri üç noktada kesmektedir. Bu üç noktanın köşe olduğu üçgenin ala
- (harman) $x=\sqrt5+\sqrt3$ ve $y=\sqrt5-\sqrt3$ olmak üzere $x^2y^2+x^2+y^2$ ifadesinin değeri kaçtır?
- (harman) $f(x)=-3x+1$ fonksiyonu $[-1,\ 1{,}5)$ aralığında tanımlıdır. $f$'nin görüntü kümesinde kaç tam sayı vardır?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde $x=-1$ ve $x=4$ doğruları ile $P(2,3)$ noktası verilmiştir. $P$ noktası önce $x=-1$, sonra $x=4$ doğrusuna göre yansıtılarak $P_1$; önce $x=4$, sonra $x=-1$ doğrusuna göre yansıtılarak $P_2$ noktası elde ediliyor. $|P_1P_2|$ kaç birimdir?", "o": ["$40$", "$5$", "$10$", "$20$", "$0$"], "dogru": "$20$", "hata": ["İki sıranın kaydırmalarını ($20+20$) aynı yönde sanıp toplar.", "Doğrular arasındaki uzaklığı cevap sanır.", "Tek bir sıranın kaydırma miktarını ($2\\cdot5$) uzaklık sanır.", "DOĞRU", "Yansımaların sırasının sonucu değiştirmediğini sanır."], "a": "Paralel iki doğruya art arda yansıma, doğrular arası uzaklığın $2$ katı kadar öteleme verir; yönü sıraya bağlıdır. $P_1=(12,3)$, $P_2=(-8,3)$ bulunur. $|P_1P_2|=12-(-8)=20$ birim."}
{"s": "Bir otoparkta $A$ tarifesinde ilk $3$ saat için toplam $30$ TL alınır, sonraki her saat için $5$ TL eklenir. $B$ tarifesinde her saat için $8$ TL alınır. Park süresi tam saat olarak hesaplanıyor. $A$ tarifesinin $B$ tarifesinden daha ucuz olması için en az kaç saat park edilmelidir?", "o": ["$10$", "$4$", "$6$", "$5$", "$11$"], "dogru": "$6$", "hata": ["$30\\div3$ işlemini yapıp eşitlik sonucunu alır.", "Yalnız ilk $3$ saatlik sabit ücreti ($30$ TL) kullanır: $30<8t$.", "DOĞRU", "Ücretlerin eşit olduğu $5$ saati de $A$ için ucuz sayar.", "İlk $3$ saat kuralını unutup $5t+30<8t$ yazar."], "a": "$t>3$ için $A$ ücreti $30+5(t-3)=5t+15$ TL'dir. $5t+15<8t$ ise $t>5$ olur. $t\\le3$ için $A=30$ TL, $B=8t\\le24$ olduğundan $A$ ucuz değildir. $t=5$ iken ücretler eşittir; en az $6$ saat gerekir."}

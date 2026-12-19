# Tip listesi A: 11. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. 11.1'de en az 15 soruda "koor" (saçılım grafiği: `nokta` listesi, adlar "" ya da tek harf) ya da "tablo", 11.2'de en az 9 soruda "geo" şekli olsun.
SINIR (hepsi): 11. sınıf 1. dönem. Bu dosyada adı geçen bilgi ile 5-10. sınıf bilgisi (dar açı trigonometrisi, $30^\circ,45^\circ,60^\circ,120^\circ,135^\circ,150^\circ$, sinüs ve kosinüs teoremi, $\frac12ab\sin C$, benzerlik, açıortay, kenarortay, EBOB-EKOK, parabolün tepe noktası) kullanılır. Radyan, birim çember, trigonometrik fonksiyon grafiği, çember açıları/teğet, kirişler dörtgeni, vektör, analitik uzaklık formülü, koordinatla alan formülü, türev, olasılık YOK.
## 11.1.1 İki nicel değişkenli verilerle araştırma
Var: iki nicel değişkenli veri gerektiren araştırma sorusu, değişken ve gözlem birimi, veri toplama planı; tablo; serpme diyagramı (saçılım grafiği); doğrusal ilişkinin yönü (pozitif/negatif) ve gücü (zayıf/orta/güçlü), doğrusal olmayan örüntü; aykırı değer; bölgelere göre sayım oranı (BSO); korelasyon katsayısı $r$'nin YORUMU ($-1\le r\le1$, işaret = yön, $|r|$ = güç; $|r|<0{,}30$ zayıf, $0{,}30\le|r|<0{,}70$ orta, $|r|\ge0{,}70$ güçlü). Soruda "zayıf/orta/güçlü" ayrımı gerekiyorsa değerler sınırlardan uzak olsun.
BSO tanımı (kullanan her soruda kökte kısaca ver): $x$ ve $y$ ortalamalarından geçen düşey ve yatay doğrular grafiği dört bölgeye ayırır; BSO $=\dfrac{(\text{I ve III'teki nokta})-(\text{II ve IV'teki nokta})}{\text{toplam nokta}}$ (formülde \text kullanma, sözle ya da $n_1,n_2,n_3,n_4$ ile yaz). Hiçbir nokta ortalama doğrularının ÜSTÜNDE olmasın; ortalamaları noktalardan hesaplayıp çizilenle aynı olduğunu Python'la doğrula. Ortalama doğruları `kesik` ile çizilir.
YOK: eğilim doğrusu, regresyon, en küçük kareler, doğru denklemiyle tahmin, $r$'nin formülle hesabı, standart sapma. "Eğilim doğrusu" sözünü HİÇ kullanma (ZATEN VAR'daki eski sorular program dışıdır, örnek alma).
$r$ verilen her soruda noktalar gösteriliyorsa $r$'yi Python'la hesapla ve yuvarlanmış gerçek değeri yaz.
Hatalar: $|r|$ yerine $r$'nin büyüklüğüne bakma ($-0{,}9$'u $0{,}4$'ten zayıf sanma); I-III ile II-IV bölgelerini karıştırma; farkı almadan oranlama; $r=0$'ı "hiç ilişki yok" sanma; $r=0{,}8$'i yüzde 80 sanma; kategorik değişkeni nicel sanma; birim değişince $r$'nin değişeceğini sanma.
- A1 | z 1,1,1,1,1 | Yön/güç okuma, değişken türü, tek kavram; saçılım grafiği ile $r$ eşleştirme.
- A2 | z 2,2,2,2,2,2,2,2,2 | BSO hesabı (grafikten; tablodan ortalamaları bularak; verilen BSO'dan bölgedeki nokta sayısına dönüş); tablo ile grafiğin uyuşmayan noktası; birim dönüşümünün $r$'ye etkisi; aykırı değer çıkarılınca yön/güç; eğrisel örüntü; veri toplama planındaki kusur; iki grafiğin karşılaştırılması.
- A3 | z 3,3,3,3 | Yeni nokta(lar) eklenince ortalamaların ve BSO'nun değişmesi; birden çok koşuldan nokta dağılımını bulma; eksik veri (ortalama verilmiş) + BSO; aynı BSO, farklı $r$.
## 11.1.2 Başkalarının sonuçlarını tartışma
Var: ilişki-neden farkı, ortak (üçüncü) değişken, örneklemden genelleme, yanlılık, aykırı değere bağlı sonuç, veri aralığı dışına çıkarım, yanıltıcı eksen, veriyle desteklenmeyen iddiayı çürütme/kabul etme. Bilimsel ya da sağlık iddiası uydurma; bağlam okul, spor, kitap, ulaşım, bahçe, kantin gibi olsun. Doğru şık veriye dayalı bir gerekçe içersin; şıklar yakın uzunlukta, doğru şık en uzun OLMASIN. Bankada bu konuda çok sözel soru var: yarısından çoğu grafik/tablo üzerinde SAYARAK ya da hesaplayarak karar verdirsin.
- A4 | z 1,1 | Yorumdaki tek hatayı grafik ya da verilen $r$ ile tanıma.
- A5 | z 2,2,2,2,2 | Grafik/tablo + iddia; hangi iddia veriyle desteklenir; hangi ek bilgi gerekir; seçilmiş noktalarla yapılan yorum.
- A6 | z 3,3 | Alt gruplar ve bütün; iki kişinin iddiasını BSO ya da sayımla karşılaştırma.
## 11.2.3 Çokgenlerin sınıflandırılması
Var: içbükey/dışbükey; ölçütler (iç açı $180^\circ$'den büyük mü, kenar uzantısı çokgeni keser mi, iki noktayı birleştiren parça içeride mi, köşegen dışarıda mı); iç açılar toplamının içbükeyde de $(n-2)\cdot180^\circ$ olması; açılardan sınıflandırma. YOK: koordinatları verilen köşe listesi sorusu (bankada çok var).
Hatalar: geniş açıyı içbükeylik sanma; içbükeyde iç açılar toplamını farklı sanma; eşit kenarlı her çokgeni düzgün/dışbükey sanma; iç açı yerine dışta kalan açıyı alma.
- A7 | z 1,1,1 | Şekilden ya da açılardan ölçüt uygulama.
- A8 | z 2,2,2 | Ok başı/yıldız biçiminde içbükey şekilde açı; kenar uzantıları; hatalı sınıflandırmayı bulma.
- A9 | z 3 | Parametreli açılarla içbükey/dışbükey olma koşulu.
## 11.2.4 Dışbükey çokgenlerin özellikleri
Var: iç açılar toplamı, dış açılar toplamı $360^\circ$, köşegen sayısı, bir köşeden çizilen köşegen ve üçgen sayısı; düzgün çokgende iç/dış açı, köşegenlerle oluşan açılar, eş köşegenler, simetri eksenleri, düzgün altıgen, sekizgen ve onikigenin alanı (üçgenlere ayırarak, $\frac12ab\sin C$). YOK: çevre açı, çevrel çember teoremi. Bankada düz formül soruları tükendi: "köşegen sayısı verildi, kenar sayısı kaç" ve "bir iç açı kaç derece" gibi sorular YAZMA; formül başka bir durumun içinde kullanılsın.
Hatalar: köşegen sayısını 2'ye bölmeme; $n-3$ yerine $n-2$; iç ile dış açıyı karıştırma; tek kenarlıda simetri eksenini köşegen sanma; $n$ artınca dış açılar toplamının arttığını sanma.
- A10 | z 1,1,1,1,1 | Tek özellik, kavram yoklayan.
- A11 | z 2,2,2,2,2,2,2,2 | Kenar sayısı artınca değişim; ortak kenarlı iki düzgün çokgende açı; köşegenlerin oluşturduğu üçgen; kenar uzantılarının kesişme açısı; bir noktanın çevresini boşluksuz kaplama; simetri; düzgün altıgende uzunluk/alan; tokalaşma/kablo bağlamında köşegen.
- A12 | z 3,3,3,3 | Dar/geniş açı sayısında sınır; iki düzgün çokgenin açı ilişkisinden kenar sayıları; düzgün sekizgen/onikigende alan ya da köşegen; eksik/fazla sayılan açı (bankadakinden yapıca farklı).
## HARMAN (1. dönem genel tekrar): 5 soru
Her biri EN AZ İKİ konuyu tek kısa soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konu, ayrıca `konular`: kullanılan bütün konu kimlikleri listesi (metin listesi). Yalnız 11.1.1, 11.2.1, 11.2.2, 11.2.3, 11.2.4 (dörtgenlerde: paralelkenar, yamuk, eşkenar dörtgen, dikdörtgen, kare, deltoidin açı-kenar-köşegen-alan bilgisi). İkililer farklı olsun (ör. 11.2.4+11.2.1: düzgün altıgende oluşan dörtgenin alanı; 11.2.3+11.2.4; 11.2.2+11.2.4; 11.1.1+11.2.4: kenar sayısı ile iç açılar toplamı verisi).
- H1 | z 1 | Kısa iki adım.
- H2 | z 2,2,2 | İki konu.
- H3 | z 3 | Zincirleme.

## ZATEN VAR (bunlara benzer yazma)
- Şekildeki saçılım grafiğine göre $x$ ile $y$ değişkenleri arasındaki ilişki için aşağıdakilerden hangisi söylenebilir?
- Aşağıdaki değişken çiftlerinden hangisi için negatif yönlü bir ilişki beklenir?
- Bir öğrencinin 5 gün boyunca çözdüğü soru sayısı $x$ (yüz), doğru sayısı $y$ (yüz) olmak üzere veriler $(1,2),(2,4),(3,5),(4,7),(5,7)$ noktalarıdır. En küçük kareler yönt
- Bir saçılım grafiğinde çizilen eğilim doğrusu $A(1,12)$ ve $B(9,44)$ noktalarından geçmektedir. Bu doğruya göre $x=6$ için $y$ değeri kaçtır?
- Bir araştırmada $x$ değerleri $10$ ile $30$ arasında alınmış ve eğilim doğrusu $y=0{,}5x+3$ bulunmuştur. Bu doğruyla ilgili aşağıdakilerden hangisi doğrudur?
- Bir veri kümesinde $x$ değerlerinin aritmetik ortalaması $4$, $y$ değerlerinin aritmetik ortalaması $10$'dur. Eğilim doğrusu $y=3x+b$ biçiminde olup ortalama noktasından 
- $(1,2),(2,3),(3,4),(4,5),(5,6)$ ve $(6,20)$ noktalarından oluşan verinin ilk beş noktasına göre eğilim doğrusu $y=x+1$'dir. Altıncı noktanın bu doğruya göre dikey uzaklığ
- Bir şehirde yaz aylarında dondurma satışları ile denizde boğulma vakaları arasında pozitif yönlü bir ilişki bulunmuştur. Bu sonuç için en uygun yorum aşağıdakilerden hang
- Bir araştırmacı, öğrencilerin ders çalışma süresi ile başarısı arasındaki ilişkiyi incelemek için yalnızca okul kütüphanesinde bulunan $20$ öğrenciyle görüşmüştür. Bu ara
- Bir çalışmada haftalık çalışma süresi $x$ (saat), deneme neti $y$ olmak üzere eğilim doğrusu $y=0{,}8x+12$ bulunmuştur. Bu doğruya göre çalışma süresi $5$ saat artarsa ne
- Bir araştırmacı, şekildeki saçılım grafiğine dayanarak "$x$ değişkeni $y$ değişkenini belirler" sonucuna varmıştır. Bu sonuç için aşağıdakilerden hangisi söylenebilir?
- Bir araştırmada A grubu için eğilim doğrusunun eğimi $1{,}2$, B grubu için $0{,}4$ bulunmuştur. Her iki grupta da $x$ ve $y$ aynı birimlerle ölçüldüğüne göre aşağıdakiler
- Bir yayında, kesik bir $y$ ekseni kullanılarak ($y$ ekseni $90$'dan başlatılarak) iki sütunun yükseklikleri $92$ ve $96$ gösterilmiştir. Sütunların görünümü ne gibi bir y
- Bir çalışmada $y=-1{,}5x+60$ eğilim doğrusu bulunmuş ve verilerdeki $x$ değerleri $10$ ile $25$ arasında kalmıştır. Bu çalışmayla ilgili aşağıdakilerden hangisi doğru bir
- Şekildeki dörtgen için aşağıdakilerden hangisi doğrudur?
- Aşağıdakilerden hangisi dışbükey çokgenin tanımına uygundur?
- Köşeleri sırasıyla verilen çokgenlerden hangisi içbükeydir?
- Bir içbükey dörtgenin iç açılarından biri $230^\circ$, ikisi $35^\circ$ ve $45^\circ$'dir. Dördüncü açı kaç derecedir?
- Kenar sayısı $8$ olan bir içbükey çokgenin $180^\circ$'den büyük en çok kaç iç açısı olabilir?
- Bir doğru, dışbükey bir çokgenin sınırını (kenarları üzerinde bir doğru parçası oluşturmayacak biçimde) en çok kaç noktada kesebilir?
- Aşağıdakilerden hangisi her zaman dışbükey bir çokgendir?
- Dışbükey bir altıgenin iç açıları toplamı kaç derecedir?
- Düzgün on iki kenarlı çokgenin bir iç açısı kaç derecedir?
- Dışbükey bir çokgenin köşegen sayısı $27$'dir. Bu çokgenin kenar sayısı kaçtır?
- Düzgün bir çokgenin bir dış açısı $18^\circ$'dir. Bu çokgenin köşegen sayısı kaçtır?
- İç açıları toplamı $1980^\circ$ olan dışbükey çokgenin kenar sayısı kaçtır?
- Dışbükey $11$ kenarlı bir çokgenin bir köşesinden çizilen köşegenler çokgeni kaç üçgene ayırır?
- Dışbükey bir çokgenin bir iç açısı dışındaki iç açılarının toplamı $1700^\circ$'dir. Bu çokgenin kenar sayısı kaçtır?
- Dışbükey bir çokgenin köşegen sayısı, kenar sayısının $4$ katıdır. Bu çokgenin kenar sayısı kaçtır?
- $ABCDEFGH$ düzgün sekizgeninde $m(\widehat{ACE})$ kaç derecedir?
- Düzgün bir çokgenin bir iç açısı, bir dış açısının $5$ katıdır. Bu çokgenin kenar sayısı kaçtır?
- Düzgün beşgenin bir iç açısı kaç derecedir?
- Aşağıdaki korelasyon katsayısı ($r$) değerlerinden hangisi, iki nicel değişken arasındaki en güçlü negatif yönlü doğrusal ilişkiyi gösterir?
- $(2,5),(4,9),(6,13),(8,17)$ noktalarının hepsi bir doğru üzerindedir. Bu doğru eğilim doğrusu olarak kullanılırsa $x=10$ için tahmin edilen $y$ değeri kaçtır?
- Aşağıdaki araştırma sorularından hangisi iki nicel değişken arasındaki ilişkiyi incelemeye uygundur?
- Bir veri kümesinde $x$ değerlerinin ortalaması $6$, $y$ değerlerinin ortalaması $20$ ve eğilim doğrusunun eğimi $2{,}5$'tir. Bu doğruya göre $x=10$ için tahmin kaçtır?
- Bir lisede devamsızlık gün sayısı $x$ ve deneme neti $y$ olmak üzere eğilim doğrusu $y=-1{,}5x+48$ bulunmuştur. Bu doğrunun eğimiyle ilgili hangi yorum doğrudur?
- $(1,3),(2,5),(3,4),(4,7),(5,6)$ noktalarına en küçük kareler yöntemiyle uydurulan eğilim doğrusu $y=0{,}8x+2{,}6$'dır. Bu doğruya göre $x=6$ için tahmin kaçtır?
- Bir eğilim doğrusunun eğimi $0$ olarak bulunmuştur. Bu durum için aşağıdakilerden hangisi söylenebilir?
- Şekildeki saçılım grafiğine çizilecek eğilim doğrusu için aşağıdakilerden hangisi doğrudur?
- Bir veri kümesinde $x$ değerlerinin ortalaması $5$, $y$ değerlerinin ortalaması $12$'dir. Eğilim doğrusu $x=9$ için $20$ tahminini verdiğine göre $x=2$ için tahmin kaçtır
- Bir yürüyüşçünün aldığı yol $y$ (km), süre $x$ (dakika) olmak üzere eğilim doğrusu $y=0{,}5x+2$'dir. Süre saat cinsinden $t$ ile ölçülürse ($x=60t$) doğrunun eğimi kaç ol
- Bir saçılım grafiğinde noktalar "U" harfine benzer biçimde dağılmaktadır. Bu grafik için aşağıdakilerden hangisi söylenebilir?
- Bir eğilim doğrusu $y=0{,}6x+4$ olup verilerdeki $x$ değerleri $20$ ile $60$ arasındadır. Aşağıdaki $x$ değerlerinden hangisi için yapılan tahmin en güvenilirdir?
- Bir ilkokulda ayakkabı numarası büyük olan çocukların okuma testi puanlarının da yüksek olduğu görülmüştür. Bu sonuç için en uygun açıklama hangisidir?
- Bir araştırmada iki değişken arasında güçlü bir ilişki bulunmuştur. Aşağıdaki yorumlardan hangisi doğrudur?
- Bir araştırmacı "gençlerin günlük internet kullanım süresi" üzerine anketi yalnızca sosyal medya hesabı olan gençlere uygulamıştır. Bu çalışmanın temel zayıflığı aşağıdak
- Bir raporda, $20$ noktalık veride yalnızca bir noktanın diğerlerinden çok uzakta olduğu ve eğilim doğrusunun eğiminin bu nokta yüzünden belirgin biçimde değiştiği belirti
- Bir araştırmada günlük okuma süresi $x$ (dakika) ve okunan sayfa sayısı $y$ için eğilim doğrusu $y=2x+10$ bulunmuştur. Bu doğrunun yorumuyla ilgili aşağıdakilerden hangis
- Bir araştırmada A ve B gruplarının her birinde $x$ ile $y$ arasında pozitif yönlü ilişki bulunmuştur. Ancak iki grup birleştirildiğinde ilişki negatif yönlü görünmektedir
- Bir yazar "reklam harcaması iki katına çıkınca satışlar da iki katına çıkar" demiştir. Eğilim doğrusu $y=0{,}5x+40$ ($x$: harcama, $y$: satış) olduğuna göre harcama $10$'
- Bir ankette "Bu kadar pahalı ve gereksiz olan kantin ürünlerinden memnun musunuz?" sorusu sorulmuştur. Bu sorunun sakıncası nedir?
- A çalışması $5$ kişiyle, B çalışması $500$ kişiyle yapılmış ve ikisinde de iki değişken arasında benzer ilişki bulunmuştur. Aşağıdaki yorumlardan hangisi daha uygundur?
- Bir haberde "çok spor yapan kişiler daha mutludur" sonucuna ulaşılmış ve "spor yapmak mutluluğu artırır" denilmiştir. Bu çıkarım için aşağıdakilerden hangisi söylenebilir
- Bir veri kümesinde $x$ değerlerinin ortalaması $6$, $y$ değerlerinin ortalaması $20$'dir. Aşağıdaki doğrulardan hangisi bu verinin eğilim doğrusu OLAMAZ?
- Bir gazetede aynı verileri gösteren grafiğin $x$ ekseninde $0-10$ aralığı ile $10-100$ aralığı eşit uzunlukta çizilmiştir. Bu grafik için en uygun yorum hangisidir?
- Bir grafikte $y$ ekseni $30$'dan başlatılarak değerleri $40$ ve $50$ olan iki sütun çizilmiştir. Sütunlar $30$ çizgisinden itibaren çizildiğine göre uzun sütun kısa sütun
- İki araştırmacı aynı veriye $y=2x+1$ ve $y=2{,}5x-1$ doğrularını eğilim doğrusu olarak önermiştir. Bu iki doğrunun aynı tahmini verdiği $x$ değeri kaçtır?
- Şekildeki saçılım grafiğinde sağ alttaki tek nokta, diğer noktaların oluşturduğu örüntüden çok uzaktadır. Bu nokta veri kümesinden çıkarılırsa aşağıdakilerden hangisi olu
- Şekildeki çokgenin $180^\circ$'den büyük kaç iç açısı vardır?
- Köşeleri sırasıyla verilen çokgenlerden hangisi dışbükeydir?
- Bir çokgenin köşegenlerinden en az biri çokgenin dışında kalıyorsa bu çokgen için aşağıdakilerden hangisi söylenebilir?
- Şekilde numaralanmış üç çokgen verilmiştir. Bunlardan hangileri dışbükeydir?
- Aşağıdakilerden hangisi içbükey bir çokgenin özelliği DEĞİLDİR?
- Aşağıdaki çokgenlerden hangisinin içbükey olan bir örneği yoktur?
- Şekildeki $ABCDE$ beşgeninin köşegenlerinden kaç tanesi çokgenin dışında kalır?
- Bir içbükey beşgenin iç açılarının ölçüleri $40^\circ$, $70^\circ$, $x$, $2x$ ve $220^\circ$'dir. $x$ kaçtır?
- Köşeleri $A(0,0)$, $B(10,0)$, $C(10,8)$, $D(5,k)$ ve $E(0,8)$ olan $ABCDE$ beşgeni dışbükey olacağına göre $k$'nın alabileceği en küçük tam sayı değeri kaçtır?
- Şekildeki $ABCDEF$ çokgeninin köşegenlerinden kaç tanesi (uç noktaları dışında) tamamen çokgenin içinde kalır?
- I. Dışbükey bir çokgenin bütün iç açıları $180^\circ$'den küçüktür.
II. İki iç açısı $180^\circ$'den büyük olan bir dörtgen çizilebilir.
III. Üç iç açısı $180^\circ$'den 
- Şekildeki dışbükey $ABCDEF$ altıgeninde beş iç açının ölçüsü verilmiştir. $x$ kaç derecedir?
- Dışbükey bir üçgenin ve dışbükey bir yirmigenin dış açılarının (her köşede bir dış açı alınarak) toplamları arasındaki fark kaç derecedir?
- Düzgün sekizgenin kaç simetri ekseni vardır?
- Bir robot başladığı noktadan $2$ m ilerleyip sola $24^\circ$ dönüyor ve bu işlemi tekrar tekrar yapıyor. Robot başladığı noktaya ve başladığı yöne ilk kez döndüğünde topl
- Bir dışbükey çokgenin köşegen sayısı $35$'tir. Bu çokgenin iç açıları toplamı kaç derecedir?
- Dışbükey bir beşgenin dış açılarının ölçüleri $1:2:3:4:5$ oranındadır. Bu beşgenin en büyük iç açısı kaç derecedir?
- Şekildeki $ABCDEF$ düzgün altıgeninin bir kenarı $4$ cm'dir. $A$, $C$ ve $E$ köşeleri birleştirilerek $ACE$ üçgeni elde ediliyor. Bu üçgenin alanı kaç $\text{cm}^2$'dir?
- $ABCDE$ düzgün beşgeninde $[AC]$ ile $[BE]$ köşegenleri $P$ noktasında kesişiyor. $m(\widehat{APB})$ kaç derecedir?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "$A$ makinesi her $12$ dakikada, $B$ makinesi her $18$ dakikada bir sinyal verir. Belirli bir anda $A$'nın son sinyalinin üzerinden $4$ dakika, $B$'nin son sinyalinin üzerinden $10$ dakika geçmiştir. Bu andan itibaren $100$ dakika içinde ($100.$ dakika dahil) iki makine kaç kez aynı anda sinyal verir?", "o": ["4", "3", "2", "5"], "dogru": "3", "hata": ["$100\\div36$ sonucunu yukarı yuvarlayıp ($3$) başlangıç anını da ekleyerek $4$ bulur.", "DOĞRU", "İlk ortak sinyali ($8.$ dakika) atlar, yalnız $36$'nın katlarını ($36$ ve $72$) sayar.", "Yalnız $B$ makinesine bakar ($100\\div18$ işleminin tam kısmı $5$)."], "a": "$A$ $12-4=8$, $B$ $18-10=8$ dakika sonra sinyal verir; ilk ortak sinyal $8.$ dakikadadır. Sonra ortak sinyaller $12$ ve $18$'in en küçük ortak katı olan $36$ dakikada bir gelir: $8,\\ 44,\\ 80$ ($116>100$). Toplam $3$ kez."}
{"s": "Bir torbada yalnızca sarı, yeşil ve kırmızı toplam 12 top vardır. Her renkten en az bir top vardır. Sarı top sayısı yeşil top sayısından, yeşil top sayısı kırmızı top sayısından fazladır. Torbada en çok kaç sarı top olabilir?", "o": ["11", "10", "8", "9"], "dogru": "9", "hata": ["Yeşil topun hiç olmayabileceğini düşünmüş.", "Yeşilin kırmızıdan fazla olması koşulunu atlayıp ikisini 1 almış.", "Yeşili kırmızıdan 2 fazla alarak gereğinden fazla top ayırmış.", "DOĞRU"], "a": "Sarı en çok olsun diye diğerleri en az olmalı: kırmızı 1, yeşil 2. Sarı $12-1-2=9$ olur; $9>2>1$ koşulu sağlanır."}
{"s": "Bozuk bir musluk her saniye $1$ damla su damlatmaktadır. $20$ damla suyun hacmi $1$ mL olduğuna göre bu musluktan bir günde kaç litre su boşa akar?", "o": ["$4\\,320$", "$432$", "$4{,}32$", "$43{,}2$"], "dogru": "$4{,}32$", "hata": ["Sonucu mL olarak bırakır, litreye çevirmez.", "$1$ litreyi $10$ mL sanır.", "DOĞRU", "$1$ litreyi $100$ mL sanır."], "a": "Bir günde $24\\cdot60\\cdot60=86\\,400$ damla akar. $86\\,400\\div20=4\\,320$ mL su eder. $1$ litre $1\\,000$ mL olduğundan $4\\,320$ mL $=4{,}32$ litredir."}

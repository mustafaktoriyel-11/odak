# Tip listesi B: 9. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 34'ünde şekil olsun.
SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon formülü, dizi/toplam sembolü, modüler aritmetik gösterimi, olasılık hesabı YOK.
Ek kurallar (önceki partilerde çıkan hatalar):
- Her algoritmayı Python'da GERÇEKTEN çalıştır; doğru cevabı ve hatalı yürütmelerin sonucunu oradan al. Hata cümlesi o yanlış şıkkın sayısını gerçekten versin.
- Algoritma adımları köke sığmaz: "kod" ya da "akis" şekline yaz; kökte "Şekildeki algoritma ..." de, adımları yineleme. İki satırlık kısa kural kökte kalabilir.
- Algoritma dili hep aynı olsun: "n sayısını al", "T ← 0", "T ← T + n", "n > 0 olduğu sürece tekrarla:", "Eğer n çift ise ...", "değilse ...", "T değerini yaz". Döngünün içi girintili. Programlama dili sözcüğü (print, while, mod, %, //, ==, dizi) YOK; "n'nin 3 ile bölümünden kalan" yaz. ← işareti geçen İLK kökte değil, her kökte gerekiyorsa kısaca açıkla ("← : sağdaki değer soldakine yazılır").
- Algoritma sonlansın; elle yürütme en çok 6-7 tur sürsün (uzun işlem zorluk değildir). Giriş kümesi açık olsun (pozitif tam sayı, doğal sayı).
- Şekil cevabı göstermesin. Akış şemasında her karardan "Evet" ve "Hayır" çıksın, ok yönleri doğru olsun.
- Aynı düşünceyi iki soruda yineleme; aynı algoritmayı yalnız sayısını değiştirerek kullanma. Aynı kök kalıbını yineleme, her soru başka cümleyle başlasın. Alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın.

## 9.5.2 Mantık bağlaçları ve niceleyiciler (32 soru)
Bu 32 soruda `konu` "9.5.2" ve ayrıca `kazanim` alanı: M1-M4'te "9.5.2", M5-M7'de "9.5.3".
Var: "ve", "veya", "ya da", "ise" bağlaçları ile "her", "bazı" niceleyicilerinin algoritmadaki koşullarda ve matematik cümlelerinde anlamı; doğrulama, karşıt örnek, kısa ispat. "veya": en az biri; "ya da": yalnız biri (kökte "ya da (yalnız biri)" diye hatırlat). "Bazı": en az bir tane.
YOK: doğruluk tablosu, $\land,\lor,\Rightarrow,\forall,\exists$ sembolleri, önerme/p-q harfleri, "ancak ve ancak", De Morgan, karşıt-ters adı, totoloji; ön koşulu sağlanmayan "ise" cümlesinin doğru sayılması SORULMAZ ("kuralı hangi durum bozar" sorulur).
Hatalar: "veya"yı "yalnız biri" sanma; "ve" yerine "veya" uygulama; "ise"yi tersinden okuma; "bazı"yı "yalnız bir kısmı" ya da "çoğu" sanma; birkaç örneği "her" için ispat sayma; "her"i çürütmek için hepsinin yanlış olması gerektiğini sanma.
- M1 | z 1,1,1,2,2,3 | "ve / veya / ya da" koşullu algoritma: hangi giriş hangi çıktıyı verir, koşulu kaç sayı sağlar, bağlaç değişirse sonuç nasıl değişir.
- M2 | z 1,1,2,2 | "ise": kuralı bozan durum, kuralı denetlemek için bakılması gerekenler, iç içe "ise".
- M3 | z 1,1,2,2,3 | Listeyi tarayan algoritmada "her" ve "bazı": denetim ne zaman erken biter, hangi adım "her"i, hangisi "bazı"yı denetler, hangi listede iki algoritma aynı sonucu verir.
- M4 | z 1,2,3 | Nesneleri iki ya da üç özelliğe göre sınıflandıran akış şeması ("akis").
- M5 | z 1,1,2,2,3 | "Her ..." cümlesine karşıt örnek, "bazı ..." cümlesini gösteren örnek; cümlelerin doğruluğu (tek/çift, bölünebilme, asal, rasyonel/irrasyonel, kareler).
- M6 | z 1,2,2,2 | Kısa ispat ya da doğrulama: eksik adım, ilk hatalı adım (yalnız bir adım yanlış olsun), algoritmayla sınamanın neyi gösterip neyi göstermediği. "Her tek sayının karesi tektir" örneği KULLANILMAZ.
- M7 | z 1,1,2,2,3 | Koşulu matematik diline çevirme: aralıklar ve birleşim/kesişim, mutlak değer eşitsizliği, bölünebilme koşulları; aynı anlama gelen koşul.
## HARMAN: 24 soru
Her biri konulardan EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın, yapay yan yana koyma olmasın. `tip` "H1" ... "H24"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2, `zorluk` ile karıştırma). GEÇERLİ kimlikler yalnız: 9.1.1, 9.1.2, 9.1.3, 9.1.4, 9.2.1, 9.2.2, 9.2.3, 9.3.1, 9.4.1, 9.4.2, 9.4.3, 9.4.4, 9.4.5, 9.5.1.
- Eski konular (12 soru, H1-H12; 9.5.1 KULLANILMAZ) | z 1,1,1,2,2,2,2,2,2,2,3,3 | Asıl konu: 9.4.4 (3), 9.4.2 (1), 9.4.3 (1), 9.1.1 (1), 9.1.2 (1), 9.1.4 (1), 9.2.1 (1), 9.2.2 (1), 9.2.3 (1), 9.4.1 (1).
- Algoritma + eski konu (12 soru, H13-H24) | z 1,1,2,2,2,2,2,2,2,2,3,3 | `konular` içinde 9.5.1 ve bir eski konu. Asıl konu 9.5.1 (6), kalan 6'sı eski konu (9.1.1, 9.1.4, 9.2.1, 9.2.2, 9.3.1, 9.4.1). Örnek düşünceler: üç uzunluğun üçgen oluşturup oluşturmadığını denetleyen akış şeması; $|x-3|$ hesaplayan "eğer ... ise ... değilse"; bir noktayı art arda yansıtan döngü; doğrusal fonksiyonda sabit artış döngüsü. "ve/veya" bağlaçlı koşul KULLANMA (iki karar kutusu kullan).
Konu bilgisi: 9.1.1 üslü-köklü, eşlenik, bilimsel gösterim; 9.1.2 aralık ve küme işlemleri; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme; 9.4.2 eşlik/benzerlik koşulları; 9.4.3 paralelle benzer üçgen; 9.4.4 Tales, Öklid, Pisagor. Alan oranı, açıortay/kenarortay teoremi, bileşke/ters fonksiyon, küp özdeşliği, sonsuz iç içe kök, "a*b" işlem tanımı YOK.
Geometri şekillerinde uzunluğu kökte adıyla ver ($|AB|=10$ cm); açılar "aci", dik açı "dik" ile; şekil ölçülerle orantılı ve üçgen gerçekten kurulabilir olsun.

## ZATEN VAR (bunlara benzer yazma)
- (harman) Şekildeki $ABC$ ve $DEF$ üçgenleri için $\triangle ABC\cong\triangle DEF$'dir. $|AB|=(3x-2)$ cm ve $|DE|=(x+8)$ cm olduğuna göre $|AB|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninin kenar uzunlukları $3$ cm, $5$ cm ve $6$ cm'dir. $ABC$'ye benzer $DEF$ üçgeninin en kısa kenarı $x$ cm'dir. $DEF$ üçgeninin çevresini veren $f(x)
- (harman) Şekildeki dik üçgenin dik kenarları $|AB|=\sqrt{18}$ cm ve $|AC|=\sqrt{32}$ cm'dir. Buna göre hipotenüs $|BC|$ kaç cm'dir?
- (harman) Şekilde $f(x)=7-\dfrac{7x}{24}$ fonksiyonunun grafiği verilmiştir. Grafik $y$ eksenini $A$, $x$ eksenini $B$ noktasında kestiğine göre $|AB|$ kaç birimdir?
- (harman) Şekilde $ABC$ üçgeninin $BC$ doğrusuna göre yansıması $A'BC$ üçgenidir. $|AB|=7$ cm, $|AC|=9$ cm ve $|BC|=8$ cm olduğuna göre $ABA'C$ dörtgeninin çevresi kaç cm'dir?
- (harman) Kenar uzunlukları $8$ cm, $15$ cm ve $x$ cm olan üçgende $x\ge 15$'tir. Bu üçgen dar açılı olduğuna göre $x$'in alabileceği değerlerin aralığı aşağıdakilerden hangisidir?
- (harman) Şekildeki üçgenlerde $\triangle ABC\cong\triangle DEF$, $m(\widehat{A})=(3x+5)^\circ$, $m(\widehat{E})=70^\circ$ ve $m(\widehat{F})=(2x+5)^\circ$'dir. Buna göre $m(\wideh
- (harman) Şekildeki üçgenlerde $\triangle ABC\sim\triangle DEF$'dir. $x>2$ olmak üzere $|AB|=(x-2)$ cm, $|BC|=(x^2-4)$ cm ve $|DE|=3$ cm olduğuna göre $|EF|$'nin $x$ türünden değer
- (harman) Dik kenarlarının uzunlukları toplamı $49$ m, alanı $180$ m$^2$ olan dik üçgen biçimindeki bir arsanın en uzun kenarı kaç m'dir?
- (harman) Şekildeki üçgenlerde $\triangle ABC\cong\triangle DEF$, $|AB|=5$ cm ve $|EF|=9$ cm'dir. $|DF|$ santimetre cinsinden tam sayı olduğuna göre kaç farklı değer alabilir?
- (harman) Şekildeki $ABC$ üçgeninde $[DE]\parallel[BC]$, $D\in[AB]$, $E\in[AC]$'dir. $|AD|=4$ cm, $|DB|=6$ cm, $|DE|=(2x-1)$ cm ve $|BC|\le 30$ cm olduğuna göre $x$'in alabileceği 
- (harman) Şekilde $d_1 \parallel d_2 \parallel d_3$'tür; $k$ doğrusu bunları $A$, $B$, $C$'de, $m$ doğrusu $D$, $E$, $F$'de kesiyor. $|AB|=|x-4|$ cm, $|BC|=6$ cm, $|DE|=4$ cm ve $|
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $[AH]\perp[BC]$'dir. $|BH|=\sqrt2$ cm ve $|HC|=\sqrt8$ cm olduğuna göre $|AH|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $D$, $E\in[BC]$, $|AB|=|AC|$ ve $|AD|=|AE|$'dir. $|BD|=(3x-5)$ cm, $|CE|=(x+7)$ cm ve $|AB|-|AD|=4$ cm olduğuna göre $ABC$'nin çevresi $ADE$'nin
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $|AB|=9$ cm, $|AC|=6$ cm'dir. $ADEF$ bir dikdörtgen; $D\in[AB]$, $E\in[BC]$, $F\in[AC]$ ve $|AF|=x$ cm'dir. $P(x)$ dikdörtgenin ç
- (harman) Şekildeki $ABC$ üçgeninde $[AH]\perp[BC]$, $|BH|=6$ cm ve $|HC|=15$ cm'dir. $[AC]$ kenarı $[AB]$ kenarından $7$ cm uzun olduğuna göre $ABC$ üçgeninin alanı kaç cm$^2$'dir
- (harman) $\sqrt{75}$ sayısı aşağıdakilerden hangisiyle çarpılırsa sonuç bir rasyonel sayı olur?
- (harman) $\left[-\sqrt5,\ \sqrt{17}\right]$ kapalı aralığında kaç tane tam sayı vardır?
- (harman) $\sqrt{85^2-84^2}$ ifadesinin değeri kaçtır?
- (harman) Şekildeki doğrusal grafik, bir depodaki su miktarının zamana göre değişimini göstermektedir. Depoda $80$ L su kaldığı an, boşalma başladıktan kaç dakika sonradır?
- (harman) $f(x)=|x-3|+2$ fonksiyonu veriliyor. $f(x)=7$ eşitliğini sağlayan $x$ değerlerinin çarpımı kaçtır?
- (harman) İki kenarının uzunluğu $6$ cm ve $11$ cm olan bir üçgenin çevresinin santimetre cinsinden alabileceği bütün gerçek sayı değerlerinin kümesi aşağıdakilerden hangisidir?
- (harman) $8^{x-1}=4^{x+2}$ olduğuna göre $x$ kaçtır?
- (harman) Şekilde $A$ aralığı verilmiştir. $B$ kümesi $5-2x<1$ eşitsizliğinin gerçek sayılardaki çözüm kümesi olduğuna göre $A\cup B$ aşağıdakilerden hangisidir?
- (harman) Aşağıdakilerden hangisi $\sqrt3$ ile $\sqrt5$ arasında bulunan bir irrasyonel sayıdır?
- (harman) $(2x-1)^2=(x+4)^2$ denklemini sağlayan $x$ gerçek sayılarının toplamı kaçtır?
- (harman) Şekilde $f(x)=2x+1$ ve $g(x)=7-x$ fonksiyonlarının grafikleri verilmiştir. $f(x)>g(x)>0$ koşulunu sağlayan $x$ değerlerinin kümesi aşağıdakilerden hangisidir?
- (harman) $20$'den büyük olmayan doğal sayılardan kaç tanesi $|x-7|\ge 4$ eşitsizliğini sağlar?
- (harman) Şekildeki doğrusal $f$ fonksiyonunun grafiği orijin etrafında $180^\circ$ döndürülerek $g$ fonksiyonunun grafiği elde ediliyor. Buna göre $g(x)$ aşağıdakilerden hangisidi
- (harman) $a=\sqrt7-2$ olduğuna göre aşağıdaki ifadelerden hangisi bir rasyonel sayıdır?
- (harman) Doğrusal bir $f$ fonksiyonu için $f(1)=5$'tir ve her $x$ gerçek sayısı için $f(x+2)-f(x)=6$ olmaktadır. $f(x)\le20$ eşitsizliğini sağlayan en büyük $x$ tam sayısı kaçtır?
- (harman) Boyları $30$ cm ve $20$ cm olan iki mum aynı anda yakılıyor. Uzun mum dakikada $3$ cm, kısa mum dakikada $1$ cm kısalıyor. Kaç dakika sonra kısa mumun boyu öbürünün boyun
- (harman) $f(x)=|x-1|+2$ fonksiyonunun grafiği $3$ birim sola ve $5$ birim aşağı ötelenerek $g$ fonksiyonunun grafiği elde ediliyor. $g$'nin grafiğinin $x$ eksenini kestiği noktala
- (harman) $x=3+2\sqrt2$ olduğuna göre $\sqrt{x}+\dfrac{1}{\sqrt{x}}$ ifadesinin değeri kaçtır?
- (harman) $m$ bir tam sayı, $A=(-\infty,\,2m-1]$ ve $B=[m+3,\,\infty)$'dur. $A\cap B$ kümesinde tam olarak $3$ tam sayı bulunduğuna göre $m$ kaçtır?
- (harman) $x$ pozitif bir gerçek sayı ve $x-\dfrac1x=3$ olduğuna göre $x^2-\dfrac{1}{x^2}$ ifadesinin değeri kaçtır?
- (harman) İkizkenar bir üçgenin iki kenarının uzunluğu $\sqrt{12}$ cm ve $\sqrt{48}$ cm'dir. Bu üçgenin çevresi kaç cm'dir?
- (harman) Şekildeki üçgende uzunluklar cm cinsindendir. $x$'in alabileceği gerçek sayı değerlerinin kümesi $B$ ve $A=[5,\,14)$ olduğuna göre $A\cap B$ kümesinde kaç tam sayı vardır
- (harman) $f(x)=\sqrt3\,x$ fonksiyonunda aşağıdaki $x$ değerlerinden hangisi için $f(x)$ bir rasyonel sayı olur?
- (harman) $(x-4)\cdot(|x+1|-6)=0$ denklemini sağlayan farklı $x$ değerlerinin toplamı kaçtır?
- (harman) $f(x)=(x+3)^2-(x-3)^2$ fonksiyonunun en sade biçimi aşağıdakilerden hangisidir?
- (harman) Şekilde doğrusal $f$ fonksiyonunun grafiği verilmiştir. $f(x)>0$ olan $x$ değerlerinin kümesi aşağıdakilerden hangisidir?
- (harman) $A$, $m(x)=3-|x-1|$ fonksiyonunun görüntü kümesi ve $B=[-2,\,\infty)$ olduğuna göre $A\cap B$ aşağıdakilerden hangisidir?
- (harman) $f(x)=2x-1$ fonksiyonunun grafiği $x$ ekseni boyunca $3$ birim sağa ötelenirse hangi fonksiyonun grafiği elde edilir?
- (harman) $\dfrac{\sqrt7+\sqrt3}{\sqrt7-\sqrt3}+\dfrac{\sqrt7-\sqrt3}{\sqrt7+\sqrt3}$ toplamının değeri kaçtır?
- (harman) $6{,}4\cdot10^{10}$ baytlık bir bellek kartının $1{,}2\cdot10^{10}$ baytı doludur. Her biri $2{,}5\cdot10^{8}$ bayt olan videolardan bu karta en çok kaç tane daha ekleneb
- (harman) $n$, $100$'den küçük veya $100$'e eşit bir pozitif tam sayıdır. $\sqrt{12n}$ sayısı doğal sayı olacak biçimde kaç farklı $n$ vardır?
- (harman) $A$ kümesi $|x-1|\le4$ eşitsizliğinin çözüm kümesi, $B$ kümesi ise şekilde gösterilen aralıktır. $A\setminus B$ aşağıdakilerden hangisidir?
- (harman) $f(x)=5-2x$ fonksiyonunun tanım kümesi şekildeki $A$ aralığıdır. Görüntü kümesindeki pozitif tam sayıların toplamı kaçtır?
- (harman) “$a$ ve $b$ irrasyonel sayılar ise $(a+b)^2$ de irrasyoneldir.” önermesinin YANLIŞ olduğunu gösteren örnek aşağıdakilerden hangisidir?
- (harman) $A$, $|2x-3|\le5$ eşitsizliğinin gerçek sayılardaki çözüm kümesidir. I. $A$'da $6$ tam sayı vardır. II. $A$'da $4$'ten küçük olanların en büyüğü olan bir rasyonel sayı va
- (harman) Şekildeki üçgende $x$, $(x-6)(x-9)=0$ denklemini sağlamaktadır. Uzunluklar cm cinsinden olduğuna göre üçgenin çevresi kaç cm'dir?
- (harman) Şekildeki ikizkenar üçgende taban açılarından her biri $x^\circ$, tepe açısı $y^\circ$'dir. $y=f(x)$ fonksiyonu için aşağıdakilerden hangisi doğrudur?
- (harman) Şekilde $f(x)=3x+6$ fonksiyonunun grafiği verilmiştir. Bu grafiğin $y$ eksenine göre yansıması çiziliyor. İki doğru ile $x$ ekseni arasında kalan üçgenin alanı kaç birimk
- (harman) Şekilde $m$ mutlak değer fonksiyonunun grafiği verilmiştir. Grafik önce $x$ eksenine göre yansıtılıp sonra $4$ birim yukarı ötelenirse hangi fonksiyonun grafiği elde edil
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{A})=(2x+10)^\circ$ ve $|BC|>|AC|$'dir. Buna göre $x$ kaç farklı tam sayı değeri alabilir?
- (harman) $P(a,\,2)$ noktası $y$ eksenine göre yansıtılıp sonra $8$ birim sağa ötelenince $P'$ noktası elde ediliyor. $|PP'|=14$ birim olduğuna göre $a$'nın alabileceği değerlerin 
- (harman) $a$ bir tam sayı, $A=\{x\in\mathbb{R}: |x-a|<5\}$ ve $B=[4,\,\infty)$'dur. $A\cap B$ kümesinde tam olarak $2$ tam sayı bulunduğuna göre $a$ kaçtır?
- (harman) $a$ ve $b$ pozitif gerçek sayılar, $a-b=2\sqrt7$ ve $ab=18$'dir. Buna göre $a^2-b^2$ kaçtır?
- (harman) $f(x)=(12-2k)x+k+2$ doğrusal fonksiyonu artandır ve grafiği I., II. ve III. bölgelerden geçmektedir. Bu koşulları sağlayan $k$ tam sayılarının toplamı kaçtır?
- (harman) Şekildeki doğrular, $A$ ve $B$ firmalarının $x$ saatlik hizmet ücretlerini (TL) gösteriyor: $A(x)=50+6x$, $B(x)=110+2x$. İki ücret arasındaki farkın en fazla $20$ TL oldu
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{C})<m(\widehat{B})<m(\widehat{A})$'dır. Uzunluklar cm cinsindendir. $|AC|$ bir tam sayı olduğuna göre $|AC|$'nin alabileceği değerle
- (harman) $\left(\sqrt{12}-\sqrt3\right)^2$ ifadesinin değeri kaçtır?
- (harman) $f(x)=x+2$ fonksiyonunun tanım kümesi $A=[-1,3)$, görüntü kümesi $B$ olduğuna göre $A\cap B$ aşağıdakilerden hangisidir?
- (harman) İki kenarının uzunluğu $\sqrt{18}$ cm ve $\sqrt{2}$ cm olan bir üçgenin üçüncü kenarının uzunluğu kaç cm olabilir?
- (harman) $-2<3x+1\le10$ eşitsizliğini sağlayan $x$ tam sayılarının toplamı kaçtır?
- (harman) $f$ doğrusal fonksiyonu için $f(2)=-6$ ve $f(5)=3$'tür. $f$'nin grafiği eksenlerle birlikte bir üçgen oluşturduğuna göre bu üçgenin alanı kaç birimkaredir?
- (harman) Bir üçgenin kenar uzunlukları $5$ cm, $8$ cm ve $|x-4|$ cm'dir. Buna göre $x$ kaç farklı tam sayı değeri alabilir?
- (harman) $ABC$ üçgeninde $m(\widehat A)=(x+20)^\circ$, $m(\widehat B)=(2x-10)^\circ$ ve $m(\widehat C)=(3x+20)^\circ$'dir. Bu üçgenin kenar uzunlukları arasındaki doğru sıralama h
- (harman) $f(x)=|x-1|-3$ fonksiyonunun grafiği eksenleri üç noktada kesmektedir. Bu üç noktanın köşe olduğu üçgenin alanı kaç birimkaredir?
- (harman) $x=\sqrt5+\sqrt3$ ve $y=\sqrt5-\sqrt3$ olmak üzere $x^2y^2+x^2+y^2$ ifadesinin değeri kaçtır?
- (harman) $f(x)=-3x+1$ fonksiyonu $[-1,\ 1{,}5)$ aralığında tanımlıdır. $f$'nin görüntü kümesinde kaç tam sayı vardır?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde $x=-1$ ve $x=4$ doğruları ile $P(2,3)$ noktası verilmiştir. $P$ noktası önce $x=-1$, sonra $x=4$ doğrusuna göre yansıtılarak $P_1$; önce $x=4$, sonra $x=-1$ doğrusuna göre yansıtılarak $P_2$ noktası elde ediliyor. $|P_1P_2|$ kaç birimdir?", "o": ["$40$", "$5$", "$10$", "$20$", "$0$"], "dogru": "$20$", "hata": ["İki sıranın kaydırmalarını ($20+20$) aynı yönde sanıp toplar.", "Doğrular arasındaki uzaklığı cevap sanır.", "Tek bir sıranın kaydırma miktarını ($2\\cdot5$) uzaklık sanır.", "DOĞRU", "Yansımaların sırasının sonucu değiştirmediğini sanır."], "a": "Paralel iki doğruya art arda yansıma, doğrular arası uzaklığın $2$ katı kadar öteleme verir; yönü sıraya bağlıdır. $P_1=(12,3)$, $P_2=(-8,3)$ bulunur. $|P_1P_2|=12-(-8)=20$ birim."}
{"s": "Bir otoparkta $A$ tarifesinde ilk $3$ saat için toplam $30$ TL alınır, sonraki her saat için $5$ TL eklenir. $B$ tarifesinde her saat için $8$ TL alınır. Park süresi tam saat olarak hesaplanıyor. $A$ tarifesinin $B$ tarifesinden daha ucuz olması için en az kaç saat park edilmelidir?", "o": ["$10$", "$4$", "$6$", "$5$", "$11$"], "dogru": "$6$", "hata": ["$30\\div3$ işlemini yapıp eşitlik sonucunu alır.", "Yalnız ilk $3$ saatlik sabit ücreti ($30$ TL) kullanır: $30<8t$.", "DOĞRU", "Ücretlerin eşit olduğu $5$ saati de $A$ için ucuz sayar.", "İlk $3$ saat kuralını unutup $5t+30<8t$ yazar."], "a": "$t>3$ için $A$ ücreti $30+5(t-3)=5t+15$ TL'dir. $5t+15<8t$ ise $t>5$ olur. $t\\le3$ için $A=30$ TL, $B=8t\\le24$ olduğundan $A$ ucuz değildir. $t=5$ iken ücretler eşittir; en az $6$ saat gerekir."}
{"s": "Ayşe'nin $6$ cm ve $9$ cm uzunluğunda iki çubuğu vardır. Kutuda boyları $3$ cm'den $21$ cm'e kadar $3$'er cm farkla artan yedi farklı çubuk bulunmaktadır. Ayşe bu çubuklardan birini üçüncü kenar olarak seçip üçgen oluşturacaktır. Kaç farklı çubukla üçgen oluşturabilir?", "o": ["$4$", "$5$", "$6$", "$7$", "$3$"], "dogru": "$3$", "hata": ["Yalnız toplam koşulunu ($x<15$) kullanır.", "Eşitlik durumlarını ($3$ ve $15$ cm) de üçgen oluşturur sanır.", "Yalnız fark koşulunu ($x>3$) kullanır.", "Hiçbir koşul aramaz, tüm çubukları sayar.", "DOĞRU"], "a": "Üçüncü kenar $x$ ise $9-6<x<9+6$, yani $3<x<15$ olmalıdır. Kutudaki uygun boylar $6$, $9$ ve $12$ cm'dir; $3$ ve $15$ cm'de üçgen oluşmaz. Cevap $3$."}

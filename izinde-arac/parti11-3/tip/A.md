# Tip listesi A: 11. sınıf, 56 soru (11.3.2 28 + 11.4.1 28). "z" sütunundaki her sayı bir soru demektir. En az 28 soruda şekil ("koor"+"egri", "birim", "tablo") olsun.
Bu sorular 11 Mart - 7 Nisan'da sorulacak. Düz formül sorusu YAZMA; ZATEN VAR'daki aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma (12. sınıf sorularını da tara). Üç adımı geçen uzun işlem YOK.
Eğriyi Python ifadesiyle ver; çizilen eğri kökteki kuralla AYNI olsun, asimptotu `kesik` ile çiz. Şekil cevabı yazmasın. Kökte verilen değeri şekilde yineleme. Uzunluk/ölçü gerekiyorsa köke yaz, şekildeki etiket belirsiz kalmasın. Şekil süs olmasın: soru şekil olmadan çözülüyorsa şekil koyma. π'li eksende etiketler "π/2", "−π/2" biçiminde.
## 11.3.2 Trigonometrik denklemler (28 soru, `konu` "11.3.2")
SINIR: Denklemler $g(x)=0$ ya da $g(x)=h(x)$ biçimindedir, trigonometrik fonksiyonların YALNIZ BİRİNCİ KUVVETİ geçer ($k\cdot\sin(mx\pm r)\pm s$ ve cos, tan, cot). Bilinenler: birim çember, özel açılar, bölgelere göre işaret, periyot, $\sin(\pi-x)=\sin x$, $\cos(-x)=\cos x$, $\cos\left(\frac{\pi}{2}-x\right)=\sin x$, grafikler.
YOK: $\sin^2x$'li (ikinci dereceye dönüşen) denklem, çarpanlara ayrılan denklem, toplam-fark, yarım açı ve dönüşüm formülleri, $a\sin x+b\cos x=c$, arcsin/ters trigonometrik fonksiyon, sekant/kosekant, trigonometrik eşitsizlik, üstel/logaritmik ifade.
Aralık HER kökte açık yazılsın, uçların dahil olup olmadığına dikkat et; kök sayısını Python'la sayısal da doğrula. Genel çözüm soruluyorsa $k\in\mathbb{Z}$ yaz.
Hatalar: yalnız bir kökü bulma (ikinci bölgedeki kökü unutma); $\cos$'te $\pi-x$, $\sin$'de $-x$ kullanma; $\sin2x=a$'da yalnız $[0,2\pi]$'deki $2x$ değerlerini alıp kökleri eksik bulma; $m$'ye bölerken periyodu bölmeyi unutma; $\tan$'da periyodu $2\pi$ alma; işareti (bölgeyi) yanlış seçme; aralık ucunu dahil etme/etmeme; tanımsız değeri kök sayma; $|c|>1$ iken kök var sanma.
- A1 | z 1,1,1,1 | Temel denklem, verilen aralıkta kök ya da kök sayısı ($\sin$, $\cos$, $\tan$, $\cot$ birer kez); en az 2'si birim çember ya da grafikten.
- A2 | z 1,1,1,2 | Grafik okuma: $y=f(x)$ eğrisi ile yatay doğrunun kesişimleri; kesişim noktalarının apsisleri, simetriden kökler toplamı.
- A3 | z 1,2,2,2 | $k\cdot f(mx\pm r)\pm s=0$: kök sayısı, en küçük pozitif kök, köklerin toplamı, genel çözüm kümesi.
- A4 | z 2,2,3,3 | $g(x)=h(x)$: $\sin(mx+r)=\sin(nx+t)$, $\cos$ ile $\cos$, $\sin$ ile $\cos$ (tümler açı ile), $\sin x=\sqrt3\cos x$ gibi $\tan$'a indirgenen.
- A5 | z 2,2,3 | Parametre: denklemin kökü olması/olmaması ya da tam $n$ kökü olması için $k$, $m$ ya da $s$ (görüntü kümesi ve periyotla).
- A6 | z 1,2,2,2,2,3 | Gerçek yaşam problemi; ALTI AYRI bağlam (ör. dönme dolap, salıncak/sarkaç, gölge boyu, eğik düzlem, gelgit, eğik atış yüksekliği dışında güneşlenme süresi, piston, müzik teli, su çarkı). Belirli değere ilk/ikinci ulaşma anı, belirli değerin üstünde kalınan süre (grafik ve iki kökle; eşitsizlik adı geçmeden). Model kökte verilsin, sayılar gerçekçi olsun, kökler özel açılardan çıksın.
- A7 | z 2,2,3 | Bir öğrencinin çözümünde hatalı adım/eksik kök; iki strateji karşılaştırma; köklerden denklemin kuralını bulma. "Kaçıncı adımda" sorusunda tek ve kesin bir hatalı adım olsun.
## 11.4.1 Üstel fonksiyonlar (28 soru, `konu` "11.4.1")
SINIR: $f(x)=a^x$ ($a>0$, $a\ne1$) ve $g(x)=k\cdot f(mx\pm r)\pm s$; $e$ sayısı ($e\approx2{,}72$) ve $e^x$. Nitel özellikler: tanım ve görüntü kümesi, işaret, artan-azalan, sıfır, bire bir, örten, en büyük/en küçük değerin olmayışı, teklik-çiftlik. "Asimptot" sözcüğünü ilk geçtiği kökte açıkla ("grafiğin yaklaştığı ama kesmediği yatay doğru") ya da yalnız bu açıklamayı yaz.
YOK: logaritma, ters fonksiyon (sonraki konu), üstel denklem ve eşitsizlik ÇÖZME problemi ($4^x-6\cdot2^x+8=0$ gibi; sonraki konu), bileşke fonksiyon ($2^{x^2}$, $2^{\sin x}$), dizi, limit, türev. Aynı tabana getirip üsleri eşitleyerek tek değer bulmak ($2^x=\frac18$) serbest.
Hatalar: $0<a<1$'de artan sanma; $a^{-x}$ ile $-a^x$'i karıştırma; ötelemenin yönünü ters alma; $s$'yi görüntü kümesine katmama; $k<0$'da görüntü kümesinin yönünü çevirmeme; $f(x+y)=f(x)+f(y)$ sanma; $k\cdot a^x$'i $(ka)^x$ sanma; $a^0=0$ alma; yüzde artışta çarpan yerine artışı kullanma, doğrusal artış sanma; $m$ kat periyotta üssü yanlış kurma.
- A8 | z 1,1,1,1 | Referans fonksiyon: grafikten taban, artan/azalan, $(0,1)$ noktası, tablodan üsteli doğrusaldan ayırma.
- A9 | z 1,2,2 | Fonksiyonel özellik ($f(x+y)=f(x)f(y)$, $f(x+2)/f(x)$ sabit), iki farklı tabanlı grafiği karşılaştırma ($x<0$ ve $x>0$ için), $e^x$'in $2^x$ ve $3^x$ arasındaki yeri.
- A10 | z 1,1,2,2,2 | Dönüşümler: grafikten kural, kuraldan nitel özellik; öteleme ile çarpmanın aynı grafiği vermesi ($2^{x+3}=8\cdot2^x$); $x$ ve $y$ eksenine göre yansıma.
- A11 | z 2,2,3,3 | Görüntü kümesi, sıfır, işaret, kısıtlanmış aralıkta en büyük/en küçük değer; $a$, $k$, $m$, $s$ parametrelerini koşullardan bulma ya da işaretlerini grafikten belirleme.
- A12 | z 1,2,2,2,2,3 | Modelleme, ALTI AYRI bağlam: bakteri bölünmesi, bileşik kâr payı/faiz (yıllık, dönemlik), nüfus artışı, ilaç ya da ışık azalması, telefon değer kaybı, haber yayılması. Çarpan ile yüzde ilişkisi, belirli süre sonraki değer, iki modeli karşılaştırma, modeli kurma. Ağır üs alma yok; gerekiyorsa değer kökte verilsin.
- A13 | z 1,2,2,2,3,3 | Muhakeme: önerme değerlendirme, karşı örnek, $k,m,r,s$ değişince değişmeyen özellik, bire birlikten eşitlik, örten olması için değer kümesi, tek/çift ($a^x+a^{-x}$), tablodaki hatalı değer.

## ZATEN VAR (bunlara benzer yazma)
- Uzunluğu $90$ cm olan bir sarkaç bir uçtan öbür uca giderken $40^\circ$'lik açı tarıyor. Sarkacın alt ucundaki nokta bu sırada kaç cm yol alır?
- Yarıçapı $35$ cm olan bir tekerlek düz yolda kaymadan $2{,}1$ m ilerliyor. Bu sırada tekerlek merkezi etrafında toplam kaç radyan dönmüştür?
- Ölçüsü $-1000^\circ$ olan yönlü açının esas ölçüsü kaç derecedir?
- Ölçüsü $-\dfrac{47\pi}{5}$ radyan olan yönlü açının esas ölçüsü kaç radyandır?
- Bir duvar saati $14.00$'ten aynı gün $19.40$'a kadar çalışıyor. Bu sürede yelkovanın taradığı yönlü açının esas ölçüsü kaç radyandır? (Pozitif yön saa
- Şekildeki birim çember üzerinde, $\alpha$ açısının bitim kolundaki $P$ noktası verilmiştir. $\cos\alpha$ kaçtır?
- Şekilde $\alpha$ açısının bitim kolu birim çemberi $P\left(-\dfrac{12}{13},-\dfrac{5}{13}\right)$ noktasında kesiyor. Buna göre $\cot\alpha$ kaçtır?
- Şekildeki birim çember üzerinde bulunan $P$ noktası ikinci bölgededir ve ordinatı, apsisinin $-2$ katıdır. $\alpha$ açısı için $\sin\alpha-\cos\alpha$
- $x=4$ (radyan) için $\sin x$, $\cos x$ ve $\tan x$ değerlerinin işaretleri, bu sırayla, aşağıdakilerden hangisidir?
- Şekilde bitim kolu dördüncü bölgede olan $\alpha$ açısı için $\tan\alpha=-\dfrac43$'tür. Buna göre $5\sin\alpha+10\cos\alpha$ kaçtır?
- $a=\sin200^\circ$, $b=\cos200^\circ$ ve $c=\tan200^\circ$ olsun. Şekildeki birim çemberden yararlanarak yapılan doğru sıralama hangisidir?
- Şekildeki birim çemberde $\alpha$ açısına karşılık gelen nokta $P(a,b)$'dir. $\sin(\pi+\alpha)+\cos(-\alpha)-\cos\left(\dfrac{\pi}{2}-\alpha\right)$ i
- Şekildeki $P$ noktasının $y$ eksenine göre simetriği $Q$, orijine göre simetriği $R$'dir. $Q$ ve $R$ noktalarına karşılık gelen açılar sırasıyla $\bet
- $[0,2\pi]$ aralığındaki kaç farklı $x$ değeri için $\tan x+\cot x$ ifadesi tanımsızdır?
- $\cos x\ne0$ iken $\dfrac{\cos x}{1-\sin x}-\tan x$ sadeleştiriliyor. 1) $\dfrac{\cos x}{1-\sin x}-\dfrac{\sin x}{\cos x}$ 2) $\dfrac{\cos^2x-\sin x(1
- Şekildeki birim çemberde $A(1,0)$, $O$ merkez ve $0<\alpha<\dfrac{\pi}{2}$'dir. $[OP$ ışını $x=1$ doğrusunu $T$'de kesiyor. $OAT$ üçgeninin alanı, $OA
- Şekilde $f(x)=\cos x$ fonksiyonunun $[-\pi,2\pi]$ aralığındaki grafiği verilmiştir. $f$'nin bu aralıktaki sıfırlarının toplamı kaçtır?
- Aşağıdaki kurallarla verilen fonksiyonlardan hangisi tek fonksiyondur?
- $f(x)=\cot x$ fonksiyonunun en geniş tanım kümesi ile görüntü kümesi aşağıdakilerden hangisidir? ($k\in\mathbb{Z}$)
- Şekilde $f(x)=\sin x$ fonksiyonunun grafiği verilmiştir. $[0,2\pi]$ aralığında $f$ aşağıdaki aralıkların hangisinde azalandır?
- $(0,2\pi)$ aralığının aşağıdaki alt aralıklarından hangisinde $\sin x$ azalan, $\cos x$ ise artandır?
- Şekilde $y=\sin x$ grafiği verilmiştir. $[0,2\pi]$ üzerinde $g(x)=|\sin x|$'in en büyük değerini aldığı $x$'lerin toplamı $p$, en küçük değerini aldığ
- Gerçek sayılarda tanımlı $f$ fonksiyonunun esas periyodu (en küçük pozitif $T$) $4$'tür. Şekilde $[0,8]$ aralığındaki grafiği verilmiştir. Buna göre $
- Şekilde $y=\sin x$ grafiği verilmiştir. Bu grafik en az kaç birim sağa ötelenirse $y=\cos x$ grafiği elde edilir?
- Şekilde bir kısmı verilen basamak fonksiyonu $f$, her $x$ için $f(x+3)=f(x)$ eşitliğini sağlıyor. Buna göre $f(16)-f(-4)$ kaçtır?
- $f(x)=\cos x$ fonksiyonu aşağıdaki aralıkların hangisine kısıtlanırsa bire bir olur?
- $f:\left[\dfrac{\pi}{2},\dfrac{7\pi}{6}\right]\to B$, $f(x)=\sin x$ fonksiyonu örtendir. Şekilde $y=\sin x$ grafiği verildiğine göre $B$ kümesi hangis
- $f:\left[\dfrac{\pi}{3},m\right]\to\left[n,\dfrac12\right]$, $f(x)=\cos x$ fonksiyonu bire bir ve örtendir. $m$ alabileceği en büyük değeri aldığında 
- I. $\tan x$ fonksiyonu tanım kümesinin tamamında artandır. II. Her $x$ gerçek sayısı için $|\sin(x+\pi)|=|\sin x|$ olur. III. $a<b$ ve $\cos a<\cos b$
- Aşağıdaki önermelerden hangisi YANLIŞTIR?
- Şekilde $g(x)=k\cdot\cos x$ fonksiyonunun grafiği verilmiştir. $k$ kaçtır?
- $g(x)=\sin x+s$ fonksiyonunun en küçük değeri $-5$'tir. Buna göre $g$'nin en büyük değeri kaçtır?
- Şekilde $m>0$ olmak üzere $g(x)=\cos mx$ fonksiyonunun grafiği verilmiştir. $m$ kaçtır?
- Şekilde grafiği verilen fonksiyonun kuralı aşağıdakilerden hangisidir?
- Şekildeki grafik aşağıdaki fonksiyonlardan hangisine aittir?
- Şekilde $b>0$ olmak üzere $f(x)=a\cos bx+c$ fonksiyonunun grafiği verilmiştir. $a+b+c$ kaçtır?
- Şekilde $f$ fonksiyonunun iki düşey asimptot arasındaki grafiği verilmiştir. $\left(\dfrac{\pi}{2},3\right)$ noktası grafiğin üzerinde olduğuna göre $
- Şekilde $y=\sin 2x$ grafiği verilmiştir. $y=\sin\left(2x-\dfrac{\pi}{3}\right)$ grafiği, bu grafikten nasıl elde edilir?
- Şekilde grafiği verilen $f(x)=\sin x+1$ fonksiyonunun grafiği önce $y$ eksenine, sonra $x$ eksenine göre yansıtılıyor. Elde edilen grafik hangi fonksi
- Şekildeki $y=\cos x$ grafiği sırayla: $\dfrac{\pi}{4}$ birim sağa ötelenir, apsisler yarıya indirilir, ordinatlar $3$ ile çarpılır, $1$ birim aşağı öt
- $m>0$ olmak üzere $f(x)=\sin mx$ ile $g(x)=\tan\dfrac{x}{3}$ fonksiyonlarının esas periyotları (en küçük pozitif $T$) eşittir. $m$ kaçtır?
- $m>0$ olmak üzere $f(x)=4\cot mx+1$ fonksiyonunun esas periyodu (en küçük pozitif $T$) $\dfrac{\pi}{5}$'tir. Buna göre $h(x)=\sin\dfrac{mx}{2}$ fonksi
- Şekilde $k>0$, $m>0$ ve $0\le r\le\pi$ olmak üzere $f(x)=k\cos(mx-r)$ fonksiyonunun grafiği verilmiştir. $k\cdot m\cdot r$ kaçtır?
- Şekildeki grafik $f(x)=k\cos(mx+r)+s$ fonksiyonuna aittir. $k<0$, $m>0$ ve $0<r<2\pi$ olduğuna göre $k\cdot r+m\cdot s$ kaçtır?
- $f(x)=2-5\cos x$ fonksiyonunun görüntü kümesi aşağıdakilerden hangisidir?
- $f(x)=3\sin 2x-4$ fonksiyonunun en büyük değeri ile en küçük değerinin çarpımı kaçtır?
- $f(x)=\tan 2x$ fonksiyonunun en geniş tanım kümesi aşağıdakilerden hangisidir? ($k\in\mathbb{Z}$)
- $f(x)=\cos 2x$ fonksiyonu aşağıdaki aralıkların hangisinde artandır?
- Şekilde $y=\sin x$ grafiği verilmiştir. $[0,2\pi]$ aralığında $g(x)=2\sin\left(x-\dfrac{\pi}{3}\right)+1$ fonksiyonunun maksimum noktası hangisidir?
- Şekilde $y=\sin 2x$ grafiği verilmiştir. $f(x)=4\sin 2x-1$ fonksiyonunun $\left[\dfrac{\pi}{6},\dfrac{\pi}{3}\right]$ aralığında aldığı en büyük değer
- Bir dönme dolaba binen kişinin yerden yüksekliği, $t$ dakika sonra $h(t)=22-20\cos\dfrac{\pi t}{6}$ metredir. Binişten $8$ dakika sonra bu kişi yerden
- Bir limanda gece $00.00$'dan $t$ saat sonra su derinliği $d(t)=3\sin\dfrac{\pi t}{6}+8$ metredir. $0\le t\le24$ iken su en yüksek düzeye ikinci kez sa
- Bir yayın ucundaki cismin zeminden yüksekliği, $t$ saniye sonra $y(t)=6\cos(4\pi t)+20$ santimetredir. Cisim $1$ dakikada kaç tam salınım yapar?
- Bir şehirde yılın $t$'inci günündeki gündüz süresi $G(t)$ saat, periyodu $365$ gün olan sinüs biçimli bir modelle veriliyor. Tablodaki bilgilere uyan 
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. $g(x)=k-2\sin mx$ ($m>0$) fonksiyonunun en büyük değeri $f$'ninkine eşit, esas periyodu ise $f$'ninkini
- $f(x)=\cos^2x-\sin x+1$ fonksiyonunun görüntü kümesi aşağıdakilerden hangisidir?
- $f(x)=3^{x}$ fonksiyonu için $f(2)+f(-1)$ toplamı kaçtır?
- $f(x)=2^{x}-3$ fonksiyonunun grafiğinin yatay asimptotunun denklemi aşağıdakilerden hangisidir?
- $f(x)=a^{x}$ ve $f(3)=125$ olduğuna göre $f(-1)$ kaçtır?
- $f(x)=a\cdot b^{x}$ biçimindeki bir fonksiyonda $b>0$, $f(1)=6$ ve $f(3)=24$ olduğuna göre $f(4)$ kaçtır?
- $f(x)=(m-3)^{x}$ fonksiyonunun artan olması için $m$'nin alabileceği değerlerin kümesi aşağıdakilerden hangisidir?
- Bir bakteri kültüründe bakteri sayısı her $3$ saatte bir iki katına çıkmaktadır. Başlangıçta $100$ bakteri varsa $12$ saat sonra bakteri sayısı kaç ol
- $f(x)=4^{x}-2^{x+2}+7$ fonksiyonunun alabileceği en küçük değer kaçtır?
- $f(x)=2^{x}$ fonksiyonu için $f(5)-f(3)$ farkı kaçtır?
- $f(x)=\left(\dfrac{1}{2}\right)^{x}$ fonksiyonu için $f(-3)$ kaçtır?
- $f(x)=3^{x}+1$ fonksiyonunun grafiği $y$ eksenini kestiği noktanın ordinatı kaçtır?
- $f(x)=5^{x-1}+2$ fonksiyonunun görüntü kümesi aşağıdakilerden hangisidir?
- $a=2^{30}$, $b=3^{20}$ ve $c=5^{10}$ olduğuna göre aşağıdaki sıralamalardan hangisi doğrudur?
- $f(x)=a^{x}$ fonksiyonunun grafiği $(-2,16)$ noktasından geçmektedir. Buna göre $f(3)$ kaçtır?
- $f(x)=2^{x}$ ve $f(a)=5$ olduğuna göre $f(a+3)+f(a-1)$ toplamı kaçtır?
- $3^{x+1}-3^{x}=54$ eşitliğini sağlayan $x$ değeri kaçtır?
- $a>0$ olmak üzere $2^{a}+2^{-a}=\dfrac{5}{2}$ olduğuna göre $a$ kaçtır?
- $f(x)=2^{x}+2^{-x}$ fonksiyonunun alabileceği en küçük değer kaçtır?
- Aşağıdaki fonksiyonlardan hangisi $\mathbb{R}$ üzerinde azalandır?
- $y=3^{x}$ grafiği $2$ birim sağa ve $1$ birim yukarı ötelenerek $f$ fonksiyonunun grafiği elde ediliyor. Buna göre $f(4)$ kaçtır?
- $3^{x}=a$ olduğuna göre $9^{x+1}-3^{x+2}$ ifadesinin $a$ cinsinden eşiti aşağıdakilerden hangisidir?
- Şekilde, $f(x)=a^{x}$ fonksiyonunun grafiği ve grafik üzerindeki $A$ noktası verilmiştir. Buna göre her $x$ gerçek sayısı için $f(x+2)$ ifadesinin $f(
- $a>0$ ve $a\neq1$ olmak üzere $f(x)=a^{x}$ fonksiyonu için aşağıdakilerden hangisi her zaman doğrudur?
- Şekilde grafiği verilen $f$ fonksiyonunun yatay asimptotu kesikli çizgiyle gösterilmiştir. Buna göre $f$ fonksiyonunun görüntü kümesi aşağıdakilerden 
- $f(x)=3^{x}$ olmak üzere $f(a)=4$ ve $f(b)=5$ olduğuna göre $f(2a-b)$ kaçtır?
- Şekilde $f(x)=a^{x}$ fonksiyonunun grafiği ve grafik üzerindeki $C(2,9)$ noktası verilmiştir. Grafik üzerinde apsisleri $1$ ve $3$ olan noktalar $A$ v
- $y=-2^{x}$ fonksiyonunun grafiği önce $2$ birim sola, sonra $3$ birim yukarı ötelenerek $g$ fonksiyonunun grafiği elde ediliyor. Buna göre $g(0)$ kaçt
- $a$ bir tam sayı olmak üzere $f(x)=(a-3)^{-x}-a$ fonksiyonu azalandır ve grafiğinin yatay asimptotu $y=-7$ doğrusunun üstünde ya da üzerindedir. Buna 
- $f(x)=3^{x}$ olmak üzere $\dfrac{f(x^{2}-2)}{f(x)}=81$ eşitliğini sağlayan $x$ gerçek sayılarının kareleri toplamı kaçtır?
- Şekilde $f(x)=a^{x}$ ve $g(x)=b^{x}$ fonksiyonlarının grafikleri, bu grafiklerin $x=1$ doğrusunu kestiği $A$ ve $B$ noktalarıyla verilmiştir. $B$ nokt
- $f(x)=a^{x-1}+b$ fonksiyonunun görüntü kümesi $(-3,\infty)$ ve $f(3)-f(2)=20$ olduğuna göre $f(0)$ kaçtır?
- Şekilde $y=2^{x}$ ve $y=x^{2}$ fonksiyonlarının grafikleri, kesişim noktalarından ikisi işaretlenerek verilmiştir. Buna göre $2^{x}=x^{2}$ denkleminin
- Şekilde $f(x)=a^{x}$ fonksiyonunun grafiği ve grafik üzerindeki $A$ noktası verilmiştir. $a_{n}=f(n)$ ($n\in\mathbb{Z}^{+}$) olarak tanımlanan dizinin
- $y=2^x$ grafiği $y$ eksenine göre yansıtılıp dikey doğrultuda ötelenerek şekildeki $g$ grafiği elde edilmiştir. Kesikli doğru grafiğin asimptotudur. B
- $(a_n)$ bir aritmetik dizi ve $a_1=1$'dir. $f(x)=2^x$ olmak üzere $b_n=f(a_n)$ dizisi ortak çarpanı $8$ olan bir geometrik dizidir. Buna göre $a_4$ ka
- $a>1$ için $f(x)=a^x$ grafiğinin $y$ eksenine göre yansıması $g$'nin grafiğidir. Şekildeki $A$ noktası $f$, $B$ noktası $g$ üzerindedir ve $|AB|=4$ bi

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "$a$ bir tam sayı olmak üzere $f(x)=(a-3)^{-x}-a$ fonksiyonu azalandır ve grafiğinin yatay asimptotu $y=-7$ doğrusunun üstünde ya da üzerindedir. Buna göre $a$'nın kaç farklı değeri vardır?", "o": ["$4$", "$3$", "$2$", "$5$", "$0$"], "dogru": "$3$", "hata": ["Taban $1$ olan $a=4$ değerini de sayar.", "DOĞRU", "$a=7$ değerini dışarıda bırakır.", "$a-3\\ge0$ alır ($a=3,4,5,6,7$).", "$(a-3)^{-x}$ için $0<a-3<1$ alır."], "a": "$(a-3)^{-x}=\\left(\\dfrac{1}{a-3}\\right)^{x}$ azalan olmalı: $0<\\dfrac1{a-3}<1$, yani $a>4$. Asimptot $y=-a\\ge-7$ ise $a\\le7$. $a=5,6,7$ olmak üzere $3$ değer vardır."}
{"s": "Şekildeki örüntü eş kibrit çöpleriyle oluşturulmuştur; her adımda şekle sağdan iki kareli bir sütun ekleniyor. $190$ kibrit çöpüyle bu örüntünün en çok kaçıncı şekli tek başına yapılabilir?", "o": ["$38$", "$63$", "$46$", "$37$", "$23$"], "dogru": "$37$", "hata": ["Genel terimi $5n$ alır, $2$ çöpü unutur.", "Şekilleri tek sıra kareler sanıp $3n+1$ kullanır.", "Her adımda $5$ yerine $4$ çöp eklendiğini sanır ($4n+3$).", "DOĞRU", "Her kareyi ayrı $4$ çöple sayar ($8n$)."], "a": "$n.$ şekilde $3n$ yatay ve $2(n+1)$ dikey çöp vardır: $a_{n}=5n+2$. $5n+2\\le190$ ise $n\\le37{,}6$. En çok $37.$ şekil yapılabilir."}
{"s": "Bir limanda gece $00.00$'dan $t$ saat sonra su derinliği $d(t)=3\\sin\\dfrac{\\pi t}{6}+8$ metredir. $0\\le t\\le24$ iken su en yüksek düzeye ikinci kez saat kaçta ulaşır ve derinlik kaç metre olur?", "o": ["Saat $09.00$; $11$ m", "Saat $12.00$; $11$ m", "Saat $15.00$; $3$ m", "Saat $15.00$; $8$ m", "Saat $15.00$; $11$ m"], "dogru": "Saat $15.00$; $11$ m", "hata": ["En yüksek an yerine en alçak anın saatini alır.", "İkinci tepeyi bir periyot sonunda sanır.", "Genliği derinlik sanır.", "Orta düzeyi en yüksek derinlik sanır.", "DOĞRU"], "a": "Periyot $12$ saattir. Sinüs ilk kez $\\dfrac{\\pi t}{6}=\\dfrac{\\pi}{2}$, yani $t=3$'te $1$ olur; ikinci kez $t=15$'te. Derinlik $3+8=11$ m."}

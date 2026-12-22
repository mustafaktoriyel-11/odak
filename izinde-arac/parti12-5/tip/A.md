# Tip listesi A: 12. sınıf, 56 soru (22 değişken değiştirme, 6 belirsiz integral ikinci tur, 14 Riemann toplamı, 14 harman). "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil ya da tablo olsun (Riemann'ın en az 9'u şekilli).
SINIR (hepsi): 12. sınıf, 2018 programı, mayıs. Türev ve integral kuralı yalnız $c$, $ax^n$ ($n$ rasyonel; integralde $n\ne-1$) ve bunlardan toplam, fark, sabit çarpımla kurulanlar için var; türevde çarpım, bölüm, zincir de var. $\sin,\cos,\tan,\ln,\log,e^x,a^x$ TÜREVİ ve İNTEGRALİ YOK; $\int\dfrac1x\,dx$, kısmi integral, basit kesirlere ayırma, trigonometrik dönüşüm, ikinci türev, L'Hospital YOK. ALAN HESABI YOK (belirli integralle alan bulma, "taralı bölgenin alanı", iki eğri arası, grafikten üçgen/yamuk alanıyla integral: haziranda işlenecek); tek istisna A dosyasındaki Riemann toplamı. $\int_a^x f(t)\,dt$ (üst sınırı değişken integral) ve türevi YOK. 9-11. sınıf bilgisi serbest.
$\int$ içinde `\,dx` yaz; sınırlar `\int_{0}^{2}`. İntegral sabiti "$c$" (kökte "$c$ gerçek sayı"). Köklü ve paydalı ifadede tanım koşulunu yaz ($x>0$ gibi). Parçalı fonksiyonu sözle yaz (\begin{cases} yasak): "$x<2$ için $f(x)=x+1$, $x\ge2$ için $f(x)=3x-3$". Kuralsız $f$ için "türevlenebilir" / "sürekli" koşulunu yaz ($\int f'$ içeren sorularda $f'$ de sürekli olsun). Aynı integrali veren iki şık (açılmış/açılmamış, sabiti farklı) olmasın: şıkların türevlerini sympy ile karşılaştır.
Şekil cevabı ELE VERMEZ; çizim kuralla birebir uyuşur. Okunacak her nokta ızgara kesişiminde olsun, eksende sayısı yazsın. Eğri "koor" içinde "egri":[{"f":"x**3-3*x"}] ya da "parabol" ile çizilir; büyük değerde "yadim" ve "esit":false. `kazanim` alanını başlıkta verildiği gibi koy. `zorluk` 1-3 sayı, `konular` liste: karıştırma.
Süs şekli YOK: şekil ya da tablo ancak soruda okunacak bilgi taşıyorsa.
## 12.6.1 Değişken değiştirme — `kazanim`: "12.6.1.2" (22 soru)
Var: $u=g(x)$, $du=g'(x)\,dx$; $\int (ax+b)^n\,dx$, $\int g'(x)\,(g(x))^n\,dx$ ($n$ tam ya da rasyonel, $n\ne-1$), $\int f'(g(x))\,g'(x)\,dx=f(g(x))+c$. BELİRLİ integral YOK.
Hatalar: $dx$'i dönüştürmeyi unutma ($\dfrac1a$ çarpanı eksik); $a$ ile bölmek yerine çarpma; yeni üsse bölmeme; $u$ yerine yazmayı unutma; içteki türevi iki kez sayma; işaret ($u=3-x$ için $du=-dx$); köklü ifadenin üssünü yanlış alma.
- A1 | z 1,1,1,1,1,1,1 | Doğru $u$ seçimi ve $du$; integralin $u$ cinsinden yazılışı; $\int(ax+b)^n dx$; $\int g'(x)g(x)^n dx$ doğrudan; $\int f'(ax+b)\,dx$.
- A2 | z 2,2,2,2,2,2,2,2,2,2,2 | Katsayı düzeltmeli ($x\,dx=\dfrac12du$); köklü ve paydalı; $f'$ ve bir nokta verilip bir değer; eğimi verilen eğri; $f$, $g$ değer tablosuyla $\int f'(g(x))g'(x)\,dx$'in bir ilkelinin değeri; $\int f(x)\cdot f'(x)\,dx$; $\int f(x)\,dx=F(x)+c$ verilip $\int f(3x-1)\,dx$; hatalı adım bulma (tablo); eşitlikten bilinmeyen katsayı/üs; değişim hızından miktar; açarak ve değişken değiştirerek bulunan iki sonucun sabit farkı.
- A3 | z 3,3,3,3 | $\int x\sqrt{x+a}\,dx$ ya da $\int x(x-a)^n dx$ ($x$'i $u$ cinsinden yazma); $\int x^3(x^2+a)^n dx$; $f(x)$ ile $f'(x)$ arasında verilen eşitlikten ($f'(x)\cdot f(x)^2=\dots$) $f$'yi bulma; $f'$ grafiği/teğet bilgisiyle zincirleme. Her biri ayrı kurgu.
## 12.6.1 Belirsiz integral ikinci tur — `kazanim`: "12.6.1.1" (6 soru, `konular` KOYMA)
ZATEN VAR listesindeki 28 sorudan YAPICA farklı kur. Değişken değiştirme gerektirmesin.
- A4 | z 1,1,2,2,2,3 | Ör. $\int\big(f(x)+g(x)\big)dx$ ve $\int\big(f(x)-g(x)\big)dx$ verilip $f$; $\int(\sqrt x+1)^2dx$; iki farklı ilkelin grafiklerinin bir apsisteki uzaklığı başka bilgiyle; iki hareketlinin hızlarından karşılaşma; polinomun derecesi ve başkatsayısı ilişkisi; $f'$ polinomu $f$ ile bağıntılı. 
## 12.6.2 Riemann toplamı — `kazanim`: "12.6.2.1" (14 soru, 17 Mayıs)
Var: yalnız POLİNOM fonksiyonun grafiği ile $x$ ekseni arasındaki bölgenin alanına eş genişlikte dikdörtgenlerle YAKLAŞIK değer; alt toplam, üst toplam, sol uç, sağ uç, orta nokta. Her kökte dikdörtgenlerin yüksekliğinin nasıl alındığı AÇIKÇA yazılır ("her dikdörtgenin yüksekliği, alt aralığın sol ucundaki fonksiyon değeridir"). Fonksiyon aralıkta negatif olmasın. En çok 6 dikdörtgen. Kesin alanı integralle bulma YOK; alan yalnız "toplam, $n$ büyüdükçe hangi sayıya yaklaşır" biçiminde, $n$'ye bağlı toplam kuralı verilerek sorulabilir (en çok 2 soru). Toplam sembolünün formülleri ezberden istenmez.
Şekil: "koor" içinde eğri ile dikdörtgenler "cokgen" olarak ([[x1,0],[x2,0],[x2,h],[x1,h]]). Çizilen dikdörtgenler kökteki seçime uysun; $h$ değerleri şekilde yazmasın.
Hatalar: sol yerine sağ ucu alma; genişlikle çarpmayı unutma; fazladan bir terim ekleme ($n+1$ değer toplama); alt aralık genişliğini yanlış bulma; artan/azalanda alt-üst toplamı karıştırma; yaklaşık değeri kesin alan sanma; ilk/son dikdörtgeni atlama.
- A5 | z 1,1,1,1,1 | Alt aralık genişliği ya da bölme noktası; tek tür toplam (2-4 dikdörtgen); tablodan değerle toplam; hangi toplamın alandan büyük olduğu (artan fonksiyon).
- A6 | z 2,2,2,2,2,2 | Üst ve alt toplam farkı; orta nokta; tepe noktası aralığın içinde olan parabolde alt toplam; toplam verilip katsayı bulma; öğrenci çözümünde hata; dikdörtgen sayısı iki katına çıkınca değişim; gerçek hayat (kemer, arsa sınırı).
- A7 | z 3,3,3 | Üst-alt toplam farkı koşulundan $n$; bölme sayısı bilinmeyen toplam; $n$'ye bağlı kuraldan yaklaşılan değer ve hata payı. Her biri ayrı kurgu.
## H: harman (14 soru)
HEPSİ en az iki konuyu birleştirir. `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (asıl dahil, en az 2). İkinci bilgi, birincisi olmadan kullanılamasın; yapay yan yana koyma değil. Aynı kurgu ikinci kez kullanılmasın. `kazanim` KOYMA. Geçerli konu kimlikleri YALNIZ şunlar: 12.1.1 üstel fonksiyon, 12.1.2 logaritma fonksiyonu, 12.1.3 üstel-logaritmik denklem ve eşitsizlik, 12.2.1 diziler, 12.3.1 toplam-fark ve iki kat açı formülleri, 12.3.2 trigonometrik denklem, 12.4.1 dönüşümler, 12.5.1 limit-süreklilik, 12.5.2 türev, 12.5.3 türevin uygulamaları, 12.6.1 belirsiz integral. 12.6.2 KULLANMA. Asıl konular: 12.6.1 (6; ikinci konular sırayla 12.5.3, 12.5.2, 12.5.1, 12.4.1, 12.2.1, 12.1.2 — hepsi farklı), 12.1.1 (1), 12.1.3 (1), 12.2.1 (1), 12.3.1 (2), 12.3.2 (1), 12.4.1 (1), 12.5.1 (1). Son sekizinde integral yok. Dönüşüm/ters dönüşüm ($\sin a+\sin b$) formülleri, dizinin limiti, sonsuz toplam, doğrunun doğruya göre simetriği YOK. Trigonometrik denklemde aralık kökte yazılır.
- H1 | z 1,1,1 | İki konu birer kısa adım.
- H2 | z 2,2,2,2,2,2,2,2 | İki konu.
- H3 | z 3,3,3 | Zincirleme.

## ZATEN VAR (bunlara benzer yazma)
- $\int (6x^2-4x+5)\,dx$ integrali aşağıdakilerden hangisidir? ($c$ gerçek sayı)
- $x>0$ olmak üzere $\int 6\sqrt{x}\,dx$ integrali aşağıdakilerden hangisidir? ($c$ gerçek sayı)
- $x\ne0$ olmak üzere $\int \dfrac{4}{x^3}\,dx$ integrali aşağıdakilerden hangisidir? ($c$ gerçek sayı)
- $\int f(x)\,dx=x^3-2x^2+7x+c$ olduğuna göre $f(2)$ kaçtır?
- Türevlenebilir $f$ fonksiyonu için $f'(x)=6x^2-4x+1$ ve $f(1)=5$ olduğuna göre $f(2)$ kaçtır?
- Aşağıdakilerden hangisi $f(x)=4x^3-6x$ fonksiyonunun bir ilkelidir?
- $f(x)=\dfrac{d}{dx}\left(\int (x^3-4x+1)\,dx\right)$ olduğuna göre $f(3)$ kaçtır?
- $F$ ve $G$ fonksiyonları aynı $f$ fonksiyonunun gerçek sayılarda tanımlı birer ilkelidir. Tabloya göre $G(4)$ kaçtır?
- $x>0$ ve $n$ rasyonel sayı olmak üzere $\int x^n\,dx=\dfrac34x^{n+1}+c$ olduğuna göre $n$ kaçtır? ($c$ gerçek sayı)
- Şekilde türevlenebilir $f$ fonksiyonunun türevi olan $f'$ fonksiyonunun grafiği verilmiştir. $f(0)=-2$ olduğuna göre $f(x)$ aşağıdakilerden hangisidir?
- Bir eğrinin her $(x, y)$ noktasındaki teğetinin eğimi $2x-3$'tür. Eğri $(2, 1)$ noktasından geçtiğine göre, eğrinin apsisi $5$ olan noktasının ordinatı kaçtır?
- Şekilde türevlenebilir $f$ fonksiyonunun türevinin doğru biçimindeki grafiği verilmiştir. $f(1)=3$ olduğuna göre $f(4)$ kaçtır?
- $f$ üçüncü dereceden bir polinom fonksiyonu olup türevinin grafiği şekildeki paraboldür. $f$'nin yerel maksimum değeri $5$ olduğuna göre yerel minimum değeri kaçtır?
- Doğrusal bir yolda hareket eden aracın hız (m/sn) - zaman (sn) grafiği şekilde verilmiştir. Aracın konumu $s(0)=3$ m olduğuna göre $s(5)$ kaç metredir?
- Doğrusal yolda hareket eden bir cismin ivmesi $a(t)=6t-4$ (m/sn$^2$), ilk hızı $2$ m/sn ve ilk konumu $1$ m'dir. Cismin $t=3$ saniyedeki konumu kaç metredir?
- $\int x\cdot f(x)\,dx=x^3+2x^2+c$ olduğuna göre $f(2)$ kaçtır?
- $x\ne2$ olmak üzere $\int \dfrac{x^3-8}{x-2}\,dx$ integrali aşağıdakilerden hangisidir? ($c$ gerçek sayı)
- Türevlenebilir $f$ ve $g$ fonksiyonlarının bazı değerleri tabloda verilmiştir. $h(x)=\int \big(f'(x)g(x)+f(x)g'(x)\big)\,dx$ ve $h(1)=10$ olduğuna göre $h(3)$ kaçtır?
- Bir tanktaki su miktarı $t=0$ anında $50$ litredir. Su miktarının değişim hızı $0\le t\le 6$ için $12-3t$ (litre/dakika) olduğuna göre $t=6$ anında tankta kaç litre su va
- $x\ne0$ için bir öğrencinin $\int \dfrac{2x^3+x}{x^3}\,dx$ integralini hesaplarken yaptığı adımlar tabloda verilmiştir. İlk hata hangi adımda yapılmıştır?
- Tablodaki $K$, $L$, $M$ ve $N$ fonksiyonlarından hangileri $f(x)=2x-2$ fonksiyonunun birer ilkelidir?
- Türevlenebilir $f$ fonksiyonu için $a$ bir gerçek sayı ve $f'(x)=3x^2+a$'dır. $f$'nin bazı değerleri tabloda verildiğine göre $f(3)$ kaçtır?
- Şekilde aynı fonksiyonun iki ilkeli olan $F$ ve $G$'nin grafikleri verilmiştir. $F(6)=25$ olduğuna göre $G(6)$ kaçtır?
- Gerçek sayılarda sürekli $f$ fonksiyonunun türevi $x<1$ için $f'(x)=4x-1$, $x>1$ için $f'(x)=3x^2+2$'dir. $f(-1)=7$ olduğuna göre $f(2)$ kaçtır?
- Pozitif gerçek sayılarda tanımlı, türevlenebilir $f$ fonksiyonu her $x>0$ için $f(x)+x\cdot f'(x)=3x^2+4x-5$ eşitliğini sağlıyor. $f(2)=5$ olduğuna göre $f(4)$ kaçtır?
- Türevlenebilir $f$ fonksiyonu için $a$ bir gerçek sayı ve $f'(x)=6x+a$'dır. Şekilde $f$'nin grafiğine $A$ noktasında çizilen teğet verilmiştir. Buna göre $f(3)$ kaçtır?
- $f$ üçüncü dereceden bir polinom fonksiyonu olup türevinin grafiği şekildeki paraboldür. $f(-1)=10$ ve $f(3)=-22$ olduğuna göre $f(4)$ kaçtır?
- $m$ ve $n$ gerçek sayılar, $f'(x)=3x^2+(m-2)x+n$'dir. $f$ fonksiyonu tek fonksiyon ve $f(2)=2$ olduğuna göre $f(3)$ kaçtır?
- (harman) $\lim\limits_{x\to4}\log_2\left(\dfrac{x^2-16}{x-4}\right)$ limitinin değeri kaçtır?
- (harman) $\lim\limits_{x\to0}\dfrac{1-\cos2x}{3\sin^2x}$ limitinin değeri kaçtır?
- (harman) $x<2$ için $f(x)=2^{x+a}$, $x\ge2$ için $f(x)=x^2+12$ olarak tanımlanan $f$ fonksiyonu gerçek sayılarda süreklidir. Buna göre $f(0)+f(3)$ kaçtır?
- (harman) Şekilde $y=\log_2x$ grafiği üzerinde $A$ ve $B$ noktaları verilmiştir. Pozitif terimli bir $(a_n)$ geometrik dizisinde $a_1$, $A$'nın apsisi; $a_3$, $B$'nin apsisidir. Bu
- (harman) $k$ bir gerçek sayı olmak üzere $x<k$ için $f(x)=9^x$, $x\ge k$ için $f(x)=4\cdot3^x-3$ olarak tanımlanan $f$ fonksiyonu gerçek sayılarda süreklidir. $k$'nin alabileceği 
- (harman) $(a_n)$ aritmetik dizisinde $a_1=3$'tür. $\lim\limits_{x\to a_4}\dfrac{x^2-(a_4)^2}{x-a_4}=30$ olduğuna göre dizinin ortak farkı kaçtır?
- (harman) $\alpha$ ve $\beta$ dar açılardır. Tabloda pozitif terimli bir geometrik dizinin ilk üç terimi verilmiştir. $\tan\alpha=a_2$ ve $\tan\beta=a_3$ olduğuna göre $\tan(\alpha
- (harman) $\log_{1/2}(\cos2x)=1$ denkleminin $[0,2\pi)$ aralığındaki köklerinin toplamı kaçtır?
- (harman) Şekildeki $P_1$ noktasından başlayarak her $P_{n+1}$ noktası, $P_n$'nin orijin etrafında pozitif yönde $90^\circ$ döndürülüp $2$ birim sağa ötelenmesiyle bulunuyor. $P_{5
- (harman) Genel terimi $a_n=2^{n-3}$ olan dizinin ilk $n$ teriminin çarpımı $1024$'ten büyüktür. Buna göre $n$ en az kaçtır?
- (harman) $y=2^x$ grafiği $y$ eksenine göre yansıtılıp dikey doğrultuda ötelenerek şekildeki $g$ grafiği elde edilmiştir. Kesikli doğru grafiğin asimptotudur. Buna göre $g(-3)$ kaç
- (harman) $f(x)=3^x$ fonksiyonunun ters fonksiyonu $g$'dir. Buna göre $g\left(f(2)\cdot f(5)\right)$ değeri kaçtır?
- (harman) Bir aritmetik dizinin ilk terimi $\log_2 3$, ikinci terimi $\log_2 6$'dır. Buna göre bu dizinin $5$. terimi aşağıdakilerden hangisidir?
- (harman) $0<x<\dfrac{\pi}{2}$ olmak üzere $2^{\sin x}=\sqrt2$ denkleminin çözümü aşağıdakilerden hangisidir?
- (harman) $(a_n)$ bir aritmetik dizi ve $a_1=1$'dir. $f(x)=2^x$ olmak üzere $b_n=f(a_n)$ dizisi ortak çarpanı $8$ olan bir geometrik dizidir. Buna göre $a_4$ kaçtır?
- (harman) $a>1$ için $f(x)=a^x$ grafiğinin $y$ eksenine göre yansıması $g$'nin grafiğidir. Şekildeki $A$ noktası $f$, $B$ noktası $g$ üzerindedir ve $|AB|=4$ birimdir. Buna göre $f
- (harman) Pozitif terimli bir geometrik dizide $\log a_1+\log a_2+\log a_3+\log a_4+\log a_5=10$ olduğuna göre $a_3$ kaçtır?
- (harman) $f(x)=\log_2x$ grafiği $x$ eksenine göre yansıtılıp yukarı ötelenerek şekildeki $g$ grafiği elde ediliyor. $g$ grafiği $A$ noktasından geçtiğine göre $x$ eksenini hangi a
- (harman) İlk terimi $5$, ortak çarpanı $3$ olan geometrik dizinin $1000$'den büyük ilk terimi kaçıncı terimdir?
- (harman) $2\cos x=-1$ denkleminin pozitif kökleri küçükten büyüğe sıralanarak $(a_n)$ dizisi oluşturuluyor. Buna göre $a_5$ kaçtır?
- (harman) $\dfrac{9^{\cos^2x}}{3}=\sqrt3$ denkleminin $(0,\pi)$ aralığında iki kökü vardır. Büyük kök ile küçük kökün farkı kaçtır?
- (harman) Ortak farkı pozitif olan bir aritmetik dizide $a_1+a_2+a_3=6$ ve $2^{a_1}+2^{a_2}+2^{a_3}=21$ olduğuna göre $a_{10}$ kaçtır?
- (harman) Her nokta önce $y=x$ doğrusuna göre yansıtılıp sonra $2$ birim sağa ötelenerek bir sonraki nokta bulunuyor. Şekilde $P_1$, $P_2$ ve $P_3$ noktaları verilmiştir. Buna göre
- (harman) $f(x)=\log_2x$ grafiği sola ötelenerek $g$ grafiği elde ediliyor. Şekilde iki grafik gösterilmiştir. $x=4$ doğrusu üzerinde grafikler arasındaki uzaklık $2$ birimdir. Bun
- (harman) İlk terimi $\sin15^\circ$, ortak çarpanı $2\cos15^\circ$ olan geometrik dizinin ikinci terimi kaçtır?
- (harman) $\log_2\left(\sin70^\circ\cos25^\circ-\cos70^\circ\sin25^\circ\right)$ ifadesinin değeri kaçtır?
- (harman) $f(x)=4^x$ olduğuna göre $f\left(\cos^2 22{,}5^\circ-\sin^2 22{,}5^\circ\right)$ değeri kaçtır?
- (harman) $x$ dar açı olmak üzere, bir geometrik dizinin ilk iki terimi sırasıyla $\sin x$ ve $\sin2x$'tir. Dizinin ortak çarpanı $\dfrac65$ olduğuna göre üçüncü terimi kaçtır?
- (harman) Şekildeki $A(4,3)$ noktası orijin etrafında pozitif yönde (saat yönünün tersine) $45^\circ$ döndürülüyor. Elde edilen noktanın ordinatı kaçtır?
- (harman) Genel terimi $a_n=\sin(15n^\circ)\cdot\cos(15n^\circ)$ olan dizinin ilk $6$ teriminin toplamı kaçtır?
- (harman) $a$ ve $b$ dar açılar, $a+b=45^\circ$, $\tan a=2^x$ ve $\tan b=\dfrac35$ olduğuna göre $x$ kaçtır?
- (harman) Orijin etrafında yapılan bir dönme, şekildeki $A(7,1)$ noktasını $A'(5,5)$ noktasına taşıyor. Aynı dönme $B(10,0)$ noktasını hangi noktaya taşır?
- (harman) Bir $ABC$ üçgeninde $m(\widehat A)<m(\widehat B)<m(\widehat C)$ olup açı ölçüleri bu sırayla bir aritmetik dizi oluşturuyor. $\cos(C-A)=\dfrac14$ olduğuna göre $\tan A\cd
- (harman) Şekildeki $y=\cos x$ grafiği $\dfrac\pi3$ birim sağa ötelenerek $y=g(x)$ grafiği elde ediliyor. $g(x)=\dfrac12$ denkleminin $[0,2\pi)$ aralığındaki köklerinin toplamı kaç
- (harman) $\log_3(\tan x)=\dfrac12$ denkleminin $[0,2\pi)$ aralığındaki köklerinin toplamı kaçtır?
- (harman) Şekildeki $y=\cos x$ grafiği $x$ eksenine göre yansıtılıp $1$ birim yukarı ötelenince $y=g(x)$ grafiği oluşuyor. $g(x)=\sin^2x$ denkleminin $[0,2\pi)$ aralığında kaç fark
- (harman) $\cos2x$, $\sin x$ ve $\dfrac12$ sayıları bu sırayla bir aritmetik dizinin ardışık üç terimidir. Bu koşulu sağlayan $x\in[0,2\pi)$ değerlerinin toplamı kaçtır?
- (harman) $4^{\sin^2x}\cdot2^{\sin x}=2$ denkleminin $[0,2\pi)$ aralığındaki köklerinin toplamı kaçtır?
- (harman) $\log_3\left(4\sin^2x\right)=1$ denkleminin $\left[0,\dfrac{3\pi}{2}\right)$ aralığındaki köklerinin toplamı kaçtır?
- (harman) $A(\tan x,\,1)$ noktası orijin etrafında pozitif yönde $90^\circ$ döndürülünce elde edilen nokta, şekildeki $y=x+1+\sqrt3$ doğrusu üzerinde oluyor. $x\in[0,2\pi)$ değerle
- (harman) İlk terimi $4\cos^2x$, ortak farkı $2\sin x$ olan aritmetik dizinin ilk $4$ teriminin toplamı $18$'dir. Bu koşulu sağlayan $x\in[0,2\pi)$ değerlerinin toplamı kaçtır?
- (harman) Şekildeki $f(x)=\sin x$ grafiği $\dfrac\pi3$ birim sola ötelenerek $g$ elde ediliyor. $f(x)+g(x)=0$ denkleminin $[0,2\pi)$ aralığındaki köklerinin toplamı kaçtır?
- (harman) Şekildeki $y=4^x$ grafiğinin ordinatı $8$ olan noktası orijine göre yansıtılıyor. Elde edilen noktanın koordinatları toplamı kaçtır?
- (harman) Şekildeki $P_1(2,5)$ noktasından başlanarak her nokta, bir öncekine $(x,y)\to(x+3,\,y-2)$ ötelemesi uygulanarak elde ediliyor. Buna göre $P_{10}$ noktasının koordinatları
- (harman) Şekildeki $f(x)=2^x$ grafiği $y$ eksenine göre yansıtılıp ardından $4$ birim sağa ötelenerek $y=g(x)$ grafiği elde ediliyor. $f$ ile $g$ grafiklerinin kesim noktasının or
- (harman) Şekildeki $y=3^x$ grafiği $y=x$ doğrusuna göre yansıtılıyor, sonra $2$ birim sola ötelenerek $y=h(x)$ grafiği elde ediliyor. Buna göre $h(7)$ kaçtır?
- (harman) İlk terimi $4$, ortak farkı $3$ olan $(a_n)$ aritmetik dizisi için $(n,a_n)$ noktaları $x$ eksenine göre yansıtılıp $40$ birim yukarı öteleniyor. Görüntüsü $x$ ekseninin 
- (harman) $\theta$ dar açı olmak üzere şekildeki $P(4,0)$ noktası orijin etrafında pozitif yönde $\theta$ kadar döndürülüp $2$ birim yukarı öteleniyor. Son noktanın ordinatı $4$ ol
- (harman) Şekildeki $y=2^x$ grafiği $m$ birim sağa ve $n$ birim yukarı ötelenince elde edilen $y=g(x)$ grafiği $(3,5)$ ve $(5,11)$ noktalarından geçiyor. Buna göre $g(6)$ kaçtır?
- (harman) Şekildeki $y=x^2$ parabolü $r>0$ birim sağa ve $k$ birim yukarı ötelenince $y=g(x)$ parabolü oluşuyor. $r$, $k$, $12$ sayıları bu sırayla aritmetik dizidir ve $g(0)=11$'d
- (harman) $f(x)=x^3-2x^2$ olmak üzere $x\ne3$ için $g(x)=\dfrac{f(x)-f(3)}{x-3}$, $g(3)=k$ olarak tanımlanıyor. $g$ fonksiyonu $x=3$'te sürekli ise $k$ kaçtır?
- (harman) $a>0$, $a\ne1$ ve $f(x)=a^x$'tir. $f(2)$, $f(k)$ ve $f(8)$ sayıları bu sırayla bir geometrik dizinin ardışık üç terimi olduğuna göre $k$ kaçtır?
- (harman) $y=\log_2x$ grafiği $y$ ekseni doğrultusunda $k$ birim yukarı ötelenince $y=\log_2(8x)$ grafiği elde ediliyor. Buna göre $k$ kaçtır?
- (harman) Şekilde $y=\dfrac{x^2}{2}$ eğrisine apsisleri $2$ ve $3$ olan noktalarda çizilen teğetler verilmiştir. Teğetlerin $x$ ekseniyle pozitif yönde yaptığı açılar $\alpha$ ve $
- (harman) $f(x)=x^2+3x$ olmak üzere bir $(a_n)$ dizisi $a_n=f'(n)$ biçiminde tanımlanıyor. Bu dizinin ilk $10$ teriminin toplamı kaçtır?
- (harman) $f(x)=x^3-6x^2+9x$ olduğuna göre $f'(\log_2x)=0$ denkleminin köklerinin çarpımı kaçtır?
- (harman) Şekildeki $f(x)=x^3-2x$ grafiği $x$ eksenine göre yansıtılıp ardından $3$ birim sağa ötelenerek $y=g(x)$ grafiği elde ediliyor. $g$ grafiğine apsisi $4$ olan noktada çizi
- (harman) Genel terimi $a_n=\log_2\left(\dfrac{n+1}{n}\right)$ olan dizinin ilk $k$ teriminin toplamı $5$'tir. Buna göre $k$ kaçtır?
- (harman) Pozitif terimli bir $(a_n)$ geometrik dizisinin bazı terimlerinin $2$ tabanında logaritmaları tabloda verilmiştir. Buna göre $a_1+a_2+a_3+a_4$ toplamı kaçtır?
- (harman) $x<a$ için $f(x)=\sin x$, $x\ge a$ için $f(x)=\cos x$ olarak tanımlanan $f$ fonksiyonu gerçek sayılarda süreklidir. $a\in[0,2\pi)$ olduğuna göre $a$'nın alabileceği değer
- (harman) Şekilde $y=\dfrac{x^2}{4}$ eğrisine $A\left(1,\,\dfrac{1}{4}\right)$ noktasında çizilen teğet, $x$ ekseniyle $\alpha$ açısı yapıyor. Aynı eğrinin $x$ ekseniyle $2\alpha$ 
- (harman) Şekildeki $y=x^2$ parabolü $r$ birim sağa ötelendiğinde $y=4x-16$ doğrusuna teğet oluyor. Buna göre $r$ kaçtır?
- (harman) $y=4^x$ grafiği $12$ birim yukarı ötelenerek $g$, $y=2^x$ grafiği $3$ birim sola ötelenerek $h$ grafiği elde ediliyor. Buna göre $g(x)\le h(x)$ eşitsizliğinin çözüm kümes
- (harman) $c$ ve $k$ gerçek sayılar olmak üzere $x\ne1$ için $f(x)=\dfrac{9^x-3^x-6}{3^x-c}$ ve $f(1)=k$ olarak tanımlanan $f$ süreklidir. $c$, paydayı $x=1$'de sıfır yapan sayıdır
- (harman) İlk terimi $3$ ve ikinci terimi $24$ olan bir geometrik dizinin $a_{n}$ terimleri için $b_{n}=\log_{2}a_{n}$ dizisinin ortak farkı kaçtır?
- (harman) Şekilde $f(x)=a^{x}$ fonksiyonunun grafiği ve grafik üzerindeki $A$ noktası verilmiştir. $a_{n}=f(n)$ ($n\in\mathbb{Z}^{+}$) olarak tanımlanan dizinin ilk $4$ teriminin t
- (harman) $a_{1}=3$ ve ortak çarpanı $2$ olan geometrik dizinin ilk $n$ teriminin toplamı $3\,069$ olduğuna göre $n$ kaçtır?
- (harman) $f(x)=2^{x+1}-3$ ve $g(x)=f^{-1}(x)$ olduğuna göre $g(13)+g(5)$ kaçtır?
- (harman) $\log_{2}(x-1)$, $\log_{2}(x+1)$ ve $\log_{2}(4x-4)$ sayıları bu sırayla bir aritmetik dizinin ardışık terimleridir. Buna göre $x$ kaçtır?
- (harman) $\log_2\left(\sin15^\circ\cos15^\circ\right)$ işleminin sonucu kaçtır?
- (harman) Bir aritmetik dizinin ilk terimi $a_1=\cos50^\circ\cos5^\circ+\sin50^\circ\sin5^\circ$, ortak farkı $d=\sin50^\circ\cos20^\circ-\cos50^\circ\sin20^\circ$ olduğuna göre $a
- (harman) $4^{\sin x}-3\cdot2^{\sin x}+2=0$ denkleminin $[0,2\pi)$ aralığındaki köklerinin toplamı kaçtır?
- (harman) $0<x<\dfrac\pi2$ olmak üzere $\log_2(\sin x)+\log_2(\cos x)=-2$ denkleminin köklerinin toplamı kaçtır?
- (harman) $0<x<\dfrac\pi2$ olmak üzere $\dfrac14,\ \sin x,\ \cos^2x$ sayıları bu sırayla bir geometrik dizinin ardışık üç terimidir. Buna göre $\sin2x$ kaçtır?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "$f(x)=2x^3-3x^2-12x+5$ olmak üzere $f(x)=k$ denkleminin üç farklı gerçek kökü olmasını sağlayan kaç tane $k$ tam sayısı vardır?", "o": ["$28$", "$11$", "$27$", "$26$", "$2$"], "dogru": "$26$", "hata": ["Yerel değerlere eşit olan $k=-15$ ve $k=12$'yi de sayar.", "Yalnız pozitif tam sayıları sayar.", "Uç değerlerin farkı $27$'yi tam sayı adedi sanır.", "DOĞRU", "Yerel değerler yerine $-1$ ve $2$ apsisleri arasını sayar."], "a": "Yerel maksimum $f(-1)=12$, yerel minimum $f(2)=-15$. Üç kök için $-15<k<12$ olmalı; $26$ tam sayı vardır."}
{"s": "$f$ üçüncü dereceden bir polinom fonksiyonu olup türevinin grafiği şekildeki paraboldür. $f$'nin yerel maksimum değeri $5$ olduğuna göre yerel minimum değeri kaçtır?", "o": ["$2$", "$1$", "$-3$", "$5$", "$-4$"], "dogru": "$1$", "hata": ["Yerel minimum değeri yerine apsisini verir.", "DOĞRU", "$f'$'nün en küçük değerini $f$'nin yerel minimumu sanır.", "Yerel maksimum değerini yerel minimum sanır.", "İntegral sabitini $0$ alır."], "a": "Grafikten $f'(x)=3x^2-6x$, $f(x)=x^3-3x^2+c$. Yerel maksimum $f(0)=c=5$; yerel minimum $f(2)=1$."}
{"s": "$\\int x\\cdot f(x)\\,dx=x^3+2x^2+c$ olduğuna göre $f(2)$ kaçtır?", "o": ["$20$", "$8$", "$10$", "$16$", "$40$"], "dogru": "$10$", "hata": ["Türevden sonra $x$'e bölmeyi unutur.", "Türev almadan sağ tarafı $x$'e böler.", "DOĞRU", "Sağ tarafın $x=2$ değerini alır ($c=0$).", "$x$'e bölmek yerine $x$ ile çarpar."], "a": "Türev alınırsa $x\\cdot f(x)=3x^2+4x$, $f(x)=3x+4$ ve $f(2)=10$."}

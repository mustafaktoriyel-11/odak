# Tip listesi A: 12. sınıf, 56 soru (40 türev, 16 genel tekrar). "z" sütunundaki her sayı bir soru demektir. En az 26 soruda şekil olsun (çoğu "koor": "cizgi", "parabol", "egri", boş nokta "acik", dolu nokta "nokta"; 3-5'i "tablo").
SINIR (hepsi): 12. sınıf, 2018 programı, mart ortası - nisan başı. Türev kuralı yalnız $f(x)=c$ ve $f(x)=ax^n$ ($n$ rasyonel) ile bunlardan toplam, fark, çarpım, bölüm (ve yalnız izin verilen bölümde zincir kuralı) ile kurulan fonksiyonlar için var. $\sin,\cos,\tan,\ln,\log,e^x,a^x$ TÜREVİ YOK; kapalı ve parametrik fonksiyon, İKİNCİ TÜREV, bükeylik, dönüm noktası, L'Hospital, Rolle/ortalama değer teoremi adı, integral, sonucu $\pm\infty$ olan limit, düşey teğet YOK. Maksimum-minimum PROBLEMİ (en büyük alan, en az maliyet) ve "türevle grafik çizme" YOK (sonraki haftalar). 9-11. sınıf bilgisi (parabol, polinom, doğrunun eğimi ve denklemi, parçalı fonksiyon) serbest.
Şekil cevabı ELE VERMEZ; çizim kökteki kuralla ve verilen değerlerle birebir uyuşur (kodla denetle). Okunacak her nokta ızgara kesişiminde olsun, eksende sayısı yazsın. En çok 2 soru aynı bağlamda olsun.
Parçalı fonksiyonu tek formülde YAZMA (\begin{cases} yasak): "$x<2$ için $f(x)=x+1$, $x\ge2$ için $f(x)=3x-a$" biçiminde sözle yaz. Kuralsız $f$, $g$ kullanıyorsan kökte "türevlenebilir $f$ ve $g$ fonksiyonları" de. Her soruya başlıktaki `kazanim` alanını koy.
"koor" içinde üçüncü derece eğri "egri":[{"f":"x**3-3*x"}] ile, parabol "parabol" ile çizilir. Parçalı TEK fonksiyonda "tekrenk":true.
Bu dosyada ZİNCİR KURALI, artan-azalan ve ekstremum YOK (sonraki haftalar): $(2x+1)^5$, $\sqrt{3x+1}$, $f(2x)$ türevi sorma; $(2x+1)^2$ ancak açılarak ya da çarpım kuralıyla.
## 12.5.2 Türevlenebilirlik — `kazanim`: "12.5.2.2" (14 soru)
Var: bir noktada türevli olmanın gerek ve yeter koşulu (sürekli + soldan türev = sağdan türev), türevli ise sürekli (tersi doğru değil), türevin olmadığı noktalar ile grafik (kopma, sıçrama, boş nokta, sivri/kırık nokta), bir aralıkta türevlenebilirlik.
Hatalar: sürekliyse türevli sanma; soldan-sağdan türev eşitliğine bakıp sürekliliği denetlememe; $|x-a|$'nın her yerde türevli olduğunu ya da çarpanla yok olan kırığı ($(x-a)|x-a|$) kırık sanma; tepe noktasını (yuvarlak) sivri nokta sanma; limitin olmasını yeterli görme.
- A1 | z 1,1,1,1 | Grafikten türevin olmadığı nokta(lar); hangi koşul bozuluyor; "türevli ise ... " gerektirmesi; sivri nokta ile yuvarlak tepe farkı.
- A2 | z 2,2,2,2,2,2,2 | Aralıkta türevsiz nokta sayısı; parçalı fonksiyonda tek parametre; $|x^2-4|$, $|x-1|+|x+2|$ türünde türevsiz noktalar; sürekli ama türevsiz / limitli ama süreksiz ayrımı; soldan-sağdan türevi eşit ama süreksiz örnek; gerçek durum (kademeli ücret, hız sınırı grafiği); hatalı akıl yürütme.
- A3 | z 3,3,3 | İki parametre (süreklilik + türev) ve ardından bir değer; bir parabolü bir doğruya kırıksız bağlama (yol, rampa); mutlak değerli çarpımın türevli olması için koşul.
## 12.5.2 Toplam, fark, çarpım, bölüm kuralları — `kazanim`: "12.5.2.3" (26 soru)
Hatalar: çarpımın türevini türevlerin çarpımı sanma; bölümde payı ters sırayla çıkarma ($fg'-f'g$), paydanın karesini unutma; sabit terimin türevini kendisi sanma; $f'(a)$ yerine $f(a)$ koyma; çarpımda yalnız bir terimi türevleme; işaret dağıtma.
- A4 | z 1,1,1,1,1,1,1,1,1 | Polinomun türevi ve noktadaki değer; $f'(x)=0$ ya da $f'(a)=k$'dan katsayı; tablodan $(f+g)'$, $(f\cdot g)'$; basit bölüm; sadeleştirince kolaylaşan ifade; köklü-kesirli terimlerin toplamı; doğru türev ifadesini seçme.
- A5 | z 2,2,2,2,2,2,2,2,2,2,2,2 | Grafikten (doğru parçaları) $f$, $g$ okuyup $(fg)'$, $\left(\dfrac fg\right)'$; teğet denklemi, teğetin eğim açısı, yatay teğetli noktalar, bir doğruya paralel/dik teğet; $f(x)=x^2\cdot g(x)$ türü; $f(x)=x^3+f'(1)x$ türü; $\lim$ tanımını tanıyıp kuralla hesaplama; hız (konumdan); hatalı adım; polinomda $P(a)=P'(a)=0$ ile çarpan ilişkisi; türevi verilen polinomun bilinmeyen katsayıları.
- A6 | z 3,3,3,3,3 | Eğriye dışındaki noktadan teğet; iki eğrinin ortak noktada ortak teğeti; teğetin eğriyi yeniden kestiği nokta; üç çarpanlı çarpımın bir kökteki türevi; grafik ve teğet bilgisinden bölümün türevi. Her biri ayrı kurgu.
## Genel tekrar: 16 soru
### T1-T2: `konu` "12.5.1" (limit-süreklilik ikinci tur; 6 soru; `konular` KOYMA, `kazanim` "12.5.1.2" ya da "12.5.1.3"; TÜREV KULLANMA; eşlenikle çarpma yok, $\dfrac00$ yalnız çarpanlara ayırarak)
- T1 | z 1,1 | Limit ya da süreklilik, bankadakilerden yapıca farklı.
- T2 | z 2,2,2,3 | Aynı; en az 2'si şekilli.
### H: harman (10 soru)
HEPSİ en az iki konuyu birleştirir. `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (asıl dahil, en az 2). İkinci bilgi, birincisi olmadan kullanılamasın; yapay yan yana koyma değil. Aynı kurgu ikinci kez kullanılmasın. Asıl konular: 12.1.1 (1), 12.1.2 (2), 12.1.3 (1), 12.2.1 (2), 12.3.1 (2), 12.3.2 (1), 12.4.1 (1). `kazanim` KOYMA. En az 3'ünde `konular` içinde 12.5.1 de olsun (ör. süreklilikten çıkan logaritmalı denklem); 12.5.2 ve türev YOK. Dönüşüm/ters dönüşüm ($\sin a+\sin b$) formülleri, dizinin limiti, sonsuz toplam YOK. 12.4.1'de doğrunun DOĞRUYA göre simetriği YOK. Trigonometrik denklemde aralık kökte açıkça yazılır.
- H1 | z 1,1 | İki konu birer kısa adım.
- H2 | z 2,2,2,2,2,2 | İki konu.
- H3 | z 3,3 | Zincirleme.

## ZATEN VAR (bunlara benzer yazma)
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre $\lim\limits_{x\to2}f(x)$ değeri kaçtır?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre $\lim\limits_{x\to1^+}f(x)$ değeri kaçtır?
- Tabloda $f$ fonksiyonunun bazı değerleri verilmiştir. $x$, $3$'e yaklaşırken değerlerdeki eğilimin sürdüğü biliniyor. Buna göre $\lim\limits_{x\to3}f(x)$ değeri kaçtır?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre $x$ aşağıdaki değerlerden hangisine yaklaşırken $f$ fonksiyonunun limiti yoktur?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Grafiğe göre aşağıdakilerden hangisi doğrudur?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre $\lim\limits_{x\to a}f(x)=2$ eşitliğini sağlayan $a$ sayısı aşağıdakilerden hangisidir?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre $\lim\limits_{x\to-1^+}f(x)+f(2)\cdot\lim\limits_{x\to2}f(x)$ değeri kaçtır?
- Gerçek sayılarda tanımlı $f$ fonksiyonu için $x<2$ iken $f(x)=3x+a$ dır. $f$'nin $x>2$ için grafiği şekilde verilmiştir. $\lim\limits_{x\to2}f(x)$ var olduğuna göre $f(-3
- $x\ne3$ için $f(x)=\dfrac{|2x-6|}{x-3}+x$ fonksiyonu veriliyor. $\lim\limits_{x\to3^-}f(x)=A$ ve $\lim\limits_{x\to3^+}f(x)=B$ olduğuna göre $A\cdot B$ kaçtır?
- Şekilde, uçlardaki boş noktalar grafiğe dahil olmayacak biçimde, açık bir aralıkta $f$'nin grafiği verilmiştir. Bu aralıktaki tam sayıların kaç tanesinde $f$'nin limiti v
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre; I. $\lim\limits_{x\to1}f(x)=f(1)$ II. $\lim\limits_{x\to3^+}f(x)=f(3)$ III. $\lim\limits_{x\to3^-}f(x)<\lim\limi
- $f$ fonksiyonu için $x<1$ iken $f(x)=ax+b$, $1\le x<3$ iken $f(x)=x^2+1$, $x\ge3$ iken $f(x)=bx-a$ dır. $f$'nin $x=1$ ve $x=3$ noktalarında limiti olduğuna göre $a\cdot b
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. $g$ için $x<1$ iken $g(x)=x-2$, $x\ge1$ iken $g(x)=x+1$ dır. $c$ bir gerçek sayı ve $\lim\limits_{x\to1}\left(f(x)+c\cdot g
- $\lim\limits_{x\to2}\left(\sqrt{x^3+1}+3^x\right)$ değeri kaçtır?
- $\lim\limits_{x\to\dfrac{\pi}{6}}\left(4\sin x+\cos2x\right)$ değeri kaçtır?
- $f$ ve $g$ fonksiyonlarının $x=2$ noktasındaki limitleri tabloda verilmiştir. Buna göre $\lim\limits_{x\to2}\left((f(x))^2-2g(x)+1\right)$ değeri kaçtır?
- $\lim\limits_{x\to3}\log_2\left(x^2+7\right)$ değeri kaçtır?
- $\lim\limits_{x\to0}\dfrac{5x^2-12x}{4x}$ değeri kaçtır?
- $\lim\limits_{x\to-3}\dfrac{x^2-9}{4x+12}$ değeri kaçtır?
- $\lim\limits_{x\to2}\dfrac{x^2+3x-10}{x^2-x-2}$ değeri kaçtır?
- $\lim\limits_{x\to2}\dfrac{x^3-8}{x^2-2x}$ değeri kaçtır?
- $\lim\limits_{x\to9}\dfrac{x-9}{\sqrt{x}-3}$ değeri kaçtır?
- $\lim\limits_{x\to\dfrac{\pi}{4}}\dfrac{\cos2x}{\cos x-\sin x}$ değeri kaçtır?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Buna göre $\lim\limits_{x\to3}\dfrac{(x^2-9)\cdot f(x)}{x-3}$ değeri kaçtır?
- Ece, $\lim\limits_{x\to2}\dfrac{x^2-4}{2x-x^2}$ için şunları yazıyor: 1) $x=2$ için $\dfrac00$ elde edilir. 2) Kesir $\dfrac{(x-2)(x+2)}{x(2-x)}$ olur. 3) Sadeleşince $\d
- $a$ bir gerçek sayı ve $\lim\limits_{x\to2}\dfrac{x^2+ax-10}{x-2}=L$ bir gerçek sayıdır. Buna göre $a+L$ kaçtır?
- $a$ ve $b$ gerçek sayılar olmak üzere $\lim\limits_{x\to1}\dfrac{x^2+ax+b}{x^2-1}=3$ olduğuna göre $a-b$ kaçtır?
- İkinci dereceden bir $P(x)$ polinomu için $P(-1)=0$ ve $\lim\limits_{x\to2}\dfrac{P(x)}{x-2}=6$ olduğuna göre $P(3)$ kaçtır?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. Aşağıdaki noktaların hangisinde $f$'nin limiti olduğu hâlde $f$ sürekli DEĞİLDİR?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. $f$'nin $x=1$ noktasında sürekli olmamasının nedeni aşağıdakilerden hangisidir?
- Gerçek sayılarda tanımlı $f$ fonksiyonunun $x\ne4$ için grafiği şekilde verilmiştir ve $f(4)=2k+1$'dir. $f$, $x=4$ noktasında sürekli olduğuna göre $k$ kaçtır?
- Şekilde $(-3,4)$ aralığında $f$ fonksiyonunun grafiği verilmiştir. $f$, bu aralığın kaç noktasında sürekli DEĞİLDİR?
- $x\le2$ için $f(x)=x^2+k$, $x>2$ için $f(x)=kx-1$ olarak tanımlanan $f$ fonksiyonu gerçek sayılarda süreklidir. Buna göre $f(0)+f(3)$ kaçtır?
- $x\ne-2$ için $f(x)=\dfrac{2x^2+3x-2}{x+2}$ ve $f(-2)=m$ olarak tanımlanıyor. $f$ fonksiyonu $x=-2$ noktasında sürekli olduğuna göre $m$ kaçtır?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. $g(x)=3x-a$ olduğuna göre $f\cdot g$ çarpım fonksiyonunun $x=2$ noktasında sürekli olmasını sağlayan $a$ değeri kaçtır?
- Şekilde $f$ fonksiyonunun grafiği verilmiştir. $x<1$ için $g(x)=2x+m$, $x\ge1$ için $g(x)=x+6$ dır. $f+g$ fonksiyonu $x=1$ noktasında sürekli olduğuna göre $m$ kaçtır?
- Bir takside $x$ km için ücret (TL), $0<x\le3$ iken $f(x)=60$, $x>3$ iken $f(x)=15x+a$ ile hesaplanıyor. $f$ sürekli olduğuna göre $8$ km'lik yolculuğun ücreti kaç TL'dir?
- Bir otoparkta $(0,9]$ saat aralığındaki ücret fonksiyonunun grafiği şekildedir. Fonksiyonun $(0,9)$ aralığında sürekli olmadığı her noktada sağdan limitten soldan limit ç
- $x\ne\dfrac{\pi}{2}$ ve $0<x<\pi$ için $f(x)=\dfrac{\cos^2x}{1-\sin x}$ ve $f\left(\dfrac{\pi}{2}\right)=k$ veriliyor. $f$'nin $x=\dfrac{\pi}{2}$ noktasında sürekli olmas
- $x<-1$ için $f(x)=ax+1$, $-1\le x\le2$ için $f(x)=x^2+b$, $x>2$ için $f(x)=3x+a$ olan $f$ fonksiyonu gerçek sayılarda süreklidir. Buna göre $f(-2)+f(3)$ kaçtır?
- $a<5$ olmak üzere $x<a$ için $f(x)=x^2$, $a\le x<5$ için $f(x)=x+6$, $x\ge5$ için $f(x)=2x+c$ dir. $f$ gerçek sayılarda sürekli olduğuna göre $a+c$ en çok kaçtır?
- $x<1$ için $f(x)=x+2$, $f(1)=2$, $1<x<3$ için $f(x)=4-x$, $x\ge3$ için $f(x)=x^2-6$ dır. I. $x=1$'de $f$'nin limiti vardır. II. $f$, $x=1$'de süreklidir. III. $\lim\limit
- $f(x)=\dfrac{8}{x^2}$ fonksiyonu veriliyor. Buna göre $f'(2)$ değeri kaçtır?
- $f(x)=12x^{\dfrac{2}{3}}$ fonksiyonunun $x=8$ noktasındaki türevi kaçtır?
- $f$ sabit fonksiyon ve $f(2)=9$ olduğuna göre $2\cdot f(7)+f'(5)$ toplamı kaçtır?
- $\lim\limits_{h\to0}\dfrac{(3+h)^4-81}{h}$ limiti aşağıdakilerden hangisine eşittir?
- Şekilde $y=f(x)$ eğrisi ve eğriye $A$ noktasında çizilen teğet doğrusu verilmiştir. $B$ noktası bu teğetin üzerindedir. Buna göre $f'(6)$ kaçtır?
- $y=f(x)$ eğrisine apsisi $2$ olan noktada çizilen teğetin denklemi $3x+2y=8$'dir. Buna göre $f'(2)$ kaçtır?
- Tabloda bir fidanın boyunun bazı günlerdeki ölçümü verilmiştir. Fidanın boyunun $2.$ günden $10.$ güne kadarki ortalama değişim oranı günde kaç santimetredir?
- $f(x)=\dfrac{10}{\sqrt{x}}$ fonksiyonuna göre $f'(4)$ değeri kaçtır?
- Aşağıdaki fonksiyonlardan hangisinin türevi $f'(x)=6x^{-3}$ olur?
- Şekilde $f(x)=\dfrac{12}{x}$ fonksiyonunun grafiğinin bir parçası ve üzerindeki $A$ noktası verilmiştir. Grafiğe $A$ noktasında çizilen teğetin denklemi aşağıdakilerden h
- $f(x)=x^3$ eğrisine apsisi $2$ olan noktada çizilen teğet, $x$ eksenini hangi apsisli noktada keser?
- Şekilde $y=f(x)$ eğrisine $A$ noktasında çizilen teğet, $x$ eksenini $B$ noktasında kesmektedir. Buna göre $f(4)+f'(4)$ toplamı kaçtır?
- $f'(3)=6$ olduğuna göre $\lim\limits_{h\to0}\dfrac{f(3+4h)-f(3)}{2h}$ limiti kaçtır?
- $f(x)=x^5$ olduğuna göre $\lim\limits_{x\to2}\dfrac{f(x)-f(2)}{x^2-4}$ limiti kaçtır?
- Bir bisikletlinin $t$ saniyede aldığı yol $s(t)=3t^2$ metredir. Bisikletlinin $t=5$ anındaki anlık hızı, $[1,5]$ aralığındaki ortalama hızından kaç m/sn fazladır?
- Tabloda $f$ fonksiyonunun ve türevinin bazı değerleri verilmiştir. $y=f(x)$ eğrisine apsisi $5$ olan noktada çizilen teğet, $y$ eksenini hangi ordinatlı noktada keser?
- $f(x)=5x-2x^2$ fonksiyonu için $f'(-1)=\lim\limits_{h\to0}\dfrac{f(-1+h)-f(-1)}{h}$ tanımından hareketle $f'(-1)$ kaçtır?
- $x<1$ için $f(x)=2x^3$ ve $x\ge1$ için $f(x)=\dfrac{2}{x}$ olan $f$ fonksiyonunun grafiği verilmiştir. $x=1$'deki soldan türevden sağdan türev çıkarılırsa sonuç kaç olur?
- Şekilde doğru parçalarından oluşan $y=f(x)$ grafiği verilmiştir. $x=2$'deki sağdan türevden soldan türev çıkarılırsa sonuç kaç olur?
- $f(x)=3\sqrt{x}$ eğrisinin apsisi $a$ olan noktasındaki teğetin eğimi $\dfrac14$'tür. Buna göre $a$ kaçtır?
- $f(x)=x^3$ eğrisinin $x+12y=5$ doğrusuna dik olan iki teğeti vardır. Bu teğetlerin $y$ eksenini kestiği noktalar arasındaki uzaklık kaç birimdir?
- Bir öğrenci $f(x)=\dfrac{6}{x^2}$ için $f'(2)$ değerini şöyle buluyor: 1) $f(x)=6x^{-2}$ 2) $f'(x)=6\cdot(-2)\cdot x^{-2+1}$ 3) $f'(x)=-12x^{-1}$ 4) $f'(2)=-\dfrac{12}{2}
- Yüzey alanı $150$ cm$^2$ olan şekildeki küpün hacminin, bir ayrıtının uzunluğuna göre anlık değişim oranı kaçtır?
- $f(x)=ax^2$ eğrisine apsisi $3$ olan noktada çizilen teğet $(5,14)$ noktasından geçmektedir. Buna göre $a$ kaçtır?
- $f(x)=ax^n$ fonksiyonunda $f(4)=24$ ve $f'(4)=9$'dur. $a$ gerçek, $n$ rasyonel sayı olduğuna göre $f(9)$ kaçtır?
- $a>0$ olmak üzere $f(x)=\dfrac{8}{x^2}$ eğrisine apsisi $a$ olan noktada çizilen teğetin eksenlerle oluşturduğu üçgenin alanı $6$ birimkaredir. Buna göre $a$ kaçtır?
- Bir $d$ doğrusu, şekilde grafikleri verilen $f(x)=x^2$ ve $g(x)=\dfrac{8}{x}$ eğrilerinin ikisine de teğettir. Buna göre $d$ doğrusunun eğimi kaçtır?
- Şekilde $y=f(x)$ eğrisine $A$ noktasında çizilen teğet verilmiştir. $B$ noktası teğetin üzerindedir. Buna göre $\lim\limits_{x\to4}\dfrac{f(x)-f(4)}{\sqrt{x}-2}$ limiti k
- Doğrusal bir yolda hareket eden aracın konumu $s(t)=t^3$ metredir ($t$ saniye). $[1,4]$ aralığındaki ortalama hız, hangi $t$ anındaki anlık hıza eşittir?
- Şekildeki $P(2,-5)$ noktasından $f(x)=x^2$ parabolüne iki teğet çiziliyor. Teğetlerin değme noktalarını birleştiren doğrunun eğimi kaçtır?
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
{"s": "Şekilde $f$ fonksiyonunun grafiği verilmiştir. $g(x)=3x-a$ olduğuna göre $f\\cdot g$ çarpım fonksiyonunun $x=2$ noktasında sürekli olmasını sağlayan $a$ değeri kaçtır?", "o": ["$-6$", "$-2$", "$3$", "$2$", "$6$"], "dogru": "$6$", "hata": ["$6-a=0$ yerine $6+a=0$ çözer.", "$a$'yı $f(2)=-2$ değerine eşitler.", "$a$'yı $f$'nin soldan limiti $3$'e eşitler.", "$a$'yı süreklilik aranan $x=2$ değeri sanır.", "DOĞRU"], "a": "$f$'nin soldan limiti $3$, sağdan limiti ve değeri $-2$'dir. $3g(2)=-2g(2)$ için $g(2)=0$ olmalı: $6-a=0$, $a=6$."}
{"s": "Tabloda $f$ fonksiyonunun ve türevinin bazı değerleri verilmiştir. $y=f(x)$ eğrisine apsisi $5$ olan noktada çizilen teğet, $y$ eksenini hangi ordinatlı noktada keser?", "o": ["$22$", "$2$", "$\\dfrac92$", "$17$", "$-18$"], "dogru": "$-18$", "hata": ["Teğet denkleminde işaret hatası yapıp $2+4\\cdot5$ hesaplamış.", "$f(5)$ değerini doğrudan kesim noktası sanmış.", "$y$ ekseni yerine $x$ eksenini kestiği noktayı bulmuş.", "Eğim olarak $x=2$ satırındaki $f'(2)$ değerini kullanmış.", "DOĞRU"], "a": "$x=5$ için $f(5)=2$, $f'(5)=4$. Teğet $y-2=4(x-5)$, yani $y=4x-18$. $x=0$ için $y=-18$."}
{"s": "$f(x)=ax^n$ fonksiyonunda $f(4)=24$ ve $f'(4)=9$'dur. $a$ gerçek, $n$ rasyonel sayı olduğuna göre $f(9)$ kaçtır?", "o": ["$81$", "$162$", "$36$", "$54$", "$69$"], "dogru": "$81$", "hata": ["DOĞRU", "$n=\\dfrac32$ bulduktan sonra $4^{\\dfrac32}$'yi $4$ alıp $a=6$ yazmış.", "Fonksiyonu $a\\sqrt{x}$ varsayıp $f'(4)$ koşulunu kontrol etmemiş.", "$f$'yi doğrusal ($n=1$) sayıp yalnız $f(4)=24$'ü kullanmış.", "$f(9)$'u $f(4)+5\\cdot f'(4)$ diye teğetle hesaplamış."], "a": "$\\dfrac{f'(4)}{f(4)}=\\dfrac{n}{4}=\\dfrac{9}{24}$ ise $n=\\dfrac32$. $a\\cdot8=24$, $a=3$. $f(9)=3\\cdot27=81$."}

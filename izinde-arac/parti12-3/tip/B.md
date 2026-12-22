# Tip listesi B: 12. sınıf, 56 soru (24 zincir kuralı, 14 artan-azalan, 18 ekstremum). "z" sütunundaki her sayı bir soru demektir. En az 30 soruda şekil ya da tablo olsun ("koor" ile $f$ ya da $f'$ grafiği; işaret tablosu ve değer tablosu için "tablo").
SINIR (hepsi): 12. sınıf, 2018 programı, mart ortası - nisan başı. Türev kuralı yalnız $f(x)=c$ ve $f(x)=ax^n$ ($n$ rasyonel) ile bunlardan toplam, fark, çarpım, bölüm (ve yalnız izin verilen bölümde zincir kuralı) ile kurulan fonksiyonlar için var. $\sin,\cos,\tan,\ln,\log,e^x,a^x$ TÜREVİ YOK; kapalı ve parametrik fonksiyon, İKİNCİ TÜREV, bükeylik, dönüm noktası, L'Hospital, Rolle/ortalama değer teoremi adı, integral, sonucu $\pm\infty$ olan limit, düşey teğet YOK. Maksimum-minimum PROBLEMİ (en büyük alan, en az maliyet) ve "türevle grafik çizme" YOK (sonraki haftalar). 9-11. sınıf bilgisi (parabol, polinom, doğrunun eğimi ve denklemi, parçalı fonksiyon) serbest.
Şekil cevabı ELE VERMEZ; çizim kökteki kuralla ve verilen değerlerle birebir uyuşur (kodla denetle). Okunacak her nokta ızgara kesişiminde olsun, eksende sayısı yazsın. En çok 2 soru aynı bağlamda olsun.
Parçalı fonksiyonu tek formülde YAZMA (\begin{cases} yasak): "$x<2$ için $f(x)=x+1$, $x\ge2$ için $f(x)=3x-a$" biçiminde sözle yaz. Kuralsız $f$, $g$ kullanıyorsan kökte "türevlenebilir $f$ ve $g$ fonksiyonları" de. Her soruya başlıktaki `kazanim` alanını koy.
"koor" içinde üçüncü derece eğri "egri":[{"f":"x**3-3*x"}] ile, parabol "parabol" ile çizilir. Parçalı TEK fonksiyonda "tekrenk":true.
## 12.5.2 Zincir kuralı — `kazanim`: "12.5.2.4" (24 soru)
Var: $(f\circ g)'(x)=f'(g(x))\cdot g'(x)$; $(ax+b)^n$, $(x^2+1)^5$, $\sqrt{\cdot}$, $\dfrac{1}{(\cdot)^n}$; değerleri verilen $f$, $g$. Toplam, çarpım, bölüm kuralları da serbest. Bu bölümde artan-azalan ve ekstremum YOK.
Hatalar: iç fonksiyonun türeviyle çarpmayı unutma; $f'(g(a))$ yerine $f'(a)$ ya da $f'(g'(a))$ alma; $(f\circ g)$ ile $(g\circ f)$ karıştırma; üssü bir azaltmama; $\sqrt u$'da $2$'yi unutma; $f(2x)$'in $x=a$'daki türevi ile $f'(2a)$'yı karıştırma.
- B1 | z 1,1,1,1,1,1,1,1 | $(ax+b)^n$, $\sqrt{ax+b}$, $\dfrac{k}{ax+b}$ türünde değer; $f(ax+b)$; tablodan $(f\circ g)'(a)$; doğru kuralı seçme.
- B2 | z 2,2,2,2,2,2,2,2,2,2,2 | Grafikten (doğru parçaları ya da teğet) $(f\circ g)'$; $f(x^2)$, $[f(x)]^3$, $\sqrt{f(x)}$, $x\cdot f(3x)$; $f(2x+1)=x^3+\dots$ verilip $f'(k)$; teğet denklemi; iç katsayı bulma; çift/tek fonksiyonun türevi bir noktada; hız/değişim oranı (yarıçapı zamana bağlı alan gibi, sayılar gerçekçi); hatalı adım; zincir + çarpım.
- B3 | z 3,3,3,3,3 | Üç katlı bileşke; $f(f(x))$; $f(x)\cdot f(\dots)$ eşitliğinin iki yanını türevleme; iki bilinmeyenli koşul; teğet + bileşke + grafik. Her biri ayrı kurgu.
## 12.5.3 Artan ve azalan fonksiyon — `kazanim`: "12.5.3.1" (14 soru)
Bu bölümde "yerel maksimum/minimum/ekstremum" sözcükleri YOK. Zincir kuralı serbest. Aralıkları AÇIK aralık yaz ve "aşağıdaki aralıkların hangisinde artandır" ya da "en geniş açık aralık" de; uç noktanın dahil olup olmadığı tartışmasına GİRME. "Daima artan" için $f'(x)\ge0$ ve eşitlik yalnız tek noktada olabilir: parametre sorusunda uç değer tartışması çıkarsa kökü ona göre kur ($\Delta\le0$ cevap, uç değer dahil).
Hatalar: $f'$ grafiğinin artmasını $f$'nin artması sanma; $f'(x)>0$ ile $f(x)>0$'ı karıştırma; işaret tablosunda işareti ters yazma; eşitsizlik çözümünde kökler arasını/dışını karıştırma; $f'$'nün çift katlı kökünde işaret değiştirme.
- B4 | z 1,1,1,1 | $f$'nin grafiğinden $f'$'nün işareti; $f'$'nün grafiğinden $f$'nin arttığı aralık; ikinci/üçüncü derece polinom.
- B5 | z 2,2,2,2,2,2,2 | $f'$ grafiğinden değer karşılaştırma ($f(1)$ ile $f(3)$); parametreli azalanlık; tablo; çift katlı kök; $f$ artan, $g$ azalan iken $f-g$, $f\cdot g$ türü önerme; gerçek durum (sıcaklık, depo hacmi); kesirli ya da köklü fonksiyon.
- B6 | z 3,3,3 | Daima artan olma koşulu; $g(x)=f(x^2-2x)$ türünde bileşkenin azaldığı aralık ($f'$'nün işareti verilir); verilen aralıkta azalan olma koşulundan parametre aralığı.
## 12.5.3 Yerel ve mutlak maksimum-minimum — `kazanim`: "12.5.3.2" (18 soru)
Var: yerel maksimum/minimum noktası ve değeri, $f'(x)=0$'ın tek başına yetmediği, türevin olmadığı yerde ekstremum, kapalı aralıkta mutlak maksimum/minimum (uçlar dahil). Nokta apsisi mi değeri mi istendiği kökte AÇIK olsun ("yerel maksimum değeri", "yerel minimum noktasının apsisi").
Hatalar: $x$ değeriyle fonksiyon değerini karıştırma; her $f'(x)=0$ noktasını ekstremum sanma; mutlak ekstremumda uçları unutma; $f'$ grafiğinin tepesini $f$'nin ekstremumu sanma; işaret değişiminin yönünü ters alma.
- B7 | z 1,1,1,1,1 | Grafikten yerel/mutlak ekstremum okuma; polinomun yerel ekstremumu; $f'$ işaret tablosu.
- B8 | z 2,2,2,2,2,2,2,2,2,2 | $f'$ grafiğinden ekstremum sayısı/yeri; kapalı aralıkta mutlak en büyük/en küçük; ekstremum noktası verilen polinomda katsayı; sivri noktada ekstremum; çift katlı kök; $f(x)=k$ denkleminin kök sayısını yerel değerlerle belirleme (bir soru); yerel maks ile min arasındaki fark ya da uzaklık/eğim; kesirli fonksiyon; öğrenci hatası; önerme.
- B9 | z 3,3,3 | İki koşul (ekstremum + teğet ya da ekstremum + değer); parametreye göre ekstremumun olmaması; $f'$ grafiğinden mutlak en büyük değerin nerede alındığı. Her biri ayrı kurgu.

## ZATEN VAR (bunlara benzer yazma)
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

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde $f$ fonksiyonunun grafiği verilmiştir. $g(x)=3x-a$ olduğuna göre $f\\cdot g$ çarpım fonksiyonunun $x=2$ noktasında sürekli olmasını sağlayan $a$ değeri kaçtır?", "o": ["$-6$", "$-2$", "$3$", "$2$", "$6$"], "dogru": "$6$", "hata": ["$6-a=0$ yerine $6+a=0$ çözer.", "$a$'yı $f(2)=-2$ değerine eşitler.", "$a$'yı $f$'nin soldan limiti $3$'e eşitler.", "$a$'yı süreklilik aranan $x=2$ değeri sanır.", "DOĞRU"], "a": "$f$'nin soldan limiti $3$, sağdan limiti ve değeri $-2$'dir. $3g(2)=-2g(2)$ için $g(2)=0$ olmalı: $6-a=0$, $a=6$."}
{"s": "Tabloda $f$ fonksiyonunun ve türevinin bazı değerleri verilmiştir. $y=f(x)$ eğrisine apsisi $5$ olan noktada çizilen teğet, $y$ eksenini hangi ordinatlı noktada keser?", "o": ["$22$", "$2$", "$\\dfrac92$", "$17$", "$-18$"], "dogru": "$-18$", "hata": ["Teğet denkleminde işaret hatası yapıp $2+4\\cdot5$ hesaplamış.", "$f(5)$ değerini doğrudan kesim noktası sanmış.", "$y$ ekseni yerine $x$ eksenini kestiği noktayı bulmuş.", "Eğim olarak $x=2$ satırındaki $f'(2)$ değerini kullanmış.", "DOĞRU"], "a": "$x=5$ için $f(5)=2$, $f'(5)=4$. Teğet $y-2=4(x-5)$, yani $y=4x-18$. $x=0$ için $y=-18$."}
{"s": "$f(x)=ax^n$ fonksiyonunda $f(4)=24$ ve $f'(4)=9$'dur. $a$ gerçek, $n$ rasyonel sayı olduğuna göre $f(9)$ kaçtır?", "o": ["$81$", "$162$", "$36$", "$54$", "$69$"], "dogru": "$81$", "hata": ["DOĞRU", "$n=\\dfrac32$ bulduktan sonra $4^{\\dfrac32}$'yi $4$ alıp $a=6$ yazmış.", "Fonksiyonu $a\\sqrt{x}$ varsayıp $f'(4)$ koşulunu kontrol etmemiş.", "$f$'yi doğrusal ($n=1$) sayıp yalnız $f(4)=24$'ü kullanmış.", "$f(9)$'u $f(4)+5\\cdot f'(4)$ diye teğetle hesaplamış."], "a": "$\\dfrac{f'(4)}{f(4)}=\\dfrac{n}{4}=\\dfrac{9}{24}$ ise $n=\\dfrac32$. $a\\cdot8=24$, $a=3$. $f(9)=3\\cdot27=81$."}

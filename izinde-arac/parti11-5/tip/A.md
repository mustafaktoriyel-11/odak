# Tip listesi A: 11. sınıf, 56 soru (bileşke ikinci tur 24 + denklem/eşitsizlik ikinci tur 12 + eski konular 6 + harman 14). "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil ("koor", "tablo", "birim") olsun.
Düz formül sorusu YAZMA; ZATEN VAR'daki aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma (12. sınıf ve Mezun sorularını da tara). Üç adımı geçen uzun işlem YOK.
Eğriyi Python ifadesiyle ver; çizilen eğri kökteki kuralla AYNI olsun, asimptotu `kesik` ile çiz. Şekil cevabı yazmasın. Kökte verilen değeri şekilde yineleme. Şekil süs olmasın: soru şekil olmadan çözülüyorsa şekil koyma. Grafikten okunacak her değer ızgara noktasında olsun. İki grafik aynı düzlemdeyse hangisinin $f$, hangisinin $g$ olduğu ŞEKİLDEN belli olsun (üzerindeki adlı noktalarla: kökte "A noktasından geçen $f$" gibi). "Asimptot" yerine "grafiğin yaklaştığı ama kesmediği doğru" yaz. $\ln x$ geçen kökte "$e$ tabanında logaritma" diye kısaca açıkla; $\log x$ onluk logaritmadır.
Gerçek yaşam sorularında model kökte verilsin, sayılar gerçekçi ve sonuç tam/kolay olsun; gereken yaklaşık logaritma değeri kökte ya da tabloda verilsin. "Kaçıncı adımda hata" sorusunda tek ve kesin bir hatalı adım olsun.
Tanım kümesi sorusunda "en geniş tanım kümesi" de. Bütün partide YOK: mutlak değer, parçalı KURALLI fonksiyon (doğru parçalarından oluşan grafik serbest), dizi, limit, türev, integral, $n$ kez bileşke, birim/etkisiz fonksiyon adı.
Harman sorularında `konu` ilk yazılan asıl konu, `konular` iki kimlikli liste. Geçerli kimlikler: 11.1.1, 11.1.2, 11.2.1, 11.2.2, 11.2.3, 11.2.4, 11.2.5, 11.3.1, 11.3.2, 11.4.1, 11.4.2, 11.4.3, 11.4.4, 11.5.1, 11.5.2. İki konu da çözüm için GEREKLİ olsun.
SINIR (56 soru): fonksiyonlarda dört işlem ($f+g$, $f-g$, $f\cdot g$, $\dfrac fg$ adıyla yeni fonksiyon kurma) YOK, 24 Mayıs'ta açılıyor ve öbür yazarda.
## 11.5.1 Bileşke fonksiyonlar, İKİNCİ tur (24 soru, `konu` "11.5.1"). Yapıca ilk turdan (ZATEN VAR) farklı olsun.
Bileşenler doğrusal, karesel, karekök, rasyonel, sin/cos, üstel, logaritmik ya da tablo/grafikle verilen fonksiyonlardır. $(f\circ g)(x)=f(g(x))$. YOK: üçten çok fonksiyon, özyineleme, periyodik $f$ için genel sonuç, keyfî $f$ ve $g$ için $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ kuralı.
Hatalar: sırayı ters alma; $f(g(x))$'i çarpım sanma; tanım kümesini yalnız sadeleşmiş kurala bakarak bulma; içtekinin görüntüsünün dıştakinin tanım kümesinde olması gerektiğini unutma; girdi ile çıktıyı karıştırma; azalanla azalanın bileşkesini azalan sanma; $f^{-1}$'i $\frac1f$ sanma; ötelemenin yönü.
- H1 | z 1,1,1,2 | Değer ve ters yönde okuma: bileşkenin tablosunu tamamlama, $f(g(a))$ verilince $a$'yı grafikten bulma, bileşkenin hangi noktadan geçtiği.
- H2 | z 1,1,2,2 | Bileşkenin grafiği: $f$'nin grafiği verilip $f(x+2)$, $f(-x)$, $f(2x)$, $3-f(x)$ gibi bileşkelerin grafiğinden nokta, sıfır, aralık bulma; grafiği verilen bileşkenin hangisi olduğu.
- H3 | z 1,2,3 | Tanımlı olma koşulu: yeni kurguda (içteki fonksiyon grafikle, dıştaki $\sqrt{\ }$/$\log$/rasyonel; parametre ile tanım kümesi).
- H4 | z 1,2,2 | Kural bulma: $f(3x-2)$ gibi verilen ifadeden $f(x)$; $f\circ g$ ve $g$ verilince $f$; $f\circ g$ ve $f$ verilince $g$ (iki olası $g$'den koşulu sağlayan).
- H5 | z 1,2,2,3 | Nitel özellik: işaret tablosu, sıfır sayısı, artan/azalan aralık, en büyük-en küçük değer; içteki ve dıştaki ayrı ayrı grafik/tabloyla.
- H6 | z 2,3 | Muhakeme: bileşke hakkında varsayım ve karşı örnek; öğrencinin çözümünde ilk hatalı adım.
- H7 | z 1,2,2,3 | Gerçek yaşam, DÖRT AYRI yeni bağlam (ör. fırın sıcaklığı-pişme süresi, ışık-bitki büyümesi, döviz-gümrük, yarıçapı büyüyen su halkasının alanı, eğim-hız, tuzluluk-kaldırma): bileşkenin anlamı, sırası, belirli değere ulaşma anı.
## 11.4.4 Üstel/logaritmik denklem ve eşitsizlik, İKİNCİ tur (12 soru, `konu` "11.4.4")
YOK: bilinmeyenin tabanda olduğu logaritma, $x^{\log x}$, trigonometrik üs. Hatalar: tanım koşulunu denetlememe; $t=a^x$'te negatif $t$'yi alma; $0<a<1$'de yönü çevirmeme; yukarı/aşağı yuvarlama; yüzde değişimde çarpan yerine artışı alma.
- J1 | z 1,1,2 | Üstel ve logaritmik denklem: yeni kurgu (iki bilinmeyenli küçük sistem, köklü taban, ortak çarpan).
- J2 | z 1,2,2 | Eşitsizlik: tam sayı çözüm sayısı, tanım koşuluyla kesişim, parametre.
- J3 | z 2,3 | Grafikten: kesişim, çözüm aralığı, parametreye göre kök sayısı.
- J4 | z 1,2,2,3 | Gerçek yaşam, DÖRT AYRI yeni bağlam (ZATEN VAR'dakiler DIŞINDA; ör. ışığın suda azalması, pil doluluğu, orman alanı, haber yayılması, ikinci el araç değeri).
## Eski konuların yeni turu (6 soru)
- K1 | z 1,2,2 | `konu` "11.3.2" Trigonometrik denklem (yalnız birinci kuvvet, aralık kökte; toplam-fark formülü yok). Kök sayısını sayısal da doğrula.
- K2 | z 1,1,2 | `konu` "11.3.1", "11.4.1", "11.4.3" (birer soru) Nitel özellik ya da grafikten sabit bulma.
## Harman (14 soru, `konular` ZORUNLU)
- N1 | z 1,2,2,3 | `konu` "11.5.1", `konular` ["11.5.1","11.3.1"] Trigonometrik fonksiyonla bileşke: görüntü kümesi, sıfır, işaret, grafik.
- N2 | z 1,2,2 | `konu` "11.4.3", `konular` ["11.4.3","11.3.1"] Logaritma/üstel ile sin, cos değerleri: ör. $\log_2(\sin\alpha)$'nın tanımlı olduğu bölgeler, en büyük değeri (bileşke gösterimi olmadan).
- N3 | z 2,2,3 | `konu` "11.4.4", `konular` ["11.4.4","11.3.2"] ya da ["11.4.4","11.5.1"] Dönüşümle birbirine bağlanan denklem.
- N4 | z 1,2,3,3 | `konu` "11.5.1", `konular` ["11.5.1","11.4.1"] ya da ["11.5.1","11.4.3"] Üstel/logaritmik fonksiyonla bileşke: tanım kümesi, artanlık, ters.

## ZATEN VAR (bunlara benzer yazma)
- Şekildeki birim çemberde $\alpha$ açısına karşılık gelen nokta $P$'dir. $0^\circ\le x<360^\circ$ olmak üzere $\sin x=\sin\alpha$ denkleminin $\alpha$'dan farklı kökü kaç derecedir?
- Şekilde $y=\cos x$ fonksiyonunun grafiğinin bir bölümü verilmiştir. $\left[0,\dfrac{7\pi}{2}\right]$ aralığında $\cos x=-\dfrac12$ denkleminin kaç farklı kökü vardır?
- Şekildeki birim çemberde $\alpha$ açısının bitim kolu $x=1$ teğetine doğru uzatılmıştır. $[\pi,3\pi]$ aralığında $\tan x=\tan\alpha$ denkleminin köklerinin kümesi hangisidir?
- Şekildeki birim çemberde $\alpha$ açısına karşılık gelen nokta $P$'dir. $[-\pi,\pi]$ aralığında $\cot x=\cot\alpha$ denkleminin köklerinin toplamı kaçtır?
- Şekilde $y=2\sin x$ grafiği ile $y=1$ doğrusu $[0,2\pi]$ aralığında $A$ ve $B$ noktalarında kesişiyor. $A$ ve $B$'nin apsisleri toplamı kaçtır?
- Şekilde $y=\cos x$ grafiği ile bir yatay doğru $[0,2\pi]$ aralığında $A$ ve $B$ noktalarında kesişiyor. $A$'nın apsisi $\dfrac{2\pi}{5}$ ise $B$'nin apsisi kaçtır?
- Şekilde $y=\sin x$ grafiği ile $y=k$ doğrusu $[0,3\pi]$ aralığında $A$, $B$, $C$ ve $D$ noktalarında kesişiyor. $A$'nın apsisi $a$ ise $D$'nin apsisi aşağıdakilerden hangisidir?
- Şekilde $y=\sin x$ grafiği ile $y=-n$ doğrusu ($0<n<1$) $[-\pi,2\pi]$ aralığında dört noktada kesişiyor. Bu dört noktanın apsisleri toplamı kaçtır?
- $[0,2\pi]$ aralığında $2\cos 2x-1=0$ denkleminin kaç farklı kökü vardır?
- $2\sin\left(2x+\dfrac{\pi}{3}\right)+\sqrt3=0$ denkleminin en küçük pozitif kökü kaçtır?
- $[0,\pi]$ aralığında $3\tan 2x+\sqrt3=0$ denkleminin köklerinin toplamı kaçtır?
- $2\cos\left(x-\dfrac{\pi}{3}\right)+1=0$ denkleminin çözüm kümesi aşağıdakilerden hangisidir? ($k\in\mathbb{Z}$)
- $[0,\pi]$ aralığında $\sin 2x=\sqrt3\cos 2x$ denkleminin köklerinin toplamı kaçtır?
- $[0,\pi]$ aralığında $\sin 3x=\sin x$ denkleminin köklerinin toplamı kaçtır?
- $[0,2\pi]$ aralığında $\sin 3x=\cos x$ denkleminin kaç farklı kökü vardır?
- $[0,2\pi]$ aralığında $\cos 2x=\cos\left(x+\dfrac{\pi}{3}\right)$ denkleminin köklerinin toplamı kaçtır?
- $3\sin x-k+2=0$ denkleminin gerçek kökü olmasını sağlayan kaç farklı $k$ tam sayısı vardır?
- Şekilde $f(x)=a\sin x+b$ fonksiyonunun grafiği verilmiştir. $f(x)=2m-5$ denkleminin $[0,2\pi]$ aralığında tam üç farklı kökü olduğuna göre $m$ kaçtır?
- $m$ pozitif bir tam sayıdır. $[0,\pi]$ aralığında $\sin mx=\dfrac12$ denkleminin tam dört farklı kökü olmasını sağlayan $m$ değerlerinin toplamı kaçtır?
- Bir motorda pistonun üst yüzeyinin tabandan yüksekliği, $t$ milisaniye sonra $y(t)=4\cos\dfrac{\pi t}{3}+10$ santimetredir. Yükseklik ilk kez kaçıncı milisaniyede $8$ cm olur?
- Bir su çarkındaki kovanın su yüzeyine göre yüksekliği, $t$ saniye sonra $h(t)=4\sin\dfrac{\pi t}{12}+2$ metredir (negatif değer, kovanın su altında olduğunu gösterir). Bir tam turda kova kaç
- Bir salıncağın orta noktaya göre yatay konumu, $t$ saniye sonra $x(t)=1{,}2\cos\dfrac{\pi t}{2}$ metredir; negatif değerler geri tarafı gösterir. Salıncak orta noktanın $0{,}6$ m gerisinden 
- Bir direğin gölge boyu, güneş doğduktan $t$ saat sonra $g(t)=6\cot\dfrac{\pi t}{12}$ metredir ($0<t\le6$). Gölge boyunun $6\sqrt3$ metreden $2\sqrt3$ metreye inmesi kaç saat sürer?
- Bir serada sıcaklık, gece $00.00$'dan $t$ saat sonra $S(t)=21-6\cos\dfrac{\pi t}{12}$ derecedir ($0\le t\le24$). Fanlar sıcaklık $24$ derecenin üstündeyken çalışıyor. Fanlar bu sürede toplam
- Bir rüzgâr türbininde işaretli kanat ucunun yerden yüksekliği, $t$ saniye sonra $h(t)=60+40\sin\dfrac{\pi t}{3}$ metredir. İlk $30$ saniyede kanat ucu toplam kaç saniye $40$ metreden alçakta
- Bir öğrenci $2\sin 2x-1=0$ denklemini $[0,2\pi]$ aralığında tablodaki adımlarla çözüp iki kök buluyor. İlk hata kaçıncı adımdadır?
- $\cos 2x=\dfrac12$ denklemi $[0,2\pi]$ aralığında tablodaki iki yolla çözülüyor. Aşağıdaki değerlendirmelerden hangisi doğrudur?
- $m$ pozitif tam sayı olmak üzere $2\cos mx-k=0$ denkleminin $[0,\pi]$ aralığındaki köklerinin tamamı $\dfrac{\pi}{9}$, $\dfrac{5\pi}{9}$ ve $\dfrac{7\pi}{9}$'dur. Buna göre $m+k$ kaçtır?
- $[0,2\pi]$ aralığında $2\sin x+\sqrt2=0$ denkleminin köklerinin toplamı kaçtır?
- Şekilde $y=\sin 3x$ fonksiyonunun $[0,2\pi]$ aralığındaki grafiği verilmiştir. Bu aralıkta $\sin 3x=1$ denkleminin kaç farklı kökü vardır?
- $(-\pi,\pi)$ aralığında $2\cos\left(x+\dfrac{\pi}{4}\right)=\sqrt3$ denkleminin köklerinin toplamı kaçtır?
- Şekilde $[0,6\pi]$ aralığında $y=\tan\dfrac{x}{2}$ grafiği ile $y=\sqrt3$ doğrusu verilmiştir. Kesişim noktalarının apsisleri toplamı kaçtır?
- Bir şehirde gün uzunluğu, $21$ Marttan $t$ ay sonra yaklaşık $G(t)=12+3\sin\dfrac{\pi t}{6}$ saattir ($0\le t\le12$). Gün uzunluğu ikinci kez $13{,}5$ saat olduğunda $t$ kaç olur?
- Dinlenen bir kişinin akciğerlerindeki hava hacmi $t$ saniye sonra $V(t)=2{,}5-0{,}4\cos\dfrac{\pi t}{2}$ litredir. İlk $12$ saniyede hacim kaç kez $2{,}7$ litre olur?
- $\left[0,\dfrac{3\pi}{2}\right]$ aralığında $2\cos x=m-3$ denkleminin iki farklı kökü olmasını sağlayan $m$ tam sayılarının toplamı kaçtır?
- $[0,2\pi]$ aralığında $\tan x=\cot 2x$ denkleminin köklerinin toplamı kaçtır?
- $\left(\sqrt5\right)^{x-3}=\dfrac{1}{25}$ denklemini sağlayan $x$ değeri kaçtır?
- $2\cdot5^{x+1}=30$ denklemini sağlayan $x$ değeri aşağıdakilerden hangisidir?
- $4^{x+1}+2^{2x+1}=48$ denklemini sağlayan $x$ değeri kaçtır?
- $7-3^x=k$ denkleminin gerçek kökünün olmadığı $k$ değeri aşağıdakilerden hangisidir?
- $\log_{\dfrac13}(2x+5)=-2$ denklemini sağlayan $x$ değeri kaçtır?
- $\log_5(3x-4)=\log_5(x+12)$ denklemini sağlayan $x$ değeri kaçtır?
- $2\log_3 x-\log_3(x+6)=1$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?
- $\log_3(x^2-10)=\log_3(3x)$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?
- $\log_2(x-3)=\log_4(x+3)$ denklemini sağlayan $x$ değeri kaçtır?
- $3^x-27\cdot3^{-x}=6$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?
- $(\log_2 x)^2-\log_2 x^3=4$ denkleminin köklerinin çarpımı kaçtır?
- $4^x-9\cdot2^x+k=0$ denkleminin iki gerçek kökünün toplamı $3$ olduğuna göre $k$ kaçtır?
- Şekilde $y=2^x$ ve $y=4-x^2$ grafikleri verilmiştir. Buna göre $2^x+x^2-4=0$ denkleminin kaç farklı gerçek kökü vardır?
- Şekilde $y=\log_2 x$ fonksiyonunun grafiği verilmiştir. $x+\log_2 x=5$ denkleminin kökü hangi iki ardışık tam sayı arasındadır?
- Şekilde $y=2^x$ grafiği ile $y=m-x$ doğrusu $K$ noktasında kesişiyor. Buna göre $m$ kaçtır?
- Bir maya kültüründeki hücre sayısı eşit sürelerde aynı katla artıyor. İlk iki ölçüm tablodadır. Hücre sayısı başlangıçtan kaç saat sonra $10\,800$ olur?
- Yıllık $\%25$ getirili bir birikim hesabındaki para $t$ yıl sonra $B(t)=5000\cdot(1{,}25)^t$ TL'dir. Tablodaki yaklaşık değerlere göre para kaç yılda $20\,000$ TL olur?
- Fırından çıkan bir seramik parçanın sıcaklığı $t$ dakika sonra $T(t)=22+64\cdot e^{-0{,}05t}$ derecedir. Parça kaç dakika sonra $38$ dereceye iner? ($\ln$, $e$ tabanında logaritmadır; $\ln 2
- Suya atılan $60$ g tuzun $t$ dakikada çözünen kısmı $m(t)=60\left(1-2^{-\dfrac t3}\right)$ gramdır. $52{,}5$ g tuz kaçıncı dakikada çözünmüş olur?
- Radyoaktif bir örneğin miktarı tabloda verilmiştir. Madde sabit yarılanma süresiyle bozunduğuna göre yarılanma süresi kaç gündür?
- Eski bir uygulamanın kullanıcı sayısı $t$ ay sonra $E(t)=48\,000\cdot2^{-\dfrac t6}$, yeni uygulamanınki $Y(t)=750\cdot2^{\dfrac t3}$ ile modelleniyor. Kaç ay sonra iki uygulamanın kullanıcı
- Bir öğrenci $\log_5(x-1)^2=2$ denklemini tablodaki adımlarla çözüyor ve bir kökü yitiriyor. İlk hata hangi adımdadır?
- $\log_2\left[(x-3)(x-6)\right]=2$ denklemi tablodaki iki yolla çözülüyor. I. yolda çözüm kümesi $\{7\}$, II. yolda $\{2,7\}$ bulunuyor. Aşağıdaki değerlendirmelerden hangisi doğrudur?
- $(\log_3 x)^2+p\cdot\log_3 x+q=0$ denkleminin kökleri $\dfrac13$ ve $27$ olduğuna göre $p+q$ kaçtır?
- $\dfrac19<3^{x+1}\le 27$ eşitsizliğini sağlayan kaç tam sayı vardır?
- $\left(\dfrac25\right)^{3x-4}\ge\left(\dfrac{25}{4}\right)^{x-3}$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- $\dfrac{8}{2^{x}-1}\ge 2^{x}+1$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- $10<3^{x-1}\le 500$ eşitsizliğini sağlayan $x$ tam sayılarının toplamı kaçtır?
- $0<\log_4(x-3)\le\dfrac12$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- $2\log_3(x-2)\le\log_3(x+10)$ eşitsizliğini sağlayan kaç tam sayı vardır?
- $(\log_2 x)^2-\log_2 x^{3}-4<0$ eşitsizliğini sağlayan kaç tam sayı vardır?
- $\log_{\dfrac13}(x^2-6x+m)\le -1$ eşitsizliği her $x$ gerçek sayısı için sağlanıyorsa $m$'nin alabileceği en küçük tam sayı değeri kaçtır?
- Şekilde logaritmik bir $f$ fonksiyonu ile doğrusal bir $g$ fonksiyonunun grafikleri, kesişim noktaları $A$ ve $B$ ile verilmiştir. Buna göre $f(x)\ge g(x)$ eşitsizliğinin çözüm kümesi aşağıd
- Şekilde üstel bir $f$ fonksiyonu ile doğrusal bir $g$ fonksiyonunun grafikleri verilmiştir; $K$ kesişim noktasıdır. Buna göre $0<f(x)\le g(x)$ koşulunu sağlayan $x$ değerlerinin kümesi hangi
- Gerçek sayılarda tanımlı $f$ fonksiyonu artan, $g$ fonksiyonu azalandır; bazı değerleri tabloda verilmiştir. Buna göre $\log_{0{,}5}f(x)\ge\log_{0{,}5}g(x)$ eşitsizliğinin çözüm kümesi aşağı
- Bir arıtma sisteminde her filtre, kendisine gelen sudaki kirletici maddenin $\%60$'ını tutuyor. Kirletici miktarını başlangıçtakinin en çok $\%2$'sine indirmek için su, art arda en az kaç fi
- Deniz seviyesinden $h$ km yükseklikte hava basıncı yaklaşık $P(h)=100\cdot 2^{-h/5}$ kPa'dır. Bir ölçüm cihazı basınç en az $20$ kPa iken çalışıyor. Cihaz en çok kaç tam km yükseklikte çalış
- Bir uygulamanın $16\,000$ olan kullanıcı sayısı her yıl bir önceki yıla göre $\%50$ artıyor. Kullanıcı sayısı ilk kez kaçıncı yılın sonunda $200\,000$'i aşar? Gerekli yaklaşık logaritma değe
- Bir havuzda $5$ mg/L olan klor derişimi her saat $\%20$ azalıyor. Derişim $2$ mg/L'nin altına düşmeden klor eklenmesi gerekiyor. Klor en geç kaçıncı tam saatin sonunda eklenmelidir? Gerekli 
- Bir hoparlörden $d$ metre uzakta ses düzeyi $L(d)=110-20\log d$ desibeldir. Seyirciler, ses düzeyinin en az $70$, en çok $84$ desibel olduğu yerlere alınacaktır. Hoparlörden uzaklaşan düz bi
- $f$ ve $g$ fonksiyonlarının değerleri tabloda verilmiştir. $(f\circ g)(a)=1$ olduğuna göre $a$ kaçtır?
- Şekilde doğru parçalarından oluşan $f$ ve $g$ fonksiyonlarının grafikleri verilmiştir. Buna göre $(f\circ g)(2)$ kaçtır?
- $f(x)=x^2-4x+1$ olarak veriliyor; doğru parçalarından oluşan $g$ fonksiyonunun grafiği şekildedir. Buna göre $(f\circ g)(2)$ kaçtır?
- $f(x)=x^2+1$, $g(x)=\log_2 x$ ve $h(x)=3^x-1$ olduğuna göre $(f\circ g\circ h)(2)$ kaçtır?
- $f(x)=\dfrac{x+1}{x-1}$ ve $g(x)=\dfrac{2}{x}$ olduğuna göre, tanımlı olduğu değerler için $(f\circ g)(x)$ aşağıdakilerden hangisidir?
- $f(x)=3^x$ ve $g(x)=\log_3 x+2$ olduğuna göre her $x>0$ için $(f\circ g)(x)$ aşağıdakilerden hangisidir?
- Şekilde doğru parçalarından oluşan $f$ fonksiyonunun grafiği verilmiştir. $g(x)=2x-1$ ve $h=f\circ g$ olduğuna göre $h(x)=0$ denkleminin köklerinin toplamı kaçtır?
- $f(x)=x^2+2x$ olarak veriliyor; tepe noktası $T$ olan parabol, $g$ fonksiyonunun grafiğidir. Buna göre $(f\circ g)(x)$ aşağıdakilerden hangisidir?
- $f$ fonksiyonunun tanım kümesi $\{2,3,5,7,8\}$'dir. $g$ fonksiyonu tablodaki gibi tanımlanmıştır. $(f\circ g)(x)$'in tanımlı olduğu $x$ değerlerinin toplamı kaçtır?
- $f(x)=\sqrt{4-x}$ ve $g(x)=\log_3(x-1)$ olduğuna göre $f\circ g$ fonksiyonunun en geniş tanım kümesi aşağıdakilerden hangisidir?
- $f(x)=\dfrac{x}{x-2}$ ve $g(x)=\dfrac{6}{x-1}$ olduğuna göre $f\circ g$ fonksiyonunun en geniş tanım kümesinde bulunmayan gerçek sayıların toplamı kaçtır?
- $f(x)=\dfrac{1}{\log_2(x-2)}$ olarak veriliyor; doğru parçalarından oluşan $g$ fonksiyonunun grafiği şekildedir. $(f\circ g)(x)$ kaç $x$ tam sayısı için tanımlıdır?
- $f$ ve $g$ fonksiyonları $\{1,2,3,4,5\}$ kümesinde tablodaki gibi tanımlanmıştır. $(f\circ g)(x)=(g\circ f)(x)$ eşitliğini sağlayan $x$ değerlerinin toplamı kaçtır?
- $f(x)=3x+a$ ve $g(x)=2x-4$ fonksiyonları için her $x$ gerçek sayısında $(f\circ g)(x)=(g\circ f)(x)$ olduğuna göre $a$ kaçtır?
- Doğrusal bir $f$ fonksiyonu ile $g(x)=2x-1$ fonksiyonu için her $x$'te $(f\circ g)(x)=(g\circ f)(x)$ olmaktadır. $f(3)=7$ olduğuna göre $f(5)$ kaçtır?
- $h(x)=\sqrt{3^{x}+4}$ fonksiyonu $h=f\circ g$ biçiminde yazılmak isteniyor. $f$ ve $g$ aşağıdakilerden hangisi olabilir?
- $h(x)=(2^x+1)^2$ fonksiyonu $f\circ g$ biçiminde yazılacaktır. Aşağıdaki $f$, $g$ çiftlerinden hangisi buna UYGUN DEĞİLDİR?
- $f(x)=x^2$, $g(x)=\cos x$ ve $k(x)=3x$ fonksiyonları veriliyor. $h(x)=\cos(9x^2)$ fonksiyonu aşağıdakilerden hangisine eşittir?
- $g(x)=2x-1$ olmak üzere şekilde, doğru parçalarından oluşan $h=f\circ g$ fonksiyonunun grafiği verilmiştir. Buna göre $f(3)$ kaçtır?
- $f(x)=2^x$ ve her $x$ için $(f\circ g)(x)=8\cdot 4^{x}$ olduğuna göre $g(x)$ aşağıdakilerden hangisidir?
- $g(x)=x^2-2x$ ve her $x$ için $(f\circ g)(x)=x^4-4x^3+x^2+6x+1$ olduğuna göre $f(5)$ kaçtır?
- Grafik, bir dağ yolunda ilerleyen aracın yüksekliğinin ($h$ metre) zamana ($t$ dakika) göre değişimini gösteriyor. $h$ yüksekliğindeki hava sıcaklığı $T(h)=24-0{,}006h$ derecedir. Araç kaçın
- $f(x)=\ln(x-4)$ ve $g(x)=e^x$ fonksiyonları veriliyor ($\ln x$, $e$ tabanında logaritmadır). $(g\circ f)(x)=x-4$ eşitliğini sağlayan bütün $x$ gerçek sayılarının kümesi aşağıdakilerden hangi
- $f(x)=\sqrt{x+3}$ ve $g(x)=x^2-3$ fonksiyonları veriliyor. Hem $(f\circ g)(x)=x$ hem de $(g\circ f)(x)=x$ eşitliklerini sağlayan bütün $x$ gerçek sayılarının kümesi hangisidir?
- Doğru parçalarından oluşan bire bir $f$ fonksiyonunun grafiği şekildedir ve $g(x)=x^2-4$'tür. Buna göre $(f^{-1}\circ g)(3)$ kaçtır?
- Gerçek sayılarda tanımlı $f$ fonksiyonu artan, $g$ fonksiyonu azalandır. Aşağıdakilerden hangisi kesinlikle azalandır?
- $f(x)=\left(\dfrac13\right)^x$ olarak veriliyor; tepe noktası $T$ olan parabol $g$ fonksiyonunun grafiğidir. $f\circ g$ fonksiyonunun artan olduğu en geniş aralık hangisidir?
- $f(x)=5-2x$ olarak veriliyor; doğru parçalarından oluşan $g$ fonksiyonunun grafiği şekildedir. $h=f\circ g$ fonksiyonu aşağıdaki aralıkların hangisinde artandır?
- $f(x)=x^2-4x$ ve $g(x)=\log_{\dfrac12}x$ olduğuna göre $f\circ g$ fonksiyonunun artan olduğu en geniş aralık aşağıdakilerden hangisidir?
- $f$ ve $g$ gerçek sayılarda tanımlı fonksiyonlardır ve $g$ çift fonksiyondur. $f$ hakkında başka bilgi verilmediğine göre aşağıdakilerden hangisi kesinlikle çift fonksiyondur?
- Gerçek sayılarda tanımlı $f$ fonksiyonu tektir ve bazı değerleri tabloda verilmiştir. $g(x)=x^2-3$ olduğuna göre $(g\circ f)(-2)+(f\circ g)(-1)$ toplamı kaçtır?
- Şekilde tepe noktası $T$ olan parabol $f$ fonksiyonunun grafiğidir. $g(x)=\sin x$ olduğuna göre $f\circ g$ fonksiyonunun en büyük değeri ile en küçük değerinin toplamı kaçtır?
- Şekilde doğru parçalarından oluşan $f$ fonksiyonunun grafiği verilmiştir. $g(x)=2\sin x$ olduğuna göre $f\circ g$ fonksiyonunun en büyük değeri ile en küçük değeri arasındaki fark kaçtır?
- Şekilde tepe noktası $T$ olan parabol $f$ fonksiyonunun grafiğidir. $g(x)=4-3^x$ olduğuna göre $f\circ g$ fonksiyonunun görüntü kümesi aşağıdakilerden hangisidir?
- $A=\{1,2,3\}$ ve $B=\{1,2,3,4\}$ olmak üzere $g:A\to B$ ve $f:B\to A$ fonksiyonları için $f\circ g$ bire bir ve örtendir. Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?
- $A=\{1,2,3\}$, $B=\{1,2,3,4\}$ olsun. $g:A\to B$ fonksiyonu tabloda verilmiştir. $f\circ g$ bire bir ve örten olacak biçimde kaç farklı $f:B\to A$ fonksiyonu yazılabilir?
- Fiyatı $x$ TL $(x\ge 500)$ olan bir üründe kupon $k(x)=x-100$, vergi eklenmesi ise $v(x)=1{,}2x$ ile hesaplanıyor. İki işlem art arda uygulanacaktır. Müşteri hangi sırayla daha az öder ve ar
- Bir araç saatte $80$ km sabit hızla gidiyor. Grafik, depodaki yakıtın ($y$ litre) gidilen yola ($s$ km) göre değişimini gösteriyor. Depoda $9$ L yakıt kaldığında uyarı ışığı yanacaktır. Işık
- Bir çiftlikte $t$ yıl sonraki hayvan sayısı $N(t)=1200+80t$, $n$ hayvanın günlük yem ihtiyacı $Y(n)=3n$ kg, $y$ kg yemin bedeli $B(y)=12y$ TL'dir. Günlük yem bedeli ilk kez kaçıncı yılın son
- Gün batımından $t$ saat sonra hava sıcaklığı $c(t)=32-2t$ derece (Celsius) oluyor. Fahrenheit karşılığı $F(c)=1{,}8c+32$; bir böceğin dakikadaki ötüş sayısı $n(F)=4F-160$ ile modelleniyor. K
- $5^{x-1}=125$ denklemini sağlayan $x$ değeri kaçtır?
- $\log_{3}(2x-1)=2$ denkleminin çözümü kaçtır?
- $\left(\dfrac{1}{2}\right)^{x}>8$ eşitsizliğini sağlayan en büyük tam sayı değeri kaçtır?
- $\log_{2}x+\log_{2}(x-2)=3$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?
- $\log_{\frac{1}{3}}(x-1)\geq -2$ eşitsizliğini sağlayan kaç tam sayı vardır?
- $4^{x}-6\cdot 2^{x}+8=0$ denkleminin çözüm kümesindeki elemanların çarpımı kaçtır?
- $3^{x}+3^{2-x}=10$ denkleminin çözüm kümesindeki elemanların toplamı kaçtır?
- $\log_{2}(x^{2}-3x)\leq 2$ eşitsizliğini sağlayan kaç tam sayı vardır?
- $10\,000$ TL anapara yıllık $\%20$ bileşik faizle bankaya yatırılıyor. $3$ yıl sonunda hesaptaki para kaç TL olur?
- Bir radyoaktif maddenin miktarı her $5$ yılda yarıya inmektedir. Başlangıçta $640$ gram olan madde $20$ yıl sonra kaç gram olur?
- $3^{2x-1}=27$ denklemini sağlayan $x$ değeri kaçtır?
- $\log_{2}(x+3)=4$ denkleminin çözümü kaçtır?
- $2^{x}<16$ eşitsizliğini sağlayan en büyük tam sayı değeri kaçtır?
- $9^{x}-3^{x+1}-54=0$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?
- $\log(x+1)+\log(x-2)=1$ denkleminin çözümü kaçtır?
- $2^{x+3}-2^{x}=56$ denklemini sağlayan $x$ değeri kaçtır?
- $\log_{2}(x-1)<3$ eşitsizliğini sağlayan kaç tam sayı değeri vardır?
- $\left(\dfrac{1}{3}\right)^{x^{2}-4}>\dfrac{1}{81}$ eşitsizliğini sağlayan kaç tam sayı vardır?
- $\log_{2}x+\log_{x}2=\dfrac{5}{2}$ denkleminin çözüm kümesindeki elemanların çarpımı kaçtır?
- $\log_{2}(x^{2}-2x)=3$ denkleminin çözüm kümesindeki elemanların toplamı kaçtır?
- $3^{x}+3^{x+1}+3^{x+2}=351$ denklemini sağlayan $x$ değeri kaçtır?
- $4^{x}-3\cdot2^{x}-4\leq0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- $\log_{x}(x+6)=2$ denklemini sağlayan $x$ değeri kaçtır?
- Bir kültürdeki bakteri sayısı $t$ saat sonra $N(t)=500\cdot2^{t/3}$ ile modelleniyor. Bakteri sayısı kaç saat sonra $16\,000$ olur?
- Aşağıdaki denklemlerden hangisinin çözüm kümesi boş kümedir?
- Şekilde $f(x)=2^{x}$ ve $g(x)=-x+3$ fonksiyonlarının grafikleri ile kesişim noktaları verilmiştir. Buna göre $f(x)<g(x)$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- Bir ilacın kandaki miktarı, ilaç alındıktan $t$ saat sonra $M(t)=64\cdot\left(\dfrac{1}{2}\right)^{t/4}$ mg ile modelleniyor. Buna göre aşağıdakilerden hangisi doğrudur?
- $\log_{3}\left(x^{2}+1\right)>0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- Bir depremin büyüklüğü, sismografın kaydettiği en büyük genlik $A$ ile $M=\log A+c$ ($c$ sabit) bağıntısına göre hesaplanıyor. $7{,}5$ büyüklüğündeki bir depremin genliği, $6$ büyüklüğündeki
- Ses şiddeti $I$ olan bir sesin düzeyi $L=10\log\dfrac{I}{I_{0}}$ desibel ile verilir. Bir sesin şiddeti $8$ katına çıkarılırsa ses düzeyi kaç desibel artar? ($\log2=0{,}3$ alınız.)
- pH değeri $\text{pH}=-\log[H^{+}]$ ile hesaplanır. pH değeri $3{,}4$ olan bir çözeltiye su eklenerek $[H^{+}]$ derişimi $\dfrac15$ katına düşürülüyor. Yeni pH değeri kaç olur? ($\log2=0{,}3$
- Sıcaklığı $20^\circ$C olan bir odaya $100^\circ$C'deki bir çay bırakılıyor. $t$ dakika sonra çayın sıcaklığı $T(t)=20+80\cdot\left(\dfrac{1}{2}\right)^{t/10}$ derece olarak modelleniyor. Çay
- $\left(\dfrac{2}{3}\right)^{x+1}=\left(\dfrac{9}{4}\right)^{x}$ denkleminin çözümü kaçtır?
- $2^{x+1}\cdot5^{x-1}=400$ denkleminin çözümü kaçtır?
- $x^{\log x}=1000x^{2}$ denkleminin çözüm kümesindeki elemanların çarpımı kaçtır?
- $\log_{\dfrac{1}{3}}(x-2)\ge\log_{\dfrac{1}{3}}(14-3x)$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?
- $4^{x}-2^{x+2}+m=0$ denkleminin iki farklı gerçek kökü olması için $m$'nin alabileceği tam sayı değerlerinin toplamı kaçtır?
- Bir deneyde $X$ türü bakterilerin sayısı $t$ saat sonra $500\cdot2^{t/3}$, $Y$ türü bakterilerin sayısı $2000\cdot2^{t/6}$ olarak modelleniyor. İki türün sayıları kaç saat sonra eşit olur?
- $3^{x}\cdot9^{y}=243$ ve $\log_{2}(x+y)=2$ olduğuna göre $x\cdot y$ kaçtır?
- $a_{1}=3$ ve ortak çarpanı $2$ olan geometrik dizinin ilk $n$ teriminin toplamı $3\,069$ olduğuna göre $n$ kaçtır?
- $0<x<\dfrac{\pi}{2}$ olmak üzere $2^{\sin x}=\sqrt2$ denkleminin çözümü aşağıdakilerden hangisidir?
- İlk terimi $5$, ortak çarpanı $3$ olan geometrik dizinin $1000$'den büyük ilk terimi kaçıncı terimdir?
- $\dfrac{9^{\cos^2x}}{3}=\sqrt3$ denkleminin $(0,\pi)$ aralığında iki kökü vardır. Büyük kök ile küçük kökün farkı kaçtır?
- $k$ bir gerçek sayı olmak üzere $x<k$ için $f(x)=9^x$, $x\ge k$ için $f(x)=4\cdot3^x-3$ olarak tanımlanan $f$ fonksiyonu gerçek sayılarda süreklidir. $k$'nin alabileceği değerlerin toplamı k
- Tabloda türevlenebilir $f$ ve $g$ fonksiyonlarının ve türevlerinin bazı değerleri verilmiştir. Buna göre $(f\circ g)'(2)$ kaçtır?
- Şekilde doğru parçalarından oluşan $f$ ve $g$ fonksiyonlarının grafikleri verilmiştir. Buna göre $(f\circ g)'(1)$ kaçtır?
- $f(x)=x^3-6x^2+9x$ olduğuna göre $f'(\log_2x)=0$ denkleminin köklerinin çarpımı kaçtır?
- $y=4^x$ grafiği $12$ birim yukarı ötelenerek $g$, $y=2^x$ grafiği $3$ birim sola ötelenerek $h$ grafiği elde ediliyor. Buna göre $g(x)\le h(x)$ eşitsizliğinin çözüm kümesi hangisidir?
- $f(x)=2x+1$ ve $g(x)=x^{2}-3$ olduğuna göre $(f\circ g)(2)$ kaçtır?
- $f(x)=2x+3$ ve $(f\circ g)(x)=6x+5$ olduğuna göre $g(2)$ kaçtır?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Bir limanda gece $00.00$'dan $t$ saat sonra su derinliği $d(t)=3\\sin\\dfrac{\\pi t}{6}+8$ metredir. $0\\le t\\le24$ iken su en yüksek düzeye ikinci kez saat kaçta ulaşır ve derinlik kaç metre olur?", "o": ["Saat $09.00$; $11$ m", "Saat $12.00$; $11$ m", "Saat $15.00$; $3$ m", "Saat $15.00$; $8$ m", "Saat $15.00$; $11$ m"], "dogru": "Saat $15.00$; $11$ m", "hata": ["En yüksek an yerine en alçak anın saatini alır.", "İkinci tepeyi bir periyot sonunda sanır.", "Genliği derinlik sanır.", "Orta düzeyi en yüksek derinlik sanır.", "DOĞRU"], "a": "Periyot $12$ saattir. Sinüs ilk kez $\\dfrac{\\pi t}{6}=\\dfrac{\\pi}{2}$, yani $t=3$'te $1$ olur; ikinci kez $t=15$'te. Derinlik $3+8=11$ m."}
{"s": "Bir öğrenci, bütün pozitif $x$ ve $y$ sayıları için $\\log_2(x+y)=\\log_2 x+\\log_2 y$ olduğunu öne sürüyor. Aşağıdaki $(x,y)$ ikililerinden hangisi bu iddiayı ÇÜRÜTMEZ?", "o": ["$(1,1)$", "$(4,4)$", "$(8,8)$", "$(2,4)$", "$\\left(3,\\dfrac32\\right)$"], "dogru": "$\\left(3,\\dfrac32\\right)$", "hata": ["$\\log_2 1=0$ olduğu için iki tarafın da $0$ olduğunu sanır.", "$x+y=8$ ile $x\\cdot y=16$'yı ayırt etmez.", "Eşit iki sayı için eşitliğin her zaman sağlandığını sanır.", "$x+y=6$ ile $x\\cdot y=8$'i ayırt etmez.", "DOĞRU"], "a": "Sağ taraf $\\log_2(xy)$'dir; eşitlik için $x+y=xy$ gerekir. $3+\\dfrac32=3\\cdot\\dfrac32=\\dfrac92$ olduğundan bu ikili eşitliği sağlar."}
{"s": "$A=\\{1,2,3\\}$ ve $B=\\{1,2,3,4\\}$ olmak üzere $g:A\\to B$ ve $f:B\\to A$ fonksiyonları için $f\\circ g$ bire bir ve örtendir. Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?", "o": ["$g\\circ f$ bire birdir.", "$g$ bire bir, $f$ örtendir.", "$f$ ve $g$ bire birdir.", "$g$ örten, $f$ bire bir değildir.", "$f$ bire bir, $g$ örtendir."], "dogru": "$g$ bire bir, $f$ örtendir.", "hata": ["$f\\circ g$'nin özelliğinin $g\\circ f$'ye de geçtiğini sanır.", "DOĞRU", "Bileşke bire birse iki fonksiyonun da bire bir olacağını sanır.", "Üç elemanlı kümeden dört elemanlı kümeye örten fonksiyon olabileceğini sanır.", "Bire birlik ile örtenliğin hangi fonksiyondan geldiğini karıştırır."], "a": "$g(a)=g(b)$ olsa $f(g(a))=f(g(b))$ olurdu; o hâlde $g$ bire birdir. $f\\circ g$ örten olduğu için $A$'nın her elemanı $f$'nin de değeridir; $f$ örtendir."}

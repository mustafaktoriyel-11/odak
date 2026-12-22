G=r"""Bu sorular 11 Mart - 7 Nisan'da sorulacak. Düz formül sorusu YAZMA; ZATEN VAR'daki aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma (12. sınıf sorularını da tara). Üç adımı geçen uzun işlem YOK.
Eğriyi Python ifadesiyle ver; çizilen eğri kökteki kuralla AYNI olsun, asimptotu `kesik` ile çiz. Şekil cevabı yazmasın. Kökte verilen değeri şekilde yineleme. Uzunluk/ölçü gerekiyorsa köke yaz, şekildeki etiket belirsiz kalmasın. Şekil süs olmasın: soru şekil olmadan çözülüyorsa şekil koyma. π'li eksende etiketler "π/2", "−π/2" biçiminde.
"""
L={
'A':(['11.3.2','11.3.1','11.4.1','12.1.1'],r"""# Tip listesi A: 11. sınıf, 56 soru (11.3.2 28 + 11.4.1 28). "z" sütunundaki her sayı bir soru demektir. En az 28 soruda şekil ("koor"+"egri", "birim", "tablo") olsun.
"""+G+r"""## 11.3.2 Trigonometrik denklemler (28 soru, `konu` "11.3.2")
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
"""),
'B':(['11.4.2','11.4.3','12.1.2'],r"""# Tip listesi B: 11. sınıf, 56 soru (11.4.2 20 + 11.4.3 36). "z" sütunundaki her sayı bir soru demektir. En az 26 soruda şekil ("koor"+"egri", "tablo") olsun. 11.4.3 sorularına `bolum` alanı ekle: "a" ya da "b" (aşağıdaki başlık harfi); 11.4.2'ye ekleme.
"""+G+r"""SINIR (hepsi): üstel fonksiyon ve nitel özellikleri biliniyor ($g(x)=k\cdot a^{mx\pm r}\pm s$, $e\approx2{,}72$). Onluk logaritma $\log x$, doğal logaritma $\ln x$ (ilk geçtiği kökte "$e$ tabanında logaritma" diye açıkla).
YOK: logaritmik/üstel denklem ve eşitsizlik ÇÖZME (bilinmeyeni birden çok yerde geçen denklem, $\log_2x+\log_2(x-2)=3$ gibi; sonraki konu), bileşke fonksiyon ($\log_2(\log_3x)$, $\log(x^2-4)$ dahil: içteki ifade yalnız doğrusal $mx+n$), değişken taban ($\log_{x-1}$), dizi, trigonometri, limit, türev. Tanımdan tek adımda bulunan ($\log_2(x-1)=3$ ise $x=9$) serbest.
Hatalar: taban ile sonucun yerini karıştırma; $\log_a1=1$ ya da $\log_aa=0$ alma; $\log_a(x+y)=\log_ax+\log_ay$ sanma; $\log_a\frac{x}{y}$ yerine $\frac{\log_ax}{\log_ay}$; $(\log_ax)^2$ ile $\log_ax^2$'yi karıştırma; taban değiştirmede pay-paydayı ters yazma; $\log_{a^n}x$'te $n$ ile çarpma; tersini alırken $\frac{1}{f(x)}$ bulma; tersin tanım kümesi ile görüntü kümesini değiştirmeme; ötelemenin yönünü ters alma; içteki ifadenin pozitif olması yerine sıfırdan farklı olmasını isteme; onluk logaritmada 1 artışı 1 kat sanma.
## 11.4.2 Üstel fonksiyonun tersi ve logaritma (20 soru, `konu` "11.4.2")
Logaritmanın İŞLEM özellikleri (çarpım, bölüm, kuvvet, taban değiştirme) bu konuda KULLANILMAZ; yalnız tanım $\log_ab=c\Leftrightarrow a^c=b$ ve ters fonksiyon.
- B1 | z 1,1,1,2 | Tanım: üstel yazımdan logaritmaya, değer bulma (kesirli, köklü sonuçlar dahil), $a^{\log_ax}=x$.
- B2 | z 1,1,2,2 | Tablo ve grafikle ters: $(p,q)$ ile $(q,p)$; $y=x$ doğrusuna göre simetri; iki eğride eşleşen noktalar, bu noktalarla kurulan üçgen/dikdörtgenin alanı.
- B3 | z 1,2,2,2,3 | $g(x)=k\cdot a^{mx\pm r}\pm s$ fonksiyonunun tersinin kuralı, tanım ve görüntü kümesi, tersin geçtiği nokta; tersin fonksiyon olma koşulu (bire bir ve örten; değer kümesi nasıl seçilmeli).
- B4 | z 1,2,2,3 | Bağlam: deprem büyüklüğü, ses düzeyi, pH, karbon-14; tanımla çözülsün, bağıntı kökte verilsin. Dördü ayrı bağlam.
- B5 | z 2,3,3 | Muhakeme: ters alma işleminde hatalı adım, önerme değerlendirme, logaritmanın iki ardışık tam sayı arasında yeri.
## a. (11.4.3) Logaritmik fonksiyonun grafiği, dönüşümleri, nitel özellikleri (24 soru, `konu` "11.4.3", `bolum` "a")
İşlem özellikleri burada da KULLANILMAZ.
- B6 | z 1,1,1,1 | Referans $\log_ax$: grafikten taban, artan-azalan, sıfır, işaret ($0<x<1$ ve $x>1$).
- B7 | z 1,1,2,2,2 | Dönüşüm $k\cdot\log_a(mx\pm r)\pm s$: grafikten kural, düşey asimptot (ilk geçtiği kökte açıkla: grafiğin yaklaştığı ama kesmediği düşey doğru), öteleme yönü, eksenlere göre yansıma.
- B8 | z 1,2,2,3 | En geniş tanım kümesi ($mx+n>0$, $m<0$ dahil; iki logaritmanın birlikte tanımlı olduğu tam sayılar), sıfır, işaret, belirli aralıkta en büyük/en küçük değer.
- B9 | z 2,2,3,3 | Tabanları farklı grafiklerin sıralanışı; taban/parametre bulma; grafik üzerindeki noktalarla uzunluk ya da alan.
- B10 | z 1,2,2,3 | $\log_a(mx+n)$'nin tersi; bire birlik; önerme değerlendirme; artış hızının üstel fonksiyonla karşılaştırılması (tablo).
- B11 | z 2,2,3 | Gerçek yaşam modeli (öğrenme/unutma eğrisi, ses düzeyi, ağaç boyu, yıldız parlaklığı): model kökte verilsin, tanımla çözülsün.
## b. (11.4.3) İşlem özellikleri (12 soru, `konu` "11.4.3", `bolum` "b")
Çarpım, bölüm, kuvvet, taban değiştirme.
- B12 | z 1,1,1,2 | Tek özellik, yeni bir kurgu içinde ($\log_2$ değerlerinden oluşan tablo; $\log_2 8x$ grafiğinin $\log_2x$'in ötelenmişi olması gibi).
- B13 | z 1,2,2,2 | Verilen $\log$ değerleri cinsinden yazma; taban değiştirme; rasyonel olup olmadığını tartışma; sayının basamak sayısı ($\log$ değeri kökte verilerek).
- B14 | z 2,2,3,3 | Yanlış genellemeyi bulma/karşı örnek; ispat adımı; bağlam (ses düzeyi ya da depremde kat ile fark); iki özelliğin birlikte kullanımı.
""")}

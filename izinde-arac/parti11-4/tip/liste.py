G=r"""Düz formül sorusu YAZMA; ZATEN VAR'daki aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma (12. sınıf ve Mezun sorularını da tara). Üç adımı geçen uzun işlem YOK.
Eğriyi Python ifadesiyle ver; çizilen eğri kökteki kuralla AYNI olsun, asimptotu `kesik` ile çiz. Şekil cevabı yazmasın. Kökte verilen değeri şekilde yineleme. Uzunluk/ölçü gerekiyorsa köke yaz. Şekil süs olmasın: soru şekil olmadan çözülüyorsa şekil koyma. "Asimptot" yerine "grafiğin yaklaştığı ama kesmediği doğru" yaz. $\ln x$ geçen kökte "$e$ tabanında logaritma" diye kısaca açıkla; $\log x$ onluk logaritmadır.
Gerçek yaşam sorularında model kökte verilsin, sayılar gerçekçi ve sonuç tam/kolay olsun; gereken yaklaşık logaritma değeri kökte ya da tabloda verilsin. "Kaçıncı adımda hata" sorusunda tek ve kesin bir hatalı adım olsun.
"""
L={
'A':(['11.3.2','11.4.1','11.4.2','11.4.3','12.1.2','12.1.3','11.4.4'],r"""# Tip listesi A: 11. sınıf, 56 soru (32 tekrar turu + 24 soru 11.4.4 denklem). "z" sütunundaki her sayı bir soru demektir. En az 22 soruda şekil ("koor"+"egri", "birim", "tablo") olsun.
"""+G+r"""## 1. bölüm: işlenmiş konuların İKİNCİ turu (32 soru). Yapıca ilk turdan (ZATEN VAR) farklı olsun.
SINIR (32 soru): üstel ve logaritmik fonksiyonların nitel ve işlem özellikleri, trigonometrik denklemin yalnız birinci kuvveti biliniyor. YOK: bilinmeyeni birden çok yerde geçen üstel/logaritmik denklem, üstel/logaritmik eşitsizlik çözme (2. bölümün konusu), bileşke fonksiyon ($\log_2(\log_3x)$, $2^{x^2}$; içteki ifade yalnız $mx+n$), değişken taban, dizi, limit, türev; trigonometride toplam-fark/yarım açı formülü, $\sin^2x$, arcsin, $a\sin x+b\cos x=c$.
Hatalar: $\log_a(x+y)=\log_ax+\log_ay$; $\log_a\frac xy$ yerine $\frac{\log_ax}{\log_ay}$; $(\log_ax)^2$ ile $\log_ax^2$; taban değiştirmede pay-paydayı ters yazma; $\log_{a^n}x$'te $n$ ile çarpma; $k\cdot a^x$'i $(ka)^x$ sanma; ötelemenin yönü; görüntü kümesine $s$'yi katmama; trigonometride ikinci kökü unutma, periyodu $m$'ye bölmeme, aralık ucu.
- C1 | z 1,1,1,1 | `konu` "11.4.3" İşlem özelliği tek adımda, yeni kurguda: tabloda $\log$ değerleri, grafik üzerinde iki noktanın ordinat farkından apsislerin oranı, çarpmanın ötelemeye dönüşmesi, taban değiştirme.
- C2 | z 2,2,2,2 | `konu` "11.4.3" Verilen değerler cinsinden yazma; $\log_ab$ ile $\log_ba$; $a^{\log_bc}=c^{\log_ba}$ düşüncesi; ondalık sayının virgülden sonraki sıfır sayısı ya da iki büyük sayının logaritmayla karşılaştırılması.
- C3 | z 2,2,3 | `konu` "11.4.3" Bağlam: pH, ses düzeyi, deprem DIŞINDA (ör. müzikte oktav-frekans, fotoğrafta ışık durağı, bilgi miktarı/bit, kütüphane arama adımı, logaritmik ölçekli eksen): kat ile fark ilişkisi.
- C4 | z 1,2,3 | `konu` "11.4.3" Muhakeme: önermeyi çürüten örnek, hatalı adım, hangi eşitliğin her zaman doğru olduğu.
- C5 | z 1,1,2,2,2,3 | `konu` "11.4.1" Üstel fonksiyon: grafikten sabitler, iki grafiğin birbirine dönüşümü, görüntü kümesi, eşit aralıklarda sabit oran, büyüme/azalma modeli (ilk turdakinden başka bağlam), parametre.
- C6 | z 1,2,2,3 | `konu` "11.4.2" Ters fonksiyon ve logaritmanın tanımı: grafik/tablodan ters, tersin tanım kümesi, iki ardışık tam sayı arası, simetrik noktalar.
- C7 | z 1,1,2,2,2,2,3,3 | `konu` "11.3.2" Trigonometrik denklem: kök sayısı, köklerin toplamı, grafikten kesişim, parametre, 2 gerçek yaşam bağlamı (dönme dolap, gelgit, piston, su çarkı, salıncak, gölge, sera, rüzgâr türbini DIŞINDA). Aralık her kökte yazılsın; kök sayısını sayısal da doğrula.
## 2. bölüm: 11.4.4 Üstel ve logaritmik DENKLEM problemleri (24 soru, `konu` "11.4.4")
SINIR: $f(x)=0$ ve $f(x)=g(x)$ biçiminde denklemler; üstel ve logaritmanın bütün işlem özellikleri serbest; $t=a^x$ ya da $t=\log_ax$ ile ikinci dereceye dönüşen denklem serbest. YOK: eşitsizlik ÇÖZME (öbür yazarda), bilinmeyenin tabanda olduğu logaritma ($\log_x8$), $x^{\log x}$, dizi, trigonometrik üs, limit, türev, "bileşke" sözcüğü ve gösterimi.
Hatalar: tanım koşulunu (içteki ifadenin pozitif olması) denetlemeyip fazla kök alma; $\log_a x+\log_a y=\log_a(x+y)$; $a^x+a^y=a^{x+y}$; $t=a^x$'te negatif $t$'yi kök sayma, $t$'yi $x$ sanma; $\log_a x^2=2\log_ax$'te negatif kökü yitirme; üsleri eşitlerken tabanı yanlış çevirme; yüzde artışta çarpan yerine artışı alma; yarılanma sayısı ile süreyi karıştırma.
- D1 | z 1,1,1,1 | Üstel denklem: ortak tabana getirme (kesirli/köklü taban), logaritmayla çözüm ($3^x=7$; sonucun yazılışı), ortak çarpan, çözümü olmayan denklem.
- D2 | z 1,1,2,2,2 | Logaritmik denklem: tek logaritma, iki logaritmanın toplamı/farkı, elenen kök, $\log_a f=\log_a g$, farklı tabanlar (4 ile 2).
- D3 | z 2,2,3 | $t$ dönüşümüyle ikinci dereceye dönen denklem: üstel, logaritmik, parametreli (kök sayısı ya da köklerin toplamı).
- D4 | z 1,2,2 | Grafikle çözüm: iki eğrinin (biri doğru olabilir) kesişiminden kök sayısı, kökün hangi iki tam sayı arasında olduğu, kesişim noktasından parametre.
- D5 | z 1,2,2,2,2,3 | Gerçek yaşam, ALTI AYRI bağlam: biyoloji (hücre/bakteri), ekonomi (birikimin hedefe ulaşması), fizik (soğuma ya da basınç-yükseklik), kimya (pH ya da çözünme), yarılanma süresi bulma, iki modelin eşitlendiği an. Bilinmeyen süre ya da oran olsun; ZATEN VAR'daki modelleri kullanma.
- D6 | z 2,3,3 | Muhakeme: öğrencinin çözümünde ilk hatalı adım/yitirilen ya da fazladan kök; iki çözüm yolunu değerlendirme; kökleri verilen denklemde katsayı bulma.
"""),
'B':(['11.4.4','11.5.1','12.1.3'],r"""# Tip listesi B: 11. sınıf, 56 soru (11.4.4 eşitsizlik 16 + 11.5.1 bileşke fonksiyon 40). "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil ("koor", "tablo") olsun. 11.5.1 sorularına `bolum` alanı ekle: "a" ya da "b" (başlık harfi); 11.4.4'e ekleme.
"""+G+r"""## 11.4.4 Üstel ve logaritmik EŞİTSİZLİK problemleri (16 soru, `konu` "11.4.4")
SINIR: $f(x)<g(x)$, $f(x)\le g(x)$ biçiminde eşitsizlikler; üstel ve logaritmanın bütün özellikleri ile $t=a^x$ dönüşümü serbest. Yalnız denklem çözdüren soru YAZMA (öbür yazarda). YOK: değişken taban, dizi, trigonometrik üs, limit, türev, "bileşke" sözcüğü ve gösterimi.
Hatalar: $0<a<1$ tabanında yönü çevirmeme (ya da $a>1$'de çevirme); içteki ifadenin pozitif olması koşulunu unutma; negatif sayıyla (ör. $\log0{,}5$) bölerken yönü çevirmeme; $t=a^x$'te alt sınırı 0 alıp $x$'e taşıma; uç noktayı dahil etme/etmeme; "en az kaç tam yıl" sorusunda aşağı yuvarlama; grafikte altta/üstte olmayı karıştırma.
- E1 | z 1,1,2,2 | Üstel eşitsizlik: taban 1'den büyük / küçük; iki yanlı eşitsizlik; $t$ dönüşümü; tam sayı çözüm sayısı ya da çözüm aralığı.
- E2 | z 1,2,2,3 | Logaritmik eşitsizlik: tanım koşuluyla birlikte; iki logaritmanın karşılaştırılması; parametre.
- E3 | z 1,2,2 | Grafikten: iki eğri/doğrunun kesişim apsislerinden $f(x)\ge g(x)$ çözüm kümesi; iki koşulun birlikte sağlandığı aralık; tablo.
- E4 | z 1,2,2,2,3 | Gerçek yaşam, BEŞ AYRI bağlam (ör. suyun arıtılması/filtre sayısı, ilacın etkili kaldığı süre, birikimin hedefi ilk aştığı yıl, izin verilen ses sınırı, atmosfer basıncı/yükseklik sınırı): "en az kaç", "en çok kaç saat". ZATEN VAR'daki modelleri kullanma.
## 11.5.1 Bileşke fonksiyonlar (40 soru, `konu` "11.5.1")
SINIR (40 soru): bileşenler doğrusal, karesel, karekök, rasyonel, trigonometrik (sin, cos), üstel, logaritmik ya da yalnız tablo/grafikle verilen fonksiyonlardır. Gösterim $(f\circ g)(x)=f(g(x))$. YOK: mutlak değer, parçalı KURALLI fonksiyon (doğru parçalarından oluşan grafik serbest), $n$ kez bileşke / $f\circ f\circ\dots$ örüntüsü (en çok üç fonksiyon), özyineleme, periyodik $f$ için genel sonuç, bileşkeli uzun denklem ve eşitsizlik, keyfî $f$ ve $g$ için $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ kuralı, birim fonksiyon adı, fonksiyonlarda dört işlem ($f+g$, $f\cdot g$, $\frac fg$; sonraki konu), limit, türev.
Hatalar: sırayı ters alma ($g(f(x))$ bulma); $f(g(x))$'i $f(x)\cdot g(x)$ sanma; içteki kuralı yalnız ilk $x$'in yerine yazma; $(x+3)^2=x^2+9$; tanım kümesini yalnız sonucun sadeleşmiş kuralına bakarak bulma; içteki fonksiyonun görüntüsünün dıştakinin tanım kümesinde olması gerektiğini unutma; tablo/grafikte girdi ile çıktıyı karıştırma; azalan ile azalanın bileşkesini azalan sanma; çiftlik için dıştaki fonksiyona bakma; $f^{-1}$'i $\frac1f$ sanma.
### a. Tanım, kural, koşul, bileşenlere ayırma (22 soru, `bolum` "a")
Artan-azalan, tek-çift, bire bir-örten ve ters fonksiyon burada KULLANILMAZ (b'de).
- F1 | z 1,1,1,1 | Değer: iki tablo; iki grafik; bir kural bir grafik; kurallardan üç fonksiyonun bileşkesi.
- F2 | z 1,1,2,2 | Bileşkenin kuralını bulma (karesel, rasyonel, üstel-logaritmik bileşenlerle); grafiğin $f(x-3)$, $f(2x)$, $f(x)+k$ biçiminde bileşke olarak görülmesi.
- F3 | z 1,2,2,3 | Tanımlı olma koşulu: içtekinin görüntüsü ile dıştakinin tanım kümesi (tablo/küme); $\sqrt{\ }$, $\log$ ve rasyonel dış fonksiyonla en geniş tanım kümesi; sadeleşen kuralda gizli kalan koşul.
- F4 | z 2,2,3 | $f\circ g$ ile $g\circ f$: hangi $x$'te eşit, hangi parametrede hep eşit, karşı örnek.
- F5 | z 1,1,2 | Verilen fonksiyonu iki ya da üç fonksiyonun bileşkesi olarak yazma ($\sqrt{\sin x+1}$, $2^{x^2-1}$ gibi; başkalarını seç); uygun OLMAYAN ayrıştırmayı bulma.
- F6 | z 2,2,3 | Bileşke ve bileşenlerden biri verilince öbürünün değerini/kuralını bulma (ters fonksiyon kullanmadan, içteki ifadeyi eşitleyerek ya da kuralı kurarak).
- F7 | z 2 | Bağlam: iki bağımlılığın zinciri (ör. balondaki gaz kütlesi zamana, basınç kütleye bağlı).
### b. Nitel özellikler, ters ile bileşke, bağlam (18 soru, `bolum` "b")
- G1 | z 1,2,2 | Somut bir fonksiyonla tersinin bileşkesi ($x$'i verir) ve bunun hangi kümede geçerli olduğu (ör. $\sqrt{\ }$ ile kare, $\ln$ ile $e^x$); tersi verilen somut fonksiyonla değer bulma.
- G2 | z 1,2,2,3 | Artanlık-azalanlık: artan/azalan bileşenlerden bileşkenin türü; belirli aralıkta (karesel iç fonksiyonla) artan olduğu aralık; tablo ya da grafikle.
- G3 | z 1,2 | Teklik-çiftlik: "iç fonksiyon çiftse bileşke çifttir" ve benzerleri; doğru önermeyi ya da karşı örneği seçme.
- G4 | z 2,2,3 | En büyük/en küçük değer, sıfır ve işaret: ör. sınırlı bir iç fonksiyonla karesel/üstel dış fonksiyon; içtekinin görüntü kümesinden bileşkenin görüntü kümesi.
- G5 | z 2,3 | Bire birlik ve örtenlik: bileşke bire birse içteki bire birdir gibi sonuçlar; tablo/küme örneği, karşı örnek.
- G6 | z 1,2,2,3 | Gerçek yaşam, DÖRT AYRI bağlam: indirim ile vergi sırası, yol-yakıt, nüfus-yiyecek, birim/sıcaklık dönüşümü ya da ses-uzaklık gibi. Sırayı değiştirince sonucun değişip değişmediği, bileşkenin anlamı (hangi bileşke anlamsız), ilk ulaşma anı.
""")}

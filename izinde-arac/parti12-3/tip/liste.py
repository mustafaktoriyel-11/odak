SEC=('12-0304','12-0341','12-0350')
G=r'''SINIR (hepsi): 12. sınıf, 2018 programı, mart ortası - nisan başı. Türev kuralı yalnız $f(x)=c$ ve $f(x)=ax^n$ ($n$ rasyonel) ile bunlardan toplam, fark, çarpım, bölüm (ve yalnız izin verilen bölümde zincir kuralı) ile kurulan fonksiyonlar için var. $\sin,\cos,\tan,\ln,\log,e^x,a^x$ TÜREVİ YOK; kapalı ve parametrik fonksiyon, İKİNCİ TÜREV, bükeylik, dönüm noktası, L'Hospital, Rolle/ortalama değer teoremi adı, integral, sonucu $\pm\infty$ olan limit, düşey teğet YOK. Maksimum-minimum PROBLEMİ (en büyük alan, en az maliyet) ve "türevle grafik çizme" YOK (sonraki haftalar). 9-11. sınıf bilgisi (parabol, polinom, doğrunun eğimi ve denklemi, parçalı fonksiyon) serbest.
Şekil cevabı ELE VERMEZ; çizim kökteki kuralla ve verilen değerlerle birebir uyuşur (kodla denetle). Okunacak her nokta ızgara kesişiminde olsun, eksende sayısı yazsın. En çok 2 soru aynı bağlamda olsun.
Parçalı fonksiyonu tek formülde YAZMA (\begin{cases} yasak): "$x<2$ için $f(x)=x+1$, $x\ge2$ için $f(x)=3x-a$" biçiminde sözle yaz. Kuralsız $f$, $g$ kullanıyorsan kökte "türevlenebilir $f$ ve $g$ fonksiyonları" de. Her soruya başlıktaki `kazanim` alanını koy.
"koor" içinde üçüncü derece eğri "egri":[{"f":"x**3-3*x"}] ile, parabol "parabol" ile çizilir. Parçalı TEK fonksiyonda "tekrenk":true.
'''
HA=r'''HEPSİ en az iki konuyu birleştirir. `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (asıl dahil, en az 2). İkinci bilgi, birincisi olmadan kullanılamasın; yapay yan yana koyma değil. Aynı kurgu ikinci kez kullanılmasın. '''
L={
'A':(['12.5.2','12.5.1','harman'],r'''# Tip listesi A: 12. sınıf, 56 soru (40 türev, 16 genel tekrar). "z" sütunundaki her sayı bir soru demektir. En az 26 soruda şekil olsun (çoğu "koor": "cizgi", "parabol", "egri", boş nokta "acik", dolu nokta "nokta"; 3-5'i "tablo").
'''+G+r'''Bu dosyada ZİNCİR KURALI, artan-azalan ve ekstremum YOK (sonraki haftalar): $(2x+1)^5$, $\sqrt{3x+1}$, $f(2x)$ türevi sorma; $(2x+1)^2$ ancak açılarak ya da çarpım kuralıyla.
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
'''+HA+r'''Asıl konular: 12.1.1 (1), 12.1.2 (2), 12.1.3 (1), 12.2.1 (2), 12.3.1 (2), 12.3.2 (1), 12.4.1 (1). `kazanim` KOYMA. En az 3'ünde `konular` içinde 12.5.1 de olsun (ör. süreklilikten çıkan logaritmalı denklem); 12.5.2 ve türev YOK. Dönüşüm/ters dönüşüm ($\sin a+\sin b$) formülleri, dizinin limiti, sonsuz toplam YOK. 12.4.1'de doğrunun DOĞRUYA göre simetriği YOK. Trigonometrik denklemde aralık kökte açıkça yazılır.
- H1 | z 1,1 | İki konu birer kısa adım.
- H2 | z 2,2,2,2,2,2 | İki konu.
- H3 | z 3,3 | Zincirleme.
'''),
'B':(['12.5.2'],r'''# Tip listesi B: 12. sınıf, 56 soru (24 zincir kuralı, 14 artan-azalan, 18 ekstremum). "z" sütunundaki her sayı bir soru demektir. En az 30 soruda şekil ya da tablo olsun ("koor" ile $f$ ya da $f'$ grafiği; işaret tablosu ve değer tablosu için "tablo").
'''+G+r'''## 12.5.2 Zincir kuralı — `kazanim`: "12.5.2.4" (24 soru)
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
''')}

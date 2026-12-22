G='''SINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi (üslü-köklü sayı, özdeşlik, aralık, doğrusal ve mutlak değer fonksiyonu) kullanılır. YOK: diskriminant, kök formülü, kökler toplamı/çarpımı, $-\\dfrac{b}{2a}$ formülü, $ax^2+bx+c$'yi çarpanlara ayırma, polinom, bileşke fonksiyon, ters fonksiyon, limit, türev, logaritma, olasılık, "mod" yazımı, analitik uzaklık formülü, "asimptot" sözcüğü.
Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler ve grafikler kuralla birebir uyuşsun. Cevap yalnız şekilde kare sayarak bulunmasın. Grafikte okunacak noktalar tam sayı koordinatlı olsun ve `nokta` ile işaretlensin.
- Her yanlış şıkkın sayısını hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı düşünme istesin; yalnız sayı değiştirme. İki soru aynı fonksiyona ya da aynı sayılara dayanmasın. "ZATEN VAR" listesindeki soru kalıplarını sayı değiştirerek YAZMA.
- Verilen geometrik ölçüler mümkün olsun (üçgen eşitsizliği, alan sınırı).
- Kök tek başına belirsiz kalmasın: tanım kümesi, değer kümesi, uçların dahil olup olmadığı açık yazılsın. Tanım kümesi verilmezse "en geniş tanım kümesinde" de.
- Çalışma dosyaların yalnız sana verilen klasörde dursun; başka yazarın klasörüne dokunma.
'''
L={
'A':(['10.4.1','10.4.2','10.1.1','10.1.2','10.1.3','10.1.4','10.2.1','10.3.1','10.3.2','10.3.3'],'# Tip listesi A: 10. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 26 soruda şekil olsun (10.4\'te "koor", harmanda "geo", "tablo", "sutun" ya da "koor").\n'+G+r"""Karekök ve rasyonel fonksiyon bu dosyada YOK (öğrenci o gün henüz görmemiş olacak).
## 10.4.1 Fonksiyon olma şartları ve nitel özellikler (16 soru)
Var: her elemanın tek görüntüsü (dikey doğru), tanım-görüntü kümesi, işaret, artan-azalan, en büyük-en küçük değer, sıfır, bire birlik (yatay doğru), örtenlik (değer kümesi verilerek), tek-çift fonksiyon (grafik ve $f(-x)$). Fonksiyonlar doğrusal, mutlak değer, sabit, parçalı doğrusal ya da çizimi verilen grafik.
Hatalar: yatay/dikey testi karıştırma; görüntü kümesini değer kümesi sanma; $f(0)=0$ ise tek sanma; artan aralığı $y$ değerleriyle yazma; dahil olmayan uç; işaret ile artan-azalanı karıştırma.
- F1 | z 1,1,1,1,1 | Tek özellik ama ZATEN VAR'dan farklı: işaret tablosu, grafikten en büyük değer ve nerede alındığı, bire bir olmayan grafiği seçme, $f(x)=3$'ün çözüm sayısı, tanım kümesi.
- F2 | z 2,2,2,2 | İki özelliğin ilişkisi: bire bir olması için tanım kümesini daraltma; sonlu kümede örten/bire bir sayma (en çok kaç eleman); artan fonksiyonda $f(a)<f(b)$'den $a$'nın aralığı; $f(x)\cdot x$ işareti.
- F3 | z 2,2,2,2 | Gerçek durum: taksi/otopark ücreti (parçalı), sıcaklık grafiği, iki tarifenin karşılaştırılması, yakıt; grafikten nitel özellik diliyle yorum.
- F4 | z 3,3,3 | Çok koşullu çıkarım: tek/çift + artanlık; parçalı fonksiyonun bire bir ya da örten olması için parametre; yanlış iddiaya karşıt örnek seçme.
## 10.4.2 Karesel fonksiyonlar (18 soru)
Var: $g(x)=a(x-r)^2+k$: tepe, simetri ekseni, yön ve açıklık, görüntü kümesi, artan-azalan, sıfırlar ($(x-r)^2=$ sayı), işaret, aralıkta en büyük/küçük, dönüşüm; kolay tam kareye tamamlama.
Hatalar: $(x-3)^2$'yi sola kaydırma; $a<0$'da en büyük/küçüğü karıştırma; aralıkta tepeyi unutma; $|a|$ büyüyünce açıldığını sanma; tam kareye tamamlarken eklediğini çıkarmama; önce yansıtıp sonra öteleme sırasını karıştırma.
- K1 | z 1,1,1,1,1 | Tek özellik: artan/azalan aralık, çift olma koşulu, öteleme sözle verilmiş, en küçük değer, sıfır sayısı (tepenin yeri ve yöne göre).
- K2 | z 2,2,2,2,2 | Art arda dönüşüm (öteleme + $x$ eksenine göre yansıma + dikey genişleme) ve sonucun kuralı; iki parabolün karşılaştırılması; grafikten $a$, $r$, $k$ işaretleri; aynı yüksekteki iki noktadan simetri ekseni.
- K3 | z 2,2,2,2 | Model: köprü kemeri, su fıskiyesi, satış geliri, alan; tepe biçimi verilir ya da kolay tam kareyle bulunur.
- K4 | z 3,3,3,3 | Parametreli aralık/görüntü; parabolle yatay doğrunun kestiği kirişin uzunluğundan $a$; eksenler ve parabol arasına yerleşen dikdörtgen/üçgen; iki koşulla kural.
## HARMAN (1. dönem genel tekrar): 22 soru | z 1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3 |
Her soru 1. dönemde işlenmiş EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H1" ... "H22"; `konu` asıl konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (en az 2).
Asıl konu olarak kaç soru: 10.1.1 trigonometrik oran, özdeşlik (3); 10.1.2 açıortay, kenarortay, ağırlık merkezi, orta dikme, yükseklik (3); 10.1.3 alan, $\frac12ab\sin C$, alan oranı (3); 10.1.4 sinüs/kosinüs teoremi, $30,45,60,120,135,150$ dereceler (3); 10.2.1 iki yönlü tablo, koşullu göreli sıklık (2; "olasılık" deme, yüzdeler tam sayı); 10.3.1 asal çarpan, bölen sayısı (3); 10.3.2 EBOB-EKOK (3); 10.3.3 bölünebilme, 2,3,4,5,6,8,9,10 ile kalan (2). Yardımcı olarak 10.4.1 ve 10.4.2 de kullanılsın (en az 8 soruda; ör. kenarı $x$'e bağlı üçgenin alanını karesel fonksiyonla en büyük yapma, bölen sayısı fonksiyonu, kosinüs teoreminde $x$'e göre en kısa kenar).
YOK: Heron, $\frac{abc}{4R}$, $u\cdot r$, $2R$, kenarortay/açıortay uzunluğu formülü, Öklid, bölenlerin toplamı formülü, faktöriyel, 7 ve 11 ile bölünebilme, büyük kuvvetin kalanı, sekant, iki kat açı.
"""),
'B':(['10.4.3','10.4.4'],'# Tip listesi B: 10. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 28 soruda "koor" (ya da "tablo") şekli olsun.\n'+G+r"""Grafik çizimi: "koor" içinde "egri". Karekök: {"f":"2*(x-1)**0.5+1","x1":1,"x2":10}, başlangıç noktası `nokta` ile. Rasyonel: iki kol AYRI eğri: {"f":"2/(x-1)+3","x1":-6,"x2":0.95} ve {"f":"2/(x-1)+3","x1":1.05,"x2":8}; "tekrenk":true; yaklaştığı doğrular `kesik` ile (kuralı soruyorsan ve bu doğrular cevabı ele veriyorsa düşün: ele vermesi çözümün parçasıysa olur, bütünü olmasın). Karşılaştırmalı sorularda eğrilerin adını grafiğe nokta etiketiyle değil, kökte işaretli noktalarla ayırt ettir.
Dönüşüm yalnız $g(x)=a\cdot f(x\pm r)\pm k$ biçiminde: $\sqrt{r-x}$, $\sqrt{ax+b}$ ($a\ne1$), $\dfrac{1}{x^2}$ ve $\dfrac{ax+b}{cx+d}$ YOK. Köklü/rasyonel eşitsizlik çözme YOK (işaret grafikten ya da artanlıktan okunur). Denklem yalnız $a\sqrt{x-r}+k=c$ ve $\dfrac{a}{x-r}+k=c$ (tek adımda çözülen) biçiminde.
## 10.4.3 Karekök fonksiyonlar (28 soru)
Var: $f(x)=\sqrt x$ ve $g(x)=a\sqrt{x-r}+k$: en geniş tanım kümesi $[r,\infty)$, görüntü kümesi ($a>0$ ise $[k,\infty)$, $a<0$ ise $(-\infty,k]$), başlangıç noktası $(r,k)$, artan-azalan, en büyük/küçük değer, sıfır, işaret, bire birlik, örtenlik (değer kümesiyle), tek ya da çift OLMAMASI ve nedeni, dönüşüm.
Hatalar: $\sqrt{x-3}$'ü sola kaydırma; tanım kümesini $k$ ile yazma; $a<0$'da görüntü kümesini çevirmeme; $\sqrt{x}$'in $\pm$ değer aldığını sanma; $\sqrt{a+b}=\sqrt a+\sqrt b$; her karekök denklemini çözümlü sanma ($\sqrt{x}=-2$); $\sqrt x$'in hep $x$'ten küçük olduğunu sanma ($0<x<1$).
- C1 | z 1,1,1,1,1 | Tek özellik: tanım kümesi, görüntü kümesi, başlangıç noktası, öteleme, en küçük değer.
- C2 | z 1,1,1,1 | Grafikten okuma/eşleme: hangi kural, hangi özellik doğru, tek-çift olamama nedeni, tablo-değer.
- C3 | z 2,2,2,2,2 | Kural bulma: başlangıç noktası + bir nokta; art arda dönüşüm; $x$ eksenine göre yansıma sonrası kural; $a,r,k$ işaretleri.
- C4 | z 2,2,2,2,2 | Nitel özelliklerin ilişkisi: kapalı aralıkta görüntü; işaretin değiştiği yer; bire bir ve örten olacak değer kümesi; $\sqrt x$ ile $x$'i karşılaştırma; iki karekök fonksiyonunun tanım kümelerinin ortak kısmı; çözümsüz denklem.
- C5 | z 2,2,2,2 | Model: yükseklikten düşme süresi, görüş uzaklığı, sarkacın salınım süresi, fren izinden hız, bitki boyu (formül kökte verilir; sayılar tam kare çıkar); "yükseklik 4 katına çıkınca süre kaç katına çıkar".
- C6 | z 3,3,3,3,3 | Çok adımlı: grafikle eksenlerin/yatay doğrunun oluşturduğu üçgen ya da dikdörtgen alanı; iki koşulla $a$ ve $k$; görüntü kümesinden parametre; tam sayı değer alan $x$'leri sayma; iddia değerlendirme.
## 10.4.4 Rasyonel fonksiyonlar (28 soru)
Var: $f(x)=\dfrac1x$ ve $g(x)=\dfrac{a}{x-r}+k$: tanım kümesi $\mathbb{R}-\{r\}$, görüntü kümesi $\mathbb{R}-\{k\}$, grafiğin yaklaştığı ama kesmediği doğrular $x=r$, $y=k$ (böyle söyle), her iki aralıkta AYRI AYRI azalan ($a>0$) ya da artan ($a<0$), işaret, sıfır, bire birlik, $\dfrac ax$'in tek fonksiyon olması, örtenlik (değer kümesiyle), en büyük/küçük değerinin olmaması, ters orantılı model.
Hatalar: "bütün tanım kümesinde azalan" sanma ($-1<1$ ama $f(-1)<f(1)$); tanım kümesinden $-r$'yi çıkarma; $r$ ile $k$'yı karıştırma; sıfır için paydayı $0$ yapma; $a<0$'da kolların yerini karıştırma; $x$ büyüyünce değerin $0$ OLDUĞUNU sanma; ters orantıda farkın sabit kaldığını sanma.
- R1 | z 1,1,1,1,1 | Tek özellik: tanım/görüntü kümesi, öteleme, tek fonksiyon, sıfır.
- R2 | z 1,1,1,1 | Grafikten okuma/eşleme: kolların bulunduğu bölgeler, hangi kural, işaret, değer tablosu.
- R3 | z 2,2,2,2,2 | Kural bulma: yaklaşılan doğrular + bir nokta; art arda dönüşüm; yansıma; $a,r,k$ işaretleri; iki rasyonel fonksiyonun karşılaştırılması.
- R4 | z 2,2,2,2,2 | Nitel özelliklerin ilişkisi: kapalı aralıkta en büyük/küçük değer; iki aralıkta azalanlık iddiasının hatası; bire bir ve örten olacak kümeler; işaretin değiştiği yerler; görüntü kümesinde olmayan değer; sıfırı olmayan fonksiyon.
- R5 | z 2,2,2,2 | Ters orantılı model: sabit yolda hız-süre, sabit alanlı dikdörtgen, kişi başı masraf + sabit ücret ($\dfrac ax+k$), gaz basıncı-hacim (formül kökte); grafikten ya da kuraldan yorum.
- R6 | z 3,3,3,3,3 | Çok adımlı: $y=\dfrac ax$ üzerindeki noktadan eksenlere inen dikmelerle oluşan dikdörtgenin/üçgenin sabit alanı; tam sayı koordinatlı noktaları sayma; tek fonksiyonla simetrik noktalar; eksenlerle kesişimden parametre; iddia değerlendirme. En çok bir tanesi $\sqrt x$ ile $\dfrac1x$'i birlikte kullanabilir.
""")}

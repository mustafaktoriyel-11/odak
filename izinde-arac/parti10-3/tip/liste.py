SEC=('10-0363','10-0357','8-0134')
G=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler ve grafikler kuralla birebir uyuşsun. Grafikte okunacak noktalar tam sayı koordinatlı olsun, `nokta` ile işaretlensin. Uzunluk ölçüsünü şekle değil KÖKE yaz ($|AB|=10$ cm); etiketin hangi parçaya ait olduğu belli olmuyor.
- Her yanlış şıkkın değerini hata cümlesinden yeniden hesapla; hata cümlesi tam o değeri versin. Hiçbir yanlış şık başka yoldan doğru olmasın.
- Aynı tipteki sorular farklı düşünme istesin; iki soru aynı fonksiyona, aynı sayılara ya da aynı numaraya dayanmasın. "ZATEN VAR" listesindeki kalıpları sayı değiştirerek YAZMA.
- Verilen ölçüler mümkün olsun (üçgen eşitsizliği, alan sınırı).
- Kök tek başına belirsiz kalmasın: tanım kümesi, değer kümesi, uçların dahil olup olmadığı yazılsın. Tanım kümesi verilmezse "en geniş tanım kümesinde" de.
- Kökler birbirinin aynı cümlesiyle başlamasın; süs olsun diye şekil koyma, şekil soruda KULLANILSIN.
- Rasyonel/karekök çizimi "koor" içinde "egri": {"f":"2*(x-1)**0.5+1","x1":1,"x2":10}; rasyonelde iki kol AYRI eğri ({"f":"2/(x-1)+3","x1":-6,"x2":0.95} ve {"f":"2/(x-1)+3","x1":1.05,"x2":8}) + "tekrenk":true; yaklaştığı doğrular `kesik`. Fonksiyon adını kökte işaretli noktalarla ayırt ettir, eğrinin rengiyle değil.
- Çalışma dosyaların yalnız sana verilen klasörde dursun; başka yazarın klasörüne dokunma.
'''
YOK=r'''diskriminant, kök formülü, kökler toplamı/çarpımı, $-\dfrac{b}{2a}$ formülü, $ax^2+bx+c$'yi çarpanlara ayırma (iki kare farkı ve tam kare serbest), polinom, bileşke fonksiyon ve $f(f^{-1}(x))$, limit, türev, logaritma, olasılık, "mod" yazımı, analitik uzaklık formülü, "asimptot" sözcüğü ("yaklaştığı ama kesmediği doğru" de)'''
D=r'''Dönüşüm yalnız $g(x)=a\cdot f(x\pm r)\pm k$ biçiminde: $\sqrt{r-x}$, $\sqrt{ax+b}$ ($a\ne1$), $\dfrac1{x^2}$, $\dfrac{ax+b}{cx+d}$ YOK.
'''
L={
'A':(['10.4.1','10.4.2','10.4.3','10.4.4','10.1.1','10.1.2','10.1.3','10.1.4','10.2.1','10.3.1','10.3.2','10.3.3'],'# Tip listesi A: 10. sınıf, 52 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 26 soruda şekil ya da tablo olsun.\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi (üslü-köklü sayı, özdeşlik, aralık, doğrusal ve mutlak değer fonksiyonu) kullanılır. YOK: ters fonksiyon, köklü ya da rasyonel eşitsizlik çözme, '+YOK+'.\n'+D+G+r"""Bu konuların ilk turu yazıldı (ZATEN VAR); burada İKİNCİ TUR var: aynı kazanım, yeni kurgu.
## 10.4.1 Fonksiyon olma şartları ve nitel özellikler (6 soru)
Hatalar: yatay/dikey testi karıştırma; görüntü kümesini değer kümesi sanma; $f(0)=0$ ise tek sanma; dahil olmayan uç; işaret ile artan-azalanı karıştırma.
- F1 | z 1,1 | Tek özellik: bir bağıntının (liste, tablo ya da kural) neden fonksiyon OLMADIĞI; tek/çift fonksiyonun grafiğinin eksik yarısından bir değer.
- F2 | z 2,2 | İki özelliğin ilişkisi: örten olması için değer kümesinde bulunması gereken/fazla olan eleman; parçalı fonksiyonda fonksiyon olma koşulu (ortak uçta iki değer).
- F3 | z 2 | Gerçek durum grafiği (su deposu, asansör, nabız): ortalama değil nitel özellik diliyle yorum.
- F4 | z 3 | Çift fonksiyon + belirli aralıkta azalanlık bilgisinden eşitsizlik ya da değer karşılaştırma.
## 10.4.2 Karesel fonksiyonlar (8 soru)
Var: $a(x-r)^2+k$: tepe, simetri, görüntü, artan-azalan, sıfır, işaret, aralıkta en büyük/küçük, dönüşüm, kolay tam kareye tamamlama. Hatalar: öteleme yönü; aralıkta tepeyi unutma; $|a|$ büyüyünce açıldığını sanma; tamamlarken eklediğini çıkarmama.
- K1 | z 1,1 | $|a|$ ile açıklık karşılaştırma; işareti hep pozitif olan kural.
- K2 | z 2,2,2 | İki sıfırdan simetri ekseni ve kural; parabolü iki sıfırlı yapacak öteleme miktarı; $f(x)=c$'nin çözüm sayısının $c$'ye göre değişmesi.
- K3 | z 2 | Model (atış, maliyet, tarla) — ZATEN VAR'dakilerden başka durum.
- K4 | z 3,3 | Hareketli aralıkta en küçük değer ($[m,m+2]$ gibi); iki parabolün düşey uzaklığının en azı.
## 10.4.3 Karekök fonksiyonlar (10 soru)
Hatalar: $\sqrt{x-3}$'ü sola kaydırma; tanım kümesini $k$ ile yazma; $a<0$'da görüntüyü çevirmeme; $\sqrt{a+b}=\sqrt a+\sqrt b$; $\sqrt x=-2$'yi çözümlü sanma; eşit $x$ artışında eşit $y$ artışı bekleme.
- C1 | z 1,1,1 | Tek özellik: bire birlik nedeni, $a$'nın işaretine göre en büyük değer, grafiğin bulunduğu bölge(ler).
- C2 | z 2,2,2,2,2 | Artış hızının azalması (eşit $x$ artışlarında $y$ artışlarını karşılaştırma); $\sqrt{x}$ grafiğiyle doğrunun kesişimi grafikten; tanım kümesi daraltılınca görüntü; $a\sqrt{x}$ ile $\sqrt{x}$ karşılaştırma; model (formül kökte: kare bahçenin kenarı-alanı, dalga hızı).
- C3 | z 3,3 | Karekök grafiği üzerindeki noktalarla üçgen/dikdörtgen alanı; iki karekök fonksiyonun farkının en büyük/sabit olduğu yer ya da iki koşullu parametre.
## 10.4.4 Rasyonel fonksiyonlar (10 soru)
Hatalar: "bütün tanım kümesinde azalan" sanma; $r$ ile $k$'yı karıştırma; sıfır için paydayı $0$ yapma; $a<0$'da kolların yerini karıştırma; ters orantıda farkın sabit kaldığını sanma.
- R1 | z 1,1,1 | Tek özellik: hangi değeri hiç almaz, hangi aralıkta artan, grafiğin geçmediği nokta/bölge.
- R2 | z 2,2,2,2,2 | $|a|$ büyüyünce grafiğin eksenlerden uzaklaşması; tablo ile ters orantılı/orantısız ayrımı ($\frac ax+k$); öteleme sonrası bir noktanın yeni yeri; iki kolda $f(p)$, $f(q)$ sıralaması; ters orantılı model (iş-işçi, dişli, ışık) yeni durum.
- R3 | z 3,3 | Yaklaşılan doğruların kesişimine göre simetrik noktalar; $y=\frac ax$ ile köşesi grafikte olan şeklin alanı/çevresi ya da tam sayı koşulu.
## HARMAN: 18 soru | z 1,1,1,1,1,2,2,2,2,2,2,2,2,2,3,3,3,3 |
Her soru işlenmiş EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H1" ... "H18"; `konu` asıl konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (en az 2).
Asıl konu sayısı: 10.1.1 trigonometrik oran, özdeşlik (2); 10.1.2 açıortay, kenarortay, ağırlık merkezi, orta dikme, yükseklik (2); 10.1.3 alan, $\frac12ab\sin C$, alan oranı (2); 10.1.4 sinüs/kosinüs teoremi (2); 10.2.1 iki yönlü tablo, koşullu göreli sıklık (1; "olasılık" deme); 10.3.1 asal çarpan, bölen sayısı (2); 10.3.2 EBOB-EKOK (2); 10.3.3 2,3,4,5,6,8,9,10 ile bölünebilme/kalan (2); 10.4.3 (2); 10.4.4 (1). En az 9 soruda 10.4.x fonksiyonlarından biri asıl ya da yardımcı olsun (ör. alanı $x$ cinsinden karekök/karesel yazma, $\frac{a}{x}$'in tam sayı değerleri ile bölen sayısı).
YOK: Heron, $\frac{abc}{4R}$, $u\cdot r$, $2R$, kenarortay/açıortay uzunluğu formülü, Öklid, bölenlerin toplamı formülü, faktöriyel, 7 ve 11 ile bölünebilme, büyük kuvvetin kalanı, sekant, iki kat açı.
"""),
'B':(['10.4.5','10.4.6','10.4.2'],'# Tip listesi B: 10. sınıf, 60 soru. "z" sütunundaki her sayı bir soru demektir. En az 30 soruda "koor" ya da "tablo" olsun.\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi ve 10.4.1-10.4.4 (doğrusal, karesel, karekök, rasyonel fonksiyon; nitel özellikler; öteleme-yansıma) kullanılır. YOK: '+YOK+'.\n'+D+G+r"""## 10.4.5 Ters fonksiyonlar (44 soru)
Var: ters fonksiyon $x$ ile $y$'nin yer değiştirmesidir; $f^{-1}$, $f$'nin tersini gösterir; ters ilişkinin fonksiyon olması için bire bir ve örten olma; tanım ve görüntü kümesinin yer değiştirmesi; grafiklerin $y=x$ doğrusuna göre simetrisi; artanın tersi artan, azalanın tersi azalan; doğrusal, karesel (tanım kümesi daraltılarak, tam kareyle), karekök ve $\dfrac{a}{x-r}+k$ fonksiyonlarının tersi. Tersi alınacak fonksiyonda tanım ve değer kümesi YAZILSIN.
Hatalar: $f^{-1}(x)$'i $\dfrac1{f(x)}$ sanma; işlemleri ters sırada geri almama ($2x+3$'ün tersini $\frac x2-3$ yazma); $f^{-1}(b)$ için $f(b)$ hesaplama; daraltılmış karede yanlış kök dalını ($\pm$) seçme; karekökün tersinde tanım kümesini unutma; $r$ ile $k$'yı yer değiştirmeme; $y$ eksenine göre yansıtma; bire bir olmayanın tersini fonksiyon sanma.
- T1 | z 1,1,1,1,1,1 | Tek adım: $f(a)=b$'den $f^{-1}(b)$; tablodan; doğrusal fonksiyonun tersinin kuralı; bir noktanın $y=x$'e göre karşılığı; $f^{-1}(c)$'yi kuralı bulmadan hesaplama; hangi tablonun tersi fonksiyondur.
- T2 | z 1,1,1,1 | Grafikten: $f$ grafiğinden $f^{-1}$ değeri; tersin tanım/görüntü kümesi; tersi fonksiyon OLMAYAN grafik; verilen noktadan tersin grafiğinin geçtiği nokta.
- T3 | z 1,1,1,1 | Karekök, rasyonel, daraltılmış $x^2$ ve $\dfrac1x$ için en yalın ters kural ya da özellik ($\dfrac ax$'in tersi kendisidir).
- T4 | z 2,2,2,2,2 | Doğrusal: tersinin iki değeri verilince kural; tersi kendisi olan doğrusal fonksiyon ($-x+b$); $f$ ile $f^{-1}$ grafiklerinin kesişimi; parametre; tersinin eğimi.
- T5 | z 2,2,2,2,2 | Karesel: tersi olması için en geniş tanım kümesi (en küçük $m$); sağ ve sol dalda ters kural; tam kareye tamamlayıp ters; tersin tanım kümesi; $f^{-1}$ değeri.
- T6 | z 2,2,2,2 | Karekök: tersin kuralı + tanım kümesi birlikte; $a<0$ durumu; grafikten; tersin en küçük değeri.
- T7 | z 2,2,2,2 | Rasyonel: tersin kuralı; tersin yaklaştığı doğrular; $r=k$ ise tersi kendisi; grafikten.
- T8 | z 2,2,2,2 | Model: bağlamda $f^{-1}(80)$'in ANLAMI ve değeri (derece dönüşümü, taksi, dolum süresi, yükseklik-süre); ters fonksiyonun birimi; tersin kuralı.
- T9 | z 3,3,3,3,3,3,3,3 | Çok adımlı: $f$ ve $f^{-1}$ grafikleri ile $y=x$ arasında oluşan şeklin alanı; $f(x)=f^{-1}(x)$ çözümü ($y=x$ üzerinden, artan $f$); iki koşullu parametre; parçalı doğrusal fonksiyonun tersi; daraltılmış karesel ile karekök çifti; nitel özellik iddialarını değerlendirme; tam sayı koşulu; azalan $f$'nin tersiyle eşitsizlik.
## 10.4.6 Fonksiyonlarla denklem ve eşitsizlik problemleri (16 soru)
Var: problemi fonksiyona çevirme; $f(x)=c$, $f(x)=g(x)$, $f(x)<g(x)$ çözümünü grafikten ve cebirle bulma; ikinci derece denklemde KOLAY tam kareye tamamlama; $(x-p)(x-q)<0$ biçiminde verilen çarpımda işaret tablosu; bulunan değerin bağlama uygun olup olmadığı. Denklem ve eşitsizlik cebirde en çok ikinci derece; köklü denklemde kare alınca gelen yabancı kök denetlenir; rasyonel eşitsizlik yalnız $x>0$ gibi paydanın işareti belli bölgede.
Hatalar: eşitsizliği negatifle çarpınca yön çevirmeme; $(x-3)^2<16$'da yalnız $x<7$; kökler arası/dışı karıştırma; paydayla işaretine bakmadan çarpma; yabancı kökü kabul etme; bağlama uymayan kökü bırakma; uç değeri dahil etme.
- P1 | z 1,1,1,1 | Tek adım: grafikten $f(x)\ge g(x)$ çözüm kümesi; tam kare denklemi; işaret tablosundan çözüm; karekök denklemi.
- P2 | z 2,2,2,2 | Karesel model: alan/yükseklik/kâr için "en az ... olması" koşulu; iki kuralın kesişimi; tam kareyle eşitsizlik; tam sayı çözüm sayısı.
- P3 | z 2,2,2,2 | Karekök ve rasyonel model: iki tarifenin/işin karşılaştırılması; pozitif bölgede rasyonel eşitsizlik; karekök fonksiyonla eşitsizlik ve tanım kümesi; yabancı kök.
- P4 | z 3,3,3,3 | Çok adımlı: iki koşulu birlikte sağlayan aralık; parametreli çözüm kümesi; grafikler arası düşey uzaklık koşulu; bağlama uymayan çözümü eleyen problem.
""")}

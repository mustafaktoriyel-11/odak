G=r'''SINIR (hepsi): 12. sınıf 1. dönem (2018 programı). Bu dosyada adı geçen bilgi ile 9-11. sınıf bilgisi kullanılır (2018 programı: fonksiyonlar, parabol, birim çember, radyan, $\sin,\cos,\tan$ ve grafikleri, sinüs ve kosinüs teoremi, doğrunun analitiği, iki nokta arası uzaklık, nokta-doğru uzaklığı, çember, sayma, olasılık). Limit, türev, integral, sonsuz geometrik seri toplamı, çemberin denklemi, matris, vektör, karmaşık sayı YOK.
En çok 2 soruda aynı bağlam (bakteri, faiz, dönme dolap...) olsun. Cevabı bilinen özel sayılara (ör. hep 2, 4, 8) yığma.
'''
HA=r'''Her biri EN AZ İKİ konuyu tek kısa soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konu, ayrıca `konular`: kullanılan bütün konu kimlikleri listesi (metin listesi). '''
L={
'A':(['12.1.1','12.1.2','12.1.3','12.2.1'],r'''# Tip listesi A: 12. sınıf, 63 soru. "z" sütunundaki her sayı bir soru demektir. En az 14 soruda şekil olsun ("koor" + "egri" ile üstel/logaritma grafiği en az 9; "tablo"; dizide "geo" ya da "koor" nokta).
'''+G+r'''Bankada düz işlem soruları TÜKENDİ: "$f(x)=3^x$ ise $f(2)$ kaç", "$\log_2 32$ kaç", "$a_3$ ve $a_7$ verildi $a_{20}$ kaç", "$\log2=a$, $\log3=b$ cinsinden yaz", "$4^x-6\cdot2^x+8=0$" türü sorular YAZMA. Kolay sorular da bir kavramı yoklasın.
Grafikte eğrinin geçtiği noktalar çizilenle aynı olsun; cevap olan değeri şekle yazma.
## 12.1.1 Üstel fonksiyon
Var: $f(x)=a^x$ ($a>0$, $a\ne1$); tanım kümesi, görüntü kümesi, bire bir ve örtenlik, artan/azalanlık, tabana göre grafiğin değişimi, öteleme ve yansıma, yatay asimptot (sözle "yaklaştığı yatay doğru" da denebilir), üslü ifade özellikleri.
Hatalar: $a^{x+y}=a^x+a^y$; $0<a<1$'i artan sanma; $2^{-x}$'i negatif sanma; görüntü kümesine asimptot değerini katma; $2\cdot3^x=6^x$; sağa öteleme ile sola ötelemeyi karıştırma.
- A1 | z 1,1,1,1 | Grafikten taban/kural; hangi özellik yanlış; görüntü kümesi; $f(x+y)=f(x)f(y)$ türü kavram.
- A2 | z 2,2,2,2,2 | Aynı düzlemde iki-üç üstel grafiğin tabanlarını sıralama; ötelenmiş/yansıtılmış grafiğin denklemi; grafik altında kalan köşelerle oluşan dikdörtgen ya da yamuk alanı; parametreyle artan/azalan ve asimptot birlikte; bire birlikten denklem.
- A3 | z 3,3 | İki koşuldan kuralı bulma; $a^x$ ile parabol/doğrunun kesişim sayısını grafikle inceleme.
## 12.1.2 Logaritma fonksiyonu
Var: üstelin tersi olması ve $y=x$'e göre simetri, tanım kümesi, artan/azalanlık, grafik; $\log$ (10 tabanı) ve $\ln$ (e tabanı); çarpım, bölüm, kuvvet, taban değiştirme özellikleri; bir sayının kaç basamaklı olduğu; değerin hangi ardışık tam sayılar arasında olduğu. $\ln$ bankada HİÇ YOK: en az 4 soruda kullan.
Hatalar: $\log(a+b)=\log a+\log b$; $\dfrac{\log a}{\log b}=\log a-\log b$; $(\log a)^2=2\log a$; tanım kümesinde taban koşulunu unutma; $0<a<1$ tabanında sıralamayı çevirmeme; $\ln e^2=2e$.
- A4 | z 1,1,1,1,1 | Tek özellik/kavram; hatalı adımı bulma; ters fonksiyonla nokta eşleme; $\ln$.
- A5 | z 2,2,2,2,2,2,2 | Grafikten taban ve öteleme; $f$ ile $f^{-1}$ grafikleri üzerinde uzunluk/alan; basamak sayısı; logaritmalı toplamın sadeleşmesi (teleskopik); değer aralığı; $\ln$ ile ifade; tanım kümesi (iki koşul).
- A6 | z 3,3,3 | Birkaç özelliği zincirleme; iki logaritmik ifadeden sayı bulma; parametreli tanım kümesi.
## 12.1.3 Üstel ve logaritmik denklem, eşitsizlik, modelleme
Var: denklem ve eşitsizliklerin çözüm kümesi (tanım koşulu denetlenerek); modelleme: nüfus, yarı ömür, fosil yaşı, Richter, pH, desibel, tasarruf. Formül gerekiyorsa kökte ver; logaritma değerleri ($\log2\approx0{,}3$ gibi) kökte verilsin.
Hatalar: tanım dışı kökü atmama; $0<$ taban $<1$ iken eşitsizliği çevirmeme; $\log$ farkını oran yerine fark olarak yorumlama (2 desibel artış = 2 kat); $x\cdot\log$'lu denklemde kök kaybetme; yarı ömürde doğrusal azalma sanma.
- A7 | z 1,1,1,1 | Çözüm kümesini kavramla belirleme; grafikten eşitsizlik okuma; model yorumlama.
- A8 | z 2,2,2,2,2,2,2,2 | En az 4 modelleme (Richter, desibel, pH, yarı ömür, soğuma; hepsi ayrı bağlam ve ayrı istek: kaç katı, ne zaman, hangi oran); üstelin iki farklı tabanla denklemi; değişken değiştirme (bankadakinden farklı yapı); $x^{\log x}$ türü; logaritmik eşitsizlik (iki koşul).
- A9 | z 3,3,3 | Parametreye göre kök sayısı; iki modelin karşılaştırılması; denklem sistemi.
## 12.2.1 Diziler
Var: dizi = tanım kümesi pozitif tam sayılar olan fonksiyon; sonlu dizi, sabit dizi, eşit diziler; genel terim ve indirgeme bağıntısı; aritmetik ve geometrik dizi özellikleri, ilk $n$ terim toplamı; toplam sembolü yalnız GÖSTERİM olarak (özellikleri yok); Fibonacci; gerçek yaşam problemleri.
YOK: sonsuz toplam, dizinin limiti, artan/azalan/sınırlı dizi terimleri (2018 programında yok), toplam sembolü özellikleri.
Hatalar: $n$ yerine $0$ ya da kesir alma; $a_n=a_1+nd$; $r^n$ ile $r^{n-1}$; $S_n$'yi terim sanma; $S_n-S_{n-1}$'i $n=1$'de denetlememe; iki sayı arasına $k$ terim konunca $k$ fark sayma.
- A10 | z 1,1,1,1,1 | Dizi olma koşulu; sabit/eşit dizi; grafiğin ayrık noktalar olması; aritmetik mi geometrik mi; tek özellik.
- A11 | z 2,2,2,2,2,2,2,2,2 | Şekil örüntüsünden genel terim; indirgeme bağıntısıyla yinelenen (periyotlu) dizi; aritmetik-geometrik birlikte; $S_n$ ile terim ilişkisi; toplamın en büyük olduğu $n$ (pozitif terimleri sayarak); salon koltukları, taksit, sarkaç, zıplayan top (sonlu sayıda) problemleri; Fibonacci özelliği.
- A12 | z 3,3,3 | İki dizinin ortak terimleri; terimleri gruplara ayırma; koşuldan ilk terim ve farkın sayısı.
## HARMAN (1. dönem genel tekrar): 5 soru
'''+HA+r'''Yalnız 12.1.1, 12.1.2, 12.1.3, 12.2.1. İkililer farklı olsun: 12.1.2+12.2.1 (terimlerin logaritması), 12.1.1+12.2.1, 12.1.3+12.2.1, 12.1.1+12.1.2 (ters grafik) gibi.
- H1 | z 1 | Kısa iki adım.
- H2 | z 2,2,2 | İki konu.
- H3 | z 3 | Zincirleme.
'''),
'B':(['12.3.1','12.3.2','12.4.1'],r'''# Tip listesi B: 12. sınıf, 63 soru. "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil olsun ("geo" üçgen/dörtgen/birim çember; "koor"; "koor"+"egri" ile $\sin$/$\cos$ grafiği).
'''+G+r'''Şekiller verilen ölçülerle orantılı olsun, dik denilen dik, eşit denilen eşit çıksın; verilen ölçüler MÜMKÜN olsun. Kökte verilen değeri şekilde yineleme; şekil cevabı göstermesin (dönüşüm sorusunda görüntü noktasını ÇİZME).
Bankada düz formül soruları TÜKENDİ: "$\sin75^\circ$ kaç", "$\sin x=\frac35$ ise $\sin2x$ kaç", "$\tan a$, $\tan b$ verildi $\tan(a+b)$ kaç", "$2\cos x-1=0$ köklerinin toplamı", "$A(3,-2)$'nin $x$ eksenine göre yansıması" türü YAZMA.
## 12.3.1 Toplam-fark ve iki kat açı formülleri
Var: $\sin(a\pm b)$, $\cos(a\pm b)$, $\tan(a\pm b)$, $\sin2a$, $\cos2a$ (üç biçimi), $\tan2a$. YOK: dönüşüm ve ters dönüşüm formülleri (çözümde de kullanma), yarım açı ve üç kat açı adıyla formül ($\cos2a$'dan türetilebilir).
Hatalar: $\sin(a+b)=\sin a+\sin b$; $\cos(a+b)$'de işaret; $\sin2a=2\sin a$; $\cos2a=2\cos a-1$ (kareyi unutma); bölge işaretini unutma; $\tan$ formülünde paydayı unutma.
- B1 | z 1,1,1,1,1,1,1 | Formülü tanıma; hatalı adımı bulma; verilen ifadenin hangi tek açının değeri olduğunu görme; özdeşlik seçme.
- B2 | z 2,2,2,2,2,2,2,2,2,2,2 | Kare/dikdörtgen/dik üçgen şeklinde iki açının farkı ya da toplamı (en az 5 şekil, birbirinden farklı); açıortayda iki kat açı; ifadeyi sadeleştirme; bölgesi verilen açılar; ikizkenar üçgende tepe açısı; iki doğru arasındaki açı (eğimlerle); kirişler/çemberde merkez açı (11. sınıf bilgisi).
- B3 | z 3,3,3,3 | İki denklemi karesini alıp toplama; $\tan$'ları bir ikinci derece denklemin kökleri olan açılar; en büyük görüş açısı YOK (türev ister); üçgende açı koşulu; alan + iki kat açı.
## 12.3.2 Trigonometrik denklemler
Var: $\sin x=a$, $\cos x=a$, $\tan x=a$; $a\sin f(x)+b\cos g(x)=c$; çarpanlara ayırma, iki kat açı ve toplam formülüyle indirgeme; verilen aralıktaki kökler; çözüm kümesinin genel yazımı ($k\in\mathbb{Z}$); kat sayılara göre çözümün varlığı; gerçek yaşam (dalga, sıcaklık, gündüz süresi, salıncak, ses).
Hatalar: ikinci kökü unutma; $\sin$ ve $\cos$'un simetri eksenini karıştırma ($\pi-x$ / $2\pi-x$); $\sin x$'e bölerek kök kaybetme; aralığı $2x$ için genişletmeme; periyodu $2\pi$ sanma ($\tan$, $\sin2x$); kare alınca gelen yabancı kökü atmama; $|a|>1$'de kök arama.
- B4 | z 1,1,1,1,1,1,1 | Çözümün varlığı; genel çözüm yazımı; birim çember/grafik üzerinden kök; hatalı çözümde kaybolan kök.
- B5 | z 2,2,2,2,2,2,2,2,2,2,2 | Grafik kesişimi (egri + yatay doğru); $\tan$'lı denklem; çarpanlara ayırma; $2x$, $\dfrac{x}{2}$ içeren aralık; gerçek yaşam modeli (en az 3, dönme dolap ve liman YOK); üçgen açısı koşulu ile denklem; iki yöntemin karşılaştırılması.
- B6 | z 3,3,3,3 | Parametreye göre kök sayısı; $a\sin x+b\cos x=c$ (tek açıya indirgeme); bir aralıktaki köklerin toplamı simetriyle; iki koşulu sağlayan açı.
## 12.4.1 Analitik düzlemde dönüşümler (14 soru)
Bu konunun her sorusuna ayrıca `kazanim` alanı koy: "12.4.1.1" (noktanın öteleme, dönme, simetri görüntüsü; doğrunun noktaya göre simetriği) ya da "12.4.1.2" (dönüşümlerin bileşkesi ve problemler, modelleme). En az 6'sı 12.4.1.2.
Var: noktanın noktaya, eksenlere, $y=x$'e, herhangi bir doğruya göre simetriği; doğrunun NOKTAYA göre simetriği; orijin etrafında dönme (açı toplam formülüyle $30^\circ,45^\circ,60^\circ$ dahil: $(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$, 90 ve 180 dışındaysa formülü kökte ver); bileşke, en kısa yol (yansıtma), desen/robot/mimari problemleri.
YOK: doğrunun DOĞRUYA göre simetriği (program açıkça dışlıyor), eğrinin dönmesi, dönme matrisi.
Hatalar: dönme yönünü ters alma; $y=x$ ile $y=-x$ karıştırma; bileşkede sırayı ters çevirme; noktanın doğruya göre simetriğinde yalnız izdüşümü verme; paralel doğrunun eğimini değiştirme; orijin dışı merkezde merkezi çıkarmama.
- B7 | z 1,1,1 | Tek dönüşüm, kavram yoklayan; şekilden dönüşümü tanıma.
- B8 | z 2,2,2,2,2,2,2,2 | Doğruya göre simetri; doğrunun noktaya göre simetriği; bileşkenin tek dönüşüme eşitliği; sıranın önemi; yinelenen dönme (periyot); robot yolu; görüntüyle oluşan üçgen/dörtgen alanı.
- B9 | z 3,3,3 | En kısa yol (iki noktadan doğruya); $60^\circ$ ya da $45^\circ$ dönmeyle eşkenar üçgenin/karenin köşesi; bilinmeyen dönme merkezi.
## HARMAN (1. dönem genel tekrar): 5 soru
'''+HA+r'''12.4.1 KULLANMA (o konu sömestrde açılıyor). İkililer farklı olsun: 12.3.1+12.3.2, 12.1.3+12.3.2 (üstel denklemde trigonometrik üs), 12.2.1+12.3.1 (terimleri trigonometrik dizi), 12.1.2+12.3.1 gibi; 12.1.* ve 12.2.1'den yalnız: üstel ve logaritma özellikleri, denklemleri; aritmetik/geometrik dizi.
- H1 | z 1 | Kısa iki adım.
- H2 | z 2,2,2 | İki konu.
- H3 | z 3 | Zincirleme.
''')}

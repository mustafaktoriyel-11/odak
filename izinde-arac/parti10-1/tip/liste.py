G='SINIR (hepsi): 10. sınıf 1. dönem. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi (üslü-köklü, özdeşlikler, aralık, doğrusal ve mutlak değer fonksiyonu, üçgende açı-kenar) kullanılır. İkinci dereceden denklemin kök formülü, diskriminant, kök-katsayı bağıntısı, polinom, karekök/rasyonel/ters/bileşke fonksiyon, logaritma, permütasyon-olasılık, modüler aritmetik adı, analitik uzaklık formülü YOK.\n'
L={
'A':(['10.1.1','10.1.2','10.1.3','10.1.4','10.2.1','10.2.2'],'# Tip listesi A: 10. sınıf, 63 soru. "z" sütunundaki her sayı bir soru demektir. 10.1\'de en az 18 soruda "geo", 10.2\'de en az 13 soruda "tablo" ya da "sutun" şekli olsun.\n'+G+r"""Şekilli üçgenlerde koordinatı hesapla, çizim verilen ölçülerle orantılı olsun (büyükse ölçekle); açı yazısı köşeye sığmıyorsa değeri kökte ver. Kökte verilen değeri şekilde de yazma. $45$ soruluk geometride aynı sayı üçlüsünü (3-4-5, 5-12-13) en çok 4 kez kullan.
## 10.1.1 Dik üçgende trigonometrik oranlar ve özdeşlikler
Var: dar açıda sin, cos, tan, cot; $30^\circ,45^\circ,60^\circ$; $\sin^2x+\cos^2x=1$, $\tan x\cot x=1$, $\tan x=\frac{\sin x}{\cos x}$; tümler açılar; oranın üçgenin büyüklüğüne bağlı olmaması; açı büyüdükçe oranların değişimi. YOK: sekant, kosekant, toplam-fark, iki kat açı, radyan, birim çemberli soru.
Hatalar: karşı/komşu kenarı karıştırma; $\sin2x=2\sin x$; $\sin^2x$ ile $\sin x^2$; $\tan$'ı ters yazma; oranı kenar uzunluğu sanma.
- A1 | z 1,1,1 | Tek oran ya da tek özdeşlik; şekilden okuma, oranların karşılaştırılması.
- A2 | z 2,2,2,2,2 | Ortak kenarlı iki dik üçgen; özdeşlikle sadeleştirme; gölge, rampa, görüş açısı (tanjant değeri verilir); hatalı adımı bulma.
- A3 | z 3,3 | Çok adımlı düşünme: kare/dikdörtgen içinde açı, iki gözlem noktasından yükseklik, özdeşlikle koşullu değer.
## 10.1.2 Üçgenin yardımcı elemanları
Var: iç ve dış açıortayın karşı kenarı bölme oranı, iç açıortayların kesişimi (iç teğet çember merkezi, kenarlara eşit uzaklık), kenarortay ve ağırlık merkezi (2:1), dik üçgende hipotenüse ait kenarortay, kenar orta dikmeler (çevrel çember merkezi, köşelere eşit uzaklık), yüksekliklerin kesişiminin dar/dik/geniş üçgende yeri, ikizkenar üçgende elemanların çakışması. YOK: kenarortay ve açıortay UZUNLUĞU formülleri, Öklid bağıntıları, Ceva, Menelaus.
Hatalar: 2:1'i ters alma; açıortay oranını ters kurma; kenarortayı açıortay sanma; orta dikmenin köşeden geçtiğini sanma; dış açıortayda $|BD|$ yerine $|BC|$ yazma.
- A4 | z 1,1,1 | Tek özellik, kavram ayırma (hangi nokta kenarlara/köşelere eşit uzaklıkta).
- A5 | z 2,2,2,2,2,2 | Dış açıortay; orta dikme ile çevre; üç yerleşime eşit uzaklıkta nokta; kenarortay + ikizkenar; elemanların yerine göre üçgen türü.
- A6 | z 3,3,3 | İki elemanın birlikte kullanılması; ağırlık merkezi + dik üçgen; ağırlık merkezinden uzunluk zinciri.
## 10.1.3 Üçgenin alanı
Var: taban-yükseklik değişiminin alana etkisi, yüksekliği ortak üçgenlerde alan oranı = taban oranı, tabanı ortak üçgenlerde yükseklik oranı, paralel doğrular arası eş alan, benzer üçgenlerde alan oranı = benzerlik oranının karesi, $\frac12ab\sin C$. YOK: Heron, $u\cdot r$, $\frac{abc}{4R}$.
Hatalar: benzerlik oranını kareye yükseltmeme; yarıyı unutma; alan oranını bütün yerine parçaya yazma.
- A7 | z 1,1 | Tek ilke.
- A8 | z 2,2,2,2 | Kenar ve yükseklikte yüzde değişim; bölünmüş üçgende alan; paralelle eş alan; arsa/yelken bağlamı.
- A9 | z 3,3 | Alan oranlarını zincirleme, iki yönden alan yazma.
## 10.1.4 Sinüs ve kosinüs teoremleri
Var: iki teorem, $30^\circ,45^\circ,60^\circ,120^\circ,135^\circ,150^\circ$ açıları (geniş açının kosinüsü eksi); hangi teoremin uygun olduğu; kosinüs işaretinden açının türü; ispat adımı. YOK: $2R$ / çevrel çember yarıçapı, $15^\circ,75^\circ$ değerleri.
Hatalar: $-2bc\cos A$'da işaret; geniş açıda kosinüsü artı alma; $\cos$ yerine $\sin$; karşı kenarı karıştırma.
- A10 | z 1,1 | Doğrudan tek teorem (kenar ya da oran).
- A11 | z 2,2,2,2,2 | Ortak kenarlı iki üçgen; rota/gemi/göl genişliği; açının dar-geniş olması; ispatta eksik adım.
- A12 | z 3,3 | Aynı açının kosinüsünü iki üçgende yazma; koşullu kenar.
## 10.2.1 İki kategorik değişkenli veriler
Var: iki yönlü tablo, satır/sütun toplamı, koşullu göreli sıklık (koşul hangi grup), kümeli sütun grafiği, ilişki var/yok yorumu, araştırma sorusu ve değişken belirleme, uygun gösterim seçme. "Olasılık" ve "rastgele seçilen" deme. Yüzdeler tam sayı çıksın. Bilimsel/sağlık iddiası uydurma; bağlam okul, spor, kitap, ulaşım, bahçe, yemekhane gibi olsun.
Hatalar: payda olarak genel toplamı alma; satır yerine sütun koşulu; sıklıkları oran sanma; eşit olmayan grupları ham sayıyla kıyaslama.
- A13 | z 1,1,1 | Tablodan koşullu göreli sıklık, toplam, değişken tanıma.
- A14 | z 2,2,2,2,2,2 | Eksik hücreli tablo; grafikten (yüzde) sayıya geçiş; ilişki olmaması için gereken değer; iki grubun karşılaştırılması; uygun araştırma sorusu.
- A15 | z 3,3 | Yüzdeler karışık verilmiş; koşulu ters çevirme; bir grup eklenince ilişkinin değişmesi.
## 10.2.2 Başkalarının yorumlarını tartışma
Var: ilişki-neden farkı, yanlış koşul, örneklem yanlılığı, farklı büyüklükte grup, eksik karşılaştırma grubu, yanıltıcı eksen. Doğru şık veriye dayalı bir gerekçe içersin; şıklar yakın uzunlukta olsun, doğru şık en uzun OLMASIN.
- A16 | z 1,1 | Yorumdaki tek hatayı tanıma.
- A17 | z 2,2,2,2 | Tablo/grafik + iddia: hesapla destekle ya da çürüt; hangi ek bilgi gerekir.
- A18 | z 3,3 | Toplamda ve alt gruplarda ters görünen oran; iki iddiadan hangisinin hangi koşulda doğru olduğu.
## HARMAN (1. dönem genel tekrar): 5 soru
Her biri EN AZ İKİ konuyu tek kısa soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konu, ayrıca `konular`: kullanılan bütün konu kimlikleri listesi. Yalnız 10.1.1-10.1.4. İkililer birbirinden farklı olsun (ör. 10.1.1+10.1.3, 10.1.2+10.1.4, 10.1.2+10.1.3, 10.1.3+10.1.4, 10.1.1+10.1.2).
- H1 | z 1,1 | Kısa iki adım.
- H2 | z 2,2 | İki konu.
- H3 | z 3 | İki ya da üç konu, zincirleme.
"""),
'B':(['10.3.1','10.3.2','10.3.3','10.4.1','10.4.2'],'# Tip listesi B: 10. sınıf, 63 soru. "z" sütunundaki her sayı bir soru demektir. 10.4\'te en az 17 soruda "koor", 10.3\'te en az 4 soruda "tablo", "serit", "kareli" ya da "dogru" şekli olsun.\n'+G+r"""## 10.3.1 Asal çarpanlar ve bölenler
Var: asal çarpanlara ayırma, bölen sayısı (üslerin bir fazlasının çarpımı), negatif bölenler (tam sayı bölenleri = 2 katı), koşullu bölen sayma, tam kare, $\dfrac{n+12}{n}$ tam sayı koşulu, aynı çarpımı veren dikdörtgenler. YOK: bölenlerin toplamı ve çarpımı formülü, faktöriyelde asal çarpan.
Hatalar: üsleri 1 artırmadan çarpma; negatif bölenleri unutma ya da gereksiz katma; 1'i asal sayma; asal bölen ile bölen sayısını karıştırma.
- B1 | z 1,1,1 | Tek kavram.
- B2 | z 2,2,2,2 | Kesrin tam sayı olması; belirli bir sayının katı/tek/çift bölenler; alanı verilen dikdörtgenler; doğru önermeyi seçme.
- B3 | z 3,3 | Bölen sayısından geri gitme, koşullu en küçük/en büyük sayı.
## 10.3.2 EBOB, EKOK
Var: asal çarpanlarla EBOB-EKOK, $a\cdot b=$ EBOB$\cdot$EKOK, aralarında asal, ortak bölen sayısı, gerçek durum. "EBOB", "EKOK" `$` dışında yazılır.
Hatalar: en küçük üs yerine en büyüğü alma; EBOB/EKOK problemini karıştırma; baştaki birlikteliği sayma/saymama; alan yerine kenar; $\text{EBOB}=1$ ise asal sanma.
- B4 | z 1,1,1 | Doğrudan ya da kavram.
- B5 | z 2,2,2,2,2 | Küp/kutu yerleştirme, dişli, tur atan koşucular, kalan eklenmiş paylaştırma, asal çarpanlı gösterimden bilinmeyen üs.
- B6 | z 3,3 | Koşullu ikili bulma; EBOB ile EKOK'un birlikte kullanıldığı durum.
## 10.3.3 Bölünebilme ve kalanlar
Var: 2, 3, 4, 5, 6, 8, 9, 10 ile bölümden kalan (basamaklardan), bunların EKOK'una (12, 15, 18, 20, 30, 36, 45, 60, 72) bölme, $A=Bq+r$ ve $0\le r<B$, toplam ve çarpımın kalanı (kat yazarak), çözümleme ile ispat. YOK: 7 ve 11 ile bölünebilme kuralı, büyük kuvvetin kalanı, faktöriyel, "mod" yazımı.
Hatalar: 4 ve 8 için son iki/üç basamağı karıştırma; 6'ya bölünme için yalnız birini yoklama; kalanı bölenden büyük bırakma; $3$ ve $6$'ya bölünmeden $18$ çıkarma; rakam farklı koşulunu unutma.
- B7 | z 1,1,1,1 | Büyük sayının kalanı, tek koşullu rakam, bölme eşitliği.
- B8 | z 2,2,2,2,2,2 | İki koşullu rakam; kalanların toplamı/çarpımı; ispatta hatalı adım; takvim/sıra/paketleme bağlamı; hangi önerme doğru.
- B9 | z 3,3 | Üç koşul, en büyük/küçük sayı, bölüm ile kalan arasında bağ.
## 10.4.1 Fonksiyon olma şartları ve nitel özellikler
Var: her elemanın tek görüntüsü (dikey doğru testi), tanım-görüntü kümesi, işaret, artan-azalan, en büyük-en küçük değer, sıfır, bire birlik (yatay doğru), örtenlik (değer kümesi verilerek), tek-çift fonksiyon (grafik ve $f(-x)$). Fonksiyonlar doğrusal, mutlak değer, sabit, parçalı doğrusal ya da çizimi verilen grafiktir.
Hatalar: yatay/dikey testi karıştırma; görüntü kümesini değer kümesi sanma; tek fonksiyonu "tek sayı" ile karıştırma; $f(0)=0$ ise tek sanma; artan aralığı $y$ değerleriyle yazma; dahil olmayan uç.
- B10 | z 1,1,1,1 | Grafikten tek özellik; bağıntı/tablo fonksiyon mu.
- B11 | z 2,2,2,2,2,2 | Aynı grafikten iki özellik; değer kümesini değiştirip örten yapma; tek/çift fonksiyondan değer bulma; parçalı tanımda çakışma koşulu; gerçek durum grafiği (su deposu, asansör).
- B12 | z 3,3,3 | Simetriyle grafiğin öteki yarısı; birden çok koşulu sağlayan fonksiyon; tek ve çift fonksiyonun toplamı.
## 10.4.2 Karesel fonksiyonlar
Var: $f(x)=x^2$ ve $g(x)=a(x-r)^2+k$: tepe, simetri ekseni, kolların yönü ve açıklığı, görüntü kümesi, artan-azalan, sıfırlar ($(x-r)^2=$ sayı ile), işaret (grafikten), en büyük/küçük değer, aralıkta görüntü, dönüşüm; kolay tam kareye tamamlama ($x^2+4x=(x+2)^2-4$). YOK: diskriminant, kök formülü, $-\dfrac{b}{2a}$ formülü, $ax^2+bx+c$'yi çarpanlara ayırma, kökler toplamı/çarpımı, karesel eşitsizlik çözme kuralı.
Hatalar: $(x-3)^2$'yi sola kaydırma; $a<0$'da en büyük/küçüğü karıştırma; aralıkta tepeyi unutup yalnız uçlara bakma; $|a|$ büyüyünce açıldığını sanma; tam kareye tamamlarken eklediğini çıkarmama.
- B13 | z 1,1,1,1 | Tepe, yön, görüntü kümesi, öteleme.
- B14 | z 2,2,2,2,2,2,2 | Grafikten kural; tepe + bir nokta; kapalı aralıkta görüntü; sıfırlar arası uzaklık; tam kareye tamamlama; top atışı/kemer/gelir modeli; bire bir olduğu en geniş aralık.
- B15 | z 3,3,3 | Simetriyle değer; parabol ile yatay doğru ya da kare/dikdörtgen; parametreli tepe koşulu.
## HARMAN (1. dönem genel tekrar): 5 soru
Her biri EN AZ İKİ konuyu tek kısa soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konu, ayrıca `konular`: kullanılan bütün konu kimlikleri listesi. Yalnız 10.3.1, 10.3.2, 10.3.3, 10.4.1 (10.4.2 KULLANILMAZ); en az biri 10.4.1 ile sayılar konusunu birleştirsin (ör. $f(n)$: $n$'nin $4$ ile bölümünden kalan), ikililer farklı olsun.
- H1 | z 1 | Kısa iki adım.
- H2 | z 2,2,2 | İki konu.
- H3 | z 3 | İki ya da üç konu, zincirleme.
""")}

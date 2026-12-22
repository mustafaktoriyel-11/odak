L={
'A':(['8.1.1','8.2.1','8.3.1','8.4.1','8.5.1','8.6.1','8.7.1','8.8.1','8.9.1','8.11.1'],r"""# Tip listesi A: 8. sınıf, 56 soru: üçgende kenar-açı ve üçgen çizimi (18), eski konuların yeni turu (18), öteleme (16), harman (4). "z" sütunundaki her sayı bir soru demektir. En az 36'sında şekil/tablo/grafik olsun.
Her soruya `kazanim` alanı ekle (satırda yazan kod). Sorular mayısta sorulacak; önceki turların soruları ZATEN VAR'da: aynı sayıya dayanan soru yazma, yeni bağlam ve yeni soru yapısı bul.
## 8.9.1 Üçgende kenar-açı ilişkisi ve üçgen çizimi (18 soru, en az 13'ü şekilli)
SINIR: Pisagor, eşlik-benzerlik, trigonometri, özel üçgen ($30$-$60$-$90$) kuralları, ağırlık merkezi, açıortay oranı YOK. İç açı toplamı, dış açı, ikizkenar/eşkenar özellikleri, üçgen eşitsizliği kullanılabilir. Kural: bir üçgende büyük açı karşısında uzun kenar, küçük açı karşısında kısa kenar vardır; bu kural yalnız AYNI üçgenin içinde geçerlidir. KKK, KAK, AKA kısaltmaları ve "eşlik kuralı" sözü YAZILMAZ.
Üçgen çizimi için yeterli: üç kenar; iki kenar ve ARALARINDAKİ açı; bir kenar ve iki açı. Yalnız üç açı yetmez (sonsuz sayıda üçgen). İki kenar ve aralarında OLMAYAN açı durumunu "tek üçgen çizilir/çizilmez" diye sorma; şık olarak da koyma. Üç kenar üçgen eşitsizliğini, iki açı da $180^\circ$'den küçük toplamı sağlamalı.
Şekilde açılar "geo" `aci` ile. Kenar-açı sorularında şekil "ölçekli değildir" diye kaçma: köşeleri gerçek açılara göre hesapla.
Hatalar: açının karşısındaki değil yanındaki kenarı alma; iki ayrı üçgenin kenarlarını doğrudan karşılaştırma; üçüncü açıyı hesaplamadan sıralama; dış açıyı iç açı sanma; üç açının üçgeni belirlediğini sanma; aradaki açı koşulunu atlama; sıralamayı ters yazma.
- V1 | 8.3.1.3 | z 1,1,2 | Açılar (biri hesaplanarak ya da dış açıyla) verilir, kenarlar sıralanır; ya da kenarlar verilir, açılar sıralanır.
- V2 | 8.3.1.3 | z 2,2,3 | Ortak kenarlı iki üçgen: şekildeki en uzun / en kısa doğru parçası.
- V3 | 8.3.1.3 | z 2,2 | Bilinmeyenli açı ($x$, $x+20^\circ$ gibi): hangi kenarın en uzun olduğu ya da kenar sırasından açının alabileceği en büyük/en küçük tam sayı değer.
- V4 | 8.3.1.3 | z 2,3 | Kenar-açı ilişkisi + üçgen eşitsizliği: açı bilgisiyle daralan kenarın tam sayı değerleri.
- V5 | 8.3.1.4 | z 1,1,2 | Verilen elemanlarla tek üçgen çizilebilir mi; hangi ek bilgi yeter (tabloyla da olur).
- V6 | 8.3.1.4 | z 1,2 | Cetvel, pergel, iletkiyle çizim adımlarını sıralama; eksik/yanlış adımı bulma.
- V7 | 8.3.1.4 | z 2,2,3 | Çizim taslağından (şekilden) çıkan bilgi: pergel açıklığı hangi kenar, çizilen üçgenin türü ya da kalan açısı; hangi verilerle üçgen HİÇ çizilemez.
## Eski konuların yeni turu (18 soru)
SINIR: 8.4.1'de en çok 3 veri grubu, ortanca/tepe değer/açıklık YOK. 8.5.1'de tek olay, tek çekiliş, "veya" YOK. 8.6.1'de katsayılar tam sayı; gruplandırma, $x^2+5x+6$ türü ve küp özdeşlikleri YOK. 8.7.1'de iki bilinmeyenli denklem sistemi cebirle çözdürülmez, dik/paralel doğruların eğim kuralı YOK. 8.8.1'de eşitsizlik en çok iki işlemli, bilinmeyen iki yanda olmaz, çözüm kümesi gösterimi YOK. "konu" alanı satırdaki kimliktir. Bunlar LGS öncesi tekrar sorularıdır: yeni nesil, kısa bağlamlı, okuduğunu yorumlatan sorular olsun.
- R1 | 8.1.1.2 | z 1,3 | konu 8.1.1: EBOB / EKOK, alışılmadık bağlam.
- R2 | 8.1.2.2 | z 1,2 | konu 8.2.1: üslü ifadeler; tablo ya da şekil üzerinde.
- R3 | 8.1.3.5 | z 2,2 | konu 8.3.1: kareköklü ifadeler, geometrik şekil ya da sayı doğrusu üzerinde.
- R4 | 8.4.1.2 | z 1,2 | konu 8.4.1: grafik dönüştürme / yorum (grafikli).
- R5 | 8.5.1.5 | z 1,2 | konu 8.5.1: olasılık, eklenen/çıkarılan nesneyle değişen olasılık.
- R6 | 8.2.1.3 | z 2,3 | konu 8.6.1: özdeşlik modeli, alan parçalama ("alan" ya da "geo").
- R7 | 8.2.2.6 | z 1,2 | konu 8.7.1: doğru grafiği ya da eğim, yeni yapı.
- R8 | 8.2.3.3 | z 2,2 | konu 8.8.1: eşitsizlik problemi, yeni bağlam.
- R9 | 8.3.1.1 | z 2,2 | konu 8.9.1: kenarortay/açıortay/yükseklik, yeni yapı (şekilli).
## 8.11.1 Öteleme (16 soru, en az 14'ü şekilli: "kareli" ya da "koor")
`kazanim` "8.3.2.1". SINIR: her soruda YALNIZ BİR öteleme hareketi (sağa/sola ile yukarı/aşağı birlikte tek öteleme olarak verilebilir: "3 birim sağa ve 2 birim yukarı ötelenir"). Yansıma, simetri, dönme, art arda iki ayrı öteleme, vektör, $T(x,y)$ gösterimi YOK. Kural: bütün noktalar aynı yönde ve aynı uzunlukta hareket eder; şekil ile görüntüsü eştir, kenarları karşılıklı paraleldir, konumu değişir.
Şıklar metindir (dört şekil sorulamaz): görüntü seçeneklerini tek kareli zeminde K, L, M, N diye harfle göster ya da koordinat/birim sor. Görüntü noktası kökte $A'$ yazılır. "koor"da noktalar tam sayı koordinatlı.
Hatalar: sağ-sol işaretini ters alma; $x$ ile $y$'yi karıştırma; ötelemeyi görüntüden geriye doğru yapmama; iki şeklin arasındaki boşluğu sayma (karşılıklı köşeler yerine yakın kenarlar); bir köşeyi öteleyip öbürlerini yerinde bırakma; başlangıç karesini de sayma; ötelemenin boyutu değiştirdiğini sanma.
- T1 | z 1,1,1,2 | Noktanın görüntüsü; görüntüden asıl nokta (geriye).
- T2 | z 1,1,2 | Şekil ile görüntüsünden ötelemenin yönü ve birimi (kareli zemin).
- T3 | z 1,2,2 | Doğru parçası / çokgen ötelenince köşe koordinatları; bir köşenin görüntüsünden öbürününki.
- T4 | z 1,2 | Harfle gösterilen şekillerden hangisi görüntü olabilir / OLAMAZ; değişen ve değişmeyen özellikler.
- T5 | z 2,2 | Günlük bağlam: satranç/park planı/karo deseni/ekran simgesi, tek öteleme.
- T6 | z 3,3 | Şekil ile görüntüsünün örttüğü ortak alan ya da birlikte kapladıkları alan (kare sayarak); görüntünün belli bölgede kalması için en çok kaç birim.
## HARMAN (4 soru): ötelemeyi önceki konuyla gerçekten birleştir (biri olmadan çözülemesin)
`konu` "8.11.1", `kazanim` "8.3.2.1" ve ayrıca `konular`: ["8.11.1", ikinci konu]. SINIR aynen geçerli.
- H1 | konular 8.11.1 + 8.9.1 | z 2,3 | Pisagor ile: nokta ile görüntüsü arasındaki uzaklık ya da ötelenen dik üçgenin kenarı (koordinat düzleminde dik üçgen kurarak; uzaklık formülü adı YOK).
- H2 | konular 8.11.1 + 8.7.1 | z 2 | Görüntü noktasının verilen doğru üzerinde olması ya da ötelenen doğru parçasının eğimi.
- H3 | konular 8.11.1 + 8.8.1 | z 2 | Görüntünün belli bölgede olması için birim sayısını eşitsizlikle bulma.
"""),
'B':(['8.10.1','8.9.1'],r"""# Tip listesi B: 8. sınıf, 56 soru: Pisagor (22), Pisagor harmanı (6), eşlik ve benzerlik (22), benzerlik harmanı (6). "z" sütunundaki her sayı bir soru demektir. En az 40'ında şekil olsun ("geo", "kareli", "koor", "tablo").
"konu" başlıktaki kimliktir. Her soruya `kazanim` alanı ekle (satırda yazan kod).
## 8.9.1 Pisagor bağıntısı (22 soru, en az 16'sı şekilli), `kazanim` "8.3.1.5"
SINIR: $30$-$60$-$90$ ve $45$-$45$-$90$ kuralları, Öklid, benzerlik, trigonometri, üç boyutta (cisim köşegeni) uzaklık YOK; "iki nokta arası uzaklık formülü" adı ve formülü YOK (koordinat düzleminde dik üçgen kurulur). $a^2+b^2=c^2$'ye denklem kurarak $x^2$ terimleri birbirini götüren durum yalnız z 3'te. $3$-$4$-$5$ ve katları en çok 5 soruda; $5$-$12$-$13$, $8$-$15$-$17$, $7$-$24$-$25$ ve köklü sonuçlar ($\sqrt{41}$, $2\sqrt{13}$ gibi) da kullanılsın. Aynı kenar üçlüsü en çok 4 soruda. Dik açı şekilde `dik` ile, uzunluklar kökte adıyla.
Hatalar: hipotenüsü yanlış kenar sanma; kareleri toplamak yerine kenarları toplama; karekök almayı unutma; dik kenar ararken çıkarmak yerine toplama; yarım tabanı almayı unutma (ikizkenar); kök dışına yanlış çıkarma; koordinatta uzunluk yerine koordinatı alma.
- P1 | z 1,1,1,2 | Hipotenüs ya da dik kenar bulma (köklü sonuç dahil).
- P2 | z 1,1,2 | Kenarları verilen üçgen dik üçgen midir; hangi üçlü dik üçgen oluşturur; hangi açı $90^\circ$'dir.
- P3 | z 1,2,2 | Koordinat düzleminde / kareli zeminde iki nokta arası uzaklık, dik üçgen kurarak.
- P4 | z 2,2,2,2 | Günlük hayat: birbirinden FARKLI bağlamlar (merdiven, direk teli, ekran, park yolu, iki gemi/bisiklet, çadır, uçurtma...); aynı bağlam yalnız bir soruda.
- P5 | z 2,2,2 | İkizkenar/eşkenar üçgenin yüksekliği ve alanı, dikdörtgen/kare köşegeni, dik yamuk.
- P6 | z 2,3,3 | Art arda iki dik üçgen (ortak kenar), çok parçalı şekil.
- P7 | z 3,3 | Katlama, kayan merdiven, sudaki kamış türünden OLMAYAN özgün çok adımlı durum ya da kenarlara çizilen karelerin alanları.
## HARMAN Pisagor (6 soru): biri olmadan çözülemesin
`konu` "8.9.1", `kazanim` "8.3.1.5", ayrıca `konular`: ["8.9.1", ikinci konu].
- H4 | konular 8.9.1 + 8.3.1 | z 2,2 | Kenarları köklü sayı olan dik üçgen; çevre/alan.
- H5 | konular 8.9.1 + 8.6.1 | z 3 | Kenarlar cebirsel; özdeşlikle kısa çözüm (iki kare farkı).
- H6 | konular 8.9.1 + 8.7.1 | z 2,3 | Doğrunun eksenleri kestiği noktalarla oluşan dik üçgen; eğim ile rampanın eğik uzunluğu.
- H7 | konular 8.9.1 + 8.5.1 | z 1 | Üçlüler/kartlar arasından dik üçgen oluşturanın gelme olasılığı.
## 8.10.1 Eşlik ve benzerlik (22 soru, en az 17'si şekilli)
SINIR: KKK, KAK, AKA, AA kuralları ADIYLA da mantığıyla da YOK: benzerlik ya söylenir ("$ABC$ ile $DEF$ benzerdir") ya da bütün karşılıklı açılar ve kenar oranları denetlenerek bulunur. Tales, iç içe/paralel kesen üçgenler, alanların oranı, gölge/yükseklik ölçme problemleri, Öklid YOK (programda "benzerlik problemlerine girilmez"). Eş: karşılıklı açılar ve kenarlar eşit; benzer: açılar eşit, kenarlar orantılı. Eş çokgenler benzerdir (oran $1$); benzer çokgenler eş olmayabilir. Eşlik işareti $\cong$, benzerlik $\sim$; köşelerin yazılış sırası karşılıklı elemanları belirler. Benzerlik oranı sorulurken hangi şeklin hangisine oranı olduğu AÇIKÇA yazılsın.
Hatalar: karşılıklı kenarları yanlış eşleştirme (harf sırasını atlama); oranı ters alma; oran yerine fark alma (her kenara aynı sayıyı ekleme); açıların da oranla değiştiğini sanma; yalnız açıların eşitliğini çokgende yeterli sanma (dikdörtgenler); yalnız kenar oranını yeterli sanma (eşkenar dörtgenler); döndürülmüş şekli eş saymama; benzer olanı eş sanma.
- B1 | 8.3.3.1 | z 1,1,1 | Eş çokgenlerde karşılıklı kenar/açı bulma (harf sırasıyla ya da şekilden).
- B2 | 8.3.3.1 | z 1,1,2 | Kareli zeminde harfle gösterilen şekillerden eş / benzer olanlar.
- B3 | 8.3.3.1 | z 1,2,2 | Benzer üçgen/dörtgende bilinmeyen kenar ya da açı; şekillerden biri döndürülmüş.
- B4 | 8.3.3.1 | z 2,2,2 | Doğru/yanlış ifadeler: hangi çokgenler HER ZAMAN benzerdir (kareler, eşkenar üçgenler, düzgün altıgenler) ya da değildir; verilen iki dikdörtgen/dörtgen neden benzer değil.
- B5 | 8.3.3.2 | z 1,1,2 | Benzerlik oranını belirleme (hangi şeklin hangisine).
- B6 | 8.3.3.2 | z 1,2,2 | Kareli zeminde verilen oranda benzer şekil oluşturma: yeni köşenin yeri, kenar uzunluğu, kaç birim çizilir.
- B7 | 8.3.3.2 | z 2,2,3,3 | Çok adımlı: çevreden kenar bulma, büyütme-küçültme (fotoğraf, plan, etiket), art arda iki büyütmenin oranı, dikdörtgenden eşit genişlikte şerit kesilince/eklenince benzer kalır mı.
## HARMAN benzerlik (6 soru): biri olmadan çözülemesin. SINIR aynen geçerli.
`konu` "8.10.1", `kazanim` "8.3.3.2", ayrıca `konular`: ["8.10.1", ikinci konu].
- H8 | konular 8.10.1 + 8.9.1 | z 2,3 | Benzer dik üçgenler: eksik kenar Pisagor'la, sonra oranla.
- H9 | konular 8.10.1 + 8.3.1 | z 2,2 | Kenarları köklü benzer çokgenler; oranı köklü ya da rasyonel.
- H10 | konular 8.10.1 + 8.1.1 | z 2 | Tam sayı kenarlı benzer dikdörtgenler, EBOB ile en küçük benzer / aralarında asal kenarlar.
- H11 | konular 8.10.1 + 8.8.1 | z 3 | Benzer şeklin çevresi/kenarı bir sınırı aşmasın: oranın en büyük tam sayı değeri.
""")}

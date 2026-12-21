G='SINIR (hepsi): 11. sınıf 1. dönem. Bu dosyada adı geçen bilgi ile 5-10. sınıf bilgisi (dar açı trigonometrisi, $30^\\circ,45^\\circ,60^\\circ,120^\\circ,135^\\circ,150^\\circ$, sinüs ve kosinüs teoremi, $\\frac12ab\\sin C$, benzerlik, açıortay, kenarortay, parabolün tepe noktası) kullanılır. Radyan, trigonometrik fonksiyon grafiği, çember açıları/teğet, kirişler dörtgeni, vektör, analitik uzaklık formülü, koordinatla alan formülü, türev, olasılık YOK.\n'
L={
'A':(['11.1.1','11.1.2','11.2.1','11.2.2','11.2.3','11.2.4','11.2.5'],'# Tip listesi A: 11. sınıf, 56 soru; 1. dönem konularının İKİNCİ turu. "z" sütunundaki her sayı bir soru demektir. En az 32 soruda şekil ("geo", "koor", "tablo") olsun.\n'+G+r"""Bu sorular şubatta sorulacak; ilk iki tur ZATEN VAR'da (218 soru). Aynı numaraya, aynı sayılara ya da aynı kurguya dayanan soru yazma: yeni bağlam ve yeni soru YAPISI bul. Yazmaya başlamadan her tip için ZATEN VAR'ı tara. Düz formül sorusu YAZMA.
Şekillerde koordinatı hesapla, çizim verilen ölçülerle orantılı olsun. Paralel denilen kenar şekilde paralel, dik denilen dik çıksın. Verilen uzunluk, açı ve alan MÜMKÜN olsun (üçgen eşitsizliği, alan $\le\frac12ab$). Kökte verilen değeri şekilde yineleme; şekil cevabı göstermesin. 3-4-5 ve 5-12-13 üçlülerini toplam en çok 5 kez kullan.
## 11.1.1 İki nicel değişkenli veriler (6 soru; en az 4'ünde grafik ya da tablo)
Var: serpme diyagramı, ilişkinin yönü/gücü, aykırı değer, BSO, korelasyon katsayısı $r$'nin YORUMU ($|r|<0{,}30$ zayıf, $0{,}30\le|r|<0{,}70$ orta, $|r|\ge0{,}70$ güçlü). BSO kullanan her soruda kökte kısaca tanımla: $x$ ve $y$ ortalamalarından geçen doğrular grafiği dört bölgeye ayırır; BSO $=\dfrac{n_1+n_3-n_2-n_4}{n}$, $n_1$-$n_4$ sırasıyla I-IV. bölgedeki nokta sayısı. Ortalama doğruları `kesik`; üstünde nokta olmasın, ortalamaları Python'la doğrula. Gösterilen noktalar için yazılan $r$ hesaplanmış gerçek değer olsun.
YOK: eğilim doğrusu (sözü bile geçmesin), regresyon, $r$'nin formülle hesabı, standart sapma.
- C1 | z 1,1 | Grafikten tek kavram (yön, güç, eksen seçimi, bir noktanın bağlamdaki anlamı).
- C2 | z 2,2,2 | BSO'nun değişkenlerin yer değiştirmesi, birinin işaretinin değişmesi ya da ölçek değişimiyle durumu; tablodaki hatalı satır; iki veri kümesini birleştirme (ortalama doğruları aynı verilerek).
- C3 | z 3 | Nokta sayıları bilinmeyenli: BSO ile ek koşuldan en az/en çok nokta sayısı.
## 11.1.2 Başkalarının sonuçlarını tartışma (4 soru, 3'ünde grafik ya da tablo)
Var: ilişki-neden farkı, ortak değişken, genelleme, veri aralığı dışına çıkarım, yanıltıcı eksen. Sağlık iddiası uydurma. Doğru şık en uzun şık OLMASIN.
- C4 | z 1,2,2,3 | Karar, grafikte SAYARAK ya da hesaplayarak verilsin.
## 11.2.1 Dörtgenlerin özellikleri (9 soru)
Var: genel dörtgen, yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, kare, deltoid; açı, kenar, köşegen, alan, simetri. YOK: orta taban adı/formülü, kirişler dörtgeni, orta noktalar dörtgeni, paralelkenar köşegen-kenar kareleri formülü.
- C5 | z 1,1,1 | Tek özellik, yeni bir durumda (ör. köşegenin ayırdığı ikizkenar üçgende açı).
- C6 | z 2,2,2,2 | İki adım; farklı dörtgenler.
- C7 | z 3,3 | Yardımcı doğru ya da alan zinciri.
## 11.2.2 Özel dörtgenler arasındaki ilişkiler (4 soru)
Yamuğun tanımına bağlı soru YAZMA.
- C8 | z 1,2,2,3 | Bir özelliği eklemek/çıkarmak; doğru-yanlış ispat adımı; "yeterli mi, gerekli mi"; koordinat kullanmadan şekille karşı örnek.
## 11.2.3 Çokgenlerin sınıflandırılması (3 soru)
- C9 | z 1,2,3 | İçbükey/dışbükey ölçütü şekil üzerinde; içbükey çokgende açı; parçalayarak dışbükey çokgenlere ayırma. Köşe koordinatı listesi YOK.
## 11.2.4 Dışbükey çokgenlerin özellikleri (5 soru)
- C10 | z 1,2,2,2,3 | Düzgün çokgende köşegenler ve açılar (yedigen, dokuzgen, ongen de kullan), dönme/simetri, iki düzgün çokgenin yan yana gelmesi, köşegen sayısındaki değişim. YOK: çevre açı.
## 11.2.5 Çokgen problemleri (5 soru)
- C11 | z 1,2,2,3,3 | Gerçek yaşam bağlamı (bankadakilerden farklı: afiş, pencere, bayrak, çatı, oyun alanı, kesim planı, karton kutu değil yalnız düzlem); parçalama, oran, değişkenle kurulan alanın en büyük değeri.
## HARMAN (1. dönem genel tekrar): 20 soru
Her biri EN AZ İKİ konuyu tek kısa soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konu, ayrıca `konular`: kullanılan bütün konu kimlikleri listesi (metin listesi, ilki `konu` ile aynı). Yalnız yukarıdaki 7 konu. ZATEN VAR'daki harmanlar (altıgende ABDE, ABCE deltoidi; sekizgende ACEG; beşgenin üstüne/içine kare ya da eşkenar dörtgen; kenar sayısı-iç açılar toplamı verisi; bahçe direkleri) YİNELENMEZ.
- H1 | z 1,1,1,1,1 | Kısa iki adım: 11.2.1+11.2.2, 11.2.4+11.2.1, 11.2.3+11.2.4, 11.2.5+11.2.4, 11.1.1+11.2.1.
- H2 | z 2,2,2,2 | 11.2.4 + 11.2.1: düzgün çokgenin köşegenleriyle oluşan yamuk, dikdörtgen, eşkenar dörtgen, deltoid (onikigen, ongen, sekizgen, altıgen; açı ve alan).
- H3 | z 2,2,2 | 11.2.5 + 11.2.1 ya da 11.2.2: problem içinde dörtgen türünü önce belirleme.
- H4 | z 2,2 | 11.1.1 + 11.2.5 ya da 11.2.4: ölçülerden oluşan veri (ör. çevresi sabit dikdörtgenlerde kenar-kenar, kenar sayısı-dış açı) ve ilişkinin yönü/gücü/biçimi.
- H5 | z 2,2 | 11.2.3 + 11.2.1 ya da 11.2.5: içbükey şekli dörtgenlere ayırma.
- H6 | z 3,3,3,3 | Zincirleme; dördü de ayrı ikili/üçlü.
"""),
'B':(['11.3.1'],r"""# Tip listesi B: 11. sınıf, 56 soru, hepsi `konu` "11.3.1" (Trigonometrik fonksiyonlar ve nitel özellikleri). "z" sütunundaki her sayı bir soru demektir. Her soruya `bolum` alanı ekle: "a", "b", "c" ya da "d" (aşağıdaki başlık harfi). En az 34 soruda şekil olsun: birim çember için "birim", grafikler için "koor"+"egri", gerekirse "tablo".
SINIR (hepsi): 5-10. sınıf bilgisi (dik üçgende sin, cos, tan, cot; $\sin^2x+\cos^2x=1$; özel açılar; doğrusal, karesel, mutlak değer fonksiyonları, artan-azalan, bire bir, örten kavramları) ve bu dosyada yazanlar.
YOK: sekant, kosekant, ters trigonometrik fonksiyon (arcsin), toplam-fark ve iki kat/yarım açı formülleri, dönüşüm formülleri, trigonometrik DENKLEM ÇÖZME (sonraki konu: "$\sin x=\frac12$ ise $x$ nedir / kaç kök var" sorulmaz) ve trigonometrik eşitsizlik, logaritma, türev, limit. İndirgeme formülü adı ve ezberi YOK: $180^\circ-\alpha$, $180^\circ+\alpha$, $-\alpha$, $90^\circ-\alpha$, $360^\circ-\alpha$ yalnız birim çemberde simetriyle. İki farklı trigonometrik fonksiyonun toplamının ($\sin x+\cos x$) en büyük değeri YOK.
`bolum` SIRASI ÖNEMLİ: a'da grafik ve periyot; b'de $k,m,r,s$ dönüşümü; c'de fonksiyonun bütün nitel özelliklerini birden istemek YOK.
"Periyot" en küçük pozitif periyot demektir; ilk kullanıldığı her kökte "periyodu (en küçük pozitif $T$)" ya da "esas periyodu" diye yaz. Radyan ölçüsünde $x$ gerçek sayıdır.
π'li eksende etiketler "π/2", "−π/2" (− işareti) biçiminde; kökte $\dfrac{\pi}{2}$. Eğriyi Python ifadesiyle ver, çizilen eğri kökteki kuralla AYNI olsun; şekil cevabı doğrudan yazmasın (ör. en büyük değer soruluyorsa o değeri eksene yazma).
Hatalar (yanlış şıkları bunlardan kur): dereceyi radyana çevirirken $\dfrac{180}{\pi}$ ile $\dfrac{\pi}{180}$'i karıştırma; negatif açının esas ölçüsünde $360^\circ$ eklemeyi unutma ya da negatif bırakma; $\sin$ ile $\cos$'ün koordinatlarını (ordinat/apsis) yer değiştirme; bölgeye göre işareti unutma; $\tan$'ın periyodunu $2\pi$ sanma; periyotta $m$ ile çarpma ya da yalnız $m$'ye bölüp $2\pi$'yi unutma; $\sin(2x-\frac{\pi}{3})$'te ötelemeyi $\frac{\pi}{3}$ sanma ($\frac{\pi}{6}$); ötelemenin yönünü ters alma; $k<0$'da görüntü kümesini ters yazma; $s$'yi görüntü kümesine eklememe; $\cos$'ü tek, $\sin$'ü çift sanma; bir aralıkta artanlığı bütün tanım kümesine genelleme ($\tan$ için).
## a. Radyan, esas ölçü, birim çember, fonksiyonların tanımı (16 soru)
- T1 | z 1,1 | Derece-radyan dönüşümü ve anlamı (yay uzunluğu = yarıçap × radyan; bağlam: tekerlek, sarkaç, saat ibresi); düz dönüşüm en çok 1.
- T2 | z 1,2,2 | Yönlü açı ve esas ölçü: negatif açı, birden çok tur, radyanla esas ölçü; dönme dolap ya da saat bağlamı.
- T3 | z 1,1,2 | Birim çemberdeki $P(\cos\alpha,\sin\alpha)$: şekilden (tur "birim") koordinat, ordinat/apsis, $\tan$ ve $\cot$'ın $\sin$ ile $\cos$'ün oranı oluşu.
- T4 | z 1,2,2 | Bölgelere göre işaret; bir oran ve bölge verilince ötekiler; $\sin$, $\cos$, $\tan$ değerlerini büyüklükçe sıralama (birim çemberle).
- T5 | z 2,2 | Birim çemberde simetri: $P$'nin eksenlere, orijine göre simetriği; $\sin(\pi-x)$, $\cos(\pi+x)$, $\sin(-x)$, $\cos(\frac{\pi}{2}-x)$.
- T6 | z 2,3,3 | $\tan x$ ve $\cot x$'in tanımsız olduğu değerler; $\sin^2x+\cos^2x=1$ ile sadeleştirme/kanıtta hatalı adım; birim çemberde $x=1$ doğrusundaki noktanın ordinatı $\tan$ (şekil "birim", teget), üçgen alanıyla $\sin x<x<\tan x$ türü karşılaştırma.
## b. Referans fonksiyonların grafikleri ve nitel özellikleri (14 soru)
Fonksiyonlar yalnız $\sin x$, $\cos x$, $\tan x$, $\cot x$ (dönüşümsüz; $|\sin x|$ olabilir).
- T7 | z 1,1,1 | Tanım ve görüntü kümesi, sıfırlar, teklik-çiftlik: biri grafikten.
- T8 | z 1,2,2 | Artan-azalan aralıklar, maksimum-minimum noktaları, işaret tablosu; grafikten okuma.
- T9 | z 2,2,2 | Periyot tanımı $f(x+T)=f(x)$: verilen bir periyodik grafikten değer bulma ($f(50)$ gibi, periyodik ama trigonometrik olmayan basamaklı/doğrusal parça da olabilir), $\sin$ ile $\cos$ grafiğinin birbirine ötelenmesi, $\tan$ ile $\cot$ farkı.
- T10 | z 2,2,3 | Bire birlik ve örtenlik: hangi aralığa kısıtlanırsa bire bir, değer kümesi nasıl seçilirse örten.
- T11 | z 3,3 | Önerme değerlendirme (doğru/yanlış, karşı örnek; niceleyici "her", "en az bir"), birkaç özelliğin birlikte kullanılması.
## c. Dönüşümler $g(x)=k\cdot f(mx\pm r)\pm s$ (14 soru, en az 10'unda grafik)
- T12 | z 1,1,1 | Tek parametrenin etkisi: $k$ (genlik), $s$ (düşey öteleme), $m$ (periyot).
- T13 | z 1,2,2,2 | Grafikten kuralı bulma ya da kuraldan grafiği seçme (şıklar cebirsel; tek grafik çiz); $a$, $b$, $c$ parametrelerini grafikten bulma.
- T14 | z 2,2,2 | Yatay öteleme ($m\ne1$ iken), $x$ ve $y$ eksenine göre yansıma, art arda dönüşümün sırası.
- T15 | z 2,2 | Periyot: $\sin mx$, $\cos mx$ için $\dfrac{2\pi}{|m|}$, $\tan mx$, $\cot mx$ için $\dfrac{\pi}{|m|}$ ($f(x+T)=f(x)$'ten elde edilir); $m$ bilinmeyen.
- T16 | z 3,3 | Birden çok bilinmeyen parametre; aynı grafiğin hem sinüs hem kosinüsle yazılması.
## d. Türetilen fonksiyonların nitel özellikleri ve modelleme (12 soru)
- T17 | z 1,1,1 | Görüntü kümesi, en büyük-en küçük değer, tanım kümesi ($\tan mx$'in tanımsız noktaları).
- T18 | z 2,2,2 | Artan-azalan aralık, simetri/teklik-çiftlik, maksimum noktası; bir aralıktaki en büyük değer.
- T19 | z 2,2,2 | Gerçek yaşam modeli (salınım, gelgit, dönme dolap yüksekliği, gün uzunluğu, ses, yay): modelden genlik, periyot, belirli andaki değer, en yüksek an. Denklem çözmek GEREKMESİN. Üç ayrı bağlam; sayılar gerçekçi.
- T20 | z 3,3,3 | Koşulları sağlayan modeli kurma; iki dönüştürülmüş fonksiyonu karşılaştırma; $a\sin^2x+b$ ya da $\sin x$'e bağlı karesel ifadenin görüntü kümesi (tam kare).
""")}

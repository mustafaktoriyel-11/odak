G='SINIR (hepsi): 11. sınıf 1. dönem. Bu dosyada adı geçen bilgi ile 5-10. sınıf bilgisi (dar açı trigonometrisi, $30^\\circ,45^\\circ,60^\\circ,120^\\circ,135^\\circ,150^\\circ$, sinüs ve kosinüs teoremi, $\\frac12ab\\sin C$, benzerlik, açıortay, kenarortay, EBOB-EKOK, parabolün tepe noktası) kullanılır. Radyan, birim çember, trigonometrik fonksiyon grafiği, çember açıları/teğet, kirişler dörtgeni, vektör, analitik uzaklık formülü, koordinatla alan formülü, türev, olasılık YOK.\n'
HA='Her biri EN AZ İKİ konuyu tek kısa soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konu, ayrıca `konular`: kullanılan bütün konu kimlikleri listesi (metin listesi). '
L={
'A':(['11.1.1','11.1.2','11.2.3','11.2.4'],'# Tip listesi A: 11. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. 11.1\'de en az 15 soruda "koor" (saçılım grafiği: `nokta` listesi, adlar "" ya da tek harf) ya da "tablo", 11.2\'de en az 9 soruda "geo" şekli olsun.\n'+G+r"""## 11.1.1 İki nicel değişkenli verilerle araştırma
Var: iki nicel değişkenli veri gerektiren araştırma sorusu, değişken ve gözlem birimi, veri toplama planı; tablo; serpme diyagramı (saçılım grafiği); doğrusal ilişkinin yönü (pozitif/negatif) ve gücü (zayıf/orta/güçlü), doğrusal olmayan örüntü; aykırı değer; bölgelere göre sayım oranı (BSO); korelasyon katsayısı $r$'nin YORUMU ($-1\le r\le1$, işaret = yön, $|r|$ = güç; $|r|<0{,}30$ zayıf, $0{,}30\le|r|<0{,}70$ orta, $|r|\ge0{,}70$ güçlü). Soruda "zayıf/orta/güçlü" ayrımı gerekiyorsa değerler sınırlardan uzak olsun.
BSO tanımı (kullanan her soruda kökte kısaca ver): $x$ ve $y$ ortalamalarından geçen düşey ve yatay doğrular grafiği dört bölgeye ayırır; BSO $=\dfrac{(\text{I ve III'teki nokta})-(\text{II ve IV'teki nokta})}{\text{toplam nokta}}$ (formülde \text kullanma, sözle ya da $n_1,n_2,n_3,n_4$ ile yaz). Hiçbir nokta ortalama doğrularının ÜSTÜNDE olmasın; ortalamaları noktalardan hesaplayıp çizilenle aynı olduğunu Python'la doğrula. Ortalama doğruları `kesik` ile çizilir.
YOK: eğilim doğrusu, regresyon, en küçük kareler, doğru denklemiyle tahmin, $r$'nin formülle hesabı, standart sapma. "Eğilim doğrusu" sözünü HİÇ kullanma (ZATEN VAR'daki eski sorular program dışıdır, örnek alma).
$r$ verilen her soruda noktalar gösteriliyorsa $r$'yi Python'la hesapla ve yuvarlanmış gerçek değeri yaz.
Hatalar: $|r|$ yerine $r$'nin büyüklüğüne bakma ($-0{,}9$'u $0{,}4$'ten zayıf sanma); I-III ile II-IV bölgelerini karıştırma; farkı almadan oranlama; $r=0$'ı "hiç ilişki yok" sanma; $r=0{,}8$'i yüzde 80 sanma; kategorik değişkeni nicel sanma; birim değişince $r$'nin değişeceğini sanma.
- A1 | z 1,1,1,1,1 | Yön/güç okuma, değişken türü, tek kavram; saçılım grafiği ile $r$ eşleştirme.
- A2 | z 2,2,2,2,2,2,2,2,2 | BSO hesabı (grafikten; tablodan ortalamaları bularak; verilen BSO'dan bölgedeki nokta sayısına dönüş); tablo ile grafiğin uyuşmayan noktası; birim dönüşümünün $r$'ye etkisi; aykırı değer çıkarılınca yön/güç; eğrisel örüntü; veri toplama planındaki kusur; iki grafiğin karşılaştırılması.
- A3 | z 3,3,3,3 | Yeni nokta(lar) eklenince ortalamaların ve BSO'nun değişmesi; birden çok koşuldan nokta dağılımını bulma; eksik veri (ortalama verilmiş) + BSO; aynı BSO, farklı $r$.
## 11.1.2 Başkalarının sonuçlarını tartışma
Var: ilişki-neden farkı, ortak (üçüncü) değişken, örneklemden genelleme, yanlılık, aykırı değere bağlı sonuç, veri aralığı dışına çıkarım, yanıltıcı eksen, veriyle desteklenmeyen iddiayı çürütme/kabul etme. Bilimsel ya da sağlık iddiası uydurma; bağlam okul, spor, kitap, ulaşım, bahçe, kantin gibi olsun. Doğru şık veriye dayalı bir gerekçe içersin; şıklar yakın uzunlukta, doğru şık en uzun OLMASIN. Bankada bu konuda çok sözel soru var: yarısından çoğu grafik/tablo üzerinde SAYARAK ya da hesaplayarak karar verdirsin.
- A4 | z 1,1 | Yorumdaki tek hatayı grafik ya da verilen $r$ ile tanıma.
- A5 | z 2,2,2,2,2 | Grafik/tablo + iddia; hangi iddia veriyle desteklenir; hangi ek bilgi gerekir; seçilmiş noktalarla yapılan yorum.
- A6 | z 3,3 | Alt gruplar ve bütün; iki kişinin iddiasını BSO ya da sayımla karşılaştırma.
## 11.2.3 Çokgenlerin sınıflandırılması
Var: içbükey/dışbükey; ölçütler (iç açı $180^\circ$'den büyük mü, kenar uzantısı çokgeni keser mi, iki noktayı birleştiren parça içeride mi, köşegen dışarıda mı); iç açılar toplamının içbükeyde de $(n-2)\cdot180^\circ$ olması; açılardan sınıflandırma. YOK: koordinatları verilen köşe listesi sorusu (bankada çok var).
Hatalar: geniş açıyı içbükeylik sanma; içbükeyde iç açılar toplamını farklı sanma; eşit kenarlı her çokgeni düzgün/dışbükey sanma; iç açı yerine dışta kalan açıyı alma.
- A7 | z 1,1,1 | Şekilden ya da açılardan ölçüt uygulama.
- A8 | z 2,2,2 | Ok başı/yıldız biçiminde içbükey şekilde açı; kenar uzantıları; hatalı sınıflandırmayı bulma.
- A9 | z 3 | Parametreli açılarla içbükey/dışbükey olma koşulu.
## 11.2.4 Dışbükey çokgenlerin özellikleri
Var: iç açılar toplamı, dış açılar toplamı $360^\circ$, köşegen sayısı, bir köşeden çizilen köşegen ve üçgen sayısı; düzgün çokgende iç/dış açı, köşegenlerle oluşan açılar, eş köşegenler, simetri eksenleri, düzgün altıgen, sekizgen ve onikigenin alanı (üçgenlere ayırarak, $\frac12ab\sin C$). YOK: çevre açı, çevrel çember teoremi. Bankada düz formül soruları tükendi: "köşegen sayısı verildi, kenar sayısı kaç" ve "bir iç açı kaç derece" gibi sorular YAZMA; formül başka bir durumun içinde kullanılsın.
Hatalar: köşegen sayısını 2'ye bölmeme; $n-3$ yerine $n-2$; iç ile dış açıyı karıştırma; tek kenarlıda simetri eksenini köşegen sanma; $n$ artınca dış açılar toplamının arttığını sanma.
- A10 | z 1,1,1,1,1 | Tek özellik, kavram yoklayan.
- A11 | z 2,2,2,2,2,2,2,2 | Kenar sayısı artınca değişim; ortak kenarlı iki düzgün çokgende açı; köşegenlerin oluşturduğu üçgen; kenar uzantılarının kesişme açısı; bir noktanın çevresini boşluksuz kaplama; simetri; düzgün altıgende uzunluk/alan; tokalaşma/kablo bağlamında köşegen.
- A12 | z 3,3,3,3 | Dar/geniş açı sayısında sınır; iki düzgün çokgenin açı ilişkisinden kenar sayıları; düzgün sekizgen/onikigende alan ya da köşegen; eksik/fazla sayılan açı (bankadakinden yapıca farklı).
## HARMAN (1. dönem genel tekrar): 5 soru
"""+HA+r"""Yalnız 11.1.1, 11.2.1, 11.2.2, 11.2.3, 11.2.4 (dörtgenlerde: paralelkenar, yamuk, eşkenar dörtgen, dikdörtgen, kare, deltoidin açı-kenar-köşegen-alan bilgisi). İkililer farklı olsun (ör. 11.2.4+11.2.1: düzgün altıgende oluşan dörtgenin alanı; 11.2.3+11.2.4; 11.2.2+11.2.4; 11.1.1+11.2.4: kenar sayısı ile iç açılar toplamı verisi).
- H1 | z 1 | Kısa iki adım.
- H2 | z 2,2,2 | İki konu.
- H3 | z 3 | Zincirleme.
"""),
'B':(['11.2.1','11.2.2','11.2.5'],'# Tip listesi B: 11. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 32 soruda şekil ("geo"; uygunsa "kareli", "tablo") olsun.\n'+G+r"""Şekillerde koordinatı hesapla, çizim verilen ölçülerle orantılı olsun (büyükse ölçekle). Paralel denilen kenar şekilde de paralel, dik denilen dik çıksın. Verilen uzunluk, açı ve alan MÜMKÜN olsun (üçgen eşitsizliği, alan $\le\frac12ab$). Kökte verilen değeri şekilde yineleme; şekil cevabı göstermesin (cevap olan açıya/uzunluğa yazı koyma). Açı yazısı köşeye sığmıyorsa değeri kökte ver. Aynı sayı üçlüsünü (3-4-5, 5-12-13) en çok 4 kez kullan. Cevabı dörtgenin özel bir konumuna bağlı olmayan sorular yaz.
## 11.2.1 Dörtgenlerin özellikleri (yalnız DIŞBÜKEY dörtgenler)
Var: herhangi dörtgende iç açılar, iki açıortayın oluşturduğu açı, köşegenlerin ayırdığı alanların çarpımı, alan $=\frac12 e f\sin\alpha$, köşegenleri dik dörtgende karşılıklı kenar kareleri toplamı; yamuk (ikizkenar, dik; köşegenlerin birbirini taban oranında bölmesi, yan üçgenlerin eş alanı, dik yamukta köşegenler dikse yükseklik$^2$ = tabanlar çarpımı); paralelkenar (açı, kenar, köşegenlerin ortalaması, köşegenlerin alanı 4 eş parçaya bölmesi, içindeki/kenarındaki noktayla alan); eşkenar dörtgen (köşegenler dik ve açıortay); dikdörtgen; kare; deltoid (simetri ekseni olan köşegen); simetri eksenleri.
YOK: yamukta orta taban adı ve formülü, kirişler dörtgeni, orta noktalar dörtgeni, paralelkenar köşegen-kenar kareleri formülü (gerekirse kosinüs teoremi), dikdörtgenin içindeki noktanın köşelere uzaklık bağıntısı adıyla anılmaz (Pisagor'la çözülür).
Hatalar: paralelkenarda ardışık açıları eş sanma; köşegenleri açıortay sanma; yamuk köşegen oranını ters kurma; alanda $\frac12$'yi unutma; deltoidde iki köşegeni de ortalanmış sanma; yüksekliği yan kenar sanma; benzerlik oranını alana kare almadan taşıma.
Dağılım: genel dörtgen 5, yamuk 8, paralelkenar 6, eşkenar dörtgen 3, dikdörtgen 3, kare 2, deltoid 3.
- B1 | z 1,1,1,1,1,1,1,1,1 | Tek özellik, kavram yoklayan; her tür dörtgenden.
- B2 | z 2,2,2,2,2,2,2,2,2,2,2,2,2,2,2 | İki adım: açıortayla oluşan ikizkenar üçgen, yamukta paralel çizerek üçgene indirme, köşegenle oluşan benzerlik, alan oranları, katlama, deltoidde açı/alan, kenar uzantısıyla benzerlik, kare içinde eşkenar üçgen türü durumlar (bankadakinden ve birbirinden yapıca farklı).
- B3 | z 3,3,3,3,3,3 | Çok adımlı: alan zincirleme, yardımcı doğru çizme, iki özelliğin birlikte kullanılması, genel önermeyi kanıtlamada eksik/hatalı adım.
## 11.2.2 Özel dörtgenler arasındaki ilişkiler
Var: hiyerarşi (kare $\subset$ dikdörtgen, eşkenar dörtgen $\subset$ paralelkenar $\subset$ yamuk; kare ve eşkenar dörtgen $\subset$ deltoid), kenar/açı/köşegen/simetri özelliklerinin hangi dörtgene geçtiği, bir dörtgeni ötekine dönüştüren en az koşul, karşı örnek. Yamuğun tanımına bağlı (paralelkenar yamuk mudur) soru YAZMA; tanım gerektiren yerde tanımı kökte ver.
Hatalar: tersinin de doğru olduğunu sanma; "köşegenleri eş" ise dikdörtgen sanma; yeterli ile gerekli koşulu karıştırma.
- B4 | z 1,1,1,1 | Tek ilişki: "her ... aynı zamanda ...", ortak özellik.
- B5 | z 2,2,2,2 | Özellik tablosu; koşul ekleyerek türü belirleme; karşı örnek seçme; akış şemasını sözle izleme.
- B6 | z 3 | Birkaç koşulu birlikte sağlayan dörtgen; hangi iki koşul yeter.
## 11.2.5 Çokgen problemleri
Var: gerçek yaşam ve bileşik şekil problemleri: zemin döşeme, arsa bölme, çerçeve, katlanan kâğıt, uçurtma, masa, pencere, park yolu; çokgenin alanını/çevresini parçalayarak bulma; değişkenle kurulan alanın en büyük değeri (tam kareye tamamlama ile). Kuru formül sorusu YAZMA (bankada var).
Hatalar: parçaların ortak kenarını çevreye katma; birimi dönüştürmeme; kesilen parçayı bir kez eksik/fazla sayma; alan oranını uzunluk oranı sanma.
- B7 | z 1,1 | Tek fikir, bağlam içinde.
- B8 | z 2,2,2,2,2,2 | İki adımlı problem; farklı çokgenler.
- B9 | z 3,3,3,3 | Strateji gerektiren; koşullu en büyük alan; iki durumun karşılaştırılması.
## HARMAN (1. dönem genel tekrar): 5 soru
"""+HA+r"""Yalnız 11.2.1-11.2.5 (11.2.4: iç/dış açı, köşegen sayısı, düzgün çokgen). İkililer farklı olsun (ör. 11.2.1+11.2.4: düzgün beşgen kenarına çizilen kare/eşkenar dörtgen; 11.2.2+11.2.1; 11.2.4+11.2.5; 11.2.3+11.2.1).
- H1 | z 1 | Kısa iki adım.
- H2 | z 2,2,2 | İki konu.
- H3 | z 3 | Zincirleme.
""")}

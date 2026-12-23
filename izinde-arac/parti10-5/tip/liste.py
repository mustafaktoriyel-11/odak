SEC=('10-0454','9-0513','8-0134')
G=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler ve grafikler kökle birebir uyuşsun. Uzunluk ölçüsünü şekle değil KÖKE yaz ($|AB|=10$ cm).
- Her yanlış şıkkın değerini hata cümlesinden yeniden hesapla; hata cümlesi tam o değeri versin. Hiçbir yanlış şık başka yoldan doğru olmasın.
- Aynı tipteki sorular farklı düşünme istesin; iki soru aynı sayılara, aynı bağlama ya da aynı numaraya dayanmasın. "ZATEN VAR" listesindeki kalıpları sayı değiştirerek YAZMA.
- Verilen ölçüler mümkün olsun (üçgen eşitsizliği, alan sınırı); modelde saçma değer çıkmasın.
- Kök tek başına belirsiz kalmasın: tanım kümesi, uçların dahil olup olmadığı, hangi nokta hangisine yakın yazılsın.
- Kökler birbirinin aynı cümlesiyle başlamasın; süs olsun diye şekil ya da tablo koyma, şekil soruda KULLANILSIN.
- `zorluk` sayı (1-3), `konular` kimlik listesi: ikisini karıştırma.
- Çalışma dosyaların yalnız sana verilen klasörde dursun; başka yazarın klasörüne dokunma.
'''
YOK=r'''diskriminant, kök formülü, kökler toplamı/çarpımı, $-\dfrac{b}{2a}$ formülü, $ax^2+bx+c$'yi çarpanlara ayırma (iki kare farkı ve tam kare serbest), polinom, bileşke fonksiyon, limit, türev, logaritma, olasılık, vektör, "mod" yazımı, "asimptot" sözcüğü'''
D=r'''Fonksiyonlar yalnız $a\cdot f(x\pm r)\pm k$ biçiminde: $\sqrt{r-x}$, $\sqrt{ax+b}$ ($a\ne1$), $\dfrac1{x^2}$, $\dfrac{ax+b}{cx+d}$ YOK.
'''
SAY=r'''Saymada YOK: $P(n,r)$, $C(n,r)$, $\binom{n}{r}$ gösterimi (sözle "kaç farklı seçim/sıralama"; çözümde $\dfrac{7\cdot6\cdot5}{3\cdot2\cdot1}$ gibi yaz); "permütasyon/kombinasyon" sözcüğü; yuvarlak masa; binom açılımı; özdeş nesneleri kişilere dağıtma formülü; küme/Venn; olasılık. Kökte nesnelerin farklı mı özdeş mi, sıranın önemli mi, tekrarın serbest mi olduğu AÇIK olsun. Her cevabı itertools ile de say.
'''
KB=r'''Konu bilgisi: 10.1.1 dik üçgende sin, cos, tan, cot ve özdeşlikler; 10.1.2 açıortay, kenarortay, ağırlık merkezi, orta dikme, yükseklik; 10.1.3 alan, $\frac12ab\sin C$, alan oranı; 10.1.4 sinüs/kosinüs teoremi; 10.2.1 iki yönlü tablo, koşullu göreli sıklık ("olasılık" deme); 10.2.2 başkasının tablo yorumundaki hata; 10.3.1 asal çarpan, bölen sayısı; 10.3.2 EBOB-EKOK; 10.3.3 2,3,4,5,6,8,9,10 ile bölünebilme/kalan; 10.4.1 fonksiyon olma, nitel özellikler; 10.4.2 karesel; 10.4.3 karekök; 10.4.4 rasyonel; 10.4.5 ters fonksiyon; 10.4.6 bu fonksiyonlarla denklem-eşitsizlik problemi; 10.5.1 sayma.
YOK: Heron, $\frac{abc}{4R}$, $u\cdot r$, $2R$, kenarortay/açıortay uzunluğu formülü, Öklid, bölenlerin toplamı formülü, 7 ve 11 ile bölünebilme, büyük kuvvetin kalanı, sekant, iki kat açı.
'''
L={
'A':(['10.6.1','10.5.1'],'# Tip listesi A: 10. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 26 soruda şekil ya da tablo olsun ("koor" çoğunlukta).\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi kullanılır. YOK: '+YOK+'.\n'+D+G+r"""
## 10.6.1 İki nokta arasındaki uzaklık ve doğru parçasını bölen nokta (34 soru, İLK TUR)
Var: $|AB|=\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$ (Pisagor'dan); eksenlere paralel uzunluk; orta nokta; doğru parçasını belli oranda İÇTEN ve DIŞTAN bölen noktanın koordinatları (benzer üçgenle ya da eşit adım mantığıyla); üçgenin ağırlık merkezinin koordinatları; paralelkenarda köşegenlerin ortak orta noktası; harita, konum, kuş uçuşu uzaklık problemleri. Oranlar kökte uzunlukla yazılır: "$C$ noktası $[AB]$ üzerinde ve $\dfrac{|AC|}{|CB|}=\dfrac23$"; dıştan bölmede "$C$, $[AB$ ışını üzerinde ve $B$'nin ötesinde" gibi yeri açıkça söyle.
YOK: eğim, eğim açısı, doğru denklemi yazdırma, doğruların dikliği/paralelliği için eğim çarpımı, noktanın doğruya uzaklığı (hepsi sonraki konu); çember denklemi; determinant/ayakkabı bağı ile alan (alan gerekiyorsa taban-yükseklik ya da çevreleyen dikdörtgen); vektör; üç boyut.
Hatalar: koordinat farkında işareti yanlış alma ($3-(-2)=1$); farkların karesini almadan toplama; kökü almayı unutma; uzaklığı yatay+dikey toplama; orta noktada fark alma ya da ikiye bölmeyi unutma; oranı ters uçtan sayma; $\frac{|AC|}{|CB|}=\frac23$'ü $|AC|=\frac23|AB|$ sanma; dıştan bölmeyi içten gibi çözme; ağırlık merkezinde 2'ye bölme; iki çözümden birini atlama; $x$ ile $y$'yi karıştırma.
- U1 | z 1,1,1,1,1 | Uzaklık, tek adım, beş ayrı kurgu: grafikten okunan iki nokta; başlangıç noktasına uzaklıkları sıralama; eksene paralel parça; farkları verilen iki nokta; hatalı yapılmış uzaklık hesabında yanlış adım.
- U2 | z 1,1,1,1,1 | Orta nokta ve bölme, tek adım: orta noktadan öbür uç; $[AB]$'yi eş parçalara ayıran noktalardan biri; oranı koordinatlardan okuma; ağırlık merkezi; köşegenleri ortalayan dörtgenin eksik köşesi.
- U3 | z 2,2,2 | Uzaklıktan bilinmeyen koordinat: iki çözüm; bölge koşuluyla birinin elenmesi; uzaklığın en çok/en az olması koşulu.
- U4 | z 2,2,2 | Eksen üzerinde iki noktaya eşit uzaklıktaki nokta; üç noktanın oluşturduğu üçgenin türü (kenar uzunluklarıyla); üç noktanın aynı doğru üzerinde olduğunu uzunluklarla anlama.
- U5 | z 2,2,2,2 | Oranla bölme: içten, dıştan, bölen nokta ve bir uçtan öbür uç, bölen noktanın eksen üzerinde olması koşulundan oran.
- U6 | z 2,2,2 | Ağırlık merkezi ile eksik köşe; kenar orta noktalarından köşe; kenarortay uzunluğu (orta nokta + uzaklık).
- U7 | z 2,2,2,2 | Gerçek yaşam: haritada okul başlangıç noktası, bir birim kaç metre; kuş uçuşu ile sokaklardan (yalnız yatay-dikey) gidişin farkı; sabit hızla ilerleyen araç/insansız hava aracının belli andaki konumu (oranla bölme); kapsama alanı (belli uzaklıktan yakın kaç nokta).
- U8 | z 3,3,3,3,3,3,3 | Çok adımlı: ışık/top yansıması ile en kısa yol (yansıma + uzaklık); eşkenar/ikizkenar dik üçgenin üçüncü köşesi; $|PA|+|PB|$'nin en küçük değeri; art arda orta nokta alma örüntüsü; parametreli noktaların en yakın olduğu an (KOLAY tam kare); paralelkenarın dördüncü köşesinin üç ayrı olasılığı; bölen noktalarla parçalanan üçgende alan oranı.
## HARMAN: 8 soru | z 1,2,2,2,2,2,3,3 | `konu` "10.6.1", tip "HU1" ... "HU8"
Ayrıca `konular`: kullanılan bütün konu kimlikleri (ilki "10.6.1", en az 2). İkinci bilgi birincisi olmadan kullanılamasın. Eşlenecekler: 10.1.1 (koordinatlardan bir dar açının sin/cos/tan'ı), 10.1.2 (kenarortay-ağırlık merkezi ya da orta dikme), 10.1.3 (alan oranı), 10.1.4 (kosinüs teoremiyle açı), 10.4.2 (parabol üzerindeki iki nokta), 10.4.3 (uzaklığın karekök fonksiyonu olması ya da $y=\sqrt{x}$ üzerindeki nokta), 10.4.5 ($f$ ile $f^{-1}$ üzerindeki simetrik noktaların uzaklığı), 10.5.1 (ızgara noktalarından verilen uzaklıkta olanları sayma). Her biri bir kez.
## 10.5.1 Sayma stratejileri (14 soru, İKİNCİ TUR: ZATEN VAR'dakilerden yeni kurgu)
"""+SAY+r"""Var: toplayarak/çarparak sayma, faktöriyel, sıralama ve seçme sayısı, özdeş nesnelerin sıralanması, Pascal üçgeni, tümleyen, güvercin yuvası, 0-1 dizileri, eşleştirme.
Hatalar: toplama yerine çarpma; seçmede sırayı da sayma; sıfırın başa gelmesi; bir durumu iki kez sayma; özdeşleri farklı sayma; tümleyeni çıkarmama; güvercin yuvasında $+1$'i unutma.
- V1 | z 1,1,1,1 | Tek adım, dört ayrı kurgu: ağaç/tablo ile listeleme, bayrak-sinyal, tekrarlı kod, seçme-sıralama ayrımı.
- V2 | z 2,2,2,2,2,2,2 | İki grubun dönüşümlü dizilmesi; iki kişinin YAN YANA OLMAMASI; çokgende köşegen sayısından kenar sayısı; özdeş harflerde ünlülerin birlikte olması; iki yönlü seçim (iki takım kurma, takımlar adlı); zarlarla (sayma olarak) koşullu sonuç sayısı; güvercin yuvasının kalanlarla kullanımı.
- V3 | z 3,3,3 | Durumlara ayırma; istenmeyeni çıkarma; eşleştirme ile sayma (ör. ızgarada dikdörtgen sayısı = iki yatay + iki dikey çizgi seçme gibi, ama ZATEN VAR'da yoksa).
"""),
'B':(['10.5.2','harman'],'# Tip listesi B: 10. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 32 soruda şekil ya da tablo olsun.\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi kullanılır. YOK: '+YOK+', analitik uzaklık ve oranla bölen nokta formülü (sonraki konu).\n'+D+G+r"""
## 10.5.2 Cebirsel ve fonksiyonel işlemlerin algoritmik yapısı (28 soru, İLK TUR)
Var: fonksiyon değerini hesaplayan, $ax+b$'nin sıfırını bulan, referans fonksiyondan yeni fonksiyon türeten, faktöriyel/sıralama sayısı hesaplayan, basamak sayısı bulan algoritmalar; ortalama alarak yineleme (aralığı ikiye bölme) ile bir fonksiyonun sıfırına ve $\sqrt{a}$'nın yaklaşık değerine ulaşma; doğal dil, sözde kod ("kod"), akış şeması ("akis") ve bunlar arasında dönüşüm; "ve, veya, ya da, ise, her, bazı"nın koşullardaki anlamı.
Dil: "x sayısını al", "T ← 0", "T ← T + x", "n > 0 olduğu sürece tekrarla:", "Eğer x < 2 ise ...", "değilse ...", "y değerini yaz". Döngünün içi girintili. Programlama dili sözcüğü (print, while, mod, %, //, ==, dizi) YOK; "n'nin 10'a bölümündeki bölüm" yaz. Adımları köke yazma, şekle koy; kökte "Şekildeki algoritma" de. $\leftarrow$ kullanılan her kökte kısaca açıkla ("$\leftarrow$ : sağdaki değer soldakine yazılır").
Her algoritmayı Python'da GERÇEKTEN çalıştır; doğru cevabı ve hatalı yürütmelerin sonucunu oradan al. Algoritma sonlansın, elle en çok 5-6 tur sürsün, sayılar kolay olsun. Akış şemasında her karardan "Evet" ve "Hayır" çıksın, ok yönleri doğru olsun. Giriş kümesi açık yazılsın. $|x|$ ve parçalı kural serbest.
YOK: Öklid algoritması, asal çarpan/kalbur, ikilik sistem, şifreleme, çizge, sıralama algoritması, özyineleme (9. sınıfta işlendi, yineleme olur).
Hatalar: döngüyü bir tur eksik/fazla yürütme; güncellenmiş yerine eski değeri kullanma; öteleme ve çarpma sırasını karıştırma ($a(f(x)+k)$ ile $a f(x)+k$); tersini alırken işlemleri aynı sırada yapma; aralığın yanlış yarısını tutma; "ve"yi "veya" gibi uygulama; $a=0$ durumunu atlama; ara değeri çıktı sanma.
- C1 | z 1,1,1,2 | Fonksiyon değeri hesaplayan algoritma: karesel, karekök ve rasyonel kural; adımların karşılığı olan $f(x)$; çıktıdan girişe dönme.
- C2 | z 1,1,2,2 | $f(x)=ax+b$'nin sıfırı ve $f(x)=c$'yi çözen algoritma; ters fonksiyonu hesaplayan adımlar; $a=0$'ı denetleyen karar kutusunun yeri; eksik adım.
- C3 | z 1,2,2,3 | Koşullu (parçalı) kural ve "ve/veya": akış şemasından fonksiyonun kuralı ya da grafiği; hangi girişlerde aynı çıktı; bağlaç değişince sonucun değişmesi.
- C4 | z 1,2,2,3 | Ortalama alarak yineleme: $f(x)=x^2-a$ için aralığı ikiye bölme, üçüncü turdaki aralık, istenen duyarlık için tur sayısı, hangi yarının seçileceği; $\sqrt{a}$ yaklaşımı ($x\leftarrow\frac12(x+\frac ax)$ gibi) bir-iki tur.
- C5 | z 1,1,2,3 | Sayma algoritması: $n!$, $n$ nesneden $r$'li sıralama ve seçme sayısı hesaplayan döngü; başlangıç değeri yanlışsa ne olur; çıktının hangi soruyu cevapladığı.
- C6 | z 1,2,2,2 | Referans fonksiyondan türetme: öteleme, yansıtma, genişletme adımlarının SIRASI; adım sırası değişince aynı kalan/değişen kural; grafiğe uyan adım dizisi ("koor").
- C7 | z 2,2,3,3 | Tarama ve denetleme: tam sayı aralığında fonksiyonun en küçük değerini bulan döngü; basamak sayısı bulan algoritma; $f(x)\le g(x)$ olan ilk tam sayı; algoritmanın yanlış sonuç verdiği giriş.
## HARMAN 1: 6 soru | z 1,2,2,2,2,3 | `konu` "10.5.2", tip "HC1" ... "HC6"
`konular`: bütün konu kimlikleri (ilki "10.5.2", en az 2). Her biri başka konuyla: 10.1.1 ya da 10.1.4 (iki kenar ve açıdan üçüncü kenarı bulan adımlar), 10.1.3 (alan), 10.3.1 (bölen sayan döngü), 10.3.3 (bölünebilme denetleyen akış, "ve" ile), 10.3.2 (EKOK'u artırarak arama), 10.4.6 (koşulu sağlayan en küçük tam sayı).
## HARMAN 2: 22 soru | z 1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3 | tip "H1" ... "H22"
Algoritma KULLANILMAZ. Her soru EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konunun kimliği; `konular`: kullanılan BÜTÜN konu kimlikleri (en az 2). Geçerli kimlikler yalnız: 10.1.1, 10.1.2, 10.1.3, 10.1.4, 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.4.1, 10.4.2, 10.4.3, 10.4.4, 10.4.5, 10.4.6, 10.5.1.
Asıl konu sayısı: 10.1.1 (2), 10.1.2 (2), 10.1.3 (2), 10.1.4 (2), 10.2.1 (1), 10.2.2 (1), 10.3.1 (1), 10.3.2 (1), 10.3.3 (1), 10.4.1 (1), 10.4.2 (2), 10.4.3 (1), 10.4.4 (2), 10.4.5 (1), 10.4.6 (2). 10.5.1 en çok 3 soruda yardımcı olsun; en az 12 soruda 10.4.x'ten biri asıl ya da yardımcı olsun.
"""+KB+SAY)}

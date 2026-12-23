# Tip listesi B: 10. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 32 soruda şekil ya da tablo olsun.
SINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi kullanılır. YOK: diskriminant, kök formülü, kökler toplamı/çarpımı, $-\dfrac{b}{2a}$ formülü, $ax^2+bx+c$'yi çarpanlara ayırma (iki kare farkı ve tam kare serbest), polinom, bileşke fonksiyon, limit, türev, logaritma, olasılık, vektör, "mod" yazımı, "asimptot" sözcüğü, analitik uzaklık ve oranla bölen nokta formülü (sonraki konu).
Fonksiyonlar yalnız $a\cdot f(x\pm r)\pm k$ biçiminde: $\sqrt{r-x}$, $\sqrt{ax+b}$ ($a\ne1$), $\dfrac1{x^2}$, $\dfrac{ax+b}{cx+d}$ YOK.
Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler ve grafikler kökle birebir uyuşsun. Uzunluk ölçüsünü şekle değil KÖKE yaz ($|AB|=10$ cm).
- Her yanlış şıkkın değerini hata cümlesinden yeniden hesapla; hata cümlesi tam o değeri versin. Hiçbir yanlış şık başka yoldan doğru olmasın.
- Aynı tipteki sorular farklı düşünme istesin; iki soru aynı sayılara, aynı bağlama ya da aynı numaraya dayanmasın. "ZATEN VAR" listesindeki kalıpları sayı değiştirerek YAZMA.
- Verilen ölçüler mümkün olsun (üçgen eşitsizliği, alan sınırı); modelde saçma değer çıkmasın.
- Kök tek başına belirsiz kalmasın: tanım kümesi, uçların dahil olup olmadığı, hangi nokta hangisine yakın yazılsın.
- Kökler birbirinin aynı cümlesiyle başlamasın; süs olsun diye şekil ya da tablo koyma, şekil soruda KULLANILSIN.
- `zorluk` sayı (1-3), `konular` kimlik listesi: ikisini karıştırma.
- Çalışma dosyaların yalnız sana verilen klasörde dursun; başka yazarın klasörüne dokunma.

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
Konu bilgisi: 10.1.1 dik üçgende sin, cos, tan, cot ve özdeşlikler; 10.1.2 açıortay, kenarortay, ağırlık merkezi, orta dikme, yükseklik; 10.1.3 alan, $\frac12ab\sin C$, alan oranı; 10.1.4 sinüs/kosinüs teoremi; 10.2.1 iki yönlü tablo, koşullu göreli sıklık ("olasılık" deme); 10.2.2 başkasının tablo yorumundaki hata; 10.3.1 asal çarpan, bölen sayısı; 10.3.2 EBOB-EKOK; 10.3.3 2,3,4,5,6,8,9,10 ile bölünebilme/kalan; 10.4.1 fonksiyon olma, nitel özellikler; 10.4.2 karesel; 10.4.3 karekök; 10.4.4 rasyonel; 10.4.5 ters fonksiyon; 10.4.6 bu fonksiyonlarla denklem-eşitsizlik problemi; 10.5.1 sayma.
YOK: Heron, $\frac{abc}{4R}$, $u\cdot r$, $2R$, kenarortay/açıortay uzunluğu formülü, Öklid, bölenlerin toplamı formülü, 7 ve 11 ile bölünebilme, büyük kuvvetin kalanı, sekant, iki kat açı.
Saymada YOK: $P(n,r)$, $C(n,r)$, $\binom{n}{r}$ gösterimi (sözle "kaç farklı seçim/sıralama"; çözümde $\dfrac{7\cdot6\cdot5}{3\cdot2\cdot1}$ gibi yaz); "permütasyon/kombinasyon" sözcüğü; yuvarlak masa; binom açılımı; özdeş nesneleri kişilere dağıtma formülü; küme/Venn; olasılık. Kökte nesnelerin farklı mı özdeş mi, sıranın önemli mi, tekrarın serbest mi olduğu AÇIK olsun. Her cevabı itertools ile de say.

## ZATEN VAR (bunlara benzer yazma)
- (harman) Şekildeki $ABC$ üçgeninde $[AH]$ yükseklik, $|AB|=10$ cm ve $|HC|=15$ cm'dir. $\sin B=\dfrac{4}{5}$ olduğuna göre $\tan C$ kaçtır?
- (harman) $\alpha$ dar açıdır. $f(x)=x\cdot\sin\alpha-2\cos\alpha$ fonksiyonunun sıfırı $\dfrac{8}{3}$ olduğuna göre $\cos\alpha-\sin\alpha$ kaçtır?
- (harman) $x$ dar açı olmak üzere $4\cos^2x+4\sin x+1$ ifadesinin alabileceği en büyük değer kaçtır?
- (harman) Şekildeki $ABC$ üçgeninin alanı $54$ cm$^2$, $|BC|=12$ cm'dir ve $G$ ağırlık merkezidir. $G$ noktasının $[BC]$ kenarına uzaklığı kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{C})=90^\circ$, $\sin(\widehat{BAC})=\dfrac{4}{5}$, $|BC|=32$ cm ve $[AD]$ iç açıortaydır. $|BD|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{A})=90^\circ$, $G$ ağırlık merkezi, $|AG|=10$ cm ve $\tan B=\dfrac{3}{4}$'tür. $A$, $G$, $D$ doğrusal ve $D\in[BC]$ olduğuna göre $|
- (harman) Bir üçgenin iki kenarının uzunlukları toplamı $12$ cm, bu kenarlar arasındaki açı $30^\circ$'dir. Üçgenin alanı en çok kaç cm$^2$ olabilir?
- (harman) Şekildeki $ABC$ üçgeninde $|AB|=9$ cm, $|AC|=15$ cm, $[AD]$ iç açıortay, $E$ noktası $[AC]$'nin orta noktası ve $A(ABC)=64$ cm$^2$'dir. $A(ADE)$ kaç cm$^2$'dir?
- (harman) Şekildeki $ABC$ üçgeninde $D\in[AB]$, $E\in[AC]$, $|AB|=8$ cm, $|AC|=10$ cm ve $|BD|=|AE|=x$ cm'dir. $A(ADE)$ en büyük olduğunda $DBCE$ dörtgeninin alanı kaç cm$^2$ olur?
- (harman) Şekildeki $ABC$ üçgeninde $|AB|=|AC|=6$ cm, $m(\widehat{BAC})=120^\circ$ ve $[AD]$ kenarortaydır. $|BD|$ kaç cm'dir?
- (harman) $ABC$ üçgeninde $|AB|=5$ cm, $|AC|=8$ cm, $m(\widehat{A})=60^\circ$ ve $H\in[BC]$ olmak üzere $[AH]\perp[BC]$'dir. $|AH|$ kaç cm'dir?
- (harman) $ABC$ üçgeninde $m(\widehat{A})=120^\circ$ ve $|AB|+|AC|=8$ cm'dir. $|BC|$ en az kaç cm olabilir?
- (harman) Tabloda öğrencilerin kulüp üyeliği verilmiştir. Cinsiyet ile üyelik arasında ilişki olmadığına göre $x$ sayısının kaç pozitif böleni vardır?
- (harman) Tablodaki yüzme bilen öğrenciler, her grupta yalnız kız ya da yalnız erkek olacak ve bütün gruplarda eşit sayıda öğrenci bulunacak biçimde gruplanacaktır. En az kaç grup 
- (harman) $f:\{1,2,3,\dots,70\}\to\mathbb{N}$, $f(n)$ sayısı $n$'nin farklı asal bölenlerinin sayısıdır. $f$ en büyük değerini kaç farklı $n$ için alır?
- (harman) $a$ ve $b$ doğal sayıları için $a+b=10$'dur. $2^a\cdot3^b$ sayısının pozitif bölen sayısı en çok kaç olabilir?
- (harman) İki kenarının uzunlukları cm cinsinden aralarında asal tam sayılar, bu kenarlar arasındaki açı $150^\circ$ ve alanı $63$ cm$^2$ olan birbirine eş olmayan kaç üçgen vardır
- (harman) Şekildeki dik üçgende $\tan\alpha=\dfrac{5}{12}$'dir. Dik kenar uzunlukları cm cinsinden tam sayılar ve EKOK'ları $360$ ise hipotenüs kaç cm'dir?
- (harman) Uzunlukları $72$ cm ve $120$ cm olan iki çubuk, artık kalmadan eşit ve olabildiğince uzun parçalara kesiliyor. Bu parçalardan ikisi, aralarında $150^\circ$ açı bulunan ik
- (harman) $a$ ve $b$ pozitif tam sayıları için $a+b=60$ ve EBOB$(a,b)=6$'dır. $a\cdot b$ çarpımı en çok kaç olabilir?
- (harman) $A=\{14,23,32,41\}$ kümesinde $f(n)$, $n$'nin $k$ ile bölümünden kalan olarak tanımlanıyor. $k$ aşağıdakilerden hangisi olursa $f$ bire bir olur?
- (harman) $g(x)=50-(x-6)^2$ fonksiyonunda $x$, $0$ ile $16$ arasındaki (uçlar dahil) tam sayılardır. Kaç $x$ değeri için $g(x)$ pozitif ve $5$ ile tam bölünür?
- (harman) Hipotenüsü $34$ cm olan bir dik üçgenin dar açılarından biri $\alpha$ ve $\sin\alpha=\dfrac{8}{17}$'dir. Bu üçgenin alanı kaç cm$^2$'dir?
- (harman) Şekilde $m(\widehat{B})=90^\circ$'dir, $[BD]$ hipotenüse ait kenarortaydır, $|BD|=25$ cm ve $\sin A=\dfrac{7}{25}$'tir. $|BC|$ kaç cm'dir?
- (harman) $ABC$ üçgeninde $|AB|=24$ cm, $|AC|=40$ cm ve $m(\widehat{A})=120^\circ$'dir. $[AD]$, $\widehat{A}$ açısının iç açıortayı ve $D\in[BC]$ ise $|BD|$ kaç cm'dir?
- (harman) Şekilde $[AD]$, $\widehat{A}$ açısının iç açıortayıdır ve $D\in[BC]$'dir. $|AB|=12$ cm, $|AC|=18$ cm ve $A(ABC)=90$ cm$^2$ ise $A(ABD)$ kaç cm$^2$'dir?
- (harman) Şekilde $m(\widehat{B})=90^\circ$, $\tan C=\dfrac{3}{4}$ ve $|BC|=16$ cm'dir. $G$, $ABC$ üçgeninin ağırlık merkezi ise $A(GBC)$ kaç cm$^2$'dir?
- (harman) $f:\{1,2,3,\dots,60\}\to\mathbb{N}$ fonksiyonu, $f(n)=$ “$n$ sayısının $8$ ile bölümünden kalan” biçiminde tanımlanıyor. $f$ fonksiyonunun kaç tane sıfırı vardır?
- (harman) $f:\{1,2,3,\dots,12\}\to\mathbb{N}$ fonksiyonu, $f(n)=$ EBOB$(n,12)$ ile tanımlanıyor. $f$ fonksiyonunun görüntü kümesi kaç elemanlıdır?
- (harman) $f:\{1,2,3,\dots,20\}\to\mathbb{N}$ fonksiyonu, $f(n)=$ “$n$ sayısının pozitif bölen sayısı” ile tanımlanıyor. $f(n)=4$ eşitliğini sağlayan kaç farklı $n$ vardır?
- (harman) Üç basamaklı $\overline{2a4}$ sayısı $9$ ile tam bölünebildiğine göre bu sayının kaç tane pozitif böleni vardır?
- (harman) $f(n)=$ EBOB$(n,36)$ olsun, $g(n)$ de $n$ sayısının $5$ ile bölümünden kalanı göstersin. $f(n)=6$ ve $g(n)=3$ koşullarını sağlayan en küçük üç basamaklı $n$ sayısı kaçtır
- (harman) $\alpha$ dar açı, $f(x)=4x+4$ ve $\tan\alpha=f^{-1}(7)$ olduğuna göre $\cos\alpha$ kaçtır?
- (harman) $x$ dar açı olmak üzere $\cos^2x+\sin x=\dfrac54$ olduğuna göre $\tan x$ kaçtır?
- (harman) Şekildeki $ABC$ üçgeninde $[AD]$ iç açıortaydır, $|BD|=10$ cm ve $|DC|=15$ cm'dir. $|AB|$ ile $|AC|$ tam sayı ve EBOB'ları $7$ olduğuna göre $|AB|+|AC|$ kaç cm'dir?
- (harman) Şekilde $[BC]$'nin orta dikmesi $[BC]$'yi $M$'de kesiyor ve $P$ bu doğru üzerindedir. $|BC|=16$ cm, $|PB|=x^2-15$ cm ve $|PC|=2x$ cm olduğuna göre $|PM|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $|AB|=10$ cm, $|AC|=12$ cm, $D\in[AB]$, $E\in[AC]$, $|AD|=x$ cm ve $|AE|=x+2$ cm'dir. $ADE$ üçgeninin alanı $ABC$'nin alanının $\dfrac25$'i oldu
- (harman) Şekildeki $ABC$ üçgeninde $|BC|=12$ cm, $[AH]$ yükseklik, $|AH|=8$ cm'dir. $D\in[BC]$, $|BD|=x$ ve $3\le x\le 9$ olmak üzere $f(x)=A(ABD)$ fonksiyonunun görüntü kümesi ne
- (harman) $ABC$ üçgeninde $\widehat{A}$ dar açı, $|AB|=8$ cm, $|AC|=9$ cm ve üçgenin alanı $18\sqrt3$ cm$^2$'dir. Buna göre $\tan A$ kaçtır?
- (harman) Şekildeki $ABC$ üçgeninde $|AB|=x$ cm, $|AC|=x+2$ cm, $m(\widehat{A})=60^\circ$ ve $|BC|=2\sqrt7$ cm'dir. Üçgenin çevresi kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $|AB|=5$ cm, $|BC|=8$ cm ve $|AC|=7$ cm'dir. $[AD]$ kenarortay olduğuna göre $|AD|$ kaç cm'dir?
- (harman) Tabloda bir okul anketinin sonucu verilmiştir. Kızlar içinde kitap kulübüne üye olanların göreli sıklığı, erkekler içindeki aynı göreli sıklığın $1{,}5$ katıdır. Buna gör
- (harman) Tabloyu inceleyen Ece, “Spor yapan sayısı $10.$ sınıflarda daha fazla olduğundan spor yapma eğilimi $10.$ sınıflarda daha yüksektir.” diyor. Bu yorumdaki hata aşağıdakile
- (harman) $f(x)=5x-3$ olduğuna göre $f^{-1}(357)$ sayısının kaç pozitif tam sayı böleni vardır?
- (harman) $a$ pozitif tam sayı ve $f(a)$, $6^a$ sayısının pozitif bölen sayısıdır. $20<f(a)<100$ koşulunu sağlayan kaç farklı $a$ vardır?
- (harman) $720$ sayısının pozitif tam sayı bölenlerinden kaç tanesi $6$ ile tam bölünmez?
- (harman) İki pozitif tam sayının farkı, bu sayıların EBOB'una eşittir. EBOB'ları $6$, EKOK'ları $180$ olduğuna göre küçük sayı kaçtır?
- (harman) $f(x)=4x-10$ fonksiyonu veriliyor. $54$ ile $90$ sayılarının EBOB'u $m$ olduğuna göre $f^{-1}(m)$ kaçtır?
- (harman) $f(x)=3x+2$ ve $n=\overline{4a1}$ üç basamaklı bir sayıdır. $f^{-1}(n)$ bir tam sayı olduğuna göre $a$ rakamının alabileceği değerlerin toplamı kaçtır?
- (harman) $(x-20)^2<169$ eşitsizliğini sağlayan ve $4$ ile bölümünden $1$ kalanını veren $x$ tam sayılarının toplamı kaçtır?
- (harman) $A=\{6,\,10,\,15\}$ kümesinin her $n$ elemanı aşağıdaki kurallarla doğal sayılara eşleniyor. Aşağıdaki kurallardan hangisi $A$'dan $\mathbb{N}$'ye bir fonksiyon DEĞİLDİR?
- (harman) Şekilde $f(x)=(x-r)^2+k$ fonksiyonunun $[0,\,9]$ aralığındaki grafiği ve tepe noktası verilmiştir. $f$'nin bu aralıktaki en büyük değerinin kaç pozitif tam sayı böleni va
- (harman) Şekilde $f(x)=a\sqrt{x+4}$ grafiğinin bir bölümü verilmiştir; grafik sağa doğru sürmektedir. $A$ grafiğin $x$ eksenindeki noktası, $P$ grafikte bir nokta ve $H$, $P$'den 
- (harman) $x>2$ için tanımlı $f(x)=\dfrac{k}{x-2}+3$ fonksiyonunda $f^{-1}(7)=5$'tir. $f(x)>4$ eşitsizliğini sağlayan kaç $x$ tam sayısı vardır?
- (harman) $n$ kişilik ve $n+1$ kişilik iki ayrı grupta, her grubun içinde herkes birbiriyle birer kez tokalaşıyor. İki grupta toplam $144$ tokalaşma olduğuna göre $n$ kaçtır?
- (harman) $1$'den $6$'ya kadar ($1$ ve $6$ dahil) rakamlarla, rakamları birbirinden farklı üç basamaklı sayılar yazılıyor. Bunların kaç tanesi $4$ ile tam bölünür?
- (harman) $1$'den $5$'e kadar ($1$ ve $5$ dahil) rakamlar kullanılarak rakamları birbirinden farklı kaç tane üç basamaklı ve $3$ ile tam bölünebilen sayı yazılabilir?
- (harman) $a$ ve $b$ aralarında asal pozitif tam sayılardır. $a\cdot b=2^3\cdot3^2\cdot5$ eşitliğini sağlayan kaç farklı $(a,b)$ sıralı ikilisi vardır?
- (harman) $3$ elemanlı bir $A$ kümesinden $5$ elemanlı bir $B$ kümesine tanımlanan fonksiyonlardan kaç tanesi bire bir DEĞİLDİR?
- (harman) Tabloda her öğrencinin yalnız bir kulüpte olduğu bir sınıfın dağılımı verilmiştir. Farklı kulüplerden, aynı cinsiyetten iki öğrenci kaç farklı biçimde seçilebilir?
- (harman) $A=\{1,2,3,4\}$ ve $B$ kümesi $1$'den $9$'a kadar olan doğal sayılardır. $f:A\to B$ artan fonksiyonlarından kaç tanesinin görüntü kümesinde en az bir çift sayı bulunur?
- (harman) $200$'den küçük, hem $6$ hem $8$ ile tam bölünen pozitif tam sayılardan iki farklı sayı seçilecektir. Toplamları $48$'in katı olan kaç farklı seçim yapılabilir?
- (harman) $f(x)=2\sqrt{x}$ grafiği üzerinde apsisi $16$ olan nokta $P$'dir. $O$ orijin olmak üzere $[OP]$ doğru parçasının $x$ ekseninin pozitif yönüyle yaptığı açının tanjantı kaç
- (harman) $f(x)=-\dfrac{15}{64}(x-8)^2+15$ parabolü $x$ eksenini $O$ orijininde ve $A$ noktasında kesiyor; tepe noktası $T$'dir. Buna göre $\sin(\widehat{TOA})$ kaçtır?
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{C})=90^\circ$, $|AC|=6$ cm ve $|BC|=8$ cm'dir. $[AB]$'nin orta dikmesi $[BC]$'yi $D$ noktasında kesiyor. Buna göre $\cos(\widehat{AD
- (harman) $m(\widehat{A})=90^\circ$ olan $ABC$ üçgeninde $|AB|+2|AC|=30$ cm'dir. $G$ ağırlık merkezi olduğuna göre $|AG|$ en az kaç cm olabilir?
- (harman) Şekildeki $ABC$ üçgeninde $\widehat{A}$ dar açı, $\cos A=\dfrac45$, $|AB|=10$ cm ve $|AC|=7$ cm'dir. Üçgenin alanı kaç cm$^2$'dir?
- (harman) Şekildeki $ABC$ üçgeninde $[DE]\parallel[BC]$, $|BC|=18$ cm ve $A(ABC)=72$ cm$^2$'dir. $[DE]$ doğru parçası $A(ADE)$ $8$ cm$^2$'den $32$ cm$^2$'ye çıkacak biçimde kaydırı
- (harman) Şekildeki $ABC$ üçgeninde $\widehat{A}$ dar açı, $\cos A=\dfrac35$, $\sin B=\dfrac23$ ve $|BC|=12$ cm'dir. $|AC|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $D\in[BC]$, $|AB|=8$ cm, $|BD|=5$ cm, $|AD|=7$ cm ve $A(ADC)=20\sqrt3$ cm$^2$'dir. $|AC|$ kaç cm'dir?
- (harman) $f(x)=\sqrt{x}$ ve $n=2^6\cdot 3^4$ olduğuna göre $f(n)$ sayısının kaç pozitif tam sayı böleni vardır?
- (harman) $a$ pozitif tam sayı olmak üzere $f(x)=\dfrac{a}{x}$ grafiği üzerinde iki koordinatı da tam sayı olan tam $18$ nokta vardır. $a$ en az kaçtır?
- (harman) Şekildeki $ABC$ dik üçgeni biçimindeki parkta $|AB|=35$ m ve $\tan C=\dfrac{5}{12}$'dir. Köşelere de gelmek üzere çevreye eşit ve tam sayı metre aralıklarla en az kaç fid
- (harman) Dik kenarları $6$ cm ve $8$ cm olan eş dik üçgen biçimli karolardan ikisi şekildeki gibi bir dikdörtgen oluşturuyor. Bu dikdörtgenler döndürülmeden, boşluksuz dizilerek y
- (harman) $A=\{123,\ 456,\ 789,\ 1011\}$ kümesinde $f(n)$, $n$ sayısının $9$ ile bölümünden kalandır. $f$ fonksiyonunun görüntü kümesindeki elemanların toplamı kaçtır?
- (harman) $f(x)=(x+2)^2+3$ olsun. $n$ doğal sayısı $6$ ile bölündüğünde $5$ kalanını verdiğine göre $f(n)$ sayısının $6$ ile bölümünden kalan kaçtır?
- (harman) $f(x)=\sqrt{x}$ olsun. $100\le x<200$ koşulunu sağlayan, $4$ ile tam bölünen ve $f(x)$ değeri doğal sayı olan kaç $x$ tam sayısı vardır?
- (harman) Şekildeki $f(x)=\sqrt{x}$ grafiği üzerinde hareket eden $P$ noktası ile $x$ eksenindeki $A\left(\dfrac{13}{2},\,0\right)$ noktası arasındaki uzaklık en az kaç birimdir?
- (harman) Alanı $24$ cm$^2$ olan bir üçgende uzunlukları $x$ cm ve $y$ cm olan iki kenar arasındaki açı $30^\circ$'dir. Alan ve açı değişmeden $x$, $8$'den $32$'ye çıkarılırsa $y$ 
- (başka sınıf) Şekildeki algoritma yürütülürse yazılan $x$ ve $y$ değerleri hangisidir? ($\leftarrow$ : sağdaki değer soldakine yazılır
- (başka sınıf) Verilen sözde kodda sayının rakamları sağdan başlayarak tek tek inceleniyor. Kod çalıştırılınca yazılan $s$ değeri kaçtı
- (başka sınıf) Aşağıdaki algoritmanın sonunda ekrana hangi $T$ değeri yazılır?
- (başka sınıf) Şekildeki sözde kodda $a$ ve $b$ her turda birbirini kullanarak güncelleniyor. Yazılan $b$ değeri kaçtır?
- (başka sınıf) Bir öğrenci şekildeki algoritmayı elle yürütüyor. Öğrenci doğru yürüttüyse en sonda hangi sayıyı yazar?
- (başka sınıf) Şekildeki algoritmaya bir pozitif tam sayı girildiğinde $n=127$ ve $s=4$ yazılıyor. Girilen sayı kaçtır?
- (başka sınıf) Akış şemasındaki algoritma önce $x=10$, sonra $x=14$ için çalıştırılıyor. Yazılan iki $y$ değerinin toplamı kaçtır?
- (başka sınıf) Şekildeki akış şemasında çıktı $9$ olmuştur. Bu çıktıyı veren bütün pozitif tam sayı girişlerinin toplamı kaçtır?
- (başka sınıf) Akış şemasına pozitif bir $n$ tam sayısı giriliyor. Sonunda yazılan $s$ değeri her girişte neyi gösterir?
- (başka sınıf) $x=7$ girişiyle başlatılan akışta, algoritma bitene kadar karar kutusundan toplam kaç kez geçilir?
- (başka sınıf) Aşağıdakilerden hangisi şemaya $a$ olarak girildiğinde çıktı "Eşit" olur?
- (başka sınıf) Akış şemasındaki algoritmada "Az" çıktısını veren en küçük pozitif tam sayı girişi kaçtır?
- (başka sınıf) Şekildeki algoritma adımlarını tek bir cebirsel ifadeyle göstermek istersek, $x$ girdisi için yazılan $c$ aşağıdakilerde
- (başka sınıf) Algoritmanın, girilen sayının karesinin $2$ katının $7$ eksiğini yazması isteniyor. Şekilde boş bırakılan adım hangisi o
- (başka sınıf) Algoritma $f(x)=ax+b$ $(a\neq0)$ fonksiyonunun sıfırını buluyor. $f(x)=10-4(x-2)$ için girilmesi gereken $a$, $b$ ve yaz
- (başka sınıf) Akış şemasının her gerçek sayı girdisi için yazdığı $y$, aşağıdaki fonksiyonlardan hangisiyle aynıdır?
- (başka sınıf) Bir sayının tek mi çift mi olduğunu bulmak için şekildeki algoritma yazılmıştır. Hangi giriş için algoritma YANLIŞ sonuç
- (başka sınıf) Şekildeki algoritmadan $1$'den $n$'ye kadar ($n$ dahil) tam sayıların toplamını yazması bekleniyor. Her pozitif $n$ için
- (başka sınıf) Aşağıdaki girişlerden hangisi için şekildeki algoritma hiç sona ermez?
- (başka sınıf) Algoritma, $2$'den $100$'e kadar her tam sayı için ayrı ayrı çalıştırılıyor. Yanlış sonuç aldığı girişlerin toplamı kaçt
- (başka sınıf) Art arda çıkarma ile bölme yapan şekildeki algoritmaya $a=83$ ve $b=9$ girilirse ne yazılır?
- (başka sınıf) $a=8q+r$ ve $0\le r<8$ olacak biçimde bölüm ve kalan bulan bir algoritma, girilen doğal sayı için $q=6$ yazıyor. Girilmi
- (başka sınıf) $1$'den $123$'e numaralı kartlar sırayla beş kişiye dağıtılıyor. Kartın sahibi, numarasının $5$ ile bölümünden kalana gö
- (başka sınıf) Algoritmaya dört basamaklı $7\square 86$ sayısı girildiğinde çıktı $2$ oluyor. $\square$ yerindeki rakam kaçtır?
- (başka sınıf) Şekildeki algoritma $1$'den $100$'e kadar olan tam sayıları sırayla deniyor. Yazdığı bütün sayıların toplamı kaçtır?
- (başka sınıf) $84$ sayısı için asal çarpan bulma algoritması çalıştırılıyor. Ekrana sırasıyla hangi sayılar gelir?
- (başka sınıf) İki sayının aralarında asal olup olmadığını bulan şekildeki algoritmaya $14$ ve $15$ giriliyor. $k$ sayısının kaç farklı
- (başka sınıf) Bir sayı, en küçük asaldan başlayarak bölme algoritmasıyla asal çarpanlarına ayrılıyor. Tabloda her adımda bölünen $n$ v
- (başka sınıf) Şekildeki algoritma bir giriş için $s=3$ ve $k=5$ yazmıştır. Algoritmaya girilmiş olabilecek bütün $n$ sayılarının topla
- (başka sınıf) $2$'den $100$'e kadar sayılara şekildeki Eratosthenes kalburu uygulanıyor. $91$ sayısı hangi sayının katları silinirken 
- (başka sınıf) Eratosthenes kalburunda yalnız $2$'nin ve $3$'ün katları (kendileri hariç) silinmiştir. Aşağıdakilerden hangisi listede 
- (başka sınıf) $2$'den $50$'ye kadar sayılarla kalbur yapılırken önce $2$'nin, sonra $3$'ün katları (kendileri hariç) siliniyor. $3$'ün
- (başka sınıf) $2$'den $N$'ye kadar kalburda asalların katları küçükten büyüğe siliniyor. $7$'nin katları silinirken en az bir sayının 
- (başka sınıf) $2$'den $100$'e kadar kalbur uygulanıyor. $5$ adımında ilk kez silinen en büyük sayı ile $7$ adımında ilk kez silinen en
- (başka sınıf) Onluk sistemdeki $22$ sayısı bu adımlarla ikilik sisteme çevrildiğinde hangi sonuç elde edilir?
- (başka sınıf) Beş lambalı bir göstergede açık lambaların değerleri toplanarak sayı okunuyor. Tablodaki durum hangi sayıyı gösterir?
- (başka sınıf) $(1101)_2$ sayısının sağına iki tane $0$ yazılarak yeni bir ikilik sayı elde ediliyor. Sayının değeri kaç artar?
- (başka sınıf) Akış şemasına bir pozitif tam sayı giriliyor. $n\div 2$ işleminde yalnız bölüm alınıyor, kalan atılıyor. Çıktının $6$ ol
- (başka sınıf) $16$'dan $31$'e kadar (dahil) bütün sayılar tek tek şekildeki adımlardan geçiriliyor. Kaç sayı için "Aynı" yazılır?
- (başka sınıf) Her harf, A, B, C, Ç, D, E, F, G sırasında kendisinden $3$ sonraki harfle değiştirilerek şifreleniyor. "BACA" sözcüğünün
- (başka sınıf) Tablodaki harf numaraları, "numaranın $3$ katından $2$ çıkar" kuralıyla şifreleniyor. "KAR" sözcüğünün şifresi hangisidi
- (başka sınıf) Bir harfin numarası $x$, şekildeki algoritmayla $y$ şifresine dönüştürülüyor. Şifreden numarayı geri veren adım hangisid
- (başka sınıf) Bir şifrelemede numara önce sabit bir sayıyla çarpılıyor, sonra sabit bir sayı ekleniyor. Tabloda üç örnek verilmiştir. 
- (başka sınıf) Harf numarası $4$ basamaklı ikilik yazılıp her basamak $1010$ anahtarıyla karşılaştırılıyor: aynıysa $0$, farklıysa $1$ 
- (başka sınıf) Çizgede noktalar durakları, kenarlardaki sayılar yol uzunluklarını (km) gösteriyor. $A$'dan $F$'ye en kısa yol kaç km'di
- (başka sınıf) Bir kurye $A$'dan çıkıp $F$'ye gidecek ve yolda $C$ noktasına mutlaka uğrayacaktır. Çizgedeki sayılar dakikadır. Kuryeni
- (başka sınıf) Çizgedeki sayılar km cinsinden yol uzunluklarıdır. $D$ ile $E$ arasındaki yol kapanırsa $A$'dan $F$'ye en kısa yol kaç k
- (başka sınıf) Çizgede $x$ bir pozitif tam sayıdır. $A$'dan $F$'ye tek bir en kısa yol olması ve bu yolun $x$ uzunluklu kenardan geçmes
- (başka sınıf) Altı oyunculu turnuvada her iki oyuncu tam bir maç yapacaktır. Çizgedeki her kenar, oynanmış bir maçı gösteriyor. Daha k
- (başka sınıf) Çizgede kenarlar tanışan kişileri birleştiriyor. $A$ ile tanışmayan fakat $A$'nın en az bir tanıdığıyla tanışan kaç kişi
- (başka sınıf) Çizgede kenarlar, birbirine doğrudan haber verebilen kişileri birleştiriyor. Haberi bilen herkes her gün tüm komşularına
- (başka sınıf) Bir buluşmaya tablodaki aileler katılıyor. Herkes, kendi ailesinden olmayan her kişiyle tam bir kez tokalaşıyor. Toplam 
- (başka sınıf) Görünüşü aynı $9$ paradan biri diğerlerinden hafiftir. Eşit kollu teraziyle, ağırlık kullanmadan, hafif parayı her durum
- (başka sınıf) Zeynep $1$'den $60$'a kadar bir sayı tutuyor. Ali yalnız “evet” ya da “hayır” ile cevaplanan sorular soracak. Tutulan sa
- (başka sınıf) $6$ kilidin her birini $6$ anahtardan yalnız biri açıyor ve anahtarlar karışmıştır. En kötü durumda, her anahtarın kilid
- (başka sınıf) Bir oyunda bilgisayar $1$ ile $N$ arasında (ikisi de dâhil) bir tam sayı tutuyor. Her tahmine "Doğru", "Daha büyük" ya d
- (başka sınıf) Şekildeki algoritmaya $x=-4$ girilirse yazılan $y$ değeri kaç olur? (← : sağdaki değer soldakine yazılır.)
- (başka sınıf) Şekildeki algoritmanın sonunda yazılan nokta hangisidir?
- (başka sınıf) Şekildeki akış şemasına, $a\le b\le c$ olacak biçimde üç pozitif uzunluk giriliyor. Şemanın her üçlü için doğru sonucu v
- (başka sınıf) Şekildeki algoritmaya her gerçek sayı girilebilmektedir. Yazılabilecek bütün $y$ değerlerinin kümesi aşağıdakilerden han
- (başka sınıf) Şekildeki algoritmanın yazdığı $T$ sayısı kaçtır? (← : sağdaki değer soldakine yazılır.)
- (başka sınıf) $n$ pozitif bir tam sayıdır. Şekildeki algoritma $48$ yazdığına göre $n$ kaçtır? (← : sağdaki değer soldakine yazılır.)

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde bire bir ve örten $f:\\mathbb{R}\\to\\mathbb{R}$ doğrusal fonksiyonunun grafiği verilmiştir. $f^{-1}$ fonksiyonunun grafiği $x$ eksenini hangi noktada keser?", "o": ["$\\left(-\\dfrac43,\\,0\\right)$", "$(-2,\\,0)$", "$(0,\\,2)$", "$\\left(0,\\,-\\dfrac43\\right)$", "$(2,\\,0)$"], "dogru": "$(2,\\,0)$", "hata": ["$f$'nin $x$ eksenini kestiği noktayı yazar.", "Koordinatları yer değiştirirken işareti de değiştirir.", "$f$'nin $y$ eksenini kestiği noktayı yazar, koordinatları yer değiştirmez.", "$f^{-1}$'in $y$ eksenini kestiği noktayı bulur.", "DOĞRU"], "a": "$f^{-1}(x)=0$ olması için $x=f(0)$ olmalıdır. Grafikten $f(0)=2$ okunur; kesim noktası $(2,0)$'dır."}
{"s": "Şekildeki algoritmadan $1$'den $n$'ye kadar ($n$ dahil) tam sayıların toplamını yazması bekleniyor. Her pozitif $n$ için doğru çalışması için hangi değişiklik yapılmalıdır?", "o": ["Döngüdeki iki atamanın yeri değiştirilmeli", "Döngü koşulu $k\\le n-1$ yapılmalı", "Döngü koşulu $k\\le n$ yapılmalı", "Başlangıçta $k \\leftarrow  0$ alınmalı", "Başlangıçta $T \\leftarrow  1$ alınmalı"], "dogru": "Döngü koşulu $k\\le n$ yapılmalı", "hata": ["Önce k artınca son terimin de ekleneceğini sanır, 1'in atlandığını görmez.", "k ≤ n − 1 ile k < n koşullarının aynı olduğunu fark etmez.", "DOĞRU", "Eksik turun başlangıçtan kaynaklandığını sanır.", "Eksik kalan terimin n değil 1 olduğunu sanır."], "a": "Koşul $k<n$ iken $k=n$ eklenmeden döngü biter. Örneğin $n=3$ için $6$ yerine $3$ yazılır. $k\\le n$ olunca $n$ de toplanır."}
{"s": "$A$ makinesi her $12$ dakikada, $B$ makinesi her $18$ dakikada bir sinyal verir. Belirli bir anda $A$'nın son sinyalinin üzerinden $4$ dakika, $B$'nin son sinyalinin üzerinden $10$ dakika geçmiştir. Bu andan itibaren $100$ dakika içinde ($100.$ dakika dahil) iki makine kaç kez aynı anda sinyal verir?", "o": ["4", "3", "2", "5"], "dogru": "3", "hata": ["$100\\div36$ sonucunu yukarı yuvarlayıp ($3$) başlangıç anını da ekleyerek $4$ bulur.", "DOĞRU", "İlk ortak sinyali ($8.$ dakika) atlar, yalnız $36$'nın katlarını ($36$ ve $72$) sayar.", "Yalnız $B$ makinesine bakar ($100\\div18$ işleminin tam kısmı $5$)."], "a": "$A$ $12-4=8$, $B$ $18-10=8$ dakika sonra sinyal verir; ilk ortak sinyal $8.$ dakikadadır. Sonra ortak sinyaller $12$ ve $18$'in en küçük ortak katı olan $36$ dakikada bir gelir: $8,\\ 44,\\ 80$ ($116>100$). Toplam $3$ kez."}

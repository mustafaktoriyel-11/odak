import runpy
_o=runpy.run_path('/home/claude/odak/izinde-arac/parti10-5/tip/liste.py')
G,D,SAY=_o['G'],_o['D'],_o['SAY']; YOK=_o['YOK'].replace(' olasılık,','')
KB=_o['KB'].replace('10.5.1 sayma.','10.5.1 sayma; 10.5.2 algoritma; 10.6.1 iki nokta arası uzaklık, orta nokta, içten/dıştan bölen nokta, ağırlık merkezi.')
SEC=('10-0454','8-0134','10-0653')
L={
'A':(['10.6.2','10.6.1'],'# Tip listesi A: 10. sınıf, 44 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 24 soruda şekil ya da tablo olsun ("koor" çoğunlukta).\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi kullanılır. YOK: '+YOK+', olasılık.\n'+D+G+r"""
## 10.6.2 Doğrunun analitik incelenmesi (28 soru, İLK TUR)
Var: eğim $m=\dfrac{y_2-y_1}{x_2-x_1}$ (dikey değişimin yatay değişime oranı); eğim açısı (doğrunun $x$ ekseniyle POZİTİF yönde yaptığı açı) ve $m=\tan\alpha$; eğimin işareti ile açının dar/geniş olması; eğim açısı $0^\circ$ ($y=k$) ve $90^\circ$ ($x=k$, eğimi tanımsız) olan doğrular; iki noktası ya da bir noktası ile eğimi (eğim açısı) bilinen doğrunun denklemi; noktanın doğru üzerinde olması; $ax+by+c=0$ biçiminden eğim okuma; paralel, çakışık, kesişen doğrular; eksenlere paralel olmayan dik doğrularda eğimler çarpımının $-1$ olması; kesişim noktası; gerçek yaşam (hız-zaman, gelir-gider, pil yüzdesi, depo) doğruları ve eğimin/kesişimin yorumu. Eğim açısı yalnız $0,30,45,60,90,120,135,150$ derece ya da tanjantı verilen açı.
YOK: noktanın doğruya uzaklığı formülü, iki paralel doğru arası uzaklık, eksenlerle oluşan üçgenin alanı, doğruya/noktaya göre simetri, çember, açıortay doğrusu, iki doğru arasındaki açı formülü, doğru demeti, $\frac{x}{a}+\frac{y}{b}=1$ biçimi, "nokta-eğim biçimi" gibi biçim adları, eşitsizlik bölgesi, parabol-doğru teğetliği, vektör.
Hatalar: yatay/dikey değişimi ters bölme; farkları farklı sırada alma; $ax+by+c=0$'da eğimi $a$ ya da $\frac{a}{b}$ sanma; geniş açıda eksi işaretini unutma; $x=k$ doğrusunun eğimini $0$ sanma; dik doğruda yalnız işareti ya da yalnız tersini alma; paralel ile çakışığı karıştırma; $y$ eksenini kestiği noktayı eğim sanma; kesişimde yalnız bir koordinatı bulma; eksen ölçekleri farklıyken eğimi kare sayarak okuma.
- D1 | z 1,1,1,1,1 | Eğim, tek adım, beş ayrı kurgu: grafikten okunan iki nokta; denklemden eğim ($ax+by+c=0$); eğimlerin işaretini/büyüklüğünü grafikten sıralama; eksene paralel doğru; eğim açısından eğim ya da tersi.
- D2 | z 1,1,1,1 | Doğru denklemi ve nokta, tek adım: eğimi ve bir noktası bilinen; noktanın doğru üzerinde olması; verilen doğruya paralel olanı tanıma; dik doğrunun eğimi.
- D3 | z 2,2,2 | İki noktası bilinen doğrunun denklemi: grafikten; bilinmeyen koordinatlı üç doğrusal nokta (eğim eşitliği); eğim açısı geniş olan doğru.
- D4 | z 2,2,2,2 | Birbirine göre durum: parametreyle paralellik; parametreyle diklik; paralel mi çakışık mı ayrımı; aynı noktada kesişen üç doğru.
- D5 | z 2,2,2 | Şekillerle: üçgende yüksekliğin taşıdığı doğrunun denklemi; kenarortay ya da orta dikme denklemi; dörtgenin karşılıklı kenarlarının eğimlerinden türü.
- D6 | z 2,2,2,2 | Gerçek yaşam: pil yüzdesi ya da depo grafiğinde eğimin anlamı; iki tarifenin kesişimi ve hangisinin ne zaman ucuz olduğu; yol-zaman doğrularında karşılaşma; rampa/merdivende eğim koşulu.
- D7 | z 3,3,3,3,3 | Çok adımlı: dik kenarlardan üçgenin eksik köşesi; bir noktadan geçen, koşulu sağlayan iki doğru; ışığın eksenden yansıması eğimlerle; parametreye göre hep aynı noktadan geçen doğru; hatalı bir çözümde ilk yanlış adım ya da iki koşullu parametre.
## HARMAN: 6 soru | z 1,2,2,2,3,3 | `konu` "10.6.2", tip "HD1" ... "HD6"
Ayrıca `konular`: kullanılan bütün konu kimlikleri (ilki "10.6.2", en az 2). İkinci bilgi birincisi olmadan kullanılamasın. Her biri bir kez: 10.1.1 (dik üçgende sin/cos'tan eğim), 10.1.2 (yükseklik, kenarortay, orta dikme), 10.4.2 (parabolün iki noktasından geçen doğru), 10.4.5 (doğrusal fonksiyon ile tersinin eğimleri), 10.6.1 (bölen noktadan geçen dik doğru), 10.4.4 ya da 10.4.6 (rasyonel fonksiyon grafiği ile doğrunun kesişimi, çarpanlara ayırma gerektirmeden).
## 10.6.1 Uzaklık ve bölen nokta (10 soru, İKİNCİ TUR: ZATEN VAR'dakilerden yeni kurgu; eğim KULLANMA)
Var: uzaklık bağıntısı, orta nokta, içten/dıştan bölen nokta, ağırlık merkezi, harita. YOK: determinantla alan, çember denklemi, noktanın doğruya uzaklığı, vektör.
Hatalar: koordinat farkında işaret; kökü unutma; oranı ters uçtan sayma; $\frac{|AC|}{|CB|}$'yi $\frac{|AC|}{|AB|}$ sanma; ağırlık merkezinde 2'ye bölme; iki çözümden birini atlama.
- U1 | z 1,1,1 | Tek adım, üç ayrı kurgu; en az biri tablo ya da haritadan.
- U2 | z 2,2,2,2,2 | Eşit uzaklık ya da çevre koşulu; dıştan bölme gerçek yaşamda; ağırlık merkezinin bir eksen üzerinde olması; orta noktaların oluşturduğu şeklin çevresi; koordinatı harfli iki noktanın uzaklığının harften bağımsız olması.
- U3 | z 3,3 | Üç eşit uzaklık koşulunu sağlayan nokta (buluşma yeri); bölen noktaların ardışık kullanımı.
"""),
'B':(['10.7.1','10.5.2','harman'],'# Tip listesi B: 10. sınıf, 44 soru. "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil ya da tablo olsun ("tablo", "agac", "cark", "kod", "akis", "koor").\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi kullanılır. YOK: '+YOK+r""".
"""+D+G+r"""
## 10.7.1 Koşullu olasılık (24 soru, İLK TUR)
Var: bir olayın gerçekleştiği BİLİNDİĞİNDE örnek uzayın daralması; çıktıları listeleme, iki yönlü tablo, ağaç şeması, alan modeli; iadesiz ve iadeli çekilişte ikinci olasılığın değişip değişmemesi; ağaçta dallar boyunca çarpma, ayrı yolları toplama; bağımlı ve bağımsız olaylar (birinin gerçekleşmesi ötekinin olasılığını DEĞİŞTİRMİYORSA bağımsız) ve bunu sayılarla denetleme; tümleyen. Bağlam: torba/kart/zar/para/çark, okul anketi, servis, ürün denetimi, spor, hava.
Dil: "... olduğu bilindiğine göre ... olma olasılığı kaçtır?" $P(A)$, $P(B)$ serbest; $P(A\mid B)$, $P(A\cap B)$, $\cap$, $\cup$, küme ve Venn YOK, sözle yaz. "İadesiz" yerine "çekilen top torbaya geri atılmadan". Toplar, kartlar "renkleri dışında özdeş". Zar "hilesiz", para "hilesiz"; seçim "rastgele".
YOK: Bayes teoremi ve ters yönde sorma (ağaçta SONUÇ biliniyorken NEDENİN olasılığını sormak: "geciktiği biliniyor, servisle gelmiş olma olasılığı", "ürün bozuk, A makinesinden olma olasılığı"); hastalık testi; binom olasılık formülü; bağımsızlık için formül ezberi sorma; koşullu göreli SIKLIK sorusu (10.2.1'de var; burada rastgele seçilen kişi ve olasılık sorulur). İki yönlü tabloda satıra ya da sütuna göre koşul serbest.
Hatalar: örnek uzayı daraltmama (bütün kişilere bölme); koşul ile isteneni yer değiştirme; iki olayın birlikte olma olasılığını koşullu olasılık sanma; ikinci çekilişte toplamı ya da rengi azaltmama; sırayı unutup yolu bir kez sayma; dallar boyunca çarpmak yerine toplama; bağımsız ile ayrık olayı karıştırma; "en az bir"de tümleyeni unutma; iki zarda $(2,4)$ ile $(4,2)$'yi bir sayma.
- K1 | z 1,1,1,1,1 | Örnek uzayı daraltma, tek adım, beş ayrı kurgu: bir zar; numaralı kart; iki yönlü tablodan satır koşulu; çark; iki paranın listesi.
- K2 | z 1,1,1 | İadesiz/iadeli ikinci çekiliş: birincinin rengi bilinirken ikincinin olasılığı; ağaçta eksik dal; bağımlı-bağımsız ayrımını durumdan tanıma.
- K3 | z 2,2,2 | İki zar ya da iki seçim listesinde koşul: toplam biliniyorken; en az biri biliniyorken; sayıların farkı ya da çarpımı koşulu.
- K4 | z 2,2,2 | İki yönlü tablo: eksik hücreyi verilen koşullu olasılıktan bulma; aynı tabloda iki koşullu olasılığı karşılaştırma; bağımsız olması için hücrenin kaç olması gerektiği.
- K5 | z 2,2,2 | Ağaç şeması: iki yoldan aynı sonuca ulaşma; torbaya top EKLENEREK ikinci çekiliş; hava/ulaşım gibi iki aşamalı durum (ileri yönde soru).
- K6 | z 2,2,2 | Bağımsızlık: zarda iki olayın bağımsızlığını sayarak denetleme; bağımsız iki atışta tam birinin isabeti; hatalı bir öğrenci yorumundaki yanlış.
- K7 | z 3,3,3,3 | Çok adımlı: top sayısı bilinmeyen torba (kolay denklem); sonucu görülünce kural değişen oyun; üç aşamalı çekiliş; iki koşulu birlikte sağlayan tablo.
## HARMAN 1: 6 soru | z 1,2,2,2,3,3 | `konu` "10.7.1", tip "HK1" ... "HK6"
Ayrıca `konular`: kullanılan bütün konu kimlikleri (ilki "10.7.1", en az 2). Her biri bir kez: 10.3.1 (bölen/asal kartlar), 10.3.3 (bölünebilme koşulu), 10.5.1 (seçimleri sayarak koşullu olasılık), 10.5.1 (sıralama), 10.4.2 ya da 10.4.6 (koşulu sağlayan tam sayılar arasından seçim), 10.6.1 (koordinat düzleminde işaretli noktalardan seçim). 10.2.1 kullanma. 10.6.2 (eğim, doğru denklemi) kullanma.
## 10.5.2 Algoritmik yapı (4 soru, İKİNCİ TUR: ZATEN VAR'dakilerden yeni kurgu; `konu` "10.5.2", `konular` yazma)
Dil: "x sayısını al", "T ← 0", "n > 0 olduğu sürece tekrarla:", "Eğer ... ise", "değilse". Adımları köke yazma, şekle koy ("kod" ya da "akis"); $\leftarrow$ kullanılan kökte açıkla ("$\leftarrow$ : sağdaki değer soldakine yazılır"). Programlama dili sözcüğü, Öklid, kalbur, ikilik sistem, özyineleme YOK. Her algoritmayı Python'da gerçekten çalıştır; en çok 5-6 tur.
- C1 | z 1,2,2,3 | Dört ayrı kurgu: fonksiyon değerini adım adım bulma; koşullu tarama ile sayma; iki algoritmanın hangi girişlerde aynı çıktıyı verdiği; yanlış çalışan algoritmada hangi adımın nasıl değişmesi gerektiği.
## HARMAN 2: 10 soru | z 1,1,1,2,2,2,2,2,3,3 | tip "H1" ... "H10"
Algoritma, olasılık ve 10.6.2 KULLANILMAZ. Her soru EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` asıl konunun kimliği; `konular`: kullanılan BÜTÜN konu kimlikleri (en az 2). Asıl konular, her biri bir kez: 10.1.1, 10.1.2, 10.1.3, 10.1.4, 10.3.1, 10.3.2, 10.4.2, 10.4.4, 10.4.5, 10.5.1.
"""+KB+SAY)}

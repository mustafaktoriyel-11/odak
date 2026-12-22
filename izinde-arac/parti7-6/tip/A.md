# Tip listesi A: 7. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 24'ünde şekil, grafik ya da tablo olsun.
SINIR (hepsi): denklem ve eşitsizlik birinci dereceden ve TEK bilinmeyenli: $ax+b=c$, $ax+b=cx+d$, $ax+b<cx+d$; parantez ve kolay rasyonel katsayı olabilir. Üslü harf, iki bilinmeyen, mutlak değer, harf paydada, bileşik eşitsizlik ($2<x<5$ biçiminde çözüm), eşitsizliğin çözümünü sayı doğrusunda gösterme, koordinat ikilisi, doğru grafiği/eğim, Pisagor, benzerlik, daire ve yamuk alanı, ispat, algoritma YOK. Alan sorusunda kenarlardan biri SAYI olsun.
Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun. Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın. Uzunluk ölçüsünü şekle değil köke yaz (|AB|=10 cm).
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. Alakasız hikâye olmasın.
- Kök tek başına okunduğunda belirsiz kalmasın. Günlük hayat durumunda orantılılığın dayanağını söyle ("hep aynı hızla", "her kilogramı aynı ücret").
- ZATEN VAR listesindeki soruların durumunu ve düşünme yolunu tekrarlama.
- Harfin neyi gösterdiğini kökte açıkça yaz ("$x$ TL", "$n$ sayfa"). Miktar, uzunluk, kişi sayısı gerçekçi ve pozitif çıksın; kişi/nesne sayısı tam sayı olsun.
- "zorluk" alanına 1-3 sayısı, "konular" alanına kimlik listesi yazılır; ikisini karıştırma.
- Denklemi kuran kökte ilişki tek anlamlı olsun ("$3$ katından $5$ eksik" ile "$5$ eksiğinin $3$ katı" karışmasın). Cevabı şıkları tek tek deneyerek hemen bulunmasın: ara miktarı ya da farkı da sor.
- Her denklem sorusunda cevabı asıl duruma geri koyarak Python'da denetle; "en az/en çok" sorularında sınır değeri ve bir komşusunu da dene.
- Yaş, para, yol, kalem-defter kalıplarına yığılma: her bağlam en çok 2 kez.

## 7.7.2 Birinci dereceden bir bilinmeyenli denklem ve eşitsizlik problemleri
İçerik: problemdeki nicelikleri belirleme, birini harfle, öbürlerini ona bağlı yazma; ilişkiyi denklem ya da eşitsizlik olarak kurma; eşitliğin korunumuyla ya da geriye doğru çalışarak çözme; çözümü duruma göre yorumlama ve denetleme; tek değer / her değer / hiçbir değer için doğru olan eşitlikler; eşitsizliğin iki yanı negatif sayıyla çarpılınca ya da bölününce yönün değişmesi; "en az, en çok, fazla, geçmez" sözlerini $\ge, \le, >, <$ ile anlatma. Hatalar: terimi öbür yana işaretini değiştirmeden geçirme; parantezi yalnız ilk terimle çarpma; iki yandan yalnız birine işlem yapma; bilinmeyeni bulup istenen başka niceliği vermeme; "en az"ı $\le$ yazma; negatifle bölünce yönü değiştirmeme; tam sayı gereken yerde yanlış yöne yuvarlama.
- K1 | z 1,1,2 | Denklem kurma: duruma uygun denklem hangisidir (çözme istenmez).
- K2 | z 1,2,2,2 | Eşitliğin korunumu: terazi ("terazi") ya da işlem adımları; hangi işlem eşitliği korur, hangi kutu çıkarılabilir.
- K3 | z 1,1,2,2 | Denklem çözme: iki yanda bilinmeyen, parantez, kesirli ya da ondalık katsayı, negatif çözüm.
- K4 | z 1,2,2,2,3,3 | Denklemle problem: toplam/fark, iki tarifenin eşitlendiği yer, dağıtım, karışık sayım, kalan parça.
- K5 | z 1,2,2 | Öğrenci çözümünde YANLIŞ adımı bulma ya da adımın gerekçesi (hatalı adım tek ve kesin).
- K6 | z 1,2,3 | Tek değer, her değer ya da hiçbir değer için doğru olan eşitlik; eksik sayıyı buna göre seçme.
- K7 | z 1,2,2 | Şekilde (dikdörtgen, üçgen, açı, şerit) ölçüler harfliyken denklem kurup istenen uzunluğu/açıyı bulma.
- L1 | z 1,1,2,2 | Eşitsizlik kurma: "en az, en çok, geçmez, fazla" sözünü simgeye çevirme; sınır değerin dahil olup olmadığı.
- L2 | z 1,1,2,2 | Eşitsizlik çözme: iki yanda bilinmeyen; negatifle çarpma/bölmede yön; çözüme giren/girmeyen değer.
- L3 | z 1,2,2,2,3,3 | Eşitsizlikle problem: en az/en çok kaç; bütçe, kapasite, hedef puan, iki seçenekten hangisinin ne zaman kazançlı olduğu.
- L4 | z 1,2,3,3 | Denklem ile eşitsizliği birlikte yorumlama; öğrencinin "yön değişir" ya da "sınır dahil" iddiasını değerlendirme; tablodan karar.
## Harman: 12 soru | z 1,1,2,2,2,2,2,2,2,3,3,3 |
Her soru denklem ya da eşitsizliği (7.7.2) daha önce işlenmiş EN AZ BİR konuyla tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H1" ... "H12"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (içinde "7.7.2" her zaman var). Hepsinde ASIL konu GEOMETRİ olsun, şu kimliklerden: 7.2.2 prizma ayrıt toplamı/yüzey alanı; 7.2.4 hacim; 7.2.5 hacim-sıvı ölçüleri; 7.2.6 alan-hacim problemi; 7.4.1 yansıma (yansıyan kenarlar/açılar eşit); 7.4.2 orta dikme, açıortay (harfli açı); 7.5.1 kenarortay, açıortay, yükseklik; 7.5.2 kenarortay inşası. Her kimlik en çok 2 kez. Üçgende ağırlık merkezi 2:1 ve açıortay teoremi YOK.

## ZATEN VAR (bunlara benzer yazma)
- (harman) Ayrıtı $2$ cm olan küpün hacminin, ayrıtı $6$ cm olan küpün hacmine oranı kaçtır?
- (harman) Bir sürahide $2$ dm$^3$, bir şişede $800$ mL su vardır. Sürahideki su miktarının şişedeki su miktarına oranı kaçtır?
- (harman) Daire grafiği, bir okuldaki öğrencilerin seçtiği kulüpleri göstermektedir. Resim kulübünü seçenlerin sayısının spor kulübünü seçenlerin sayısına oranı kaçtır?
- (harman) Sayı doğrusundaki A noktasına karşılık gelen sayının mutlak değerinin, B noktasına karşılık gelen sayının mutlak değerine oranı kaçtır?
- (harman) Şekilde $m(\widehat{AOB})=150^\circ$'dir. [OC ışını AOB açısını, $m(\widehat{AOC})$ ölçüsünün $m(\widehat{COB})$ ölçüsüne oranı $\dfrac23$ olacak biçimde ayırıyor. [OD, A
- (harman) Deniz'in iki sınavdan aldığı puanların aritmetik ortalaması $70$'tir. Birinci puanının ikinci puanına oranı $\dfrac34$ olduğuna göre ikinci sınavdan kaç puan almıştır?
- (harman) Bir kumaşın ücreti uzunluğuyla orantılıdır. Bu kumaşın $2\dfrac12$ metresi $180$ TL olduğuna göre $0{,}75$ metresi kaç TL'dir?
- (harman) Taban ayrıtları $30$ cm ve $20$ cm olan dikdörtgenler prizması biçimindeki boş kaba, hep aynı hızla akan bir musluktan su dolduruluyor. Grafik su yüksekliğini gösteriyor.
- (harman) Şekildeki kare prizmanın taban ayrıtı $4$ cm, yüksekliği $8$ cm'dir. Ayrıtı $4$ cm olan bir küpün yüzey alanının bu prizmanın yüzey alanına oranı kaçtır?
- (harman) Tabloda altı ölçümün sonuçları verilmiştir. Bu verilerin ortancası kaçtır?
- (harman) Tabanı $12$ cm $\times$ $10$ cm olan bir kapta su yüksekliği $8$ cm'dir. Bu suyun bir kısmı, tabanı $8$ cm $\times$ $8$ cm olan boş kaba aktarılıyor. Aktarmadan sonra bir
- (harman) ABC üçgeninde [AH] yükseklik, [AD] kenarortaydır; H ve D noktaları [BC] üzerindedir. $|BC|=15$ cm, $|BH|$ uzunluğunun $|HC|$ uzunluğuna oranı $\dfrac23$ ve ABC'nin alanı 
- (harman) Şekildeki yapıda her küpün altı doludur ve görünmeyen başka sütun yoktur. Yapıdaki küplerden biri rastgele seçiliyor. Seçilen küpün zemine değmeyen bir küp olma olasılığı
- (harman) Eş küplerden yapılan bir yapının üstten görünümünde karelerdeki sayılar sütunlardaki küp sayısıdır; alt kenar öndür. Önden görünümdeki kare sayısının toplam küp sayısına 
- (harman) Şekildeki kapalı kutunun bütün yüzeyini boyamak için $47$ g boya gidiyor. Aynı kalınlıkta boyayla ayrıtı $6$ cm olan bir küpün bütün yüzeyi boyanırsa kaç gram boya gider?
- (harman) Şekildeki prizmanın bütün yüzeyi boyanıp prizma ayrıtı $1$ cm olan küplere ayrılıyor. Rastgele seçilen bir küçük küpün tam iki yüzünün boyalı olma olasılığı kaçtır?
- (harman) Şekildeki yapı ayrıtı $2$ cm olan eş küplerden, içi dolu aynı malzemeden yapılmıştır; malzemenin her $1$ cm$^3$'ü $3$ gramdır. Yapının kütlesi kaç gramdır? (Görünmeyen sü
- (harman) Şekildeki koli, ayrıtları $8$ cm, $6$ cm ve $5$ cm olan sabun kutularıyla boşluksuz dolduruluyor. Bu kutuların her $16$ tanesi $1{,}2$ kg'dır. Kolideki sabun kutularının 
- (harman) Şekildeki boş akvaryuma hep aynı hızla dakikada $750$ mL su akıtılıyor. Akvaryumun $\dfrac45$'i kaç dakikada dolar? ($1$ mL $=1$ cm$^3$)
- (harman) Şekildeki kutu ağzına kadar meyve suyu doludur. Bir şişede ise $1{,}2$ L meyve suyu vardır. Kutudaki meyve suyu miktarının şişedekine oranı kaçtır?
- (harman) Taban ayrıtı $1{,}5$ dm olan kare prizma biçimindeki bir kutunun dört yan yüzünün alanları toplamı $12$ dm$^2$'dir. Bu kutunun hacmi kaç dm$^3$'tür?
- (harman) Kareli zeminde d doğrusunun sağındaki P, R, S, T, U noktalarından biri rastgele seçiliyor. Seçilen noktanın, soldaki K, L, M noktalarından birinin d'ye göre yansıması olm
- (harman) Şekilde d doğrusu $[AB]$'nin orta dikmesidir ve C noktası d üzerindedir. $|AB|=12$ cm ve $|CA|$ uzunluğunun $|AB|$ uzunluğuna oranı $\dfrac56$'dır. ABC üçgeninin çevresi 
- (harman) Şekilde D, O, A noktaları doğrusaldır. $m(\widehat{AOB})$ ölçüsünün $m(\widehat{BOD})$ ölçüsüne oranı $\dfrac45$'tir. $[OC$ ışını AOB açısının açıortayı olduğuna göre $m(
- (harman) Şekildeki ABC üçgeninde A, B ve C açılarının ölçüleri sırasıyla $4$, $2$ ve $3$ sayılarıyla orantılıdır. $[AH]$ yükseklik olduğuna göre $m(\widehat{BAH})$ kaç derecedir?
- (harman) ABC üçgeninde $|BC|=8{,}6$ cm'dir. $[BC]$'ye ait kenarortayı çizmek için B ve C merkezli, eş yarıçaplı yaylar iki noktada kesiştirilip $[BC]$'nin orta noktası bulunacaktı
- (harman) Bir koroda kız öğrenci sayısının erkek öğrenci sayısına oranı $\dfrac35$'tir. Korodan rastgele seçilen bir öğrencinin kız olma olasılığı kaçtır?
- (harman) Tablodaki torbalarda toplar renkleri dışında özdeştir. II. torbadan rastgele mavi top çekme olasılığı I. torbadakine eşittir. II. torbada kaç mavi top vardır?
- (harman) Nokta grafiği $8$ öğrencinin çözdüğü bulmaca sayılarını gösteriyor. Rastgele seçilen bir öğrencinin, grubun aritmetik ortalamasından FAZLA bulmaca çözmüş olma olasılığı k
- (harman) Sütun grafiği bir fidanlıkta beş günde dikilen fidan sayılarını gösteriyor. Bu verilerin aritmetik ortalamasının ortancasına oranı kaçtır?
- (harman) Tablodaki sayılar özdeş kartlara yazılıp bir kart rastgele çekiliyor. Çekilen sayının $-0{,}7$'den büyük ve $0{,}\overline{6}$'dan küçük olma olasılığı kaçtır?
- (harman) Tabloda bir yaylada dört sabah ölçülen sıcaklıkların üçü verilmiştir. Dört sıcaklığın aritmetik ortalaması $0{,}5^\circ$C olduğuna göre dördüncü sabah sıcaklık kaç derece
- (harman) Şekildeki dikdörtgenler prizmasının bütün ayrıtlarının uzunlukları toplamı kaç santimetredir? (Ayrıt uzunlukları santimetredir.)
- (harman) Açınımı verilen dikdörtgenler prizması biçiminde, üstü açık bir kutu yapılacaktır. Ölçüleri $5$ cm ve $2$ cm olan yüzlerden biri kutunun üstü olduğu için kesilip atılıyor
- (harman) Şekildeki dikdörtgenler prizmasının hacmi kaç santimetreküptür? (Ayrıt uzunlukları santimetredir.)
- (harman) Tabloda ayrıt uzunlukları santimetre olarak verilen A ve B kutuları dikdörtgenler prizmasıdır. A kutusunun hacmi B kutusununkinden kaç santimetreküp fazladır? ($x>1$)
- (harman) Tabanının kenarları $20$ cm ve $10$ cm olan dikdörtgenler prizması biçimindeki kapta $(x+5)$ cm yüksekliğinde su vardır. Kaptan $600$ mL su boşaltılırsa kapta kaç litre s
- (harman) Şekilde ABC üçgeninin d doğrusuna göre yansıması A'B'C' üçgenidir. $|AB|=(x+2)$ cm, $|BC|=5$ cm ve $|AC|=(x+4)$ cm olduğuna göre A'B'C' üçgeninin çevresi kaç santimetredi
- (harman) A noktası d doğrusuna $(2x-1)$ cm, B noktası ise $4$ cm uzaklıktadır. A' ve B', bu noktaların d doğrusuna göre yansımalarıdır. $|AA'|+|BB'|$ toplamı kaç santimetredir? ($
- (harman) Şekilde d doğrusu [AB] doğru parçasının orta dikmesidir ve P noktası d üzerindedir. $|PA|=(3x-2)$ cm, $|AB|=8$ cm olduğuna göre PAB üçgeninin çevresi kaç santimetredir? (
- (harman) Şekilde A, O ve D noktaları aynı doğru üzerindedir. [OC, AOB açısının açıortayıdır ve AOC açısının ölçüsü $(2x+10)^\circ$'dir. Buna göre BOD açısının ölçüsü kaç derecedir
- (harman) ABC üçgeninde [AD] kenarortaydır. $|AB|=7$ cm, $|AC|=5$ cm ve $|BD|=(x+3)$ cm olduğuna göre ABC üçgeninin çevresi kaç santimetredir?
- (harman) ABC üçgeninde [AH] yükseklik, [AD] kenarortaydır. $|AH|=8$ cm, $|BH|=(x+5)$ cm ve $|HC|=(x-1)$ cm'dir. H noktası [BC] üzerinde olduğuna göre ABD üçgeninin alanı kaç santi
- (harman) Pergel ve cetvelle ABC üçgeninde [AC]'nin orta dikmesi çizilerek orta noktası M bulunuyor ve B ile M birleştiriliyor. $|AB|=(2x+3)$ cm, $|BC|=(x+1)$ cm'dir. ABM üçgeninin
- (harman) $(12x+24)$ metrelik bir halatın önce $\dfrac13$'ü, sonra kalan kısmının $\dfrac14$'ü kesiliyor. Geriye kaç metre halat kalır?
- (harman) Tabloda bir kantinde dört günde satılan sandviç sayıları verilmiştir. Günlük ortalama satış sayısı aşağıdakilerden hangisidir? ($x>1$)
- (harman) Bir kavanozdaki yeşil bilyelerin sayısının sarı bilyelerin sayısına oranı $\dfrac35$'tir ve $k$ pozitif tam sayı olmak üzere $3k$ yeşil bilye vardır. Kavanoza $6$ sarı bi
- (harman) İki taksi durağının tarifesi tablodadır. A durağıyla her biri $4$ km olan iki ayrı yolculuk yapmak, B durağıyla $8$ km'lik tek yolculuk yapmaktan kaç TL daha pahalıdır?
- (harman) Sayı doğrusunda $A$, $B$, $C$ ve $D$ noktaları gösterilmiştir. Bu noktalardan hangisinin mutlak değeri en büyüktür?
- (harman) $a<0<b$, $|a|=\dfrac34$ ve $|b|=\dfrac52$ olduğuna göre $b-a$ kaçtır?
- (harman) Aşağıdaki sayılardan hangisi $0{,}\overline{6}$'dan büyük, $0{,}7$'den küçüktür?
- (harman) $a=-0{,}\overline{6}$ ve $b=1{,}\overline{3}$ olduğuna göre $|a|+|b|$ kaçtır?
- (harman) $a=-\dfrac34$, $b=-0{,}8$, $c=\left|-0{,}7\right|$ ve $d=-\dfrac58$ sayılarının küçükten büyüğe doğru sıralaması aşağıdakilerden hangisidir?
- (harman) $A=-\dfrac79$, $B=-0{,}7\overline{8}$ ve $C=-0{,}\overline{78}$ sayılarının büyükten küçüğe doğru sıralaması aşağıdakilerden hangisidir?
- (harman) Aynı uzunlukta üç ipten Ali birinin $\dfrac38$'ünü, Ece $0{,}35$'ini, Can $\dfrac25$'ini kullanıyor. En çok kullanan ile en az kullanan arasındaki fark, bir ipin uzunluğu
- (harman) Bir kentte sabah hava sıcaklığı $-3{,}5^\circ$C'tir. Öğlene kadar sıcaklık $\dfrac92$ derece artmış, akşama kadar da $6{,}25$ derece düşmüştür. Akşamki sıcaklık kaç derec
- (harman) Bir öğrenci dört gün boyunca sırasıyla $\dfrac34$, $1{,}5$, $2\dfrac34$ ve $3$ saat kitap okumuştur. Günlük ortalama okuma süresi kaç saattir?
- (harman) Grafikte bir ailenin aylık $7\,200$ TL'lik bütçesinin dağılımı merkez açılarıyla gösterilmiştir. Kira ve yiyecek dışında kalan paranın $\dfrac38$'i ulaşıma ayrılırsa ulaş
- (harman) Elif'in $144$ TL parası vardır. Önce parasının $0{,}\overline{3}$'ü ile bir kitap, sonra kalan parasının $\dfrac38$'i ile bir defter alıyor. Elif'in geriye kaç TL parası 
- (harman) Taban ayrıtları $2{,}5$ cm ve $4$ cm, yüksekliği $6$ cm olan bir dikdörtgenler prizması ile taban ayrıtları $5$ cm ve $1{,}5$ cm olan bir başka dikdörtgenler prizmasının 
- (harman) Şekildeki dikdörtgenler prizması biçimindeki akvaryumun yarısı su doludur. Boş kısım, $1{,}5$ litrelik bir sürahi her defasında tam doldurularak suyla doldurulacaktır. Sü
- (harman) Açınımı verilen kapalı dikdörtgenler prizması biçimindeki kutunun bütün yüzeyine her $1$ cm$^2$ için $0{,}3$ gram boya sürülecektir. Bu kutu için toplam kaç gram boya ger
- (harman) Şekildeki yapı, ayrıtı $3$ cm olan eş küplerden oluşmuştur. Bu yapının hacmi kaç cm$^3$'tür? (Her küpün altı doludur; arkada görünmeyen başka sütun yoktur.)
- (harman) Üstten görünümü verilen yapı, ayrıtı $2$ cm olan $10$ eş küpten oluşmuştur. Kareler üzerindeki sayılar, o sütundaki küp sayısını göstermektedir. Zemine değen yüzler dahil
- (harman) Ayrıtı $24$ cm olan küp biçimindeki bir kap, yüksekliğinin $\dfrac34$'üne kadar su ile doludur. Bu su, tabanı $36$ cm $\times$ $32$ cm olan dikdörtgenler prizması biçimin
- (harman) Ayrıtı $6$ cm olan bir küp, bir yüzüne paralel iki kesikle $3$ eş dikdörtgenler prizmasına ayrılıyor. Parçaların yüzey alanları toplamı, küpün yüzey alanından kaç cm$^2$ 
- (harman) Grafikte $10$ öğrencinin bir ayda okuduğu kitap sayıları gösterilmiştir. Bu verilerin aritmetik ortalaması ile ortancası arasındaki fark kaçtır?
- (harman) Grafikte bir öğrencinin beş gün boyunca ders çalıştığı süreler saat olarak gösterilmiştir. Bu verilerin ortalama mutlak sapması kaç saattir?
- (harman) Sayı doğrusundaki $K$ noktasının $0{,}5$ noktasına göre simetriği $L$'dir. $L$'ye karşılık gelen sayının mutlak değeri kaçtır?
- (harman) $|a|=1{,}5$, $|b|=\dfrac{12}{5}$ ve $a<b$ olduğuna göre $a+b$ toplamının alabileceği değerlerin toplamı kaçtır?
- (harman) $[AB]$ doğru parçasının orta dikmesi sayı doğrusunu şekildeki $M$ noktasında kesiyor. $C$ noktası $B$'ye $\dfrac12$ birim uzaklıktadır ve $C$'nin mutlak değeri $B$'ninkin
- (harman) $a=-2{,}1\overline{6}$ sayısının mutlak değeri aşağıdakilerden hangisine eşittir?
- (harman) $0{,}\overline{5}+\dfrac16$ toplamının ondalık gösterimi aşağıdakilerden hangisidir?
- (harman) Tabloda bir yayladaki dört sabahın sıcaklıkları verilmiştir. En soğuk sabah hangi gündür?
- (harman) Payı bir tam sayı, paydası $4$ olan kesirlerden kaç tanesi $-1{,}\overline{3}$ ile $0{,}6$ arasındadır? (Sadeleşebilen kesirler de sayılacaktır.)
- (harman) $a=-\dfrac56$ sayısının sayı doğrusunda $-1$ noktasına göre simetriği $b$, $b$'nin $0$ noktasına göre simetriği $c$'dir. $d=1{,}1$ olduğuna göre doğru sıralama hangisidir
- (harman) Tabloda bir göletteki su seviyesinin dört aydaki değişimi verilmiştir. Artış $+$, azalış $-$ ile gösterilmiştir. Nisan sonunda seviye $8{,}3$ dm olduğuna göre ocak başınd
- (harman) $5\dfrac13$ litre sütün $\dfrac14$'ü muhallebiye ayrılıyor. Kalan süt, her biri $0{,}\overline{6}$ litre alan bardaklara dolduruluyor. Kaç bardak tam dolar?
- (harman) Bir böcek sayı doğrusunda $0$'dan başlayıp $2\dfrac34$ birim sağa, sonra $5{,}5$ birim sola, sonra da bir miktar sağa ya da sola gidiyor. Toplam $12{,}5$ birim yol alıp n
- (harman) Taban ayrıtları $2\dfrac12$ dm ve $1{,}6$ dm olan dikdörtgenler prizması biçimindeki kutunun hacmi $6$ dm$^3$'tür. Kutunun yüksekliği, uzun taban ayrıtından kaç dm kısadı
- (harman) Üstten görünümü verilen yapı, ayrıtı $2$ cm olan eş küplerden oluşuyor. Yapıyı döndürmeden içine alabilen en küçük dikdörtgenler prizması biçimindeki kutunun iç hacmi kaç
- (harman) Ayrıtı $1$ cm olan $12$ küpün tamamı kullanılarak içi dolu farklı dikdörtgenler prizmaları yapılıyor. Bu prizmaların yüzey alanlarından en büyüğü ile en küçüğü arasındaki
- (harman) Şekildeki dikdörtgenler prizması biçimindeki kapalı kutunun dış yüzeyinin $\dfrac14$'ü etiketle kaplıdır. Etiketsiz kısmın alanı kaç dm$^2$'dir?
- (harman) Şekildeki odanın dört duvarı ve tavanı boyanacaktır. Kapı ile pencereler toplam $4{,}2$ m$^2$'dir ve boyanmayacaktır. $1$ litre boya $7$ m$^2$ yer boyadığına göre kaç lit
- (harman) Ayrıtları $6$ cm, $4$ cm ve $2\dfrac12$ cm olan dikdörtgenler prizması biçimindeki kutu, ayrıtı $\dfrac12$ cm olan küp şekerlerle boşluk kalmadan dolduruluyor. Kutuya kaç
- (harman) Şekildeki kapta su yüksekliği $5$ cm'dir. Kabın tabanına ayrıtı $6$ cm olan içi dolu bir metal küp bırakılıyor. Su taşmadığına göre suyun yeni yüksekliği kaç cm olur?
- (harman) Şekildeki boş kaba, dakikada $1\dfrac14$ litre su akıtan bir musluk $18$ dakika açık bırakılıyor. Kapta su yüksekliği kaç cm olur?
- (harman) İç ayrıtları $20$ cm, $16$ cm ve $10$ cm olan dikdörtgenler prizması biçimindeki kap ağzına kadar su doludur. Bu suyun tamamı, iç ayrıtı $15$ cm olan küp biçimindeki boş 
- (harman) Yüzey alanı $216$ cm$^2$ olan bir küple aynı hacimde, taban ayrıtları $4$ cm ve $9$ cm olan kapalı bir dikdörtgenler prizması yapılıyor. İki cismin yüzey alanları arasınd
- (harman) Şekildeki dikdörtgen kartonun köşelerinden eş kareler kesiliyor ve kenarlar kesik çizgilerden katlanarak üstü açık bir kutu yapılıyor. Kutunun hacmi kaç cm$^3$'tür?
- (harman) Tabloda dört öğrencinin bir soruyu çözme süreleri verilmiştir. Bu sürelerin ortancası kaç dakikadır?
- (harman) Tabanlarının her biri $20$ cm$^2$ olan dört dikdörtgenler prizması biçimindeki kutunun yükseklikleri grafikte verilmiştir. Kutuların hacimlerinin aritmetik ortalaması kaç
- (harman) Grafik bir sporcunun ilk dört gün yüzdüğü mesafeleri gösteriyor. Beş günlük ortalamanın $2{,}5$ km olması için beşinci gün kaç km yüzmelidir?
- (harman) Tablodaki dört ölçüme bir beşinci ölçüm eklenince aritmetik ortalama $-0{,}5$ oluyor. Beş ölçümün ortalama mutlak sapması kaçtır?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Bir koroda kız sayısının erkek sayısına oranı $\\dfrac53$'tür ve koroda $48$ kişi vardır. Kızların sayısı değişmeden bu oranın $\\dfrac54$ olması için koroya kaç erkek katılmalıdır?", "o": ["$6$", "$1$", "$12$", "$24$"], "dogru": "$6$", "hata": ["DOĞRU", "Oranlardaki $3$ ile $4$'ün farkını kişi sayısı sanır.", "Kız ve erkek sayısını eşitleyecek kadar erkek ekler.", "Yeni erkek sayısını katılan erkek sayısı sanır."], "a": "$48\\div8=6$; $30$ kız, $18$ erkek vardır. Oran $\\dfrac54$ iken $30$ kız için $24$ erkek gerekir. $24-18=6$ erkek katılmalıdır."}
{"s": "Tabloda açılış ücreti olan ve her kilometre için aynı ücreti alan bir tarife verilmiştir. Yeni tarifede ücret yolla orantılı olacak ve $10$ km'lik yolculuğun ücreti değişmeyecektir. Yeni tarifede $1$ km kaç TL olmalıdır?", "o": ["$19$", "$17$", "$15$", "$12{,}5$"], "dogru": "$17$", "hata": ["$10$ km'nin eski ücretine açılış ücretini bir kez daha ekler.", "DOĞRU", "Açılış ücretini kaldırıp eski kilometre ücretini aynen kullanır.", "$7$ km'nin ücretini $10$ km'nin ücreti sanır."], "a": "$4$ km fark $60$ TL olduğundan $1$ km $15$ TL, açılış $65-45=20$ TL'dir. $10$ km $170$ TL tutar; orantılı tarifede $1$ km $170\\div10=17$ TL olur."}
{"s": "$A$ makinesi her $12$ dakikada, $B$ makinesi her $18$ dakikada bir sinyal verir. Belirli bir anda $A$'nın son sinyalinin üzerinden $4$ dakika, $B$'nin son sinyalinin üzerinden $10$ dakika geçmiştir. Bu andan itibaren $100$ dakika içinde ($100.$ dakika dahil) iki makine kaç kez aynı anda sinyal verir?", "o": ["4", "3", "2", "5"], "dogru": "3", "hata": ["$100\\div36$ sonucunu yukarı yuvarlayıp ($3$) başlangıç anını da ekleyerek $4$ bulur.", "DOĞRU", "İlk ortak sinyali ($8.$ dakika) atlar, yalnız $36$'nın katlarını ($36$ ve $72$) sayar.", "Yalnız $B$ makinesine bakar ($100\\div18$ işleminin tam kısmı $5$)."], "a": "$A$ $12-4=8$, $B$ $18-10=8$ dakika sonra sinyal verir; ilk ortak sinyal $8.$ dakikadadır. Sonra ortak sinyaller $12$ ve $18$'in en küçük ortak katı olan $36$ dakikada bir gelir: $8,\\ 44,\\ 80$ ($116>100$). Toplam $3$ kez."}

SEC=('10-0492','10-0454','8-0134')
G=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler ve grafikler kuralla birebir uyuşsun. Grafikte okunacak noktalar tam sayı koordinatlı olsun, `nokta` ile işaretlensin. Uzunluk ölçüsünü şekle değil KÖKE yaz ($|AB|=10$ cm). Dar açı dar, geniş açı geniş çizilsin.
- Her yanlış şıkkın değerini hata cümlesinden yeniden hesapla; hata cümlesi tam o değeri versin. Hiçbir yanlış şık başka yoldan doğru olmasın.
- Aynı tipteki sorular farklı düşünme istesin; iki soru aynı fonksiyona, aynı sayılara, aynı bağlama ya da aynı numaraya dayanmasın. "ZATEN VAR" listesindeki kalıpları sayı değiştirerek YAZMA.
- Verilen ölçüler mümkün olsun (üçgen eşitsizliği, alan sınırı); modelde negatif ya da saçma değer çıkmasın.
- Kök tek başına belirsiz kalmasın: tanım kümesi, değer kümesi, uçların dahil olup olmadığı yazılsın. Tanım kümesi verilmezse "en geniş tanım kümesinde" de.
- Kökler birbirinin aynı cümlesiyle başlamasın; süs olsun diye şekil ya da tablo koyma, şekil soruda KULLANILSIN.
- Rasyonel/karekök çizimi "koor" içinde "egri": {"f":"2*(x-1)**0.5+1","x1":1,"x2":10}; rasyonelde iki kol AYRI eğri ({"f":"2/(x-1)+3","x1":-6,"x2":0.95} ve {"f":"2/(x-1)+3","x1":1.05,"x2":8}) + "tekrenk":true; yaklaştığı doğrular `kesik`. Fonksiyon adını kökte işaretli noktalarla ayırt ettir, eğrinin rengiyle değil.
- `zorluk` sayı (1-3), `konular` kimlik listesi: ikisini karıştırma.
- Çalışma dosyaların yalnız sana verilen klasörde dursun; başka yazarın klasörüne dokunma.
'''
YOK=r'''diskriminant, kök formülü, kökler toplamı/çarpımı, $-\dfrac{b}{2a}$ formülü, $ax^2+bx+c$'yi çarpanlara ayırma (iki kare farkı ve tam kare serbest), polinom, bileşke fonksiyon ve $f(f^{-1}(x))$, limit, türev, logaritma, olasılık, "mod" yazımı, analitik uzaklık formülü, "asimptot" sözcüğü ("yaklaştığı ama kesmediği doğru" de)'''
D=r'''Fonksiyonlar yalnız $a\cdot f(x\pm r)\pm k$ biçiminde: $\sqrt{r-x}$, $\sqrt{ax+b}$ ($a\ne1$), $\dfrac1{x^2}$, $\dfrac{ax+b}{cx+d}$ YOK.
'''
L={
'A':(['10.4.6','harman'],'# Tip listesi A: 10. sınıf, 52 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 26 soruda şekil ya da tablo olsun.\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi kullanılır. YOK: '+YOK+'.\n'+D+G+r"""
## 10.4.6 Fonksiyonlarla denklem ve eşitsizlik problemleri (30 soru, İKİNCİ TUR: ZATEN VAR'dakilerden yeni kurgu)
Var: problemi doğrusal, karesel, karekök ya da rasyonel fonksiyona çevirme; $f(x)=c$, $f(x)=g(x)$, $f(x)<g(x)$ çözümünü grafikten ve cebirle bulma; ikinci derece denklemde KOLAY tam kareye tamamlama; $(x-p)(x-q)<0$ biçiminde verilen çarpımda işaret tablosu; bulunan değerin bağlama uygunluğu; çözümü başka temsille doğrulama. Cebirde en çok ikinci derece; köklü denklemde yabancı kök denetlenir; rasyonel eşitsizlik yalnız paydanın işareti belli bölgede (ör. $x>0$).
Hatalar: eşitsizliği negatifle çarpınca yön çevirmeme; $(x-3)^2<16$'da yalnız $x<7$; kökler arası/dışı karıştırma; paydanın işaretine bakmadan çarpma; yabancı kökü kabul etme; bağlama uymayan kökü bırakma; uç değeri dahil etme; tam sayı sayarken ucu yanlış sayma; $f(x)<g(x)$'te hangi grafiğin üstte olduğunu karıştırma.
- P1 | z 1,1,1,1,1 | Grafikten/tablodan tek adım: $f(x)<0$; $f(x)=g(x)$'in çözüm sayısı; $f(x)\le c$ aralığı; tablodan $f>g$ olan değerler; işaret tablosunun hangi eşitsizliğe ait olduğu.
- P2 | z 1,1,1,1 | Cebirle tek adım: $\dfrac{a}{x-r}+k=c$; $a\sqrt{x-r}+k=c$; $a(x-r)^2+k=c$; çözümü olmayan denklem hangisidir.
- P3 | z 2,2,2 | Karesel model (yükseklik, alan, gelir, köprü) — hem süre/aralık hem "en az/en çok" koşulu; her biri başka bağlam.
- P4 | z 2,2,2 | Karekök model (sarkaç, görüş uzaklığı, fren izi gibi; formül KÖKTE verilir): eşitsizlikten aralık, iki durumu karşılaştırma.
- P5 | z 2,2,2 | Rasyonel model (ortalama maliyet $\frac{a}{x}+k$, hız-süre, karışım, kişi başı ücret): en az kaç; iki seçeneği karşılaştırma; pozitif bölgede eşitsizlik.
- P6 | z 2,2,2 | Grafikler: parabol-doğru, karekök-doğru, hiperbol-doğru arasında $f(x)\ge g(x)$ (tanımsız noktaya dikkat).
- P7 | z 2,2,2 | Bir öğrencinin çözümündeki hatalı adım; verilen çözüm kümesine uyan eşitsizlik; iki eşitsizliği birlikte sağlayan tam sayı sayısı.
- P8 | z 3,3,3,3,3,3 | Çok adımlı: parametreye göre çözüm sayısı (grafikle, $y=c$ ya da $y=x+c$ kaydırarak); iki koşullu model; bağlama uymayan kökün elendiği geometri problemi; iki aracın/deponun eşit olduğu an; tam sayı çözüm sayısından parametre; iki farklı tür fonksiyonun karşılaştırıldığı tarife.
## HARMAN: 22 soru | z 1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3 |
Her soru işlenmiş EN AZ İKİ konuyu tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. JSON'da `tip` "H1" ... "H22"; `konu` asıl konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (en az 2). Geçerli kimlikler yalnız bunlardır: 10.1.1, 10.1.2, 10.1.3, 10.1.4, 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.4.1, 10.4.2, 10.4.3, 10.4.4, 10.4.5, 10.4.6.
Asıl konu sayısı: 10.1.1 dik üçgende sin, cos, tan, cot ve özdeşlikler (2); 10.1.2 açıortay, kenarortay, ağırlık merkezi, orta dikme, yükseklik (2); 10.1.3 alan, $\frac12ab\sin C$, alan oranı (3); 10.1.4 sinüs/kosinüs teoremi (2); 10.2.1 iki yönlü tablo, koşullu göreli sıklık (1; "olasılık" deme); 10.2.2 başkasının tablo yorumundaki hata (1); 10.3.1 asal çarpan, bölen sayısı (3); 10.3.2 EBOB-EKOK (2); 10.3.3 2,3,4,5,6,8,9,10 ile bölünebilme/kalan (2); 10.4.1 fonksiyon olma, nitel özellik (1); 10.4.2 karesel (1); 10.4.3 karekök (1); 10.4.4 rasyonel (1). En az 11 soruda 10.4.x'ten biri asıl ya da yardımcı olsun; 10.4.5 (ters fonksiyon) ve 10.4.6 en az üçer soruda yardımcı olsun.
YOK: Heron, $\frac{abc}{4R}$, $u\cdot r$, $2R$, kenarortay/açıortay uzunluğu formülü, Öklid, bölenlerin toplamı formülü, faktöriyel, 7 ve 11 ile bölünebilme, büyük kuvvetin kalanı, sekant, iki kat açı, permütasyon/kombinasyon.
"""),
'B':(['10.4.5','10.5.1'],'# Tip listesi B: 10. sınıf, 60 soru. "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil ya da tablo olsun (sayma sorularında yalnız gerçekten gerekiyorsa).\nSINIR (hepsi): 10. sınıf. Yalnız bu dosyada adı geçen bilgi ile 5-9. sınıf bilgisi ve 10.4.1-10.4.4 (doğrusal, karesel, karekök, rasyonel fonksiyon; nitel özellikler; öteleme-yansıma) kullanılır. YOK: '+YOK+'.\n'+D+G+r"""
## 10.4.5 Ters fonksiyonlar (16 soru, İKİNCİ TUR: ZATEN VAR'dakilerden yeni kurgu)
Var: $f^{-1}$; ters ilişkinin fonksiyon olması için bire bir ve örten olma; tanım ve görüntü kümesinin yer değiştirmesi; $y=x$'e göre simetri; artanın tersi artan, azalanın tersi azalan; doğrusal, karesel (tanım kümesi daraltılarak), karekök ve $\dfrac{a}{x-r}+k$'nin tersi. Tersi alınacak fonksiyonda tanım ve değer kümesi YAZILSIN.
Hatalar: $f^{-1}(x)$'i $\dfrac1{f(x)}$ sanma; işlemleri ters sırada geri almama; $f^{-1}(b)$ için $f(b)$ hesaplama; yanlış kök dalını seçme; karekökün tersinde tanım kümesini unutma; $r$ ile $k$'yı yer değiştirmeme; $y$ eksenine göre yansıtma.
- T1 | z 1,1,1,1,1 | Tek adım, yeni kurgu: günlük işlem dizisini geri alma; $f^{-1}(p)=q$ bilgisinden $f$'nin kuralındaki sayı; $f$ ve $f^{-1}$'in artan/azalanlığı; grafiklerden hangisi $f^{-1}$'dir (noktalarla); $f$'nin tanım kümesinden tersin görüntü kümesi.
- T2 | z 2,2,2,2,2,2,2 | Model tersinin anlamı/değeri; öteleme yapılınca tersinin nasıl ötelendiği; $f^{-1}(x)<c$'yi $f$ üzerinden çözme; aynı özellikteki karekök-karesel çifti; $f^{-1}$'i verilen fonksiyondan $f$ değeri; rasyonelde tersin tanımsız olduğu yer; hatalı ters alma adımı.
- T3 | z 3,3,3,3 | Çok adımlı: iki parçalı kuralın tersi; $f$ ile $f^{-1}$ üzerindeki simetrik noktalarla şekil alanı; parametre ve tanım kümesi koşulu; nitel özellik iddiaları.
## 10.5.1 Sayma stratejileri (36 soru, İLK TUR)
Var: listeleme, tablo, ağaç; toplayarak ("ya da") ve çarparak ("ve") sayma; faktöriyel (yalnız sayma için); $n$ nesneden $r$ tanesinin SIRALAMA sayısı (çarparak); $n$ nesneden $r$ tanesinin SEÇME sayısı; özdeş nesnelerin sıralanması; Pascal üçgeni (seçme sayıları); el sıkışma, köşegen; istenmeyeni bütünden çıkarma; güvercin yuvası ilkesi; ikili (0-1) diziler, bit; bir problemi sayısı aynı olan daha sade probleme eşleştirme.
YOK: $P(n,r)$, $C(n,r)$, $\binom{n}{r}$ gösterimi (sözle "kaç farklı seçim/sıralama" de; çözümde $\dfrac{7\cdot6\cdot5}{3\cdot2\cdot1}$ gibi yaz); "permütasyon/kombinasyon" sözcüğü; dairesel (yuvarlak masa) sıralama; binom açılımı; özdeş nesneleri kişilere dağıtma formülü; küme/Venn, birleşim formülü; olasılık.
Hatalar: toplama yerine çarpma (ya da tersi); seçmede sırayı da sayma (bölmeyi unutma); sıralamada sırayı saymama; sıfırın başa gelmesi; tekrar serbestken/yasakken karıştırma; yan yana olanların kendi içindeki sıralamasını unutma; "en az bir"de tümleyeni çıkarmama ya da bir durumu iki kez sayma; özdeşleri farklı sayma; güvercin yuvasında $+1$'i unutma; $n^r$ ile $r^n$ karıştırma.
Kökte nesnelerin farklı mı özdeş mi, sıranın önemli mi, tekrarın serbest mi olduğu AÇIK olsun. Sayılar küçük tutulsun (cevap en çok birkaç bin); HER cevabı Python'da kaba kuvvetle (itertools) de say.
- S1 | z 1,1,1,1 | Toplama mı çarpma mı: menü/kombin, şehirler arası yollar (şekil "geo" değil, sözle ya da tabloyla), "ya da" durumu, tablodaki seçenekler.
- S2 | z 1,1,1 | Sıralama: $n$ farklı nesne; $n$'den $r$'li (yarışta ilk üç, görev dağıtma); faktöriyelli bir ifadeyi saymayla yorumlama.
- S3 | z 1,1,1 | Seçme: küçük grup; maç/el sıkışma; sıranın önemli olduğu durumu olmayandan ayırt etme ("hangisinde sıra ÖNEMLİ DEĞİLDİR").
- S4 | z 1,1 | Pascal üçgeninde satır okuma; en yalın güvercin yuvası.
- S5 | z 2,2,2,2,2 | Rakamlarla sayı ya da şifre: sıfırın başta olmaması, tek/çift, büyüklük koşulu, tekrar yasağı, en az iki rakamı aynı (tümleyenle).
- S6 | z 2,2,2 | Koşullu sıralama: birlikte duran grup, uçlara belirli kişiler, iki kişi arasında tam bir kişi.
- S7 | z 2,2,2,2 | Koşullu seçme: belirli kişi mutlaka var/yok, "en az bir", iki gruptan belirli sayıda, seçip görev verme.
- S8 | z 2,2 | Özdeş nesneler: renkli toplar/harfler; kareli zeminde ("kareli") yalnız sağa ve yukarı en kısa yol.
- S9 | z 2,2 | Güvercin yuvasında "en kötü durum"; 0-1 dizileri (bit) ile kodlama: en az kaç bit.
- S10 | z 2,2 | Eşleştirme: yanıtı aynı olan problem hangisidir; Pascal üçgeninde komşu iki sayının toplamını seçmeyle yorumlama.
- S11 | z 3,3,3,3,3,3 | Çok adımlı: durumlara ayırma; istenmeyeni çıkarma; bir noktadan geçen/geçmeyen en kısa yollar; komşu bölgeleri farklı renge boyama (şerit ya da $2\times2$, "tablo"/"kareli"); çokgenin köşeleriyle/iki doğru üzerindeki noktalarla üçgen sayısı; artan rakamlı sayılar (seçme ile eşleştirme).
## HARMAN: 8 soru | z 1,2,2,2,2,2,3,3 | hepsinin `konu`'su "10.5.1", tip "HS1" ... "HS8"
Ayrıca `konular`: kullanılan bütün konu kimlikleri (ilki "10.5.1", en az 2). Eşlenecek konular: 10.3.3 bölünebilme (2 soru, 2,3,4,5,6,8,9,10 ile), 10.3.1 bölen sayısını çarparak sayma (1), 10.4.1 bir kümeden diğerine kaç fonksiyon / bire bir / artan fonksiyon (2), 10.2.1 iki yönlü tablodan kişi seçme (1), 10.3.2 EKOK ile aralıkta sayma + seçme (1), 10.4.2 ya da 10.4.6: seçme sayısı $\dfrac{n(n-1)}{2}$'yi fonksiyon gibi görüp $n$'yi bulma, KOLAY tam kare (1).
""")}

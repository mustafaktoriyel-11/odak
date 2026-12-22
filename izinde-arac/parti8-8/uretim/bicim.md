# Biçim ve kalite kuralları
Çıktı: tek JSON dosyası, soru nesnelerinin listesi (tip listesindeki konu sırasıyla). Her nesne:
- `tip`: tip kodu; `konu`: başlıktaki kimlik (ör. "7.1.3", ad DEĞİL); `zorluk`: 1-3
- `s`: kök, en çok 380 karakter
- `o`: 5-8. sınıfta 4, 9-12 ve Mezun'da 5 şık; her biri en çok 110 karakter. **DOĞRU ŞIK HER ZAMAN İLK SIRADA** (karıştırmayı kod yapar)
- `hata`: yanlış şıkların her biri için, sırasıyla, o şıkkı işaretleyen öğrencinin yaptığı hata (kısa, somut)
- `a`: kısa çözüm, en çok 380 karakter; şık harfine gönderme yok
- `grafik`: isteğe bağlı, aşağıdaki biçimlerden biri. SVG YAZMA

Matematik `$...$` içinde (KaTeX). Ondalık virgül `0{,}25`, derece `^\circ`, yüzde `$\%20$`, kesir `\dfrac` (`\frac` değil), devir `0{,}\overline{3}`. `\begin`, `\text` yok; birim `$` dışında (cm$^2$). Sayı listesini TEK formüle koyma, `$2$, $5$ ve $7$` yaz (telefonda taşar). JSON'u Python'la, ham dizgelerle (r"...") üret. Ek, formülden sonra kesme ile: `$5$'tir`.

Kalite:
- Özgün; kitap/deneme/çıkmış soru ya da sayısı değiştirilmişi YASAK. "ZATEN VAR" listesindekilere yapıca benzeyen soru da yazma; aynı tipin soruları birbirinden yapıca farklı olsun.
- Yalnız yazılı kazanım; SINIR satırlarına uy. Sonraki sınıfların bilgisini çözümde de kullanma.
- Tek doğru cevap, tek anlamlı kök. Gereken her bilgi kökte ya da şekilde; şekildeki değeri kökte yineleme.
- Her yanlış şık, yazdığın hatanın SONUCU olan sayı olsun: hatayı yap, çıkanı yaz. Hiçbiri başka yorumla doğru olamaz.
- Cevap, kökte verilen bir sayıyla aynı olmasın; denemeden, şıktan bakarak hemen bulunmasın.
- Zor = çok adımlı düşünme, uzun işlem değil. Kolay = tek adım ama kavram yoklayan.
- Çözümdeki her cümle matematikçe doğru olsun; kesin olmayan genelleme yazma.
- Sade, doğru Türkçe; gerçekçi sayılar. Olumsuz kök BÜYÜK harfle (DEĞİLDİR, YANLIŞTIR). Doğru şık uzunluğuyla belli olmasın. Öncüllü (I, II, III) soru dosyada en çok 3.
- Öğrenci şekli telefonda görür: 8'den çok eş parçayı saydırıyorsan parça sayısını kökte yaz.
- Grafikte serilere renk adı verme (Mavi, Yeşil gibi).

Grafik biçimleri:
- {"tur":"sutun"|"cizgi","baslik":"..","etiketler":[en çok 6, en çok 7 harf],"seriler":[{"ad":"A","degerler":[..]}],"deger_goster":true,"adim":10} (deger_goster false ise değerler adımın katı)
- {"tur":"daire","dilimler":[{"ad":"Spor","aci":120,"yazi":"120°"}]} en çok 4 dilim, toplam 360
- {"tur":"tablo","satirlar":[["Tür","Sayı"],["Roman","12"]]} en çok 4 sütun, 6 satır, düz metin
- {"tur":"dogru","min":-3,"max":2,"bolme":4,"noktalar":[{"ad":"K","deger":-1.25}]} sayı doğrusu; bolme: her birim kaç eş parçaya bölünür
- {"tur":"cark","dilimler":["mavi","turuncu","yesil","gri"]} eş dilimli çark; isteğe bağlı "yazi":["1","2",...] her dilime sayı/harf yazar (en çok 12 dilim; renk önemsizse bütün dilimler aynı renk olsun). Eş OLMAYAN dilimler için "daire" kullan
- {"tur":"nokta","min":0,"max":6,"adim":1,"adet":{"1":3,"4":2},"baslik":".."} nokta grafiği
- {"tur":"alan","ust":["x","3"],"sol":["x","2"],"ic":[["x²","3x"],["2x",""]],"en":[3,2],"boy":[3,1.5]} bölünmüş dikdörtgen
- {"tur":"kup","yukseklik":[[arka sıra],[ön sıra]]} eş küplerden yapı, önden ve sağdan görünür. Arkada görünmeyen küp KALMASIN ya da kökte söyle: soldan sağa ve önden arkaya hiçbir sütun daha yüksek sütunun tam arkasında/solunda gizlenmesin
- {"tur":"plan","sayilar":[[3,2],[1,""]]} üstten görünüm, karelerde sütun yüksekliği; alt kenar ön
- {"tur":"gorunum","parcalar":[{"ad":"Önden","kareler":[[1,0],[1,1]]}]} en çok 3 görünüm
- {"tur":"prizma","en":"6 cm","derinlik":"4 cm","yuk":"3 cm","oran":[6,4,3],"su":0.5} su isteğe bağlı (dolu oran)
- {"tur":"acinim","a":6,"b":4,"c":3,"yazi":{"a":"6 cm","b":"4 cm","c":"3 cm"}} prizma açınımı (a,b taban, c yükseklik)
- {"tur":"kareli","en":12,"boy":7,"cokgen":[[[1,1],[4,1],[2,5]]],"dogru":[[6,0,6,7,"d"]],"nokta":[[9,3,"A"]]} kareli zemin, sol alt köşe (0,0)
- {"tur":"koor","x":[-3,6],"y":[-4,5],"cizgi":[[[-1,-3],[4,2]]],"nokta":[[0,-2,"A"]]} koordinat düzlemi; cizgi: her grafik için köşe listesi, uçlar x/y sınırı İÇİNDE (uç noktayı kendin hesapla). İsteğe bağlı: "cokgen":[[[1,1],[3,1],[2,4]]], "kesik":[[[2,0],[2,3]]], "xadim":1,"yadim":10 (bölme aralığı), "xad":"Süre (sa)","yad":"Ücret (TL)", "xe":[2],"ye":[-3] (yalnız bu değerler yazılır; liste boşsa hiçbiri), "izgara":false, "esit":false. Her eksende en çok 12 bölme. Parabol için "parabol":[{"a":-1,"r":2,"k":3}] ($y=a(x-r)^2+k$, pencereye kendisi kırpılır; isteğe bağlı "x1","x2"). Dahil olmayan uç: "acik":[[2,3]]; dahil uç: "nokta":[[2,3,""]]
  Üstel, logaritma, sinüs/kosinüs eğrisi için "koor" içinde "egri":[{"f":"2**x-1"}] (Python ifadesi; x, sin, cos, pi, ln(x), log(x,2); pencereye kendisi kırpılır, isteğe bağlı "x1","x2"); asimptot `kesik` ile çizilir. Eksene harf ya da π'li değer yazmak için "xe":[],"xyazi":[[1.5708,"π/2"],[3.1416,"π"]] ve "ye":[],"yyazi":[[3,"k"]]. x ekseni π'li ise "esit":false, "izgara":false
- {"tur":"birim","nokta":[{"aci":130,"ad":"P","dik":true}],"aci":[[0,130,"α"]]} birim çember (eksenler, O ve 1/−1 kendiliğinden). nokta: açısı (derece), "ad" ya da "yazi" ("P(a, b)"), "dik":true eksenlere kesik dikmeler, "yari":false yarıçapı çizmez; aci: [başlangıç, bitiş, yazı] yönlü yay (bitiş<başlangıç ise saat yönü; en çok 360 fark). "teget":true ise x = 1 doğrusu çizilir, noktada "uzat":"T" yarıçapı bu doğruya uzatıp kesişimi adlandırır
  "koor" eğrisinde tan(x) de var: {"f":"tan(x)"}; asimptotları `kesik` ile çiz. Parçalı tek fonksiyonda "tekrenk":true. `ye` değerleri y alt sınırından tam adımla ulaşılmalı (alt sınır −1,5 ise 1 yazılmaz; "yyazi" kullan). π'li eksende xyazi yazıları en çok 6 karakter, aralarında en az eksenin 1/8'i kadar boşluk
- {"tur":"aralik","min":-4,"max":6,"aralik":[{"a":-2,"b":3,"au":"kapali","bu":"acik","ad":"A"}]} sayı doğrusunda aralık (en çok 3; a ya da b null ise o yönde sonsuz)
- {"tur":"kokyaprak","satirlar":[["1","2 5 8"],["2","0 3"]],"anahtar":"1 | 2 = 12"} yapraklar sıralı
- {"tur":"serit","seritler":[{"parca":8,"boyali":3,"ad":"A"}]} eş parçalı kesir şeridi
- {"tur":"iletki","isinlar":[{"ad":"A","aci":0},{"ad":"B","aci":40}]} iletki üzerinde O merkezli ışınlar; dış sıra sağdan 0-180, iç sıra soldan 0-180
- {"tur":"geo","nokta":{"A":[0,0],"B":[10,0],"_p":[5,4]},"dogru":[["A","B"]],"kesik":[["_p","A"]],"yay":[["A",6.4,-50,50]],"yazi":[[2.5,-1,"5 cm"]]} genel çizim, birim 0-18 arası; isteğe bağlı "cember":[["A",3]] (merkez, yarıçap), "dik":[["B","A","C"]] (B köşesinde dik açı işareti); adı _ ile başlayan noktaya harf yazılmaz; yay: merkez, yarıçap, başlangıç ve bitiş açısı

- {"tur":"paralel","kesen":[{"alt":4,"aci":65,"ad":"k"}],"adlar":["d","l"],"aci":[{"dogru":"d","kesen":0,"yer":"sagust","yazi":"65°"},{"dogru":"l","kesen":0,"yer":"solust","yazi":"x"}]} iki paralel doğru (üstte d, altta l; `dogru` alanı hep "d" ya da "l") ve 1-3 kesen; oklar, yaylar kendiliğinden. `alt`: kesenin l'yi kestiği x, `aci`: kesenin sağa göre eğimi (25-155), `yer`: sagust/solust/solalt/sagalt. Yazı 2-4 harf/rakam ("x", "1", "65°"). İsteğe bağlı "aralik":5 (doğrular arası), "don":20 (şekli döndürür), iki kesen doğruların arasında ya da üstünde kesişiyorsa "kesisim":{"yer":"alt|ust|sol|sag","yazi":"40°"}
- "geo" ekleri: "aci":[["B","A","C","40°"]] (köşe B, kollar A ve C; yay ve yazı kendiliğinden, YAZIYI BÖYLE KOY, "yay" kullanma), "es":[["A","B",1]] (eş kenar çizgisi, sayı çizgi adedi), "ok":[["_p","_q"]] (iki ucu oklu doğru), "noktasiz":true (_ ile başlayan noktalara nokta konmaz). Köşeleri açı ölçülerine göre trigonometriyle hesapla: yazılan derece çizimle 6 dereceden çok ayrılırsa HATA verir. Bulunacak açıyı da gerçek büyüklüğünde çiz. Çizim 14-18 birim genişlikte olsun, kısa kenar 5 birimden küçük olmasın

Sayısal çözüm denklem gerektiriyorsa ve denklem SINIR'da yasaksa soruyu modelle/tersten işlemle çözülür kur.

Bitirmeden önce her cevabı ve her yanlış şıkkı Python'la hesapla; `python3 /home/claude/ort/kontrol.py DOSYA` çalıştır, 0 HATA olana dek düzelt. Depoyu gezme, web'e bakma, başka dosya okuma. Soruları sohbete dökme; son mesajın tek satır: "N soru yazıldı".

Yazar için ek: her yanlış şıkkın sayısını hata cümlesinden yeniden hesapla (hata cümlesi ile şık tutsun). Aynı partide aynı numaraya dayanan iki soru olmasın. Betiklerini ve geçici dosyalarını YALNIZ sana verilen çalışma klasöründe tut; öbür yazarla ortak klasörde aynı adlı dosya kullanma.
- Şekildeki uzunluğu etiketle değil kökte adıyla ver (|AB| $=10$ cm); etiketin hangi parçaya ait olduğu belli olmuyor. Kökte "tahtada, şekilde" dediğin her şey şekilde gerçekten görünsün.
Şekildeki uzunluğu mümkünse kökte adıyla ver (|AB| $=10$ cm); etiketin hangi parçaya ait olduğu belli olmayabilir. Kökte "şekilde" dediğin her şey şekilde gerçekten görünsün; harfler çizgiye binmesin. Verilen ölçülerle şeklin gerçekten kurulduğunu (üçgen eşitsizliği, açı toplamı, orantı) kodla denetle. Tabloda hücre yazısı 25 karakteri geçmesin.
Alanları karıştırma: `zorluk` sayı, `konular` (yalnız harmanda) iki kimlikli liste. Çalışma betiklerini yalnız kendi klasöründe tut.
"kareli" ve "koor" `nokta`sında isteğe bağlı 4. değer harfin yeri: [3,2,"A","solust"] (sagust, solust, sagalt, solalt); harf çizgiye biniyorsa kullan. "kareli"de "orta" noktasız, ortalanmış harf yazar: şekil adlarını böyle, şeklin İÇİNE koy.

Yeni çizimler (geometrik cisimler):
- {"tur":"silindir","r":3,"h":8,"yazi":{"r":"3 cm","h":"8 cm"}} silindir; r ve h ölçek için gerçek sayı. yazi: "r" (yarıçap) ya da "cap" (çap), "h". İsteğe bağlı "su":0.5 (dolu oran), "eksen":true, "ad":"A". Yan yana 2-3 silindir, ortak ölçek: {"tur":"silindir","cisimler":[{"r":3,"h":8,"yazi":{..},"ad":"A"},{..}]}. h/r oranı 0,8 ile 5 arasında olsun
- {"tur":"dikprizma","n":5,"r":3,"h":7,"yazi":{"a":"4 cm","h":"7 cm"}} dik duran prizma; n: tabanın kenar sayısı (3-6), r: tabanın büyüklüğü (çevrel yarıçap); "cisimler" burada da olur (her birinde n)
- {"tur":"silac","r":3,"h":8,"yazi":{"r":"3 cm","h":"8 cm","en":"18 cm"},"kose":"ABCD"} silindirin açınımı, gerçek ölçekte (dikdörtgenin eni 2·3,14·r). Bozuk açınım için "en":12 ya da "daire":[3,2]
- {"tur":"prizac","kenar":[3,4,5],"h":6,"taban":[1,1],"yazi":{"kenar":["3 cm","4 cm","5 cm"],"h":"6 cm"},"harf":["K","L","M"]} dik prizma açınımı: yan yüzler yan yana; "kenar" taban kenarları sırayla (3: üçgen; 4: [a,b,a,b] dikdörtgen; 5-6: hepsi eşit, düzgün). "taban":[üst taban hangi yüzün (0'dan) üstünde, alt taban hangi yüzün altında]; null ise o taban çizilmez (eksik açınım). harf: yan yüzlerin içine ad
- Dikdörtgenler prizması için "prizma" ve "acinim".
- `kareli`de "tekrenk":true bütün çokgenleri aynı renge boyar (desen sorularında kullan).

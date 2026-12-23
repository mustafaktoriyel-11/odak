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
- {"tur":"tablo","satirlar":[["Tür","Sayı"],["Roman","12"]]} en çok 4 sütun, 6 satır, düz metin
- {"tur":"dogru","min":-3,"max":2,"bolme":4,"noktalar":[{"ad":"K","deger":-1.25}]} sayı doğrusu; bolme: her birim kaç eş parçaya bölünür
- {"tur":"nokta","min":0,"max":6,"adim":1,"adet":{"1":3,"4":2},"baslik":".."} nokta grafiği
- {"tur":"noktalar","min":0,"max":8,"adim":1,"gruplar":[{"ad":"A","adet":{"2":3,"5":1}},{"ad":"B","adet":{"4":2}}],"baslik":"Kitap sayısı"} ortak eksenli 2-3 nokta grafiği (ad en çok 7 harf, sütunda en çok 6 nokta)
- {"tur":"histogram","sinir":[10,20,30,40,50],"siklik":[3,6,4,2],"xad":"Süre (dk)","yad":"Öğrenci sayısı"} histogram, 3-8 eşit genişlikte grup; "goster":false sütun üstündeki sayıları kaldırır (o zaman sıklıklar "adim"ın katı olsun); bilinmeyen sıklık için null ("?" yazılır)
- {"tur":"kutu","min":0,"max":60,"adim":5,"xad":"Süre (dk)","kutular":[{"ad":"A","deger":[10,20,30,45,55]}]} 1-3 kutu grafiği (en küçük, alt çeyrek, ortanca, üst çeyrek, en büyük; ad en çok 7 harf); en çok 12 bölme, değerler bölme çizgisinde ya da tam ortasında; "goster":true değerleri yazar (o zaman her değer olabilir)
- {"tur":"cark","dilimler":["mavi","mavi","mavi","mavi"],"yazi":["1","2","3","4"]} eş dilimli çark (en çok 12 dilim); "yazi" her dilime sayı/harf yazar; renk önemsizse bütün dilimler aynı renk. Renk: mavi/turuncu/yesil/gri, komşu dilimler farklı renkte; üstünde yazı olan dilimde "gri" ya da "turuncu" kullan
- {"tur":"carklar","carklar":[["1","2","3"],["K","L","M","N"]],"ad":["1. çark","2. çark"]} yan yana iki eş dilimli çark (2-10 dilim)
- {"tur":"agac","baslik":["1. atış","2. atış"],"dal":{"Y":{"Y":{},"T":{}},"T":{"Y":{},"T":{}}}} ağaç şeması: 1-3 aşama, en çok 12 uç, yazı en çok 7 harf, başlık en çok 12 harf; bilinmeyen yere "?" (bir düğümün altında aynı yazı iki kez olamaz)
- {"tur":"koor","x":[-3,6],"y":[-4,5],"cizgi":[[[-1,-3],[4,2]]],"nokta":[[0,-2,"A"]]} koordinat düzlemi; cizgi: her grafik için köşe listesi, uçlar x/y sınırı İÇİNDE (uç noktayı kendin hesapla). İsteğe bağlı: "cokgen":[[[1,1],[3,1],[2,4]]], "kesik":[[[2,0],[2,3]]], "xadim":1,"yadim":10 (bölme aralığı), "xad":"Süre (sa)","yad":"Ücret (TL)", "xe":[2],"ye":[-3] (yalnız bu değerler yazılır; liste boşsa hiçbiri), "izgara":false, "esit":false. Her eksende en çok 12 bölme. Parabol için "parabol":[{"a":-1,"r":2,"k":3}] ($y=a(x-r)^2+k$, pencereye kendisi kırpılır; isteğe bağlı "x1","x2"). Dahil olmayan uç: "acik":[[2,3]]; dahil uç: "nokta":[[2,3,""]]
- {"tur":"aralik","min":-4,"max":6,"aralik":[{"a":-2,"b":3,"au":"kapali","bu":"acik","ad":"A"}]} sayı doğrusunda aralık (en çok 3; a ya da b null ise o yönde sonsuz)
- {"tur":"kod","satir":["n sayısını al","T ← 0","n > 0 olduğu sürece tekrarla:","  T ← T + n","  n ← n − 2","T değerini yaz"]} algoritmanın numaralı adımları (2-10 satır, satırda en çok 46 harf, düz metin, `$` YOK; baştaki her 2 boşluk bir girinti; numaralar kendiliğinden). Üs için ² kullan, eksi için −, atama için ←
- {"tur":"akis","kutu":{"a":["oval","Başla",0,0],"b":["giris","n sayısını al",0,1],"c":["karar","n < 5 mi?",0,2],"d":["islem","n ← n − 5",0,3],"e":["giris","n değerini yaz",1,3],"f":["oval","Bitir",1,4]},"ok":[["a","b"],["b","c"],["c","d","Hayır"],["c","e","Evet"],["d","c","","sol"],["e","f"]]} akış şeması. Kutu: [tür, yazı, sütun 0/1, sıra 0-7]; tür oval/giris/islem/karar. Ok: aynı sütunda ardışık sıraya aşağı; öbür sütuna yandan (aynı sıra ya da aşağı/yukarı kırılarak); 4. değer "sol"/"sag" ile yandan döngü (iki sütunlu şemada sol yalnız 0., sağ yalnız 1. sütun için). Karardan çıkan her oka "Evet"/"Hayır". Yazı tek sütunda en çok 29 (karar 25), iki sütunda en çok 18 (karar 15) harf; en çok 9 kutu
- {"tur":"cizge","nokta":{"A":[0,4],"B":[7,8],"C":[7,0],"D":[14,4]},"kenar":[["A","B",5],["A","C",3],["B","D",4],["C","D",9]]} çizge; koordinat 0-18 x 0-11, düğümler birbirinden en az 4 birim uzak; kenar sayısı isteğe bağlı; "yonlu":true ok koyar. Kenarlar düğüm üstünden geçmesin, sayılı kenarlar olabildiğince kesişmesin
- {"tur":"geo","nokta":{"A":[0,0],"B":[10,0],"_p":[5,4]},"dogru":[["A","B"]],"kesik":[["_p","A"]],"yay":[["A",6.4,-50,50]],"yazi":[[2.5,-1,"5 cm"]]} genel çizim, birim 0-18 arası; isteğe bağlı "cember":[["A",3]] (merkez, yarıçap), "dik":[["B","A","C"]] (B köşesinde dik açı işareti); adı _ ile başlayan noktaya harf yazılmaz; yay: merkez, yarıçap, başlangıç ve bitiş açısı

- "geo" ekleri: "aci":[["B","A","C","40°"]] (köşe B, kollar A ve C; yay ve yazı kendiliğinden, YAZIYI BÖYLE KOY, "yay" kullanma), "es":[["A","B",1]] (eş kenar çizgisi, sayı çizgi adedi), "ok":[["_p","_q"]] (iki ucu oklu doğru), "noktasiz":true (_ ile başlayan noktalara nokta konmaz). Köşeleri açı ölçülerine göre trigonometriyle hesapla: yazılan derece çizimle 6 dereceden çok ayrılırsa HATA verir. Bulunacak açıyı da gerçek büyüklüğünde çiz. Çizim 14-18 birim genişlikte olsun, kısa kenar 5 birimden küçük olmasın

Sayısal çözüm denklem gerektiriyorsa ve denklem SINIR'da yasaksa soruyu modelle/tersten işlemle çözülür kur.

Bitirmeden önce her cevabı ve her yanlış şıkkı Python'la hesapla; `python3 /home/claude/ort/kontrol.py DOSYA` çalıştır, 0 HATA olana dek düzelt. Depoyu gezme, web'e bakma, başka dosya okuma. Soruları sohbete dökme; son mesajın tek satır: "N soru yazıldı".

Yazar için ek: her yanlış şıkkın sayısını hata cümlesinden yeniden hesapla (hata cümlesi ile şık tutsun). Aynı partide aynı numaraya dayanan iki soru olmasın. Betiklerini ve geçici dosyalarını YALNIZ sana verilen çalışma klasöründe tut; öbür yazarla ortak klasörde aynı adlı dosya kullanma.

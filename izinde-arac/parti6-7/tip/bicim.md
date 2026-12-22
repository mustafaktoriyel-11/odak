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
- {"tur":"nokta","min":0,"max":6,"adim":1,"adet":{"1":3,"4":2},"baslik":".."} nokta grafiği
- {"tur":"kareli","en":12,"boy":7,"cokgen":[[[1,1],[4,1],[2,5]]],"dogru":[[6,0,6,7,"d"]],"nokta":[[9,3,"A"]]} kareli zemin, sol alt köşe (0,0)
- {"tur":"serit","seritler":[{"parca":8,"boyali":3,"ad":"A"}]} eş parçalı kesir şeridi
- {"tur":"geo","nokta":{"A":[0,0],"B":[10,0],"_p":[5,4]},"dogru":[["A","B"]],"kesik":[["_p","A"]],"yay":[["A",6.4,-50,50]],"yazi":[[2.5,-1,"5 cm"]]} genel çizim, birim 0-18 arası; isteğe bağlı "cember":[["A",3]] (merkez, yarıçap), "dik":[["B","A","C"]] (B köşesinde dik açı işareti); adı _ ile başlayan noktaya harf yazılmaz; yay: merkez, yarıçap, başlangıç ve bitiş açısı

- "geo" ekleri: "aci":[["B","A","C","40°"]] (köşe B, kollar A ve C; yay ve yazı kendiliğinden, YAZIYI BÖYLE KOY, "yay" kullanma), "es":[["A","B",1]] (eş kenar çizgisi, sayı çizgi adedi), "ok":[["_p","_q"]] (iki ucu oklu doğru), "noktasiz":true (_ ile başlayan noktalara nokta konmaz). Köşeleri açı ölçülerine göre trigonometriyle hesapla: yazılan derece çizimle 6 dereceden çok ayrılırsa HATA verir. Bulunacak açıyı da gerçek büyüklüğünde çiz. Çizim 14-18 birim genişlikte olsun, kısa kenar 5 birimden küçük olmasın
- {"tur":"kod","satirlar":["Başla","n sayısını al","n'yi 3 ile çarp, sonuca A de","A'yı yaz","Bitir"]} numaralı algoritma adımları (sıra numarası kendiliğinden); en çok 8 satır, satır en çok 42 karakter, düz metin
- {"tur":"akis","adim":[{"tip":"uc","yazi":"Başla"},{"tip":"veri","yazi":"x sayısını al"},{"tip":"islem","yazi":"A = 3 · x"},{"tip":"karar","yazi":"A > 20 mi?","hayir":2},{"tip":"veri","yazi":"A'yı yaz"},{"tip":"uc","yazi":"Bitir"}]} akış şeması, yukarıdan aşağı. tip: uc (başla/bitir), veri (al/yaz), islem, karar. Kararda Evet hep aşağı iner; "hayir" ya geri dönülen adımın numarası (0'dan) ya da yan kutu: {"tip":"islem","yazi":"A = x + 5","git":5} (sonra 5 numaralı adıma gider). En çok 8 adım, yazı en çok 26 (kararda 18) karakter

Sayısal çözüm denklem gerektiriyorsa ve denklem SINIR'da yasaksa soruyu modelle/tersten işlemle çözülür kur.

Bitirmeden önce her cevabı ve her yanlış şıkkı Python'la hesapla; `python3 /home/claude/ort/kontrol.py DOSYA` çalıştır, 0 HATA olana dek düzelt. Depoyu gezme, web'e bakma, başka dosya okuma. Soruları sohbete dökme; son mesajın tek satır: "N soru yazıldı".

Yazar için ek: her yanlış şıkkın sayısını hata cümlesinden yeniden hesapla (hata cümlesi ile şık tutsun). Aynı partide aynı numaraya dayanan iki soru olmasın. Betiklerini ve geçici dosyalarını YALNIZ sana verilen çalışma klasöründe tut; öbür yazarla ortak klasörde aynı adlı dosya kullanma.

"kareli" `nokta`sında isteğe bağlı 4. değer harfin yeri: [3,2,"A","solust"] (sagust, solust, sagalt, solalt); harf çizgiye binmesin. "kareli"de "orta" noktasız, ortalanmış harf yazar: şekil adlarını böyle, şeklin İÇİNE koy. "geo"da harf çizgiye biniyorsa nokta adını _ ile başlat, harfi "yazi" ile koy. Uzunluğu şekle değil KÖKE yaz ($AB=12$ cm). "geo" çiziminin oranları verilen ölçülerle aynı olsun. Tabloda hücre yazısı 25 karakteri geçmesin. Şekil, cevabı göstermesin; bilgi taşımayan süs şekli koyma.

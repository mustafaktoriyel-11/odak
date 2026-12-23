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
- {"tur":"kareli","en":12,"boy":7,"cokgen":[[[1,1],[4,1],[2,5]]],"dogru":[[6,0,6,7,"d"]],"nokta":[[9,3,"A"]]} kareli zemin, sol alt köşe (0,0)
- {"tur":"serit","seritler":[{"parca":8,"boyali":3,"ad":"A"}]} eş parçalı kesir şeridi
- {"tur":"yuzluk","boyali":[37],"ad":["A"]} yüzlük kart (en çok 3 kart; "ad" isteğe bağlı; "sekil":"satir" yazılırsa satır satır boyanır). Kart 100 eş karedir; 5'in katı olmayan boyamada boyalı kare sayısını saydırma, kökte ver ya da tam sütun+az kare olsun
- {"tur":"pay","daireler":[{"parca":4,"boyali":4},{"parca":4,"boyali":3}]} eş dilimli daireler (en çok 4), kesir modeli
- "dogru" türünde uç yazıları değişebilir: {"tur":"dogru","min":0,"max":1,"yazi":["2,3","2,4"],"bolme":10,"noktalar":[{"ad":"K","deger":0.4}]}

Sayısal çözüm denklem gerektiriyorsa ve denklem SINIR'da yasaksa soruyu modelle/tersten işlemle çözülür kur.

Bitirmeden önce her cevabı ve her yanlış şıkkı Python'la hesapla; `python3 /home/claude/ort/kontrol.py DOSYA` çalıştır, 0 HATA olana dek düzelt. Depoyu gezme, web'e bakma, başka dosya okuma. Soruları sohbete dökme; son mesajın tek satır: "N soru yazıldı".

- {"tur":"noktaka","etiketler":["Elma","Armut"],"adet":[5,2],"baslik":".."} kategorik nokta grafiği: her nokta bir veri (en çok 6 grup, grup başına en çok 12)
- {"tur":"sekilg","satirlar":[["Salı",3.5],["Cuma",5]],"anahtar":"4 kitap"} şekil grafiği: satırda daireler, x,5 yarım daire (en çok 8 daire, 6 satır, ad en çok 11 harf); anahtar altta kendiliğinden yazılır
- {"tur":"cetele","satirlar":[["Kedi",13],["Kuş",4]],"baslik":["Tür","Çetele"]} çetele (sayı ver, çizgileri kod çizer; en çok 25)
- "sutun" ekleri: değeri bilinmeyen sütun için null (çizimde "?" çıkar); dikey eksen 0'dan başlamasın istenirse "taban":40 ("deger_goster":false ve "adim" ile; değer - taban, adımın katı)
- "sutun" yalnız TEK seriyle kullanılır (ikili sütun yok)

Ek kurallar (önceki partilerde düzeltilenler):
- Uzunluğu/ölçüyü şekle değil köke yaz. Cevap şekilden yalnız sayarak çıkmasın diye bir adım daha iste (z1 hariç).
- Her yanlış şıkkın değerini hata cümlesinden yeniden hesapla; tutmuyorsa cümleyi ya da şıkkı değiştir.
- Kesri kısa yaz: "$2\dfrac{3}{7}$". Kesir "en sade" istenmiyorsa denk iki şık olmasın.
- Aynı partide aynı numaraya dayanan iki soru olmasın. `zorluk` sayıdır, `konular` kimlik listesidir; yerlerini karıştırma. Geçerli kimlikler: 5.1.1 büyük sayılar, 5.1.2 dört işlem problemi, 5.1.3 kesrin gösterimleri, 5.1.4 kesir karşılaştırma, 5.3.3 açı ölçme, 5.4.1 dikdörtgenin çevresi, 5.4.2 dikdörtgenin alanı, 5.4.3, 5.4.4 çevre-alan problemi, 5.5.1, 5.5.2, 5.2.1, 5.2.2, 5.2.3, 5.2.4, 5.6.1, 5.6.2, 5.3.1 ... 5.3.7.
- Tabloda hücre yazısı uzun olmasın (4 sütunda en çok 12, 3 sütunda 16 karakter).
- Betiklerini ve geçici dosyalarını YALNIZ sana verilen çalışma klasöründe tut.

Yeni çizimler:
- {"tur":"terazi","sol":["kutu","kutu","3"],"sag":["9","4"]} DENGEDEKİ eşit kollu terazi; "kutu" ağırlığı yazılmayan eş turuncu kutu, sayılar ağırlık (en çok 3 karakter); kefede en çok 8 parça
- {"tur":"alan","ust":["20","3"],"sol":["6"],"ic":[["",""]],"en":[6,2],"boy":[3]} parçalara bölünmüş dikdörtgen (dağılma modeli); üst ve sol yazılar kenar uzunlukları, ic hücre yazıları
- {"tur":"oruntu","adimlar":[{"kare":[[0,0]]},{"kare":[[0,0],[1,0],[0,1]]}]} şekil örüntüsünün 2-4 adımı yan yana, altında "1. adım", "2. adım"... Her adımda "kare" ve "daire": birim hücrenin sol alt köşesi; "cop" (kibrit çöpü): [x1,y1,x2,y2]. Parça listelerini Python'la üret. İsteğe bağlı "yazi":["1. adım","2. adım","4. adım"]. Adım başına en çok 20 parça
- {"tur":"kod","satirlar":["Başla","Bir sayı gir","3 ile çarp","Yazdır","Bitir"]} numaralı adımlar; en çok 8 satır, satır en çok 42 karakter
- {"tur":"akis","adim":[{"tip":"uc","yazi":"Başla"},{"tip":"veri","yazi":"20 sayısını gir"},{"tip":"islem","yazi":"4 çıkar"},{"tip":"karar","yazi":"Sonuç 0 mı?","hayir":2},{"tip":"uc","yazi":"Bitir"}]} akış şeması. tip: uc, veri (gir/yazdır), islem, karar. Kararda Evet aşağı iner; "hayir": geri dönülen adımın sırası (0'dan). En çok 8 adım; yazı en çok 26, kararda 18 karakter
- {"tur":"torba","torbalar":[{"ad":"A","toplar":{"turuncu":3,"beyaz":1}}]} içi görünen torbalar, 1-3 torba, torbada en çok 12 (3 torbada 9) top; renkler turuncu, yesil, gri, beyaz (topta baş harf yazar)
- {"tur":"cark","dilimler":["mavi","turuncu","yesil","gri"]} eş dilimli çark, renk adları yanında yazar; isteğe bağlı "yazi":["1","2",...]
- {"tur":"spektrum","bolme":4,"noktalar":[{"ad":"K","deger":0.1}]} 0 (imkânsız) - 1 (kesin) olasılık çizgisi, bolme: kaç eş aralık çizgisi
- {"tur":"alan","ust":["x","3"],"sol":["x","2"],"ic":[["x²","3x"],["2x",""]],"en":[3,2],"boy":[3,1.5]} bölünmüş dikdörtgen
- {"tur":"iletki","isinlar":[{"ad":"A","aci":0},{"ad":"B","aci":40}]} iletki üzerinde O merkezli ışınlar; dış sıra sağdan 0-180, iç sıra soldan 0-180
- {"tur":"geo","nokta":{"A":[0,0],"B":[10,0],"_p":[5,4]},"dogru":[["A","B"]],"kesik":[["_p","A"]],"yay":[["A",6.4,-50,50]],"yazi":[[2.5,-1,"5 cm"]]} genel çizim, birim 0-18 arası; isteğe bağlı "cember":[["A",3]] (merkez, yarıçap), "dik":[["B","A","C"]] (B köşesinde dik açı işareti); adı _ ile başlayan noktaya harf yazılmaz; yay: merkez, yarıçap, başlangıç ve bitiş açısı
- "geo" ekleri: "aci":[["B","A","C","40°"]] (köşe B, kollar A ve C; yay ve yazı kendiliğinden, YAZIYI BÖYLE KOY, "yay" kullanma), "es":[["A","B",1]] (eş kenar çizgisi, sayı çizgi adedi), "ok":[["_p","_q"]] (iki ucu oklu doğru), "noktasiz":true (_ ile başlayan noktalara nokta konmaz). Köşeleri açı ölçülerine göre trigonometriyle hesapla: yazılan derece çizimle 6 dereceden çok ayrılırsa HATA verir. Bulunacak açıyı da gerçek büyüklüğünde çiz. Çizim 14-18 birim genişlikte olsun, kısa kenar 5 birimden küçük olmasın
"kareli" içinde "dogru" uçlarına harf: [x1,y1,x2,y2,"d"]; "nokta": [x,y,"A"].

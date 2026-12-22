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

Ek kurallar (önceki partilerde düzeltilenler):
- Uzunluğu/ölçüyü şekle değil köke yaz. Cevap şekilden yalnız sayarak çıkmasın diye bir adım daha iste (z1 hariç).
- Her yanlış şıkkın değerini hata cümlesinden yeniden hesapla; tutmuyorsa cümleyi ya da şıkkı değiştir.
- Kesri kısa yaz: "$2\dfrac{3}{7}$". Kesir "en sade" istenmiyorsa denk iki şık olmasın.

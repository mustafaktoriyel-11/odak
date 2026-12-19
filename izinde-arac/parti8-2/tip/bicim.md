# Biçim ve kalite kuralları (8. sınıf, 2. parti)
Çıktı: tek JSON dosyası, soru nesnelerinin listesi. Her nesne:
- `tip`: tip listesindeki kod (ör. "U3")
- `konu`: başlıktaki kimlik, ör. "8.3.1" (ad DEĞİL); `kazanim`, `zorluk`: tip listesinden aynen
- `s`: soru kökü, en çok 380 karakter
- `o`: tam 4 şık, her biri en çok 110 karakter. **DOĞRU ŞIK HER ZAMAN İLK SIRADA** (karıştırmayı kod yapar)
- `hata`: 3 öge; 2., 3., 4. şıkkı işaretleyen öğrencinin yaptığı hata (kısa, somut; "dikkatsizlik" yazma)
- `a`: kısa çözüm, en çok 380 karakter. Şık harfine gönderme yapma
- `grafik`: isteğe bağlı, aşağıdaki biçimlerden biri. SVG YAZMA, çizimi kod yapar

Matematik `$...$` içinde (KaTeX). Ondalık virgül `0{,}25`, derece `^\circ`, yüzde `$\%20$`. JSON'da ters bölü çift yazılır (`\\sqrt{2}`). Kesir `\\dfrac` (`\\frac` değil). `\begin`, `\text` ve benzeri ortamlar yok; birim `$` dışında yazılır.

Kalite:
- Özgün olsun. Kitap, deneme, çıkmış LGS sorusu ya da bunların sayısı değiştirilmiş hâli YASAK. Tip listesindeki örnekleri ve "ZATEN VAR" satırlarındakileri de yineleme.
- Yalnız yazılı kazanım. Tip listesindeki SINIR satırlarına uy.
- Tek doğru cevap; kök tek anlamlı. Gereken her bilgi kökte ya da şekilde. Gereksiz süs ve uzun hikâye yok; hikâye varsa gerçekçi sayılar.
- Her yanlış şık gerçek bir öğrenci hatasının SONUCU olsun: hatayı yap, çıkan sayıyı yaz. Hiçbir yanlış şık başka bir yorumla doğru olamaz.
- Zor soru = çok adımlı düşünme, uzun işlem değil.
- Doğru, sade Türkçe. Olumsuz kök BÜYÜK harfle (DEĞİLDİR, YANLIŞTIR). "Buna göre" bir kökte en çok bir kez. Doğru şık diğerlerinden belirgin uzun olmasın.
- Öncüllü (I, II, III) soru bütün dosyada en çok 3 tane. Aynı tipin soruları birbirinden yapıca farklı olsun (yalnız sayı ya da isim değişmesin). Şık uzunlukları doğruyu ele vermesin.
- "ZATEN VAR" listesindeki sorulara yapıca benzeyen soru da yazma.

Grafik biçimleri:
- {"tur":"sutun"|"cizgi","baslik":"...","etiketler":["Pzt",...],"seriler":[{"ad":"A","degerler":[..]},...],"deger_goster":true,"adim":10}
  1-3 seri, en çok 6 etiket (en çok 7 harf). deger_goster false ise `adim` aralıklı yatay çizgiler çizilir; bütün değerler adımın katı olmalı.
- {"tur":"daire","dilimler":[{"ad":"Spor","aci":120,"yazi":"120°"},...]} en çok 4 dilim, açı toplamı 360; `yazi` göstergede adın yanına yazılır, "" ise yalnız ad görünür.
- {"tur":"tablo","satirlar":[["Tür","Sayı"],["Roman","12"]]} en çok 4 sütun, 6 satır, düz metin (KaTeX yok).
- {"tur":"dogru","min":3,"max":8,"noktalar":[{"ad":"A","deger":4.47}]} tam sayı çentikli sayı doğrusu.
- {"tur":"cark","dilimler":["mavi","turuncu","yesil","gri",...]} eş dilimli çark.
- {"tur":"alan","ust":["x","3"],"sol":["x","2"],"ic":[["x²","3x"],["2x",""]],"en":[3,2],"boy":[3,1.5]} parçalara bölünmüş dikdörtgen; düz metin, boş göz "" ya da "?".
- {"tur":"kesik","buyuk":"a","kucuk":"b"} köşesinden küçük kare kesilmiş büyük kare.
Grafiği olan kökte "Grafikte/Tabloda/Şekilde ..." diye söz et; grafikteki değerleri kökte yineleme.

Bitirmeden önce: her cevabı ve her yanlış şıkkı küçük bir Python betiğiyle hesapla; `python3 /home/claude/parti8/arac/kontrol.py DOSYA` çalıştır, 0 HATA olana dek düzelt. Depoyu gezme, web'e bakma, başka dosya okuma. Son mesajın tek satır olsun: "N soru yazıldı".

import runpy
_=runpy.run_path('/home/claude/odak/izinde-arac/parti9-5/tip/liste.py'); ORT=_['ORT']; IST=_['IST'].replace(', OLASILIK','')
SEC=('9-0205','9-0257')
G=r'''SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon, dizi/toplam sembolü YOK.
'''
OLA=r'''OLASILIK DİLİ (hep böyle kullan):
- Var: deney, çıktı, örnek uzay, olay, göreli sıklık, deneysel olasılık, teorik olasılık, tümleyen, ayrık olan/olmayan olay, "ve", "veya" (en az biri). En çok ÜÇ aşamalı deney (üç para gibi). Araçlar: hilesiz madeni para (yazı Y / tura T), hilesiz zar, eş dilimli çark, özdeş kart/top.
- YOK: $P(A)$ gösterimi, bağımlı/bağımsız olay ve "olasılıkları çarpma" kuralı, koşullu olasılık ("... olduğu bilindiğine göre olasılık"), geri koymalı/koymasız ardışık çekiliş, kombinasyonla sayma, büyük sayılar yasası adı, dört aşamalı deney. Çözümde iki aşamalı olasılık, eş olasılıklı çıktılar SAYILARAK bulunur (tablo, liste, ağaç).
- Deney sonucu kesinlik vermez: "kesinlikle", "yaklaşık", "beklenir" sözlerini doğru kullan. Olasılık şıkları sadeleştirilmiş `\dfrac` ya da yüzde olsun.
'''
L={
'A':(['9.6.1','harman'],r'''# Tip listesi A: 9. sınıf, 42 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 28'inde şekil olsun.
'''+G+ORT+IST+r'''
## 9.6.2 Başkalarının veri yorumlarını tartışma (14 soru) | `konu` "9.6.2", `kazanim` YAZMA
Bir haber, reklam, rapor ya da kişinin nicel veriye dayalı sonucu verilir; öğrenci sonucu veriyle sınar: hatayı ya da yanlılığı bulur, sonucu çürütür ya da kabul eder. Resmî sayfadaki dil: "yanlı, yanlış veya eksik bilgi". Sonuç olasılık içermez. Kişilere iddiayı tırnak içinde söylet; doğru şık iddianın neden doğru/yanlış olduğunu veriye dayandırsın.
Hatalar: ortalamayı "çoğunluk" sanma; bir uçtaki büyük değerin ortalamayı çektiğini görmeme; kutunun uzun bölümünde daha çok veri var sanma; az kişiden, gönüllülerden, tek yerden genelleme; farklı büyüklükteki grupları sayıyla karşılaştırma; birlikte görülmeyi neden-sonuç sanma; açıklığı standart sapma yerine koyma.
- Y1 | z 1,1,2,2 | Grafik ("nokta", "histogram", "kutu", "noktalar") ve bir yorum: yorum veriyle uyuşuyor mu, hangi değer onu çürütür; birkaç yorumdan veriyle uyuşmayanı bulma.
- Y2 | z 1,2,2 | Sunuş yanıltması: aynı veriden işine gelen özetin seçilmesi (ortalama/ortanca/tepe değer), yazılmayan bilgi, aynı verinin farklı gruplanmış histogramları.
- Y3 | z 1,2,2 | Örneklem ve soru yanlılığı: sonuç kimlere genellenebilir, raporda hangi bilgi eksik, yönlendiren anket sorusu.
- Y4 | z 1,2,3,3 | Çürüt ya da kabul et: iki kişinin zıt yorumundan hangisi, hangi gerekçeyle; yorumun doğru olması için gereken ek bilgi; hem doğru hem yanlış bölümü olan sonuç.
## 9.6.1 Veri dağılımları, son tekrar (12 soru) | `konu` "9.6.1"; `kazanim` T1 ve T4'te "9.6.1-2", T2'de "9.6.1-3", T3'te "9.6.1-4"
ZATEN VAR listesinde bu konudan 80'den çok soru var; DÜŞÜNCESİ onlardan farklı olsun.
- T1 | z 1,1,2 | Nokta grafiği ve histogram: bir özet verilip öbürünü bulma, iki gösterim arasında geçiş.
- T2 | z 1,2,3 | Çeyrekler ve kutu grafiği: eksik beş sayıyı verilen bağıntılardan bulma, kutu ile nokta grafiğini eşleme.
- T3 | z 1,2,2 | Standart sapma (kavram): veri kümesi değiştirme, ortalaması aynı üç veri, hangi bilgi yayılmayı anlatır.
- T4 | z 2,2,3 | Bilinmeyenli veri: ortalama, ortanca, tepe değer ve açıklık koşullarını birlikte sağlayan değer(ler).
## HARMAN: 16 soru
Her biri konulardan EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `tip` "H1" ... "H16"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2; `zorluk` ile karıştırma). GEÇERLİ kimlikler: 9.1.1, 9.1.2, 9.1.3, 9.1.4, 9.2.1, 9.2.2, 9.2.3, 9.3.1, 9.4.1, 9.4.2, 9.4.3, 9.4.4, 9.4.5, 9.5.1, 9.5.2, 9.7.2.
- Eski konular (12 soru, H1-H12; 9.6.* ve 9.7.* KULLANILMAZ, `kazanim` yalnız asıl konu 9.5.2 ise "9.5.3") | z 1,1,1,1,2,2,2,2,2,2,3,3 | Asıl konu: 9.1.2 (1), 9.1.3 (1), 9.1.4 (1), 9.2.1 (1), 9.2.2 (1), 9.2.3 (1), 9.3.1 (1), 9.4.1 (1), 9.4.4 (2), 9.4.5 (1), 9.5.2 (1).
- Teorik olasılık + eski konu (4 soru, H13-H16) | z 1,2,2,3 | `konu` "9.7.2", `kazanim` "9.7.2-2"; ikinci konu sırayla 9.1.2 (aralıktaki tam sayılar), 9.3.1 (üçgen eşitsizliği), 9.2.1 ya da 9.2.3 (doğrusal fonksiyon/eşitsizlik), 9.1.1 (köklü sayının rasyonel olması).
'''+OLA+r'''Konu bilgisi: 9.1.1 üslü-köklü, eşlenik; 9.1.2 aralık ve küme işlemleri; 9.1.3 sayı kümeleri ve özellikleri; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme; 9.4.2 eşlik/benzerlik koşulları; 9.4.3 paralelle benzer üçgen; 9.4.4 Tales, Öklid, Pisagor; 9.4.5 eşlik-benzerlik problemi; 9.5.1 algoritma; 9.5.2 "ve/veya/ya da/ise", "her/bazı". Alan oranı, açıortay/kenarortay teoremi, bileşke/ters fonksiyon, küp özdeşliği, sonsuz iç içe kök, "a*b" işlem tanımı, doğruluk tablosu YOK.
Algoritma varsa adımlar "kod" şeklinde olsun, kökte "(← : sağdaki değer soldakine yazılır.)" yazsın.
Geometri şekillerinde uzunluğu kökte adıyla ver ($|AB|=10$ cm); açılar "aci", dik açı "dik" ile; şekil ölçülerle orantılı, üçgen gerçekten kurulabilir olsun.
'''),
'B':(['9.7.1','9.7.2','SEKIZYEDI'],r'''# Tip listesi B: 9.7 Veriden olasılığa, 44 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 30'unda şekil olsun ("tablo", "sutun", "cizgi", "cark", "carklar", "agac", "kod", "nokta").
'''+G+ORT+OLA+r'''
SIRA KURALI: öğrenci 9.7.1 ve "9.7.2-1" sorularını iki aşamalı deneylerin olasılık HESABI işlenmeden çözer; bu ikisinde yalnız ortaokul bilgisi (tek aşamalı deneyde istenen/bütün durumlar) kullanılabilir.
Aynı deneyi (iki zar toplamı, üç para) partide en çok ikişer kez kullan. Bütün cevapları Python'da örnek uzayı tek tek sayarak bul.
Hatalar: göreli sıklıkta yanlış toplam kullanma; sayıyı oran yerine koyma; "art arda yazı geldi, sıra turada" sanma; az denemeden kesin yargı; deneysel değerin teorik değere eşit olması gerektiğini sanma; (1,2) ile (2,1)'i tek çıktı sayma; toplamların (2, 3, ..., 12) eş olasılıklı olduğunu sanma; "veya"da ortak çıktıyı iki kez sayma; aşama sayılarını çarpmak yerine toplama; "en az bir"i "tam bir" sanma.
## 9.7.1 Deneysel olasılık (18 soru) | `konu` "9.7.1", `kazanim` YAZMA
- G1 | z 1,1,2 | Tablo ya da grafikten göreli sıklık/deneysel olasılık; göreli sıklığı belli olan sonucun sayısı; bir satırı eksik tablo.
- G2 | z 1,2,2,3 | Deney sonucuna dayanarak tahmin: daha çok denemede yaklaşık kaç kez; iki ayrı serinin birleşik göreli sıklığı (oranların ortalaması DEĞİL); seri uzayınca oranın değişmesi.
- G3 | z 1,2,2 | Deneme sayısı arttıkça göreli sıklığın değişkenliğinin azalması ("cizgi" grafik ya da tablo): hangi satır en güvenilir tahmin, hangi grafik çok denemeli, yanlış yorum.
- G4 | z 1,2,2 | Yargı: çark/para hileli olabilir mi, torbanın içeriği hakkında tahmin, iki gözlemcinin farklı sonucu; kesin söylenemeyeni ayırma.
- G5 | z 1,2,2,2,3 | Gerçek yaşam verisi (üretim hatası, hava, spor, trafik) ile olasılık tahmini ve karar; benzetim (simülasyon) sonucunu okuma ya da rastgele sayıyla benzetim kuralını seçme.
## 9.7.2 Bütün durumları gösterme (10 soru) | `konu` "9.7.2", `kazanim` "9.7.2-1"
Olasılık DEĞERİ SORULMAZ; örnek uzay, çıktı sayısı, olayın çıktıları sorulur.
- U1 | z 1,1,2 | Ağaç şeması: uç sayısı, bir olayın çıktıları, eksik ya da yanlış dal.
- U2 | z 1,2,2 | Tablo: iki zar, iki çark, zar ile para; koşulu sağlayan kaç çıktı var.
- U3 | z 1,2 | Sistematik liste: eksik ya da iki kez yazılmış çıktı; örnek uzayı doğru yazan liste.
- U4 | z 2,3 | Olayların ortak çıktıları, tümleyenin çıktıları, ayrık olan/olmayan olay çifti (iki aşamalı deneyde).
## 9.7.2 Teorik olasılık hesabı (16 soru) | `konu` "9.7.2", `kazanim` "9.7.2-2"
- V1 | z 1,1,2,2 | İki ya da üç aşamalı deneyde bir olayın olasılığı (şekilden örnek uzayı kendisi kurar).
- V2 | z 1,2,2 | Tümleyen: "en az bir", "farklı", "olmama".
- V3 | z 1,2,2,3 | "ve" / "veya", ayrık olan ve olmayan olaylar; ortak çıktıyı bir kez sayma.
- V4 | z 2,3 | Oyun adil mi, hangi olay daha olasıdır, adil olması için kural değişikliği.
- V5 | z 1,2,3 | Tersten: olasılığı verilen deneyde eksik dilim/kart sayısı; verilen olasılığa uyan olay.
'''),
}

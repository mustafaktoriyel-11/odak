# Tip listesi A: 9.6.1 Tek nicel değişkenli veri dağılımları, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 40'ında şekil olsun ("nokta", "noktalar", "histogram", "kutu", "tablo").
SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon, dizi/toplam sembolü, olasılık hesabı YOK.
Ek kurallar (önceki partilerde çıkan hatalar):
- Her soruyu Python'da veriden GERÇEKTEN hesapla; yanlış şıkkın sayısı, hata cümlesindeki yanlışı yapınca çıkan sayı olsun.
- Şekil cevabı göstermesin; şekildeki değer köke yinelenmesin. Uzun veri listesini köke değil tabloya ya da grafiğe koy.
- Aynı düşünceyi iki soruda yineleme; aynı veri kümesini ya da aynı kök kalıbını yeniden kullanma. Her soru başka cümleyle başlasın. Bağlamlar çeşitli ve gerçekçi olsun (spor, ulaşım, sağlık, hava, üretim, okul; hepsi "sınav puanı" olmasın), alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın. Sözel şıklarda tek doğru, tartışmasız doğru olsun; "en iyi/en uygun" sorularında öbür dördü açık bir nedenle yanlış olsun.
İSTATİSTİK TANIMLARI (hep böyle kullan):
- Ortanca: sıralı verinin ortasındaki değer; veri sayısı çiftse ortadaki iki değerin ortalaması. Tepe değer: en çok yinelenen değer. Açıklık: en büyük eksi en küçük.
- Alt çeyrek $Ç_1$: sıralı verinin alt yarısının ortancası; üst çeyrek $Ç_3$: üst yarısının ortancası; çeyrekler açıklığı $Ç_3-Ç_1$. Çeyrek hesabı isteyen her soruda VERİ SAYISI ÇİFT olsun. Formülde "Ç" kullanma: çeyrekleri kökte sözcükle yaz.
- Histogramda gruplar eşit genişliktedir; her grupta sol uç dâhil, sağ uç dâhil değil. Buna bağlı soruda kökte yaz.
- Kutu grafiği: en küçük, alt çeyrek, ortanca, üst çeyrek, en büyük değer. Kutu grafiğinden ortalama ve veri sayısı OKUNAMAZ; "her bölümde verilerin yaklaşık dörtte biri" bulunur. Tam sayı isteyen soruda veriler birbirinden farklı ve sayıları 4'ün katı desin.
- Standart sapma FORMÜLLE HESAPLANMAZ (resmî sınır): değeri hazır verilir ya da "ortalamadan uzaklıklara bakarak" karşılaştırılır.
SINIR (9.6.1): Var: nokta grafiği, histogram, kutu grafiği; aritmetik ortalama, ortanca, tepe değer, açıklık, çeyrekler açıklığı, standart sapma (kavram); araştırma sorusu, evren, örneklem, değişebilirlik. YOK: standart sapma/varyans formülü ve hesabı, ortalama mutlak sapma, kök-yaprak, "aykırı değer", "çarpık/simetrik dağılım", yüzdelik, normal dağılım, tabakalı/küme/sistematik örnekleme adları, histogramda grup genişliği formülü, iki değişken arasındaki ilişki, OLASILIK. "Çarpıklık" gerekiyorsa "bir uçtaki çok büyük değer" de.

Her soruda `konu` "9.6.1" ve ayrıca `kazanim` alanı: A tiplerinde "9.6.1-1", B tiplerinde "9.6.1-2", C tiplerinde "9.6.1-3". SIRA KURALI: öğrenci A sorularını grafik ve ortalama konusu işlenmeden, B sorularını çeyrek/kutu grafiği işlenmeden çözer. A'da yalnız ortaokul bilgisi (ortalama, açıklık) gerekebilir; A ve B'de çeyrek, kutu grafiği, standart sapma; C'de standart sapma GEÇMEZ.
Hatalar: sıralamadan ortanca alma; ortalamada kişi sayısı yerine farklı değer sayısına bölme; tepe değer yerine en yüksek sıklığı yazma; histogramda sütun yüksekliğini veri değeri sanma; açıklığı eksenin uçlarından alma; ortancayı en küçük ile en büyüğün ortası sanma; gönüllülerden ya da kolay ulaşılanlardan evrene genelleme; kutuda uzun bölümde daha çok veri var sanma; ortancayı kutunun tam ortası sanma.
## A: Araştırma süreci (12 soru; en çok 4 şekil, tablo olabilir)
- A1 | z 1,1,2 | İstatistiksel araştırma sorusu: cevabı değişen, nicel veri toplamayı gerektiren soru hangisidir; betimleme ile karşılaştırma sorusunu ayırma.
- A2 | z 1,2,2 | Evren ve örneklem: örneklemi evreni temsil etmeyen plan, rastgele seçim, sonucun hangi gruba genellenebileceği.
- A3 | z 1,2,3 | Değişebilirliğin kaynağı: doğal, ölçümden, müdahaleden, örneklemden. Türün ne demek olduğunu kökte bir cümleyle hatırlat.
- A4 | z 2,2,3 | Veri toplama planı: hangi değişken, ölçme aracı/birim karışıklığı, veriyi analize hazırlama (yanlış girilmiş kayıt, eksik veri), planın hangi soruyu yanıtlayamayacağı.
## B: Nokta grafiği, histogram, merkez ve açıklık (28 soru)
- B1 | z 1,1,2,2 | Nokta grafiğinden ortanca, tepe değer, ortalama, açıklık; grafiği verilen özeti sağlayacak biçimde tamamlama.
- B2 | z 1,1,2,2 | Histogram okuma: grup sayımı, toplam, belli sınırdan az/çok olanların oranı; hangi bilgi histogramdan OKUNAMAZ.
- B3 | z 1,2,2 | Veriden histogram: sınır değerinin hangi gruba gireceği, bilinmeyen sıklık, tabloyla uyuşan histogram.
- B4 | z 1,2,3 | Histogramdan ortancanın hangi grupta olduğu; ortalamanın ya da açıklığın alabileceği değerler için sınır.
- B5 | z 1,2,2,3 | Aritmetik ortalama: eksik veri, bir veri eklenince/çıkınca, farklı büyüklükte iki grubun birleşik ortalaması.
- B6 | z 1,2,2,3 | Ortancayı ve tepe değeri değiştiren/değiştirmeyen değişiklik; ortancası belli olan verideki bilinmeyen; iki şartı birden sağlayan veri.
- B7 | z 1,2,2 | Hangi özet uygun: bir uçta çok büyük değer varken ortalama ile ortanca; ortalama neden kimsenin değeri olmayabilir; tepe değerin işe yaradığı karar.
- B8 | z 1,2,3 | Her değere aynı sayının eklenmesi ya da aynı sayıyla çarpılması (birim çevirme) ortalama, ortanca, açıklığı nasıl değiştirir; yanlış girilmiş bir verinin düzeltilmesi.
## C: Çeyrekler ve kutu grafiği (16 soru)
- C1 | z 1,1,2 | Veriden (en çok 12 değer) alt/üst çeyrek ve çeyrekler açıklığı; nokta grafiğinden çeyrek.
- C2 | z 1,1,2 | Kutu grafiği okuma: açıklık, çeyrekler açıklığı, bir değerin üstünde/altında kalanların yaklaşık oranı.
- C3 | z 1,2,2 | Veriye ait kutu grafiğini kurma ya da seçme: şıklarda beş sayı; şekildeki kutunun hangi veriye ait olabileceği.
- C4 | z 2,2,3 | Kutu grafiğinden kesin söylenebilen ve söylenemeyen; bölümün uzunluğu ile içindeki veri sayısı farkı.
- C5 | z 2,2,3,3 | Bir verinin değişmesi/eklenmesiyle beş sayının hangisi değişir; bilinmeyen verileri çeyreklerden bulma; aynı veri için histogram ile kutu grafiğini eşleştirme.

## ZATEN VAR (bunlara benzer yazma)

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde $x=-1$ ve $x=4$ doğruları ile $P(2,3)$ noktası verilmiştir. $P$ noktası önce $x=-1$, sonra $x=4$ doğrusuna göre yansıtılarak $P_1$; önce $x=4$, sonra $x=-1$ doğrusuna göre yansıtılarak $P_2$ noktası elde ediliyor. $|P_1P_2|$ kaç birimdir?", "o": ["$40$", "$5$", "$10$", "$20$", "$0$"], "dogru": "$20$", "hata": ["İki sıranın kaydırmalarını ($20+20$) aynı yönde sanıp toplar.", "Doğrular arasındaki uzaklığı cevap sanır.", "Tek bir sıranın kaydırma miktarını ($2\\cdot5$) uzaklık sanır.", "DOĞRU", "Yansımaların sırasının sonucu değiştirmediğini sanır."], "a": "Paralel iki doğruya art arda yansıma, doğrular arası uzaklığın $2$ katı kadar öteleme verir; yönü sıraya bağlıdır. $P_1=(12,3)$, $P_2=(-8,3)$ bulunur. $|P_1P_2|=12-(-8)=20$ birim."}
{"s": "Bir otoparkta $A$ tarifesinde ilk $3$ saat için toplam $30$ TL alınır, sonraki her saat için $5$ TL eklenir. $B$ tarifesinde her saat için $8$ TL alınır. Park süresi tam saat olarak hesaplanıyor. $A$ tarifesinin $B$ tarifesinden daha ucuz olması için en az kaç saat park edilmelidir?", "o": ["$10$", "$4$", "$6$", "$5$", "$11$"], "dogru": "$6$", "hata": ["$30\\div3$ işlemini yapıp eşitlik sonucunu alır.", "Yalnız ilk $3$ saatlik sabit ücreti ($30$ TL) kullanır: $30<8t$.", "DOĞRU", "Ücretlerin eşit olduğu $5$ saati de $A$ için ucuz sayar.", "İlk $3$ saat kuralını unutup $5t+30<8t$ yazar."], "a": "$t>3$ için $A$ ücreti $30+5(t-3)=5t+15$ TL'dir. $5t+15<8t$ ise $t>5$ olur. $t\\le3$ için $A=30$ TL, $B=8t\\le24$ olduğundan $A$ ucuz değildir. $t=5$ iken ücretler eşittir; en az $6$ saat gerekir."}

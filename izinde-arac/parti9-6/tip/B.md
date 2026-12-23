# Tip listesi B: 9.7 Veriden olasılığa, 44 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 30'unda şekil olsun ("tablo", "sutun", "cizgi", "cark", "carklar", "agac", "kod", "nokta").
SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon, dizi/toplam sembolü YOK.
Ek kurallar (önceki partilerde çıkan hatalar):
- Her soruyu Python'da veriden GERÇEKTEN hesapla; yanlış şıkkın sayısı, hata cümlesindeki yanlışı yapınca çıkan sayı olsun.
- Şekil cevabı göstermesin; şekildeki değer köke yinelenmesin. Uzun veri listesini köke değil tabloya ya da grafiğe koy.
- Aynı düşünceyi iki soruda yineleme; aynı veri kümesini ya da aynı kök kalıbını yeniden kullanma. Her soru başka cümleyle başlasın. Bağlamlar çeşitli ve gerçekçi olsun (spor, ulaşım, sağlık, hava, üretim, okul; hepsi "sınav puanı" olmasın), alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın. Sözel şıklarda tek doğru, tartışmasız doğru olsun; "en iyi/en uygun" sorularında öbür dördü açık bir nedenle yanlış olsun.
OLASILIK DİLİ (hep böyle kullan):
- Var: deney, çıktı, örnek uzay, olay, göreli sıklık, deneysel olasılık, teorik olasılık, tümleyen, ayrık olan/olmayan olay, "ve", "veya" (en az biri). En çok ÜÇ aşamalı deney (üç para gibi). Araçlar: hilesiz madeni para (yazı Y / tura T), hilesiz zar, eş dilimli çark, özdeş kart/top.
- YOK: $P(A)$ gösterimi, bağımlı/bağımsız olay ve "olasılıkları çarpma" kuralı, koşullu olasılık ("... olduğu bilindiğine göre olasılık"), geri koymalı/koymasız ardışık çekiliş, kombinasyonla sayma, büyük sayılar yasası adı, dört aşamalı deney. Çözümde iki aşamalı olasılık, eş olasılıklı çıktılar SAYILARAK bulunur (tablo, liste, ağaç).
- Deney sonucu kesinlik vermez: "kesinlikle", "yaklaşık", "beklenir" sözlerini doğru kullan. Olasılık şıkları sadeleştirilmiş `\dfrac` ya da yüzde olsun.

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

## ZATEN VAR (bunlara benzer yazma)
- Şekildeki çark $8$ eş dilime ayrılmıştır. Çark bir kez çevrildiğinde ibrenin gösterdiği sayının $3$'ün ka
- Bir torbada renkleri dışında özdeş toplar vardır ve sayıları tablodaki gibidir. Torbadan rastgele bir top
- Şekildeki $10$ eş dilimli çark bir kez çevriliyor. İbrenin asal sayı gösterme olasılığı kaçtır?
- MATEMATİK sözcüğünün her harfi özdeş birer karta yazılıyor ve kartlar ters çevrilip karıştırılıyor. Rastg
- Bir sayı küpü atılıyor. “Üst yüze gelen sayı en az $5$'tir.” olayının tümleyeni hangisidir?
- $1$'den $20$'ye kadar numaralanmış özdeş kartlardan biri rastgele çekiliyor. “Çekilen sayı en az $8$'dir.
- Şekildeki $12$ eş dilimli çark bir kez çevriliyor. Aşağıdaki olaylardan hangisinin TÜMLEYENİNİN olasılığı
- Renkleri dışında özdeş $35$ topun bulunduğu bir torbadan rastgele bir top çekiliyor. Topun mavi olma olas
- Bir torbada renkleri dışında özdeş kırmızı ve yeşil toplar vardır. Rastgele çekilen topun kırmızı olma ol
- Bir torbadaki renkleri dışında özdeş toplardan $18$ tanesi sarıdır. Rastgele çekilen bir topun sarı OLMAM
- Bir torbada renkleri dışında özdeş kırmızı, beyaz ve siyah toplar vardır. Rastgele çekilen topun renk ola
- Bir torbadaki renkleri dışında özdeş topların sayıları tablodaki gibidir. Rastgele çekilen bir topun kırm
- Tablo bir sınıftaki öğrencileri gösteriyor. Sınıfa sonradan $2$ gözlüklü kız öğrenci katılıyor. Bundan so
- Bir torbadaki renkleri dışında özdeş topların sayıları tablodaki gibidir. Ece, “Her renkten $3$ top daha 
- Bir sayı küpü atılıyor. Aşağıdaki olay çiftlerinden hangisinde iki olayın olasılıkları eşittir?
- Şekildeki $12$ eş dilimli çark bir kez çevriliyor. Aşağıdaki olaylardan hangisinin olasılığı, “$4$'ün kat
- Şekildeki $10$ eş dilimli çark bir kez çevriliyor. Aşağıdaki olay çiftlerinden hangisi eşit olasılıklıdır
- Bir torbadaki renkleri dışında özdeş topların sayıları tablodaki gibidir. Rastgele çekilen topun kırmızı 
- Bir torbadaki renkleri dışında özdeş topların sayıları tablodaki gibidir. Bir miktar sarı top çıkarılıp y
- Şekildeki $12$ eş dilimli çarkın boş dilimlerinin her birine K ya da L yazılacaktır. K gelmesi ile L gelm
- Cem, “Sayı küpünü attığımda ya $6$ gelir ya da gelmez. Öyleyse bu iki olay eşit olasılıklıdır.” diyor. Ce
- Şekildeki çark $1$, $2$ ve $3$ numaralı dilimlerden oluşuyor; dilimlerin merkez açıları yanda yazılıdır. 
- $1$'den $15$'e kadar numaralı özdeş kartlardan biri rastgele çekilecektir. Sayı $3$'ün katıysa Selin, asa
- Bir oyunda torbadan çekilen topun rengine göre üç oyuncudan biri kazanacaktır. Toplar renkleri dışında öz
- Bir sayı küpü atılıyor. Aşağıdaki olay çiftlerinden hangisi ayrık olaylardır?
- Şekildeki $12$ eş dilimli çark bir kez çevriliyor. Aşağıdaki olay çiftlerinden hangisi ayrık DEĞİLDİR?
- Özdeş beş kartın her birine tablodaki gibi bir şekil ve bir sayı çizilmiştir. Kartlardan biri rastgele se
- $1$'den $30$'a kadar numaralanmış özdeş kartlardan biri çekiliyor. “Çift sayı gelmesi” ile “$5$'in katı g
- Özdeş kartlarda $4$, $7$, $9$, $12$, $15$, $16$ ve $18$ sayıları yazılıdır. “$3$'ün katı gelmesi” ile “çi
- Şekildeki $10$ eş dilimli çark bir kez çevriliyor. “Asal sayı gelmesi” ile “$4$'ten büyük sayı gelmesi” o
- Bir sayı küpü atılıyor. Hangi olay, “$3$'ten küçük sayı gelmesi” olayıyla ayrık olduğu hâlde onun tümleye
- $1$'den $8$'e kadar numaralı özdeş kartlardan biri çekiliyor. Hangi olay çifti hem ayrık hem de eşit olas
- $1$'den $12$'ye kadar numaralı özdeş kartlardan biri çekiliyor. Tablonun her satırında iki olay verilmişt
- $1$'den $12$'ye kadar numaralı özdeş kartlardan biri çekiliyor. A olayı “$3$'ün katı gelmesi”dir. Aşağıda
- Nisan ayının $30$ gününe ait özdeş takvim yapraklarından biri rastgele seçiliyor. Seçilen yapraktaki gün 
- KELEBEK sözcüğünün her harfi ayrı bir özdeş karta yazılıp kartlar karıştırılıyor. Rastgele seçilen kartta
- $1$'den $25$'e kadar numaralı özdeş kartlardan biri rastgele çekiliyor. “Çekilen sayı iki basamaklıdır.” 
- Bir raftaki kitapların türlerine göre sayıları tabloda verilmiştir. Rastgele bir kitap alınıyor. “Kitap r
- $60$ özdeş biletten biri rastgele seçiliyor. Seçilen biletin ikramiyeli olma olasılığı $\%15$'tir. İkrami
- Renkleri dışında özdeş mandalların bulunduğu bir sepetten rastgele bir mandal alınıyor. Tabloya göre sepe
- Bir kutudaki renkleri dışında özdeş kalemlerin sayıları tablodadır. Kutuya $3$ mavi kalem eklenip $1$ bey
- Tablodaki renkleri dışında özdeş toplardan rastgele biri çekilecek. Aslı, “Önce $2$ kırmızı, $2$ yeşil to
- Bir kutudaki düğmelerin sayıları tablodadır. Dokununca ayırt edilemeyen bu düğmelerden biri rastgele alın
- $1$'den $20$'ye kadar numaralı özdeş kartlardan biri rastgele çekiliyor. Aşağıdaki olay çiftlerinden hang
- Şekildeki $10$ eş dilimli çark bir kez çevrildiğinde tek sayı gelmesi ile çift sayı gelmesi eşit olasılık
- $30$ özdeş kartın her birinde daire, kare ya da üçgen vardır. Tablodaki olasılıkları eşitlemek için bazı 
- Şekildeki çark bir kez çevrilecek; ibre kimin harflerinden birinde durursa o oyuncu kazanacaktır. Hangi p
- Bir sayı küpü atılıyor. Asal sayı gelirse Ela, ikiden fazla böleni olan bir sayı gelirse Mert kazanıyor; 
- Şekildeki çark çevrilince tek sayı gelirse Ada, çift sayı gelirse Bora kazanacaktır. Oyunu adil yapmak iç
- Yılın on iki ayının adları özdeş kartlara yazılıp bir kart rastgele çekiliyor. Aşağıdaki olay çiftlerinde
- $1$'den $10$'a kadar numaralı özdeş kartlardan biri rastgele çekiliyor. Aşağıdaki olay çiftlerinden hangi
- $1$'den $20$'ye kadar numaralı özdeş kartlardan biri rastgele çekiliyor. “Asal sayı” ile “■'den büyük say
- Şekildeki $12$ eş dilimli çark bir kez çevriliyor. İbrenin gösterdiği sayının hem $12$'nin böleni hem de 
- Bir sayı küpü atılıyor. Aşağıdaki olay çiftlerinden hangisi eşit olasılıklı olduğu hâlde ayrık DEĞİLDİR?
- $1$'den $10$'a kadar numaralı özdeş kartlardan biri rastgele çekiliyor. K: çift sayı, L: tek sayı, M: asa
- $1$'den $12$'ye kadar numaralı özdeş kartlardan biri rastgele çekiliyor. Hangi olay, “asal sayı” olayı il
- Şekildeki çark $8$ eş dilimlidir. Çark bir kez çevrildiğinde okun, mutlak değeri $0{,}8$'den küçük bir sa
- Daire biçimindeki çark K, L, M, N bölgelerine ayrılmıştır. K'nin merkez açısının L'ninkine oranı $2$'dir.
- Bir torbada $4$ sarı, $6$ yeşil ve $5$ beyaz bilye vardır. Torbadan rastgele bir bilye çekiliyor. Her bil
- Şekildeki çark $8$ eş dilime ayrılmıştır. Çark çevrilip durduğunda sabit gösterge bir dilimi gösterir. Gö
- Bir torbada $2$ kırmızı ve $7$ mavi bilye vardır. Aşağıdakilerden hangisi doğrudur?
- Düzgün bir zar atıldığında üst yüze gelen sayının $6$'nın çarpanı olma olasılığı kaçtır?
- Bir olayın olma olasılığı $\dfrac{3}{8}$ ise bu olayın olmama olasılığı kaçtır?
- $1$'den $20$'ye kadar ($1$ ve $20$ dahil) numaralanmış $20$ özdeş kart bir kutuya konuyor. Kutudan rastge
- Aşağıdaki olaylardan hangisinin olma olasılığı $0$'dır?
- Aşağıdaki torbalardan hangisinden rastgele bir top çekildiğinde kırmızı top gelme olasılığı $\dfrac{1}{2}
- Bir torbada $3$ kırmızı ve birkaç mavi top vardır. Torbadan rastgele bir top çekildiğinde kırmızı gelme o
- $40$ öğrencinin bulunduğu bir sınıfta $18$ kız öğrenci vardır. Sınıftan rastgele seçilen bir öğrencinin e
- Aşağıdakilerden hangisi bir olayın olasılık değeri OLAMAZ?
- Bir çarkın $5$ eş diliminden $2$ tanesi mavi, $1$ tanesi sarı ve $2$ tanesi kırmızıdır. Çark çevrildiğind
- Haftanın günlerinden biri rastgele seçiliyor. Seçilen günün adında "a" harfi bulunma olasılığı kaçtır?
- Bir sınıfta nöbet tutacak bir öğrenci $8$ kişi arasından kura ile belirlenecektir. Her öğrencinin seçilme
- Aşağıdaki olaylardan hangisinin olma olasılığı $1$'dir?
- Bir torbada $2$ kırmızı, $5$ mavi, $3$ sarı ve $4$ yeşil top vardır. Torbadan rastgele bir top çekildiğin
- Şekildeki çark $12$ eş dilime ayrılmıştır. Çark çevrilip durduğunda ok bir dilimi göstermektedir. Buna gö
- Bir torbada $3$ kırmızı ve $5$ mavi top vardır. Torbaya kaç kırmızı top eklenirse torbadan rastgele çekil
- $1$'den $30$'a kadar ($1$ ve $30$ dahil) numaralanmış $30$ özdeş kart bir kutuya konuluyor. Kutudan rastg
- Ali, "Zar atıldığında $6$ gelir ya da gelmez; iki durum olduğu için $6$ gelme olasılığı $\dfrac{1}{2}$'di
- MATEMATİK kelimesindeki her harf ayrı bir karta yazılıp kartlar bir torbaya konuyor. Torbadan rastgele çe
- Bir torbada $24$ top vardır. Torbadan rastgele çekilen bir topun kırmızı olmama olasılığı $\dfrac{5}{8}$'
- A torbasında $3$ kırmızı, $5$ mavi; B torbasında $5$ kırmızı, $7$ mavi; C torbasında $6$ kırmızı, $10$ ma
- Bir torbadaki kırmızı top sayısı mavi top sayısının $2$ katıdır. Torbada ayrıca $6$ yeşil top vardır ve r
- Bir kutuda 7 kırmızı kart vardır. Mor kart sayısı kırmızı kart sayısından 5 fazla, yeşil kart sayısı ise 
- Şekildeki eş dilimli çark çevrilip kendiliğinden durduğunda ok bir renkte kalacaktır. Aşağıdakilerden han
- Bir torbada yalnız renkleri farklı $8$ kırmızı, $5$ mavi ve $2$ yeşil top vardır. Torbadan rastgele bir t
- Bir torbada yalnızca sarı, yeşil ve kırmızı toplam 12 top vardır. Her renkten en az bir top vardır. Sarı 
- Bir sınıfta $14$ kız ve $12$ erkek öğrenci vardır. Sınıf listesinden bakmadan bir öğrenci seçilecektir. H
- Bir torbada $9$ sarı, $5$ yeşil, $9$ mor ve $4$ beyaz top vardır. Torbadan rastgele bir top çekiliyor. Aş
- Yüzleri $1$'den $20$'ye kadar numaralanmış, yirmi yüzlü düzgün bir zar atılıyor. Üst yüze $13$ gelme olas
- Bir çekilişte aynı büyüklükteki, farklı numaralı kuponlardan biri rastgele çekilecektir. Her kuponun çeki
- Aşağıdaki deneylerin hangisinde sonuçlar eş şanslı DEĞİLDİR?
- Bir torbada yalnız $5$ yeşil bilye vardır. Torbadan bakmadan bir bilye çekildiğinde bilyenin yeşil olma o
- Bir olayın olma olasılığı, olmama olasılığının $4$ katıdır. Bu olayın olma olasılığı kaçtır?
- Bir olayın olasılığı $\dfrac{x}{12}$'dir. Bu olay ne imkânsız ne de kesin bir olay olduğuna göre $x$'in a
- $1$'den $25$'e kadar ($1$ ve $25$ dahil) numaralanmış $25$ özdeş kart bir torbaya konuyor. Torbadan rastg
- Tabloda bir futbol takımının sezon boyunca oynadığı $20$ maçın sonuçları verilmiştir. Takımın oynadığı ma
- Bir sınıfta $12$ kız ve $8$ erkek öğrenci vardır. Kızların $5$'i, erkeklerin $3$'ü gözlük kullanmaktadır.
- İki basamaklı her doğal sayı ayrı bir karta yazılıp kartlar bir torbaya konuyor. Torbadan rastgele çekile
- Bir sınıfta kız öğrenci sayısı erkek öğrenci sayısından $4$ fazladır. Sınıftan rastgele seçilen bir öğren
- Bir torbada $4$ sarı ve $8$ mavi top vardır. Torbaya $6$ sarı top eklenirse rastgele çekilen bir topun sa
- Bir torbada $6$ kırmızı ve $10$ mavi top vardır. Torbaya $4$ kırmızı top eklenip torbadan bir miktar mavi
- Grafikte bir okuldaki dört $8$. sınıf şubesinin öğrenci sayıları gösterilmiştir. Bu öğrenciler arasından 
- Grafikte bir yarışmaya katılanların branşlara göre dağılımı merkez açılarıyla gösterilmiştir. Sosyal dili
- A çarkı $8$ eş dilime ayrılmış ve dilimlerden $3$'ü maviye boyanmıştır. B çarkı $12$ eş dilime ayrılmıştı
- Üzerinde $1$'den $30$'a kadar ($1$ ve $30$ dahil) birer sayı yazan $30$ özdeş kart bir torbaya konuyor. T
- Bir torbadaki top sayısı, $20$'den büyük olan ve hem $4$'e hem $6$'ya kalansız bölünebilen en küçük sayıd
- Şekildeki $12$ eş dilimli çark çevrilip duruyor ve ok bir dilimi gösteriyor. Hangi rengin gelme olasılığı
- Şekildeki kareli tahta $20$ eş kareden oluşuyor. Rastgele seçilen bir birim karenin boyalı bölgede olma o
- Tabloda bir kutudaki kalemlerin renklerine göre sayıları verilmiştir. Kutudan rastgele alınan bir kalemin
- $1$'den $30$'a kadar numaralanmış kartlardan üzerinde $3$'ün katı yazanların tümü çıkarılıyor. Kalan kart
- $1$'den $30$'a kadar numaralanmış kartlardan biri çekiliyor, üzerindeki sayı $n$'dir. $\sqrt{n}$'nin, $a$
- Şekildeki $8$ eş dilimli çark çevrilip durduğunda okun gri OLMAYAN bir dilimi gösterme olasılığı kaçtır?
- $1$'den $40$'a kadar ($1$ ve $40$ dahil) numaralanmış özdeş kartlardan biri rastgele çekiliyor. Çekilen k
- Bir çekilişte $40$ eş bilet vardır. Tabloda hediye kazandıran biletlerin sayıları verilmiştir; kalan bile
- PAPATYA kelimesinin her harfi ayrı bir özdeş karta yazılıp kartlar bir torbaya konuyor. Torbadan rastgele
- Bir torbada $9$ beyaz ve $15$ siyah bilye vardır. Torbadan eşit sayıda beyaz ve siyah bilye çıkarılıyor. 
- $1$'den $24$'e kadar ($1$ ve $24$ dahil) numaralanmış özdeş kartlardan biri rastgele çekiliyor. Karttaki 
- Bir kutudaki özdeş kartların üzerinde $4$, $9$, $10$, $14$, $15$, $21$, $25$ ve $26$ sayıları yazılıdır. 
- Şekildeki $8$ eş dilimli çarkın her diliminde bir harf yazılıdır. Çark çevrilip durduğunda okun E harfli 
- Tabloda bir kutudaki düğmelerin renk ve delik sayısına göre dağılımı verilmiştir. Yalnız $4$ delikli düğm
- Tabloda bir torbadaki topların sayıları verilmiştir. Torbadan $2$ mor top çıkarıldıktan sonra rastgele bi
- Şekildeki $12$ eş dilimli çarkta $3$ dilim mavi, diğerleri gridir. Çark çevrildiğinde mavi gelme olasılığ
- Nisan ayı $30$ gündür. Bu ayın günlerinden biri rastgele seçiliyor. Seçilen günün tarih sayısında $2$ rak
- Bir bilgi yarışmasında $40$ özdeş soru kartından rastgele biri çekildiğinde tarih sorusu gelme olasılığı 

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde $x=-1$ ve $x=4$ doğruları ile $P(2,3)$ noktası verilmiştir. $P$ noktası önce $x=-1$, sonra $x=4$ doğrusuna göre yansıtılarak $P_1$; önce $x=4$, sonra $x=-1$ doğrusuna göre yansıtılarak $P_2$ noktası elde ediliyor. $|P_1P_2|$ kaç birimdir?", "o": ["$40$", "$5$", "$10$", "$20$", "$0$"], "dogru": "$20$", "hata": ["İki sıranın kaydırmalarını ($20+20$) aynı yönde sanıp toplar.", "Doğrular arasındaki uzaklığı cevap sanır.", "Tek bir sıranın kaydırma miktarını ($2\\cdot5$) uzaklık sanır.", "DOĞRU", "Yansımaların sırasının sonucu değiştirmediğini sanır."], "a": "Paralel iki doğruya art arda yansıma, doğrular arası uzaklığın $2$ katı kadar öteleme verir; yönü sıraya bağlıdır. $P_1=(12,3)$, $P_2=(-8,3)$ bulunur. $|P_1P_2|=12-(-8)=20$ birim."}
{"s": "Bir otoparkta $A$ tarifesinde ilk $3$ saat için toplam $30$ TL alınır, sonraki her saat için $5$ TL eklenir. $B$ tarifesinde her saat için $8$ TL alınır. Park süresi tam saat olarak hesaplanıyor. $A$ tarifesinin $B$ tarifesinden daha ucuz olması için en az kaç saat park edilmelidir?", "o": ["$10$", "$4$", "$6$", "$5$", "$11$"], "dogru": "$6$", "hata": ["$30\\div3$ işlemini yapıp eşitlik sonucunu alır.", "Yalnız ilk $3$ saatlik sabit ücreti ($30$ TL) kullanır: $30<8t$.", "DOĞRU", "Ücretlerin eşit olduğu $5$ saati de $A$ için ucuz sayar.", "İlk $3$ saat kuralını unutup $5t+30<8t$ yazar."], "a": "$t>3$ için $A$ ücreti $30+5(t-3)=5t+15$ TL'dir. $5t+15<8t$ ise $t>5$ olur. $t\\le3$ için $A=30$ TL, $B=8t\\le24$ olduğundan $A$ ucuz değildir. $t=5$ iken ücretler eşittir; en az $6$ saat gerekir."}

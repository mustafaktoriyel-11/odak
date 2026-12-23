# Tip listesi A: 9. sınıf, 42 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 28'inde şekil olsun.
SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon, dizi/toplam sembolü YOK.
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
SINIR (9.6.1): Var: nokta grafiği, histogram, kutu grafiği; aritmetik ortalama, ortanca, tepe değer, açıklık, çeyrekler açıklığı, standart sapma (kavram); araştırma sorusu, evren, örneklem, değişebilirlik. YOK: standart sapma/varyans formülü ve hesabı, ortalama mutlak sapma, kök-yaprak, "aykırı değer", "çarpık/simetrik dağılım", yüzdelik, normal dağılım, tabakalı/küme/sistematik örnekleme adları, histogramda grup genişliği formülü, iki değişken arasındaki ilişki. "Çarpıklık" gerekiyorsa "bir uçtaki çok büyük değer" de.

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
OLASILIK DİLİ (hep böyle kullan):
- Var: deney, çıktı, örnek uzay, olay, göreli sıklık, deneysel olasılık, teorik olasılık, tümleyen, ayrık olan/olmayan olay, "ve", "veya" (en az biri). En çok ÜÇ aşamalı deney (üç para gibi). Araçlar: hilesiz madeni para (yazı Y / tura T), hilesiz zar, eş dilimli çark, özdeş kart/top.
- YOK: $P(A)$ gösterimi, bağımlı/bağımsız olay ve "olasılıkları çarpma" kuralı, koşullu olasılık ("... olduğu bilindiğine göre olasılık"), geri koymalı/koymasız ardışık çekiliş, kombinasyonla sayma, büyük sayılar yasası adı, dört aşamalı deney. Çözümde iki aşamalı olasılık, eş olasılıklı çıktılar SAYILARAK bulunur (tablo, liste, ağaç).
- Deney sonucu kesinlik vermez: "kesinlikle", "yaklaşık", "beklenir" sözlerini doğru kullan. Olasılık şıkları sadeleştirilmiş `\dfrac` ya da yüzde olsun.
Konu bilgisi: 9.1.1 üslü-köklü, eşlenik; 9.1.2 aralık ve küme işlemleri; 9.1.3 sayı kümeleri ve özellikleri; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme; 9.4.2 eşlik/benzerlik koşulları; 9.4.3 paralelle benzer üçgen; 9.4.4 Tales, Öklid, Pisagor; 9.4.5 eşlik-benzerlik problemi; 9.5.1 algoritma; 9.5.2 "ve/veya/ya da/ise", "her/bazı". Alan oranı, açıortay/kenarortay teoremi, bileşke/ters fonksiyon, küp özdeşliği, sonsuz iç içe kök, "a*b" işlem tanımı, doğruluk tablosu YOK.
Algoritma varsa adımlar "kod" şeklinde olsun, kökte "(← : sağdaki değer soldakine yazılır.)" yazsın.
Geometri şekillerinde uzunluğu kökte adıyla ver ($|AB|=10$ cm); açılar "aci", dik açı "dik" ile; şekil ölçülerle orantılı, üçgen gerçekten kurulabilir olsun.

## ZATEN VAR (bunlara benzer yazma)
- Bir sağlık kulübü istatistiksel bir araştırma yapacaktır. Aşağıdakilerden hangisi istatistiksel araştırma sorusudur?
- Belediye, otobüs duraklarında bir anket yapacaktır. Aşağıdaki sorulardan hangisine verilecek cevaplar nicel veri olur?
- Ulaşım süreleriyle ilgili araştırma soruları hazırlanıyor. Aşağıdakilerden hangisi iki grubu karşılaştırmayı gerektiren istatistiksel bir araştırma sorusudur?
- Bir ilçedeki 9. sınıf öğrencilerinin günlük ekran süresi merak ediliyor. İlçedeki okulların öğrenci listelerinden kurayla $200$ tane 9. sınıf öğrencisi seçiliyor. Bu araş
- Bir spor salonu, tüm üyelerinin haftada kaç saat antrenman yaptığını tahmin etmek için $60$ üyeyle görüşecektir. Evreni temsil etmeye en uygun plan hangisidir?
- Bir lisede $240$ tane 9. sınıf öğrencisi vardır. Araştırmacı bunların listesinden kurayla $40$ öğrenci seçip boylarını ölçüyor. Bulunan sonuç en geniş olarak hangi gruba 
- Verilerdeki değişebilirlik doğal (bireyler arası farklar), ölçümden, müdahaleden ya da örneklemden kaynaklanabilir. Beş öğrenci aynı sıranın uzunluğunu aynı şerit metreyl
- Verilerdeki değişebilirlik doğal (bireyler arası farklar), ölçümden, müdahaleden ya da örneklemden kaynaklanabilir. Bir serada fidelerin boyları inceleniyor. Aşağıdaki fa
- Verilerdeki değişebilirlik doğal (bireyler arası farklar), ölçümden, müdahaleden ya da örneklemden kaynaklanabilir.
I. Aynı üretimden kurayla seçilen iki ayrı pil grubunu
- Tabloda beş öğrencinin dakika olarak istenen yürüme süreleri görülüyor. B, süresini saniye olarak yazdığını söylüyor; D ise kutuyu boş bırakmış. Veriler analize nasıl haz
- “Okulumuzdaki öğrencilerin sırt çantaları kaç kilogram geliyor?” sorusu araştırılacaktır. Karşılaştırılabilir veriler toplamak için hangi plan uygundur?
- Bir öğrenci, okulundan kurayla seçtiği 9. ve 10. sınıf öğrencilerinden tablodaki bilgileri toplamıştır. Aşağıdaki sorulardan hangisi bu verilerle YANITLANAMAZ?
- Nokta grafiği, bir sınıftan seçilen öğrencilerin hafta içinde spor yaptıkları gün sayılarını gösteriyor. Bu verilerin ortancası kaçtır?
- Bir sağlık merkezinde bazı hastaların bekleme süreleri dakika olarak nokta grafiğinde gösterilmiştir. Bekleme sürelerinin açıklığı kaç dakikadır?
- Grafikte, bir atölyede farklı günlerde üretilen hatalı parça sayıları verilmiştir. Gün başına ortalama hatalı parça sayısı kaçtır?
- Nokta grafiğine iki veri daha eklenecektir. Eklemeden sonra ortancanın $5{,}5$, açıklığın $6$ olması için hangi iki sayı eklenmelidir?
- Histogram, bir kargo şubesinin paketleri kaç saatte teslim ettiğini gösteriyor. Histograma göre toplam kaç paket teslim edilmiştir?
- Bir fidanlıktaki fidanların boyları histogramda gruplanmıştır. Her grup sol ucunu içerir, sağ ucunu içermez. Boyu en az $150$ cm olan kaç fidan vardır?
- Bir kütüphanede üyelerin günlük okuma süreleri histogramda verilmiştir. Gruplar sol ucu içerir, sağ ucu içermez. Üyelerin yüzde kaçı günde $30$ dakika veya daha uzun okum
- Histogramda bir servis firmasının bir gündeki yolculuk süreleri gösteriliyor; gruplar sol ucu içerir, sağ ucu içermez. Aşağıdakilerden hangisi bu histogramdan OKUNAMAZ?
- Histogramda gruplar sol ucu içerir, sağ ucu içermez. Bu verilere sonradan $30$ dakikalık yeni bir çağrı süresi eklenirse histogram nasıl değişir?
- Bir parkurdaki koşucuların süreleri histogramda verilmiştir; gruplar sol ucu içerir, sağ ucu içermez. $40$ dakikadan kısa sürede bitirenlerin sayısı, diğerlerinin sayısın
- Tablodaki dakika cinsinden süreler $0-10$, $10-20$, $20-30$, $30-40$ gruplarına ayrılıp histogram çizilecektir; her grup sol ucunu içerir, sağ ucunu içermez. Sütun yüksek
- Bir mahalledeki evlerin bahçesinde bulunan ağaç sayıları histogramda gruplanmıştır. Gruplar sol ucu içerir, sağ ucu içermez. Ortanca hangi gruptadır?
- Histogramdaki veriler, bir çağrı merkezinde tam sayı olarak kaydedilen görüşme süreleridir; gruplar sol ucu içerir, sağ ucu içermez. Bu verilerin açıklığı en çok kaç olab
- Bir oyunda oyuncuların topladığı tam sayı puanlar histogramda verilmiştir; gruplar sol ucu içerir, sağ ucu içermez. Puanların aritmetik ortalaması en az kaç olabilir?
- Bir büfenin beş günde sattığı simit sayıları tablodadır. Günlük ortalama satış $40$ olduğuna göre çarşamba günü kaç simit satılmıştır?
- Grafikteki verilere bir veri daha eklenince aritmetik ortalama $6$ oluyor. Eklenen veri kaçtır?
- Altı voleybolcunun boy ortalaması $178$ cm'dir. İçlerinden biri takımdan ayrılınca kalan oyuncuların boy ortalaması $180$ cm oluyor. Ayrılan oyuncunun boyu kaç santimetre
- İki yüzme grubunun bir parkuru tamamlama süreleri tabloda özetlenmiştir. İki grubun birlikte ortalaması $56$ saniye olduğuna göre B grubunda kaç yüzücü vardır?
- Nokta grafiğindeki veriler üzerinde yapılacak değişikliklerden hangisi ortancayı değiştirmez?
- Bir takımın altı maçta attığı sayılar $14$, $9$, $x$, $17$, $11$ ve $20$'dir. Bu verilerin ortancası $13$ olduğuna göre $x$ kaçtır?
- Ortancası $6$ ve tek tepe değeri $4$ olan veri grubu aşağıdakilerden hangisidir?
- Yalnız $8$ değerinde yeni veriler eklenerek grafikteki dağılım değiştirilecektir. Tek tepe değerin $8$ ve ortancanın en az $5$ olması için en az kaç tane $8$ eklenmelidir
- Bir kütüphaneye altı günde gelen ziyaretçi sayıları tablodadır; son gün okul gezisi düzenlenmiştir. Sıradan bir günü anlatmak için hangi özet daha uygundur?
- Bir apartmanda her ailenin çocuk sayısı kaydedilmiş ve aile başına ortalama $2{,}4$ çocuk bulunmuştur. Aşağıdakilerden hangisi kesinlikle doğrudur?
- Bir ayakkabı mağazası, en çok satılan tek numaradan ek sipariş verecektir. Tablodaki satışlara göre bu kararda hangi özet ve değer kullanılmalıdır?
- Tablo, bir servisin yolculuk sürelerinin özetidir. Her yolculuk $5$ dakika uzarsa yeni ortalama, ortanca ve açıklık sırasıyla kaç dakika olur?
- Bir takside ücret, $30$ TL açılışa kilometre başına $20$ TL eklenerek hesaplanıyor. Tablodaki özet bir günün yolculuk uzunluklarına aittir. Ücretlerin ortalaması ve açıkl
- Tablo, $9$ koşucunun kayıtlı sürelerinin özetidir. Kayıtlardan biri $59$ saniye iken yanlışlıkla $95$ saniye yazılmıştır. Düzeltmeden sonra ortalama ve ortanca ne olur?
- Tabloda sekiz sporcunun dinlenik nabız sayıları (atım/dakika) verilmiştir. Bu verilerin alt çeyreği kaçtır?
- Bir çiftlikte on kümesten bir günde toplanan kırık yumurta sayıları tabloda görülüyor. Verilerin çeyrekler açıklığı kaçtır?
- Nokta grafiği, on iki öğrencinin bir ayda okuduğu kitap sayılarını gösteriyor. Bu verilerin çeyrekler açıklığı kaçtır?
- Kutu grafiğinde bir okulda öğrencilerin proje için harcadıkları süreler gösterilmiştir. Sürelerin çeyrekler açıklığı kaç saattir?
- Bir kentte belli günlerde ölçülen öğle sıcaklıklarının kutu grafiği verilmiştir. Sıcaklıkların açıklığı kaç derecedir?
- Bir sınava giren $80$ kişinin tamamlama süreleri birbirinden farklıdır ve kutu grafiğinde özetlenmiştir. Kaç kişinin süresi alt çeyrekten uzundur?
- Bir durakta art arda ölçülen sekiz bekleme süresi (dakika) tablodadır. Kutu grafiği için en küçük değer, alt çeyrek, ortanca, üst çeyrek ve en büyük değer sırasıyla hangi
- Verilen kutu grafiği aşağıdaki veri gruplarından hangisine ait olabilir?
- Bir üretim hattının günlük ürün sayıları için tablodaki bilgiler verilmiştir. Bu verilerin kutu grafiğindeki beş değer küçükten büyüğe hangisidir?
- Bir marketin müşterilerinin kasada harcadığı süreler kutu grafiğiyle özetlenmiştir. Aşağıdakilerden hangisi bu grafikten söylenebilir?
- A ve B hatlarındaki otobüslerin yolculuk süreleri aynı eksende iki kutu grafiğiyle gösterilmiştir. Aşağıdakilerden hangisi kesinlikle doğrudur?
- Kutu grafiği, birbirinden farklı ve sayısı $4$'ün katı olan masa bekleme sürelerine aittir.
I. Sürelerin yarısı $40$ ile $50$ dakika arasındadır.
II. $15-25$ arasında, $4
- Sekiz teslimat süresinden oluşan tablodaki veriye $5$ ve $50$ dakikalık iki süre daha ekleniyor. Ortanca ve çeyrekler açıklığı nasıl değişir?
- Kayıtlar incelenirken tablodaki ölçümlerden $16$ olanın aslında $14$ olduğu anlaşılıyor. Düzeltme yapılınca kutu grafiğinin hangi değeri ya da değerleri değişir?
- Küçükten büyüğe sıralanmış $3$, $5$, $a$, $10$, $12$, $b$, $17$, $20$ verilerinin kutu grafiği şekildeki gibidir. $a+b$ kaçtır?
- Şekildeki histogramda gruplar sol ucu içerir, sağ ucu içermez. Bu verilerin en küçük değeri, alt çeyreği, ortancası, üst çeyreği ve en büyük değeri sırasıyla hangisi olab
- Aşağıdaki veri gruplarından hangisinin standart sapması $0$'dır?
- Bir servisin $8$ iş gününde durağa kaç dakika geç geldiği nokta grafiğinde gösterilmiştir. Gecikme sürelerinin standart sapması için hangisi doğrudur?
- Bir kargo görevlisi $5$ paketin kütlelerinin ortalamasını $12$ kg, standart sapmasını $0$ kg bulmuştur. Bu gruba $18$ kg'lık bir paket daha katılırsa altı paket için hang
- İki arkadaşın bir hafta boyunca gecelik uyku süreleri (saat) grafikte verilmiştir. İki veri grubu için hangisi doğrudur?
- Üç okçunun $6$'şar atışta aldığı puanlar grafikte gösterilmiştir. Puanların standart sapmaları büyükten küçüğe nasıl sıralanır?
- İki makineden alınan $12$'şer vidanın boyları (mm) sütun grafiğinde verilmiştir. Standart sapmalarla ilgili hangi açıklama doğrudur?
- Grafikteki K, L ve M veri grupları için I, II ve III numaralı ifadeler veriliyor.
I. K ile L'nin standart sapmaları eşittir.
II. M'nin standart sapması K'nınkinden büyükt
- Bir takımın boy ortalaması $168$ cm, standart sapması $5$ cm olarak hesaplanmıştır. Sonradan ölçüm aletinin herkesi $2$ cm kısa gösterdiği anlaşılmıştır. Doğru ortalama v
- Bir fidanlıktaki $8$ fidanın yaşları grafikte verilmiştir. Kayıtlar üzerinde yapılacak hangi değişiklik ortalamayı aynı bırakıp standart sapmayı küçültür?
- Beş dolum makinesinin şişelere koyduğu süt miktarları tabloda özetlenmiştir. Ortalaması $500$ mL'den en çok $2$ mL uzak olan makineler arasından en tutarlı çalışanı seçil
- Tabloda işe giden beş güzergâhın yolculuk süreleri özetlenmiştir. Ece, "ortalama + standart sapma" değeri $30$ dakikayı aşmayan güzergâhlardan ortalaması en küçük olanı s
- Bir okul, pil ömrü özetleri tablodaki markalardan "ortalama $-$ standart sapma" değeri en büyük olanı alacaktır. T markasının tek başına seçildiği bilindiğine göre T'nin 
- K ve L kuryelerinin teslimat süreleri kutu grafikleriyle gösterilmiştir. Grafiklere göre hangisi kesinlikle doğrudur?
- Üç üretim hattının günlük üretim adetleri kutu grafiklerinde verilmiştir. Çeyrekler açıklığı en küçük olan hattın açıklığı, çeyrekler açıklığı en büyük olan hattın açıklı
- A okulundan $40$, B okulundan $60$ öğrencinin okula geliş süreleri grafiktedir. Her okulda süreler birbirinden farklıdır. B'de $30$ dakikadan uzun sürede gelenler, A'daki
- İki kulüpteki öğrencilerin bir ayda okuduğu kitap sayıları grafiktedir. En az $3$ kitap okuyanların oranı hangi kulüpte daha büyüktür?
- Tabloda iki hattaki ürünlerin paketlenme süreleri gruplanmıştır; her grupta sol uç dâhil, sağ uç dâhil edilmez. Süresi $20$ dakikadan az olan ürünlerin yüzdesi, X hattınd
- İki grubun bir oyunda aldığı puanlar grafiktedir. B grubuna, hepsi $5$ puan alan yeni oyuncular katılacaktır. $4$ ve üzeri puan alanların oranının iki grupta eşit olması 
- "İlçemizde hanelerin günlük su tüketimi nasıl dağılıyor?" sorusu için $200$ haneden litre cinsinden veri toplanmıştır. Dağılımı görmek için en uygun gösterim hangisidir?
- Bir ziraat mühendisi iki sulama yönteminin her birinde $60$ fidanın boyunu ölçmüştür. "Hangi yöntemde boylar birbirine daha yakındır?" sorusunu yanıtlamak için ne yapmalı
- İki basketbolcunun aynı $20$ maçta attığı sayıların özeti tabloda verilmiştir. Yalnız bu bilgilere göre hangisi söylenebilir?
- Bir atölyede iki vardiyanın $30$ gün boyunca günlük kusurlu parça sayıları tabloda özetlenmiştir. Aşağıdakilerden hangisi bu verilerden ÇIKARILAMAZ?
- Bir teknik resimde beş çubuğun uzunlukları (cm) tabloda verilmiştir. Bu uzunlukların ortancası kaç santimetredir?
- Bir şehrin günlük en yüksek sıcaklıkları kutu grafiğindedir. Veriler $F(C)=1{,}8C+32$ ile fahrenhayta çevrilirse çeyrekler açıklığı kaç $^\circ$F olur?
- Tablodaki beş günlük satış adetlerinin aritmetik ortalaması $11$'dir. Buna göre bu verilerin açıklığı kaçtır?
- Bir koşucunun altı antrenman süresinden biri tabloda silinmiştir ($x$ dakika, pozitif gerçek sayı). Altı sürenin ortancasının alabileceği değerlerin kümesi hangisidir?
- Hedef kütlesi $50$ g olan paketlerin ölçümleri grafiktedir. Bir paketin hatası $|x-50|$ ($x$: kütle) ile hesaplanıyor. Hataların ortancası kaç gramdır?
- Algoritma $14$, $9$, $21$, $11$, $30$, $16$, $18$ ve $13$ sayılarından oluşan listeye uygulanırsa hangi $M$ değeri yazılır? (← : sağdaki değer soldakine yazılır.)
- Bir takım altı maçta $3$, $0$, $2$, $0$, $5$ ve $2$ gol atmıştır. Ortalama bulmak için yazılan şekildeki algoritmanın yazdığı sayı, gerçek ortalamadan kaç fazladır?
- Bir sınavda öğrencilerin çözüm süreleri kutu grafiğiyle özetlenmiştir. Grafiğe göre aşağıdaki cümlelerden hangisi kesinlikle doğrudur?
- Bir veri grubunun kutu grafiğinde çeyrekler açıklığı $12$, üst çeyreğin karesi ile alt çeyreğin karesinin farkı $600$'dür. Ortanca, iki çeyreğin tam ortasında olduğuna gö
- Kenar uzunlukları $7$, $12$ ve $x$ cm olan üçgende $x$ tam sayıdır. Üç kenar uzunluğunun aritmetik ortalaması, ortancasından büyük olduğuna göre $x$ kaç farklı değer alab
- (harman) Şekildeki $ABC$ ve $DEF$ üçgenleri için $\triangle ABC\cong\triangle DEF$'dir. $|AB|=(3x-2)$ cm ve $|DE|=(x+8)$ cm olduğuna göre $|AB|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninin kenar uzunlukları $3$ cm, $5$ cm ve $6$ cm'dir. $ABC$'ye benzer $DEF$ üçgeninin en kısa kenarı $x$ cm'dir. $DEF$ üçgeninin çevresini veren $f(x)
- (harman) Şekildeki dik üçgenin dik kenarları $|AB|=\sqrt{18}$ cm ve $|AC|=\sqrt{32}$ cm'dir. Buna göre hipotenüs $|BC|$ kaç cm'dir?
- (harman) Şekilde $f(x)=7-\dfrac{7x}{24}$ fonksiyonunun grafiği verilmiştir. Grafik $y$ eksenini $A$, $x$ eksenini $B$ noktasında kestiğine göre $|AB|$ kaç birimdir?
- (harman) Şekilde $ABC$ üçgeninin $BC$ doğrusuna göre yansıması $A'BC$ üçgenidir. $|AB|=7$ cm, $|AC|=9$ cm ve $|BC|=8$ cm olduğuna göre $ABA'C$ dörtgeninin çevresi kaç cm'dir?
- (harman) Kenar uzunlukları $8$ cm, $15$ cm ve $x$ cm olan üçgende $x\ge 15$'tir. Bu üçgen dar açılı olduğuna göre $x$'in alabileceği değerlerin aralığı aşağıdakilerden hangisidir?
- (harman) Şekildeki üçgenlerde $\triangle ABC\cong\triangle DEF$, $m(\widehat{A})=(3x+5)^\circ$, $m(\widehat{E})=70^\circ$ ve $m(\widehat{F})=(2x+5)^\circ$'dir. Buna göre $m(\wideh
- (harman) Şekildeki üçgenlerde $\triangle ABC\sim\triangle DEF$'dir. $x>2$ olmak üzere $|AB|=(x-2)$ cm, $|BC|=(x^2-4)$ cm ve $|DE|=3$ cm olduğuna göre $|EF|$'nin $x$ türünden değer
- (harman) Dik kenarlarının uzunlukları toplamı $49$ m, alanı $180$ m$^2$ olan dik üçgen biçimindeki bir arsanın en uzun kenarı kaç m'dir?
- (harman) Şekildeki üçgenlerde $\triangle ABC\cong\triangle DEF$, $|AB|=5$ cm ve $|EF|=9$ cm'dir. $|DF|$ santimetre cinsinden tam sayı olduğuna göre kaç farklı değer alabilir?
- (harman) Şekildeki $ABC$ üçgeninde $[DE]\parallel[BC]$, $D\in[AB]$, $E\in[AC]$'dir. $|AD|=4$ cm, $|DB|=6$ cm, $|DE|=(2x-1)$ cm ve $|BC|\le 30$ cm olduğuna göre $x$'in alabileceği 
- (harman) Şekilde $d_1 \parallel d_2 \parallel d_3$'tür; $k$ doğrusu bunları $A$, $B$, $C$'de, $m$ doğrusu $D$, $E$, $F$'de kesiyor. $|AB|=|x-4|$ cm, $|BC|=6$ cm, $|DE|=4$ cm ve $|
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $[AH]\perp[BC]$'dir. $|BH|=\sqrt2$ cm ve $|HC|=\sqrt8$ cm olduğuna göre $|AH|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $D$, $E\in[BC]$, $|AB|=|AC|$ ve $|AD|=|AE|$'dir. $|BD|=(3x-5)$ cm, $|CE|=(x+7)$ cm ve $|AB|-|AD|=4$ cm olduğuna göre $ABC$'nin çevresi $ADE$'nin
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $|AB|=9$ cm, $|AC|=6$ cm'dir. $ADEF$ bir dikdörtgen; $D\in[AB]$, $E\in[BC]$, $F\in[AC]$ ve $|AF|=x$ cm'dir. $P(x)$ dikdörtgenin ç
- (harman) Şekildeki $ABC$ üçgeninde $[AH]\perp[BC]$, $|BH|=6$ cm ve $|HC|=15$ cm'dir. $[AC]$ kenarı $[AB]$ kenarından $7$ cm uzun olduğuna göre $ABC$ üçgeninin alanı kaç cm$^2$'dir
- (harman) $\sqrt{75}$ sayısı aşağıdakilerden hangisiyle çarpılırsa sonuç bir rasyonel sayı olur?
- (harman) $\left[-\sqrt5,\ \sqrt{17}\right]$ kapalı aralığında kaç tane tam sayı vardır?
- (harman) $\sqrt{85^2-84^2}$ ifadesinin değeri kaçtır?
- (harman) Şekildeki doğrusal grafik, bir depodaki su miktarının zamana göre değişimini göstermektedir. Depoda $80$ L su kaldığı an, boşalma başladıktan kaç dakika sonradır?
- (harman) $f(x)=|x-3|+2$ fonksiyonu veriliyor. $f(x)=7$ eşitliğini sağlayan $x$ değerlerinin çarpımı kaçtır?
- (harman) İki kenarının uzunluğu $6$ cm ve $11$ cm olan bir üçgenin çevresinin santimetre cinsinden alabileceği bütün gerçek sayı değerlerinin kümesi aşağıdakilerden hangisidir?
- (harman) $8^{x-1}=4^{x+2}$ olduğuna göre $x$ kaçtır?
- (harman) Şekilde $A$ aralığı verilmiştir. $B$ kümesi $5-2x<1$ eşitsizliğinin gerçek sayılardaki çözüm kümesi olduğuna göre $A\cup B$ aşağıdakilerden hangisidir?
- (harman) Aşağıdakilerden hangisi $\sqrt3$ ile $\sqrt5$ arasında bulunan bir irrasyonel sayıdır?
- (harman) $(2x-1)^2=(x+4)^2$ denklemini sağlayan $x$ gerçek sayılarının toplamı kaçtır?
- (harman) Şekilde $f(x)=2x+1$ ve $g(x)=7-x$ fonksiyonlarının grafikleri verilmiştir. $f(x)>g(x)>0$ koşulunu sağlayan $x$ değerlerinin kümesi aşağıdakilerden hangisidir?
- (harman) $20$'den büyük olmayan doğal sayılardan kaç tanesi $|x-7|\ge 4$ eşitsizliğini sağlar?
- (harman) Şekildeki doğrusal $f$ fonksiyonunun grafiği orijin etrafında $180^\circ$ döndürülerek $g$ fonksiyonunun grafiği elde ediliyor. Buna göre $g(x)$ aşağıdakilerden hangisidi
- (harman) $a=\sqrt7-2$ olduğuna göre aşağıdaki ifadelerden hangisi bir rasyonel sayıdır?
- (harman) Doğrusal bir $f$ fonksiyonu için $f(1)=5$'tir ve her $x$ gerçek sayısı için $f(x+2)-f(x)=6$ olmaktadır. $f(x)\le20$ eşitsizliğini sağlayan en büyük $x$ tam sayısı kaçtır?
- (harman) Boyları $30$ cm ve $20$ cm olan iki mum aynı anda yakılıyor. Uzun mum dakikada $3$ cm, kısa mum dakikada $1$ cm kısalıyor. Kaç dakika sonra kısa mumun boyu öbürünün boyun
- (harman) $f(x)=|x-1|+2$ fonksiyonunun grafiği $3$ birim sola ve $5$ birim aşağı ötelenerek $g$ fonksiyonunun grafiği elde ediliyor. $g$'nin grafiğinin $x$ eksenini kestiği noktala
- (harman) $x=3+2\sqrt2$ olduğuna göre $\sqrt{x}+\dfrac{1}{\sqrt{x}}$ ifadesinin değeri kaçtır?
- (harman) $m$ bir tam sayı, $A=(-\infty,\,2m-1]$ ve $B=[m+3,\,\infty)$'dur. $A\cap B$ kümesinde tam olarak $3$ tam sayı bulunduğuna göre $m$ kaçtır?
- (harman) $x$ pozitif bir gerçek sayı ve $x-\dfrac1x=3$ olduğuna göre $x^2-\dfrac{1}{x^2}$ ifadesinin değeri kaçtır?
- (harman) İkizkenar bir üçgenin iki kenarının uzunluğu $\sqrt{12}$ cm ve $\sqrt{48}$ cm'dir. Bu üçgenin çevresi kaç cm'dir?
- (harman) Şekildeki üçgende uzunluklar cm cinsindendir. $x$'in alabileceği gerçek sayı değerlerinin kümesi $B$ ve $A=[5,\,14)$ olduğuna göre $A\cap B$ kümesinde kaç tam sayı vardır
- (harman) $f(x)=\sqrt3\,x$ fonksiyonunda aşağıdaki $x$ değerlerinden hangisi için $f(x)$ bir rasyonel sayı olur?
- (harman) $(x-4)\cdot(|x+1|-6)=0$ denklemini sağlayan farklı $x$ değerlerinin toplamı kaçtır?
- (harman) $f(x)=(x+3)^2-(x-3)^2$ fonksiyonunun en sade biçimi aşağıdakilerden hangisidir?
- (harman) Şekilde doğrusal $f$ fonksiyonunun grafiği verilmiştir. $f(x)>0$ olan $x$ değerlerinin kümesi aşağıdakilerden hangisidir?
- (harman) $A$, $m(x)=3-|x-1|$ fonksiyonunun görüntü kümesi ve $B=[-2,\,\infty)$ olduğuna göre $A\cap B$ aşağıdakilerden hangisidir?
- (harman) $f(x)=2x-1$ fonksiyonunun grafiği $x$ ekseni boyunca $3$ birim sağa ötelenirse hangi fonksiyonun grafiği elde edilir?
- (harman) $\dfrac{\sqrt7+\sqrt3}{\sqrt7-\sqrt3}+\dfrac{\sqrt7-\sqrt3}{\sqrt7+\sqrt3}$ toplamının değeri kaçtır?
- (harman) $6{,}4\cdot10^{10}$ baytlık bir bellek kartının $1{,}2\cdot10^{10}$ baytı doludur. Her biri $2{,}5\cdot10^{8}$ bayt olan videolardan bu karta en çok kaç tane daha ekleneb
- (harman) $n$, $100$'den küçük veya $100$'e eşit bir pozitif tam sayıdır. $\sqrt{12n}$ sayısı doğal sayı olacak biçimde kaç farklı $n$ vardır?
- (harman) $A$ kümesi $|x-1|\le4$ eşitsizliğinin çözüm kümesi, $B$ kümesi ise şekilde gösterilen aralıktır. $A\setminus B$ aşağıdakilerden hangisidir?
- (harman) $f(x)=5-2x$ fonksiyonunun tanım kümesi şekildeki $A$ aralığıdır. Görüntü kümesindeki pozitif tam sayıların toplamı kaçtır?
- (harman) “$a$ ve $b$ irrasyonel sayılar ise $(a+b)^2$ de irrasyoneldir.” önermesinin YANLIŞ olduğunu gösteren örnek aşağıdakilerden hangisidir?
- (harman) $A$, $|2x-3|\le5$ eşitsizliğinin gerçek sayılardaki çözüm kümesidir. I. $A$'da $6$ tam sayı vardır. II. $A$'da $4$'ten küçük olanların en büyüğü olan bir rasyonel sayı va
- (harman) Şekildeki üçgende $x$, $(x-6)(x-9)=0$ denklemini sağlamaktadır. Uzunluklar cm cinsinden olduğuna göre üçgenin çevresi kaç cm'dir?
- (harman) Şekildeki ikizkenar üçgende taban açılarından her biri $x^\circ$, tepe açısı $y^\circ$'dir. $y=f(x)$ fonksiyonu için aşağıdakilerden hangisi doğrudur?
- (harman) Şekilde $f(x)=3x+6$ fonksiyonunun grafiği verilmiştir. Bu grafiğin $y$ eksenine göre yansıması çiziliyor. İki doğru ile $x$ ekseni arasında kalan üçgenin alanı kaç birimk
- (harman) Şekilde $m$ mutlak değer fonksiyonunun grafiği verilmiştir. Grafik önce $x$ eksenine göre yansıtılıp sonra $4$ birim yukarı ötelenirse hangi fonksiyonun grafiği elde edil
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{A})=(2x+10)^\circ$ ve $|BC|>|AC|$'dir. Buna göre $x$ kaç farklı tam sayı değeri alabilir?
- (harman) $P(a,\,2)$ noktası $y$ eksenine göre yansıtılıp sonra $8$ birim sağa ötelenince $P'$ noktası elde ediliyor. $|PP'|=14$ birim olduğuna göre $a$'nın alabileceği değerlerin 
- (harman) $a$ bir tam sayı, $A=\{x\in\mathbb{R}: |x-a|<5\}$ ve $B=[4,\,\infty)$'dur. $A\cap B$ kümesinde tam olarak $2$ tam sayı bulunduğuna göre $a$ kaçtır?
- (harman) $a$ ve $b$ pozitif gerçek sayılar, $a-b=2\sqrt7$ ve $ab=18$'dir. Buna göre $a^2-b^2$ kaçtır?
- (harman) $f(x)=(12-2k)x+k+2$ doğrusal fonksiyonu artandır ve grafiği I., II. ve III. bölgelerden geçmektedir. Bu koşulları sağlayan $k$ tam sayılarının toplamı kaçtır?
- (harman) Şekildeki doğrular, $A$ ve $B$ firmalarının $x$ saatlik hizmet ücretlerini (TL) gösteriyor: $A(x)=50+6x$, $B(x)=110+2x$. İki ücret arasındaki farkın en fazla $20$ TL oldu
- (harman) Şekildeki $ABC$ üçgeninde $m(\widehat{C})<m(\widehat{B})<m(\widehat{A})$'dır. Uzunluklar cm cinsindendir. $|AC|$ bir tam sayı olduğuna göre $|AC|$'nin alabileceği değerle
- (harman) Bir teknik resimde beş çubuğun uzunlukları (cm) tabloda verilmiştir. Bu uzunlukların ortancası kaç santimetredir?
- (harman) Bir şehrin günlük en yüksek sıcaklıkları kutu grafiğindedir. Veriler $F(C)=1{,}8C+32$ ile fahrenhayta çevrilirse çeyrekler açıklığı kaç $^\circ$F olur?
- (harman) Tablodaki beş günlük satış adetlerinin aritmetik ortalaması $11$'dir. Buna göre bu verilerin açıklığı kaçtır?
- (harman) Bir koşucunun altı antrenman süresinden biri tabloda silinmiştir ($x$ dakika, pozitif gerçek sayı). Altı sürenin ortancasının alabileceği değerlerin kümesi hangisidir?
- (harman) Hedef kütlesi $50$ g olan paketlerin ölçümleri grafiktedir. Bir paketin hatası $|x-50|$ ($x$: kütle) ile hesaplanıyor. Hataların ortancası kaç gramdır?
- (harman) Algoritma $14$, $9$, $21$, $11$, $30$, $16$, $18$ ve $13$ sayılarından oluşan listeye uygulanırsa hangi $M$ değeri yazılır? (← : sağdaki değer soldakine yazılır.)
- (harman) Bir takım altı maçta $3$, $0$, $2$, $0$, $5$ ve $2$ gol atmıştır. Ortalama bulmak için yazılan şekildeki algoritmanın yazdığı sayı, gerçek ortalamadan kaç fazladır?
- (harman) Bir sınavda öğrencilerin çözüm süreleri kutu grafiğiyle özetlenmiştir. Grafiğe göre aşağıdaki cümlelerden hangisi kesinlikle doğrudur?
- (harman) Bir veri grubunun kutu grafiğinde çeyrekler açıklığı $12$, üst çeyreğin karesi ile alt çeyreğin karesinin farkı $600$'dür. Ortanca, iki çeyreğin tam ortasında olduğuna gö
- (harman) Kenar uzunlukları $7$, $12$ ve $x$ cm olan üçgende $x$ tam sayıdır. Üç kenar uzunluğunun aritmetik ortalaması, ortancasından büyük olduğuna göre $x$ kaç farklı değer alab
- (harman) $f(x)=|x-4|$ fonksiyonu için $f(\sqrt{10})+f(\sqrt{20})$ toplamı kaçtır?
- (harman) $x\sqrt3-\sqrt{12}>\sqrt{27}$ eşitsizliğini sağlayan en küçük $x$ tam sayısı kaçtır?
- (harman) Şekildeki $P$ noktası önce $x$ eksenine göre yansıtılıyor, sonra $24$ birim sağa öteleniyor. Elde edilen noktanın $P$'ye uzaklığı kaç birimdir?
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $|AB|=9$ cm, $|AC|=12$ cm, $|BD|=7$ cm'dir. $|CD|$ santimetre cinsinden tam sayı olduğuna göre kaç farklı değer alabilir?
- (harman) Şekilde $[DE]\parallel[BC]$, $|AB|=12$, $|AC|=15$, $|BC|=18$ ve $|AD|=x$ birimdir. $BDEC$ yamuğunun çevresini veren $x$'e bağlı doğrusal fonksiyon hangisidir?
- (harman) Göz hizası yerden $1{,}6$ m olan Mert, $2$ m önündeki aynada binanın tepesini görüyor; ayna binadan $15$ m uzaktadır. Binanın tepesinden, dibine $16$ m uzaktaki yere düz 
- (harman) Bir $ABC$ üçgeninde $A$, $B$ ve $C$ açılarının ölçüleri sırasıyla $(2x+10)^\circ$, $(x+20)^\circ$ ve $(150-3x)^\circ$'dir. $|AB|>|BC|>|AC|$ olduğuna göre $x$ kaç farklı t
- (harman) Tanım kümesi $[-2,\,4]$ olan azalan doğrusal $f$ fonksiyonunda $f(0)=5$'tir. Görüntü kümesi $18$ birim uzunluğunda bir aralık olduğuna göre bu kümede kaç pozitif tam sayı
- (harman) Koordinat düzlemindeki $A(\sqrt2,\,0)$ noktası $\sqrt{18}$ birim sağa öteleniyor. Elde edilen noktanın apsisi kaçtır?
- (harman) Şekildeki ikizkenar üçgende $|AB|=|AC|$'dir. $|BC|<|AB|$ olduğuna göre $A$ açısının derece ölçüsü $x$ hangi aralıktadır?
- (harman) $a$ sayısı $(a-4)(a+2)=0$ eşitliğini sağlıyor. $P(a,\,a+1)$ noktasının $y$ eksenine göre yansıması olan $P'$ noktası II. bölgede olduğuna göre $P'$ aşağıdakilerden hangis
- (harman) Şekildeki $P$ noktası $x$ eksenine göre yansıtılarak $P'$ noktası elde ediliyor. $|P'R|$ kaç birimdir?
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı diktir. $|AC|=8$ cm, $|AB|=x$ cm ve $|BC|=(x+2)$ cm olduğuna göre $|BC|$ kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik, $|AB|=6$ cm ve $|AC|=8$ cm'dir. $D$ noktası $[BC]$ üzerinde hareket ediyor ($B$ ve $C$ dâhil). $|AD|$ kaç farklı tam sayı değeri 
- (harman) Şekildeki $ABCD$ dörtgeninde eş kenarlar ve eş açılar işaretlenmiştir. $|AB|=7$ cm, $|BC|=(2x+1)$ cm ve $|CD|=(x+6)$ cm olduğuna göre dörtgenin çevresi kaç cm'dir?
- (harman) Şekildeki $ABC$ üçgeninde $A$ açısı dik ve $[DE]\parallel[BC]$'dir. $|AD|=3$ cm, $|AE|=4$ cm ve $|DB|=6$ cm olduğuna göre $|BC|$ kaç cm'dir?
- (harman) Azalan doğrusal bir $f$ fonksiyonunun tanım kümesi $[1,\,5]$, görüntü kümesi $[2,\,10]$'dur. $f(2)$ kaçtır?
- (harman) $f(x)=|x-2|-4$ fonksiyonunun tanım kümesi $[-1,\,7]$'dir. $f$'nin görüntü kümesi aşağıdakilerden hangisidir?
- (harman) $f(x)=|x-1|$ fonksiyonunun grafiği $k$ birim sağa ve $2$ birim aşağı ötelenerek $g$ fonksiyonu elde ediliyor ($k$ pozitif tam sayı). $g(x)\le3$ eşitsizliğini sağlayan büt
- (harman) Şekildeki $A$ ve $B$ noktaları verilmiştir. $x$ ekseni üzerindeki $P$ noktası için $|AP|+|PB|$ toplamı en küçük olduğuna göre $P$'nin apsisi kaçtır?
- (harman) Şekildeki algoritmaya $x=-4$ girilirse yazılan $y$ değeri kaç olur? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmanın sonunda yazılan nokta hangisidir?
- (harman) Şekildeki akış şemasına, $a\le b\le c$ olacak biçimde üç pozitif uzunluk giriliyor. Şemanın her üçlü için doğru sonucu vermesi için "?" yerine hangi soru yazılmalıdır?
- (harman) Şekildeki algoritmaya her gerçek sayı girilebilmektedir. Yazılabilecek bütün $y$ değerlerinin kümesi aşağıdakilerden hangisidir? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmanın yazdığı $T$ sayısı kaçtır? (← : sağdaki değer soldakine yazılır.)
- (harman) $n$ pozitif bir tam sayıdır. Şekildeki algoritma $48$ yazdığına göre $n$ kaçtır? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmanın yazdığı $x$ değeri aşağıdakilerden hangisidir? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritma sonunda hangi $T$ değerini yazar? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmanın yazdığı bütün $(x, y)$ noktaları doğrusal bir $f$ fonksiyonunun grafiği üzerindedir. $f(x)$ aşağıdakilerden hangisidir? (← : sağdaki değer soldakin
- (harman) Mutlak değer kullanan şekildeki döngü bittiğinde $T$ hangi sayıya eşit olur? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritma bir $ABC$ üçgeninin açılarını (derece) belirliyor. Bu üçgenin kenar uzunluklarının doğru sıralaması hangisidir? (← : sağdaki değer soldakine yazılır.)
- (harman) Şekildeki algoritmada $O$ başlangıç noktasıdır ve döndürme saat yönünün tersinedir. Yazılan nokta aşağıdakilerden hangisidir?
- (harman) $\left(\sqrt{12}-\sqrt3\right)^2$ ifadesinin değeri kaçtır?
- (harman) $f(x)=x+2$ fonksiyonunun tanım kümesi $A=[-1,3)$, görüntü kümesi $B$ olduğuna göre $A\cap B$ aşağıdakilerden hangisidir?
- (harman) İki kenarının uzunluğu $\sqrt{18}$ cm ve $\sqrt{2}$ cm olan bir üçgenin üçüncü kenarının uzunluğu kaç cm olabilir?
- (harman) $-2<3x+1\le10$ eşitsizliğini sağlayan $x$ tam sayılarının toplamı kaçtır?
- (harman) $f$ doğrusal fonksiyonu için $f(2)=-6$ ve $f(5)=3$'tür. $f$'nin grafiği eksenlerle birlikte bir üçgen oluşturduğuna göre bu üçgenin alanı kaç birimkaredir?
- (harman) Bir üçgenin kenar uzunlukları $5$ cm, $8$ cm ve $|x-4|$ cm'dir. Buna göre $x$ kaç farklı tam sayı değeri alabilir?
- (harman) $ABC$ üçgeninde $m(\widehat A)=(x+20)^\circ$, $m(\widehat B)=(2x-10)^\circ$ ve $m(\widehat C)=(3x+20)^\circ$'dir. Bu üçgenin kenar uzunlukları arasındaki doğru sıralama h
- (harman) $f(x)=|x-1|-3$ fonksiyonunun grafiği eksenleri üç noktada kesmektedir. Bu üç noktanın köşe olduğu üçgenin alanı kaç birimkaredir?
- (harman) $x=\sqrt5+\sqrt3$ ve $y=\sqrt5-\sqrt3$ olmak üzere $x^2y^2+x^2+y^2$ ifadesinin değeri kaçtır?
- (harman) $f(x)=-3x+1$ fonksiyonu $[-1,\ 1{,}5)$ aralığında tanımlıdır. $f$'nin görüntü kümesinde kaç tam sayı vardır?

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "Şekilde $x=-1$ ve $x=4$ doğruları ile $P(2,3)$ noktası verilmiştir. $P$ noktası önce $x=-1$, sonra $x=4$ doğrusuna göre yansıtılarak $P_1$; önce $x=4$, sonra $x=-1$ doğrusuna göre yansıtılarak $P_2$ noktası elde ediliyor. $|P_1P_2|$ kaç birimdir?", "o": ["$40$", "$5$", "$10$", "$20$", "$0$"], "dogru": "$20$", "hata": ["İki sıranın kaydırmalarını ($20+20$) aynı yönde sanıp toplar.", "Doğrular arasındaki uzaklığı cevap sanır.", "Tek bir sıranın kaydırma miktarını ($2\\cdot5$) uzaklık sanır.", "DOĞRU", "Yansımaların sırasının sonucu değiştirmediğini sanır."], "a": "Paralel iki doğruya art arda yansıma, doğrular arası uzaklığın $2$ katı kadar öteleme verir; yönü sıraya bağlıdır. $P_1=(12,3)$, $P_2=(-8,3)$ bulunur. $|P_1P_2|=12-(-8)=20$ birim."}
{"s": "Bir otoparkta $A$ tarifesinde ilk $3$ saat için toplam $30$ TL alınır, sonraki her saat için $5$ TL eklenir. $B$ tarifesinde her saat için $8$ TL alınır. Park süresi tam saat olarak hesaplanıyor. $A$ tarifesinin $B$ tarifesinden daha ucuz olması için en az kaç saat park edilmelidir?", "o": ["$10$", "$4$", "$6$", "$5$", "$11$"], "dogru": "$6$", "hata": ["$30\\div3$ işlemini yapıp eşitlik sonucunu alır.", "Yalnız ilk $3$ saatlik sabit ücreti ($30$ TL) kullanır: $30<8t$.", "DOĞRU", "Ücretlerin eşit olduğu $5$ saati de $A$ için ucuz sayar.", "İlk $3$ saat kuralını unutup $5t+30<8t$ yazar."], "a": "$t>3$ için $A$ ücreti $30+5(t-3)=5t+15$ TL'dir. $5t+15<8t$ ise $t>5$ olur. $t\\le3$ için $A=30$ TL, $B=8t\\le24$ olduğundan $A$ ucuz değildir. $t=5$ iken ücretler eşittir; en az $6$ saat gerekir."}

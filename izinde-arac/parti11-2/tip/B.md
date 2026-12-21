# Tip listesi B: 11. sınıf, 56 soru, hepsi `konu` "11.3.1" (Trigonometrik fonksiyonlar ve nitel özellikleri). "z" sütunundaki her sayı bir soru demektir. Her soruya `bolum` alanı ekle: "a", "b", "c" ya da "d" (aşağıdaki başlık harfi). En az 34 soruda şekil olsun: birim çember için "birim", grafikler için "koor"+"egri", gerekirse "tablo".
SINIR (hepsi): 5-10. sınıf bilgisi (dik üçgende sin, cos, tan, cot; $\sin^2x+\cos^2x=1$; özel açılar; doğrusal, karesel, mutlak değer fonksiyonları, artan-azalan, bire bir, örten kavramları) ve bu dosyada yazanlar.
YOK: sekant, kosekant, ters trigonometrik fonksiyon (arcsin), toplam-fark ve iki kat/yarım açı formülleri, dönüşüm formülleri, trigonometrik DENKLEM ÇÖZME (sonraki konu: "$\sin x=\frac12$ ise $x$ nedir / kaç kök var" sorulmaz) ve trigonometrik eşitsizlik, logaritma, türev, limit. İndirgeme formülü adı ve ezberi YOK: $180^\circ-\alpha$, $180^\circ+\alpha$, $-\alpha$, $90^\circ-\alpha$, $360^\circ-\alpha$ yalnız birim çemberde simetriyle. İki farklı trigonometrik fonksiyonun toplamının ($\sin x+\cos x$) en büyük değeri YOK.
`bolum` SIRASI ÖNEMLİ: a'da grafik ve periyot; b'de $k,m,r,s$ dönüşümü; c'de fonksiyonun bütün nitel özelliklerini birden istemek YOK.
"Periyot" en küçük pozitif periyot demektir; ilk kullanıldığı her kökte "periyodu (en küçük pozitif $T$)" ya da "esas periyodu" diye yaz. Radyan ölçüsünde $x$ gerçek sayıdır.
π'li eksende etiketler "π/2", "−π/2" (− işareti) biçiminde; kökte $\dfrac{\pi}{2}$. Eğriyi Python ifadesiyle ver, çizilen eğri kökteki kuralla AYNI olsun; şekil cevabı doğrudan yazmasın (ör. en büyük değer soruluyorsa o değeri eksene yazma).
Hatalar (yanlış şıkları bunlardan kur): dereceyi radyana çevirirken $\dfrac{180}{\pi}$ ile $\dfrac{\pi}{180}$'i karıştırma; negatif açının esas ölçüsünde $360^\circ$ eklemeyi unutma ya da negatif bırakma; $\sin$ ile $\cos$'ün koordinatlarını (ordinat/apsis) yer değiştirme; bölgeye göre işareti unutma; $\tan$'ın periyodunu $2\pi$ sanma; periyotta $m$ ile çarpma ya da yalnız $m$'ye bölüp $2\pi$'yi unutma; $\sin(2x-\frac{\pi}{3})$'te ötelemeyi $\frac{\pi}{3}$ sanma ($\frac{\pi}{6}$); ötelemenin yönünü ters alma; $k<0$'da görüntü kümesini ters yazma; $s$'yi görüntü kümesine eklememe; $\cos$'ü tek, $\sin$'ü çift sanma; bir aralıkta artanlığı bütün tanım kümesine genelleme ($\tan$ için).
## a. Radyan, esas ölçü, birim çember, fonksiyonların tanımı (16 soru)
- T1 | z 1,1 | Derece-radyan dönüşümü ve anlamı (yay uzunluğu = yarıçap × radyan; bağlam: tekerlek, sarkaç, saat ibresi); düz dönüşüm en çok 1.
- T2 | z 1,2,2 | Yönlü açı ve esas ölçü: negatif açı, birden çok tur, radyanla esas ölçü; dönme dolap ya da saat bağlamı.
- T3 | z 1,1,2 | Birim çemberdeki $P(\cos\alpha,\sin\alpha)$: şekilden (tur "birim") koordinat, ordinat/apsis, $\tan$ ve $\cot$'ın $\sin$ ile $\cos$'ün oranı oluşu.
- T4 | z 1,2,2 | Bölgelere göre işaret; bir oran ve bölge verilince ötekiler; $\sin$, $\cos$, $\tan$ değerlerini büyüklükçe sıralama (birim çemberle).
- T5 | z 2,2 | Birim çemberde simetri: $P$'nin eksenlere, orijine göre simetriği; $\sin(\pi-x)$, $\cos(\pi+x)$, $\sin(-x)$, $\cos(\frac{\pi}{2}-x)$.
- T6 | z 2,3,3 | $\tan x$ ve $\cot x$'in tanımsız olduğu değerler; $\sin^2x+\cos^2x=1$ ile sadeleştirme/kanıtta hatalı adım; birim çemberde $x=1$ doğrusundaki noktanın ordinatı $\tan$ (şekil "birim", teget), üçgen alanıyla $\sin x<x<\tan x$ türü karşılaştırma.
## b. Referans fonksiyonların grafikleri ve nitel özellikleri (14 soru)
Fonksiyonlar yalnız $\sin x$, $\cos x$, $\tan x$, $\cot x$ (dönüşümsüz; $|\sin x|$ olabilir).
- T7 | z 1,1,1 | Tanım ve görüntü kümesi, sıfırlar, teklik-çiftlik: biri grafikten.
- T8 | z 1,2,2 | Artan-azalan aralıklar, maksimum-minimum noktaları, işaret tablosu; grafikten okuma.
- T9 | z 2,2,2 | Periyot tanımı $f(x+T)=f(x)$: verilen bir periyodik grafikten değer bulma ($f(50)$ gibi, periyodik ama trigonometrik olmayan basamaklı/doğrusal parça da olabilir), $\sin$ ile $\cos$ grafiğinin birbirine ötelenmesi, $\tan$ ile $\cot$ farkı.
- T10 | z 2,2,3 | Bire birlik ve örtenlik: hangi aralığa kısıtlanırsa bire bir, değer kümesi nasıl seçilirse örten.
- T11 | z 3,3 | Önerme değerlendirme (doğru/yanlış, karşı örnek; niceleyici "her", "en az bir"), birkaç özelliğin birlikte kullanılması.
## c. Dönüşümler $g(x)=k\cdot f(mx\pm r)\pm s$ (14 soru, en az 10'unda grafik)
- T12 | z 1,1,1 | Tek parametrenin etkisi: $k$ (genlik), $s$ (düşey öteleme), $m$ (periyot).
- T13 | z 1,2,2,2 | Grafikten kuralı bulma ya da kuraldan grafiği seçme (şıklar cebirsel; tek grafik çiz); $a$, $b$, $c$ parametrelerini grafikten bulma.
- T14 | z 2,2,2 | Yatay öteleme ($m\ne1$ iken), $x$ ve $y$ eksenine göre yansıma, art arda dönüşümün sırası.
- T15 | z 2,2 | Periyot: $\sin mx$, $\cos mx$ için $\dfrac{2\pi}{|m|}$, $\tan mx$, $\cot mx$ için $\dfrac{\pi}{|m|}$ ($f(x+T)=f(x)$'ten elde edilir); $m$ bilinmeyen.
- T16 | z 3,3 | Birden çok bilinmeyen parametre; aynı grafiğin hem sinüs hem kosinüsle yazılması.
## d. Türetilen fonksiyonların nitel özellikleri ve modelleme (12 soru)
- T17 | z 1,1,1 | Görüntü kümesi, en büyük-en küçük değer, tanım kümesi ($\tan mx$'in tanımsız noktaları).
- T18 | z 2,2,2 | Artan-azalan aralık, simetri/teklik-çiftlik, maksimum noktası; bir aralıktaki en büyük değer.
- T19 | z 2,2,2 | Gerçek yaşam modeli (salınım, gelgit, dönme dolap yüksekliği, gün uzunluğu, ses, yay): modelden genlik, periyot, belirli andaki değer, en yüksek an. Denklem çözmek GEREKMESİN. Üç ayrı bağlam; sayılar gerçekçi.
- T20 | z 3,3,3 | Koşulları sağlayan modeli kurma; iki dönüştürülmüş fonksiyonu karşılaştırma; $a\sin^2x+b$ ya da $\sin x$'e bağlı karesel ifadenin görüntü kümesi (tam kare).

## ZATEN VAR (bunlara benzer yazma)

## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)
{"s": "$a$ bir tam sayı olmak üzere $f(x)=(a-3)^{-x}-a$ fonksiyonu azalandır ve grafiğinin yatay asimptotu $y=-7$ doğrusunun üstünde ya da üzerindedir. Buna göre $a$'nın kaç farklı değeri vardır?", "o": ["$4$", "$3$", "$2$", "$5$", "$0$"], "dogru": "$3$", "hata": ["Taban $1$ olan $a=4$ değerini de sayar.", "DOĞRU", "$a=7$ değerini dışarıda bırakır.", "$a-3\\ge0$ alır ($a=3,4,5,6,7$).", "$(a-3)^{-x}$ için $0<a-3<1$ alır."], "a": "$(a-3)^{-x}=\\left(\\dfrac{1}{a-3}\\right)^{x}$ azalan olmalı: $0<\\dfrac1{a-3}<1$, yani $a>4$. Asimptot $y=-a\\ge-7$ ise $a\\le7$. $a=5,6,7$ olmak üzere $3$ değer vardır."}
{"s": "Şekildeki örüntü eş kibrit çöpleriyle oluşturulmuştur; her adımda şekle sağdan iki kareli bir sütun ekleniyor. $190$ kibrit çöpüyle bu örüntünün en çok kaçıncı şekli tek başına yapılabilir?", "o": ["$38$", "$63$", "$46$", "$37$", "$23$"], "dogru": "$37$", "hata": ["Genel terimi $5n$ alır, $2$ çöpü unutur.", "Şekilleri tek sıra kareler sanıp $3n+1$ kullanır.", "Her adımda $5$ yerine $4$ çöp eklendiğini sanır ($4n+3$).", "DOĞRU", "Her kareyi ayrı $4$ çöple sayar ($8n$)."], "a": "$n.$ şekilde $3n$ yatay ve $2(n+1)$ dikey çöp vardır: $a_{n}=5n+2$. $5n+2\\le190$ ise $n\\le37{,}6$. En çok $37.$ şekil yapılabilir."}
{"s": "$[AB]\\parallel[DC]$ olan $ABCD$ yamuğunun alanı $150$ cm$^2$ ve $|AB|:|DC|=2:3$'tür. Köşegenler $O$ noktasında kesişiyor, $M$ noktası $[BC]$ kenarının orta noktasıdır. $A(OMC)$ kaç cm$^2$'dir?", "o": ["$36$", "$18$", "$12$", "$75$", "$27$"], "dogru": "$18$", "hata": ["$M$'nin orta nokta olduğunu kullanmaz, $A(BOC)$ alanını verir.", "DOĞRU", "$A(AOB)$ alanının yarısını alır.", "Yamuğun alanının yarısını alır.", "$A(DOC)$ alanının yarısını alır."], "a": "$AOB\\sim COD$ ve oran $\\dfrac23$ olduğundan alanlar $4k$, $9k$ ve $A(AOD)=A(BOC)=6k$'dir. $25k=150$, $k=6$ ve $A(BOC)=36$ cm$^2$. $M$ orta nokta olduğundan $A(OMC)=\\dfrac{36}{2}=18$ cm$^2$'dir."}

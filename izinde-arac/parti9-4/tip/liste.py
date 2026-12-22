ORT=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Her algoritmayı Python'da GERÇEKTEN çalıştır; doğru cevabı ve hatalı yürütmelerin sonucunu oradan al. Hata cümlesi o yanlış şıkkın sayısını gerçekten versin.
- Algoritma adımları köke sığmaz: "kod" ya da "akis" şekline yaz; kökte "Şekildeki algoritma ..." de, adımları yineleme. İki satırlık kısa kural kökte kalabilir.
- Algoritma dili hep aynı olsun: "n sayısını al", "T ← 0", "T ← T + n", "n > 0 olduğu sürece tekrarla:", "Eğer n çift ise ...", "değilse ...", "T değerini yaz". Döngünün içi girintili. Programlama dili sözcüğü (print, while, mod, %, //, ==, dizi) YOK; "n'nin 3 ile bölümünden kalan" yaz. ← işareti geçen İLK kökte değil, her kökte gerekiyorsa kısaca açıkla ("← : sağdaki değer soldakine yazılır").
- Algoritma sonlansın; elle yürütme en çok 6-7 tur sürsün (uzun işlem zorluk değildir). Giriş kümesi açık olsun (pozitif tam sayı, doğal sayı).
- Şekil cevabı göstermesin. Akış şemasında her karardan "Evet" ve "Hayır" çıksın, ok yönleri doğru olsun.
- Aynı düşünceyi iki soruda yineleme; aynı algoritmayı yalnız sayısını değiştirerek kullanma. Aynı kök kalıbını yineleme, her soru başka cümleyle başlasın. Alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın.
'''
SEC=('9-0205','9-0257','9-0268')
G=r'''SINIR (hepsi): 9. sınıf. Trigonometri, ikinci dereceden denklem çözümü, eğim formülü, faktöriyel, permütasyon/kombinasyon formülü, dizi/toplam sembolü, modüler aritmetik gösterimi, olasılık hesabı YOK.
'''
L={
'A':(['9.5.1'],r'''# Tip listesi A: 9.5.1 Algoritma temelli problem çözme, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 44'ünde şekil olsun ("kod", "akis", "cizge", "tablo").
'''+G+ORT+r'''
SINIR (9.5.1): Var: liste, tablo, çizge, akış şeması, algoritmik doğal dil, sözde kod; bunları birbirine çevirme; algoritma kurma, yürütme, tabloyla sınama, düzeltme. YOK: Öklid algoritması, Euler ya da Hamilton turu ve bunların teoremleri (düğüm derecesi kuralı), sıralama algoritmaları, özyineleme, programlama dili, "ve/veya" bağlacına dayanan koşul (sonraki konu).
Hatalar: döngüyü bir tur eksik ya da fazla yürütme; güncellenmiş yerine eski değeri kullanma; satır sırasını değiştirme; koşul sağlanmayınca da adımı uygulama; son yazılan yerine ara değeri verme; ikili sayıyı ters okuma; en kısa yolda her adımda en kısa kenarı seçme; tokalaşmayı iki kez sayma.
- A1 | z 1,1,1,2,2,3 | Sözde kodu yürütüp çıktıyı bulma ("kod"): atama sırası, sayaç, biriken toplam, adım adım azalan sayı. 3 zorlukta: çıktıdan girişe dönme.
- A2 | z 1,1,1,2,2,3 | Akış şeması okuma ("akis"): karar kutusu, döngü, iki çıkış; hangi girişte hangi çıktı; kutunun işlevi; kaç kez geçildiği.
- A3 | z 1,1,2,2 | Dönüştürme: cebirsel ifade ya da sözlü kural ile algoritma adımları; boş bırakılan adım; $f(x)=ax+b$'nin sıfırını bulan algoritma.
- A4 | z 1,2,2,3 | Denetleme: algoritmanın yanlış sonuç verdiği giriş, tablo ile sınama, bozuk satır, sonsuza giden döngü.
- A5 | z 1,1,2,2,3 | Bölme algoritması: art arda çıkarma, bölüm-kalan, $a=bq+r$ ($0\le r<b$), bölünebilme kuralını adımla anlatma, kalanı kullanan paylaştırma.
- A6 | z 1,2,2,3 | Asal çarpanlara ayırma ve "aralarında asal mı" algoritması: bölen denemeleri, kaç bölme yapılır, yazılan sayılar, hangi giriş bu çıktıyı verir.
- A7 | z 1,1,2,2,3 | Eratosthenes kalburu: hangi adımda silinir, hangi sayı kalır, kaç sayı ilk kez bu adımda silinir, neden belli bir asaldan sonra durulur (n en çok 100; saydırma az olsun).
- A8 | z 1,1,2,2,3 | İkili sisteme çevirme ve geri çevirme: 2'ye bölme-kalan algoritması, basamak değerleri, sona 0 ekleyince ne olur, kaç basamak, açık/kapalı lamba. Tabanı kökte yaz: $(1011)_2$.
- A9 | z 1,1,2,2,3 | Şifreleme: kaydırma, sayı-harf tablosu (kullanılan harfleri kökte ya da tabloda ver), doğrusal kural, çözme kuralı, kuralı örnekten bulma, ikili kodla şifre.
- A10 | z 1,2,2,3 | Çizgede en kısa yol ("cizge", sayılı): en kısa uzunluk, belli düğümden geçme şartı, bir yolun kapanması, bilinmeyen kenar. Bütün yolları kodla denetle; en kısa yol TEK olsun.
- A11 | z 1,2,2,3 | Çizge ile sayma/ilişki: tokalaşma, maç, tanışıklık, bilginin günden güne yayılması. Formül verme; düzenli sayma yeter.
- A12 | z 1,2,2,3 | En az deneme: eşit kollu terazide farklı kütleli parayı bulma, evet/hayır sorusuyla sayı bulma (her cevapta olasılıkların azalması), en kötü durum. "En az kaç ... kesin bulunur" kökü tek anlamlı olsun.
'''),
'B':(['9.5.2','harman'],r'''# Tip listesi B: 9. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 34'ünde şekil olsun.
'''+G+ORT+r'''
## 9.5.2 Mantık bağlaçları ve niceleyiciler (32 soru)
Bu 32 soruda `konu` "9.5.2" ve ayrıca `kazanim` alanı: M1-M4'te "9.5.2", M5-M7'de "9.5.3".
Var: "ve", "veya", "ya da", "ise" bağlaçları ile "her", "bazı" niceleyicilerinin algoritmadaki koşullarda ve matematik cümlelerinde anlamı; doğrulama, karşıt örnek, kısa ispat. "veya": en az biri; "ya da": yalnız biri (kökte "ya da (yalnız biri)" diye hatırlat). "Bazı": en az bir tane.
YOK: doğruluk tablosu, $\land,\lor,\Rightarrow,\forall,\exists$ sembolleri, önerme/p-q harfleri, "ancak ve ancak", De Morgan, karşıt-ters adı, totoloji; ön koşulu sağlanmayan "ise" cümlesinin doğru sayılması SORULMAZ ("kuralı hangi durum bozar" sorulur).
Hatalar: "veya"yı "yalnız biri" sanma; "ve" yerine "veya" uygulama; "ise"yi tersinden okuma; "bazı"yı "yalnız bir kısmı" ya da "çoğu" sanma; birkaç örneği "her" için ispat sayma; "her"i çürütmek için hepsinin yanlış olması gerektiğini sanma.
- M1 | z 1,1,1,2,2,3 | "ve / veya / ya da" koşullu algoritma: hangi giriş hangi çıktıyı verir, koşulu kaç sayı sağlar, bağlaç değişirse sonuç nasıl değişir.
- M2 | z 1,1,2,2 | "ise": kuralı bozan durum, kuralı denetlemek için bakılması gerekenler, iç içe "ise".
- M3 | z 1,1,2,2,3 | Listeyi tarayan algoritmada "her" ve "bazı": denetim ne zaman erken biter, hangi adım "her"i, hangisi "bazı"yı denetler, hangi listede iki algoritma aynı sonucu verir.
- M4 | z 1,2,3 | Nesneleri iki ya da üç özelliğe göre sınıflandıran akış şeması ("akis").
- M5 | z 1,1,2,2,3 | "Her ..." cümlesine karşıt örnek, "bazı ..." cümlesini gösteren örnek; cümlelerin doğruluğu (tek/çift, bölünebilme, asal, rasyonel/irrasyonel, kareler).
- M6 | z 1,2,2,2 | Kısa ispat ya da doğrulama: eksik adım, ilk hatalı adım (yalnız bir adım yanlış olsun), algoritmayla sınamanın neyi gösterip neyi göstermediği. "Her tek sayının karesi tektir" örneği KULLANILMAZ.
- M7 | z 1,1,2,2,3 | Koşulu matematik diline çevirme: aralıklar ve birleşim/kesişim, mutlak değer eşitsizliği, bölünebilme koşulları; aynı anlama gelen koşul.
## HARMAN: 24 soru
Her biri konulardan EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın, yapay yan yana koyma olmasın. `tip` "H1" ... "H24"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2, `zorluk` ile karıştırma). GEÇERLİ kimlikler yalnız: 9.1.1, 9.1.2, 9.1.3, 9.1.4, 9.2.1, 9.2.2, 9.2.3, 9.3.1, 9.4.1, 9.4.2, 9.4.3, 9.4.4, 9.4.5, 9.5.1.
- Eski konular (12 soru, H1-H12; 9.5.1 KULLANILMAZ) | z 1,1,1,2,2,2,2,2,2,2,3,3 | Asıl konu: 9.4.4 (3), 9.4.2 (1), 9.4.3 (1), 9.1.1 (1), 9.1.2 (1), 9.1.4 (1), 9.2.1 (1), 9.2.2 (1), 9.2.3 (1), 9.4.1 (1).
- Algoritma + eski konu (12 soru, H13-H24) | z 1,1,2,2,2,2,2,2,2,2,3,3 | `konular` içinde 9.5.1 ve bir eski konu. Asıl konu 9.5.1 (6), kalan 6'sı eski konu (9.1.1, 9.1.4, 9.2.1, 9.2.2, 9.3.1, 9.4.1). Örnek düşünceler: üç uzunluğun üçgen oluşturup oluşturmadığını denetleyen akış şeması; $|x-3|$ hesaplayan "eğer ... ise ... değilse"; bir noktayı art arda yansıtan döngü; doğrusal fonksiyonda sabit artış döngüsü. "ve/veya" bağlaçlı koşul KULLANMA (iki karar kutusu kullan).
Konu bilgisi: 9.1.1 üslü-köklü, eşlenik, bilimsel gösterim; 9.1.2 aralık ve küme işlemleri; 9.1.4 $(a\pm b)^2$, $a^2-b^2$, $AB=0$; 9.2.1 doğrusal fonksiyonun nitel özellikleri; 9.2.2 $\pm|ax\pm b|\pm c$; 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik; 9.3.1 üçgende açı-kenar; 9.4.1 yansıma, öteleme, dönme; 9.4.2 eşlik/benzerlik koşulları; 9.4.3 paralelle benzer üçgen; 9.4.4 Tales, Öklid, Pisagor. Alan oranı, açıortay/kenarortay teoremi, bileşke/ters fonksiyon, küp özdeşliği, sonsuz iç içe kök, "a*b" işlem tanımı YOK.
Geometri şekillerinde uzunluğu kökte adıyla ver ($|AB|=10$ cm); açılar "aci", dik açı "dik" ile; şekil ölçülerle orantılı ve üçgen gerçekten kurulabilir olsun.
'''),
}

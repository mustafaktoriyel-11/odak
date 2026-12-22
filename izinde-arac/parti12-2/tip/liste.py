G=r'''SINIR (hepsi): 12. sınıf, 2018 programı, şubat sonu - mart başı. İntegral, sonsuz geometrik seri toplamı, dizinin limiti, çemberin denklemi, matris, vektör, L'Hospital kuralı YOK. 9-11. sınıf bilgisi (fonksiyon, parçalı fonksiyon, parabol, polinom, doğrunun eğimi ve denklemi, trigonometri) serbest.
Şekil cevabı ELE VERMEZ; çizim kökteki kuralla ve verilen değerlerle birebir uyuşur (kodla denetle). En çok 2 soru aynı bağlamda olsun.
Parçalı fonksiyonu tek formülde YAZMA (\begin{cases} yasak): "$x<2$ için $f(x)=x+1$, $x\ge2$ için $f(x)=3x-a$" biçiminde sözle yaz. Limit yazımı: $\lim\limits_{x\to2}f(x)$, soldan $x\to2^-$, sağdan $x\to2^+$.
'''
HA=r'''HEPSİ en az iki konuyu birleştirir. `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan BÜTÜN konu kimliklerinin listesi (asıl dahil, en az 2). İkinci bilgi, birincisi olmadan kullanılamasın; yapay yan yana koyma değil. Tekrar sorularında limit, süreklilik ve türev KULLANILMAZ. Aynı kurgu ikinci kez kullanılmasın. '''
L={
'A':(['12.5.1','12.1.1','12.1.2','12.1.3','12.2.1'],r'''# Tip listesi A: 12. sınıf, 56 soru (42 limit-süreklilik, 14 genel tekrar). "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil olsun (çoğu "koor": "cizgi", "parabol", "egri", boş nokta "acik", dolu nokta "nokta"; birkaçı "tablo").
'''+G+r'''## 12.5.1 Limit ve süreklilik
Her soruya `kazanim` alanı koy: A1-A3 "12.5.1.1", A4-A6 "12.5.1.2", A7-A9 "12.5.1.3". TÜREV YOK (sonraki hafta). 12.5.1.1 ve 12.5.1.2 sorularında "sürekli/süreklilik" sözcüğü ve bilgisi YOK (bir hafta sonra işleniyor).
SINIR: sonucu $\pm\infty$ olan limit ve $x\to\pm\infty$ YOK. $\dfrac00$ yalnız pay ve paydayı ÇARPANLARINA AYIRARAK giderilir (iki kare farkı, ortak çarpan, üç terimli, küp farkı, $x-4=(\sqrt x-2)(\sqrt x+2)$, $\sin2x$ ya da $\cos2x$ açılımıyla sadeleşme). Eşlenikle çarpma ve $\dfrac{\sin x}{x}$ özel limiti YOK. "Limit yoktur" yalnız soldan-sağdan limit farklıysa.
### 12.5.1.1 Bir noktadaki limit, soldan ve sağdan limit
Hatalar: limiti fonksiyonun o noktadaki değeri sanma; boş noktada "limit yok" deme; soldan ve sağdanı karıştırma; $x$ değeriyle $y$ değerini karıştırma; soldan-sağdan farklıyken ikisinden birini ya da ortalamasını alma.
- A1 | z 1,1,1,1,1,1 | Grafikten ya da tablodan tek limit/tek yönlü limit okuma; limitin varlığı; fonksiyon değeri ile limitin farkı.
- A2 | z 2,2,2,2,2 | Grafikten birkaç değeri birleştirme; parçalı fonksiyonda limitin varlığı için parametre; $|x|$ içeren ifade ($\dfrac{|x-3|}{x-3}$ türü); hangi tam sayılarda limit var; önerme.
- A3 | z 3,3 | İki parametre; grafiği verilen iki fonksiyonun toplamı/çarpımının limiti (tek tek limitleri yokken toplamın limiti olabilir).
### 12.5.1.2 Limit özellikleri ve çarpanlara ayırma
Hatalar: $\dfrac00$'ı $0$, $1$ ya da "limit yok" sayma; yanlış çarpanlama/işaret; sadeleştirdikten sonra yerine koymama; limiti toplamda dağıtırken sabiti unutma; kareköklü ifadede işaret.
- A4 | z 1,1,1,1,1 | Yerine koyma (köklü, üstel, logaritmik, trigonometrik), limit özellikleri, basit sadeleştirme.
- A5 | z 2,2,2,2,2,2,2 | Çarpanlara ayırma çeşitleri (her biri ayrı yapı); verilen limitten başka limit; öğrencinin çözümündeki hatalı adım.
- A6 | z 3,3,3 | Limitin gerçek sayı olması koşulundan parametre(ler); limit değeri verilen polinomu bulma.
### 12.5.1.3 Bir noktada süreklilik
Sürekli olma: $f(a)$ tanımlı, limit var, ikisi eşit. Hatalar: limit varsa sürekli sayma; tanımlı olmayı yeterli görme; yalnız birleşme noktasını değil paydanın sıfırını da denetlememe; tanım kümesinde olmayan nokta (soruda bu tartışmaya GİRME: "gerçek sayılarda tanımlı" yaz ya da "hangi noktada sürekli DEĞİLDİR"i grafikten sor).
- A7 | z 1,1,1,1 | Grafikten sürekli/süreksiz nokta; hangi koşul bozuluyor; tek parametre.
- A8 | z 2,2,2,2,2,2,2 | Parçalı fonksiyonda parametre; boş noktayı dolduracak değer; toplam/çarpımın sürekliliği; gerçek durum (tarife, park ücreti: sıçramalı grafik).
- A9 | z 3,3,3 | İki birleşme noktalı fonksiyon; süreklilik + başka koşul; önermeler.
## Genel tekrar (1. dönem): 14 soru
'''+HA+r'''Asıl konular: 12.1.1 (3), 12.1.2 (4), 12.1.3 (3), 12.2.1 (4). `konular` içinde 12.3.1, 12.3.2, 12.4.1 de olabilir (ör. üstel grafiğin ötelenmesi/yansıması, logaritmalı trigonometrik denklem).
- H1 | z 1,1,1,1 | İki konu birer kısa adım.
- H2 | z 2,2,2,2,2,2,2 | İki konu.
- H3 | z 3,3,3 | Zincirleme.
'''),
'B':(['12.5.2','12.3.1','12.3.2','12.4.1'],r'''# Tip listesi B: 12. sınıf, 56 soru (30 türev, 26 genel tekrar). "z" sütunundaki her sayı bir soru demektir. En az 24 soruda şekil olsun ("koor" ile grafik ve teğet, "egri" ile $\sin/\cos$, "geo", "tablo").
'''+G+r'''## 12.5.2 Anlık değişim oranı ve türev (yalnız kazanım 12.5.2.1)
Her soruya `kazanim`: "12.5.2.1" koy. Var: ortalama değişim oranı, anlık değişim oranı (hız gibi), türevin limit tanımı $f'(a)=\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}{h}$ ve $\lim\limits_{x\to a}\dfrac{f(x)-f(a)}{x-a}$, teğetin eğimi = türev, teğet denklemi, soldan ve sağdan türev, kurallar yalnız $f(x)=c$ ve $f(x)=ax^n$ ($n$ rasyonel).
SINIR: toplam/fark, çarpım, bölüm, zincir kuralı YOK (sonraki haftalar). $f(x)=x^2+3x$ gibi toplamların türevi ancak LİMİT TANIMIYLA ve basitse sorulur; çözüm de tanımla yazılır. $\sin,\ln,e^x$ türevi, ikinci türev, artan-azalan, ekstremum, "türevlenebilir" kuramı (sivri nokta teoremi) YOK; soldan-sağdan türev hesaplanabilir. Teğet, grafiğe çizilen teğet doğrusu üstündeki iki noktadan eğimle okunur.
Hatalar: $f'(a)$ ile $f(a)$'yı karıştırma; teğetin eğimini ters alma (yatay/dikey) ya da işaretini unutma; $n$'yi çarpan yapmayı ya da üssü bir azaltmayı unutma; sabitin türevini sabitin kendisi sanma; $\dfrac1{x^2}=x^{-2}$ ve $\sqrt{x}=x^{1/2}$ dönüşümünde üs hatası; ortalama hızı anlık hız sanma; $\dfrac{f(a+2h)-f(a)}{h}$'ta 2 katsayısını unutma.
- B1 | z 1,1,1,1,1,1,1,1,1 | $ax^n$ kuralı (negatif ve kesirli üs dahil), sabit; tanımı tanıma; teğet eğimini grafikten okuma; ortalama değişim oranı.
- B2 | z 2,2,2,2,2,2,2,2,2,2,2,2,2,2,2 | Teğet denklemi ve eksen kesimi; $f(a)$ ile $f'(a)$'yı birlikte okuma; tanımın değişik biçimleri; ortalama ve anlık hız; tablo; tanımla türev; soldan/sağdan türev; $f'(a)$'dan $a$ ya da katsayı; paralel/dik teğet; hatalı adım; gerçek durum (alan, hacim, yol).
- B3 | z 3,3,3,3,3,3 | İki koşuldan $a$ ve $n$; teğetin eksenlerle oluşturduğu üçgenin alanı; iki eğriye teğetler; grafikteki teğetten limit; ortalama hızın anlık hıza eşit olduğu an.
## Genel tekrar (1. dönem): 26 soru
'''+HA+r'''Asıl konular: 12.3.1 (9), 12.3.2 (9), 12.4.1 (8). `konular` içinde 12.1.1, 12.1.2, 12.1.3, 12.2.1 de olabilir (en az 10 soruda olsun). 12.4.1'de doğrunun DOĞRUYA göre simetriği YOK; dönmede merkez, açı ve yön yazılır. Dönüşüm ve ters dönüşüm ($\sin a+\sin b$) formülleri YOK, çözümde de kullanma. Trigonometrik denklemde aralık kökte açıkça yazılır.
- H1 | z 1,1,1,1,1,1,1 | İki konu birer kısa adım.
- H2 | z 2,2,2,2,2,2,2,2,2,2,2,2,2 | İki konu.
- H3 | z 3,3,3,3,3,3 | Zincirleme.
''')}

SEC=('7-0397','7-0405','8-0134')
EK=r'''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun. Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın. Kökte adı geçen her nokta şekilde olsun.
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. Alakasız hikâye, süs şekli olmasın.
- Kök tek başına okunduğunda belirsiz kalmasın; istenen bölgeyi ("boyalı bölge") ve birimi açıkça yaz.
- ZATEN VAR listesindeki soruların durumunu ve düşünme yolunu tekrarlama.
- "zorluk" alanına 1-3 sayısı, "konular" alanına kimlik listesi yazılır; ikisini karıştırma.
- $\pi$ sayısal kullanılacaksa kökün sonunda değeri yaz: "($\pi=3$ alınız.)", bazılarında $3{,}14$ ya da $\dfrac{22}{7}$. Cevap $\pi$ cinsindense "kaç $\pi$" deme, şıkları $16\pi$ biçiminde ver. Sayısal ile $\pi$'li şıkkı aynı soruda karıştırma. "Çemberin uzunluğu / dairenin çevresi" ile "dairenin alanı" sözlerini doğru kullan.
- Yalnız formülde yerine koyma sorusu en çok 4 tane olsun; gerisi ilişki, parçalama, karşılaştırma, tersten düşünme.
'''
SIN=r'''SINIR (hepsi): Pisagor, kareköklü sayı, benzerlik, trigonometri, $\pi$'li denklem çözme zinciri, silindir/koni, kiriş ve daire kesmesi (dairenin kirişle ayrılan parçası), teğet kuralları, koordinat, açıortay teoremi, ağırlık merkezi 2:1 YOK. Pisagor gerektiren uzunluğu kökte ver. $r^2$ bulunursa tam kare olsun ("hangi sayının kendisiyle çarpımı").'''
L={'A':(['7.8.1','7.8.2'],'# Tip listesi A: 7. sınıf, 38 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 24\'ünde şekil ya da tablo olsun.\n'+SIN+'\n'+EK+r'''
## 7.8.1 Dairenin alan bağıntısı
SINIR: bu bölümde daire dilimi (merkez açı) YOK; yarım ve çeyrek daire de 7.8.2'ye kalsın.
İçerik: daireyi eş dilimlere kesip yan yana dizince paralelkenara/dikdörtgene yaklaşan şekil (taban çevrenin yarısı, yükseklik yarıçap); $A=\pi r^2$; bağıntıyı farklı yarıçaplarda deneme; çevre ile alanı ayırma. Hatalar: $2\pi r$ ile $\pi r^2$'yi karıştırma; $r^2$ yerine $2r$; çapı yarıçap sanma; dizilen şeklin tabanını bütün çevre sanma; yarıçap 2 katına çıkınca alanı 2 kat sanma; halkada yarıçapların farkının karesini alma.
- D1 | z 1,2,2 | Kesip dizme ("dizilim"): taban, yükseklik, alan neye karşılık gelir; dilim sayısı artınca ne değişir ne değişmez.
- D2 | z 1,1,2 | Yarıçap ya da çap verilince alan; iki daireyi karşılaştırma.
- D3 | z 1,2,2,3 | Tersten: alandan yarıçap/çevre, çevreden alan; aynı telden/ipten yapılan daire ile dikdörtgen.
- D4 | z 1,2,3 | Yarıçap kaç katına çıkınca alan ve çevre kaç katına çıkar; bir büyük daire mi, birkaç küçük daire mi.
- D5 | z 1,2,2,3 | Kare/dikdörtgen içinde daire, daire halkası, iç içe daireler: boyalı ya da artan bölge.
- D6 | z 2 | Öğrenci çözümünde ya da iddiasında yanlışı bulma (yanlış tek ve kesin).
## 7.8.2 Daire ve daire diliminin alanı
İçerik: merkez açı $\alpha$ ise dilimin alanı bütün dairenin $\dfrac{\alpha}{360}$'ı; yay uzunluğu ile dilim alanı merkez açıyla AYNI oranda değişir; pizza, yelpaze, cam sileceği. Hatalar: $\dfrac{\alpha}{180}$ alma; alan yerine yay uzunluğu; kalan bölge yerine dilimi verme; açı yerine yüzde kullanma; yarıçap değişince dilim alanını doğru orantılı sanma.
- E1 | z 1,1,2 | Merkez açının bütün daireye oranı; eş dilimler; dilim alanı bütünün kaçta kaçı.
- E2 | z 1,1,2,2 | Yarıçap ve merkez açı verilince dilimin ya da kalan bölgenin alanı.
- E3 | z 1,2,2,3 | Tersten: dilim alanından merkez açı, bütün dairenin alanı ya da yarıçap.
- E4 | z 2,2,3 | Yay uzunluğu ile dilim alanı arasındaki ilişki; birinden öbürünü bulma, açı iki katına çıkınca ikisi.
- E5 | z 1,2 | Daire grafiği dilimi, çark ya da tablo: farklı merkez açılı dilimlerin alanlarını karşılaştırma.
- E6 | z 2,2,3,3 | Birleşik bölge: karenin içinde çeyrek daire, yarım daireler, iki ayrı yarıçaplı dilim arasında kalan bölge (silecek), parçayı kaydırarak tamamlama.
'''),
'B':(['7.7.2','7.7.3','7.7.4','harman'],'# Tip listesi B: 7. sınıf, 38 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 24\'ünde şekil, grafik ya da tablo olsun.\n'+SIN+'\n'+EK+r'''
## 7.8.3 Eşkenar dörtgen ve yamuğun alanı
İçerik: eşkenar dörtgen = $\dfrac{e\cdot f}{2}$ (köşegenler dik ve birbirini ortalar; dört eş dik üçgen; köşegenlerin kurduğu dikdörtgenin yarısı) ve bir kenar × o kenara ait yükseklik; yamuk = $\dfrac{(a+c)\cdot h}{2}$ (köşegenle iki üçgene ayırma, iki eş yamuktan paralelkenar). Hatalar: 2'ye bölmeyi unutma; yarım köşegeni köşegen sanma; yan kenarı yükseklik sanma; tabanları çarpma; yalnız bir tabanı kullanma. "geo" şeklinde köşeleri ölçülere göre yerleştir; yamuk ve eşkenar dörtgen gerçekten öyle olsun.
- F1 | z 1,1,2 | Köşegen uzunluklarından eşkenar dörtgenin alanı (yarım köşegen verilmesi de).
- F2 | z 1,2 | Parçalama/tamamlama: bağıntının nereden geldiği, dikdörtgen ya da paralelkenarla ilişkisi.
- F3 | z 1,1,2,2 | Yamuğun alanı: fazladan yan kenar verilmesi, dik yamuk, köşegenin ayırdığı iki üçgen.
- F4 | z 2,2,3 | Tersten: alandan köşegen, taban, yükseklik; eşkenar dörtgende kenara ait yükseklik.
- F5 | z 2,2 | Kareli zeminde ("kareli") ya da birleşik şekilde alan.
- F6 | z 2,3 | Bir uzunluk değişince alan nasıl değişir; öğrenci iddiasını değerlendirme.
## 7.7 ikinci tur (7.8 bilgisi KULLANILMAZ)
- G1 | z 1,2,3 | `konu` 7.7.2: tek bilinmeyenli denklem/eşitsizlik problemi; ZATEN VAR'dakilerden farklı durum.
- G2 | z 1,2 | `konu` 7.7.3: karşı örnek; harfli kısa gerekçe (harf tam sayı, kökte yaz).
- G3 | z 2 | `konu` 7.7.4: algoritma ("kod" ya da "akis"); koşul, döngü yok.
## Harman: 4 soru | z 1,1,2,2 | tip "H1"-"H4"
7.8.1 ile daha önce işlenmiş EN AZ BİR konuyu birleştirir; 7.8.2 ve 7.8.3 KULLANILMAZ. `konular` içinde "7.8.1" var.
## Harman: 8 soru | z 1,2,2,2,2,2,3,3 | tip "H5"-"H12"
7.8.2 ile daha önce işlenmiş EN AZ BİR konuyu birleştirir; 7.8.3 KULLANILMAZ. `konular` içinde "7.8.2" var.
## Harman: 4 soru | z 1,2,2,3 | tip "H13"-"H16"
7.8.3 ile daha önce işlenmiş EN AZ BİR konuyu birleştirir. `konular` içinde "7.8.3" var.
## Bütün harmanlar için
Tek, kısa ve doğal bir soru; ikinci bilgi birincisi olmadan kullanılamasın. `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi. Öbür konular: 7.3.1 veri/daire grafiği, ortalama; 7.4.1 yansıma; 7.4.2 orta dikme, açıortay; 7.5.1 kenarortay, açıortay, yükseklik; 7.6.1 oran; 7.6.3 doğru orantı; 7.7.1 cebirsel ifade; 7.7.2 denklem/eşitsizlik; 7.9.1 olasılık (daireye atış değil: çark, eş olmayan dilimde "alanla orantılı" açıkça yazılırsa); 7.2.4 hacim; 7.1.4 rasyonel sayılar. Her biri en çok 2 kez. Harmandaki daire sorularında yalnız $\pi$'yi kökte ver, kalıp soru olmasın.
''')}

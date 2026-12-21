ORT='''Ek kurallar (önceki partilerde çıkan hatalar):
- Şekil cevabı göstermesin; ölçüler şekille orantılı olsun (koordinatları verilen uzunluk/açıdan hesapla, imkânsız üçgen verme). Şekle bakıp sayarak ya da ölçerek bulunan cevap olmasın.
- Her yanlış şıkkı hata cümlesinden yeniden hesapla; hata cümlesi o sayıyı gerçekten versin.
- Aynı tipteki sorular farklı durum ve farklı düşünme istesin; yalnız sayı değiştirme. Aynı sayı takımını (3-4-5, 6-8-10 gibi) iki soruda kullanma. Alakasız hikâye olmasın.
- Kök tek başına okununca belirsiz kalmasın: noktaların hangi kenar üzerinde olduğu, "eş/benzer" yazımında köşe sırası, "kenar uzunluğu/yükseklik" açıkça yazılsın.
- Uzunlukları şekle "yazi" ile, açıları "aci" ile, dik açıyı "dik" ile koy; yazı çizginin üstüne binmesin (çizgiden 0,8 birim uzağa koy).
'''
SEC=('9-0205','9-0257','9-0268')
G='SINIR (hepsi): 9. sınıf. Trigonometri, sinüs/kosinüs teoremi, ikinci dereceden denklem çözümü (çarpım = 0 ve $x^2=k$ dışında), iki nokta arası uzaklık formülü, çember, vektör YOK. 8. sınıf Pisagor, üçgende açı-kenar özellikleri ve paralel doğrularda açılar BİLİNİR.\n'
L={
'A':(['9.4.1','9.4.2','9.4.3','9.4.4'],'''# Tip listesi A: 9. sınıf geometri, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 40'ında şekil olsun ("geo", "koor" ya da "kareli").
'''+G+ORT+'''
## 9.4.1 Geometrik dönüşümler (10 soru)
Var: yansıma, öteleme, dönme (merkez, açı, YÖN yazılır); uzunluk-açı-alan korunur; art arda dönüşüm. Koordinatlı dönmede açı 90, 180, 270; eğik yansıma doğrusu yalnız $y=x$ ve $y=-x$. Formül ezberi, matris, homoteti YOK.
Hatalar: dönme yönünü ters alma; sırayı değiştirme; $x=a$'ya yansımada $a-x$ alma; döndürülen kenarla ilk kenarın eşitliğini görmeme.
- D1 | z 1,1,1 | Korunan/değişen özellik; verilen görüntüden dönüşümü ya da öteleme miktarını tanıma.
- D2 | z 2,2,2,2,2 | Dönme merkezini bulma; bir köşesi etrafında dönen üçgende açı/uzunluk; $x=a$ ya da $y=b$'ye yansıma ile öteleme bir arada; şeklin kendisine kaç derecede çakıştığı; orijinali görüntüden geri bulma.
- D3 | z 3,3 | Yansımayla en kısa yol (A'dan doğruya uğrayıp B'ye); dönmeyle iki üçgenin eş olduğunu görüp açı ya da uzunluk bulma.
## 9.4.2 Eşlik ve benzerlik koşulları (30 soru)
Var: asgari koşullar: eşlikte KKK, KAK, AKA; benzerlikte AA, KAK, KKK; köşe eşlemesi, benzerlik oranı; eş üçgende oran 1; çevre oranı = benzerlik oranı. YOK: alan oranı, Tales ve Öklid adı/formülü, açıortay-kenarortay teoremleri, ağırlık merkezi.
Hatalar: köşe sırasını yanlış eşleme; KKA'yı (açı iki kenarın arasında değil) eşlik koşulu sanma; AAA'yı eşlik sanma; kenar FARKININ eşit olmasını benzerlik sanma; oranı ters alma; ortak kenarı ya da ters açıyı görmeme; yalnız iki kenar oranını yeterli sanma.
- E1 | z 1,1,1,1 | Eş üçgenlerde karşılıklı elemanları okuma; verilen işaretlere göre hangi koşulun sağlandığı (şekilde "es" ve açılar).
- E2 | z 2,2,2 | Eşlik için hangi tek bilgi daha YETERLİ ya da YETERSİZDİR; KKA'ya karşıt örnek; çizilebilen farklı üçgen sayısı.
- E3 | z 1,2,2,2,3 | Ortak kenar/ortak açı/ters açı ile eşlik kurup uzunluk ya da açı bulma (iki ikizkenar ya da eşkenar üçgenin bitişik olduğu, kare içinde iki dik üçgen gibi durumlar).
- E4 | z 2,3 | Eşlik ispatında eksik ya da hatalı adım; gerekçe seçme.
- B1 | z 1,1,1,1 | Benzer üçgenlerde oran ve kenar eşleme; açılardan AA ile benzerliğe karar.
- B2 | z 1,2,2,2 | Hangi üçgen çifti benzerdir/değildir; benzerlik için hangi ek bilgi yeterli; kenar uzunluklarından KKK ya da KAK denetimi.
- B3 | z 2,2,2,2,3 | Ortak açılı iç içe üçgenlerde (paralel OLMADAN, eşit açı verilerek) benzerlik; ortak kenarın iki rol oynadığı durum; çevre oranı.
- B4 | z 2,3,3 | Kenarları harfle/tam sayı koşuluyla verilen benzerlik; iki farklı eşlemenin iki farklı cevap verdiği durum; iddia değerlendirme (I, II, III en çok 1 soruda).
## 9.4.3 Bir üçgenden benzer üçgenler oluşturma (16 soru)
Var: bir kenara paralel çizerek ya da dikme indirerek benzer üçgen elde etme; paralelin üçgenin içinde, uzantısında (kelebek) olması; orta noktaları birleştirme; benzerlik oranı ve çevre. YOK: homoteti adı, alan oranı, Öklid formülleri, "Tales" adı.
Hatalar: küçük/bütün yerine küçük/kalan oranı alma ($AD/DB$ ile $DE/BC$ eşitleme); kelebekte yanlış kenarları eşleme; birden çok paralelde oranları toplama.
- F1 | z 1,1,1,1 | Paralelle oluşan üçgende tek adım; kaç benzer üçgen çifti oluşur; hangi çizim benzer üçgen VERMEZ.
- F2 | z 1,2,2,2,2 | Paralelin üçgen dışında kalması (kelebek), dikme indirme, orta taban, kâğıttan paralel kesme.
- F3 | z 2,2,3 | Gerçek durum: ölçek, gölge, iki kez küçültme, yamukta köşegenlerin kesişimi.
- F4 | z 2,3,3,3 | Art arda iki paralel, içine kare/dikdörtgen yerleştirilen üçgen, iki benzerliği zincirleme.
'''),
'B':(['9.4.4','9.2.2','9.2.3','9.3.1','harman'],'''# Tip listesi B: 9. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir (3 sayı = 3 soru). En az 32'sinde şekil olsun (9.4.4'ün en az 15'inde "geo").
'''+G+ORT+'''
## 9.4.4 Tales, Öklid ve Pisagor teoremleri (18 soru)
Var: Tales (en az üç paralel doğrunun iki kesende ayırdığı parçalar orantılı; üçgende paralel); Öklid: dik üçgende hipotenüse inen yükseklik $h^2=p\\cdot k$, $b^2=k\\cdot a$, $c^2=p\\cdot a$; Pisagor ve sonucu: en uzun kenar $a$ için $a^2<b^2+c^2$ dar, $a^2>b^2+c^2$ geniş açılı; bu teoremlerin benzerlikle ya da alan parçalamayla ispatı. YOK: alan oranı, trigonometri, açıortay/kenarortay teoremleri.
Hatalar: Tales'te parçayı bütünle eşleme, paralel parça uzunluklarını kesendeki parçalarla orantılı sanma; Öklid'de $h=p\\cdot k$, $b^2=p\\cdot k$ alma, dik kenarı uzak parçayla çarpma; Pisagor'da hipotenüsü yanlış seçme, karekökü unutma.
- G1 | z 1,1,1,2,2 | Tales: iki kesen üç/dört paralel; parça uzunluğu; gerçek durum (merdiven, raf, sokaklar).
- G2 | z 1,1,2,2,2,3 | Öklid: verilen iki uzunluktan üçüncüsü; dik köşeden inen yükseklik olduğunu fark etme; bilgiyi dik üçgenin alanıyla denetleme.
- G3 | z 1,2,2 | Pisagor: kenar türünden açı türü (dar/dik/geniş); iki dik üçgenin ortak kenarı; tam sayı koşullu üçüncü kenar.
- G4 | z 2,2 | İspat adımı: hangi benzerlikten hangi eşitlik çıkar; hatalı adım.
- G5 | z 3,3 | Teoremlerden ikisini birleştirme.
## Tek konulu 1. dönem tekrarı: 12 soru
Aşağıda ZATEN VAR'da çok soru var: yapıca farklı durum bul. Konu bilgisi:
9.2.2 mutlak değer fonksiyonu $m(x)=\\pm|ax\\pm b|\\pm c$: tepe, görüntü kümesi, artan-azalan, parçalı gösterim, simetri ekseni. 9.2.3 doğrusal/mutlak değerli denklem-eşitsizlik ve modelleme (iki bilinmeyenli denklem sistemi adı, iki mutlak değer toplamı YOK). 9.3.1 üçgende açılar, dış açı, ikizkenar, büyük açı-büyük kenar, üçgen eşitsizliği (benzerlik, alan YOK).
- T1 | z 1,2,2,3 | 9.2.2 ("koor" şekilli en az 2)
- T2 | z 1,2,2,3 | 9.2.3 (en az 1 grafik ya da tablo)
- T3 | z 1,2,2,3 | 9.3.1 ("geo" şekilli en az 3)
## HARMAN (1. dönem genel tekrar): 26 soru | z 1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3 |
Her biri 1. dönem konularından EN AZ İKİSİNİ tek, kısa ve doğal bir soruda birleştirir; ikinci bilgi birincisi olmadan kullanılamasın, yapay yan yana koyma olmasın. `tip` "H1" ... "H26"; `konu` ASIL konunun kimliği; ayrıca `konular`: kullanılan bütün konu kimliklerinin listesi (en az 2). Eşlik, benzerlik, Tales, Öklid (9.4.2-9.4.5) KULLANILMAZ.
Asıl konu olarak kaç soru: 9.1.1 üslü-köklü, eşlenik, bilimsel gösterim (4); 9.1.2 aralık ve küme işlemleri (4); 9.1.3 sayı kümeleri, kapalılık, yoğunluk, karşıt örnek (3); 9.1.4 özdeşlikler ($(a\\pm b)^2$, $a^2-b^2$), işlem özellikleri, $AB=0$ (4); 9.2.1 doğrusal fonksiyonun nitel özellikleri (4); 9.2.2 (2); 9.2.3 (2); 9.3.1 (1); 9.4.1 yansıma, öteleme, dönme (2).
"a*b" gibi yeni işlem tanımı, sonsuz iç içe kök, küp özdeşliği, bileşke/ters fonksiyon, ikinci derece fonksiyon YOK. En az 10 harmanda şekil ("koor", "aralik", "alan", "geo", "tablo").
'''),
}

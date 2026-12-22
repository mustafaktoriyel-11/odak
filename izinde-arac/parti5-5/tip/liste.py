S='''Her soru başka bir düşünme yolu istesin: yalnız sayıları ya da bağlamı değişmiş ikiz soru yazma. "Kim yanlış yapmıştır" kalıbı dosyada en çok 3. Bağlamlar ve kişi adları çeşitli olsun. Şekildeki bilgi soru için GEREKLİ olsun (süs şekil yok); şekil cevabı yazılı göstermesin.
Henüz İŞLENMEMİŞ: işlem önceliği kuralı, örüntü kuralı, denklem/harf (boş kutu $\\square$ olur), olasılık, ortalama (aritmetik ortalama), medyan, tepe değer, oran-orantı. Doğal sayılarla dört işlem serbest; tek satırda parantezsiz karışık işlem yazma, adımları ayrı yaz.
'''
L={
'A':(['5.1.3','5.1.4'],'''# Tip listesi A: 5. sınıf, 56 soru. "z" sütunundaki her sayı bir soru demektir. En az 26'sında şekil olsun ("yuzluk", "dogru", "serit", "pay", "kareli", "tablo"; tablo en çok 7).
'''+S+'''SINIR (hepsi): kesirlerle ve ondalıklarla toplama, çıkarma, çarpma, bölme YOK (kökte de çözümde de). İçler dışlar çarpımı, EKOK/EBOB, devirli ondalık, yuvarlama, basamak adı (onda birler, yüzde birler), negatif sayı, %100'den büyük yüzde YOK. Ondalıkta virgülden sonra en çok 2 basamak. Çevrilen payda 2, 4, 5, 10, 20, 25, 50, 100. Ondalıkların karşılaştırılması yüzlük kartla ya da aynı sayıda basamakla ($0{,}4=0{,}40$) açıklanır. Bir bütünün kesri/yüzdesi kadarını bulma eş parçaya bölerek yapılır.
Aynı kesir iki soruda cevap olmasın. Şekilli kökte "eş parça/eş dilim" denmiş ve bütünün ne olduğu belli olsun.
## F tipleri: konu "5.1.4", FARKLI gösterimleri karşılaştırma, ikinci tur (30 soru)
Her F sorusunda en az iki ayrı gösterim (kesir, tam sayılı kesir, ondalık, yüzde, model) karşılaştırılsın. Bu konudan bankada 56 soru var (ZATEN VAR): onlardan yapıca ayrıl.
Hatalar: $0{,}35$'i $0{,}4$'ten büyük sanma; $\\%7$'yi $0{,}7$ sanma; $\\dfrac{3}{5}$'i $0{,}35$ ya da $\\%35$ sanma; tam kısmı unutma; boyalı yerine boyasızı alma; sırayı ters yazma; $0{,}5$ ile $0{,}50$'yi farklı sanma; bütünleri farklı olan yüzdeleri doğrudan karşılaştırma.
- F1 | z 1,1,1,1 | İki model (yüzlük kart, eş parçalı şerit, eş dilimli daire) ya da model ile sayı: hangisi daha büyük/dolu.
- F2 | z 1,1,2,2 | Kartlar: verilen sınır sayıya göre iki kutuya ayırma ("yarımdan küçük / yarımdan büyük", "$0{,}7$'den büyük"), yanlış kutudaki kart.
- F3 | z 1,2,2,2 | Sıralama zinciri: yanlış yerdeki sayı, yer değiştirince doğru olan iki sayı, araya giren sayı.
- F4 | z 2,2,2,3 | Durum: hazırlanma oranı, dolu depo, tamamlanan yol, indirim; bütünler EŞİTSE kim önde; kalan kısmı karşılaştırınca sıranın tersine dönmesi.
- F5 | z 2,2,3,3 | Rakam kartları ya da boş kutu: en büyük/en küçük ondalık, koşulu sağlayan yüzde, kaç farklı rakam.
- F6 | z 2,2,3 | Sayı doğrusu: ondalık/yüzde/kesir etiketli noktalar, hangi etiket yanlış, iki sayının tam ortası (aralık sayarak), yakınlık.
- F7 | z 2,2,3,3 | Gerekçe: karşılaştırmayı kanıtlayan ortak gösterim, "her zaman/bazen", karşı örnek, bir öğrencinin çözümünde ilk yanlış adım.
- F8 | z 2,3,3 | İpuçlarından gizli sayı (üç koşul, farklı gösterimlerle) ya da dört kişinin sırası.
## H tipleri: dönem karması, `konu` "5.1.4" ya da "5.1.3" (26 soru; 13'ü 5.1.4, 13'ü 5.1.3)
`konular` alanına köşeli ayraçtaki kimliği listeyle yaz (ör. "konular":["5.4.2"]); soru iki konuyu gerçekten birleştirsin. `konu` 5.1.4 olanda karşılaştırma/sıralama soruluyor; 5.1.3 olanda gösterim ya da bir bütünün kesri kadarı soruluyor.
- H1 | z 1,2,2,2,3 | [5.4.2] Alan: iki bahçenin/duvarın boyalı kısımları; kareli zeminde bölgelerin kesri, yüzdesi, karşılaştırması.
- H2 | z 1,2,2,3 | [5.4.1] Çevre: kenarların çevreye göre kesri; iki dikdörtgende karşılaştırma; tel, çit.
- H3 | z 1,2,2,3 | [5.3.3] Açı: dik/doğru/tam açının (90, 180, 360 derece) kesri ya da yüzdesi kadar olan açılar; hangisi daha geniş; dar mı geniş mi.
- H4 | z 1,1,2,2,2,3,3 | [5.1.2] Dört işlemli problem: para, bilet, üretim, yol; bütünün kesri ya da yüzdesi kaç tane; farklı bütünlerin aynı yüzdesi; iki planı karşılaştırma.
- H5 | z 1,2,2,2,3,3 | [5.1.1] ya da [5.4.4] Büyük sayılar (nüfus, izlenme, basılan kitap) ile kesir/yüzde; çevre-alan problemi ile kesir.
'''),
'B':(['5.5.1','5.5.2'],'''# Tip listesi B: 5. sınıf, 56 soru (kategorik veri). "z" sütunundaki her sayı bir soru demektir. En az 44'ünde şekil olsun: "sutun", "noktaka", "sekilg", "cetele", "tablo", "daire" hepsi kullanılsın (tablo en çok 12, daire en çok 9, sutun en çok 18, noktaka, sekilg ve cetele en az 5'er).
'''+S+'''SINIR (hepsi): KATEGORİK veri (renk, tür, ders, ulaşım, gün, şehir...). Ortalama, medyan, tepe değer, açıklık, göreli sıklık, ikili sütun grafiği, çizgi grafiği, histogram adı GEÇMEZ. "En çok tekrar eden/en çok seçilen, en az seçilen, verinin yoğunlaştığı grup, sıklık" denebilir. Daire grafiğinde dilim AÇISI hesaplanmaz ve yazılmaz: dilim yarım, çeyrek, eş dilim ya da yazılı yüzde ile okunur; daire parça-bütün ilişkisini gösterir. Kesirle işlem yok; yarısı, çeyreği, $\\%25$'i gibi basit pay bölmeyle bulunur. Olasılık yok.
Sayılar gerçekçi, toplamlar tutarlı olsun (kodla denetle). Grafikte her öğrencinin TEK seçim yaptığı soru için önemliyse kökte söyle. Yatay eksendeki adlar kısa (en çok 7 harf).
Hatalar: şekil grafiğinde anahtarı kullanmama, yarım şekli tam sayma; çetelede çizgi demetini 4 sayma; eksen aralığını 1 sanma; sütun sayısını veri sayısı sanma; "kaç fazla" yerine büyük değeri verme; toplamı değil tek grubu alma; daire dilimini kişi sayısı sanma; sütun yüksekliğini kesilmiş eksende doğrudan karşılaştırma; örneklemi herkes sanma.
## V tipleri: konu "5.5.1", kategorik veriyle çalışma (40 soru)
- V1 | z 1,1,1,2,2 | Araştırma sorusu: veriyle yanıtlanabilir, cevabı kişiden kişiye değişen, amacı net soru hangisi; hangisi kategorik veri verir; tek cevabı olan soru araştırma sorusu değildir; hangisi iki grubu KARŞILAŞTIRMA sorusu.
- V2 | z 1,1,2,2 | Plan ve anket: kime, nerede sorulmalı; anket sorusunun seçenekleri (çakışan/eksik seçenek); araştırma adımlarının sırası; veriyi kaydetme.
- V3 | z 1,1,2,2 | Çetele ve sıklık tablosu: ham listeden (kökte kısa liste) sıklık bulma, çeteledeki eksik, liste ile tablo uyuşmazlığı, toplamdan eksik sıklık.
- V4 | z 1,2,2,3 | Şekil grafiği: anahtar, yarım şekil, anahtar değişince şekil sayısı, toplam verilip anahtarı bulma.
- V5 | z 1,1,2,3 | Nokta grafiği: okuma, iki grubun toplamı, yeni veriler eklenince değişim, tablo ile eşleştirme.
- V6 | z 1,1,2,2,2,3 | Sütun grafiği: eksen aralığından okuma, eksik sütun (toplamdan ya da koşuldan), iki sütunun farkı, iki kat/yarı ilişkisi, sütunun yer değiştirmesi.
- V7 | z 1,2,2,3 | Daire grafiği: yarım/çeyrek/yazılı yüzde dilimden kişi sayısı; dilimden bütünü bulma; daire ile tablo eşleştirme; dairenin söylemediği bilgi.
- V8 | z 2,2,2 | Grafik seçme ve gösterimler arası geçiş: hangi grafik parça-bütünü, hangisi grupları karşılaştırmayı daha iyi gösterir; aynı veriyi gösteren iki gösterim.
- V9 | z 2,3,3,3,2,2 | Harman, `konular` ["5.1.2"], ["5.1.3"] ya da ["5.1.4"] (ikişer tane): grafikten okunan sayılarla para/üretim problemi; bir grubun bütüne kesri, yüzdesi; iki sınıfta (toplamları farklı) aynı seçimin payını karşılaştırma. `konu` yine "5.5.1".
## Y tipleri: konu "5.5.2", başkasının veriye dayalı sonucunu değerlendirme (16 soru)
Yorumun grafikle desteklenip desteklenmediği tartışmasız olsun: "kesin çıkar / çıkmaz" ayrımı kökten ve şekilden belli olsun.
- Y1 | z 1,1,2,2 | Grafiğe bakılarak söylenen cümlelerden hangisi doğru/YANLIŞTIR ya da bu veriden çıkarılAMAZ (neden, gelecek, sorulmamış kişiler).
- Y2 | z 1,2,2 | Kesilmiş eksen ("taban") ya da eşit aralıklı olmayan gösterim yüzünden abartılan fark; gerçek fark kaç; neden yanıltıcı.
- Y3 | z 1,2,2 | Veri kimden toplandı: yalnız spor salonunda sorulan "en sevilen etkinlik" gibi yanlılık; sonucu bütün okula genelleme.
- Y4 | z 2,2,3 | Haber başlığı, afiş ya da sunum cümlesi ("yarısından çoğu", "iki katı", "herkes") veriyle çürütülür ya da kabul edilir; toplamı bulmak gerekir.
- Y5 | z 2,3,3 | Yönlendiren anket sorusu; yüzde ile kişi sayısını karıştıran iddia (toplamları farklı iki grup); sonucu doğrulamak için hangi EK bilgi gerekir.
''')}

G='SINIR (hepsi): negatif sayı, üslü gösterim, değişkenli denklem, karekök YOK. Bilinmeyen, modelle ya da tersten işlemle bulunur.\n'
L={
'A':(['6.1.1','6.1.2','6.1.3','6.1.4'],'# Tip listesi A: 6. sınıf, 32 soru. "z" sütunundaki her sayı bir soru demektir.\n'+G+'''Asal çarpanlar $2\\cdot2\\cdot3$ gibi yazılır.
## 6.1.1 Çarpan ve kat
Hatalar: 1'i ve sayının kendisini çarpan saymama; çarpan ile katı karıştırma; 0'ı kat saymama/sayma belirsizliği (kökte "pozitif" de).
- A1 | z 1,1 | Çarpan çiftleri; sayıyı eş sıralara dizme; eksik çarpan.
- A2 | z 2,2,2 | Çarpan/kat koşullarını birleştirme (aralık, tek-çift, fark).
- A3 | z 2,3,3 | Bir önermenin (ör. "a, b'nin katı ise...") doğru/yanlışlığı, karşı örnek; iki sayının toplamının/farkının bölünmesi.
## 6.1.2 Bölünebilme (2, 3, 4, 5, 6, 9, 10)
Hatalar: 3 ve 9 için son basamağa bakma; 4 için yalnız son rakama bakma; 6 için yalnız 3'e bakma; 2 ve 4'e bölünen 8'e bölünür sanma.
- A4 | z 1,1 | Kuralı tanıma; hangi sayıya bölünür/BÖLÜNEMEZ.
- A5 | z 2,2,2 | Eksik rakam; kalan bulma; en az kaç eklenmeli/çıkarılmalı.
- A6 | z 2,3,3 | Birden çok kuralı birleştirme, şifre/ürün kodu bağlamı, kaç farklı sayı.
## 6.1.3 Asal sayılar ve asal çarpanlar
Hatalar: 1'i asal sayma; tek sayıları asal sanma (51, 91); çarpan ağacında asal olmayan uç bırakma.
- A7 | z 1,1 | Asal/bileşik tanıma, çarpan ağacı (sözle ya da tabloyla) tamamlama.
- A8 | z 2,2,2 | Asal çarpanlardan sayıya; asal çarpan koşullu sayı.
- A9 | z 2,3 | Asal sayılarla akıl yürütme (toplam, çarpım, teklik-çiftlik).
## 6.1.4 Ortak bölen, ortak kat, aralarında asal
En büyük ortak bölen / en küçük ortak kat açık adıyla yazılır. Hatalar: ikisini karıştırma; aralarında asal = ikisi de asal sanma.
- A10 | z 1,1 | Ortak bölen/kat listesinden okuma; aralarında asal.
- A11 | z 2,2,2,2 | Gerçek durumda hangisi gerekli kararı, sonra bir adım.
- A12 | z 2,3,3 | Aralık ya da ek koşullu ortak kat/bölen; üç koşul.
'''),
'B':(['6.4.1','6.4.2','6.4.3','6.4.4'],'# Tip listesi B: 6. sınıf, 39 soru. "z" sütunundaki her sayı bir soru demektir. En az 10\'unda şekil/tablo olsun.\n'+G+'''
## 6.4.1 Kesir, ondalık ve yüzdeyle dört işlem problemleri
Hatalar: pay-payda ayrı ayrı toplama; bölmede ters çevirmeme; "kalanın" yerine "tamamının" kesri; yüzdeyi TL sanma; ardışık yüzdeleri toplama; virgül hizası.
- K1 | z 1,1,1 | Tek adımlı kesir çarpma/bölme/çıkarma, anlam içeren kısa durum.
- K2 | z 1,2,2 | Yüzde ile kesir/ondalık arasında geçiş; indirim, artış.
- K3 | z 2,2,2 | Ondalıkla gerçek problem (birim fiyat, ölçü, para üstü).
- K4 | z 2,2,3 | Parça-bütün, kalanın kesri; kesir şeridi (grafik "serit") modeli.
- K5 | z 2,3,3,3 | Çok adımlı, birden çok gösterimin karıştığı problem; hangi seçenek daha avantajlı.
## 6.4.2 Ondalık gösterimleri çözümleme
Hatalar: basamak adını karıştırma; sıfır basamağını atlama; uzun ondalığı büyük sanma.
- K6 | z 1,1 | Basamak değeri, çözümleme (paydası 10, 100, 1000 olan kesirler toplamı).
- K7 | z 2,2,2 | Eksik basamak/çözümleme; rakam yer değiştirince değişim.
- K8 | z 2,3 | Koşullarla ondalık sayı oluşturma.
## 6.4.3 Kesir-bölme ilişkisi, sonlu ve devirli ondalık
Hatalar: $3:4$'ü $\\dfrac43$ yazma; devri yanlış yazma; devirli sayıyı kesilmiş hâline eşit sanma.
- K9 | z 1,1,1 | Paylaştırma = kesir; bölmeyle ondalığa çevirme.
- K10 | z 2,2,2 | Sonlu mu devirli mi; devir gösterimi; hesap makinesi ekranı.
- K11 | z 2,3 | Örüntü: $\\dfrac19,\\dfrac29,\\dots$ ya da $\\dfrac1{11},\\dots$ gözleminden genelleme, devirden basamak.
## 6.4.4 Uzunluk ölçme birimleri
Hatalar: 10'un yanlış kuvvetiyle çarpma; farklı birimleri çevirmeden toplama. Alan birimi YOK.
- K12 | z 1,1 | Uygun birim/tahmin; tek dönüşüm.
- K13 | z 2,2,2 | Karışık birimli toplama-karşılaştırma; cetvelin 0'dan başlamadığı ölçme (grafik "dogru", bolme 10).
- K14 | z 2,2,3 | Uzunluk problemi (aralık, kat kat dolama, ölçek YOK).
'''),
'C':(['6.2.1','6.2.2','6.2.3','6.2.4','6.2.5','6.3.1','6.3.2','6.3.3'],'# Tip listesi C: 6. sınıf, 41 soru. "z" sütunundaki her sayı bir soru demektir. En az 18\'inde şekil/tablo olsun.\n'+G+'''
## 6.2.1 Kategorik ve nicel kesikli veri
- V1 | z 1,1,2 | Veri türünü ayırt etme (sayı gibi görünen kategorik: forma no, okul no; ölçümle elde edilen sürekli veri kesikli DEĞİL), gerçek araştırma içinde.
## 6.2.2 Araştırma sorusu, toplama, düzenleme, görselleştirme
- V2 | z 1,2 | Araştırma sorusu ve kimden veri toplanacağı; değişkenlik gösteren cevap.
- V3 | z 1,2,2,3 | Sıklık tablosu, sütun grafiği, nokta grafiği ("nokta") okuma ve eksik tamamlama; aynı veriyi doğru gösteren.
## 6.2.3 Aritmetik ortalama, ortanca, tepe değer, açıklık
Hatalar: sıralamadan ortanca; nokta grafiğinde sıklığı değil değeri toplama; tepe değer diye sıklığı yazma.
- V4 | z 1,1 | Doğrudan ama kavram yoklayan (sırasız veri, çift sayıda veri, iki tepe değer).
- V5 | z 2,2,2 | Grafikten/tablodan ölçü bulma; ortalamayı paylaştırma-denge olarak kullanma.
- V6 | z 3,3 | Veri eklenip çıkarılınca ölçülerin değişimi; hangi ölçü uygun.
## 6.2.4 Kök-yaprak gösterimi (grafik "kokyaprak" kullan)
Hatalar: yaprağı tek başına veri sanma; kökü tekrarlanan yapraklarda atlama.
- V7 | z 1,1 | Okuma: veri sayısı, en büyük, belirli aralık.
- V8 | z 2,2,3 | Ortanca, tepe değer, açıklık; eksik yaprak bulma.
## 6.2.5 Yorumları değerlendirme
- V9 | z 2,2,3 | Hatalı/yanlı yorumu bulma: küçük ya da taraflı grup, kesik eksen (başlangıcı kökte söyle), ortalamaya aykırı değer etkisi.
## 6.3.1 Deneysel olasılık, deney, çıktı
SINIR (6.3): iki olayın "ve/veya"sı yok; tek deney. Hatalar: istenmeyene oranlama; deney sayısı yerine sonuç çeşidi.
- V10 | z 1,1,2,2,3 | Çıktıları belirleme, deney sonuçları tablosundan deneysel olasılık; iki deneyin birleştirilmesi.
## 6.3.2 Göreli sıklık ve olasılık tahmini
- V11 | z 1,1,2,2 | Göreli sıklık (kesir, ondalık, yüzde), tablodan karşılaştırma.
- V12 | z 2,2,3 | Tekrar arttıkça göreli sıklığın belli bir değere yaklaşması; göreli sıklıktan tahmin.
## 6.3.3 Olasılık değerini yorumlama
- V13 | z 1,1,2,2,3 | 0-1 arası değerin anlamı, olasılık çizgisinde yer (grafik "dogru", min 0 max 1, bolme 10), günlük ifadeyle eşleme; tahminlerden hangisi veriye uygun.
''')}

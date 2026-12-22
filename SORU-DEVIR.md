# Matematiğin İzinde: soru üretim planı (19 Aralık 2026)

Yeni oturum buradan başlar. Mustafa'nın istediği: yıl sonuna kadar her sınıfa her gün yetecek özgün soru; kalite öncelikli, kota için alt ajanlar (Sonnet, Haiku); en sonda sınıf sınıf soru bankası PDF'i.

## 1. Kararlar
- Günlük set 5 soru: **4 yeni + 1 genel tekrar** (Mustafa onayladı, 19 Aralık). Kod henüz 5'i de yeni seçiyor.
- 9 sınıf: 5, 6, 7, 8, 9, 10, 11, 12, Mezun. Bitiş 25 Haziran 2027.
- Ana dala gönderme yalnız Mustafa "gönder" deyince.
- **Mustafa (19 Aralık 17:12): "Her defasında soruları kontrol etmek istemiyorum."** Partiler ona onaya sunulmaz, inceleme sayfası yapılmaz. Ana model her soruyu kendisi okur, kuşkulu soruyu düzeltir ya da atar; yalnız onun karar vermesi gereken bir konu varsa tek soruyla sorar.
- **Mustafa (19 Aralık 17:23): biten partiler (yalnız bu not + `izinde-arac/parti*` klasörleri) ana dala ona AYRICA SORULMADAN gönderilir; her 100 soruda rastgele 5'i ona gösterilir.** Uygulama kodu, `veri/` ve `[apk]` için "gönder" kuralı sürer.
- **Mustafa (19 Aralık 22:08), kota kararları; 10. sınıftan itibaren geçerli:**
  - Yazımı parti başına 2 Sonnet ajanı yapar.
  - Kör çözümün TAMAMINI önce Haiku yapar; Sonnet yalnız anahtarla uyuşmayan (ya da "sorun" yazılan) sorulara bakar.
  - Ajan bitişlerinde ara rapor yazılmaz; ana model soruları ve şekilleri tek seferde okur.
  - **Mezun için ayrı soru YAZILMAZ**; Mezun soruları 9-12 partilerinden seçilir.
  - Parti bitince durulur; sonraki sınıf Mustafa isteyince başlar.
  - Mustafa bu kararların hepsini 20 Aralık 02:04'te 11. sınıf partisini başlatırken yineledi; 12. sınıfta da geçerli. 20 Aralık 02:41'de 12. sınıf partisini başlatırken aynı kararları yeniden yazdı (2 Sonnet yazar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur).
  - **22 Aralık 2026 02:04'te 5. sınıf partisini isterken aynı kararları yeniden yazdı; 2. dönem partilerinde de geçerli:** yazımı 2 Sonnet; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur. 5. sınıfın 1. dönemi bitmiş olduğu için soruldu, "2. dönem, 112 soru (yalnız kesirler)" seçti.
  - Mustafa başka sohbetlerde diğer sınıfları aynı anda yazdırabilir: aynı sınıf iki sohbete verilmez; göndermeden önce main yeniden çekilir, bu dosyada yalnız kendi sınıfının satırı eklenir.
- Lisede Anadolu lisesi planı esas; fen lisesi planı biraz farklı (11 aynı), kullanılmıyor.
- Yapılacak küçük düzeltme: `mufredat.json` 8.11.1 adındaki "dönme" çıkarılır (planda yok). Mevcut sorularda da plan dışı içerik taranır.
- Soru dili, zorluk ve yanlış şıklar için Mustafa'nın pilotta işaretledikleri bu dosyaya örnek olarak yazılır.
- Uygulamanın güncel durumu ve bekleyen işler: `PLAY-DEVIR.md` §0 ve §1.
- PDF en sonda; sayfa tasarımını Mustafa paylaşacak. Tek kaynak `veri/izinde/sorular-*.json` (cevap `c`, kısa açıklama `a`); sorular PDF için yeniden yazılmaz.

## 2. İhtiyaç (`node izinde-arac/ihtiyac.js 5 2026-12-19`)
- Mevcut 1.378 soru; 19 Aralık'ta bütün sınıfların setinde daha önce çıkmış soru var (havuz tükendi).
- 19 Aralık – 25 Haziran 189 gün. 4 yeni/gün: sınıf başına 756, toplam 6.804; kullanılmamışlar düşünce **yaklaşık 6.500 yeni soru**.
- Haftalık tüketim: sınıf başına 28, toplam 252. Hedef: hep en az 4 hafta önde olmak.

## 3. ADIM 0 — toplu soru eklemeden ÖNCE kod düzeltmesi (Play güncellemesi ister)
**Sorun:** `gununSeti` geçmişi kaydetmez, 23 Kasım'dan bugüne her günü ŞİMDİKİ havuzla yeniden hesaplar. Havuza soru eklenince hesaplanan geçmiş değişir ve öğrencinin gerçekten çözdüğü sorular "hiç çıkmamış" sanılır. Deneme: 140 yeni soru eklenince sonraki 28 günün 140 sorusundan 8. sınıfta 42, 9'da 64, Mezun'da 56'sı daha önce çıkmıştı.
**Çözüm (öneri):**
1. Soruya `ilk` alanı (YYYY-AA-GG): seçici g gününde yalnız `ilk` yoksa veya `ilk <= g` olan soruları görür. Böylece geçmiş günler değişmez. Yeni partide `ilk`, gönderimden en az 3 gün sonrası olsun (uygulama yeni dosyayı bir sonraki açılışta kullanır).
2. 4+1 kuralı sabit bir başlangıç gününden itibaren uygulansın (önceki günler eski kuralla hesaplansın). Tekrar sorusu: en az 15 gün önce çıkmış, en uzun süredir görülmeyenlerden, o gün seçilen 4 sorunun konularından farklı bir konudan.
3. `js/izinde-secim.js` ile `izinde-arac/izinde_ortak.py` BİRLİKTE değişir; `test_secim.py` eşleşmeli. `dogrula.py` `ALAN` listesine `ilk` eklenir ve tarih biçimi denetlenir. `js/18-izinde.js` `setAl`: "görülmüş soru yerine mantık sorusu" kuralı bilerek konan 1 tekrarı değiştirmesin.
4. Deneme: yukarıdaki ekleme senaryosunda daha önce çıkmış soru yalnız bilerek konan tekrar olmalı.
Eski uygulama sürümleri `ilk` alanını yok sayar; onlarda bir miktar tekrar görülür.

### 3a. ADIM 0 HAZIR: `adim-0` dalında (20 Aralık 2026), ana dala GİRMEDİ
**Mustafa (20 Aralık 03:28): Play üretim incelemesi bitmeden Adım 0 ana dala/Play'e gitmez.** 03:29'da dalda hazırlanıp denenmesini istedi. `veri/` dalda da değişmedi; veriyi yayın günü betik üretir.
- **Alanlar:** `ilk` (o günden önce seçilmez), `bitis` (o günden itibaren seçilmez; soru dosyada KALIR, yoksa kayıtlı setler eksilir), `gun` (o günün yeni sorularına önce alınır; Mezun'da dört sınıf karması). Çıkarılacak 46 soru silinmez, `bitis` alır.
- **Kural `mufredat.json` `secim` ile açılır** (`baslangic`, `somestr`): başlangıçtan önceki günler eski kuralla aynen hesaplanır. Normal gün 4 yeni + 1 tekrar (en az 15 gün önce çıkmış, farklı konu). Sömestr (25 Ocak - 7 Şubat): 5 ayrı konudan tekrar, en çok 2'si hiç çıkmamış soru (hepsi ilk günlerde bitmesin diye). Bilerek konan tekrar mantık sorusuyla değişmez.
- **Eski uygulama sürümleri:** yeni soru dosyaları `min_surum: 2` taşır, eski sürüm bunları almaz, telefondaki kopyayla sürer (işlenmemiş konu görmez). Yeni sorular için Play güncellemesi şart.
- **Denendi:** `test_secim.py` JS = Python 3.075/3.075; `senaryo.js` 28 Aralık ve 6 Ocak başlangıcıyla 9 sınıfta geçmiş günlerde değişiklik 0, istenmeyen tekrar 0, erken soru 0, her normal günde 4 yeni; `ilk` silinince senaryo hatayı yakalıyor. Tarayıcıda 9 sınıf x 3 tarih baştan sona çözüldü, hata yok; eski/yeni Android sürümünün uzaktan veri alışı taklit edildi. **Gerçek telefonda denenmedi.**
- **Yayın günü sırası (onay + "gönder" sonrası):** (1) `git merge adim-0`; (2) `python3 izinde-arac/yayinla.py BASLANGIC --yaz` (başlangıç, gönderimden en az 3 gün sonra; Play güncellemesinin yayılma süresi de hesaba katılır); (3) `dogrula.py`, `test_secim.py`, `senaryo.js ESKI YENI`; (4) "Uygulamayı paylaş" (PLAY-DEVIR §1); (5) `sw.js` SURUM +1, commit `[apk]`; (6) Play'e yükleme Mustafa'da; (7) gerçek telefonda doğrula.
- 2. dönem partileri de `yayinla.py` ile eklenir (`parti*` klasörlerini okur). Dikkat: ilk yayından SONRA başlangıç tarihi DEĞİŞTİRİLMEZ, yoksa geçmiş kayar; betik yeni partide o tarihten önceki `ilk`'i gönderim + 3 güne çekecek biçimde genişletilmeli.

### 3a-2. v358 HAZIR: `adim-0` dalında (20 Aralık 2026, 20:05), "gönder" bekliyor
- **Üretim erişimi 20 Aralık'ta verildi.** Mustafa v357'yi (357288) üretime, yalnız Türkiye, incelemeye gönderiyor. 16 KB uyarısı için "Yine de devam et" seçildi (neden: ML Kit 18.1.0 `libdigitalink.so`).
- **v358 içeriği (dalda, `veri/` dahil üretildi; başlangıç 4 OCAK 2027):** yeni sorular ve 4+1 kuralı · ML Kit 19.0.0 (16 KB; CI artık denetliyor) · Ayarlar'da "Uygulamayı paylaş" · kitap ve not defteri başlıkları (ders adı bölünmez; defterde en çok 3 satır + "…") · kendi oluşturulan not defterinde ⋮ / uzun basış: Yeniden adlandır, Sil · Ayarlar'daki sürüm yazısı GÖRÜNMEZ ama yeri duruyor (5 dokunuş = önizleme; soru bildirimi sürümü oradan okur). Sürüm no 358'e çıktı.
- **Denendi:** 5 ekran genişliği x 3 sınıf başlık ölçümü, menü/silme/uzun basış/paylaş tarayıcıda; deneme APK'sı derlendi (GitHub `android-deneme`), 16 KB denetimi geçti. **Gerçek cihazda denenecek:** el yazısıyla başlık, silme, paylaş, başlıklar, 4 Ocak'ta ilk set.
- **Deneme APK'sı Play sürümüyle aynı cihaza kurulmaz** (imza farklı; Play sürümünü kaldırmak veriyi siler). Deneme yolu: v358 kapalı test.
- **"Gönder" gelince:** main'i dala al, `git merge adim-0` (veri zaten üretilmiş; başlangıç tarihi değişecekse önce `yayinla.py YENI_TARIH --yaz`), commit `[apk]`, AAB → kapalı test → telefonda deneme → üretim (v357 onayından sonra). 4 Ocak için gönderim en geç 1 Ocak; yetişmezse tarih ileri alınır. **Duyuru v358 üretimde olunca.**

## 3b. ADIM 1 — hafta hafta müfredat (soru yazmadan önce)
- `veri/izinde/mufredat.json` 5-12. sınıf konu BAŞLANGIÇ haftaları MEB 2026-2027 taslak yıllık planlarından (Mustafa 21 Kasım'da yükledi; `izinde-arac/plan_uygula.py`). `tasarim/mufredat-kaynaklar.md` daha eski: oradaki "haftalar tahmin" notu 5-12 için geçersiz. Mezun'un haftası yok; TYT/AYT kapsamı 2027 ÖSYM kılavuzuyla doğrulanmadı.
- **Eksik:** uzun konuların İÇ haftaları yok. Konu başladıktan 14 gün sonra bütün soruları açılıyor; oysa konu 4-6 hafta sürüyorsa son haftaların kazanımı henüz işlenmemiş olur.
- **9-12 yapıldı (19 Aralık):** Mustafa'nın yüklediği MEB zip'inden `izinde-arac/haftalar-lise.json` çıkarıldı ve `mufredat.json` ile karşılaştırıldı; 68 konunun 68'inin de başlangıç haftası resmî planla aynı. 11. sınıfta resmî kod 11.3.3-11.3.8 bizde 11.4.1-11.5.2'dir; 9.5.3 bizde 9.5.2 içindedir. Kimlikler DEĞİŞTİRİLMEZ.
- **Plan neyi vermez:** 12. sınıfta alt kazanımların haftaları var. 9-11'de (Maarif) bir öğrenme çıktısı haftalarca aynı satırla yinelenir; iç sıra süreç bileşenlerinden ve MEB ders kitabından çıkarılır, tahmin olarak işaretlenir ve Mustafa'ya onaylatılır.
- **5-8 yapıldı (19 Aralık):** `izinde-arac/haftalar-ortaokul.json`. 93 konunun 88'i resmî planla aynı haftada. 5.4.1 ve 5.5.2 bizde 1 hafta GEÇ (plan 21 Aralık ve 26 Nisan); 6.3.3, 6.2.3, 6.2.4 bir öğrenme çıktısının iç bölümü olduğu için bilerek geç. Hepsi geç yönünde: işlenmemiş konu sorulmaz. Resmî kodlar 6, 7 ve 8'de bizim kimliklerden farklıdır, `konu` alanı eşler.
- 8. sınıfta plan kazanımı haftasına kadar verir. Sınırlar: 8.11.1 yalnız öteleme ve yansıma (konu adında "dönme" geçse de planda dönme YOK, dönme sorusu yazma); 8.12.1'de silindirin yüzey alanı ve hacmi var, piramit ve koni yalnız tanıma ve açınım.
- 6.6.4 köşegen özelliklerine ek olarak 1 Mart haftasındaki açı problemlerini (resmî 6.3.4), 6.7.2 ise 17 Mayıs'taki alan problemlerini (resmî 6.4.3) de kapsar.
- Her soruya yazılırken ait olduğu hafta belirlenir; `ilk` = o hafta + 14 gün (ya da gönderim + 3 gün, hangisi geçse). Böylece işlenmemiş kazanımdan soru gelmez.
- 4 hafta ve daha uzun süren konular (öncelikle bunlar bölünür): 5.1.2 (4 hf), 5.1.4 (4 hf), 5.5.1 (4 hf), 6.4.1 (4 hf), 8.3.1 (5 hf), 8.7.1 (6 hf), 8.9.1 (4 hf), 8.12.1 (4 hf), 9.5.1 (4 hf), 9.6.1 (6 hf), 9.7.2 (4 hf), 11.2.1 (5 hf), 11.3.1 (7 hf), 11.5.1 (4 hf), 11.5.2 (4 hf), 12.6.2 (4 hf), 12.7.1 (5 hf).
- Mevcut 1.378 sorunun aynı sorunu taşıyıp taşımadığı da bu tabloyla bir kez taranır.

## 4. Üretim sırası
1. **Pilot:** 8. sınıf, 28 soru (1 hafta). Mustafa okur; kaliteyi ve harcanan kotayı ölç, bu dosyaya yaz.
2. **İlk 4 hafta:** sınıf başına 112, toplam 1.008.
3. **Sonra** haftalık 252; yarıyıl tatilinde arayı aç.
4. **PDF** en sonda.

Konu dağılımı: o günlerde AÇIK konulara yaz (açılış = `hafta` + 14 gün); son 21 günde açılan konular günlük setin en az %40'ını alır, onlara daha çok yaz. Mezun'da bütün konular açıktır. Sorusu hiç olmayan konular §7'de.

## 4a. 1. AŞAMA: ocak sonu + sömestr (Mustafa, 19 Aralık 20:49)
**"Her sınıfta ocak ayının sonunu görelim ilk aşamada; iki haftalık sömestrı hesaba kat, sömestrde genel tekrar soruları gösterebiliriz."**
- Takvim (MEB): 1. dönem 22 Ocak Cuma biter; sömestr 25 Ocak – 5 Şubat; 2. dönem 8 Şubat. Son işlenen hafta 18 Ocak (9-11'de hafta tablosu 11 Ocak'ta biter).
- **Kapsam:** her sınıfta 18 Ocak haftasına kadar işlenen BÜTÜN konular. 2. dönem konusu (8 Şubat ve sonrası) 1. aşamada yazılmaz; 8.7.1 gibi dönemi aşan konunun yalnız başlangıcı varsa 2. aşamaya kalır.
- **Sayı:** dağıtım 28 Aralık'ta başlarsa 24 Ocak'a kadar 28 gün x 4 yeni = sınıf başına `ilk` < 25 Ocak olan 112 soru. Son haftaların soruları 14 gün kuralıyla sömestrde açılır; bunlar 112'ye EK sayılır.
- **Sömestr seti (25 Ocak – 7 Şubat, Adım 0 koduna eklenecek ÖNERİ):** günde 5 sorunun 5'i de 1. dönem konularından genel tekrar, 5'i 5 ayrı konudan. Öncelik: (1) hiç görülmemiş sorular (sömestrde açılanlar + `harman` işaretliler), (2) en uzun süredir görülmeyenler, en az 15 gün önce çıkmış. Yeni soru şartı yok.
- `harman: true` = en az iki konuyu birleştiren dönem tekrarı sorusu (`konular` alanı); 9-12 partilerinde de sınıf başına ~10 tane yazılsın.

| Sınıf | Toplam yeni | 25 Ocak'tan önce açık | Sömestrde açılan | Harman |
|---|---|---|---|---|
| 5 | 120 | 112 | 8 | 0 |
| 6 | 115 | 112 | 3 | 3 |
| 7 | 132 | 112 | 20 | 20 |
| 8 | 123 | 112 | 11 | 11 |
| 9 | 126 | 112 | 14 | 10 |
| 10 | 126 | 112 | 14 | 10 |
| 11 | 112 | 112 | 0 | 10 |
| 12 | 126 | 112 | 14 | 10 |
| Mezun | 112 (seçme) | 112 | 0 | - |

- 6.2.1-6.2.4'ün açılışı (4 ve 18 Ocak): Mustafa 19 Aralık'ta onayladı ("Sıra doğru").

## 4b. Pilot sonucu (19 Aralık 2026, 8. sınıf, 28 soru) — Mustafa ONAYLADI
- **Mustafa (19 Aralık 16:29): "Bütün sorular iyi beğendim."** 28 sorunun hepsi olduğu gibi kalır; soru işaretlemedi. Sonraki partilerde dil, zorluk ve yanlış şık ölçüsü bu 28 sorudur. Ana dala gönderme için ayrıca "gönder" gerekir.
- Sorular `izinde-arac/pilot-8/sorular.json` (8-0131 … 8-0158; `soru` uygulamaya gidecek nesne, `ilk`/`kazanim`/`hata` yan bilgi). `veri/izinde/sorular-8.json`'a EKLENMEDİ: önce Adım 0.
- Dağılım: 8.1.1 4, 8.2.1 5, 8.3.1 7, 8.4.1 8, 8.5.1 4; zorluk 9/13/6; doğru şık 7/7/7/7. 8.5.1'den yalnız 14 Aralık haftasının kazanımları (8.5.1.1, 8.5.1.2); olasılık değeri hesabı 28 Aralık haftasında işleniyor.
- Kalite: kör çözümde 28/28 anahtarla aynı (Haiku 9, Sonnet 19). Hesap betiği 25 soruyu doğruladı, 3 sözel soru elle. `dogrula.py` 0 HATA, 0 UYARI.
- Kör çözüm yalnız yanlış cevabı yakalar. Ana model okumasında esaslı değişen 7 soru: bankadakine ya da tip örneğine benzeyen 3 (C3, K6, O3), zorluğu düşük V3, şıkları zayıf K7 ve U4, kökü bulanık V8. Bu okuma adımı ATLANMAZ.
- Alt ajan kotası (bildirilen belirteç): yazım Sonnet 85.744 + 76.334, kör çözüm Sonnet 58.723 + Haiku 56.907; toplam 277.708, soru başına ~9.900. Ana modelin kullanımı ölçülemedi.
- Ders: yazara `konu` kimliğini örnekle ver (ad yazdılar); bankadaki benzer soruları "ZATEN VAR" satırında tam listele.
- Grafikleri ajan çizmez, veri verir; `grafik.py` SVG üretir.
- Betiklerdeki yollar pilot oturumununkidir (`/home/claude/pilot/`, `/home/claude/mustafaktoriyel-11/odak/`); yeni oturumda değiştir. Sıra: `kontrol.py` → `hazirla.py` → `hesap.py` (sorulara özel) → kör çözüm → `dogrula.py` → `sayfa.js`.

## 4c. 8. sınıf 2. parti (19 Aralık 2026, 84 soru) — denetimi ana model yaptı, Mustafa tek tek bakmayacak
- `izinde-arac/parti8-2/sorular.json` (8-0159 … 8-0242). Pilotla birlikte 8. sınıfın 112'si tamam. `sorular-8.json`'a EKLENMEDİ (önce Adım 0).
- Dağılım: 8.1.1 10, 8.2.1 10, 8.3.1 12, 8.4.1 12, 8.5.1 18, 8.6.1 22; zorluk 28/40/16; doğru şık 21'er. 38 sorunun `ilk` tarihi 4 Ocak – 1 Şubat 2027; `ilk` desteklenmeden uygulamaya girerse İŞLENMEMİŞ konu sorulur.
- Denetim: kör çözüm 84/84; kod 77, elle 7; `dogrula.py` temiz (kör çözüm 1 satır kırma ve 1 çözüm metni düzeltmesinden önce yapıldı; cevaplar değişmedi).
- Alt ajan kotası: yazım Sonnet 334.883, kör çözüm Sonnet 123.140 + Haiku 63.585; toplam 521.608, soru başına ~6.200 (pilotta ~9.900).
- Yazarların düzeltilen hataları: daire grafiğinde "yüzde açıdan bulunamaz" yanlış bilgisi; hatayla uyuşmayan yanlış şık; renk adlı seri başka renkte çizildi (serilere renk adı verme); "birden fazla olay" sınırı. Uzun sayı listesini tek `$...$` içine yazma, telefonda taşar.

## 4d. Parti günlüğü ve kaldığımız yer (hedef sınıf başına 112; sıra 7, 6, 5, 9, 10, 11, 12; Mezun 9-12'den seçilir; hedef artık §4a)
- **8. sınıf: 112 tamam** (pilot-8, parti8-2). **7. sınıf: 112 tamam** (parti7-1, 7-0162 … 7-0273). **6. sınıf: 112 tamam** (parti6-1, 6-0201 … 6-0312). **5. sınıf: 120 tamam** (parti5-1, 5-0147 … 5-0266). Ek harman: parti6-2 (3), parti7-2 (20), parti8-3 (11). **9. sınıf: 126 tamam** (parti9-1, 9-0146 … 9-0271; 10'u harman). **10. sınıf: 126 tamam** (parti10-1, 10-0155 … 10-0280; 10'u harman). **11. sınıf: 112 tamam** (parti11-1, 11-0134 … 11-0245; 10'u harman). **12. sınıf: 126 tamam** (parti12-1, 12-0144 … 12-0269; 10'u harman). 1. aşamanın yazımı 5-12'de bitti. **Mezun: 112 seçildi** (partiMezun-1, Mezun-0175 … Mezun-0286; yeni soru yok). 1. aşamanın soruları tamam. **SIRADAKİ (Mustafa isteyince): Adım 0 (kod düzeltmesi, §3).**
- **5. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti5-2, 5-0267 … 5-0378; YAYINDA: Mustafa 22 Aralık 02:23 "Gönder"; `yayinla.py 2027-01-04 --yaz` ile yalnız `sorular-5.json` değişti, `[apk]` ve SURUM artışı yok, Play güncellemesi gerekmez). 5.1.3 56 (`ilk` 22 Şubat - 15 Mart 2027, iç haftalara bölündü), 5.1.4 56 (`ilk` 12 Nisan 2027); zorluk 34/56/22; doğru şık 28'er; 49 şekilli. Kör çözüm: Haiku 111/112 anahtarla aynı; 5-0273'te Haiku yanıldı, Sonnet anahtarı doğruladı; 5-0348'in şekline düştüğü not da yersiz çıktı. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 7 soru yeniden yazıldı (5-0273, 5-0292, 5-0297, 5-0298, 5-0310, 5-0335, 5-0346); birkaç soruda kök, hata cümlesi ya da şekil düzeltildi. Kota: yazım Sonnet 110.866 + 117.943, kör çözüm Haiku 101.687 + 79.885 + Sonnet 52.432; toplam 462.813, soru başına ~4.100.
- **5.1.3 iç haftalara bölündü (Mustafa, 22 Aralık 02:22: "Sıran doğru"):** tam sayılı/bileşik 8 Şubat, denk kesir 15 Şubat, ondalık 22 Şubat, yüzde 1 Mart haftası; `ilk` = o hafta + 14 gün: 22 Şubat 11, 1 Mart 11, 8 Mart 14, 15 Mart 20 soru. Betik `parti5-2/ic_hafta.py`; `hazirla.py` yeniden çalıştırılırsa ARDINDAN bu da çalıştırılır. 5.1.3'ten yeni soru yazılırsa aynı sıra kullanılır.
- **5. sınıfta kalan BOŞLUK (seçici koduyla, parti5-2 sayılarak; haftada 28 gerekir):** 15 Şubat 4, 22 Şubat 11, 1 Mart 11, 8 Mart 14, 15 Mart 20; 22 Mart - 11 Nisan 0; 12-25 Nisan tam; 26 Nisan sonrası 0. Soru sayısı yetmediği için kapanmadı: 22 Şubat - 21 Mart için 5.1.3'ten 56 soru daha (4 x 28 - 56), 15 Şubat haftası için 1. dönem konularından 24 soru gerekir; 22 Mart - 11 Nisan için 5.1.4'ün iç sırası da onaylatılmalı. Sonraki konular: 5.5.1, 5.5.2, 5.2.*, 5.6.*.
- **5. sınıf kesir sınırları (tymm ünite 449):** kesirlerle toplama/çıkarma ve ondalıkta basamak adı yok; bileşik, tam sayılı, ondalık, yüzde ve denk kesir var; karşılaştırmada eşit payda, 0 - yarım - 1'e yakınlık ve sayı doğrusu var.
- **Yeni çizimler `izinde-arac/parti5-2/uretim/` içinde** (`grafik.py`, `hazirla.py`, `bicim.md`; parti12-1'dekilerin yerine geçer): `yuzluk` (yüzlük kart), `pay` (eş dilimli daireler), `dogru` içinde `yazi` (uç etiketleri, ör. 2,3 - 2,4). `hazirla.py` bankaya girmiş partiyi artık iki kez saymaz. Yeni partide önce `uretim/`, sonra bu üç dosya `/home/claude/ort`'a kopyalanır.
- **8. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti8-4, 8-0254 … 8-0365; YAYINDA: Mustafa 22 Aralık 02:30 "Gönder"; `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ` çalıştırılıp yalnız `sorular-8.json` kopyalandı, çünkü betik "gönder" bekleyen öbür partileri de ekler; `[apk]` ve SURUM artışı yok). Mustafa 22 Aralık 02:10'da aynı kararları 8. sınıf için de yazdı: 2 Sonnet yazar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur. **Kapsam 8 Şubat - 7 Mart 2027 (28 gün x 4); kapsamı ana model seçti, Mustafa'ya sorulmadı.** 8.7.1 alt kazanımları 14 gün kuralıyla ancak 22 Şubat'ta açıldığı için ilk 56 soru 1. dönem konularından: 8.6.1 32, 8.4.1 7, 8.3.1 5, 8.5.1 5, 8.2.1 4, 8.1.1 3 (14'ü harman; `ilk` 8 Şubat). Kalan 56 soru 8.7.1: 8.2.2.1 ve 8.2.2.2 `ilk` 22 Şubat (42, 6'sı harman), 8.2.2.3 `ilk` 1 Mart (14). Doğru grafiği ve eğim bilerek YOK. Zorluk 33/55/24; doğru şık 28'er; 48 şekilli. Kör çözüm: Haiku 111/112 anahtarla aynı; 8-0286'da yanıldı, 8-0299'un şekline yersiz itiraz yazdı (iki sorunun görüntüsünü karıştırmış görünüyor), Sonnet ikisinde de anahtarı doğruladı. `dogrula.py` 0 HATA, 0 UYARI. Seçici denemesi: 8 Şubat'tan önceki setlerde değişen gün 0, 28 günün hepsinde 4 yeni soru. Ana model okumasında 8-0293'ün şekli anahtarla uyuşmuyordu (5 kare boyalı, cevap 6'ya göreydi), düzeltildi; 1 şık, 1 hata cümlesi, 1 kök ve 2 şekil daha düzeltildi. Kota: yazım Sonnet 132.636 + 107.477, kör çözüm Haiku 89.227 + 82.601 + Sonnet 52.627; toplam 464.568, soru başına ~4.100. **Sonraki 8. sınıf partisi 8 Mart'tan başlar:** 8.2.2.4 (`ilk` 8 Mart), 8.2.2.5 (15 Mart), 8.2.2.6 eğim (5 Nisan), 8.8.1 (12-19 Nisan). `parti8-4/uretim/hazirla.py`: `EN_ERKEN=YYYY-AA-GG` ortam değişkeni partinin en erken gününü sınırlar; harman sorusunda konunun kendi alt kazanım haftası kullanılır.
- **6. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti6-3, 6-0316 … 6-0427; YAYINDA: Mustafa 22 Aralık 02:34 "Gönder"; `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ` ile yalnız `sorular-6.json` değişti, `[apk]` ve SURUM artışı yok; gerçek telefonda doğrulanmadı). Mustafa 22 Aralık 02:09'da aynı kararları 6. sınıf için de yazdı: 2 Sonnet yazar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur. **2. dönem kapsamını ana model seçti (1. aşama bitmişti), Mustafa'ya sorulmadı.** 1. dönem konularını birleştiren 40 harman (`ilk` 8 Şubat 2027), 6.6.1 20 (22 Şubat), 6.6.2 17 ve 6.6.3 17 (1 Mart), 6.6.4 18 (`kazanim` 6.3.3 köşegen 12: 8 Mart; 6.3.4 açı problemleri 6: 15 Mart); zorluk 34/52/26; doğru şık 28'er; 68 şekilli. Kör çözüm: Haiku 111/112 anahtarla aynı; 6-0386'da yanıldı, Sonnet anahtarı doğruladı; 6-0371'de "7 cm hangi parçanın" itirazı haklıydı, 6-0371 ve 6-0372'de ölçü köke alındı, Sonnet yeniden çözdü. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 6-0379, 6-0384, 6-0385 baştan yazıldı (partideki başka soruya benziyordu); 6-0390, 6-0417, 6-0418 kuramsal olasılıktı (7. sınıf konusu), göreli sıklığa çevrildi; 6-0345'te paralellik gereksizdi, düzeltildi; birkaç kök, şık ve şekil daha düzeltildi. Kota: yazım Sonnet 104.812 + 131.134, kör çözüm Haiku 126.341 + 94.591; toplam 456.878 (Sonnet'in 3 soruluk son bakışı hariç, sayısı alınamadı), soru başına ~4.100. **Seçici denemesi:** 8 Şubat'tan önce değişen gün 0, erken soru 0; **boşluk:** 27-28 Şubat'ta 5 soru eksik, 12 Mart'tan sonra taze soru biter (yalnız 15 Mart'ta açılan 6 soru var). Sonraki 6. sınıf partisi 12 Mart - 11 Nisan içindir: 6.6.* ikinci tur ve harman; 6.5.1 ancak 12 Nisan'da açılır (iç haftaları onaylatılırsa daha erken). **Sınırlar (tymm ünite 459):** yöndeş, iç ters, dış ters; üçgende dış açı ve $360^\circ$ var; "karşı durumlu", köşegenin açıortay olması, denklem yok; yamuğun kapsayıcı tanımına giren soru yazılmadı. **`parti6-3/uretim/`:** `grafik.py`'de `paralel` (iki paralel + kesenler) ve `geo` ekleri `aci`, `es`, `ok`, `noktasiz` (yazılan açı çizimden 6 dereceden çok ayrılırsa hata verir); parti12-1 sürümünden türedi, parti5-2'deki `yuzluk`, `pay` bunda YOK.
- **11. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti11-2, 11-0246 … 11-0357; YAYINDA: Mustafa 22 Aralık 03:26 "Gönder"; `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ` çalıştırılıp yalnız `sorular-11.json` kopyalandı, `[apk]` ve SURUM artışı yok; gerçek telefonda doğrulanmadı). Mustafa 22 Aralık 02:36'da aynı kararları 11. sınıf için de yazdı: kota azaltılır; yazımı 2 Sonnet yapar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ajan bitişlerinde ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur; göndermeden önce main yeniden çekilir, bu dosyaya yalnız o sınıfın satırı eklenir, başka satır silinmez. **Kapsamı ana model seçti (1. dönem bitmişti), Mustafa'ya sorulmadı:** 1. dönem konularından 56 (20'si harman; 11.1.1 9, 11.1.2 5, 11.2.1 9, 11.2.2 6, 11.2.3 7, 11.2.4 11, 11.2.5 9; `ilk` 8 Şubat 2027) ve 11.3.1 trigonometrik fonksiyonlar 56 (`ilk` 11 Ocak 2027). Zorluk 32/57/23; doğru şık 23/23/22/22/22; 70 şekilli. Kör çözüm: Haiku 110/112 anahtarla aynı; 11-0248 ve 11-0268'de yanıldı, 11-0249'a yersiz not yazdı; Sonnet üçünde de anahtarı doğruladı. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 11-0276 baştan yazıldı (11-0133'e benziyordu), 2 kök, 3 hata cümlesi, y ekseni yazıları ve 1 şekil düzeltildi, 1 süs şekli çıkarıldı. Kota: yazım Sonnet 156.950 + 122.684, kör çözüm Haiku 114.280 + 111.690 + Sonnet 53.158; toplam 558.762, soru başına ~5.000. **DÜZELTME: trigonometri 2. dönem konusu DEĞİL (Mustafa, 22 Aralık 02:58; 02:59: "Bu konu aralıkta işlendi"; 03:00: konu kasımın ortasında işlenmiş).** **KARAR (Mustafa, 22 Aralık 03:13 ve 03:23): 11. sınıf takviminde trigonometrik fonksiyonlar VE denklemler (11.3.1, 11.3.2) 1. dönemde biter; 2. dönemin ilk konusu üstel fonksiyonlar ve logaritmadır (11.4.*, 8 Şubat'tan başlar).** `haftalar-lise.json` ve `mufredat.json` 11.3.2'yi 1 Mart'ta, 11.4.1'i 15 Mart'ta başlatıyor: bu iki tarih kullanılmaz. Haftalık resmî plan webde açılamadı, çelişkide Mustafa'nın sırası esas. Bu partinin yayını için `mufredat.json` değişikliği GEREKMEZ; sonraki partiden önce 11.3.2 ve 11.4.* haftaları düzeltilir (`veri/`, "gönder" ister). Ana model hafta tablosuna bakıp (28 Aralık - 22 Şubat) 8 Mart vermişti; 56 sorunun hepsi 11 Ocak'a alındı (`mufredat.json`'daki başlangıç 28 Aralık + 14 gün; uygulama konuyu daha önce açmaz). `hazirla.py` yeniden çalışırsa ardından `ic_hafta.py` çalıştırılır. **Seçici denemesi (11 Ocak'tan itibaren):** erken soru 0; 4 Ocak - 10 Mart kesintisiz (normal gün 4, sömestrde 2 yeni), 11 Mart'tan sonra yeni soru yok. Sonraki 11. sınıf partisi 11 Mart - 11 Nisan içindir: 11.3.2, 11.4.1, 11.4.2, 11.4.3 (üstel ve logaritma). **Sınırlar (tymm ünite 281):** sekant-kosekant ve ters trigonometrik fonksiyon yalnız zenginleştirmede; toplam-fark, yarım açı ve indirgeme formülü adı geçmiyor; 11.3.2'de denklemlerde trigonometrik fonksiyonların yalnız birinci kuvveti. **`parti11-2/uretim/`:** parti6-3 sürümünden türedi; `birim` (birim çember, yönlü yay, x = 1 teğeti), `koor`'da `tan(x)` ve `tekrenk`; `hazirla.py` `bolum` alanını taşır; `taze.js` günlük yeni soru sayısını gösterir.
- 7. sınıf (19 Aralık): 7.1.* 37, 7.2.* 45, 7.3.* 18, 7.4.* 12; zorluk 33/57/22; 43 şekilli. Kör çözüm 110/112 aynı: 7-0244'te Haiku yanıldı, 7-0199'un köküne açıklama eklendi. Kota: yazım Sonnet 388.688, kör çözüm Sonnet 144.921 + Haiku 75.825; toplam 609.434, soru başına ~5.400.
- 6. sınıf (19 Aralık): 6.1.* 32, 6.4.* 39, 6.2.* 24, 6.3.* 17; zorluk 33/57/22; 32 şekilli. Kör çözüm 109/112 aynı: ikisinde Haiku yanıldı, 6-0242'nin köküne parça sayıları yazıldı. Kota: yazım Sonnet 352.528, kör çözüm Sonnet 133.893 + Haiku 65.463; toplam 551.884, soru başına ~4.900. Kök-yaprakta silinen yaprak SIRASINA konur (sona değil).
- 5. sınıf + ek harman (19 Aralık, 154 soru): 5. sınıf 5.3.* 60, 5.1.* 30, 5.4.* 30; zorluk 32/63/25; 59 şekilli. Kör çözüm: 153 çözüldü, 153'ü anahtarla aynı; atlanan 5-0243 kodla sağlandı; 5-0167'nin açıları kör çözümden SONRA okunur çizgilere alındı (cevap aynı). Kota: yazım Sonnet 527.972, kör çözüm Sonnet 160.536 + Haiku 74.658; toplam 763.166, soru başına ~5.000.
- **Yeni denetim `benzer.py SINIF KLASOR`:** köklerin benzerliği; 6 soru bankadakine yapıca çok yakın çıktı, yeniden yazıldı. Kör çözümden ÖNCE çalıştır. `hazirla.py` çıktısını `head` ile KESME (kör dosyaları yarım kalır).
- Lise dosyasında `konu` alanı metindir (ortaokulda liste); `hazirla.py` ikisini de okur.
- 9. sınıf (19 Aralık, 126 soru): 9.1.* 50, 9.2.* 46, 9.3.1 14, 9.4.1 14 + harmanlar bu sayıların içinde; zorluk 37/63/26; 56 şekilli. 9.4.2 ikinci dönemde bittiği için yazılmadı. Kör çözüm 126: 124'ü anahtarla aynı; 9-0218'de çizgi eksen yazısının üstünden geçiyordu (düzeltildi), 9-0237 kökü belirsizdi ("bütün gerçek sayılarda tanımlı" eklendi, 9-0235'e de). Kota: yazım Sonnet 560.678, kör çözüm Sonnet 140.302 + Haiku 71.153; toplam 772.133, soru başına ~6.100.
- 10. sınıf (20 Aralık, 126 soru): 10.1.* 44, 10.2.* 19, 10.3.* 33, 10.4.1 16, 10.4.2 14 (harmanlar içinde); zorluk 36/63/27; 56 şekilli. 10.4.3 8 Şubat haftasında bittiği için yazılmadı (2. aşama). Kör çözüm: Haiku 126'nın 125'ini anahtarla aynı çözdü; 10-0161'de yanıldı, Sonnet anahtarı doğruladı. Kota: yazım Sonnet 361.749 (A ajanı 5 saatlik sınırda kesildi, sürdürüldükten sonraki sayı; kesilmeden önceki bölüm bu toplama girmemiş olabilir), kör çözüm Haiku 186.711 + Sonnet 48.115; toplam en az 596.575, soru başına ~4.700. Tek soru için açılan Sonnet ajanı bile 48 bin belirteç harcadı.
- **10. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti10-2, 10-0281 … 10-0392; `veri/`ye GİRMEDİ, Mustafa'nın "gönder"i bekleniyor: `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ`, yalnız `sorular-10.json` kopyalanır, `[apk]` ve SURUM artışı gerekmez). Mustafa 22 Aralık 02:36'da aynı kararları 10. sınıf için de yazdı: kota azaltılır; yazımı 2 Sonnet yapar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ajan bitişlerinde ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur; göndermeden önce main yeniden çekilir, bu dosyaya yalnız o sınıfın satırı eklenir, başka satır silinmez. **Kapsamı ana model seçti (1. dönem bitmişti), Mustafa'ya sorulmadı:** 10.4.1 16, 10.4.2 18 ve 1. dönem harmanı 22 (`ilk` 8 Şubat 2027), 10.4.3 karekök 28 (22 Şubat), 10.4.4 rasyonel 28 (1 Mart). Zorluk 33/57/22; doğru şık 22-23'er; 54 şekilli. Kör çözüm: Haiku 112/112 anahtarla aynı; 4 soruya not yazdı, Sonnet bunlarla 10-0315'te anahtarı doğruladı. Not haklıydı (uzunluk etiketi hangi kenarın belli değildi): 10-0315, 10-0318, 10-0322, 10-0323'te ölçüler köke alındı, 10-0364'ün III. ifadesi netleştirildi; bu son hâller yeniden kör çözülmedi, ana model okudu, cevaplar değişmedi. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 10-0382 ve 10-0367 baştan yazıldı (partideki başka soruya benziyordu), 10-0361'in eksen değerleri görünmüyordu, 10-0378'in karışık grafiği çıkarıldı; birkaç kök, şık, hata cümlesi ve etiket düzeltildi. Kota: yazım Sonnet 142.287 + 110.388, kör çözüm Haiku 94.694 + 107.525 + Sonnet 61.763; toplam 516.657, soru başına ~4.600. **Seçici denemesi:** 4 Ocak'tan önce değişen gün 0, erken soru 0; 8 Şubat - 7 Mart her hafta 28 yeni soru, 8 Mart haftasında 17, sonra biter. SONRAKİ 10. sınıf partisi 12 Mart'tan önce yayında olmalı: 10.4.5 ters fonksiyon (`ilk` 15 Mart), 10.4.6 (5 Nisan), 10.5.1 (26 Nisan). **Sınırlar (tymm ünite 250):** "asimptot" adı ve bileşke geçmiyor (kökte "yaklaştığı ama kesmediği doğru" denir); dönüşüm yalnız $a\cdot f(x\pm r)\pm k$; diskriminant ve kök-katsayı bağıntısı yok; denklemler en çok ikinci derece. **`parti10-2/uretim/`:** `grafik.py` (parti12-1'den türedi) `koor`'a `tekrenk` ekler: rasyonel fonksiyonun iki kolu aynı renkte çizilir. Yazara şunu da söyle: uzunluğu şekle değil köke yaz (|AB|=10 cm), etiket hangi parçanın belli olmuyor.
- 11. sınıf (20 Aralık, 112 soru): 11.1.1 19, 11.1.2 9, 11.2.1 30, 11.2.2 10, 11.2.3 8, 11.2.4 24, 11.2.5 12 (harmanlar içinde); zorluk 32/56/24; 67 şekilli; `ilk` en geç 11 Ocak 2027. 11.3.1 22 Şubat haftasında bittiği için yazılmadı (2. aşama); sömestrde açılan yeni soru bu yüzden yok, sömestr seti tekrar ve harmanla dolar. Kör çözüm: Haiku 112/112 anahtarla aynı; 11-0206'ya yazdığı şekil itirazını ana model şekle bakıp yersiz buldu, Sonnet'e iş düşmedi. `dogrula.py` 0 HATA, 0 UYARI. Kota: yazım Sonnet 182.747 + 186.531, kör çözüm Haiku 104.881 + 104.973; toplam 579.132, soru başına ~5.200.
- 12. sınıf (20 Aralık, 126 soru): 12.1.1 12, 12.1.2 17, 12.1.3 16, 12.2.1 18, 12.3.1 25, 12.3.2 24, 12.4.1 14 (harmanlar içinde); zorluk 37/65/24; 38 şekilli. 12.4.1'in 14 sorusu sömestrde açılır (`ilk` 25 Ocak ve 1 Şubat 2027); bu konuda `kazanim` alanı var ve `ilk` alt kazanımın son haftasından hesaplanır. Kör çözüm: Haiku 126/126 anahtarla aynı, "sorun" yok, Sonnet'e iş düşmedi; ayrıca 86 cevap `parti12-1/hesap.py` ile bağımsız hesaplandı, hepsi aynı; kalan 40'ını (kavram, ifade, küme) ana model okudu. `dogrula.py` 0 HATA, 0 UYARI. Kota: yazım Sonnet 151.185 + 165.231, kör çözüm Haiku 79.995 + 91.262; toplam 487.673, soru başına ~3.900.
- **Mezun (20 Aralık, 112 soru; Mustafa 03:23: "yeni soru yazılmayacak, karma sorular seçilecek dört sınıftan"):** parti9-1, 10-1, 11-1 ve 12-1'den 28'er soru; seçim listesi ve betik `partiMezun-1/sec.py`. Kök, şık, cevap, çözüm ve şekil AYNEN alındı; yalnız `id` (Mezun-…) ve `konu` (M.x.y) değişti, `asil` alanı özgün kimliği tutar. `grup` 1-28: her grupta dört sınıftan birer soru ve en az bir geometri var; Adım 0'da `ilk` = dağıtımın ilk günü + (grup - 1) gün verilirse her gün karma 4 soru çıkar (`ilk` şimdi boş). Zorluk 22/63/27. `dogrula.py` 0 HATA, 0 UYARI. Kota: alt ajan kullanılmadı.
- Mezun'a ALINMAYANLAR: 11.1.* (serpme diyagramı, BSO, $r$ yorumu) ve "referans fonksiyon / nitel özellik" diliyle yazılmış sorular, çünkü Mezun'un YKS konu listemizde karşılıkları yok. Bu yüzden 11. sınıftan gelenlerin hepsi dörtgen, çokgen ve bunların problemleri. Mezun listesindeki problemler, olasılık, polinom, limit-türev-integral, çember ve katı cisimlere bu partilerden soru gelmez (2. dönem ya da program dışı); bunlar şimdilik eski 174 soruyla karşılanır.
- Ana model okumasında 12. sınıfta 15 soru baştan yazıldı (bankadakine ya da partideki başka soruya benzeyenler, cevabı şekilden sayılan 12-0236), 7 soruda hata cümlesiyle uyuşmayan yanlış şık ya da hata notu düzeltildi, 12-0228'in şekli ölçülerle orantısızdı. Yazara şunu da söyle: her yanlış şıkkın sayısını hata cümlesinden yeniden hesapla; aynı tipte iki soru aynı numaraya (ör. $\sin15^\circ\cos15^\circ$) dayanmasın.
- **Çizim yenilikleri `izinde-arac/parti12-1/uretim/` içinde** (`grafik.py`, `hazirla.py`, `bicim.md`): `koor` içinde `egri` (üstel, logaritma, sin/cos), `xyazi`/`yyazi` (π'li eksen yazısı), tek yolda ızgara, `kazanim` desteği. Gönderme izni yalnız `parti*` klasörlerini kapsadığı için `izinde-arac/uretim/` değiştirilmedi; yeni partide önce `uretim/`, sonra bu üç dosya `/home/claude/ort`'a kopyalanır.
- **12. sınıf sınırları (2018 programı, `haftalar-lise.json` metni):** dönüşüm/ters dönüşüm formülleri, toplam sembolünün özellikleri ve doğrunun DOĞRUYA göre simetriği yok. Bankadaki 12-0060 ($y=2x-1$'in $y=x$'e göre yansıması) bu son türden: **KARAR (Mustafa, 20 Aralık 03:21: "Çıkart"):** Adım 0 yapılırken 12-0060 bankadan çıkarılacak. Şimdi çıkarılmadı: `veri/` Adım 0'a kadar değişmiyor.
- Ana model okumasında 11. sınıfta 7 soru baştan yazıldı: 11-0134, 11-0157, 11-0178, 11-0223, 11-0228, 11-0241, 11-0242 (bankadakine ya da partideki başka soruya benzeyen, ya da cevabı kökten belli olan sorular). Yazara şunu da söyle: BSO'yu kullanan her kökte $n_1$-$n_4$ tanımlansın; iki yazar aynı harman örneğini (altıgende ABDE) yazmasın.
- **11. sınıf sınırları (tymm ünite 298 ve 297):** 298'de eğilim doğrusu, regresyon ve en küçük kareler geçmiyor; $r$ formülle hesaplatılmıyor, yorumlanıyor. Bölgelere göre sayım oranı (BSO) var: ortalama doğrularıyla (I+III-II-IV)/n (tanım ve 0,30 / 0,70 eşikleri ders kitabı özetlerinden, kitabın kendisinden doğrulanmadı). 297'de yamukta orta taban, kirişler dörtgeni ve orta noktalar dörtgeni geçmiyor; yalnız dışbükey dörtgenler inceleniyor.
- **BANKA BULGUSU (11. sınıf):** eski 130 sorunun 22'si eğilim doğrusuna dayanıyor: 11-0003 … 11-0007, 11-0010, 11-0012, 11-0014, 11-0062, 11-0065 … 11-0071, 11-0075, 11-0079, 11-0080, 11-0082, 11-0086, 11-0089. 2'si yamukta orta taban: 11-0019, 11-0103. **KARAR (Mustafa, 20 Aralık 02:40: "Çıkart"):** Adım 0 yapılırken bu 24 soru bankadan çıkarılacak. Şimdi çıkarılmadı: `veri/` Adım 0'a kadar değişmiyor.
- Ana model okumasında 10. sınıfta düzeltilenler: imkânsız üçgen alanı (iki kenarın çarpımının yarısından büyük alan), paralel olmayan "paralel" şekil, yanlış yerde köşegen kesişimi, cevabı gösteren 6 şekil, bankadakine ya da partideki başka soruya benzeyen sorular. Yazara şunu da söyle: şekil cevabı göstermesin, verilen alan mümkün olsun.
- **10. sınıf sınırları (tymm ünite 260, 271, 244, 250):** 10.3.3'te büyük kuvvetin kalanı, faktöriyel ve 7 ile bölünebilme sayfada geçmiyor; bankadaki 10-0055, 10-0057, 10-0060, 10-0130 bu türden. 10.1.3-10.1.4'te Heron, abc/4R ve sinüs teoreminde 2R geçmiyor; 10-0022, 10-0105, 10-0108 bu türden. **KARAR (Mustafa, 20 Aralık 02:03: "Çıkart"):** Adım 0 yapılırken şu 7 soru bankadan çıkarılacak: 10-0022, 10-0055, 10-0057, 10-0060, 10-0105, 10-0108, 10-0130. Şimdi çıkarılmadı: `veri/` Adım 0'a kadar değişmiyor.
- `grafik.py`'ye `parabol`, `acik` (boş nokta) ve `dik` (dik açı işareti) eklendi. `hazirla.py` kör dosyalarını artık iki eşit Haiku dosyası (`haiku1.md`, `haiku2.md`) yapar.
- `grafik.py`'ye `koor` (koordinat düzlemi) ve `aralik` (sayı doğrusunda aralık) eklendi.
- **BANKA HATASI (9.1.4):** resmî içerik tam kare ve iki kare farkı özdeşlikleri + işlem özellikleri + çarpanlara ayırma (tymm.meb.gov.tr, ünite 21). Bankadaki 18 eski 9.1.4 sorusunun çoğu "a*b = ..." ikili işlem tanımı; programda YOK. Sonsuz iç içe kök sorusu da (9.1.1) program dışı. **KARAR (Mustafa, 19 Aralık 22:10: "Çıkart"):** Adım 0 yapılırken şu 14 soru bankadan çıkarılacak: 9-0007, 9-0025 … 9-0029, 9-0096 … 9-0103. Yerlerine parti9-1'deki 9.1.4 soruları geçer. Şimdi çıkarılmadı: `veri/` Adım 0'a kadar değişmiyor. (Sonsuz iç içe kök sorusu sorulmadı, ayrıca sorulacak.) Diğer lise sınıflarında da yazmadan önce tymm ünite sayfasından sınırlar okunsun (9. sınıf: ünite 21, 23, 83).
- Ortak betikler `izinde-arac/uretim/` (yollar `/home/claude/ort`, `/home/claude/partiN`). Yeni şekiller: eş küp, plan, görünüm, prizma, açınım, nokta grafiği, kareli zemin, pergel çizimi. Yeni sınıf: `liste.py` (örnek `parti6-1/tip/liste.py`) + `tipkur.py SINIF liste.py` tip dosyalarını ZATEN VAR listesiyle kurar. Sıra: `kontrol.py` → ana model okur, düzeltir → `hazirla.py SINIF` → kör çözüm → yeniden `hazirla.py SINIF` (karşılaştırır).
- 5-7 ve 9-11'de `ilk` = konunun SON haftası + 14 gün (iç sıra bilinmediği için). Yazara o tarihe dek işlenmemiş konuları SINIR satırında söyle (7'de denklemler nisanda; üç soru bu yüzden yeniden yazıldı).
- **7. sınıf, 2. DÖNEM 1. PARTİSİ (22 Aralık, 112 soru; parti7-3, 7-0294 … 7-0405): YAYINDA (Mustafa 22 Aralık 02:34 "Gönder").** 29 Aralık - 3 Ocak arasında 7. sınıfa yeni soru düşmüyor; Mustafa aynı mesajda "Oynama kalsın öyle" dedi, 4 Ocak başlangıcı değiştirilmez. Mustafa 02:09'da kota kararlarını yineledi: 2 Sonnet yazar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur; göndermeden önce main yeniden çekilir, bu dosyaya yalnız o sınıfın satırı eklenir, başka satır silinmez. Dağılım: 7.3.2 8, 7.4.1 14, 7.4.2 12, 7.5.1 20, 7.5.2 10, 7.6.1 14, 7.6.2 8, harman 26 (1. dönem tekrarı); zorluk 32/57/23; doğru şık 28'er; 76 şekilli. `ilk` en erken 8 Şubat (60 soru), 22 Şubat 20, 1 Mart 10, 8 Mart 22: sömestr seti değişmez. Seçici benzetiminde yeni soru yaklaşık 14 Mart'a kadar yetiyor; SONRAKİ 7. sınıf partisi 7.6.3 (29 Mart'ta açılır) ve 7.9.* ile başlar, 15 Mart'tan önce yayında olmalı. Yayın: `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ` çalıştırıldı, yalnız `sorular-7.json` kopyalandı; eski 293 soru ve 7 Şubat'a kadarki setler değişmedi, `[apk]` yok. Kör çözüm: Haiku 112/112 anahtarla aynı, "sorun" yok, Sonnet'e iş düşmedi. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 6 soru baştan yazıldı (bankadakine ya da partideki başka soruya benzeyenler: 7-0299, 7-0311, 7-0322, 7-0372, 7-0377, 7-0380), birkaç kök, çözüm ve yanlış şık düzeltildi. Kota: yazım Sonnet 129.384 + 125.078, kör çözüm Haiku 115.859 + 88.922; toplam 459.243, soru başına ~4.100. Araç: `parti7-3/uretim/hazirla.py` 3. değer olarak en erken `ilk` gününü alır; `taze.js` haftalık yeni soru yeterliğini gösterir; iki yazar aynı klasörde aynı adlı betik kullanıp birbirini ezdi, her yazara ayrı çalışma klasörü ver.
- **9. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti9-2, 9-0272 … 9-0383; YAYINDA: Mustafa 22 Aralık 03:00 "Gönder"; `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ` ile yalnız `sorular-9.json` değişti, `[apk]` ve SURUM artışı yok; gerçek telefonda doğrulanmadı). Mustafa 22 Aralık 02:35'te aynı kararları 9. sınıf için de yazdı: 2 Sonnet yazar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur; göndermeden önce main yeniden çekilir, bu dosyaya yalnız o sınıfın satırı eklenir, başka satır silinmez. **Kapsamı ana model seçti (1. dönem bitmişti), Mustafa'ya sorulmadı:** 1. dönem tekrarı 48 (26 harman, 9.4.1 10, 9.2.2 4, 9.2.3 4, 9.3.1 4; `ilk` 8 Şubat 2027), 9.4.2 30 (22 Şubat), 9.4.3 16 (1 Mart), 9.4.4 18 (8 Mart); zorluk 35/55/22; doğru şık 22-23'er; 74 şekilli. Kör çözüm: Haiku 111/112 anahtarla aynı; 9-0295'te yanıldı, Sonnet anahtarı doğruladı; 9-0281'in 15 cm etiketi belirsizdi, ölçü köke alındı, Sonnet yeniden çözdü. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 9-0307 baştan yazıldı (9-0304'e benziyordu), 9-0306'nın sayıları değişti (D ile B üst üste biniyordu), birkaç kök, şık ve şekil etiketi düzeltildi. Kota: yazım Sonnet 132.429 + 134.773, kör çözüm Haiku 146.927 + 98.362 + Sonnet 58.946; toplam 571.437, soru başına ~5.100. **Seçici denemesi:** 8 Şubat - 7 Mart'ta her hafta 28 yeni soru, 8 Mart haftasında 19; sonra biter. SONRAKİ 9. sınıf partisi 12 Mart'tan önce yayında olmalı: 9.4.4 ikinci tur, 9.4.5 (`ilk` 15 Mart), 9.5.1 (12 Nisan; iç haftaları onaylatılırsa daha erken), harman. **Sınırlar (tymm ünite 83):** KKK, KAK, AKA eşliği; AA, KAK, KKK benzerliği; Tales, Öklid, Pisagor (dar/geniş açı sonucu dahil) var; alan oranı, açıortay, kenarortay ve ağırlık merkezi sayfada geçmiyor, yazılmadı; homoteti yalnız zenginleştirmede. Araç: `parti9-2/uretim/tipkur.py` (`liste.py` içinde `SEC` = örnek soru kimlikleri, "harman" anahtarı), `taze.js` (9. sınıf); çizim ve `hazirla.py` parti6-3 ve parti7-3'teki sürümlerdir.
- **12. sınıf, 2. dönem 1. parti: 112 tamam** (22 Aralık, parti12-2, 12-0270 … 12-0381; YAYINDA: Mustafa 22 Aralık 03:12 "Gönder"; `yayinla.py 2027-01-04 --yaz --cikti GEÇİCİ` ile yalnız `sorular-12.json` değişti, `[apk]` ve SURUM artışı yok; gerçek telefonda doğrulanmadı). Mustafa 22 Aralık 02:47'de 9. sınıfı öbür sohbete bırakıp 12'yi bu sohbete verdi; aynı gece 02:35'te yazdığı kararlar geçerli: 2 Sonnet yazar; kör çözümün tamamı önce Haiku, Sonnet yalnız uyuşmayanlar; ara rapor yok, sorular ve şekiller tek seferde okunur; Mezun'a ayrı soru yok, 9-12'den seçilir; parti bitince durulur; göndermeden önce main yeniden çekilir, bu dosyaya yalnız kendi sınıfının satırı eklenir, başka satır silinmez. **Kapsamı ana model seçti, Mustafa'ya sorulmadı:** 1. dönem harmanı 40 (`ilk` 8 Şubat 2027), 12.5.1 limit 28 (22 Şubat), 12.5.1.3 süreklilik 14 (1 Mart), 12.5.2.1 türeve giriş 30 (8 Mart). Zorluk 35/54/23; doğru şık 23/23/22/22/22; 51 şekilli. **Sınırlar:** sonucu sonsuz olan limit, eşlenik, $\dfrac{\sin x}{x}$ yok; türevde yalnız $c$ ve $ax^n$ kuralı ile limit tanımı var (toplam, çarpım, bölüm 15 Mart'ta, zincir kuralı 29 Mart'ta açılır). Kör çözüm: Haiku 112'nin 99'unu anahtarla aynı çözdü; 13 uyuşmazlığın hepsi şekilli soruydu (şekilleri birbirine karıştırdı), bir soruya da şüphe yazdı; Sonnet 14'ünü de anahtarla aynı çözdü. Sonraki partide Haiku'ya her şekli kendi sorusunu çözerken tek tek açması söylensin. `dogrula.py` 0 HATA, 0 UYARI. Ana model okumasında 3 soru baştan yazıldı (12-0313, 12-0322, 12-0374; bankadakiyle aynıydı), 12-0301'de tanımsız nokta kaldırıldı, birkaç hata cümlesi ve şık düzeltildi. **Seçici denemesi (`parti12-2/uretim/erken.js`):** 8 Şubat'tan önce değişen gün 0, erken soru 0, 8 Şubat - 15 Mart'ın her gününde 4 yeni soru. **Sonraki 12. sınıf partisi 16 Mart'tan başlar:** 12.5.2.2 ve 12.5.2.3 (`ilk` 15 Mart), 12.5.2.4 (29 Mart), 12.5.3.1 ve 12.5.3.2 (5 Nisan). Kota: yazım Sonnet 152.309 + 133.309, kör çözüm Haiku 104.305 + 94.174 + Sonnet 67.233; toplam 551.330, soru başına ~4.900.

## 5. Kim ne yapar
| Aşama | Kim |
|---|---|
| Konu başına soru tipi listesi (kazanım, tipik öğrenci hataları, 2 örnek soru) | Ana model |
| Yazım | 2 Sonnet ajanı (parti başına) |
| Kör çözüm: cevap ve açıklama GÖSTERİLMEDEN çözme | Hepsi önce Haiku; yalnız uyuşmayanlar Sonnet (yazandan ayrı ajan) |
| Hesap sağlaması (Python), biçim, tekrar | Kod: `dogrula.py` ve geçici betikler |
| Sonnet'in de anahtarla uyuşmadığı sorular | Ana model düzeltir ya da atar |

Kota: alt ajana yalnız ilgili konunun tip listesini ve biçim kurallarını ver, bütün depoyu okutma. Ajan sonucu dosyaya yazsın, sohbete dökmesin. Aynı anda az sayıda ajan; bir partide 1 konu ya da 20-30 soru.

## 6. Kalite ve biçim
- Özgün; kitaplardan, denemelerden, çıkmış sınavlardan kopya ya da sayısı değiştirilmiş soru yok. MEB kazanımının dışına çıkma, henüz işlenmemiş konuyu gerektirme.
- Her yanlış şık gerçek bir öğrenci hatasından gelsin. Yalnız sayısı değişmiş aynı soru yazma.
- Zorluk payı yaklaşık %30 kolay, %50 orta, %20 zor. Zor = çok adımlı düşünme, uzun işlem değil.
- Doğru Türkçe, kısa ve tek anlamlı kök. Olumsuz kök BÜYÜK harfle (DEĞİLDİR, YANLIŞTIR).
- Alanlar: `id` ("8-0126" gibi, dosyadaki son numaradan devam), `konu`, `zorluk` 1-3, `s` (en çok 400 karakter), `o` (5-8. sınıf 4 şık, diğerleri 5; şık en çok 120), `c` (0'dan başlar), `a` (açıklama, en çok 400), isteğe bağlı `sekil` (SVG, en çok 6000 karakter, izinli etiket ve renkler `dogrula.py` başında), `kaynak`: "ozgun". Formül `$...$` içinde (KaTeX).
- Doğru şıklar dengeli dağılsın. Var olan kimlikler SİLİNMEZ, yeniden numaralanmaz, anlamı değiştirilmez (öğrenci kayıtları bunlara bağlı).
- Gönderimden önce: `python3 izinde-arac/dogrula.py` (0 HATA), `python3 izinde-arac/test_secim.py`, şekilli soruları görüntüye çevirip bak.
- `dogrula.py` matematiğin doğruluğunu denetlemez.

Güncellemesiz dağıtım: ana dala giden dosya sitede yayınlanır; Play uygulaması Yolculuk açılınca arkada indirir (`js/18-izinde.js` `uzakTazele`), sonraki açılışta kullanır. İlk partide gerçek telefonda doğrula. Commit iletisine `[apk]` yalnız kod değişince yazılır.

## 7. Henüz hiç sorusu olmayan 84 konu (açılış sırasıyla)
Az sorulu: 6.2.3, 6.2.4, 6.2.5 (4'er), 9.4.4 (1).

| Açılış | Konu | Ad |
|---|---|---|
| 2027-01-04 | 10.4.1 | Fonksiyon olma şartları ve nitel özellikler |
| 2027-01-11 | 10.4.2 | Karesel fonksiyonlar |
| 2027-01-11 | 11.3.1 | Trigonometrik fonksiyonlar ve nitel özellikleri |
| 2027-01-11 | 7.3.2 | Başkalarının istatistiksel sonuç ve yorumlarını tartışma |
| 2027-01-11 | 8.6.1 | Cebirsel ifadeler, özdeşlikler, çarpanlara ayırma |
| 2027-01-11 | 9.4.1 | Geometrik dönüşümler |
| 2027-01-25 | 10.4.3 | Karekök fonksiyonlar |
| 2027-01-25 | 7.4.1 | Yansıma dönüşümü altındaki görüntüler |
| 2027-01-25 | 9.4.2 | Üçgenlerde eşlik ve benzerlik koşulları |
| 2027-02-01 | 7.4.2 | Orta dikme ve açıortay inşası |
| 2027-02-01 | 8.7.1 | Doğrusal denklemler (koordinat düzlemi, grafik, eğim) |
| 2027-02-22 | 10.4.4 | Rasyonel fonksiyonlar |
| 2027-02-22 | 12.5.1 | Limit ve süreklilik |
| 2027-02-22 | 5.1.3 | Kesirlerin farklı gösterimleri (model, sayı doğrusu) |
| 2027-02-22 | 6.6.1 | Paralel doğrular ve kesen: yöndeş, iç ters, dış ters açılar |
| 2027-02-22 | 7.5.1 | Üçgende yardımcı elemanlar (kenarortay, açıortay, yükseklik) |
| 2027-02-22 | 7.5.2 | Orta dikme inşasını kenarortay inşasına uyarlama |
| 2027-03-01 | 12.5.2 | Anlık değişim oranı ve türev |
| 2027-03-01 | 6.6.2 | Üçgenin açıları |
| 2027-03-01 | 6.6.3 | Yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, kare |
| 2027-03-01 | 7.6.1 | Oran ilişkileri |
| 2027-03-01 | 9.4.3 | Bir üçgenden benzer üçgenler oluşturma |
| 2027-03-08 | 10.4.5 | Ters fonksiyonlar |
| 2027-03-08 | 6.6.4 | Dörtgenlerin kenar, açı ve köşegen özellikleri |
| 2027-03-08 | 7.6.2 | Orantılı durumları yorumlama |
| 2027-03-08 | 9.4.5 | Eşlik ve benzerlik problemleri |
| 2027-03-15 | 11.3.2 | Trigonometrik denklemler |
| 2027-03-15 | 5.1.4 | Kesirleri karşılaştırma ve sıralama |
| 2027-03-15 | 7.6.3 | Doğru orantı problemleri |
| 2027-03-15 | 9.5.1 | Algoritma temelli problem çözme |
| 2027-03-29 | 10.4.6 | Fonksiyonlarla denklem ve eşitsizlik problemleri |
| 2027-03-29 | 11.4.1 | Üstel fonksiyonlar |
| 2027-03-29 | 12.5.3 | Türevin uygulamaları |
| 2027-03-29 | 6.5.1 | Bilinmeyen nicelikler ve değişken kavramı |
| 2027-03-29 | 7.9.1 | Bir olayın ve tümleyeninin olasılığı |
| 2027-03-29 | 7.9.2 | Eşit olasılıklı olaylar |
| 2027-04-05 | 7.9.3 | Ayrık ve ayrık olmayan olaylar |
| 2027-04-05 | 8.8.1 | Birinci dereceden bir bilinmeyenli eşitsizlikler |
| 2027-04-12 | 10.5.1 | Sayma stratejileriyle problem çözme |
| 2027-04-12 | 11.4.2 | Üstel fonksiyonların tersi ve logaritma |
| 2027-04-12 | 7.7.1 | Cebirsel ifadelerle toplama, çıkarma ve rasyonel sayıyla çarpma |
| 2027-04-19 | 11.4.3 | Logaritmik fonksiyonlar |
| 2027-04-19 | 12.6.1 | Belirsiz integral |
| 2027-04-19 | 5.5.1 | Kategorik veri, tablo ve sütun grafiği |
| 2027-04-19 | 6.5.2 | Örüntüler |
| 2027-04-19 | 8.9.1 | Üçgenler (üçgen eşitsizliği, Pisagor bağıntısı) |
| 2027-04-19 | 9.5.2 | Mantık bağlaçları ve niceleyiciler |
| 2027-04-26 | 7.7.2 | Birinci dereceden bir bilinmeyenli denklem ve eşitsizlik problemleri |
| 2027-04-26 | 9.6.1 | Tek nicel değişkenli veri dağılımları ve veriye dayalı karar |
| 2027-05-03 | 10.5.2 | Cebirsel ve fonksiyonel işlemleri algoritmik dille yapılandırma |
| 2027-05-03 | 6.5.3 | Cebirsel ifadeler: terim, katsayı, sabit terim |
| 2027-05-03 | 6.5.4 | Cebirsel ifadeler ve algoritma |
| 2027-05-10 | 10.6.1 | İki nokta arası uzaklık ve doğru parçasını bölen nokta |
| 2027-05-10 | 11.4.4 | Üstel/logaritmik denklem ve eşitsizlik problemleri |
| 2027-05-10 | 12.6.2 | Belirli integral ve uygulamaları |
| 2027-05-17 | 11.5.1 | Bileşke fonksiyonlar |
| 2027-05-17 | 5.2.1 | Eşitliğin korunumu; değişme, birleşme, dağılma |
| 2027-05-17 | 5.5.2 | Veriye dayalı sonuçları değerlendirme |
| 2027-05-17 | 6.7.1 | Uzunluk ve alan ölçme birimleri arasındaki ilişkiler |
| 2027-05-17 | 7.7.3 | Sayılar ve özellikleri: ispat ve muhakeme |
| 2027-05-17 | 8.10.1 | Eşlik ve benzerlik |
| 2027-05-24 | 10.6.2 | Dik koordinat sisteminde doğru ve doğru problemleri |
| 2027-05-24 | 6.7.2 | Paralelkenarın ve üçgenin alanı |
| 2027-05-31 | 5.2.2 | İşlem önceliği |
| 2027-05-31 | 5.2.3 | Sayı ve şekil örüntüleri |
| 2027-05-31 | 7.7.4 | Algoritma ile aritmetik/cebirsel süreçler |
| 2027-05-31 | 8.11.1 | Dönüşüm geometrisi (öteleme, yansıma, dönme) |
| 2027-06-07 | 10.7.1 | Koşullu olasılık |
| 2027-06-07 | 12.7.1 | Çemberin analitik incelenmesi |
| 2027-06-07 | 7.8.1 | Dairenin alan bağıntısı |
| 2027-06-07 | 7.8.2 | Daire ve daire diliminin alanı |
| 2027-06-07 | 9.6.2 | Başkalarının veri yorumlarını tartışma |
| 2027-06-07 | 9.7.1 | Gözleme dayalı olasılık tahmini |
| 2027-06-14 | 11.5.2 | Fonksiyonlarda dört işlem |
| 2027-06-14 | 5.2.4 | Aritmetik işlemlerde algoritmalar |
| 2027-06-14 | 6.7.3 | Çember ve çember uzunluğu (çap ilişkisi) |
| 2027-06-14 | 8.12.1 | Geometrik cisimler (prizma, silindir, koni, piramit) |
| 2027-06-14 | 9.7.2 | Teorik olasılık ve tümevarımsal akıl yürütme |
| 2027-06-21 | 10.7.2 | Bayes teoremi |
| 2027-06-21 | 5.6.1 | Olasılık spektrumu: imkânsız, kesin, eşit olasılıklı |
| 2027-06-21 | 7.8.3 | Eşkenar dörtgen ve yamuğun alanı |
| 2027-06-28 | 5.6.2 | Az ya da çok olasılıklı olaylar |
| 2027-06-28 | 6.7.4 | Merkez açı, yay uzunluğu |
| 2027-06-28 | 7.8.4 | Daire, daire dilimi, eşkenar dörtgen, yamuk alan problemleri |

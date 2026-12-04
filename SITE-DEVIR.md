# MustaFaktoriyel sitesi: yeni tema devir notu (son güncelleme 4 Aralık 2026; §12 bitti, sıradaki iş §13)

Yeni bir Claude oturumu bu işe buradan devam eder. Uygulama (MF Odak) tarafı için `PLAY-DEVIR.md`'ye bak; çalışma kuralları (§2) burada da geçerli.
Mustafa her şeyi **tabletten/telefondan** yapıyor: yanıtlar kısa, Türkçe, mobil ekrana göre. **"Dur" derse hemen dur.** Depo herkese açık: şifre, anahtar, kişisel bilgi bu dosyaya yazılmaz.

## 1. Hedef
Blogger'daki sitenin (www.mustafaktoriyel.com, eski adres mustafaktoriyel.blogspot.com) Contempo temasını bırakıp **kendi temamızı** yazmak.
Mustafa'nın isteği: **MF Odak uygulamasıyla aynı tasarım dili, profesyonel görünüm.**

## 2. Durum
- ✅ Taslak tasarım onaylandı ("güzel görünüyor"): https://claude.ai/artifact/HnCg48UJJ8C9wKPSHZfVja
  (Design tuvali; iki çizim: `Main.dc.html` masaüstü ana sayfa, `Telefon.dc.html` telefon. Yalnız Mustafa görebiliyor.)
- ✅ Gizlilik politikası Blogger sayfası v341 metniyle güncellendi (Mustafa yapıştırdı, 2 Aralık gece).
- ✅ Yeni MF teması asıl sitede yayında (3 Aralık; deneme blogu "MF Deneme" de var). Son tema dosyası: Mustafa'nın gönderdiği `theme-7343143244444272498_3.xml` = bizim `tema-pdf.xml` (PDF betiği + menüde "PDF'ler"). Tema dosyası depoda YOK; değişiklik gerekirse Mustafa'dan güncel yedeği iste, üstüne değiştir, geri yüklesin.
- Mustafa'ya sorulacak, henüz cevaplanmadı: mevcut sitedeki hangi parçalar mutlaka kalsın (aşağıdaki §4 listesi) ve **deneme blogu** açabilir mi.

## 3. Taslağın tasarım kararları
- Renkler (uygulamadan): lacivert zemin/başlık/alt bilgi `#141B3F`, ana mavi `#1E3BD6` (koyu `#16207A`, `#14269A`, açık `#2346F5`, `#4A64F0`), vurgu turuncu `#FF8A1F` (yazı üstünde koyu turuncu `#C45E07`/`#A84F05`, açık zemin `#FFF3E6`), yeşil `#1FA463`/`#168A52` (zemin `#E8F7EF`), sayfa zemini `#ECEFF7`, kart `#FAFBFF`, kenarlık `#DCE2FF`, mavi açık zeminler `#EEF1FD`/`#E2E8FF`/`#DCE3FA`, metin `#1B2147`, ikincil metin `#4A5280`/`#5A6185`, lacivert üstü metin `#D6DCF2`/`#AEB6D3`.
- Yazı tipi Roboto (400/500/700/900). Başlıklar 900 kalınlık. Kart köşesi 16–20 px, düğmeler hap (999px). Emoji yok, çizgi SVG ikon.
- Logo: mavi geçişli yuvarlak kare içinde beyaz "M" + turuncu "!".
- Ana sayfa sırası: lacivert üst çubuk (logo, menü: YKS turuncu hap, Deneme, 9–12. Sınıf; ara, gece modu, dil TR) → lacivertten maviye geçişli giriş alanı (başlık "Matematiği adım adım, planlı çalış." — öneri, Mustafa değiştirebilir; "Konulara başla" turuncu + "MF Odak'ı indir" düğmeleri; sağda YKS geri sayım kartı) → 4 kart (MF Odak uygulaması mavi dolu, Puan hesaplama, Konu takibin, Denemeler) → "Sınıfına göre konular" 9/10/11/12 kutuları → "Son eklenenler" yazı kartları → yazar kutusu (foto, Mustafa Gökdemir, kısa tanıtım, WhatsApp'tan yaz) → lacivert alt bilgi (Gizlilik politikası, Veri silme, İletişim, Instagram).
- Telefonda: hamburger menü + kaydırmalı hap menü, kartlar 2 sütun, yazılar yatay liste.
- Taslakta köşeli parantezli yerler gerçek içerikle dolacak ([YAZI BAŞLIĞI], [FOTO], [Kısa tanıtım], [KONU SAYISI]).

## 4. Mevcut tema (Mustafa'nın 2 Aralık yedeği)
- Yedek dosyası depoda YOK (bilerek). Gerekirse Mustafa'dan iste: Blogger → Tema → Özelleştir yanındaki ▾ → Yedekle → İndir, sohbete ek olarak gönderir.
- Temel: Blogger **Contempo** (indie.xml 1.3.3), renk/arka plan/genişlik ayarları dışında koduna dokunulmamış.
- Widget'lar: BlogSearch1, Header1, PageList1/2, AdSense1/2, FeaturedPost1, Blog1, PopularPosts1, Attribution1, **HTML1**, Profile1, BlogArchive1, Label1, ReportAbuse1.
- **Bütün özel kod tek gadget'ta:** `HTML1` (Sidebar Top, ~720 satır CSS+HTML+JS). İçindekiler — yeni temada korunacak/taşınacak adaylar:
  - üst menü `#mf-menu` (YKS, Deneme = `/search/label/Deneme`, `9. Sınıf`…`12. Sınıf` etiket sayfaları)
  - ana sayfa girişi `#mf-giris`: YKS geri sayım (hedef `2027-06-19T10:15:00+03:00`), kartlar (uygulama, hesap, çalış, deneme)
  - gece modu (`localStorage` anahtarı `mf-tema`, `html.mf-gece` sınıfı), dil düğmesi (Google Çeviri; `translate.goog` düzeltmesi)
  - WhatsApp butonu, çerez bildirimi (`mf-cerez`)
  - konu takip listesi (`.yks-dizin` içindeki konulara tik; `localStorage` `mf-takip`, ilerleme çubuğu, Sıfırla) — ziyaretçinin verisi, anahtar adı DEĞİŞMEMELİ
  - yazı sayfasında Atatürk sözü, logo, profil kartı `#mf-yk`, imza `#mf-imza`
  - schema.org JSON-LD (Person, Organization, WebSite) — SEO için aynen taşı
  - Contempo'ya özgü kaydırma/parlama düzeltmeleri — yeni temada gereksiz
- AdSense ve Google Analytics `b:include`'ları korunmalı.

## 5. Uygulama planı (Blogger'a geçiş)
1. Mustafa ikinci bir **deneme blogu** açar (Blogger'da ücretsiz). Yeni tema önce orada denenir.
2. Tema XML'i yazılır: zorunlular — `b:skin`, en az bir `b:section`, `Blog1` widget; sayfa adresleri ve yazılar temadan bağımsız (değişmez). `/p/gizlilik-politikasi.html` adresi Play'e kayıtlı, bozulmamalı.
3. Mustafa deneme bloguna **Tema → ▾ → Geri yükle** ile yükler (tablette kopyala-yapıştırdan kolay), ekran görüntüsüyle kontrol.
4. Beğenince asıl siteye geri yükleme. Eski yedek her zaman dönüş yolu.
- Bu oturumun ağından `www.mustafaktoriyel.com` erişimi kapalı (proxy 403). Yayındaki sayfaları okumak gerekirse ortama host eklemeyi öner (Mustafa onaylar).
- `site-veri` deposunda yalnız `tercih-veri-2026.json` var (ÖSYM 2026 taban puanları, tercih robotu verisi); site kodu orada değil.

## 6. Görev paylaşımı (Mustafa'nın isteği: kota verimli kullanılsın)
- **Opus (ana oturum):** plan, tasarım/ton kararları, Mustafa'yla konuşma, son inceleme. Kod yazımını kendisi yapmaz; alt ajanlara verir, sonucu kontrol eder.
- **Sonnet (alt ajan, `model: "sonnet"`):** tema XML'ini taslaktan yazmak, HTML1 gadget'ındaki JS/CSS'i yeni temaya taşımak, mekanik dönüşümler, ekran görüntüsüyle görsel denetim.
- **Haiku (alt ajan, `model: "haiku"`):** dökümler ve envanterler — tema yedeğinden widget/ID/localStorage anahtarı listesi çıkarmak, bağlantı listesi, renk/sınıf taraması, basit karşılaştırmalar.
- Alt ajana her seferinde bu dosyanın ilgili bölümünü ve net bir çıktı tarifi ver; sonuç Mustafa'ya gitmeden Opus kontrol eder.

## 7. PDF modülü (3 Aralık; yayında)
**Depo ve adres:** `mustafaktoriyel-11/pdf` (herkese açık, varsayılan dal `claude/site-devir-pdf-module-l4q1p8`; GitHub Pages `main`'den yayınlar → ikisine de push: `git push origin <dal> <dal>:main`). Adres `pdf.mustafaktoriyel.com` (Cloudflare CNAME `pdf` → `mustafaktoriyel-11.github.io`, DNS only, HTTPS açık).

**Kural:** depoya yalnız Mustafa'nın kendi hazırladığı PDF'ler girer. (Başkasına ait bir PDF yanlışlıkla girdi; kaldırıldı ve git geçmişi Mustafa onayıyla temizlendi.)

**Yapı:**
- `liste.json`: katalog, sıra müfredat sırası. Alanlar: `id, baslik, tur (Konu özeti|Test|Yazılı testi), sinav (TYT|AYT|Yazılı), sinif (yalnız yazılı), ders, unite, bolumler[], soru, sure_dk, sayfa, boyut_kb, dosya, kapak, ilgili (özet↔test), drive[] (eski Drive kimliği), yazi (blog yazısı yolu), takma[] (eski id), eklenme, guncelleme`.
- `dosya/{tyt,ayt,9,10,11}/<id>.pdf`, `kapak/<id>.webp`.
- `index.html` + `js/katalog.js`: katalog (TYT/AYT/Yazılıya hazırlık filtreleri, arama; `?s=TYT`, `?q=...`).
- `g/?d=<id>`: pdf.js 3.49 görüntüleyici (`&gom=1` gömme, `&gece=1`), "Testine geç / Konu özetine geç". robots.txt ile taranmaya kapalı.
- `k/<id>/`: her PDF'in arama motoru tanıtım sayfası (schema.org LearningResource), `sitemap.xml`, `robots.txt` → `araclar/sayfalar.py` üretir.
- `gom.js`: Blogger temasında yüklü. `<div class="mf-pdf" data-pdf="ID"></div>` → kart (Göz at = iframe, İndir = fetch+blob ile doğrudan indirme). Ayrıca yazılardaki eski Drive "TIKLA" bağlantılarını `drive` kimliğinden tanıyıp otomatik karta çevirir (99/99 eşleşti, blog yedeğiyle test edildi). Yazıların kendisi değişmedi.
- **PDF ekleme/güncelleme:** Mustafa PDF'leri GitHub'da depo köküne yükler (Add file → Upload files) → `python3 araclar/ekle.py` (ilk sayfadaki başlıktan sınav/ders/konu okur; dosya adında `Test` varsa test; aynı konu gelirse üzerine yazar, adres değişmez, drive/yazi/takma korunur; sonunda sayfalar.py'yi çalıştırır) → commit → iki dala push.
- Durum: 99 PDF (TYT 46, AYT 45, yazılıya hazırlık 8: 9, 10, 11 Matematik, 11 Temel Matematik; hepsi 1. dönem 1. yazılı). Search Console: `mustafaktoriyel.com` alan adı mülkü (pdf. dahil), sitemap gönderildi (3 Aralık, ilk durum "Getirilemedi" = yeni gönderim, 1–2 gün beklenecek).
- Bu ortamın ağı drive.google.com ve *.mustafaktoriyel.com'a kapalı; Mustafa ağ izni önerisini reddetti. Canlı kontrol Mustafa'nın ekran görüntüsüyle yapılır.

## 8. SIRADAKİ İŞ: 1. dönem 2. yazılıya hazırlık PDF'leri (acil, aralık sonu–ocak yazılıları)
- Mustafa konuları (2. yazılının kapsadığı temalar/kazanımlar) verecek. Biz **mevcut PDF tasarımında** her sınıf için **konu özeti + yazılı hazırlık testi** hazırlayacağız. Sınıflar: 9, 10, 11 Matematik, 11 Temel Matematik (12 sorulacak).
- **Tasarım kaynağı:** PDF'ler Chromium'da HTML'den basılmış; HTML kaynağı bizde YOK. Önce Mustafa'ya sor: kaynak HTML/şablon var mı, hangi araçla üretti? Yoksa mevcut PDF'lerden birebir yeniden kur. Örnekler: `dosya/9/9-sinif-matematik-1-yazili-konu-ozeti.pdf` (3 sayfa), `dosya/9/9-sinif-matematik-1-yazili-hazirlik-testi.pdf` (6 sayfa, 30 soru, 60 dk); TYT/AYT örnekleri: `dosya/tyt/tyt-mutlak-deger-konu-ozeti.pdf`, `...-yeni-nesil-test.pdf`. Ortak öğeler: A4; sol üstte küçük logo (mavi kare "M!" + "mustafaktoriyel"), sağ üstte "<Sınıf> Matematik • …"; başlık kutusu (logo + büyük başlık + • ile ayrılmış alt konular); turuncu sol kenarlı açıklama şeridi; lacivert bölüm çubuğu; numaralı mavi başlıklı kutular (sağ üstte ilgili soru numaraları "S. 1, 2"); testte "Adı Soyadı / Sınıf / No / Süre" satırı, numaralı sorular, A)–E) şıkları, altta sayfa numarası. Renkler §3. Önce `pdftoppm` ile sayfaları görüntüye çevirip incele.
- Çıktı adları: `9_Sinif_Matematik_1Donem_2Yazili_Konu_Ozeti.pdf`, `..._2Yazili_Hazirlik_Testi.pdf` gibi. **ekle.py'yi düzelt:** şu an yazılılara sabit `unite='1. Dönem 1. Yazılı'` ve id `...-1-yazili-...` veriyor; ilk sayfadaki başlıktan dönem/yazılı numarasını okusun (2. yazılı ayrı id: `9-sinif-matematik-1-donem-2-yazili-konu-ozeti` gibi; 1. yazılı id'leri DEĞİŞMESİN).
- Matematik doğruluğu kritik: her sorunun cevabını hesapla/doğrula, cevap anahtarı ekle (mevcut testlerde var mı bak), Mustafa'ya göstermeden önce kontrol et.
- **Mustafa'nın kararları (3 Aralık akşam):**
  - Konu kaynağı: MEB'in 9 ve 10. sınıf için yayımladığı PDF'ler (güncel konular, örnek sorular, çözümler). Mustafa sohbete ek olarak gönderecek. 11 ve 11 Temel için kaynak henüz yok.
  - MEB soruları ortalamanın üstünde ve zor. Bizim örnekler ve sorular bu kadar zor olmayacak; **kolaydan zora kademeli** ilerleyecek.
  - **Örnekli konu özeti en fazla 5 sayfa**, **test 30 soru**.
  - Sayfa tasarımı için Mustafa ayrıca örnek PDF gönderecek (konu özeti ve test). Tasarıma o gelince başlanır.
  - İş §6'daki gibi Sonnet ve Haiku alt ajanlarıyla ortak yürütülecek. Plan: Haiku MEB PDF'lerinden konu/kazanım dökümü çıkarır; Sonnet HTML şablonu ve içeriği yazar, PDF basar; Opus her sorunun cevabını bağımsız doğrular ve son kontrolü yapar.
- **Durum (3 Aralık gece, son):**
  - ✅ 9 ve 10. sınıf yayında (Mustafa onayladı): `9-` ve `10-sinif-matematik-1-donem-2-yazili-konu-ozeti` / `-hazirlik-testi`; katalog 103 PDF. pdf deposu `main` = `claude/site-devir-pdf-module-l4q1p8` = `daeefb0`.
  - Kaynaklar pdf deposunda `kaynak/`: şablon (`sablon.css`, `bas.py` → Node Playwright `bas.js`), her sınıf `kaynak/<N>-sinif-2-yazili/` (HTML, PDF, `dogrula.py` 30/30, `ozet_kontrol.py`). `ekle.py` dönem/yazılı numarasını başlıktan okuyor (1. yazılı id'leri değişmedi).
  - Ders: özet örnekleri testin birebir çözümü olmamalı (ilk taslakta öyleydi, düzeltildi); grafik eksen etiketleri ("−1 0" → "−10" gibi okunuyordu) düzeltildi.
  - ✅ 9 kapsam düzeltmesi yayında (ters V mutlak değer, üçgende iç/dış açı eklendi).
  - ✅ 11 Matematik yayında: geometri 1–16, istatistik 17–22, trigonometri 23–30 (birim çember, sin/cos/tan/cot, k·f(mx±r)±s, denklemler ve kökler). 12 yayında (2018 programı: üstel-log, diziler + indirgeme/Fibonacci, trigonometri + genel çözüm, dönüşümler + bileşke). Katalog 107 PDF.
  - **Son taslaklar (hepsi yayında, pdf main = 589a96d) (pdf deposu çalışma dalı `claude/site-devir-section-8-212x41`, Opus kontrol etti, cevaplar doğru):**
    - ✅ YAYINDA: 10 güncellemesi (`kaynak/10-sinif-2-yazili/`): Mustafa "sinüs-kosinüs ve sinüslü alan ucundan giriyor, hızlı geç" dedi. Özete "9. Sinüs–Kosinüs ve Sinüslü Alan" kutusu, teste S22 sinüs t., S23 kosinüs t., S24 ½·b·c·sin A; çıkan: eski 2, 21, 25. Anahtar CEBDBACEDACBDEACBDECBAEADBACDE. Özet 4, test 6 sayfa (test s.5 yarı boş). bolumler güncellendi.
    - ✅ YAYINDA (katalog 109): 11 Temel Matematik (`kaynak/11-temel-2-yazili/`): Mustafa'nın gönderdiği konu listesi 11 Matematik'inkiydi; TYMM'ye göre Temel Mat ayrı ders (2 saat; sözel ve dil öğrencileri alır, sayısal ve EA öğrencileri Matematik alır): 1. tema doğru/ters orantı, f(x)=ax, g(x)=b/x, denklem-eşitsizlik; 2. tema dörtgenler (okulda işlenmediyse atlanır notu var). "Yaz" dedi. Özet 2 sayfa, test 10 soru 25 dk, anahtar CAEBDACEBD. Yeni id: `11-sinif-temel-matematik-1-donem-2-yazili-konu-ozeti` / `-hazirlik-testi` (ekle.py "Temel" ve dönem/yazılıyı başlıktan okur; çıktıdan id'yi teyit et).
    - Yayın adımları: PDF'leri depo köküne kopyala → `python3 araclar/ekle.py` → liste.json'da bolumler ekle (indent=1 ile yaz!) → `python3 araclar/etiketle.py ID...` → `python3 araclar/sayfalar.py` → commit → `git push origin claude/site-devir-section-8-212x41 claude/site-devir-section-8-212x41:claude/site-devir-pdf-module-l4q1p8 claude/site-devir-section-8-212x41:main` → Mustafa'ya Blogger div satırları + `https://pdf.mustafaktoriyel.com/k/<id>/` linkleri.
  - ✅ **Sınav sayfaları (pdf main d52f563):** her yazılı için tek sayfa `k/<sinif>-sinif-<ders>-<d>-donem-<y>-yazili/` (konu özeti + test, sınav konuları, aynı sınıfın diğer yazılıları, diğer sınıflar; CollectionPage şeması, sitemap'te). `sayfalar.py` `sinav_kim()` ile liste.json'dan otomatik üretir (9 sayfa). Tekil PDF sayfalarında "Bu sınavın tüm dosyaları →" bağlantısı. `gom.js`: `data-pdf="9-sinif-matematik-1-donem-2-yazili"` iki kartı birlikte gösterir.
  - ✅ `gom.js` sınıf etiket sayfasında (`/search/label/9. Sınıf`) o sınıfın tüm yazılı PDF'lerini en üste otomatik koyar (en yeni sınav önce); Blogger yazısı açmak gerekmez. Mustafa canlıda kontrol etmeli (gom.js temada her sayfada yüklü varsayıldı).
  - İsteğe bağlı Blogger: her sınav için TEK yazı, içine tek div; etiket "9. Sınıf" vb. 1. yazılının eski iki ayrı yazısı (`yazi` alanları liste.json'da) birleştirilebilir. 2. yazılıların Blogger yazısı yoktu; 9. sınıf etiket sayfası bu yüzden 2. yazılıyı göstermiyordu. Yazılar açılınca liste.json'a `yazi` yolu eklenmeli.
  - ✅ Logo düzeltildi (pdf main b4ce332): şablon artık eski PDF'lerden çıkarılan orijinal görselleri kullanıyor (`kaynak/logo-tam.png` 900×270, `kaynak/logo-ikon.png` 256); başlık kutusu, üst bilgi ve alt bilgi konumları eski PDF'lerle pt düzeyinde aynı. `logo.svg` artık kullanılmıyor; logoyu yeniden ÇİZME.
  - ✅ **Ana sayfada "Yeni PDF'ler" (pdf main d89e863):** `gom.js` ana sayfada (`/`, `?m=1` dahil) liste.json'dan en yeni 8 kutuyu (yazılı sınavı = özet+test tek kutu → `k/<sinav>/`; TYT/AYT özet+test çifti → `k/<id>/`) "Sınıfına göre konular"ın (`#mf-siniflar`) altına koyar. Sıra: güncelleme/eklenme tarihi, aynı günde ileri yazılı önce. Temada `<div id='mf-yeni-pdf'/>` varsa oraya konur. Tema DEĞİŞMEDİ; temanın `.mf-baslik-satir` başlık stilini kullanır. Temada `.mf-yeni` (rozet) sınıfı var, gom.js'te `mf-ypdf` kullan. Blogger "Son eklenenler" yalnız Blogger yazılarını gösterir; PDF'ler oraya düşmez, bu yüzden yapıldı. Mustafa canlıda gördü ve onayladı; isteğiyle başlık "Son eklenenler" oldu ve Blogger'ın ana sayfa yazı listesi (`#icerik`, Blog1) PDF listesi yüklenince gizleniyor (gom.js, tema değişmedi; liste yüklenemezse yazılar görünür kalır).
  - Mustafa'nın güncel tema yedeği: `theme-7343143244444272498_4.xml` (3 Aralık gece, depoda yok).
  - Açık soru: eski 99 PDF'e `python3 araclar/etiketle.py --hepsi` (PDF başlık/konu meta verisi) yapılsın mı?
  - Dersler: kapsamı Mustafa'nın verdiği listeyle sınırlama, TYMM öğrenme çıktılarıyla karşılaştır (11'de trig kökler/tan-cot, 9'da ters V, 12'de indirgeme/genel çözüm eksik kalmıştı). MEB siteleri bu ortamdan açılmıyor (ENOTFOUND), Mustafa ağ iznini iki kez reddetti; yeniden önerme, WebSearch kullan. Ajan çıktılarında görsel kontrolü Opus kendisi yapar (pdftoppm -r 70).
- Yayından sonra: her PDF için Blogger yazısı (Mustafa yazar; ona `<div class="mf-pdf" data-pdf="ID"></div>` satırlarını ver) ve Search Console'da "Dizine eklenmesini iste" için `k/<id>/` adres listesi.

## 9. Sonra (sırasıyla öneri)
- ✅ (pdf main 6c1e491) gom.js: kart başlığı `k/<id>/` sayfasına bağlı; yazı gövdesindeki son kartın altına tek "Tüm TYT/AYT PDF'leri →" (`?s=TYT|AYT`) ya da "Tüm yazılıya hazırlık PDF'leri →" (`?s=Yazılı`) bağlantısı. Etiket ve ana sayfa kutularında çıkmaz.
- ✅ Ana sayfa kartı yerine "Yeni PDF'ler" bölümü yapıldı (§8).
- ✅ (pdf main 17c60ac) gom.js: tek yazı sayfasında (`/YYYY/MM/*.html`) yazılı kartı varsa, aynı sınıf+dersin daha yeni sınavına yazının en üstünde turuncu şerit bağlantı ("2. Yazılıya mı hazırlanıyorsun? → k/<sinav>/"). Eski yazılar Mustafa düzenlemeden güncellenir.
- **Trafik (3 Aralık, Search Console son 3 ay):** 351 tıklama, 313'ü 4 Kasım (1. yazılı haftası). Tıklamalar 9 ve 10. sınıf 1. yazılı konu özeti yazılarından (161, 142); aramalar "N sınıf matematik 1 dönem 1 yazılı konu anlatımı pdf / özet", ort. sıra 7–8, TO %22. TYT/AYT konu yazıları ~0. 24 Kasım'dan beri gösterim ~0 (Sayfalar raporu istendi). Analytics 3 Aralık'ta açıldı.
- **Strateji (Mustafa'ya verildi):** öncelik yazılı haftaları (2. yazılı Aralık sonu–Ocak; 2. dönem 1. yazılı PDF'leri Şubat ortasına hazır), sonra taban puanı sayfaları (`site-veri/tercih-veri-2026.json`, Haziran–Ağustos için şimdiden), PDF'lere QR + "çoğaltabilirsiniz", simülatör paylaşım kartı, Instagram günün sorusu → Shorts/TikTok, WhatsApp Kanalı, yıllık takvim. Blogger yazısını buradan açamıyoruz (API/OAuth yok); 5 hazır yazı metni Mustafa'ya verildi (başlık "N. Sınıf Matematik 1. Dönem 2. Yazılı Konu Özeti ve Test PDF (2026-2027)", kalıcı bağlantı `N-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf`, etiket "N. Sınıf, Yazılı").
- **Dizin sorunu (3 Aralık gece):** Sayfalar raporu: dizindeki sayfa ~45 → ~15; "Tarandı – dizine eklenmemiş" 30 (9 ve 10. sınıf 1. yazılı yazıları dahil, 14 Kasım), TYT/AYT konu yazıları, profil ve puan hesaplama sayfaları. Sebep: ince içerik (ham HTML'de yalnız TIKLA/kart). Çözüm: yazılara 600–1000 sözcük metin (konu anlatımı + çözümlü örnek + nasıl çalışmalı + SSS). 9 yazı (4 eski 1. yazılı yerine, 5 yeni 2. yazılı) Sonnet yazdı, Opus tüm örnekleri kontrol etti; Mustafa'ya `blogger-yazilar-hepsi.md` verildi (depoda yok). Sonra: TYT/AYT konu yazıları aynı yöntemle.
- ✅ **Blogger API kuruldu (4 Aralık gece).** Google Cloud projesi `mf-blogger` (mf-odak'a dokunulmadı; orada da Blogger API etkin ama kullanılmıyor), OAuth izin ekranı External + **In production** (Branding'e ana sayfa, gizlilik adresi, yetkili alan adı `mustafaktoriyel.com` girildi; "Back to testing"e basılmamalı), Web istemcisi `MF Blogger Web` (yönlendirme OAuth Playground), kapsam `blogger`. `pdf` deposu Secrets: `BLOGGER_CLIENT_ID`, `BLOGGER_CLIENT_SECRET`, `BLOGGER_REFRESH_TOKEN`, `BLOGGER_BLOG_ID` (= **asıl site**, Mustafa'nın tercihi; deneme blogu değil). Kod: pdf deposu dal `claude/blogger-api-setup-d3k05p`: `araclar/blogger.py` (anahtar yenileme + istek yardımcıları, `test` komutu salt okuma) ve `.github/workflows/blogger-test.yml` (bu dala push'ta çalışır). Test başarılı: 40 yazı, 7 sayfa; 2. yazılı yazılarının kalıcı bağlantıları teyit edildi (`/2026/12/<N>-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html`, 11 Temel `/2026/12/blog-post.html`). Bu oturumdan Actions günlükleri `gh api .../actions/jobs/<id>/logs` ile okunabiliyor. Sınırlar: API özel kalıcı bağlantı ve arama açıklaması ayarlayamaz; 'Dizine eklenmesini iste' elle. Sıradaki iş §10'da.
- ✅ 9 yazı Mustafa tarafından yayınlandı (3 Aralık gece). liste.json'da 2. yazılı `yazi` = `/2026/12/<sinif>-sinif-<ders>-1-donem-2-yazili-konu-ozeti-pdf.html` (özel kalıcı bağlantı varsayıldı; Mustafa'dan teyit bekleniyor). gom.js ana sayfa kutuları ve eski yazılardaki şerit artık Blogger yazısına gider (yoksa k/ sayfasına); sınav sayfalarında "Konu anlatımını sitede oku" bağlantısı.
- ✅ (pdf main, 4 Aralık gece) gom.js: sınıf etiket sayfasında büyük kartlar yerine küçük kutular (yazıya bağlı); görselsiz yazı kartlarına (`a.mf-kart-g .mf-bos`) liste.json `yazi` eşleşmesiyle PDF kapağı (yalnız ziyaretçi görür; Google için yazıya görsel API kurulumundan sonra). 11 Temel 2. yazılı yazısı `/2026/12/blog-post.html` oldu (özel bağlantı tutmadı; Mustafa'ya yeniden açma önerildi, isteğe bağlı). 1. yazılı test yazıları (9/10/11 `...-donem-1-yazl-hazrlk.html`) kopya ve ince: Mustafa: 9 ve 10 için sil + yönlendirme adresleri teyit edildi, 11 test yazısı yönlendirmesiz silindi (trafiği yoktu); konu KAPANDI, tekrar açma; liste.json test `yazi` alanları konu özeti yazısına çevrildi. Tema eksik: var olmayan adreste 'Sayfa bulunamadı' yok (boş sayfa), sonraki tema güncellemesinde eklenmeli.
- Telefonda görüntüleyicide yakınlaştırma düğmeleri gizli; parmakla büyütme Mustafa'nın telefonunda denenmeli.
- Mustafa'nın kontrolü bekleniyor: birkaç yazıda TIKLA → kart dönüşümü (Trigonometri 5, Türev 6 kart; Mutlak Değer 2 kart).

## 10. SIRADAKİ İŞ: TYT/AYT konu yazılarını API ile zenginleştirme (Mustafa "başlayalım" dedi, 4 Aralık)
**Neden:** Search Console "Tarandı – dizine eklenmemiş" (§9 Dizin sorunu): yazılar ince. 2. yazılı yazıları 890–996 sözcük, 1. yazılı 691–816; **TYT/AYT konu yazıları 31 adet, yalnız 30–66 sözcük** (başlık "<Konu> Konu Özeti & N Yeni Nesil Soru", Ekim 31–Kasım 8, etiketler TYT/AYT + konu).
**Envanter:** `python3 araclar/blogger.py liste` (pdf deposu, dal `claude/blogger-api-setup-d3k05p`) her yazı için `tarih|sözcük|etiketler|başlık|adres` basar. Workflow `blogger-test.yml` bu dala push'ta `test` + `liste` çalıştırır; günlük: `gh api repos/mustafaktoriyel-11/pdf/actions/runs?per_page=1` → `.../runs/<id>/jobs` → `.../actions/jobs/<jobid>/logs`. (Bu oturumdan `actions/permissions` yolu 403, runs/jobs/logs açık.)

**Yapılacaklar (sırayla):**
1. `blogger.py`'ye yazma komutları ekle:
   - `yedek`: tüm yazıların tam HTML'ini `blogger-yedek/<postId>.json` olarak workflow artifact'ı ya da depoya commit (güncellemeden ÖNCE mutlaka; dönüş yolu).
   - `guncelle <dosya>`: yazının gövdesini değiştirir (`PATCH /blogs/{id}/posts/{postId}`, yalnız `content`; başlık, etiket, adres değişmez). Mevcut TIKLA/Drive bağlantıları ve `mf-pdf` div'leri **korunmalı** (gom.js bunları karta çeviriyor); yeni metin bunların altına/üstüne eklenir.
   - `ekle <dosya> --taslak`: yeni yazı `isDraft=true` ile; Mustafa Blogger'da kontrol edip yayınlar.
   - Canlı yazıyı taslağa çevirmek (`revert`) yazıyı yayından kaldırır: KULLANMA.
   - Tetikleme: çalışma dalına push'la `blogger/is.json` gibi bir iş listesi (komut + dosya); salt-okuma dışı her işlem için Mustafa'nın sohbette açık onayı.
2. Pilot: **1 yazı** (öneri: Mutlak Değer, TYT, 2 kart). Metin 600–1000 sözcük: konu anlatımı, 2–3 çözümlü örnek (kolaydan zora), nasıl çalışmalı, SSS, PDF'lere ve `k/<id>/` sayfasına bağlantı. HTML sade (h2/h3/p/ul, tema stillerini kullan; emoji yok). Mustafa önce önizlemeyi (pdftoppm/ekran görüntüsü ya da artifact) onaylar → API ile günceller → canlıda bakar.
3. Onaylanınca kalan 30 yazı, 5'erli partiler hâlinde; her partiden sonra Mustafa'ya liste + "Dizine eklenmesini iste" için adresler.

**Görev paylaşımı (§6, kota için):**
- **Haiku:** 31 yazının envanteri (liste çıktısından), her yazıya karşılık liste.json PDF id'leri (`yazi` alanı / drive eşleşmesi), mevcut HTML'deki korunacak parçaların dökümü.
- **Sonnet:** blogger.py yazma komutları + workflow; her yazının metni (taslak HTML, 5'erli parti).
- **Opus:** plan, Mustafa'yla konuşma, her örnek sorunun cevabını bağımsız doğrulama, HTML'in korunacak parçaları silmediğini kontrol (diff), yayın onayı. Kodu ve metni kendisi yazmaz.
- Ders (§8): özet örnekleri PDF testinin birebir çözümü olmasın; matematik doğruluğu kritik.

**Durum (§10, 4 Aralık gece):** pdf deposu çalışma dalı `claude/site-devir-section-10-oto50i`.
- ✅ `blogger.py`: `yedek`, `getir`, `goster <yol>` (yayındaki yazının id+HTML'ini günlüğe basar), `guncelle` (önce yedek + koruma kontrolü: mf-pdf div, Drive href, img src), `ekle` (yalnız taslak), `is`. Workflow `blogger-is.yml`: bu dalda `blogger/is.json` değişince yedek alır + işleri çalıştırır; yedek artifact olarak (90 gün). Artifact indirme bu ortamdan kapalı (blob.core.windows.net 403); içerik `goster` ile günlükten okunur.
- ✅ Envanter: 31 yazının hepsi liste.json `yazi` yoluyla eşleşti (TYT 19, AYT 12).
- ✅ Pilot yayında: Mutlak Değer (post 5827069272560757892), metin `blogger/yazilar/tyt-mutlak-deger.html` (eski gövde en üstte birebir + ~960 sözcük). Mustafa "gönder" dedi; canlı içerik dosyayla aynı. 
- ✅ **31 TYT/AYT yazısının hepsi zenginleştirildi ve yayında (4 Aralık gece, 6 parti, her parti Mustafa onayıyla).** Metinler pdf deposu `blogger/yazilar/<tyt|ayt>-<konu>.html` (eski gövde en üstte birebir + 760–1500 sözcük; her örneğin cevabı Opus tarafından bağımsız hesaplandı). Her güncellemeden sonra canlı içerik dosyayla karşılaştırıldı (hepsi aynı). Her iş öncesi tam yedek artifact olarak alındı.
- **Bekleyen: Search Console "Dizine eklenmesini iste"** (günlük kota ~10; Mutlak Değer dizinde). Kalan 30 adres = §10 envanterindeki yazılar (`python3 araclar/blogger.py liste` ile de alınır). Gerekmezse Google site haritasından kendisi tarar.
- Sonra (isteğe bağlı): 2. yazılı yazıları ve 1. yazılı konu özeti yazıları aynı yöntemle gözden geçirilebilir (zaten 690–1000 sözcük).

## 11. PDF görüntüleyici (4 Aralık gece, Mustafa'nın önerileri)
- Zaten vardı: tam ekran, ±/sığdır, indir, paylaş, sayfa sayısı, kartlarda kapak.
- ✅ Yayında (pdf main 11910f7, Mustafa onayladı): kapaklı yükleme ekranı + % çubuğu; okuma ilerleme şeridi + "Sayfa n / N"; mobilde (≤600px) sığdırma, yerel pinch-zoom, "⋯" menüsü, aşağı kaydırınca "Bu PDF'te"/"…geç" şeritleri gizlenir; "Sayfaları koyulaştır" (CSS invert filtresi, varsayılan kapalı, `localStorage mf-pdf-koyu`, `&koyu=1`, gömmede düğme yok, indirme/yazdırma etkilenmez). Mustafa telefonda kontrol etmeli: yükleme yüzdesi kademeli mi, pinch-zoom rahat mı.
- **4. İstatistik — ERTELENDİ (Mustafa "not et, sonra bakalım"):** PDF açılma/indirme/okuma derinliği ölçümü. Seçenekler: GA4 (sitedeki mülke pdf. alt alan adı; çerez bildirimi gerekir) ya da Cloudflare Web Analytics (çerezsiz, yalnız sayfa görüntüleme; indirme için ek iş). Her iki durumda gizlilik politikasına (Play'e kayıtlı sayfa) PDF sitesi cümlesi eklenmeli.
- ✅ (pdf main 554f50e) 11 Temel 1. yazılı `yazi` alanı gerçek adrese düzeltildi (`/2026/10/11-snf-matematik-1-donem-1-yazl-hazrlk.html`; eski değer var olmayan bir adresti).
- 2. dönem 1. yazılı PDF'leri: Mustafa "şimdilik beklesin" dedi (4 Aralık). Sıra ondan gelince.

## 12. SIRADAKİ İŞ (Mustafa: "üçünü de yapacağız, yeni sohbette")
1. **Yazılara görsel (API):** her TYT/AYT ve yazılı yazısına PDF kapağını (`https://pdf.mustafaktoriyel.com/kapak/<id>.webp`, gerekirse JPG/PNG kopyası) gövdenin en üstüne gerçek `<img>` olarak ekle; Google ve paylaşım önizlemesi için. Araç: pdf deposu `araclar/blogger.py` (`guncelle` koruma kontrolü img src'leri de korur), iş listesi `blogger/is.json`, workflow `blogger-is.yml` (dal `claude/site-devir-section-10-oto50i`; yeni oturumun dalı farklıysa workflow'daki branches'e ekle). Metinler `blogger/yazilar/`. Önce 1 pilot + Mustafa onayı.
2. **"Sayfa bulunamadı" (404) sayfası:** temada yok (var olmayan adres boş sayfa). Mustafa'dan güncel tema yedeğini iste (son bilinen `theme-7343143244444272498_4.xml`), `b:if cond='data:view.isError'` (ya da `data:blog.pageType == "error_page"`) ile içerik: başlık, arama kutusu, sınıf kutuları, son PDF'ler bağlantısı. Mustafa geri yükler.
3. **PDF'lere QR + "çoğaltabilirsiniz" notu:** her PDF'in alt bilgisine `k/<id>/` adresine giden küçük QR ve "Sınıfta çoğaltıp dağıtabilirsiniz — mustafaktoriyel.com" notu. Kaynak HTML yalnız 2. yazılılarda var (`kaynak/`); eski 99 PDF'e pypdf/reportlab ile alt bilgi katmanı bindirilebilir (mevcut alt bilgiyle çakışmasın, pt düzeyinde konum). Dosya adresleri değişmez; `boyut_kb` güncellenir. Önce 1 örnek PDF + Mustafa onayı.

**Durum (§12, 4 Aralık gece, pdf deposu çalışma dalı `claude/site-devir-section-12-06prjm`; workflow `blogger-is.yml` bu dalda da çalışır):**
- ✅ **1. Yazılara görsel: 31 TYT/AYT yazısının hepsinde yayında.** PDF kapağı yerine Mustafa'nın isteğiyle **çizimli kapak** (1200×630 JPG, site teması: lacivert→mavi zemin, sol üstte logo + "mustafaktoriyel.com", turuncu hap "TYT/AYT Matematik", Roboto 900 başlık, "Konu Özeti + N Yeni Nesil Soru", "Ücretsiz PDF"; sağda beyaz kartta konuya özel matematik çizimi + formül). Adres `https://pdf.mustafaktoriyel.com/gorsel/<ad>.jpg` (ad = `blogger/yazilar/<ad>.html`). Yazının en üstünde `<p style="text-align:center"><a href=".../k/<konu_ozeti_id>/"><img ... width=1200 height=630 style="width:100%;max-width:720px;..."></a></p>`. Canlı içerik 31/31 dosyayla aynı (kontrol edildi).
  - Üretim: `kaynak/gorsel/sablon.html` (başlığı otomatik küçültür), `kaynak/gorsel/konular.json` (etiket/başlık/alt/formül), `kaynak/gorsel/cizim/<ad>.svg` (viewBox 420×312), `python3 araclar/gorsel.py [ad...]` → `gorsel/<ad>.jpg` (Node Playwright; fontlar `kaynak/gorsel/font/`). Görseller main'e gönderilmeden yazıya eklenmez.
  - `blogger.py guncelle`: iş listesinde `"izin": [src...]` ile yalnız bizim eklediğimiz bir img değiştirilebilir (Mutlak Değer'de eski webp kapak böyle kaldırıldı).
  - Not: 31 dosyalık push'ta workflow push olayı gecikti; `gh api -X POST .../actions/workflows/blogger-is.yml/dispatches -f ref=<dal>` ile elle tetiklendi, sonra gecikmiş push da çalıştı (aynı içerik, zararsız). Elle tetiklemeden önce birkaç dakika bekle.
  - ✅ 9 yazılı yazısına da (1. dönem 1. yazılı: 9, 10, 11, 11 Temel; 2. yazılı: 9, 10, 11, 11 Temel, 12) görsel eklendi ve yayında (5 Aralık). Hap "1. Dönem • N. Yazılı", başlık "N. Sınıf Matematik", görsel `k/<sinif>-sinif-<ders>-1-donem-<y>-yazili/` sınav sayfasına bağlı. Yazı içerikleri artık depoda: `blogger/yazilar/<sinif>-sinif[-temel]-1-donem-<y>-yazili.html`. Böylece blogdaki 40 yazının 40'ında kapak var.
  - Not: Sonnet 5 saatlik kotaya takılabilir; kalan işi SendMessage ile aynı ajana devam ettir.
- ✅ **3. QR yayında (pdf main 958aaab, 5 Aralık; Mustafa telefonda okuttu, onayladı):** 10 adet 1. dönem 2. yazılı PDF'inin alt bilgisinde "Sınıfta çoğaltıp dağıtabilirsiniz • mustafaktoriyel.com" + ~12 mm QR → `k/<sinif>-sinif-<ders>-1-donem-2-yazili/`. `kaynak/<N>-*-2-yazili/{konu-ozeti,test}.html` içinde `<meta name="qr">`; `kaynak/bas.py` ile basıldı, gövde eskiyle aynı (metin + görüntü karşılaştırıldı), `etiketle.py` ile PDF iç bilgileri yeniden yazıldı, `boyut_kb` güncellendi, adresler aynı. Yeni yazılı PDF'lerinde de meta eklenmeli. Eski TYT/AYT PDF'lerine QR yok (Mustafa'nın kararı).
- ✅ **2. 404 sayfası (yayında, Mustafa kontrol etti: sorun yok):** Mustafa `theme-7343143244444272498_5.xml` yedeğini gönderdi; üstüne `data:view.isError` bölümü eklendi (404, "Sayfa bulunamadı", arama kutusu, Ana sayfa / Tüm PDF'ler / YKS konuları, sınıf kutuları; error_page'de Blog1 ve üst reklam gizli; gece modu uyumlu). Dosya `theme-404-eklendi.xml` Mustafa'ya verildi (depoda yok). Mustafa yükledi; bu tema (`_5` + 404) artık son bilinen tema. Sonraki tema değişikliğinde Mustafa'dan yeni yedek iste.
- **§12'nin üç işi de tamam (5 Aralık).**
- **Ana sayfa küçük güncelleme (5 Aralık, Grok önerilerinden seçilenler):** hero düğmelerinin altına "54 konu özeti · 55 test · 1.590 soru · hepsi ücretsiz PDF" (`<b data-mf-sayi="ozet|test|soru">`, sayıları gom.js liste.json'dan günceller; pdf main d99d509), geri sayım kartının altına "Planına bugün başla →" (`/p/yks.html`). Dosya `theme-ana-sayfa-guncel.xml` (404 dahil) Mustafa'ya verildi; yüklenince son bilinen tema budur. Kararlar: uydurma "10.000+ öğrenci" yok (ölçüm yok), sabit WhatsApp düğmesi yok, "föy" yerine "konu özeti/test" (aramalar "pdf" içeriyor, başlık/adreslerde PDF kalır). Kişiselleştirme ("kaldığın yerden devam", ilerleme %) trafik artınca.
- ✅ **Yazdır düğmesi (pdf main cc3a9a5, 5 Aralık):** blog PDF kartlarında (gom.js `yazdir()`: fetch → blob → gizli iframe → print) ve görüntüleyicide (`#yazdir`, aynı kökenli PDF iframe'i). Yalnız `(pointer:fine)` cihazlarda; telefon/tablette gizli (Android Chrome PDF'i gösteremiyor, indiriyor). 8 sn sonra düğme kendini sıfırlar. Mustafa bilgisayarda kontrol edecek.
- ✅ **Tek gece düğmesi (pdf main e3874bf):** görüntüleyicideki "Sayfaları koyulaştır" (#koyu) kaldırıldı; ay/güneş düğmesi (html.mf-gece) artık PDF sayfalarını da koyulaştırır (yalnız ekranda CSS filtresi; indirme/yazdırma beyaz). Blog gömmesinde blogun gece moduna uyar.
- ✅ **Ders renkleri (pdf main 27f4d29):** kapak şablonunda konular.json `"tema"`: yok = mavi (matematik), `"turuncu"` = geometri, `"yesil"` = problemler. Açılar turuncu, etiketi "TYT Geometri". Kapaklar konu PDF'iyle birlikte yapılır, önceden değil (Mustafa ile karar). Ana sayfa "Çok okunanlar" → "En çok çalışılan konular", bağlantı `data:post.url` (theme-cok-calisilanlar.xml verildi).

## 13. SIRADAKİ İŞ: konu özetlerini anlaşılır hâle getirme (Mustafa, 4 Aralık)
§12 ve öncesi bitti, hepsi yayında (yukarıdaki ✅ satırları). Yeni oturum buradan başlar.

**Mustafa'nın isteği:** mevcut TYT/AYT konu özetleri konuyu bilmeyen biri için anlaşılması zor; anlatım yetersiz (özellikle **Türev** ve **İntegral**). Sıfırdan yazılmayacak, ama konuyu bilmeyen birinin anlayacağı kurallarla ilerleyecek biçimde **revize** edilecek.
- **Kapsam:** 45 TYT/AYT konu özeti (TYT 24 = Matematik 22 + Geometri 2, AYT 21), şimdi hepsi 2 sayfa (Trigonometri-2 1 sayfa). Liste: `liste.json`'da `tur == "Konu özeti"` ve `sinav != "Yazılı"`. Yazılı özetleri kapsam dışı (yeni ve kaynağı bizde).
- **Testlere dokunulmaz.** Özet yeniden yazılırken testlere bakmak gerekmez; amaç mevcut anlatımı anlaşılır kılmak. **Karar (Mustafa):** kutulardaki "S. 1, 2…" test soru numaraları ve "Bu özet … testindeki 30 sorunun çözümü için…" cümlesi **kaldırılır**.
- **Tasarım aynı:** mevcut sayfa tasarımı korunur (başlık kutusu, şerit, iki sütun kutular, formül/ipucu/uyarı). Kaynak şablon: pdf deposu `kaynak/` (`sablon.css`, `konu-ozeti.html`, `bas.py`, README); 2. yazılı özetleri bu şablonla eski tasarımın birebir aynısı olarak üretildi.
- **Eski özetlerin HTML kaynağı YOK:** her özet PDF'ten (metin `pdftotext -layout`, şekiller sayfa görüntüsünden) şablona yeniden kurulur, `kaynak/<id>/konu-ozeti.html`. Şekiller satır içi SVG olarak yeniden çizilir.
- **Anlatım kuralı (pilotta Mustafa'yla netleşecek):** her kutuda kısa tanım/kural → neden öyle (bir cümle) → 1 çözümlü mini örnek → sık hata/ipucu. Sade Türkçe, "sen" dili. **Uzunluk sınırı yok** (Mustafa: "ne kadar gerekiyorsa o kadar uzasın").
- **QR:** yenilenen özetlerin alt bilgisine QR + "Sınıfta çoğaltıp dağıtabilirsiniz" (`<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/<id>/">`, bkz. §12 QR; `bas.py`/`bas.js` hazır).
- **Yayın:** aynı `id` ve dosya adı (`dosya/{tyt,ayt}/<id>.pdf`) → bağlantılar değişmez. Sonra `etiketle.py <id>`, `liste.json` `sayfa`/`boyut_kb` (indent=1, sondaki satır sonu korunur), `kapak/<id>.webp` yeniden üret, `araclar/sayfalar.py`. Blogger'a dokunmak gerekmez (yazılardaki Drive "TIKLA" bağlantılarını gom.js karta çeviriyor). Drive'daki eski kopyalar eski kalır; Mustafa isterse Drive'da "Sürümleri yönet" ile yenisini yükler (bağlantı aynı kalır).
- **Çalışma biçimi (Mustafa: "Sonnet ve Haiku'yla çalışmazsak kota yetmez", §6):**
  1. Pilot: **AYT Türev-1** (Opus plan + kontrol, Sonnet yazar). Önce/sonra görüntüsü Mustafa'ya; "sorun yok" derse aynı konseptle devam.
  2. Partiler hâlinde (3–5 özet): Haiku mevcut PDF'in envanterini çıkarır (kutular, kurallar, formüller, şekiller → JSON/MD); Sonnet HTML'i yazar ve basar; Opus matematik doğruluğu + görsel kontrol yapar, partiden 1 sayfa örneği Mustafa'ya gösterir.
  3. Öncelik: Türev 1–3 → İntegral 1–3 → Limit/Süreklilik → kalan AYT → TYT.
  4. Her parti: önce dalda commit, Mustafa "gönder" deyince main.
- **Durum (§13, 4 Aralık; pdf deposu çalışma dalı `claude/bolum-13-baslat-oku0w5`, yayınlananlar main'de):**
  - ✅ Pilot Türev 1 Mustafa onaylı ("sorun yok"). Kaynaklar `kaynak/<id>/konu-ozeti.html`; 3–4 sayfa, sayfada 2 kutu.
  - ✅ Parti 1 (Türev 2–3, İntegral 1–2) ve parti 2 (İntegral 3, Limit, Süreklilik, Fonksiyonlar 1–2) Mustafa onaylı. Toplam 10 özet hazır.
  - ✅ Parti 3 (İkinci Dereceden Denklemler, Eşitsizlikler, Parabol, Polinomlar, Trigonometri 1).
  - ✅ **15 özet YAYINDA (pdf main 2afbf03, 4 Aralık):** Mustafa'nın isteğiyle eskilerin yerine basıldı (aynı adres), kapak, liste.json sayfa/boyut_kb/guncelleme, k/ sayfaları, sitemap. Betik mantığı: kaynak/<id> → bas.py → dosya/ayt/<id>.pdf, ekle.kapak, etiketle.main, sayfalar.py. Drive'daki kopyalar eski (Mustafa isterse 'Sürümleri yönet').
  - **SIRADAKİ (yeni oturum buradan başlar): Parti 4** = Trigonometri 2–3, Üstel-Log 1–2, Aritmetik/Geometrik dizi, Sayma-Olasılık (AYT), sonra 23 TYT özeti.
  - **Mustafa'nın kesin kuralları:** (1) Şekillerde hiçbir yazı/sayı/etiket bir çizgiye, eğriye, eksene, kesikli kılavuza, gölgeye ya da başka yazıya değmez/binmez; şekil kenarda kesilmez. (2) Kutular numara sırasıyla okunur (1|2, 3|4 …), geri dönüş yok. Alt ajan "çakışma yok" dese de Opus 200 dpi kırpıp bakmalı: çoğu partide yine çakışma çıktı.
  - **Alt ajan talimatı artık pdf deposunda: `kaynak/ozet-talimat.md`** (pdf dalı `claude/bolum-13-baslat-oku0w5`; `<scratchpad>` yerine oturumun scratchpad yolunu yaz). Yayın: `python3 araclar/ozet-yayinla.py <id...>` sonra commit + main'e push. Her alt ajana: talimatı oku + ID + onaylı örnek klasörleri. Özet: kural → Neden? → çözümlü örnek(ler) → Sık hata/İpucu; "S." no ve "30 soru" yok; emoji yok (SVG); QR meta; her örnek python ile doğrulanır, Opus ayrıca çözer.
  - Yayın ("Gönder" gelince): `bas.py` ile `dosya/{ayt,tyt}/<id>.pdf` üzerine bas, `etiketle.py <id>`, `liste.json` sayfa/boyut_kb, `kapak/<id>.webp`, `araclar/sayfalar.py`; Blogger'a dokunulmaz.


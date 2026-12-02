# MustaFaktoriyel sitesi: yeni tema devir notu (son güncelleme 3 Aralık 2026, 00:45)

Yeni bir Claude oturumu bu işe buradan devam eder. Uygulama (MF Odak) tarafı için `PLAY-DEVIR.md`'ye bak; çalışma kuralları (§2) burada da geçerli.
Mustafa her şeyi **tabletten/telefondan** yapıyor: yanıtlar kısa, Türkçe, mobil ekrana göre. **"Dur" derse hemen dur.** Depo herkese açık: şifre, anahtar, kişisel bilgi bu dosyaya yazılmaz.

## 1. Hedef
Blogger'daki sitenin (www.mustafaktoriyel.com, eski adres mustafaktoriyel.blogspot.com) Contempo temasını bırakıp **kendi temamızı** yazmak.
Mustafa'nın isteği: **MF Odak uygulamasıyla aynı tasarım dili, profesyonel görünüm.**

## 2. Durum
- ✅ Taslak tasarım onaylandı ("güzel görünüyor"): https://claude.ai/artifact/HnCg48UJJ8C9wKPSHZfVja
  (Design tuvali; iki çizim: `Main.dc.html` masaüstü ana sayfa, `Telefon.dc.html` telefon. Yalnız Mustafa görebiliyor.)
- ✅ Gizlilik politikası Blogger sayfası v341 metniyle güncellendi (Mustafa yapıştırdı, 2 Aralık gece).
- ✅ Tema XML'i ilk sürüm: `site-tema/mf-tema.xml` (Sonnet yazdı, Opus inceledi; XML geçerli, statik önizleme `site-tema/onizleme.html`). Blogger'da henüz denenmedi. DOLDUR yorumlu yerler: uygulama/WhatsApp/Instagram/İletişim/Veri silme linkleri, yazar foto/tanıtım, JSON-LD. `mf-takip` konu takibi yazılmadı (orijinal kod gerek).
- ✅ Mustafa deneme blogunu açtı (adresi henüz yazmadı).
- ✅ Deneme blogunda (mf-tema-deneme.blogspot.com) çalışıyor; tablet/telefon düzeltmeleri, gerçek logo, kurumsal dil, telefonda hamburger yerine yalnız kaydırmalı haplar (Mustafa onayı, modern görünüm). **Dil seçeneği Mustafa'nın kararıyla tamamen kaldırıldı** (Google Çeviri yok).
- ⏳ Sıradaki: yazı kartları ve yazı sayfası henüz görülmedi (deneme blogunda yayınlı yazı yok), hata çıkarsa ilk şüpheli `commentPicker` include'u; Mustafa'dan tema yedeği gelince HTML1'den mf-takip, JSON-LD, linkler taşınır.
- Mustafa'ya sorulacak, henüz cevaplanmadı: mevcut sitedeki hangi parçalar mutlaka kalsın (aşağıdaki §4 listesi) ve **deneme blogu** açabilir mi.

## 3. Taslağın tasarım kararları
- Renkler (uygulamadan): lacivert zemin/başlık/alt bilgi `#141B3F`, ana mavi `#1E3BD6` (koyu `#16207A`, `#14269A`, açık `#2346F5`, `#4A64F0`), vurgu turuncu `#FF8A1F` (yazı üstünde koyu turuncu `#C45E07`/`#A84F05`, açık zemin `#FFF3E6`), yeşil `#1FA463`/`#168A52` (zemin `#E8F7EF`), sayfa zemini `#ECEFF7`, kart `#FAFBFF`, kenarlık `#DCE2FF`, mavi açık zeminler `#EEF1FD`/`#E2E8FF`/`#DCE3FA`, metin `#1B2147`, ikincil metin `#4A5280`/`#5A6185`, lacivert üstü metin `#D6DCF2`/`#AEB6D3`.
- Yazı tipi Roboto (400/500/700/900). Başlıklar 900 kalınlık. Kart köşesi 16–20 px, düğmeler hap (999px). Emoji yok, çizgi SVG ikon.
- Logo: mavi geçişli yuvarlak kare içinde beyaz "M" + turuncu "!".
- Ana sayfa sırası: lacivert üst çubuk (logo, menü: YKS turuncu hap, Deneme, 9–12. Sınıf; ara, gece modu, dil TR) → lacivertten maviye geçişli giriş alanı (başlık "Matematiği adım adım, planlı çalış." — öneri, Mustafa değiştirebilir; "Konulara başla" turuncu + "MF Odak'ı indir" düğmeleri; sağda YKS geri sayım kartı) → 4 kart (MF Odak uygulaması mavi dolu, Puan hesaplama, Konu takibin, Denemeler) → "Sınıfına göre konular" 9/10/11/12 kutuları → "Son eklenenler" yazı kartları → yazar kutusu (foto, Mustafa Gökdemir, kısa tanıtım, WhatsApp'tan yaz) → lacivert alt bilgi (Gizlilik politikası, Veri silme, İletişim, Instagram).
- Telefonda: hamburger menü + kaydırmalı hap menü, kartlar 2 sütun, yazılar yatay liste.
- Dil: "öğretmen" kelimesi hiçbir yerde kullanılmaz, "eğitmen" denir. Blog havası veren kelimeler (etiket, arşiv, yazı tarihi, yorum) kullanılmaz.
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

## 4b. Yedekten taşınanlar (3 Aralık)
- Mustafa'nın yedeği geldi; HTML1'den taşındı: konu takip (`mf-takip`, değer `{"<konu adı>":1}` — biçim değişmedi), JSON-LD, Atatürk sözü (`mf-soz-son`), AdSense head betiği, bağlantılar (YKS → `/p/yks.html`, puan → `/p/yks-puan-hesaplama.html`, uygulama → odak.mustafaktoriyel.com, veri silme → odak.mustafaktoriyel.com/veri-silme/, yazar → `/p/mustafa-gokdemir.html`).
- **WhatsApp numarası depodaki `mf-tema.xml`'de BOŞ** (`MF_WA_NUMARA = ''`). Mustafa'ya gönderilen yükleme kopyası (`mf-tema-yukle.xml`, depoda değil) numaralı. Tema değişince yükleme kopyası yeniden üretilir: aynı dosya + tek satır numara (numara eski yedekte ve uygulamanın `js/27-gizlilik.js` dosyasında).
- Taşınmayan, Mustafa'ya sorulan: YKS Sonuç Simülatörü bandı, "Nasıl Çalışmalıyım?" kartı (`/p/nasil-calismaliyim.html`), sağ alttaki yüzen WhatsApp düğmesi.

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

## 7. Sonraki iş: sitede PDF okuyucu (tema bitince)
- Mustafa'nın PDF'leri şu an Drive'da (37 dosya, 200–950 KB, toplam ~20 MB; uzun vadede ~100 MB). Drive yerine kendi okuyucumuz: uygulamadaki PDF okuma + indirme modülü (`js/05-kutuphane.js`, `pdfjs.min.mjs`) kopyalanıp siteye uyarlanacak ve Blogger yazısına gömülecek.
- PDF'ler `odak` deposuna KONMAYACAK (Android paketi bu depodan derleniyor). `site-veri` ya da yeni bir `pdf` deposu + GitHub Pages; istenirse `pdf.mustafaktoriyel.com`.
- Dosyaları Mustafa sohbete ek olarak gönderir, depoya Claude ekler. İlk deneme tek PDF ile (ör. `TYT_Mutlak_Deger_Konu_Ozeti.pdf`).

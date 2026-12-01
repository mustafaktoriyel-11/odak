# MF Odak devir notu (son güncelleme 1 Aralık 2026, öğle)

Yeni bir Claude oturumu buradan devam eder. Mustafa her şeyi **telefondan** yapıyor: yanıtlar kısa, Türkçe, mobil ekrana göre. Şifre, anahtar ve kişisel bilgi bu dosyada yok, olmamalı (depo herkese açık).

## 1. Kısa durum
- Uygulama **MF Odak** · paket `com.mustafaktoriyel.odak` · Capacitor (Android) + PWA (odak.mustafaktoriyel.com). Son sürüm **v319**.
- 🧊 **ÖZELLİK DONDURMA (Mustafa, 1 Aralık): kement son özellikti. Play kapalı testine kadar yeni özellik yok, önerme;** yalnız hata düzeltme + §4'teki kontroller.
- **Uygulama özellik olarak tamam; darboğaz Play yayını.** Play geliştirici hesabının adres doğrulaması bekliyor (aşağıda). Yeni büyük özellik yerine: cihaz kontrolü → Play kapalı test.
- AAB: her `[apk]` etiketli commit'te GitHub Actions derler → https://github.com/mustafaktoriyel-11/odak/releases/download/android-play/mf-odak.aab (yükleme anahtarıyla imzalı; anahtar yalnız Mustafa'da ve GitHub Secrets'ta).
- Test APK (Play dışı, farklı imza; Play sürümünden önce telefondan kaldırılmalı): https://github.com/mustafaktoriyel-11/odak/releases/download/android-test/mf-odak-test.apk

## 2. Çalışma kuralları
- Yeni sürüm: `sw.js` içinde `SURUM 'mf-odak-vNNN'` +1; commit mesajında `[apk]` → derleme. `versionCode = SURUM*1000 + run_number%1000`.
- **Push'u Mustafa onaylar ("Gönder").** Commit sonuna `Co-Authored-By: Claude …` satırı.
- Emoji ikon yok (SVG ikon seti). "Pomodoro" değil "tur / odak turu". Menüye sormadan düğme eklenmez.
- **İş bölümü (Mustafa'nın tercihi, kota için):** Opus plan + ton/tasarım kararı + inceleme; Sonnet mekanik dönüşüm ve görsel denetim; Haiku dökümler/envanter.
- Görsel kontrol: bulut oturumunda `google-chrome --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files --screenshot=… file:///tmp/…html` **çalışıyor** (yerel sunucu yok, file:// harness). Harness'te `css/uygulama.css` + ilgili js bağlanır. Asıl teyit Mustafa'nın telefon/tablet ekran görüntüleri.
- Koç paneli ayrı depo (`mustafaktoriyel-11/koc`), Apps Script v20 (kodu Mustafa'da).

## 3. Play Console süreci
- Hesap kişisel, 29 Kasım'da açıldı; satıcı değil, dağıtım yalnız Türkiye.
- ⏳ **1 Aralık: yeni adres belgesi yüklendi** — basılı (postayla gelen) kredi kartı hesap özeti, ad + adres üstte birlikte, kesim 5 Kasım 2026, renkli fotoğraf, dört köşe görünür. Mustafa adres eşleşmesini ve kabul listesini kontrol etti, "her şey tamam" dedi. **Sonuç bekleniyor.** Onaylanırsa aşağıdaki "Doğrulama geçince" adımlarına geç; reddedilirse gerekçeyi oku, Vodafone faturası yedek plan.
- (Önceki) **Adres doğrulaması reddedildi (30 Kasım):** "belge türü desteklenmiyor". Gönderilen Enpara kart ekstresi (dijital PDF, adres yalnız dipnotta) — **aynısını tekrar gönderme** (deneme hakkı sınırlı). Kimlik sorun değil; faturası yok, kimlik kartında adres yok.
  - **Plan:** Vodafone faturası. Vodafone'daki yanlış adres için Mustafa 30 Kasım'da düzeltme istedi (~3 gün). Fatura gelince: (1) adres ödeme profilindekiyle birebir mi (yalnız posta kodu farkı var), (2) faturayı yazdır, dört köşesi görünen, parlamasız **renkli fotoğraf** çek (tarama/SB filtre yok), (3) Tüm uygulamalar → banner → Kimliği doğrula. **Yüklemeden önce fotoğrafı Claude'a göstermek istiyor.** Ödeme profilini yanlış adrese çevirme.
- Doğrulama geçince sırayla:
  1. Uygulama oluştur (MF Odak, Türkçe, Uygulama, Ücretsiz).
  2. Mağaza girişi: kısa açıklama `Odaklan, süreni ölç, gelişimini gör: YKS ve LGS için çalışma arkadaşın`; uzun açıklama `play/magaza-metni.md`. Görseller Mustafa'nın telefonunda (8 ekran görüntüsü 1080×1920 + özellik grafiği 1024×500), simge `play-ikon-512.png`. İstenirse uzun açıklamaya kitap rafı, yeni kadranlar ve renk temaları eklenir — **iki renkli temalardan kulüp çağrışımıyla söz edilmez** (en fazla "iki renkli temalar").
  3. Uygulama içeriği: gizlilik https://www.mustafaktoriyel.com/p/gizlilik-politikasi.html · reklam yok · kategori Eğitim · hedef yaş 13-15, 16-17, 18+ · veri güvenliği: cihaz kimliği (rastgele C-XXXXXX), uygulama etkinliği, isteğe bağlı koç verileri, soru hata bildirimi; satılmaz, HTTPS, silme e-postayla, hesap yok · izinler INTERNET, POST_NOTIFICATIONS, SCHEDULE_EXACT_ALARM ("zamanlayıcı bitişi"; USE_EXACT_ALARM yok), RECEIVE_BOOT_COMPLETED, WAKE_LOCK, VIBRATE.
  4. Kapalı test kanalı → AAB yükle → Play App Signing: Google'ın anahtarı (varsayılan).
  5. Test kullanıcıları: Google Grubu `mf-odak-test@googlegroups.com` ("MF Odak Beta", herkes katılabilir). Kural: en az 12 testçi, 14 gün kesintisiz (hedef 15-20; güncel kuralı teyit et).
  6. ⚠️ **HATIRLAT:** AAB kapalı teste yüklenip grup eklenince Mustafa'ya hatırlat ve `beta/index.html` içinde `var ACIK = false;` → `true` (commit, `[apk]` olmadan). Beta sayfası https://odak.mustafaktoriyel.com/beta/ şimdi "yakında" gösteriyor; Mustafa linki Instagram'da (mustafaktoriyel) paylaşıyor.

## 4. Telefonda/tablette bakılacaklar (Mustafa'nın geri bildirimi bekleniyor)
- v303–v307: iki renkli temalar gündüz/gece; **Sarı-Lacivert'te gündüz ince sarı çizgiler** (Fibonacci spirali, ilerleme çubuğu) okunuyor mu; Sıkı mod kartı ve Takip başlık ikonları temaya uyuyor mu; tema değişince kitap rafı hemen yeniden boyanıyor mu.
- Kadranlar: Zaman diski 1 dk turda (v302 düzeltmesi), mola (yeşil) ve deneme renkleri, kadran seçici önizlemeleri; tablette büyüme/küçülme geçişi yeni kadranlarla akıcı mı.
- Soru defteri kapağı (v306): yavaş, sonuna kadar görünür açılış.
- Eskiden kalan: v269 tablette ilk başlatma geçişi; kilit ekranı sayacı, sıkı modda kilitli telefonla tur bitişi, 25 dk kilitli turda bildirim, çevrimdışı Yolculuk, pil.
- Diğer açıklar: Apps Script v20 "Yeni sürüm" olarak dağıtıldı mı; Mustafa'nın telefonunda Yolculuk önizleme modu kapatılmalı (Ayarlar → sürüm yazısına 5 dokunuş).

## 5. Renk sistemi (v287–v307) — nasıl çalışır
- `css/uygulama.css` başında üç değişken ailesi: `--m-*` canlı maviler (ana renk, 41 ton), `--z-*` nötr mavi-griler + gece lacivert zeminler (89 ton), `--v-*` turuncu eylem ailesi (22 ton; `--v-*-rgb`, metin için `--vy-*`, turuncu zemin üstü yazı `--v-yazi`).
- Tema kuralları **elle yazılmaz**: `python3 tasarim/renk-temalari.py` (depo kökünde) `:root`'tan üretir. Denetim: `python3 tasarim/renk-denetim.py` (WCAG kontrast, ΔE ayırt edilebilirlik, ikili tablo).
- Seçici: Ayarlar → Renk (`js/20-ayarlar.js` `R` listesi), localStorage `mf-renk`, açılışta index.html 20. satırdaki erken betik sınıfı ekler (regex'e yeni ad eklenmeli). Yeni tema = renk-temalari.py T satırı + R listesi + regex.
- **Tek renkli (10):** Mavi, Lacivert, Mor, Mürdüm, Bordo, Petrol, Zümrüt, Haki, Vizon, Grafit. Turuncu her birinde sabit; Grafit/Vizon nötrleri de griye çevirir.
- **İki renkli (4, `İki renk` satırı):** `sk` Sarı-Kırmızı #A90432/#FDB912 · `sl` Sarı-Lacivert #163962/#FFED00 · `sb` Siyah-Beyaz (gündüz siyah düğme/beyaz yazı, gece beyaz düğme/siyah yazı, nötr gri zeminler) · `bm` Bordo-Mavi #902F2F/#4FBFF0. Kaynak tonlar birebir korunur (Mustafa: "takım renklerinden uzaklaşmayalım"). **Kulüp adı, arma, figür hiçbir yerde (kod yorumu dahil) geçmez** — marka riski; Mustafa'ya bu anlatıldı, kabul etti.
- İki renkli temada kitap rafı, dikey sırtlar, açık kitap şeridi ve soru defterleri de iki rengi alır (raf sırasına göre dönüşümlü ana/vurgu kapak + öteki renkte şerit): `IKILI`, `ikiliRenk`, `renkOf`, `IKS` (js/05-kutuphane.js); `mf-kitap-renk` eşlemesi değişmez; tema değişince `MF_KT_YENILE`. Tek renkli temalarda raf eskisi gibi (her ders kendi rengi) — Mustafa böyle istedi.
- **Bilerek sabit kalanlar:** deneme turuncusu, uyarılar, ödül/rozet, açılış animasyonu, logo glifi, Salon/İzinde/maskot çizimleri, kitap rafı tahtası. İstatistik grafiklerindeki öne çıkan sütun v308'den beri tema vurgusu (`mfVurgu()`, js/02-mantik.js — dosya adı eski mantık testinden kalma). JS'te hâlâ sabit turuncu: İzinde soru şekilleri (22-mantik-ciz.js, sorunun parçası, kalsın), Android bildirim ikon rengi, paylaşım kartı (js/29). JS'teki lacivertler (#141B3F) ve manifest theme_color da sabit.

## 6. Kadranlar (`js/19-kadranlar.js`)
- Seçim (`SECIM`, 3×2 ızgara, her birinde küçük önizleme `mini()`): Dijital · **Zaman diski** `zd` · Birim çember `bc` · Kum saati `ks` · **Fibonacci** `fb` · **Ay evreleri** `ay`.
- Zaman diski: Time Timer tarzı kalan süre dilimi; ölçek süreye uyar (1 dk → saniye etiketleri; 5, 10, 15, 20, 30, 60 dk, sonra 60'ın katları). Fibonacci: 1…21 kareleri, spiral içten dışa, sol altta φ'ye yaklaşan oran (viewBox 300×304, `MF_KD_ORAN`). Ay evreleri: yeni aydan dolunaya, turuncu halka, evre adı + % aydınlık.
- bc/ks her karede, öteki kadranlar saniyede 4 çizim (pil). Geçiş kuralı: animasyon sırasında viewBox/innerHTML değişmez. CSS'te kd-ks seçicilerinin kd-zd/kd-fb/kd-ay karşılıkları var; `14-sayac-katla.js` `kdUzun` = dijital dışı her kadran.
- Önerilip **istenmeyenler:** Güneş saati, Kelime saati, Aruz kalıbı. Yeniden önerme.

## 7. Not defterleri — **1. aşama bitti (v309)**, sırada 2. aşama
- v310: büyüyerek ortaya gelip açılan kapak (`ndAc`, iki yüzlü preserve-3d kapak, `kitapSes(0)`), köşeden kıvrılan sayfa (`ndGit`, yalnız transform) + `sayfaSes()`, sayfa konu başlığı (`m.baslik[n]`, kalemden muaf) ve İçindekiler (n/80'e dokununca; >8'de arama). Telefonda bakılacak: kıvrılma akıcılığı, açılış sonundaki 3:4→1:1.414 şekil geçişi.
- v309'da olan: `Not defterlerim` sekmesi (`data-bol="not"`, `#kt-not-bol`), spiralsiz raf (`ciNot`, `ndHtml`), hazır ders defterleri sanal (`nd-h-<ders>`, `sanal`; ilk çizgide IndexedDB'ye yazılır), yeni defter formu (`#kt-not-sheet`), kayıt `meta` deposunda `tip:'not'` (`kagit`, `sayfa`, `not`), görüntüleyici `gorAc` → `notDefterAc`/`notOlcek` (CSS kâğıt), `ndGit` sayfa çevirme + atlama kutusu + kaydırma, 80. sayfada Yeni cilt, yedekte var; `dosyalar()` defterleri dışlar.
- Telefonda bakılacak: kalem kaldırılınca hemen › dokunuşu yutuluyor mu; kaydırma/yakınlaştırma; okuma süresi sorusu defterlerde de çıkıyor (istenirse kapat).
- Eksik (2. aşama): yeniden adlandır/sil (`⋯` yok), ders kapak tasarımları, sayfa küçük resimleri, PDF, tablette çift sayfa.

### İlk plan (1 Aralık)
Amaç: dosya yüklemeden, doğrudan **elle not alınan** defterler. Mustafa yüz yüze özel derste öğrencinin tabletinde de kullanacak (gizli anahtar/öğretmen kilidi fikri bunun yerine bırakıldı).
- **Yer:** Kütüphane'de üçüncü sekme → `Soru defterim · Not defterlerim · Dosyalarım`. Menüye/Çalışma ekranına düğme eklenmez.
- **Görünüm:** klasik defter (spiral **yok**, soru defterlerinden net ayrışsın: onlar üstten spiralli). Kapak tasarımları yapılacak (ders başına uygun kapak; iki renkli temalarda temanın iki rengi, kitap rafındaki gibi). Sayfalarda logo vs. **yok**.
- **Kâğıt:** kareli / çizgili / çizgisiz seçeneği (defter oluşturulurken).
- **Sayfalar:** sabit **80 sayfa**, **çevirmeli** (sağdan sola; tablette istenirse iki sayfa yan yana). Yalnız dolu sayfalar saklanır. 80 sayfa gezinmesi için sayfa numarası + hızlı atlama/küçük resimler gerekecek. Defter dolunca "yeni defter (2. cilt)" önerisi.
- **Kalem doğrudan deftere bağlı:** defter açılınca kalem hazır (mevcut kalem: kama kalınlık, şekiller, mühürler, KaTeX işaretleri, silgi; `kt-ciz-*`, js/05-kutuphane.js).
- **Dışarıdan dosya yükleme yok.** Klavye ile yazı (metin kutusu) **sonraki aşama**.
- **İçerik başlangıcı:** öğrencinin sınıf/alan derslerinin her birinden birer defter hazır gelir (`sinifDersler()`; boşlar soluk görünür, ilk çizgiye kadar hiçbir şey saklanmaz); öğrenci istediği adla yeni defter oluşturabilir (ad, kâğıt türü, kapak).
- **PDF olarak indirilebilir/paylaşılabilir** (sayfa görüntülerinden basit PDF; kütüphane yoksa elle yazılmış küçük PDF üretici yeterli).
- **Yedekleme:** defterler "Yedek al"a girmeli.
- Öneri aşamalar: (1) sekme + defter rafı + oluşturma + kâğıt türleri + çevirmeli sayfa + kalem + kayıt + yedek; (2) kapak tasarımları, sayfa küçük resimleri/atlama, PDF, yeniden adlandır/sil; (3) klavye metin kutusu. İş bölümü: Opus tasarım/inceleme, Sonnet uygulama, Haiku döküm.

## 7b. v312: el yazısı başlık + kement (dallar birleştirildi)
- **El yazısı (ML Kit Digital Ink, "tr"):** yerel eklenti `android-ayar/java/MfElYazisi.java` (`durum`/`indir`/`tani`), MainActivity'de `registerPlugin`; Gradle bağımlılığı workflow'da (`digital-ink-recognition:18.1.0`). Yalnız Android uygulamasında, yalnız kalem (`pointerType==='pen'`) ile, kalem modunda başlık şeridine yazınca ~0,9 sn sonra 3 aday (`ey*` fonksiyonları, `EYH` durum). Model açılıştan 15 sn sonra **sormadan** indirilir (Mustafa: 20 MB küçük); başarısızsa şeride yazınca "Şimdi indir". Web'de değişiklik yok. Ücretsiz, cihazda; Veri güvenliği formunu etkilemez.
- **Kement "Seç" aracı** (`data-a="e"`): çevresini çiz → çerçeve + köşe tutamaçları; taşı, orantılı büyüt (0,2–5), Kopyala, Sil; her işlem tek geri al (`{tur:'sec',n,snap}`); `secTemizle()` araç/sayfa/zoom/kapatmada. `.lx-i` simgeleri artık ince hat (önceden dolu görünüyordu).
- Telefonda bakılacak: el yazısı Türkçe isabeti (ğ ş ı), kementin PDF/resim üstünde çalışması, parmakla telefonda seçim.

## 7c. v313–v319 (1 Aralık öğleden sonra)
- v313 el yazısı kapasitif kalem/parmakla da (kalem modunda, kalem algılanmamış cihazda) · v314 sayfalarda yazılı **İçindekiler** düğmesi (sağ alt) · v315 kâğıt çizgileri `--m-1e3bd6-rgb` tema renginde, iki renkli temada kenar çizgisi `--nd-kenar` vurgu renginde; Seç çerçevesi tema renginde · v316 Seç'ten sonra canlı kalemin kesikli çizilmesi düzeltildi (`ustKur` → `setLineDash([])`) · v317 sekme sırası **Dosyalarım · Not defterlerim · Soru defterim**, yeni kullanıcıda varsayılan Not defterlerim (`mf-kut-son-ders` varsa soru) · v318 kapaklar **kumaş bant** (V3; ad `trBuyuk()` ile Türkçe büyük harf) + **mıknatıslı kapama dili** (`.nd-klips`; açılışta kalkar, sağ kenarda devrilir, `klipsSes`) · v319 kapak açılış sesi `kapakSes()`.
- Mustafa telefonda kontrol edecek (1 Aralık akşamı): kapak dili animasyonu gerçek hızda, kapak sesi seviyesi/tınısı, uzun sayfa sayısı ("27 SAYFA") kapakta, el yazısı Türkçe isabeti, tema renkli çizgiler.

## 8. Geçmiş özet
- v264–269 sayaç büyüme/küçülme geçişi (telefon CSS+FLIP, tablet ölçüm + Web Animations); kitap rafı.
- v270–286 kadran geçiş düzeltmesi, kitap içi dikey raf, soru defterleri, Salon Ödüller köşesi + müzik, kalem şekil/mühür araçları, kapak simgeleri.
- v287–298 vurgu rengi sistemi, 10 renk, yeni logo glifi.
- v299–302 yeni kadranlar · v303–304 iki renkli temalar + turuncunun temaya bağlanması · v305 kadran önizlemeleri · v306 defter kapağı açılışı · v307 iki renkli kitap/defter kapakları · v308 istatistik grafiği vurgu sütunu temaya bağlandı; iki renkli temada raf, dikey sırtlar ve defterler her biri kendi sırasına göre dönüşümlü (`renkOf(ad,sira)`, `DFS`) — yan yana aynı renk gelmez; aynı ders görünümler arasında farklı renkte olabilir (bilinçli).

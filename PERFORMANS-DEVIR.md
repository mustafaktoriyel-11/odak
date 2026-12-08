# MF Odak: performans denetimi devir notu (8 Aralık 2026)

Yeni bir Claude oturumu bu notla başlar. Amaç: Lex Odak'ta 7–8 Aralık'ta yapılan **cihaz üstü ölçümle performans taramasını** MF Odak'a taşımak: sayfalar arası geçiş, sayaç düğmeleri (Başlat/Duraklat) ve kaydırma takılmalarını ölçüp azaltmak. Kuralların hepsi için önce `PLAY-DEVIR.md` §2'yi oku (push'u Mustafa onaylar, "dur" deyince durulur, alt ajan iş bölümü).

## 0) Bağlam ve dikkat
- **MF Odak Play'de kapalı testte (14 gün).** Her yeni AAB test kullanıcılarına gider. Performans düzeltmelerini **topla, az sayıda sürümle** gönder. Test APK'sıyla (Play dışı) ölç, Play'e yalnız doğrulanmış toplu sürüm yükle. Görünüm değişmemeli; özellik dondurması sürüyor (yalnız hata/performans).
- Mustafa'nın cihazları: **Galaxy J8 (SM-J810F, Android 10)**, en zayıf cihaz ve ölçütümüz; **Galaxy A35 (SM-A356E, Android 17)**; **tablet SM-X406B (Android 16, 1408x880)**. Rapordaki "Android 10; K" Chrome'un kısaltılmış kullanıcı aracısıdır, cihaz sürümü değildir.
- **Telefonda ölç, masaüstüne güvenme.** Masaüstü Playwright GPU sorunlarını göstermez. CPU 6x yavaşlatma J8'in JS yükünü iyi taklit eder.
- **Ekranda aynı anda tutulan büyük doku sayısını artıran her "düzeltme" telefonda kötüleştirir** (Lex tapınağı dersi). Çözüm hep yükü azaltmak.
- Bir APK'da tek riskli değişiklik. Her ölçüm turu: rapor → değişiklik → yeni rapor.

## 1) Adım 1: Ölçüm aracını taşı
- Kaynak: Lex Odak deposu `js/28-olcum.js` (github.com/mustafaktoriyel-11/lexodak). Kayıt: her geçiş için ilk kare, en uzun kare, 34/50 ms üstü kare sayısı, uzun görevler (PerformanceObserver longtask) ve adı verilmiş işlerin süreleri (`LEX_OLC_IS(ad,t0)`). Rapor son 48 geçişi tutar ve panoya kopyalanır.
- Lex'te kaydedilen geçiş türleri:
  - `düğme` / `kaydırma`: body `s-*` sınıf değişimiyle sekme geçişi.
  - `oda`: tapınak (MF'de yok).
  - `sayaç`: `#pm-basla` / `#pm-sifir` tıklamaları; capture dinleyici, basılan düğmenin önceki ve sonraki yazısı.
- MF'ye uyarlama:
  - Global adları `MF_OLC_*` yap.
  - MF'nin sayfa sınıflarını ve sayaç düğme kimliklerini `js/01-sayac.js` ve `index.html`'den bul.
  - Ölçülecek işleri `function X(){...}` → `X0` + ölçen sarmalayıcı ile işaretle (Lex'teki desen: `function guncelle(){var _t=performance.now();try{return guncelle0.apply(this,arguments);}finally{if(window.LEX_OLC_IS)LEX_OLC_IS('sayaç katlama',_t);}}`). İlk adaylar:
    - `14-sayac-katla.js`: `guncelle`, mini sayaç.
    - `08-tablet.js`: sığdırma ve çizim.
    - `05-kutuphane.js`: raf çizimi ve başlık sığdırma.
    - `01-sayac.js`: `hazirla` / sayfa geçişi.
- Ayarlar'da **"Performans raporunu kopyala"** düğmesi yalnız Deneme modunda görünür. Lex'te Deneme modu sürüm yazısına 11 dokunuşla açılıyor (`10-bildirim.js`).
- **MF'de sürüm yazısına 5 dokunuş zaten Yolculuk önizleme modunu açıyor** (`20-ayarlar.js:21–24`). Çakışmasın: Deneme modunu ayrı bir hareketle aç. Seçenekler: 11 dokunuş (5'te önizleme tetiklenmeden sayaç devam etmeli) ya da sürüm yazısına uzun basma. Mustafa'ya sor.
- Lex'teki rapor biçimini aynen kullan ki karşılaştırılabilsin (sütunlar: tür önce→sonra | ilk kare | en uzun kare | 34ms+/50ms+ | uzun görev sayı (toplam/en uzun) | ölçülen işler).

## 2) Adım 2: Lex'te işe yarayan düzeltmeler (MF'de aynı kod ailesi var, önce ölç sonra uygula)
MF'deki `14-sayac-katla.js` (katla, `LV_FARK`/`LV_ONZ`) ve `02-mantik.js` (`onizleKur`, kaydırma önizlemesi) Lex'tekilerin atası. Lex'te bulunan sorunların çoğu muhtemelen MF'de de var.

| Lex sorunu (J8, 6x) | Sebep | Lex çözümü (dosya) | Kazanç |
|---|---|---|---|
| Sayaç her saniye DOM yazıyor (76 değişiklik kaydı/sn) | `ciz()` her tikte innerHTML/textContent/attribute yazıyor, MutationObserver'ları uyandırıyor | değişmeyeni yazma: `yT/yA/yS` yardımcıları, `pm-domates` innerHTML önbelleği, kadran `d` karşılaştırması (`03-cekirdek.js`, `13-kadran.js`) | 76 → 9 kayıt/sn |
| Belge düzeyi non-passive touchmove hep bağlı | kaydırmayı yavaşlatır | yalnız kart/sheet açıkken bağla (`05-olcu.js` `uygula()`) | — |
| Başlat/Duraklat'ta donma 150–200 ms | asıl maliyet stil hesaplaması: `body` sınıf değişimleri (`oe-olc`, `lv-odak`) her basışta 7–9 belge çapında stil hesabı | katlanan öğelerin yüksekliklerini boşta ölçüp önbellekle, tek turda toplu ölç-yaz (`toplu`), yerleşim yerine stil zorlaması, maskot innerHTML yalnız değişince (`17-sayac-katla.js`) | duraklat katlama 107–135 → 31–35 ms |
| Sekmeye dönüşte sayaç katlama 173 ms | `katla()` öğe başına ölç-yaz-ölç; `olc()` her dönüşte `innerHeight` okuyor | `katla1`+`toplu`; anında modda ölçüm yok; `olc` pencere boyutu değişmedikçe ölçmez (resize/orientation/fonts loadingdone sıfırlar) | 166–192 → 113–121 ms |
| Sayaç çalışırken kaydırmada 150–180 ms uzun görev | `LV_FARK`/`LV_ONZ` her kaydırmada yeniden ölçüyor; commit'te `oe-olc` kaldırılırken senkron stil zorlaması | sonuçları anahtarla önbellekle (cg + pencere + body sınıfları), `oe-olc`'yi iki rAF sonra kaldır, `onizleKur`'da `getComputedStyle` okumasını sona al | katlama 28–72 → 1–6 ms |
| Takip sekmesi hazırlığı 137 ms | `kay()` çizim başına ~40 kez JSON.parse; `ciz2` aynı veriyle iki kez çiziyor | ayrıştırılmış kayıt önbelleği, imza aynıysa yeniden çizme (`03-cekirdek.js`) | 263 → 63 ms |
| Kütüphane ilk giriş 320–644 ms | kitap adı sığdırma ikili aramada her adımda yerleşim | sonuçları localStorage'da sakla (anahtar: yazı tipi parmak izi + DPR + genişlik + tema), genişlikleri tek geçişte oku sonra yaz (`12-kutuphane.js` `kbSigdir`) | 644 → 192 ms |
| Görünmeyen animasyon | üstteki tam ekran katman açıkken alttaki canvas kar çizmeye devam ediyor | katman açıkken rAF döngüsünü durdur | ~3500 drawImage/sn → 0 |

- Uygulamadan önce her maddeyi MF'de ölçümle doğrula. Kodlar benzer ama birebir değil.
- **Görsel doğrulama şart:** gündüz/gece, önce/sonra piksel karşılaştırması (PIL ImageChops). Sayaç zıplamasın: `#pm-saat` konumu kaydırma sırasında sabit kalmalı (Lex v297 dersi).

## 3) Önerilen yürütme (kota dostu)
1. **Haiku (salt okunur):** MF'de sürekli çalışan döngüler, her saniye DOM yazan yerler, body sınıf değişimleri, MutationObserver'lar, non-passive dinleyiciler. Lex'teki tarama istemleri aynen kullanılabilir.
2. **Opus:** ölçüm aracını taşır, test APK'sı çıkarır (Play'e değil). Mustafa J8'de tur atar: sayaçla Başlat/Duraklat, sayaç çalışırken sekmeler arası kaydırma, Kütüphane, Takip. Raporu yapıştırır.
3. **Sonnet:** en pahalı 1–2 maddeyi CPU 6x (411x774 @1.75, mobil+dokunmatik) altında ölçüp düzeltir. Gerçek kaydırma CDP `Input.dispatchTouchEvent` ile yapılmalı; düğme tıklaması kaydırma önizlemesini tetiklemez. "Önce" ölçümü için `git stash` kullanma: `git show HEAD:dosya` + Playwright `page.route`.
4. Mustafa yeni raporla doğrular. Toplu ve doğrulanmış sürüm Play kapalı testine gider (Mustafa onayıyla).

## 4) Test düzeni
- Bulut oturumunda `python3 -m http.server` + Playwright (python) + `/usr/bin/google-chrome --no-sandbox` çalışıyor (`PLAY-DEVIR.md`'deki file:// harness da var).
- CPU yavaşlatma: CDP `Emulation.setCPUThrottlingRate {rate:6}`.
- Deneme modu ve veri: `localStorage` ile tohumla (boş profil maliyeti gizler; Lex'te 400 günlük kayıt, plan ve geçmiş tohumlandı).

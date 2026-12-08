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

## 5) Durum (8 Aralık 2026, v343–v344)
- **v343:** ölçüm aracı `js/32-olcum.js` (Lex 28-olcum'un MF uyarlaması; anahtar `mf-olcum`, globaller `MF_OLC_*`). Ayarlar'da sürüm yazısına **5 dokunuş Yolculuk önizlemesiyle birlikte ölçümü de açar/kapatır** (Mustafa'nın kararı); rapor düğmesi `#ay-rapor`. Ölçüm Chrome'da siteden yapılıyor (yedek geri yüklenerek; önbellek sorunu olursa gizli sekme). Play sürümü kurulu olduğu için Play dışı APK kullanılmıyor; uygulama içi doğrulama gerekirse Play **dahili test**.
- **J8 ilk raporu (v343):** Kütüphane başlık sığdırma 191–534 ms + raf çizimi 235–618; Başlat/Duraklat'ta sayaç katlama 108–250, sayaç çizimi 15–76; Takip→Yolculuk en uzun kare 869 ms (ölçülmeyen: gözlemciler + stil hesabı).
- **v344 düzeltmeleri** (hepsi 6x yavaşlatmada önce/sonra ölçüldü, 116 ekran görüntüsü çifti + ~340 DOM metni karşılaştırması fark vermedi):
  - `05-kutuphane.js`: kbSigdir sonuçları `mf-kb-olcu` localStorage önbelleği (yazı tipi parmak izi + DPR + sürüm), tek geçiş ölç-yaz, `KB_SON` hızlı çıkış; `rafCiz` HTML aynıysa yeniden kurmaz. 2.+ giriş sığdırma ≈0 ms.
  - `14-sayac-katla.js`: yükseklik önbelleği, `katla1`+`toplu`, `olc()` pencere/kadran anahtarı değişmedikçe ölçmez, `--omS` gidip gelmesi bitti, `oe-olc` iki kare sonra. Katlama Başlat 235→~90, Duraklat 160–275→25–40 ms.
  - `01-sayac.js ciz0` + `19-kadranlar.js`: değişmeyeni yazma (`yT/yA/yS`), `MF_KADRAN` yalnız durum değişince, `bugunDk` yalnız metin değişince. Sayaç çalışırken DOM değişikliği 81→7/sn.
  - `31-kilit.js`: MutationObserver kayıtları süzülüyor; denetim geçiş başına 7–11→0 kez. ⚠️ **Yeni bir tam ekran katman eklenirse `KAPLAMA`/`TAM` yanında `OLASI` ve `ESKI` listelerine de eklenmeli**, yoksa kilit o katmanda tetiklenmez.
  - `08-tablet.js`: `yolYaz` girdi imzası aynıysa harita yeniden kurulmaz (100–197→3–14 ms). `18-izinde.js`: html sınıf MO SVG değişmediyse yazmaz.
  - Yeni ölçüm etiketleri: kilit denetimi, çalışma haritası, yolculuk haritası, yolculuk girişi.
- **Sıradakiler (ölçümle doğrula):** (1) **tablette sayaç katlama hâlâ yüksek** (Başlat 344, Duraklat→Devam ~190 ms; ≥760 px FLIP yolu dokunulmadı); (2) Yolculuk ilk girişi ~380 ms (`18-izinde.js` cizGiris/haritaKur/kamSinir zorunlu yerleşim, KaTeX); (3) Kütüphane oturumdaki ilk giriş 150–300 ms (soğuk ölçüm); (4) Başlat ilk basışta ses hazırlığı (`waHazir/zilHazir`) ~15–20 ms; (5) `ciSoru`/`ciNot` her girişte yeniden kurulum 10–25 ms (kapak animasyonu kalıntısı riski).
- **J8 v344 raporu:** Kütüphane raf 96–149 ms (v343: 235–618), sığdırma 70–125 (önbellek tutmadı), sayaç katlama 36–172 (108–250), Takip→Yolculuk en uzun kare 869→167–401. 34ms+ kare artışı gerileme değil: v343 turu yalnız dijital kadranla, v344 turu ks/bc ile atıldı (aynı kadranda v344 ≤ v343; ks `cizKs` ve bc `cizBc` kare başına SVG çiziyor → ağır kadranlar ayrı madde).
- **v345:** sığdırma önbelleği `document.fonts.status==='loaded'` koşuluna takılıyordu (KaTeX/pdf.js FontFace yüklenirken 'loading'); `kbYaziHazir` artık başlığın kendi yazı tipini `document.fonts.check` ile denetliyor. J8'de doğrulanacak.
- **v346:** rapora cihaz üstü "Teşhis:" bölümü (`MF_OLC_NOT`; sığdırma ve katlama satırları). J8'de: sığdırma önbelleği çalışıyor (hızlı=evet), ama 100+ ms değerler `innerWidth` okumasının Kütüphane'nin bekleyen stil/yerleşimini zorlamasıydı; katlama önbelleği gezintiden sonra her basışta "içerik" ile düşüyordu (kapanış ölçümü 128–133 ms).
- **v347:** `05-kutuphane.js` `KB_VW` (innerWidth önbelleği; hızlı yolda zorunlu yerleşim yok, etiket dürüst). `14-sayac-katla.js` `etki(r)` süzgeci: aynı değerin yeniden yazılması (08-tablet `ciz()` 30 sn'de `#tb-hafta/#tb-bugun`, 07-sinif-sinav `kartGuncelle()` 60 sn'de `#sn-say`), aria/title/role ve isEqualNode-eşit childList önbelleği düşürmüyor; sekme dönüşünde ve yeni sayfa çocuğunda boşta yeniden ölçüm; telefonda yalnız yükseklik değişen resize düşürmüyor. Teşhis satırı ilk tetikleyen öğeyi yazar (`içerik(#tb-hafta)`).
- **Sıradaki adaylar:** Kütüphane girişinde ~1200 öğe stil hesabı (aday: `.kt-raf` container-type + `.kt-hucre` content-visibility, cihazda dene); `ciSoru`/`ciNot` görünmezken innerHTML yazımı; ekranda olmayan maskot göz animasyonu (`g.izm-goz`, css/uygulama.css:2118) girişte ~774 stil geçersizleştirmesi; `sayfa()` içindeki `scrollTo(0,0)` zorunlu yerleşimi (01-sayac.js:833).
- **J8 v347 raporu:** Kütüphane ilk girişten sonra sığdırma 0–3, raf 7–22 ms (tema değişince bir kez ~144, meşru). Katlama çoğunlukla geçerli; kalan düşmeler `#pm-sinav disabled` (01-sayac.js ciz0, deneme kipinde ilk Başlat) ve kaydırma önizlemesinin (`MF_ODAK_ONIZLE*`) kendi geçici sınıf/stil yazımları. Tek seferlik: Yolculuk→Takip kaydırmasında 2 sn donma (ilk kare 1373, en uzun kare 2005 ms, JS uzun görev yalnız 423 ms → büyük ihtimalle GPU/görsel/bellek); tekrarlarsa ayrı madde.
- **v348:** `14-sayac-katla.js` izlenen öğelerde (pm-sinav, sn-say, pm-siki, pm-sik-bas; ilk değişen öğe de listeye girer) attribute/sınıf değişimi önbelleği hemen düşürmez, açılmadan önce hesaplanmış yerleşim stili prime anındaki görüntüyle karşılaştırılır (`snAl`/`dogrula`); önizleme işlevleri kendi yazımlarını `takeRecords` ile atar, önce bekleyen yabancı kayıtları işler (`ozOnce`). Laboratuvarda geçersiz basış 9→2 (kalan: tema), kapanış ölçümü toplamı 850→332 ms.
- **J8 v348 raporu (tur KAPANDI, 8 Aralık akşamı):** katlama önbelleği kaydırmalı gezintiden sonra da tüm basışlarda geçerli (yalnız kadran/tema değişiminde meşru düşme); Kütüphane sığdırma 0–2, raf 7–28 ms; Yolculuk girişi 103–128 ms; 2 sn donma tekrarlanmadı (en uzun kare ≤451 ms). Kalan katlama maliyeti tarayıcı stil hesabı (~30–58 ms). Mustafa'nın kararıyla performans turu kapandı; v348 AAB'si Play kapalı testine gidecek. Sonraya kalanlar yukarıdaki "Sıradaki adaylar" listesinde + tablet yolu (≥760 px FLIP) doğrulanmadı.
- **A35 v348:** Kütüphane sığdırma 0–1 (ilk 89), raf 2–10, katlama 9–48 ms, geçişlerin çoğunda uzun görev yok. **Tablet v348 (1408x706):** Kütüphane raf 4–24 ms (teşhiste `rafW=?`, `KB_OLCU=0`: tablette sığdırma önbelleği hiç dolmuyor ama maliyet zaten küçük, bakılabilir); sayaç katlama FLIP yolu Başlat'ta 66–113, Duraklat'ta ~34 ms (`tablet` adımı); tablette `header.ust` değişimi önbelleği düşürüyor (FLIP yolu önbelleği kullanmadığı için etkisiz). Tabletteki sıradaki iş: FLIP adımını azaltmak.

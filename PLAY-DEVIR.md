# MF Odak devir notu (son güncelleme 1 Aralık 2026, gece)

Bu not, Play Console sürecini başka bir Claude oturumunda sürdürmek için. Mustafa her şeyi **telefondan** yapıyor: adımlar kısa, Türkçe, mobil ekrana göre olmalı. Şifre, anahtar ve kişisel bilgi bu dosyada yok, olmamalı (depo herkese açık).

## Durum
- Uygulama: **MF Odak** · paket `com.mustafaktoriyel.odak` · Capacitor (Android) + PWA (odak.mustafaktoriyel.com). Son sürüm **v307** (`sw.js` → `SURUM`).
- **AAB hazır:** her `[apk]` etiketli commit'te GitHub Actions derler. Play'e yüklenecek dosya:
  https://github.com/mustafaktoriyel-11/odak/releases/download/android-play/mf-odak.aab
  (yükleme anahtarıyla imzalı; anahtar ve şifreleri yalnız Mustafa'da ve GitHub Secrets'ta).
- **Play geliştirici hesabı:** kişisel, 29 Kasım'da açıldı. Satıcı değil, dağıtım yalnız Türkiye.
- ⏸️ **BEKLEMEDE — adres doğrulaması reddedildi (30 Kasım):** "Adres belgesi: gönderdiğiniz belge türü desteklenmiyor". Kimlik sorun değil.
  - Gönderilen: Enpara kredi kartı ekstresi (dijital PDF). Sebep (Play Console yapay zekâ desteği de doğruladı): adres yalnızca sayfa altındaki dipnotta, üstte adla birlikte değil + dijital PDF. Enpara başka biçim vermiyor; aynı belgeyi tekrar gönderme (deneme hakkı sınırlı).
  - Fatura yok; Türk kimlik kartında adres yok.
  - **Plan:** Vodafone faturası. Vodafone adresi yanlış kayıtlıydı (var olmayan bir ilçe); Mustafa 30 Kasım'da düzeltme talep etti, düzeltilmiş fatura ~3 gün içinde kesilecek. Fatura gelince: (1) adres, ödeme profilindeki adresle birebir aynı mı kontrol et (Mustafa yalnız posta kodu eklemiş, gerisi aynı), (2) **PDF yükleme**: faturayı yazdır (siyah-beyaz olur), dört köşesi görünen, parlamasız **renkli fotoğraf** çek (belge tarama/SB filtre yok), (3) Tüm uygulamalar → banner → Kimliği doğrula ile yükle. Yüklemeden önce fotoğrafı Claude'a gösterip kontrol ettirmek istiyor.
  - Ödeme profilini yanlış (Vodafone'daki) adrese çevirmek önerilmedi — gerçek adres kalmalı.
- Test APK (Play dışı, farklı imza; Play sürümünden önce kaldırılmalı): https://github.com/mustafaktoriyel-11/odak/releases/download/android-test/mf-odak-test.apk

## Sıradaki adımlar (doğrulama geçince)
1. Play Console → **Uygulama oluştur** (ad MF Odak, Türkçe, Uygulama, Ücretsiz).
2. **Mağaza girişi — HAZIR:**
   - Kısa açıklama (70 kr.): `Odaklan, süreni ölç, gelişimini gör: YKS ve LGS için çalışma arkadaşın`
   - Uzun açıklama (~2.170 kr.) `play/magaza-metni.md` dosyasında (bölümler: Odaklan süreni ölç / Gelişimini gör / Haftalık programın hazır / YKS ve LGS puanını hesapla / Kütüphanen cebinde kalemle çöz / Matematiğin İzinde 22 durak / Koçun çalışmanı görsün / Ayrıca: reklam yok, hesap yok, çevrimdışı, gece modu). v266+ ile Kütüphane'ye "ders kitaplarından oluşan raf" eklenebilir.
   - Görseller Mustafa'nın telefonunda hazır: 8 ekran görüntüsü 1080×1920 (sıra: Odaklan süreni ölç → Her gün 5 soru dünya turu → Koçun çalışmanı görsün → 22 durakta büyük matematikçiler → Kütüphanen cebinde kalemle çöz → YKS ve LGS puanını hesapla → Gelişimini gör → Haftalık programın hazır), özellik grafiği 1024×500. Simge: `play-ikon-512.png` (512×512, 44 KB).
3. **Uygulama içeriği formları:**
   - Gizlilik politikası: https://www.mustafaktoriyel.com/p/gizlilik-politikasi.html
   - Reklam: **yok**. Kategori: **Eğitim**. Hedef yaş: **13-15, 16-17, 18+** (Families programına girilmez).
   - Veri güvenliği: toplanan = cihaz kimliği (rastgele C-XXXXXX), uygulama etkinliği (açılış, sınıf düzeyi), isteğe bağlı koç takibi verileri (çalışma süreleri, deneme netleri), soru hatası bildirimi. Satılmaz, reklamda kullanılmaz, aktarımda şifreli (HTTPS), silme talebi e-postayla. Hesap yok.
   - İzinler: INTERNET, POST_NOTIFICATIONS, SCHEDULE_EXACT_ALARM (beyan gerekirse: "zamanlayıcı/alarm bitişi"; `USE_EXACT_ALARM` **kullanılmıyor**), RECEIVE_BOOT_COMPLETED, WAKE_LOCK, VIBRATE.
4. **Kapalı test** kanalı → AAB'yi yükle → **Play App Signing: Google'ın ürettiği anahtar** (varsayılan).
5. Test kullanıcıları: **Google Grubu** `mf-odak-test@googlegroups.com` (30 Kasım'da kuruldu, adı "MF Odak Beta", herkes katılabilir) listeye eklenir; e-posta toplanmaz. Kişisel hesaplarda kural: **en az 12 test kullanıcısı, 14 gün kesintisiz** (hedef 15-20). Güncel kuralı Play Console yardımından teyit et.
6. **Beta sayfası hazır:** https://odak.mustafaktoriyel.com/beta/ (`beta/index.html`). Mustafa bu linki Instagram (mustafaktoriyel) ve tanıdıklarıyla şimdiden paylaşıyor; şu an "Kontenjan çok yakında açılıyor" gösteriyor. Instagram içi tarayıcıdan Chrome'a geçirir, iPhone'a web sürümünü önerir.
   - ⚠️ **HATIRLAT:** AAB kapalı teste yüklenip Google Grubu (`mf-odak-test`) teste eklenince Mustafa'ya hatırlat ve `beta/index.html` içinde `var ACIK = false;` → `true` yap (commit, `[apk]` olmadan). Grup adı farklıysa `GRUP` sabitini de güncelle.

## Çalışma kuralları
- Yeni sürüm: `sw.js` içindeki `SURUM 'mf-odak-vNNN'` +1; commit mesajında `[apk]` → derleme. `versionCode = SURUM*1000 + run_number%1000`.
- Push'u Mustafa onaylar ("Gönder"). Commit sonuna: `Co-Authored-By: Claude …`.
- Uygulamada emoji ikon yok (SVG ikon seti), "pomodoro" yerine "tur / odak turu". Menüye sormadan düğme eklenmez.
- Koç paneli ayrı depoda (`mustafaktoriyel-11/koc`), Apps Script v20 (kodu Mustafa'da; şifre yalnız Apps Script'in 2. satırında).

## Uygulamada 30 Kasım'da yapılanlar (v264–v269)
- **Sayaç büyüme/küçülme geçişi** Lex Odak ile aynı akışa getirildi (620 ms, `cubic-bezier(.22,.8,.26,1)`, hafif mod kaldırıldı). Telefon: CSS geçişi + FLIP. **Tablet (≥760px):** son yerleşim bir kez gizli ölçülür (`oe-olc`), kadran svg/etiket ve düğmeler Web Animations ile **eşit X/Y ölçekle** oynar, gerçek yerleşim sonda tek seferde; geçişte kadran 4 fps çizilir. Kadranlarda geçiş sırasında viewBox/innerHTML değişmez (rakam boyu `--kzk/--kzy` CSS transform). Dosyalar: `js/14-sayac-katla.js`, `js/19-kadranlar.js`, `css/uygulama.css`.
  - Mustafa: telefonda iyi. Tablette v265 akıcılık iyi; v267 "durup biraz daha büyüme" düzeltildi; v269 ilk başlatmada rakam esnemesi düzeltildi. **v269 tablette henüz teyit edilmedi** (uygulamayı kapat-aç → ilk başlatma; kapanış/Duraklat da). Olası kalan: tablette geçiş sonunda düğme yazısında ~%5 sıçrama, başlatırken kısa ölçüm duraksaması.
- **Kütüphane kitap rafı** (v266, v268): her ders bir kitap (kapak açılma animasyonu + ses, ders görünümü, geri tuşu rafa döner, arama düz liste), renk kalıcı (`mf-kitap-renk`). Raf öğrencinin sınıf/alanına göre (`MF_SINIF()`: 5-7, 8 LGS (+İnkılap Tarihi), 9-10, 11-12/Mezun SAY/EA/SÖZ/DİL); dosyalı dersler her zaman görünür. Her kapakta derse uygun SVG çizgi çizim. Mustafa "gönder, gerekirse revize ederiz" dedi; çizimlerle ilgili geri bildirim bekleniyor.

## Açık kalanlar (Play'den bağımsız, takip et)
- Apps Script v20'nin "Yeni sürüm" olarak dağıtıldığını teyit et (panelde "En çok bildirilen sorular").
- Mustafa'nın telefonunda Yolculuk önizleme modunu kapat (Ayarlar → sürüm yazısına 5 dokunuş).
- Gerçek cihazda bakılacaklar: kilit ekranı sayacı, sıkı modda kilitli telefonla tur bitişi, 25 dk kilitli turda "süre doldu" bildirimi, çevrimdışı Yolculuk, pil.

## Vurgu rengi (1 Aralık, v287–v289)
- **Yapıldı:** css/uygulama.css başında `:root{--m-<varsayılan-hex>:…}`: canlı mavi tonlar (41 ton, ~580 yer) değişken. Gri-mavi nötrler ve gece lacivert zeminleri (#141B3F, #1A2142, #232B52, #2F3970, #3A4BA0…) **değişken değil**.
- Temalar: `html.mf-renk-mor|zumrut|bordo{…}` + gece karşılıkları `html.mf-gece.mf-renk-mor|bordo{…}` (canlı orta tonlar yumuşatıldı). localStorage `mf-renk`, index.html 20. satırdaki erken betik sınıfı açılışta ekler. Seçici: Ayarlar → Renk (`js/20-ayarlar.js` sonu, `R` listesi).
- Açık mavi-gri zeminler de (v291, 24 ton) değişken. Tüm tema kuralları `tasarim/renk-temalari.py` ile :root'tan yeniden üretilir (depo kökünde çalıştır).
- Ton üretimi: mor = 33° ton kaydırma; zümrüt (ton 158°) ve bordo (343°) = **maviyle aynı bağıl parlaklık** korunarak (kontrast mavidekiyle aynı). Ana tonlar: mor #661ED6, zümrüt #125D41, bordo #992143.
- Başlık logosu (v293): kutusuz özgün glif `img/logo-glif.png` (beyaz M + turuncu !, `tasarim/ikon/glyph.png`ten), her temada aynı.
- Turuncu (eylem rengi) bilerek sabit.
- Bilerek mavi kalanlar: kitap/mantık çizimleri, İzinde haritası, paylaşım kartı (js/29), Android bildirim rengi, manifest theme_color (PWA görev çubuğu mavi kalır; Android uygulamasında sorun yok).
- v292: **Grafit** (#36383C) ve **Vizon** (#897967 bej-gri, v297; daha açığı beyaz yazıyı okunmaz yapar) eklendi. Nötr mavi-griler, gri metinler ve gece lacivert zeminleri `--z-*` değişkenleri (89 ton, ~600 yer); yalnız Grafit/Vizon bunları nötr/sıcak griye çevirir, öteki temalarda lacivert kalır. JS içindeki lacivertler (#141B3F: salon, İzinde, 00-android) ve MainActivity zemini henüz sabit.
- v298: **10 renklik palet** (seçicide 5×2): Mavi, Lacivert #1A254F, Mor, Mürdüm #803080, Bordo, Petrol #195965, Zümrüt, Haki #656036, Vizon, Grafit. Yeni renk eklemek: `tasarim/renk-temalari.py` T listesine satır + `js/20-ayarlar.js` R listesi + index.html erken betik regex'i.
- Denetim: `python3 tasarim/renk-denetim.py` (WCAG kontrast, ΔE2000 ayırt edilebilirlik, turuncudan uzaklık). Bilinen uyarılar: vizon kontrast 4,2 (Mustafa açık bej-gri istedi, bilinçli); mavi~mor ΔE 8,6 (ölçütün mavi-mor bölgesindeki zayıflığı, gözle belirgin farklı).
- **Sıradaki:** telefonda yeni dört rengi gündüz/gece kontrol.
- İş bölümü (Mustafa'nın tercihi): Opus plan + ton seçimi + inceleme; Sonnet mekanik dönüşüm/görsel denetim; Haiku dökümler.
- Not: bulut oturumunda yerel sunucu + headless Chrome ile ekran görüntüsü izin denetiminde reddedildi; görsel kontrolü Mustafa telefondan ekran görüntüsüyle yapıyor.

## İki renkli temalar (1 Aralık, v303)
- Turuncu eylem ailesi de değişken: `:root{--v-*}` (22 ton) + `--v-*-rgb`, metin olarak kullanılanlar `--vy-*` (gündüz beyaza karşı ≥3:1'e koyulaşır), turuncu zemin üstü yazı `--v-yazi`. Dönüştürülmeyenler bilerek turuncu: deneme, uyarılar, ödül/rozet, açılış animasyonu, Salon/İzinde/maskot çizimleri, kitap rafı tahtası; JS'teki turuncular (grafik vurgusu 02-mantik/22-mantik-ciz, bildirim ikon rengi, paylaşım kartı) henüz sabit.
- Temalar (ad yok, yalnız renk): `sk` Sarı-Kırmızı #A90432/#FDB912 · `sl` Sarı-Lacivert #163962/#FFED00 · `sb` Siyah-Beyaz (gündüz siyah düğme beyaz yazı, gece beyaz düğme siyah yazı, nötr gri zeminler) · `bm` Bordo-Mavi #902F2F/#4FBFF0. Kaynak tonlar birebir (sk ana ton 1/255 sapma). Seçicide "İki renk" satırı, çapraz bölünmüş örnek.
- Üretim: `tasarim/renk-temalari.py` (T listesinde --v fonksiyonu da var), denetim `tasarim/renk-denetim.py` (ikili tablo). Kulüp adı kodda/mağazada/görselde geçmemeli (marka riski).
- v307: iki renkli temalarda kitaplar (raf + dikey sırtlar + açık kitap şeridi) ve soru defterleri temanın iki rengini alır: raf sırasına göre dönüşümlü ana/vurgu kapak, diğer renkte şerit (`IKILI`, `ikiliRenk`, `renkOf` js/05-kutuphane.js; `mf-kitap-renk` eşlemesi değişmez, tek renkli temada eski renkler). Tema değişince `MF_KT_YENILE`.
- v303 ayrıca: soru defteri kapağı artık kullanıcıya doğru açılıyor (`@keyframes dfAc` rotateX +82°).

## Yeni kadranlar (1 Aralık, v299)
- `js/19-kadranlar.js` `SECIM`: Dijital, **Zaman diski** (`zd`), Birim çember, Kum saati, **Fibonacci** (`fb`).
- **Zaman diski:** Time Timer tarzı; kalan süre turuncu (`--kd-v`) dilim, kenarı saat yönünde 0'a ilerler, etiketler saat yönünün tersine. Ölçek süreye uyar (v302; 1 dk turda dilim görünmüyordu): 1 dk (etiket saniye), 5, 10, 15, 20, 30, 60 dk, sonra 60'ın katları; birim (dk/sn) 0 etiketinin yanında. Serbestte saatlik geçen süre. viewBox 300×398 (birim çember ile aynı yerleşim).
- **Fibonacci:** 1,1,2,3,5,8,13,21 kareleri (34×21), spiral içten dışa; her kareye kenarı kadar süre (toplam 54 pay), geçerli karenin çeyrek dairesi dolar. viewBox 300×304 (`MF_KD_ORAN` → 304/300). Geometri `FB` dizisinde (teğet sürekli yaylar).
- İkisi de saniyede 4 çizim (pil); bc/ks her karede. CSS'te kd-ks geçen tüm seçicilere kd-zd/kd-fb eklendi; `14-sayac-katla.js` `kdUzun` = dijital dışı her kadran.
- **Ay evreleri** (`ay`, v301): süre ilerledikçe yeni aydan dolunaya (oran·π evre açısı, terminatör yarım elips), çevrede turuncu ilerleme halkası, altta evre adı + % aydınlık. viewBox 300×398.
- Güneş saati, Aruz kalıbı, Kelime saati önerildi; Mustafa istemedi (1 Aralık). Kadran işi şimdilik tamam.
- **Sıradaki:** Mustafa telefonda/tablette gündüz-gece, mola (yeşil) ve deneme kontrolü; geri bildirime göre ince ayar ; v300: Fibonacci sol alt köşede geçerli karenin oranı (φ ≈ 13/8 = 1,625).

## 30 Kasım–1 Aralık gecesi yapılanlar (v270–v286, hepsi main'de)
- v270 kadran geçişinde takılma · v271 yazı seçimi kapalı · v272 kitap içi Dosya ekle · v273–274 kitap içinde dikey kitap rafı + tutma sesi
- v275–276 Soru defteri: ders başına spiralli defter · v284 defterler soru yokken de görünür
- v277–278 Salon Ödüller köşesi (Abel/Fields, Zachow/IMU foto + Gørbitz portresi) · v279 salon müziği (Grieg, Anitra, Musopen kamu malı) · v280–281 madalyonlar sütuna sarılır + kubbe ışığı
- v282–283 Kalem: kama kalınlık sürgüsü, bekleyince düz çizgi, düzlem şekiller (dik/eşkenar/ikizkenar/çeşitkenar üçgen, kare, dikdörtgen), ince mühürler + matematik işaretleri (KaTeX)
- v285 kitap/defter kapak simgeleri yenilendi · v286 kum saati alt fanus parlaması
- Lex Odak v214: aynı kalem özellikleri (mühürler Lex'in kendi 6'lısı inceltildi, 3B şekiller paletten çıktı, kare/dikdörtgen eklendi)

# MF Odak → Google Play devir notu (30 Kasım 2026)

Bu not, Play Console sürecini başka bir Claude oturumunda sürdürmek için. Mustafa her şeyi **telefondan** yapıyor: adımlar kısa, Türkçe, mobil ekrana göre olmalı. Şifre, anahtar ve kişisel bilgi bu dosyada yok, olmamalı (depo herkese açık).

## Durum
- Uygulama: **MF Odak** · paket `com.mustafaktoriyel.odak` · Capacitor (Android) + PWA (odak.mustafaktoriyel.com). Son sürüm **v267** (`sw.js` → `SURUM`).
- **AAB hazır:** her `[apk]` etiketli commit'te GitHub Actions derler. Play'e yüklenecek dosya:
  https://github.com/mustafaktoriyel-11/odak/releases/download/android-play/mf-odak.aab
  (yükleme anahtarıyla imzalı; anahtar ve şifreleri yalnız Mustafa'da ve GitHub Secrets'ta).
- **Play geliştirici hesabı:** kişisel, 29 Kasım'da açıldı; kimlik/adres doğrulaması inceleniyordu. Satıcı değil, dağıtım yalnız Türkiye.
- Test APK (Play dışı, farklı imza; Play sürümünden önce kaldırılmalı): https://github.com/mustafaktoriyel-11/odak/releases/download/android-test/mf-odak-test.apk

## Sıradaki adımlar
1. Play Console → **Uygulama oluştur** (ad MF Odak, Türkçe, Uygulama, Ücretsiz).
2. **Mağaza girişi:** kısa/uzun açıklama, ekran görüntüleri, özellik grafiği (1024×500), simge (`play-ikon-512.png`).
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

## Açık kalanlar (Play'den bağımsız, takip et)
- Apps Script v20'nin "Yeni sürüm" olarak dağıtıldığını teyit et (panelde "En çok bildirilen sorular").
- Mustafa'nın telefonunda Yolculuk önizleme modunu kapat (Ayarlar → sürüm yazısına 5 dokunuş).
- Gerçek cihazda bakılacaklar: kilit ekranı sayacı, sıkı modda kilitli telefonla tur bitişi, 25 dk kilitli turda "süre doldu" bildirimi, çevrimdışı Yolculuk, pil.

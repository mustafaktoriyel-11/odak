# MF Odak devir notu (son güncelleme 20 Aralık 2026, 21:30)

Yeni bir Claude oturumu buradan devam eder. Mustafa her şeyi **telefondan** yapıyor: yanıtlar kısa, Türkçe, mobil ekrana göre. Şifre, anahtar ve kişisel bilgi bu dosyada yok, olmamalı (depo herkese açık).

## 0. 🟢 UYGULAMA YAYINDA (20 Aralık 2026 akşamı): v357 (357288), yalnız Türkiye
- Üretim erişimi 20 Aralık'ta verildi; v357 aynı akşam incelemeden geçti. 20:05'te mağaza sayfası hesapsız ve Türkiye ayarıyla açılıyordu.
- **v358 ana dalda:** içerik ve deneme listesi `SORU-DEVIR.md` §3a-2. Sıra: AAB → **kapalı test** → Mustafa'nın telefonunda deneme → üretim. Yeni sorular **4 Ocak 2027**'de başlar; başlangıç tarihi artık DEĞİŞTİRİLMEZ.
- **Duyuru v358 üretime çıkınca** (Mustafa). Şimdilik bağlantı yaygın paylaşılmıyor.
- 16 KB: ML Kit 19.0.0 ile çözüldü, CI her derlemede denetler.

- **20 Aralık 20:59:** v358 (versionCode **358313**, 1.0.358) kapalı testte yayınlandı, Mustafa telefonunda güncelledi: "hiçbir sorun görünmüyor". Sürüm notu yazıldı; üretime aynı paketle ("Kitaplıktan ekle" → 358313) Mustafa gönderecek. Instagram duyurusu **24 Aralık Perşembe 20.00**.

- **20 Aralık 21:28: v358 yayında (Mustafa bildirdi).** Duyuru 24 Aralık yerine **bu akşam (20 Aralık) Instagram hikâyesinde** başlıyor; duyuruyu Mustafa kendisi hazırlıyor.
- **Instagram:** 7 soru + 7 çözüm hikâyesi hazır ve Mustafa'da (halı, asansör, kule, park, çay, kibrit, top; üzerlerinde sınıf ve gün yazmaz). Düzen: akşam soru + anket, ertesi gün çözüm + bağlantı çıkartması. Tarz: kırmızı/mavi kareli zemin, Montserrat, gerçek nesneli çizim, M! logosu; ÖSYM logosu yok, "sınavda çıkacak" sözü yok.
- [ ] Sabit duyuru gönderisi (görsel + metin, uygulamanın gerçek ekranlarıyla) henüz yok; Mustafa isteyince yapılacak.

## 0b. ⏸️ v359 BEKLİYOR (Mustafa, 20 Aralık 21:56: "şimdilik dursun")
- Kod depoda **`v359` dalında**, ana dala ALINMADI, `[apk]` yok. Mustafa açıkça istemeden birleştirme/derleme yok.
- Sitedeki gizlilik sayfası güncellemesi de v359 ile birlikte bekliyor (metin aşağıda "Açık" satırında).
- 20 Aralık akşamı Mustafa Instagram duyurusunu yapıyor (v358 üretimde).
- **Durum:** 3 madde de yazıldı ve tarayıcıda denendi. SURUM zaten v359 (`tasarim/surum.py` ile). Sırada: Mustafa onayı → push → kapalı test → telefon → üretim.
- 1 ✅ `katlamaCoz` (`js/12-bildirim.js`); `bildirim_satiri_dene.py` 412 ve 1000 px'te hepsi "GORUNUYOR ve aciliyor".
- 2 ✅ "Koç kodunu kaldır" Ayarlar'ın en altında, "Uygulamayı paylaş"ın altında küçük soluk yazı (kod varken; Mustafa: belli belirsiz olsun); pencere `#koc-kaldir-p`, kod elle yazılınca (büyük/küçük harf fark etmez) düğme açılır, kod pencerede görünür; geri tuşu kapatır; `ayril` kaydı gidiyor. Onay ve gizlilik metni "Ayarlar › Kodu kaldır". **Açık:** sitedeki gizlilik sayfası (Mustafa): 3. maddede "Kodu kaldır" → "Ayarlar › Koç kodunu kaldır" + ayrılma bildirimi cümlesi (v357'den beri gidiyordu, metinde yoktu), tarih 20 Aralık 2026 · koç panelinde ayrılma bildirimi görünüyor mu (koc deposu, bakılmadı).
- 3 ✅ css/js adresleri `?v=SURUM`; eski service worker yeni adresi bulamayıp ağdan alıyor. Playwright: v358 önbellekteyken v359'a geçişte ilk açılışta yeni CSS (düzeltmesiz denemede yeni koç penceresi ilk açılışta biçimsiz ve AÇIK görünüyordu).
- **Telefonda bakılacak:** Ayarlar'da Bildirimler satırı (sayaç çalışırken uygulamayı kapat-aç, durdur, Ayarlar) · Koç kodu kaldırma akışı (gece/gündüz) · web'de güncelleme sonrası ilk açılış · Play uygulamasında dosyalar `?v=` ile sorunsuz yükleniyor mu (beklenen: evet).

### Eski plan (yazılmadan önceki notlar)
### 1. [ ] HATA: Ayarlar'da "Bildirimler" başlığı var, altındaki satır yok (Mustafa, 20 Aralık 21:19, v358 telefon; kapatıp açınca düzeldi)
- **Neden (tarayıcıda birebir oluşturuldu, telefon ve tablet genişliğinde):** sayaç çalışırken `js/14-sayac-katla.js` `.bl-satir`'ı katlıyor (yükseklik 0, `oe-kt oe-kapan`, `inert`, `_oeK=1`). O sırada bildirim izni okununca `satirGuncelle` (`js/12-bildirim.js`) satırı Ayarlar'a taşıyor; sayaç durunca `hedefler()` satırı yalnız `#pg-sayac` içinde aradığı için bir daha açılmıyor.
- **Ne zaman:** sayaç çalışırken uygulama yeniden açılınca ya da izin sayaç çalışırken verilince. Sayaç dururken uygulama kapatılıp açılınca düzelir. v358 ile gelmedi (bu iki dosya değişmedi), v357'de de var. Hatırlatmaların planı etkilenmez, yalnız satır görünmez.
- [ ] **Düzeltme:** satır `#ay-bl`'e taşınırken katlamayı kaldır: `oe-kt/oe-kapan/seans-gizli` sınıfları, satır içi `height/overflow/box-sizing`, `inert`, `aria-hidden`, `_oeK=0`; süren geçişin `bitir` zamanlayıcısı için `_oeTok` artırılsın, tabletteki `_flO` canlandırması iptal edilsin.
- [ ] **Deneme:** `python3 izinde-arac/bildirim_satiri_dene.py . 8131`. Şimdi 2 ve 3 "KAYIP" diyor; düzeltmeden sonra hepsi "GORUNUYOR ve aciliyor" olmalı.

### 2. [ ] Koç kodunu kaldırmayı zorlaştır (Mustafa, 20 Aralık)
- **Sorun:** "Kodu kaldır" → `confirm` → Tamam, iki dokunuş. Küçük öğrenci yanlışlıkla ya da takipten kaçmak için kaldırabilir. Kaldırınca gönderilmemiş kayıtlar silinir (`kaydet([])`), sonraki çalışmalar hocaya gitmez.
- **Yapılacak:**
  - [ ] "Kodu kaldır" (`#pm-koc-kaldir`, `index.html`) koç kartından kalksın, Ayarlar'a taşınsın (`js/20-ayarlar.js`); yalnız kod varken görünsün.
  - [ ] `confirm` yerine uygulama içi pencere: "Koçun artık çalışmalarını göremeyecek ve ayrıldığın ona bildirilecek. 18 yaşından küçüksen önce velinle konuş."
  - [ ] Kaldırmak için koç kodu elle yazılsın; kod eşleşmeden düğme kapalı. Öğrenci kodunu unutmuş olabilir: kod pencerede görünsün (amaç yanlışlıkla kaldırmayı önlemek, hapsetmek değil).
  - [ ] Onay metni (`#koc-onay`) ve gizlilik metni (`js/27-gizlilik.js` madde 3) yeni yeri söylesin: "Ayarlar › Kodu kaldır". Sitedeki gizlilik sayfası da aynı metne getirilsin (Mustafa).
  - [ ] Koç panelinde ayrılma bildirimi görünüyor mu, bak. Uygulama `tip:'ayril'` gönderiyor (`ayrilBildir`, `js/02-mantik.js`); panel tarafı denetlenmedi.
- **Tamamen kilitlenmeyecek:** onay ekranı ve gizlilik metni "istediğin an durdurabilirsin" diyor; açık onay geri alınabilir olmalı.
- **Yedek fikir (şimdi yapılmayacak):** katılırken velinin belirlediği 4 haneli şifre. Yalnız kodu kaldırıp kaçan öğrenci olursa; gizlilik metni değişir, unutulan şifre için yol gerekir.
- **Dikkat:** kaldırma kodu `kodKaldir` içinde; bildirim şeridi ve koç mesajları `mf-koc-kod`'a bakar (`js/12-bildirim.js`, `js/13-koc-mesaj.js`). Geri tuşu ve kilit için yeni pencere `js/31-kilit.js` ile `js/02-mantik.js` listelerine eklensin.

### 3. [ ] Web'de güncellemeden sonraki ilk açılış
- Yeni HTML eski CSS ile açılıyor: v358'de "Uygulamayı paylaş" biçimsiz, gizli sürüm yazısı görünür çıktı; ikinci açılışta düzeldi. Play uygulamasını etkilemesi beklenmez (dosyalar paketin içinde).
- [ ] CSS ve JS adresleri sürümle birlikte değişsin ya da `sw.js` HTML ile CSS'i aynı sürümden versin. Deneme: eski sürüm önbellekteyken yeni sürüme geçip **ilk** açılışa bak.

**Sıra:** kod ayrı dalda → tarayıcı denemesi → Mustafa "Gönder" deyince ana dal `[apk]` → kapalı test → telefon → üretim.

### (Eski) Üretim başvurusu (20 Aralık 00:06)
- **20 Ara 00:06: "Üretime erişim için başvuru" gönderildi.** Play: "Başvurunuzu aldık, genellikle 7 gün veya daha kısa"; sonuç hesap sahibine e-postayla gelir.
- Form **Türkçe**, her metin kutusu **en fazla 300 karakter**. Verilen cevaplar (özet): testçi bulma = Instagram + site beta sayfası + açık Google Grubu + tanıdıklar + Testers Community · zorluk **Zor** · etkileşim/geri bildirim = gerçek testçi geri bildirimi yalnız büyük yazı boyutu taşması (v349'da düzeltildi), Testers Community raporunda çökme yok; kadran sıçraması, eski telefonda yavaşlık, arka planda alarm Mustafa'nın kendi testlerinden (2 telefon + tablet) · hedef kitle = Türkiye'de YKS/LGS öğrencileri + öğretmen/koçlar · değişiklikler = yazı boyutu, dikey kilit, kadran, performans, alarm, yükleme ekranı; ilk açılış rehberi yayından sonra · hazır olma = son sürüm 1.0.357 iki telefon + tablette denendi. Çıkış onayı/paylaş düğmesi forma yazılmadı (yapılmadı).
- Kapalı test tüm ülkelere açık (testçi bulmak için); sorun değil. **Onay gelince üretimde yalnız Türkiye seçilecek**; kapalı test ülke ayarı kalabilir.
- **Beklerken:** testçi listesine/Google Grubu'na dokunma. **Onay gelirse:** üretim sürümü (Türkiye) + ilk üretim güncellemesinde "Uygulamayı paylaş" (§1 13 Ara kararları) + `SORU-DEVIR.md` Adım 0 kod düzeltmesi. **Ret gelirse:** gerekçeyi incele; Testers Community tam iade sözü yazılı (e-posta saklı).

### (Eski) Başvuru hazırlığı (15 Aralık akşam)
- **Durum:** 12 testçi kesintisiz **9 gündür** kayıtlı; 14 gün ~**20 Aralık**'ta dolar. İstatistikte 4–13 Aralık arası günlük değer 3–7 (13 Ara: 4 TR, 1 HK). Metrik adı ekran görüntüsünde görünmüyordu.
- **Testers Community yanıtladı (13 Ara):** 15 testçinin uygulamayı yüklediğini ve her gün açtığını söylüyor (kanıt yok), istatistiğin geç/eksik gelebildiğini belirtiyor. Üretim başvurusu reddedilirse **tam iade yazılı olarak teyitli**; e-posta saklanacak.
1. [ ] **İlk iş, ülke ayarını kontrol et:** Play Console › Kapalı test (Alpha) › Ülkeler/bölgeler. Kanal 2 Aralık'ta **yalnız Türkiye** açılmıştı (§1); hâlâ öyleyse yurt dışındaki testçiler kaydolsa da Play'den yükleyemeyebilir. Öyleyse testçilerin ülkeleri sorulup kapalı teste eklenecek (üretimin ülke listesi ayrı seçilir).
2. [ ] **Testçi listesine/Google Grubu'na dokunma**, kimseyi çıkarma; kayıtlı sayı 12'nin altına düşmesin. Kapalı teste güncelleme göndermek sayacı sıfırlamaz.
3. [ ] İstatistikler › Günlük etkin kullanıcı: Türkiye dışından kullanım var mı bak.
4. [ ] Yazı boyutu düzeltmesi (v349) telefonda doğrulansın: Ayarlar › Yazı boyutu en büyükte arayüz taşmıyor mu.
5. [ ] Uygulamayı indiren tanıdıklara sor: yazılar düzgün mü, anlaşılmayan yer var mı, neyi değiştirirdin? Yanıtları sakla.
6. [ ] 14 gün dolunca formu birlikte doldur. Kullanım hâlâ çok düşükse başvurudan önce testi biraz uzatmayı değerlendir.
- **Formda kullanılacak gerçek geri bildirim:** tanıdıkların telefonlarında yazılar büyüyordu → v349'da düzeltildi. Başka sözlü geri bildirim gelmedi; gelmiş gibi yazılmayacak.
- **Testers Community'nin hazır cevapları olduğu gibi yapıştırılmayacak:** 4 (anket), 8 (yapılmamış 4 değişiklik), 9 ve 10 ("this time"; ilk başvuruysa geçersiz) gerçeğe uymuyor. 13 Aralık'ta yazılan cevaplar ve kararlar (§1) geçerli.
- **Dayanak:** sürüm geçmişi ve notları, tanıdıkların mesajları, test raporu, yazışmalar. Bilindiği kadarıyla form belge istemiyor; cevaplar Play verileriyle çelişmemeli.

## 1. Kısa durum
- 🆕 **19 Aralık: v351–v357 sitede; v357 (versionCode 357288, 1.0.357) Play kapalı testinde YAYINDA.** Mustafa 19 Aralık 16:07: "yayında, sorun yok, çalışıyor her şey". Son sürüm v357.
  - **Yükleme ekranı (kedili açılış kalktı):** `index.html` `#mf-acilis` (M! + birim çember, zemin #141B3F, stiller BİLEREK sayfanın içinde: güncelleme sonrası ilk açılışta eski CSS önbelleğiyle siyah daire çıkıyordu) + `js/33-acilis.js`. Arkasında Kütüphane bir kez çizilir, sesler ve sayaç ölçüleri hazırlanır; dokunarak geçilmez, en geç 6 sn'de kapanır. Çember yalnız transform ile döner (v357), süre tahminîdir.
  - **Performans (6x yavaş işlemci, laboratuvar):** Kütüphane'ye ilk giriş 276 → 134 ms; ilk Başlat'ta en uzun donma 107 → 80 ms (v354). Mustafa J8'de (web) iyileşmeyi hissetti. Sayaç büyümesini gizli prova etmek denendi, kazandırmadı.
  - **Kitap kapağı (v352):** büyüyen kopya raftaki `overflow:hidden`'ı miras alıyordu, dönen kapak kesiliyordu; perspektif Lex ile aynı (900 px).
  - **Alarm (v355–v356):** arka planda çan çalıyorsa bildirim bir kez gelir; iki sekmede sayaç tek alarm ve tek kayıt (`mf-bitti`); π Çanı açılışta belleğe alınır (`zilYukle`), kilitliyken ağ yoksa eski sentez zil çalmaz.
  - **Yolculuk haritası (v355):** gizli sekmede ölçek 0'a düşüp boş/donuk kalıyordu (`kamGizli`).
  - **Ayrıca teyit edilmedi (Mustafa genel olarak "çalışıyor" dedi):** kilitliyken 5+ dk sonra π Çanı (önce web, sonra Play uygulaması; uygulamada alarm ayrı yoldan çalar); lacivert açılış → çember geçişi. J8'de sürüm yazısı numarasız görünmüştü (numara ağdan okunur, büyük olasılıkla bağlantı).
  - **Dahili test tuzağı:** dahili teste katılan hesap kapalı testten düşer (Play yardım). Kapalı testçileri ve Mustafa'nın kapalı testteki hesabını dahili teste EKLEME.
  - **Soru üretimi ayrı notta: `SORU-DEVIR.md`.** Adım 0 kod düzeltmesi Play güncellemesi ister; zamanı üretim başvurusuyla birlikte planlanır.
- 🆕 **15 Aralık gece: v350 gönderildi (`[apk]`), Play'e yükleme Mustafa'da.** (1) **Dosyalarım kitap açılışı:** `kaAcSade` içinde `kb` için kapak −112° yerine Lex Odak gibi **−72°** aralanır (kaybolmaz), ortaya büyüme korunur; soru/not defteri açılışı aynı (`js/05-kutuphane.js`). (2) **Raf lakesi kaldırıldı:** `.kt-raf`/`.kt-sirt-raf` lake zemini, tahta, gölge, yaldızlı kenar ve `--rl/--rd/--rb` silindi; yalnız kitaplar (`css/uygulama.css` sonu). (3) **Lex v337 taşındı:** telefonda sayaç durunca "Bugün" kartının 12 px sıçraması — `.tb-yan{display:flow-root}`, boşluklar sarmalayıcıda (Playwright 412×915 ile ölçüldü: sıçrama yok). (4) **Bildirim ikonu:** `android-ayar/res/drawable/mf_bildirim.xml` kronometre yerine **M!** logosu (glyph.png'den ölçülmüş vektör; durum çubuğu tek renk). **Telefonda denenecek:** kitap açılışı, raf görünümü (gündüz/gece/iki renkli tema), sayaç durdurma, bildirim ikonu + v349'un denenmemiş maddeleri.
- 🆕 **13 Aralık öğlen: üretim başvurusu hazırlığı.** Play kontrol paneli: 12 testçi kesintisiz **7 gündür** kayıtlı → 14 gün ~**20 Aralık**'ta dolar, "Üretime başvur" açılır. v349 Play'e yüklendi (Mustafa). İstatistikte yalnız **5 yükleme** (4 TR, 1 HK; veri 11 Ara'ya kadar) → Testers Community'ye (ücretli testçi servisi) testçilerin uygulamayı Play'den yükleyip açması için 11:53'te e-posta gönderildi, yanıt bekleniyor.
  - Testers Community raporları geldi: geri bildirim raporu (hata/çökme yok; öneriler: ASO, ilk açılış rehberi, geri tuşunda çıkış onayı, "Uygulamayı paylaş") + üretim formu için hazır 10 cevap (genel şablon, uydurma kısımlar var: "anket", "matematik problemi çözme").
  - **Kararlar:** mağaza açıklaması zaten yeterli, değişmiyor · **çıkış onayı YAPILMAYACAK** (Mustafa: anlamsız; sayaç çalışırken geri tuşu zaten arka plana alıyor) · ilk açılış rehberi üretimden sonraya · **"Uygulamayı paylaş" (Ayarlar en altı, sürüm yazısının üstü; metin "MF Odak: YKS ve LGS için çalışma arkadaşın" + Play linki) üretime çıktıktan sonraki İLK sürümde eklenecek** — kapalı testte Play linki testçi olmayanlara açılmıyor. Şimdilik v350 yok, dondurma sürüyor.
  - **Form cevapları** bu oturumda gerçek işe göre İngilizce yeniden yazıldı (testçi bulma: Instagram + beta sayfası + açık Google Grubu + Testers Community; 8. soru = v342 kadran sıçraması, v343–v348 performans, v349 arka plan alarmı/yazı boyutu/dikey kilit). Çıkış onayı/paylaş cümlesi forma YAZILMAYACAK. Formu 14 gün dolunca birlikte doldurun; 2. soru (zorluk) ve 7. soru (yükleme beklentisi) Mustafa seçecek.
- 🆕 **12 Aralık gece: v349 hazırlandı (Lex Odak v321/v335/v336'dan taşındı).** (1) **Arka planda alarm:** başka uygulama açıkken/ekran kilitliyken `Audio.play()` reddedilince eski üç notalı sentez zil çalıyordu; artık `zilHazir()` π Çanı'nı (`ses/alarm/pi-cani.m4a`, 2,85 sn) Web Audio'ya çözer (`zilBuf`), `zilEski()` aynı alarmı çalar (`zilWa`, `zilWaDur`, `acKapat`); sentez zil yalnız çözme başarısızsa. (2) **Sistem yazı boyutu:** `MainActivity` `setTextZoom(100)` + CSS `text-size-adjust:100%` — telefonda Ayarlar › Yazı boyutu en büyükte arayüz değişmemeli. (3) **Telefonda dikey kilit:** `MainActivity` en kısa kenar < 600dp ise `SCREEN_ORIENTATION_PORTRAIT`; tablette yön serbest. Hepsi `js/01-sayac.js`, `android-ayar/java/MainActivity.java`, `css/uygulama.css`. **Gerçek cihazda denenmeli** (sayaç başlat → YouTube aç → süre dolunca π Çanı mı?; yazı boyutu en büyük; telefonu yan çevir).
- 🆕 **9 Aralık sabahı — YENİ OTURUM BURADAN BAŞLAR: güncelleme planı.** Mustafa uygulamada bazı sorunlar fark etti; yeni oturumda önce **sorunları ondan dinle** (ekran görüntüsü/cihaz sor: J8, A35, tablet Tab S10 Lite), sonra birlikte bir güncelleme planı çıkar (öncelik, risk, kaç sürümde). Plan onaylanmadan kod yazma. Kapalı test sürüyor: düzeltmeleri **topla, az sayıda sürümle** gönder; özellik dondurması geçerli (yalnız hata/cila).
  - **Son durum:** son sürüm **v348** (versionCode 348262, 1.0.348). 8 Ara 21:49'da kapalı test Alpha'ya yüklendi, Google incelemesinde ("Yönetilen yayınlama" kapalı → onaylanınca kendiliğinden yayınlanır). Site (odak.mustafaktoriyel.com) de v348.
  - **Performans turu (v343–v348) KAPANDI:** ayrıntı ve sonraya kalanlar `PERFORMANS-DEVIR.md` §5. Gizli ölçüm modu: Ayarlar'da sürüm yazısına 5 dokunuş (Yolculuk önizlemesiyle birlikte açılır) → "Performans raporunu kopyala" (sonunda "Teşhis:" satırları). Ölçüm Chrome gizli sekmede siteden + yedek geri yüklenerek yapılıyor. Fark edilen sorun performansla ilgiliyse önce bu raporu iste.
  - **Çalışma düzeni (Mustafa'nın tercihi):** iş Sonnet/Haiku alt ajanlarına dağıtılır (Opus plan + inceleme); push yalnız "Gönder" ile; her sürüm `sw.js` SURUM +1 ve commit'te `[apk]`; Play'e yükleme Mustafa'da (AAB linki aşağıda, sürüm notu `<tr-TR>…</tr-TR>` içinde).
- 🔑 **Yükleme anahtarı yedeği yok (9 Ara, Mustafa "dursun ama not et"):** Mustafa MF Odak yükleme anahtarı dosyasını/şifresini kaybetti; anahtar yalnız odak deposunun GitHub Secrets'ında, derlemeler çalışıyor. Play App Signing açık → gerekirse yeni anahtar üretilip Play Console › Uygulama bütünlüğü › Uygulama imzalama'dan 'yükleme anahtarını sıfırla' istenir (Lex Odak'ta 9 Ara'da yapıldığı gibi: anahtar Claude oturumunda üretildi, Mustafa Drive'a yedekledi, gizli değerleri telefondan GitHub'a ekledi — proxy Secrets API'sine izin vermiyor). Şimdilik yapılmayacak.
- 🧹 **Sayaç tablosu otomatik temizlik (Apps Script) — Mustafa istedi, ileride yapılacak (8 Ara).** Gizlilik metni ve `/veri-silme/` "sayaç kayıtları en fazla 12 ay tutulur" diyor. Şimdilik Mustafa yılda en az bir kez tabloyu toplu silecek. Yapılacak: sayaç tablosunun Apps Script projesine zaman tetikleyicili (ayda bir) fonksiyon; zaman damgası sütunu 12 aydan eski satırları siler. Lex Odak için de aynısı (lexodak deposu ANDROID-YAYIN-DEVIR.md). Mustafa telefonda yapıştıracak, adım adım anlat.
- ⚡ **Performans denetimi (8 Aralık, Lex Odak'tan taşınacak): ayrı not `PERFORMANS-DEVIR.md`.**
- 🌐 **Site (Blogger) yeni tema işi ayrı notta: `SITE-DEVIR.md`** (taslak onaylandı, sırada tema XML'i).
- ▶️ **3 Aralık 00:15: v342 kapalı teste (Alpha) gönderildi, inceleme bekliyor** (versionCode 342246, Play'de sürüm adı "V.01"). Düzeltme: telefonda Başlat'a basınca kadranlar (dijital hariç; dijital açılıştaki ilk seferde) sert açılıyordu. Sebep v340 DEĞİL: 1 Aralık 529d3c8/845dbad'de eklenen ResizeObserver (`js/14-sayac-katla.js`, `yenidenSigdir`). Geçişin ~100–160. ms'sinde kadran kutusu boyu değişiyor (412→438), observer `oe-olc` (geçişsiz) ile yeniden sığdırıp kadranı tek karede son boyuta sıçratıyordu. Çözüm: geçiş sürerken (`gecisSon`) yalnız `olc()` (hedef ölçek yenilenir, CSS geçişi sürer). Playwright Pixel 7 taklidinde 6 kadranda sıçrama yok, 620 ms yumuşak; gerçek cihazda denenmedi → onaydan sonra Mustafa telefonda kontrol edecek. Tablet (≥760 px) ayrı yol (`tabAc`), etkilenmez.
- Testçi durumu (2 Aralık 23:53): **3 kayıtlı**; 12+ olunca 14 gün başlar (hedef 15–20).
- Play ipucu: aynı versionCode ikinci kez yüklenemez ("sürüm kodu daha önce kullanıldı") → yeni sürümde **Kitaplıktan ekle**. Tablette sürüm notları alanına dokununca sayfa geri atıyor; notlar kapalı testte zorunlu değil.
- ▶️ **2 Aralık 06:20: Play Console kurulumu BİTTİ** — uygulama oluşturuldu (com.mustafaktoriyel.odak), 10 içerik beyanı (veri güvenliği: cihaz kimliği, teşhis, uygulama işlemleri, kullanıcı içeriği; paylaşım yok; silme URL'si /veri-silme/), mağaza girişi + ayarları (Eğitim), kapalı test Alpha: AAB v341 (341240), yalnız Türkiye, testçi grubu mf-odak-test@googlegroups.com. 14 değişiklik 06:29'da gönderildi, **11:24'te YAYINLANDI** (kapalı test canlı); (1) ACIK=true yapıldı. **Onay e-postası gelince sırayla:** (1) `beta/index.html` ACIK=true (commit, [apk] yok); (2) Mustafa telefonundaki test APK'sını kaldırıp Play'den kurar; (3) GitHub `android-test` sürümünü sil ve `.github/workflows/android.yml`'deki test APK üretimini kapat (farklı imza, Play sürümüyle çakışır; APK linki site/uygulamada hiçbir yerde yok); (4) bundan sonra denemeler Play **dahili test** kanalıyla. 1. telefon görseli için Fibonacci alternatifi var (play/gorseller/telefon-1-odaklan-fibonacci.png, sayaç 41:17'ye rötuşlu); Mustafa hangisini kullandığını söylemedi.
- (Eski) **KAPALI TEST HAZIRLIĞI.** Not defteri açılış sorunu v339'da çözüldü (Mustafa onayladı, §7g). Şimdi **Play Console kurulumu + kapalı test** (§3 adımları, AAB = son derleme v341). Mağaza görselleri hazır ve Mustafa'nın elinde (§3b). Kapalı test başlayınca beta sayfasını aç (`beta/index.html` → `ACIK = true`).
- Açık bekleyen: kalem-hiz deneme dalı (v334, v332 tabanlı) sonucu — Mustafa denemediyse sorma, testten sonra.
- Not: Bu gece yeni özellik değil ama çok tasarım/animasyon cilası yapıldı (§7d). Dondurma geçerli; yalnız hata ve cila.
- Uygulama **MF Odak** · paket `com.mustafaktoriyel.odak` · Capacitor (Android) + PWA (odak.mustafaktoriyel.com). Son sürüm **v348** (9 Ara).
- 🧊 **ÖZELLİK DONDURMA (Mustafa, 1 Aralık): kement son özellikti. Play kapalı testine kadar yeni özellik yok, önerme;** yalnız hata düzeltme + §4'teki kontroller.
- **Uygulama özellik olarak tamam; darboğaz Play yayını.** Doğrulama geçti (1 Aralık); sıradaki iş: Play Console'da uygulamayı kurup kapalı testi başlatmak (§3).
- AAB: her `[apk]` etiketli commit'te GitHub Actions derler → https://github.com/mustafaktoriyel-11/odak/releases/download/android-play/mf-odak.aab (yükleme anahtarıyla imzalı; anahtar yalnız Mustafa'da ve GitHub Secrets'ta).
- Test APK (Play dışı, farklı imza; Play sürümünden önce telefondan kaldırılmalı): https://github.com/mustafaktoriyel-11/odak/releases/download/android-test/mf-odak-test.apk

## 2. Çalışma kuralları
- Yeni sürüm: **`python3 tasarim/surum.py`** (v359'dan beri; `sw.js` SURUM +1 ve `index.html`'deki css/js adreslerinin `?v=NNN` eki + `sw.js` ön yükleme listesi birlikte). SURUM'u elle artırma: `?v=` eşleşmezse web'de güncelleme sonrası ilk açılış eski CSS ile gelir; CI `--denetle` ile durdurur. Yeni js dosyası eklenirse `--esitle`. Commit mesajında `[apk]` → derleme. `versionCode = SURUM*1000 + run_number%1000`.
- **Mustafa "dur" derse hemen dur**, onay gelmeden devam etme.
- **Push'u Mustafa onaylar ("Gönder").** Commit sonuna `Co-Authored-By: Claude …` satırı.
- Emoji ikon yok (SVG ikon seti). "Pomodoro" değil "tur / odak turu". Menüye sormadan düğme eklenmez.
- **İş bölümü (Mustafa'nın tercihi, kota için):** Opus plan + ton/tasarım kararı + inceleme; Sonnet mekanik dönüşüm ve görsel denetim; Haiku dökümler/envanter.
- Görsel kontrol: bulut oturumunda `google-chrome --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files --screenshot=… file:///tmp/…html` **çalışıyor** (yerel sunucu yok, file:// harness). Harness'te `css/uygulama.css` + ilgili js bağlanır. Asıl teyit Mustafa'nın telefon/tablet ekran görüntüleri.
- Koç paneli ayrı depo (`mustafaktoriyel-11/koc`), Apps Script v20 (kodu Mustafa'da).

## 3. Play Console süreci
- Hesap kişisel, 29 Kasım'da açıldı; satıcı değil, dağıtım yalnız Türkiye.
- ✅ **1 Aralık öğleden sonra: Play Console kimlik/adres doğrulaması GEÇTİ.** Mustafa akşam aşağıdaki adımları yapıp kapalı testi başlatmayı planlıyor. (Eski red/Vodafone planı artık gereksiz.)
- Kural teyit edildi (1 Aralık, Play yardım sayfası): en az 12 testçi, 14 gün kesintisiz katılım; üretim erişimi sonra başvuruyla. Linki **kapalı kanal incelemesi geçmeden paylaşma** (incelenmemiş kanalda testçi hata görür); 15–20 testçi hedefle, birkaç günde bir uygulamayı açsınlar.
- Doğrulama geçince sırayla:
  1. Uygulama oluştur (MF Odak, Türkçe, Uygulama, Ücretsiz).
  2. Mağaza girişi: kısa açıklama `Odaklan, süreni ölç, gelişimini gör: YKS ve LGS için çalışma arkadaşın`; uzun açıklama `play/magaza-metni.md`. Görseller Mustafa'nın telefonunda (8 ekran görüntüsü 1080×1920 + özellik grafiği 1024×500), simge `play-ikon-512.png`. İstenirse uzun açıklamaya kitap rafı, yeni kadranlar ve renk temaları eklenir — **iki renkli temalardan kulüp çağrışımıyla söz edilmez** (en fazla "iki renkli temalar").
  3. Uygulama içeriği: gizlilik https://www.mustafaktoriyel.com/p/gizlilik-politikasi.html · reklam yok · kategori Eğitim · hedef yaş 13-15, 16-17, 18+ · veri güvenliği: cihaz kimliği (rastgele C-XXXXXX), uygulama etkinliği, isteğe bağlı koç verileri, soru hata bildirimi; satılmaz, HTTPS, silme e-postayla (Veri silme URL'si https://odak.mustafaktoriyel.com/veri-silme/ , depoda veri-silme/index.html), hesap yok · **ML Kit (el yazısı) yüzünden: Uygulama bilgileri ve performans → Teşhis, toplanıyor, paylaşılmıyor** (Google ML Kit veri açıklaması) · izinler INTERNET, POST_NOTIFICATIONS, SCHEDULE_EXACT_ALARM ("zamanlayıcı bitişi"; USE_EXACT_ALARM yok), RECEIVE_BOOT_COMPLETED, WAKE_LOCK, VIBRATE.
  4. Kapalı test kanalı → AAB yükle (en son derleme, `android-play` sürümü) → Play App Signing: Google'ın anahtarı (varsayılan).
  5. Test kullanıcıları: Google Grubu `mf-odak-test@googlegroups.com` ("MF Odak Beta", herkes katılabilir). Kural: en az 12 testçi, 14 gün kesintisiz (hedef 15-20; 1 Aralık teyit edildi).
  5a. **Google Grubu kuruldu (2 Aralık gece, Mustafa).** Mustafa testi **herkese açık** istiyor: bu, kapalı test kanalına grubu ekleyip grubu "herkes katılabilir" yapmak demek (link alan herkes girer). Play'in ayrı "açık test" kanalı yeni kişisel hesapta **üretim erişimi alınana kadar kilitli** ve açık test 12 testçi/14 gün şartına sayılmaz — o yüzden kapalı test + açık grup. Grup ayarı: herkes katılabilir, onaysız; testçi linki beta sayfasında.
  6a. **Mağaza görselleri hazır (2 Aralık gece, Mustafa'da):** 8 telefon 1080×1920 (Odaklan süreni ölç · Matematikten ilham alan kadranlar · Her gün 5 soru dünya turu · Gelişimini gör · Çalışmanı tek bakışta analiz et · Haftalık programın hazır · Netlerinin gidişini izle · Kütüphanen cebinde), 5 tablet 1600×2560 (Odaklan · Kalemle not al defterlerin hazır · Yolculuk · Gelişimini gör · Kütüphanen cebinde), özellik grafiği 1024×500 (bir gündüz Birim çember, bir gece Yolculuk telefonu). Stil: mavi→lacivert degrade, beyaz kalın başlık, çerçeveli cihaz. Rafların "BOŞ" etiketleri görselde "N DOSYA/SAYFA" yapıldı. Ekran görüntüleri için demo yedeği kullanıldı (12. sınıf sayısal, ~6 hafta veri); dosyalar depoda: `play/gorseller/` (sıra numaralı; simge, özellik grafiği dahil).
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
- **El yazısı (ML Kit Digital Ink, "tr"):** yerel eklenti `android-ayar/java/MfElYazisi.java` (`durum`/`indir`/`tani`), MainActivity'de `registerPlugin`; Gradle bağımlılığı workflow'da (`digital-ink-recognition:18.1.0`). Yalnız Android uygulamasında, yalnız kalem (`pointerType==='pen'`) ile, kalem modunda başlık şeridine yazınca ~0,9 sn sonra 3 aday (`ey*` fonksiyonları, `EYH` durum). Model açılıştan 15 sn sonra **sormadan** indirilir (Mustafa: 20 MB küçük); başarısızsa şeride yazınca "Şimdi indir". Web'de değişiklik yok. Ücretsiz, cihazda. ML Kit Google'a teşhis verisi gönderir → gizlilik metni (v341, 5. madde) ve Veri güvenliği formu (Teşhis) buna göre.
- **Kement "Seç" aracı** (`data-a="e"`): çevresini çiz → çerçeve + köşe tutamaçları; taşı, orantılı büyüt (0,2–5), Kopyala, Sil; her işlem tek geri al (`{tur:'sec',n,snap}`); `secTemizle()` araç/sayfa/zoom/kapatmada. `.lx-i` simgeleri artık ince hat (önceden dolu görünüyordu).
- Telefonda bakılacak: el yazısı Türkçe isabeti (ğ ş ı), kementin PDF/resim üstünde çalışması, parmakla telefonda seçim.

## 7c. v313–v319 (1 Aralık öğleden sonra)
- v313 el yazısı kapasitif kalem/parmakla da (kalem modunda, kalem algılanmamış cihazda) · v314 sayfalarda yazılı **İçindekiler** düğmesi (sağ alt) · v315 kâğıt çizgileri `--m-1e3bd6-rgb` tema renginde, iki renkli temada kenar çizgisi `--nd-kenar` vurgu renginde; Seç çerçevesi tema renginde · v316 Seç'ten sonra canlı kalemin kesikli çizilmesi düzeltildi (`ustKur` → `setLineDash([])`) · v317 sekme sırası **Dosyalarım · Not defterlerim · Soru defterim**, yeni kullanıcıda varsayılan Not defterlerim (`mf-kut-son-ders` varsa soru) · v318 kapaklar **kumaş bant** (V3; ad `trBuyuk()` ile Türkçe büyük harf) + **mıknatıslı kapama dili** (`.nd-klips`; açılışta kalkar, sağ kenarda devrilir, `klipsSes`) · v319 kapak açılış sesi `kapakSes()`.
- Mustafa telefonda kontrol edecek (1 Aralık akşamı): kapak dili animasyonu gerçek hızda, kapak sesi seviyesi/tınısı, uzun sayfa sayısı ("27 SAYFA") kapakta, el yazısı Türkçe isabeti, tema renkli çizgiler.

## 7d. 1–2 Aralık gecesi (v320–v330) — telefonda kontrol bekliyor
- **Performans:** sekme kaydırması (geçici katman, rAF, harita yoklaması yalnız odakta, KaTeX önyükleme, gizli kadran 500 ms); Yolculuk perdesi kaydırma bitince açılır (önizlemede kapalı perde sayfayla gelir).
- **Sayaç:** çalışırken sekme geçişinde dikey sıçrama/kadran ölçeklenmesi yok (`oe-olc`, `MF_ODAK_FARK`, `MF_ODAK_ONIZLE`); soğuk açılışta kadran doğru boyutla görünür (`MF_ODAK_SIGDIR`); küçük sayaç `js/30-mini-sayac.js` (Lex'ten).
- **Tablet:** Matematiğin İzinde kartı önizlemede de tablet düzeninde; `--tbH` artık `<html>`'de (kaydırma temizliği siliyordu → 'Bu hafta' kısalıyordu).
- **Not defteri:** el yazısı başlık (tuval hizası, salt okunur kutu, geniş alan), yazarken kayıt ertelenir (1,5 sn + boşta); açılış baştan: görüntüleyici gizli açılır, ekran oturunca sayfa ölçülür, defter tam o yere açılır; kapanışta rafa döner; soru defteri/kitap da büyüyüp açılır (`kaAcSade`). Kalem açıkken iki parmakla zum. Seç'ten sonra kesikli çizgi düzeltildi.
- **Tasarım:** kitap rafı deri klasik + temaya bağlı lake raf (iki renkli temada abanoz, siyah-beyazda sıcak gri); soru defterleri kraft kart; boş kitap/defterler soluk değil; Kütüphane yeni kullanıcıda **Dosyalarım** ile açılır; sekme sırası Dosyalarım · Not defterlerim · Soru defterim.
- **İzinler:** ilk Başla'da hiçbir izin sorulmaz; bildirim izni 3 tamamlanan oturumdan sonra açıklamalı kartla (`#bil-izn`, `MF_IZIN`, `mf-izin-plan`), tam zamanlı alarm izinden ≥3 oturum sonra ve başka günde.
- **Diğer:** kart açıkken arka plan kaydırılamaz (`js/31-kilit.js`, `html.mf-kilit`); arka plan sesi kartında öneri listesi ve üst bilgi kaldırıldı; dışa aktarılan resim/PDF'te fosforlu kararmıyor (`notlariBas`); geri yığını `dus` üstteki iptalleri atlar.
- **v330'da telefonda bakılacak:** not defteri açılış (sıçrama/boş ekran yok mu) ve kapanışta rafa dönüş; soru defteri/kitap büyüyüp açılma; lake raf (siyah-beyazda siyah kitaplar ayrışıyor mu); tablet dikey 'Bu hafta' kısalmıyor mu, yatay Matematiğin İzinde titriyor mu; fosforlu kayıt; kart açıkken arka plan; ilk Başla'da izin yok; deri raf yavaş telefonda akıcı mı; el yazısı Türkçe isabeti.
- **Maskot kuralı:** aslan/kedi her temada doğal renginde kalır; arma/kalkan içinde çizilmez, temaya göre boyanmaz; kulüp adı/lakabı yok.

## 7e. v331 (2 Aralık gece) — telefonda kontrol bekliyor
- **Not defteri açılış sıçraması (videoyla teyit):** dokunuşta tam ekran isteniyordu → sistem çubukları ~0,2 sn sonra gizlenip raf tek karede kayıyor, Android koyu kare gösteriyordu. Artık tam ekran animasyon bitince (`ndTamGir`, `ndAniBitir`'den; `cizAc` ve visibilitychange `NDB` sürerken tam ekran istemez); sayfa yeni alana 260 ms FLIP ile büyür, pointerdown iptal eder. Mustafa'nın seçimi.
- **Işınlanma:** büyüme ağır karede başlıyordu; artık kaplama raftaki boyutta kurulur, `kaGit` iki rAF sonra (ndAc `basla` + `kaAcSade`).
- **Soru defteri/kitap:** `kaAcSade` ölçeği `min(vw*.5/w, vh*.42/h, 2.4)` — ekranı kaplamaz.
- Bakılacak: açılışta kayma/koyu kare yok mu, sonra yumuşak büyüme; **kapanışta** tam ekrandan çıkarken raf bir kare kayıyor mu (dokunulmadı); web'de animasyon sonrası tam ekran isteği kabul ediliyor mu.
- Performans (Grok değerlendirmesi, 2 Aralık): önerilerin çoğu zaten var (vektör çizgi + kalıcı tuvale artımlı çizim, tek sayfa öğesi, çizgi bazlı silgi, CSS kâğıt). Tek gerçek nokta: defter tüm sayfalarıyla tek kayıt yazılıyor → sayfa bazlı saklama **Play testinden sonra**. Dolu sayfada kalem akıcı (Mustafa tablet testi).

## 7f. v332–v335 (2 Aralık gece)
- **v332 avuç reddi:** kalem modunda (kalem görülmüşse) zum başlamaz: kalem havada/yakın (pointermove pen hover → `CZ.penT`, 800 ms), dokunuş yarıçapı >22 px; ±%6 / 12 px ölü bölge; kalem inince `pnIptal()` zumu geri alır; geniş temas (>44 px) pointerdown'da yok sayılır. Eşikler tahmini.
- **v333 not defteri PDF:** Çizimlerimle kaydet penceresinde Bu sayfa / Sayfa aralığı / Bütün defter (1→son dolu sayfa, aradaki boşlar dahil). A4 150 dpi JPEG sayfalar, `ndKagitCiz` CSS kâğıdını taklit eder (k=W/34, kenar %11, çizgi 2 px düşük alfa). `ndSayfaResmi`, `ndDsUret`. Gerçek el yazısıyla test edilmedi.
- **kalem-hiz dalı (v334, deneme):** canlı tuval `{desynchronized:true}` (`ustKur`), kalem noktaları `pointerrawupdate`'ten (rAF ile `plan`). APK: elle başlatılan dal derlemesi → `android-deneme` sürümü (workflow'a eklendi). Mustafa titreme/akıcılık sonucuna göre main'e alınır ya da atılır.
- **v335 not defteri açılışı yeniden yazıldı** (Mustafa: "Dosyalarım'daki kitap gibi açılsın, takılma olmasın"): kitap gibi ortada ölçülü büyür (`kaAcSade` ölçeği), klips + kapak, kapak açılınca ve kaplama durağanken `gorAc` (görünmez) → oturunca çapraz geçiş → `ndTamGir` (tam ekran + FLIP). Kapanış da ortada kitap boyunda. `kaUyum` silindi.
- Grok performans değerlendirmesi: çoğu zaten var; sayfa bazlı saklama Play testinden sonra.

## 7g. v336–v339 (2 Aralık gece) — defter açılışı ÇÖZÜLDÜ
- **Kök sebep (v339):** Android uygulamasında `tamEkranIste()` web Fullscreen API'sini çağırıyordu; WebView'de bu Capacitor'ün özel görünümünü açıp web görünümünü yeniden kuruyordu → kapak açılınca 0,2–0,7 sn gri/boş ekran, raf kayması, sıçrama. Artık `yerelMi()` ise web tam ekran çağrılmaz; çubukları yalnız `yerelTam` (MfKilit) gizler. **Bunu geri getirme.** Web (PWA) eskisi gibi.
- v338: `MainActivity` çubuk payını kalem modunda dondurur (`sabitPay`; MfKilitPlugin `tamEkran` gizlemeden önce yazar) → çubuk gizlenince web görünümü yeniden boyutlanmaz; çubuk şeritleri lacivert kalır. Klavye payı yine uygulanır.
- v336: açılışta tam ekran görüntüleyici kurulmadan önce (adim3), `kaTaze` takılmada animasyonu baştan oynatır. v337: kütüphane alt pencereleri aşağı çekince kapanır (`ksKapat`), Kaydet'te İndir basılı görünür ve kaydedince kapanır.
- Teşhis yöntemi işe yaradı: ekran kaydı → `ffprobe` kare zamanları (boşluklar) + kare kare temas sayfası. Kayıt değişken kare hızlı; ekran durgunken 1 sn'lik "boşluklar" takılma değildir.

## 7h. Play testinden SONRA yapılacaklar
- v341: gizlilik metni (uygulama içi) not defterleri + ML Kit el yazısı eklendi, tarih 2 Aralık. **Sitedeki Blogger sayfası Mustafa tarafından aynı metinle güncellenmeli.**
- v340'ta yapıldı: gizli kadran 1 sn, Yolculuk animasyonları sekme kapalıyken durur (yoklama ve backdrop-filter zaten sorunsuzdu).
- Performans (Sonnet taraması, ölçümsüz): açılışta 30 eşzamanlı betik + 354 KB CSS → Yolculuk/Salon/paylaşım kartı tembel yükleme; kütüphane listeleri artımlı çizim; kalıcı `will-change` ve büyük gölgeler. Riskli olmayan hızlılar (istenirse önce): gizli sekmede kadran 1 sn, Yolculuk `iz-hale/iz-zipla` animasyonları sekme kapalıyken durdur, arka planda 2 sn `ekranAcik` yoklaması, kapalı pencerelerde `backdrop-filter`.
- Defter kaydı sayfa bazlı saklama (şu an tüm defter tek kayıt). kalem-hiz dalı kararı (alınırsa main'e rebase, SURUM yeniden numaralanır).

## 8. Geçmiş özet
- v264–269 sayaç büyüme/küçülme geçişi (telefon CSS+FLIP, tablet ölçüm + Web Animations); kitap rafı.
- v270–286 kadran geçiş düzeltmesi, kitap içi dikey raf, soru defterleri, Salon Ödüller köşesi + müzik, kalem şekil/mühür araçları, kapak simgeleri.
- v287–298 vurgu rengi sistemi, 10 renk, yeni logo glifi.
- v299–302 yeni kadranlar · v303–304 iki renkli temalar + turuncunun temaya bağlanması · v305 kadran önizlemeleri · v306 defter kapağı açılışı · v307 iki renkli kitap/defter kapakları · v308 istatistik grafiği vurgu sütunu temaya bağlandı; iki renkli temada raf, dikey sırtlar ve defterler her biri kendi sırasına göre dönüşümlü (`renkOf(ad,sira)`, `DFS`) — yan yana aynı renk gelmez; aynı ders görünümler arasında farklı renkte olabilir (bilinçli).

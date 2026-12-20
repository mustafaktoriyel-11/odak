// ================= GİZLİLİK POLİTİKASI (uygulama içinde) =================
// Gizlilik bağlantıları siteye gitmek yerine bu pencereyi açar (çevrimdışı da çalışır).
// METİN SİTEDEKİYLE AYNI TUTULMALI: https://www.mustafaktoriyel.com/p/gizlilik-politikasi.html
// (kaynak: projede claude/gizlilik-politikasi-v2.txt). Politika değişirse ikisi birlikte güncellenir.
(function(){
  var WEB='https://www.mustafaktoriyel.com/p/gizlilik-politikasi.html';
  var TARIH='20 Aralık 2026';
  var B=[
    ['','Bu politika mustafaktoriyel.com sitesini ve MF Odak uygulamasını (web sürümü odak.mustafaktoriyel.com ve Google Play\'deki Android uygulaması) kapsar. Veri sorumlusu: Mustafa Gökdemir.',
       '<b>Kısaca:</b> MF Odak\'ta hesap yok, kayıt yok, reklam yok. Çalışma verilerin kendi telefonunda kalır. Telefondan çıkan bilgiler yalnızca aşağıda yazanlardır.'],
    ['1. Telefonda kalan veriler','Çalışma seansların, deneme sonuçların, haftalık programın, Yolculuk (Matematiğin İzinde) ilerlemen, kademen ve cevapların, mantık molası sonuçların, Kütüphane\'ye eklediğin PDF\'ler, fotoğraflar, notlar ve dosyalar, not defterlerin, bunların üzerine kalemle yaptığın çizimler ve ayarların yalnızca cihazında saklanır (web sürümünde tarayıcı depolamasında, Android uygulamasında uygulamanın kendi depolamasında). Bu veriler bize gönderilmez. Silinen kayıtlar 30 gün çöp kutusunda kalır; çalışma kayıtları en fazla 1 yıl saklanır. Uygulamayı kaldırırsan ya da tarayıcı verilerini silersen bu veriler geri getirilemez; taşımak için uygulamadaki "Yedek al" özelliğini kullanabilirsin. Yedek dosyası cihazına kaydedilir, bize gönderilmez.'],
    ['2. Anonim kullanım sayacı','Uygulama günde en fazla bir kez şu bilgileri gönderir: rastgele üretilmiş bir cihaz numarası (ör. C-123456), platform türü (Android, iPhone, bilgisayar), uygulamanın nasıl açıldığı (kurulu uygulama, tarayıcı vb.), seçtiysen sınıf düzeyin ve alanın (ör. "12. sınıf, Sayısal") ve varsa koç kodu. Adın, telefon numaran, e-postan, konumun ya da çalışma kayıtların bu sayaçla gönderilmez. Bu bilgiler yalnızca kaç kişinin uygulamayı kullandığını ve uygulamanın hangi sınıflarda kullanıldığını toplu olarak görmek, içerikleri buna göre geliştirmek içindir; kimliğini belirlemek ya da reklam için kullanılmaz. Sınıfını seçmek zorunlu değildir; "Geç" dersen sınıf bilgisi gönderilmez. Sayaç kayıtları en fazla 12 ay tutulur. Yolculuk\'ta bir soru için \"Hata bildir\"i kullanırsan yalnızca sorunun numarası, listeden seçtiğin hata türü, sınıf düzeyin, cihaz numaran ve uygulama sürümü gönderilir; yazı yazılamaz ve kişisel bilgi gönderilmez. Bu bildirimler yalnızca hatalı soruları düzeltmek için kullanılır ve en fazla 12 ay tutulur.'],
    ['3. Koç takibi (isteğe bağlı)','Yalnızca hocandan aldığın koç kodunu girip onay verirsen açılır. Açıksa çalışma seansların (ders, süre, tarih), seans notların (konu, soru, doğru, yanlış sayıları) ve deneme sonuçların hocanın erişebildiği bir Google E-Tablolar tablosuna gönderilir; hocanın sana yazdığı mesajlar da uygulamada gösterilir. Kütüphane dosyaların, fotoğrafların ve çizimlerin koç takibi açık olsa bile gönderilmez. Bu veriler üçüncü kişilerle paylaşılmaz, satılmaz. Ayarlar › Koç kodunu kaldır ile gönderimi istediğin an durdurabilirsin. Kodu kaldırdığında hocana ayrıldığın bildirilir (yalnızca koç kodu, cihaz numarası ve zaman); henüz gönderilmemiş kayıtlar telefondan silinir, sonraki çalışmaların gönderilmez. 18 yaşından küçüksen koç takibi için velinin bilgilendirilmesi ve onay vermesi gerekir.'],
    ['4. Bildirimler','Android uygulamasında hatırlatmalar ve "süre doldu" alarmı telefonun kendi bildirim sistemiyle cihazda planlanır; bunun için hiçbir veri gönderilmez. Web sürümünde bildirimleri açarsan, bildirim gönderebilmek için tarayıcının verdiği bildirim anahtarı (token), seçtiğin saatler ve varsa koç kodu Google Firebase ve Google E-Tablolar üzerinden işlenir. Bildirimleri istediğin an kapatabilirsin.'],
    ['5. İçerik güncellemeleri','Yolculuk soruları, harita, kart ve görsel içerikleri ile puan hesaplama katsayıları güncel kalsın diye uygulama bunları odak.mustafaktoriyel.com adresinden indirir. Bu sırada kişisel veri gönderilmez; her internet isteğinde olduğu gibi barındırma hizmeti (GitHub Pages) IP adresi gibi teknik bilgileri kısa süre işleyebilir.',
       'Android uygulamasında not defteri başlığını kalemle yazınca tanıyan özellik, Google ML Kit\'in el yazısı modelini Google sunucularından bir kez indirir. Tanıma cihazında yapılır; yazdıkların ve çizimlerin gönderilmez. ML Kit, Google\'a teşhis ve kullanım ölçümü amacıyla cihaz modeli, Android sürümü, uygulama performansı ve dil ayarı gibi teknik bilgiler gönderebilir; bu bilgiler HTTPS ile şifrelenir ve üçüncü kişilerle paylaşılmaz.'],
    ['6. İzinler','Bildirim (hatırlatmalar ve süre bitti uyarısı), alarm ve hatırlatıcılar (süre doldu bildiriminin telefon kilitliyken gecikmemesi için; ayarı sen açarsın), ekran kilidi algılama (yalnızca Sıkı mod açıkken), titreşim ve ekranı açık tutma. Kamera yalnızca Kütüphane\'de "Fotoğraf çek"e dokunduğunda telefonun kamerasıyla açılır; galeriden dosya ya da fotoğraf yalnızca sen seçtiğinde eklenir. Çekilen ya da seçilen dosyalar cihazında kalır. Konum, rehber, mikrofon ve mesajlarına erişilmez.'],
    ['7. Puan hesaplama','Sonuç Simülatörüne girdiğin doğru-yanlış sayıları ve diploma notu yalnızca cihazında hesaplanır ve saklanır. "Tercih Robotu"na dokunursan hesaplanan puanların, sitemizdeki tercih robotu sayfasına bağlantı adresiyle iletilir.'],
    ['8. Paylaşma ve dışa aktarma','Paylaşım kartları ile Kütüphane\'den dışa aktardığın çizimli PDF ve görseller telefonunda oluşturulur; paylaşmayı seçersen telefonunun paylaşım menüsü kullanılır ve dosya yalnızca senin seçtiğin uygulamaya ya da kişiye gider. Geliştirici bu dosyalara erişmez.'],
    ['9. Site (mustafaktoriyel.com)','Site Blogger altyapısında çalışır; Blogger/Google çerez kullanabilir ve IP adresi gibi teknik bilgileri işleyebilir. Google Çeviri kullanılırsa çevrilen metin Google\'a gönderilir. Puan simülatörü ve tercih robotu hesaplamaları tarayıcında yapılır, sonuçlar bize gönderilmez. WhatsApp ve Instagram bağlantıları kendi gizlilik kurallarına tabidir.'],
    ['10. Yaş sınırı','MF Odak ortaokul, lise ve üniversite hazırlık öğrencileri için tasarlanmıştır. 13 yaşından küçükler uygulamayı veli gözetimi olmadan kullanmamalıdır.'],
    ['11. Saklama ve güvenlik','Sayaç ve koç takibi verileri Google altyapısında tutulur, HTTPS ile şifreli iletilir ve yurt dışındaki sunucularda saklanabilir. Koç takibi verileri koçluk bittiğinde ya da istediğinde silinir. Silme talepleri en geç 30 gün içinde karşılanır.'],
    ['12. Hakların (KVKK)','6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında verilerine erişme, düzeltilmesini, silinmesini isteme ve itiraz etme hakların var. Başvurular en geç 30 gün içinde yanıtlanır.'],
    ['13. Değişiklikler','Yeni bir özellik veri işleyişini değiştirirse bu sayfa güncellenir ve üstteki tarih değişir.'],
    ['14. İletişim','Mustafa Gökdemir<br>E-posta: <a href="mailto:mustafaktoriyel@outlook.com">mustafaktoriyel@outlook.com</a><br>Telefon / WhatsApp: <a href="https://wa.me/905435819240" target="_blank" rel="noopener">0543 581 92 40</a><br>Instagram: @mustafaktoriyel']
  ];
  var kok=null;
  function kur(){
    if(kok)return kok;
    var h='<div class="gzl-k"><div class="gzl-u"><b id="gzl-b">Gizlilik Politikası</b><button type="button" class="gzl-x" aria-label="Kapat">✕</button></div><div class="gzl-i"><small>Son güncelleme: '+TARIH+'</small>';
    B.forEach(function(s){if(s[0])h+='<h3>'+s[0]+'</h3>';for(var i=1;i<s.length;i++)h+='<p>'+s[i]+'</p>';});
    h+='<p class="gzl-w"><a href="'+WEB+'" target="_blank" rel="noopener" data-gzl-web>Sitede aç</a></p></div></div>';
    kok=document.createElement('div');kok.id='gzl';kok.setAttribute('role','dialog');kok.setAttribute('aria-modal','true');kok.setAttribute('aria-labelledby','gzl-b');
    kok.innerHTML=h;document.body.appendChild(kok);
    kok.addEventListener('click',function(e){if(e.target===kok||(e.target.closest&&e.target.closest('.gzl-x')))kapatTus();});
    return kok;
  }
  function kapat(){if(kok)kok.classList.remove('acik');}
  function kapatTus(){kapat();if(window.LEX_GERI)LEX_GERI.dus('gizlilik');}
  function ac(){
    var k=kur();if(k.classList.contains('acik'))return;
    k.classList.add('acik');var i=k.querySelector('.gzl-i');if(i)i.scrollTop=0;
    if(window.LEX_GERI)LEX_GERI.ekle('gizlilik',kapat);
  }
  window.MF_GIZLILIK=ac;
  // uygulamadaki tüm "Gizlilik" bağlantıları (alt imza, koç onayı) pencereyi açar; "Sitede aç" siteye gider
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href*="gizlilik-politikasi"]');
    if(!a||a.hasAttribute('data-gzl-web'))return;
    e.preventDefault();e.stopPropagation();ac();
  },true);
})();

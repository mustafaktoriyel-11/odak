/* Android uygulaması (Capacitor) köprüsü. Web'de (tarayıcı/PWA) hiçbir şey yapmaz.
   - Sistem açılış ekranı, web sayfasının ilk karesi çizilince kapanır (aynı zemin rengi → tek akış).
   - navigator.share / canShare: uygulamada WebView'de yok; Filesystem + Share eklentileriyle aynı arayüz sağlanır,
     böylece mevcut paylaşma kodu (mantık sonucu, kütüphane, yedek) değişmeden çalışır. Vazgeçilince AbortError fırlatır.
   - <a download>: WebView indirmez; dosya telefonun Belgeler › MF Odak klasörüne kaydedilir.
   - MF_DOSYA_KAYDET(blob, ad): dosyayı Belgeler › MF Odak klasörüne kalıcı kaydeder (yedek için). Söz: {yol, uri} */
(function(){
  var CAP=window.Capacitor;if(!CAP)return;
  var P=CAP.Plugins||{},Fs=P.Filesystem,Sh=P.Share,SS=P.SplashScreen;
  try{document.documentElement.classList.add('mf-uygulama');}catch(e){}
  if(SS)try{requestAnimationFrame(function(){requestAnimationFrame(function(){SS.hide({fadeOutDuration:180});});});}catch(e){}

  var PARCA=3*1024*1024;  // büyük dosyalar köprüden tek seferde geçmez: 3 MB'lık parçalar
  function b64(blob){return new Promise(function(ok,hata){var r=new FileReader();r.onload=function(){var s=String(r.result||''),i=s.indexOf(',');ok(i<0?'':s.slice(i+1));};r.onerror=function(){hata(r.error||new Error('okunamadi'));};r.readAsDataURL(blob);});}
  function temiz(ad){return String(ad||'dosya').replace(/[\\\/:*?"<>|\u0000-\u001f]+/g,'_').slice(0,120)||'dosya';}
  async function yaz(blob,yol,klasor){
    var w=null;
    for(var o=0;o<Math.max(1,blob.size);o+=PARCA){
      var d=await b64(blob.slice(o,o+PARCA));
      if(o===0)w=await Fs.writeFile({path:yol,data:d,directory:klasor,recursive:true});
      else await Fs.appendFile({path:yol,data:d,directory:klasor});
    }
    var uri=w&&w.uri;
    if(!uri){var g=await Fs.getUri({path:yol,directory:klasor});uri=g&&g.uri;}
    return uri;
  }
  window.MF_DOSYA_KAYDET=async function(blob,ad){
    if(!Fs)throw new Error('Dosya sistemi yok');
    ad=temiz(ad);
    try{if(Fs.checkPermissions){var iz=await Fs.checkPermissions();if(iz&&iz.publicStorage&&iz.publicStorage!=='granted'&&Fs.requestPermissions)await Fs.requestPermissions();}}catch(e){}
    var uri=await yaz(blob,'MF Odak/'+ad,'DOCUMENTS');
    return {yol:'Belgeler › MF Odak › '+ad,uri:uri};
  };

  if(Fs&&Sh){
    navigator.canShare=function(d){return !!d;};
    navigator.share=async function(d){
      d=d||{};var dosyalar=[],fl=d.files||[];
      for(var i=0;i<fl.length;i++)dosyalar.push(await yaz(fl[i],'mf-paylas/'+temiz(fl[i].name||('dosya-'+i)),'CACHE'));
      var baslik=d.title||'MF Odak',o={title:baslik,dialogTitle:baslik};
      var metin=[d.text,d.url].filter(Boolean).join(' ');if(metin)o.text=metin;
      if(dosyalar.length)o.files=dosyalar;
      try{await Sh.share(o);}
      catch(e){
        if(/cancel|iptal|dismiss/i.test(String(e&&(e.message||e)))){var x=new Error('Paylaşım iptal edildi');x.name='AbortError';throw x;}
        throw e;
      }
    };
    // önceki oturumlarda paylaşılan geçici dosyalar (büyük PDF/yedek) önbellekte birikmesin
    setTimeout(function(){try{Fs.rmdir({path:'mf-paylas',directory:'CACHE',recursive:true}).catch(function(){});}catch(e){}},15000);
  }

  // Kilit ekranı / bildirim alanı sayacı (yerel eklenti MfKilit). Sayaç durumu değişince 01-sayac.js çağırır.
  var KL=P.MfKilit;
  if(KL){
    var sonDurum='',izinSoruldu=false;
    // Süre bitişi için telefonun kendi alarm bildirimi: uygulama arka plandayken ya da ekran kilitliyken de çalar
    var LNp=P.LocalNotifications,kanalHazir=null;
    function sureKanal(){if(!kanalHazir)kanalHazir=LNp.createChannel({id:'sure-pi',name:'Süre doldu',description:'Odak turu ya da mola bitince (π Çanı)',importance:5,visibility:1,vibration:true,sound:'mf_alarm.ogg'}).catch(function(){});return kanalHazir;}
    // alarm titreşimi (yerel): sessiz, kilitli ya da uçak modunda da bitişte titrer
    function titresimKur(s){try{if(s&&s.calisiyor&&!s.serbest&&s.zaman>Date.now()+3000)KL.titresimKur({zaman:s.zaman}).catch(function(){});else KL.titresimIptal().catch(function(){});}catch(e){}}
    window.MF_TITRET=function(){try{KL.titret().catch(function(){});}catch(e){}};
    window.MF_TITRET_DUR=function(){try{KL.titretDur().catch(function(){});}catch(e){}};
    function sureBildirim(s){titresimKur(s);if(!LNp)return;
      LNp.cancel({notifications:[{id:7100}]}).catch(function(){}).then(function(){
        if(!(s&&s.calisiyor&&!s.serbest&&s.zaman>Date.now()+3000))return;
        return sureKanal().then(function(){return LNp.schedule({notifications:[{id:7100,title:s.calis?'Odak turu bitti':'Mola bitti',body:s.calis?'Süre doldu. Mola zamanı!':'Mola bitti, odaklanma zamanı.',
          schedule:{at:new Date(s.zaman),allowWhileIdle:true},channelId:'sure-pi',sound:'mf_alarm.ogg',smallIcon:'mf_bildirim',iconColor:'#FF8A1F'}]});});
      }).catch(function(){});}
    // uygulama açıkken süre biterse uygulamanın kendi zili çalar; telefon bildirimi tekrar etmesin
    window.MF_SURE_GORULDU=function(){try{KL.titresimIptal().catch(function(){});}catch(e){}if(!LNp)return;LNp.cancel({notifications:[{id:7100}]}).catch(function(){});if(LNp.removeDeliveredNotifications)LNp.removeDeliveredNotifications({notifications:[{id:7100}]}).catch(function(){});};
    // Android 12+: "Alarmlar ve hatırlatıcılar" izni kapalıysa süre doldu bildirimi telefon uykudayken dakikalarca gecikebilir.
    // İlk tur başlayınca (bildirim izninden sonra) kısa bir açıklamayla sistem ayarı açılır; en çok 3 kez, aralarında 3 gün.
    var sonS=null,ALM_K='mf-alarm-izin';
    function almSor(){
      if(!LNp||!LNp.checkExactNotificationSetting||!LNp.changeExactNotificationSetting)return;
      var k={n:0,t:0};try{k=JSON.parse(localStorage.getItem(ALM_K)||'null')||k;}catch(e){}
      if(k.n>=3||Date.now()-k.t<3*864e5||document.hidden)return;
      LNp.checkExactNotificationSetting().then(function(r){
        if(!r||r.exact_alarm==='granted')return;
        var p=document.getElementById('alm-izn');if(!p)return;
        k.n++;k.t=Date.now();try{localStorage.setItem(ALM_K,JSON.stringify(k));}catch(e){}
        p.classList.add('acik');if(window.LEX_GERI)LEX_GERI.ekle('alm',function(){p.classList.remove('acik');});
      }).catch(function(){});
    }
    function almKapat(){var p=document.getElementById('alm-izn');p.classList.remove('acik');if(window.LEX_GERI)LEX_GERI.dus('alm');}
    document.addEventListener('DOMContentLoaded',function(){   // bu dosya <head>'de yüklenir: pencere henüz yok
      var p=document.getElementById('alm-izn');if(!p)return;
      document.getElementById('alm-izn-sonra').addEventListener('click',almKapat);
      document.getElementById('alm-izn-ac').addEventListener('click',function(){
        almKapat();window.MF_AYARDA=true;   // ayardayken sıkı mod "dışarı çıktın" saymasın (01-sayac.js)
        LNp.changeExactNotificationSetting().catch(function(){}).then(function(){
          setTimeout(function(){window.MF_AYARDA=false;},1500);
          if(sonS){sonDurum='';window.MF_KILIT(sonS);}   // izin verildiyse bildirimi tam zamanlı yeniden kur
        });
      });
    });
    window.MF_KILIT=function(s){
      sonS=s;var a=JSON.stringify(s);if(a===sonDurum)return;sonDurum=a;sureBildirim(s);
      if(s.gizle){KL.gizle().catch(function(){});return;}
      var yaz=function(){KL.goster(s).catch(function(){});};
      if(!izinSoruldu&&s.calisiyor){izinSoruldu=true;var y2=function(){yaz();if(!s.serbest)setTimeout(almSor,600);};KL.izinIste().then(y2,y2);}else yaz();
    };
    KL.addListener('eylem',function(e){try{if(window.MF_KILIT_EYLEM)window.MF_KILIT_EYLEM(e&&e.eylem);}catch(x){}});
  }

  function bildir(t){
    try{var d=document.createElement('div');d.textContent=t;
      d.style.cssText='position:fixed;left:16px;right:16px;bottom:calc(84px + env(safe-area-inset-bottom));z-index:99999;background:#141B3F;color:#fff;padding:12px 14px;border-radius:12px;font:14px/1.4 Roboto,Arial,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3);text-align:center';
      document.body.appendChild(d);setTimeout(function(){d.remove();},3500);}catch(e){}
  }
  document.addEventListener('click',function(e){
    var a=e.target&&e.target.closest&&e.target.closest('a[download]');
    if(!a||!Fs)return;
    e.preventDefault();
    var ad=a.getAttribute('download')||'dosya';
    fetch(a.href).then(function(r){return r.blob();})
      .then(function(b){return window.MF_DOSYA_KAYDET(b,ad);})
      .then(function(k){bildir('Kaydedildi: '+k.yol);})
      .catch(function(){bildir('Dosya kaydedilemedi.');});
  },true);
})();

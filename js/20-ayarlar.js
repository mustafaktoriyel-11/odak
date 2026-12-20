// Ayarlar düğmesi (sıkı modun altında, yalnız simge): sınıf, kadran ve (açıldıktan sonra) bildirim ayarları tek sayfada.
(function(){
  'use strict';
  function $(i){return document.getElementById(i);}
  var btn=$('ay-btn'),p=$('ay-p');if(!btn||!p)return;
  var acik=false,saat=$('pm-saat'),eski=btn.parentNode;
  if(saat){saat.appendChild(btn);if(eski&&eski.classList.contains('ay-satir'))eski.remove();}
  function sinifYaz(){var f=window.MF_SINIF&&window.MF_SINIF(),e=$('ay-sinif-et');if(!e)return;
    if(!f){e.textContent='Seçilmedi';return;}
    var AL={SAY:'Sayısal',EA:'Eşit Ağırlık',SOZ:'Sözel',DIL:'Dil'};
    e.textContent=(f.sinif==='Mezun'?'Mezun':f.sinif+'. sınıf')+(f.alan&&AL[f.alan]?' · '+AL[f.alan]:'');}
  function ac(){if(acik)return;acik=true;sinifYaz();p.classList.add('acik');
    requestAnimationFrame(function(){requestAnimationFrame(function(){p.classList.add('gor');});});
    if(window.LEX_GERI&&LEX_GERI.ekle)LEX_GERI.ekle('ay',kapat);}
  function kapat(){if(!acik)return;acik=false;p.classList.remove('gor');setTimeout(function(){if(!acik)p.classList.remove('acik');},280);}
  function kapatTikla(){if(window.LEX_GERI&&LEX_GERI.dus)LEX_GERI.dus('ay');kapat();}
  btn.addEventListener('click',ac);
  if(typeof ksKapat==='function')ksKapat(p,kapatTikla,p);
  // sürüm numarası (hangi sürümün kurulu olduğunu görmek için): sw.js içindeki mf-odak-vNNN
  fetch('sw.js',{cache:'no-store'}).then(function(r){return r.text();}).then(function(t){var m=t.match(/mf-odak-v(\d+)/);if(m)$('ay-surum').textContent='Sürüm '+m[1];}).catch(function(){});
  // gizli: sürüm yazısına 5 kez dokununca Yolculuk önizleme modu (tüm duraklar açık, yalnız bu cihaz) aç/kapa
  (function(){var e=$('ay-surum'),n=0,t=0;if(!e)return;e.addEventListener('click',function(){var s=Date.now();n=s-t<700?n+1:1;t=s;if(n<5)return;n=0;
    var acik=false;try{acik=localStorage.getItem('mf-iz-onizle')==='1';if(acik){localStorage.removeItem('mf-iz-onizle');localStorage.removeItem('mf-olcum');}else{localStorage.setItem('mf-iz-onizle','1');localStorage.setItem('mf-olcum','1');}}catch(x){}
    // aynı hareket performans ölçümünü de açar/kapatır (js/32-olcum.js; rapor düğmesi sürüm yazısının altında görünür)
    try{window.dispatchEvent(new Event('mf-olcum-degisti'));}catch(x){}
    var eski=e.textContent;e.textContent=acik?'Önizleme ve ölçüm kapandı':'Önizleme açık: tüm duraklar · ölçüm açık';e.classList.add('goster');setTimeout(function(){e.textContent=eski;e.classList.remove('goster');},2500);
    window.dispatchEvent(new Event('mf-sinif-degisti'));});})();
  $('ay-tamam').addEventListener('click',kapatTikla);
  // Uygulamayı paylaş: telefonun paylaşma ekranı; yoksa bağlantı panoya kopyalanır
  (function(){var b=$('ay-paylas'),y=b&&b.querySelector('span');if(!b)return;
    var M='MF Odak: YKS ve LGS için çalışma arkadaşın',L='https://play.google.com/store/apps/details?id=com.mustafaktoriyel.odak',eski=y.textContent,t=0;
    function de(s){y.textContent=s;clearTimeout(t);t=setTimeout(function(){y.textContent=eski;},2500);}
    function kopya(){var p;try{p=navigator.clipboard.writeText(M+' '+L);}catch(e){p=Promise.reject(e);}p.then(function(){de('Bağlantı kopyalandı');},function(){de('Paylaşılamadı');});}
    b.addEventListener('click',function(){
      if(!navigator.share){kopya();return;}
      var p;try{p=navigator.share({title:'MF Odak',text:M,url:L});}catch(e){kopya();return;}
      p.then(null,function(e){if(!(e&&e.name==='AbortError'))kopya();});});})();
  p.addEventListener('click',function(e){if(e.target===p)kapatTikla();});
  // sınıf: mevcut sınıf seçim sayfasını aç (07-sinif-sinav.js); kapanınca etiketi tazele
  $('ay-sinif').addEventListener('click',function(){var d=$('sn-deg');if(d)d.click();});
  try{new MutationObserver(sinifYaz).observe($('sn-p')||document.body,{attributes:true,attributeFilter:['class']});}catch(e){}
  addEventListener('storage',sinifYaz);
})();

// Vurgu rengi: html.mf-renk-<ad> sınıfı css'teki --m-* değişkenlerini ezer; localStorage 'mf-renk'. Mavi varsayılan (sınıf yok).
(function(){
  'use strict';
  var k=document.getElementById('ay-renk');if(!k)return;
  var R=[{v:'mavi',ad:'Mavi',c:'#1E3BD6'},{v:'lacivert',ad:'Lacivert',c:'#1A254F'},{v:'mor',ad:'Mor',c:'#661ED6'},{v:'murdum',ad:'Mürdüm',c:'#803080'},{v:'bordo',ad:'Bordo',c:'#992143'},{v:'petrol',ad:'Petrol',c:'#195965'},{v:'zumrut',ad:'Zümrüt',c:'#125D41'},{v:'haki',ad:'Haki',c:'#656036'},{v:'vizon',ad:'Vizon',c:'#897967'},{v:'grafit',ad:'Grafit',c:'#36383C'},
    {v:'sk',ad:'Sarı-Kırmızı',c:'#A90432',c2:'#FDB912'},{v:'sl',ad:'Sarı-Lacivert',c:'#163962',c2:'#FFED00'},{v:'sb',ad:'Siyah-Beyaz',c:'#151515',c2:'#FFFFFF'},{v:'bm',ad:'Bordo-Mavi',c:'#902F2F',c2:'#4FBFF0'}];
  var h=document.documentElement;
  function simdi(){var s='mavi';try{s=localStorage.getItem('mf-renk')||'mavi';}catch(e){}return R.some(function(r){return r.v===s;})?s:'mavi';}
  function uygula(v){R.forEach(function(r){h.classList.remove('mf-renk-'+r.v);});if(v!=='mavi')h.classList.add('mf-renk-'+v);
    var m=document.querySelector('meta[name=theme-color]'),r=R.filter(function(x){return x.v===v;})[0];if(m&&r)m.setAttribute('content',r.c);
    Array.prototype.forEach.call(k.querySelectorAll('button[data-v]'),function(b){var on=b.getAttribute('data-v')===v;b.classList.toggle('on',on);b.setAttribute('aria-checked',on?'true':'false');});
    if(window.MF_IST_YENILE)window.MF_IST_YENILE();if(window.MF_DNM_YENILE)window.MF_DNM_YENILE();if(window.MF_KT_YENILE)window.MF_KT_YENILE();}
  function dg(r){return '<button type="button" role="radio" data-v="'+r.v+'" style="--rk:'+r.c+(r.c2?';--rk2:'+r.c2:'')+'"><i aria-hidden="true"></i><span>'+r.ad+'</span></button>';}
  k.innerHTML=R.filter(function(r){return !r.c2;}).map(dg).join('')+'<div class="ay-renk-bas" role="presentation">İki renk</div><div class="ay-renk-ik" role="presentation">'+R.filter(function(r){return r.c2;}).map(dg).join('')+'</div>';
  k.addEventListener('click',function(e){var b=e.target.closest('button[data-v]');if(!b)return;var v=b.getAttribute('data-v');
    try{if(v==='mavi')localStorage.removeItem('mf-renk');else localStorage.setItem('mf-renk',v);}catch(x){}uygula(v);});
  uygula(simdi());
})();

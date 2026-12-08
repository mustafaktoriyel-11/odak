// ---- Küçük sayaç (Lex Odak'tan) ----
// Sayaç çalışırken ya da duraklatılmışken diğer sekmelerde ve belge/defter görüntüleyicide (kalemle çalışırken) köşede küçük sayaç.
// Dokununca Çalışma ekranına döner; sağdaki düğme duraklat/devam.
(function(){
  var PAUSE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6v12M15 6v12"/></svg>',
      PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.5 6.2v11.6L18 12z"/></svg>';
  var m=document.createElement('div');m.className='tb-mini';m.hidden=true;m.setAttribute('role','status');
  m.innerHTML='<button type="button" class="tm-git" aria-label="Çalışma ekranına dön"><span class="tm-ik"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="13" r="7.5"/><path d="M12 9.5V13l2.4 1.6M10 2.8h4M12 2.8v2.7"/></svg></span><span class="tm-sure"></span><span class="tm-ad"></span></button><button type="button" class="tm-dur"></button>';
  document.body.appendChild(m);
  var sure=m.querySelector('.tm-sure'),ad=m.querySelector('.tm-ad'),dur=m.querySelector('.tm-dur'),sonDur=null;
  function oku(){try{return JSON.parse(localStorage.getItem('pm-durum')||'null');}catch(e){return null;}}
  function bicU(ms){var s=Math.floor(ms/1000),dk=Math.floor(s/60),sa=Math.floor(dk/60);s%=60;return (sa?sa+':'+(dk%60<10?'0':'')+(dk%60):(dk<10?'0':'')+dk)+':'+(s<10?'0':'')+s;}
  function bic(ms){var s=Math.ceil(ms/1000),dk=Math.floor(s/60);s%=60;return (dk<10?'0':'')+dk+':'+(s<10?'0':'')+s;}
  function guncelle(){var _t=performance.now();try{return guncelle0.apply(this,arguments);}finally{if(window.MF_OLC_IS)MF_OLC_IS('mini sayaç',_t);}}
  function guncelle0(){
    var d=oku(),g=document.getElementById('kt-gor');
    m.classList.toggle('gor-acik',!!(g&&!g.hidden));
    if(!d||(!d.calisiyor&&!(d.basla&&d.kalan>0&&d.kalan<d.toplam))){m.hidden=true;return;}
    var k=d.calisiyor?Math.max(0,(d.bitis||0)-Date.now()):d.kalan;
    m.hidden=false;sure.textContent=d.serbest?bicU(d.toplam-k):bic(k);
    var mola=d.mod!=='odak'&&d.mod!=='deneme';
    ad.textContent=mola?'Mola':d.mod==='deneme'?'Deneme':(d.ders||'Odak');
    m.classList.toggle('mola',mola);m.classList.toggle('durdu',!d.calisiyor);
    if(sonDur!==!!d.calisiyor){sonDur=!!d.calisiyor;dur.innerHTML=d.calisiyor?PAUSE:PLAY;dur.setAttribute('aria-label',d.calisiyor?'Duraklat':'Devam et');}
  }
  m.querySelector('.tm-git').addEventListener('click',function(){var g=document.getElementById('kt-gor');if(g&&!g.hidden){var b=document.getElementById('kt-gor-geri');if(b)b.click();}if(window.MF_SAYFA)window.MF_SAYFA('sayac');});
  dur.addEventListener('click',function(){var b=document.getElementById('pm-basla');if(b){b.click();setTimeout(guncelle,50);}});
  setInterval(function(){if(!document.hidden)guncelle();},1000);guncelle();
  document.addEventListener('visibilitychange',function(){if(!document.hidden)guncelle();});
})();

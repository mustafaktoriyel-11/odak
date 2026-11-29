/* Matematiğin İzinde – harita canlıları (prototip: Kanada'da boz ayı).
   Yeni hayvan eklemek için: CANLILAR dizisine {id,x,y,olcek,cizim,animler,kart} ekle, çizimi yaz, css/uygulama.css'te ".cn-<id>" kurallarını ekle.
   x,y harita koordinatı (rota.json ile aynı); olcek 1 ≈ 100 harita birimi (saf harita ölçeği: haritayla orantılı büyür/küçülür; ekranda en çok c.azami px (vars. 65) olur); cizim() 100x100 kutuda, alt orta (50,95) zemine basar.
   animler: [{ad, sinif, sure(ms), ara:[min,max](sn) -> rastgele aralık, cift:(0-1) çift tekrar olasılığı, dokun:true -> dokununca oynar}]
   kart: {id: bilgi kartı, gecikme: ms}. Zamanlayıcı yalnızca ekranda görünür, Yolculuk sekmesi açık, sayfa görünür, hafif mod/azaltılmış hareket kapalıyken çalışır. */
(function(){
  'use strict';
  var NS='http://www.w3.org/2000/svg',W=2576,H=1438;

  function cam(x,y,s){return '<g transform="translate('+x+' '+y+') scale('+s+')"><rect x="-1.4" y="-3" width="2.8" height="5" rx="1" fill="#5B3A1E"/>'+
    '<path d="M-9 -1 L0 -15 L9 -1 Z M-7.5 -9 L0 -22 L7.5 -9 Z M-5.5 -17 L0 -29 L5.5 -17 Z" fill="#2F6B4F" stroke="#2F6B4F" stroke-width="2.4" stroke-linejoin="round"/>'+
    '<path d="M-5.5 -17 L0 -29 L2 -25 Z M-7.5 -9 L-2 -20 L-1 -12 Z" fill="#4C8A66" opacity=".75"/></g>';}

  function ayiCizim(){
    var k='#5E3B1B';
    return ''+
    '<defs><radialGradient id="cn-ayi-g" cx="42%" cy="32%" r="75%"><stop offset="0" stop-color="#B98650"/><stop offset=".6" stop-color="#9A6733"/><stop offset="1" stop-color="#8A5A2B"/></radialGradient>'+
    '<radialGradient id="cn-ayi-b" cx="50%" cy="40%" r="65%"><stop offset="0" stop-color="#EBCB9C"/><stop offset="1" stop-color="#D6A972"/></radialGradient></defs>'+
    // tayga: arkada çam kümesi
    cam(10,93,1)+cam(90,94,.9)+cam(20,98,1.25)+cam(82,98,1.1)+cam(0,98,.75)+cam(98,98,.7)+
    '<ellipse cx="53" cy="95" rx="36" ry="7.5" fill="#4A3014" opacity=".26"/><ellipse cx="50" cy="94" rx="31" ry="5.5" fill="#4A3014" opacity=".2"/>'+
    '<circle cx="31" cy="80" r="5.5" fill="#8A5A2B" stroke="'+k+'" stroke-width="2"/>'+
    // gövde
    '<ellipse cx="50" cy="70" rx="27" ry="25" fill="url(#cn-ayi-g)" stroke="'+k+'" stroke-width="2.6"/>'+
    '<ellipse cx="51" cy="74" rx="15" ry="16" fill="url(#cn-ayi-b)"/>'+
    // sol kol
    '<ellipse cx="26" cy="72" rx="8" ry="14" transform="rotate(16 26 72)" fill="url(#cn-ayi-g)" stroke="'+k+'" stroke-width="2.4"/>'+
    // arka ayaklar
    '<ellipse cx="34" cy="90" rx="12" ry="7.5" fill="#8A5A2B" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="34" cy="91" rx="6.5" ry="4" fill="#D6A972"/>'+
    '<ellipse cx="67" cy="90" rx="12" ry="7.5" fill="#8A5A2B" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="67" cy="91" rx="6.5" ry="4" fill="#D6A972"/>'+
    // sağ ön pati (el sallar)
    '<g class="pati"><ellipse cx="76" cy="72" rx="8" ry="14" transform="rotate(-16 76 72)" fill="url(#cn-ayi-g)" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="79" cy="83" rx="4" ry="3" fill="#D6A972" transform="rotate(-16 79 83)"/></g>'+
    // baş
    '<g class="bas">'+
      '<circle cx="30" cy="22" r="9" fill="#8A5A2B" stroke="'+k+'" stroke-width="2.4"/><circle cx="31" cy="23" r="4.8" fill="#D6A972"/>'+
      '<circle cx="70" cy="22" r="9" fill="#8A5A2B" stroke="'+k+'" stroke-width="2.4"/><circle cx="69" cy="23" r="4.8" fill="#D6A972"/>'+
      '<ellipse cx="50" cy="40" rx="25" ry="21" fill="url(#cn-ayi-g)" stroke="'+k+'" stroke-width="2.6"/>'+
      '<ellipse cx="55" cy="47" rx="13" ry="10" fill="url(#cn-ayi-b)" stroke="#B88A55" stroke-width="1.2"/>'+
      '<ellipse cx="38" cy="45" rx="4.2" ry="2.6" fill="#E58B6B" opacity=".4"/><ellipse cx="70" cy="44" rx="3.6" ry="2.4" fill="#E58B6B" opacity=".4"/>'+
      '<g class="gozler"><g class="goz"><ellipse cx="42" cy="36" rx="4.2" ry="5" fill="#2B1A0C"/><circle cx="43.4" cy="34.2" r="1.7" fill="#fff"/><circle cx="41" cy="38" r=".8" fill="#fff" opacity=".8"/></g>'+
      '<g class="goz"><ellipse cx="62" cy="36" rx="4.2" ry="5" fill="#2B1A0C"/><circle cx="63.4" cy="34.2" r="1.7" fill="#fff"/><circle cx="61" cy="38" r=".8" fill="#fff" opacity=".8"/></g></g>'+
      '<ellipse cx="55" cy="43" rx="4.6" ry="3.2" fill="#3A2412"/><ellipse cx="53.6" cy="41.9" rx="1.6" ry=".9" fill="#fff" opacity=".75"/>'+
      '<path class="agiz-k" d="M55 46 v2 M55 48 q-3.2 3 -6.4 .4 M55 48 q3.2 3 6.4 .4" stroke="#3A2412" stroke-width="1.8" fill="none" stroke-linecap="round"/>'+
      '<g class="agiz-a"><ellipse cx="55" cy="50.5" rx="6" ry="6.6" fill="#5A1E1A" stroke="#3A2412" stroke-width="1.6"/><ellipse cx="55" cy="54.5" rx="3.6" ry="2.4" fill="#E56A6A"/></g>'+
    '</g>';
  }

  var CANLILAR=[
    {id:'ayi',x:441,y:392,olcek:.85,cizim:ayiCizim,
     animler:[
       {ad:'kirp',sinif:'a-kirp',sure:230,ara:[4,9],cift:.3},
       {ad:'cevir',sinif:'a-cevir',sure:2600,ara:[10,18]},
       {ad:'esne',sinif:'a-esne',sure:2900,ara:[25,40]},
       {ad:'sal',sinif:'a-sal',sure:1050,dokun:true}],
     kart:null}   // kart opsiyonel: {id:'hudson',gecikme:600} verilirse dokununca bilgi kartı da açılır
  ];

  var rnd=function(a,b){return a+Math.random()*(b-a);},$=function(i){return document.getElementById(i);};
  var K=[];   // çalışma durumu: {c, el, gor, mesgul, tm:[], bekle}
  var io=null,calisiyor=false;

  function hareketsiz(){
    try{if(document.documentElement.classList.contains('mf-hafif'))return true;}catch(e){}
    try{if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return true;}catch(e){}
    return false;
  }
  function sekmeAcik(){var b=document.body;return !!b&&b.classList.contains('s-mantik')&&!!$('iz-ic')&&!!$('iz-canli');}

  function kur(){
    var ic=$('iz-ic');if(!ic)return;
    var kat=$('iz-canli');
    if(kat&&kat.parentNode===ic&&K.length&&K[0].el&&K[0].el.isConnected){return;}   // zaten var: ikinci kez ekleme
    if(kat)kat.remove();
    durdur();K=[];
    kat=document.createElementNS(NS,'svg');kat.setAttribute('id','iz-canli');kat.setAttribute('viewBox','0 0 '+W+' '+H);kat.setAttribute('preserveAspectRatio','none');kat.setAttribute('aria-hidden','true');
    var h='';
    CANLILAR.forEach(function(c){
      h+='<g class="cn cn-'+c.id+'" data-cn="'+c.id+'" style="transform:translate('+c.x+'px,'+c.y+'px) scale(calc('+c.olcek+'*min(1,calc('+(c.azami||65)/100+'/('+c.olcek+'*var(--ks,.3)))))) translate(-50px,-95px)">'+c.cizim()+'</g>';
    });
    kat.innerHTML=h;ic.appendChild(kat);
    if(io){try{io.disconnect();}catch(e){}}
    io=window.IntersectionObserver?new IntersectionObserver(function(es){es.forEach(function(e){
      for(var i=0;i<K.length;i++)if(K[i].el===e.target)K[i].gor=e.isIntersecting;});guncelle();},{threshold:0.2}):null;
    CANLILAR.forEach(function(c){
      var el=kat.querySelector('[data-cn="'+c.id+'"]'),d={c:c,el:el,gor:!io,mesgul:false,tm:[]};K.push(d);if(io)io.observe(el);
    });
    guncelle();
  }

  function temizle(d){d.tm.forEach(clearTimeout);d.tm=[];d.mesgul=false;d.c.animler.forEach(function(a){d.el.classList.remove(a.sinif);});}
  function durdur(){K.forEach(temizle);calisiyor=false;}

  function planla(d,a,bekle){
    if(a.dokun)return;
    d.tm.push(setTimeout(function(){
      if(!d._calisiyor)return;
      var ic=$('iz-ic');
      // harita sürüklenirken/yakınlaşırken (iz-ic.hareket) ya da başka animasyon oynarken tetikleme: kısa süre sonra yeniden dene
      if((d.mesgul&&a.ad!=='kirp')||d.el.getBoundingClientRect().width<8||(ic&&ic.classList.contains('hareket')))return planla(d,a,1200);
      oynat(d,a);
      planla(d,a,a.sure+(a.cift?400:0)+rnd(a.ara[0],a.ara[1])*1000);
    },bekle!=null?bekle:rnd(a.ara[0],a.ara[1])*1000));
  }
  function oynat(d,a,bitti){
    var el=d.el,cift=a.cift&&Math.random()<a.cift,n=cift?2:1;
    var uz=a.ad!=='kirp';if(uz)d.mesgul=true;   // göz kırpma diğer animasyonların üstüne binebilir
    function bir(i){
      el.classList.remove(a.sinif);void el.getBoundingClientRect();el.classList.add(a.sinif);
      d.tm.push(setTimeout(function(){el.classList.remove(a.sinif);
        if(i+1<n)d.tm.push(setTimeout(function(){bir(i+1);},170));
        else{if(uz)d.mesgul=false;if(bitti)bitti();}},a.sure));
    }
    bir(0);
  }
  function guncelle(){
    var uygun=document.visibilityState!=='hidden'&&sekmeAcik()&&!hareketsiz()&&K.length>0;
    // her canlı kendi görünürlüğüne göre: görünmeyen canlının zamanlayıcıları durur
    var herhangi=false;
    K.forEach(function(d){
      var ok=uygun&&d.gor;
      if(ok){herhangi=true;if(!d._calisiyor){d._calisiyor=true;calisiyor=true;d.c.animler.forEach(function(a){planla(d,a);});}}
      else if(d._calisiyor){d._calisiyor=false;temizle(d);}
    });
    calisiyor=herhangi;
  }

  // dokunma: 18-izinde.js durakDokun başında çağırır (harita koordinatı); canlıya denk gelirse el salla + kart aç
  function yut(hx,hy){
    var ic=$('iz-ic');if(!ic||!K.length)return false;
    var r=ic.getBoundingClientRect(),sc=r.width/W,px=r.left+hx*sc,py=r.top+hy*sc;
    for(var i=0;i<K.length;i++){
      var d=K[i],b=d.el.getBoundingClientRect(),pay=10;
      if(!b.width)continue;
      if(px>=b.left-pay&&px<=b.right+pay&&py>=b.top-pay&&py<=b.bottom+pay){selam(d);return true;}
    }
    return false;
  }
  function selam(d){
    var c=d.c,kart=c.kart,sal=c.animler.filter(function(a){return a.dokun;})[0];
    function ac(){if(kart&&window.MF_IZ_BILGI)window.MF_IZ_BILGI(kart.id);}
    if(d.salTm)return;
    if(hareketsiz()||!sal){ac();return;}
    d.salTm=1;d.tm.forEach(clearTimeout);d.tm=[];d.mesgul=true;
    d.c.animler.forEach(function(a){if(!a.dokun)d.el.classList.remove(a.sinif);});
    d.el.classList.remove(sal.sinif);void d.el.getBoundingClientRect();d.el.classList.add(sal.sinif);
    setTimeout(ac,kart?kart.gecikme:0);
    setTimeout(function(){d.el.classList.remove(sal.sinif);d.salTm=0;d.mesgul=false;d._calisiyor=false;guncelle();},sal.sure+100);
  }

  window.MF_CANLI={yut:yut,liste:CANLILAR,kur:kur,durum:function(){return K.map(function(d){return {id:d.c.id,gor:d.gor,calisiyor:!!d._calisiyor,sinif:d.el.getAttribute('class')};});}};

  window.addEventListener('mf-iz-hazir',kur);
  document.addEventListener('visibilitychange',guncelle);
  try{new MutationObserver(guncelle).observe(document.body,{attributes:true,attributeFilter:['class']});}catch(e){}
  try{new MutationObserver(guncelle).observe(document.documentElement,{attributes:true,attributeFilter:['class']});}catch(e){}
  try{var mq=matchMedia('(prefers-reduced-motion: reduce)');(mq.addEventListener||mq.addListener).call(mq,'change',guncelle);}catch(e){}
  kur();
})();

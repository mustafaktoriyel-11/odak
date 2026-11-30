// ================= MATEMATİK SALONU (Oslo · kademe atlama tören salonu) =================
// Veri: veri/salon.json (görsel üzerindeki madalyon/platform ölçüleri, % koordinat) · Görseller: img/salon/ · Tören sesi: ses/tema/toren.m4a
// Kademe hesabı js/18-izinde.js'de (window.MF_IZ_KADEME); burada yeni hesap yok. Kancalar: MF_SALON.isaret / dokun / tore / ac
// Kayıt: 'mf-salon-kademe' = son görülen kademe, 'mf-salon-tarih' = {kademe no: 'YYYY-MM-DD'} (kazanılma günü, bilinenler)
(function(){
  var $=function(id){return document.getElementById(id);};
  var KK='mf-salon-kademe',KT='mf-salon-tarih';
  var OSLO={x:1293.43,y:338.56};            // lon 10.75, lat 59.91 · tasarim/harita/proj.json (Gall stereografik)
  var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
  function mtBilgi(no){var a=D&&D.matematikci&&D.matematikci[no-1];return a||{ad:'',alt:''};}
  var D=null,yuk=null,ekran=null,kutu=null,AC=null;
  function esc(x){return String(x==null?'':x).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function depo(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function yaz(k,v){try{localStorage.setItem(k,v);}catch(e){}}
  function gorulen(){var v=parseInt(depo(KK),10);return isNaN(v)?0:v;}
  function tarihler(){try{return JSON.parse(depo(KT)||'{}')||{};}catch(e){return {};}}
  function tarihYaz(no){var t=tarihler();if(!t[no]){var d=new Date(),i=function(n){return (n<10?'0':'')+n;};t[no]=d.getFullYear()+'-'+i(d.getMonth()+1)+'-'+i(d.getDate());yaz(KT,JSON.stringify(t));}}
  function tarihAd(no){var s=tarihler()[no];if(!s)return '';var p=s.split('-');return (+p[2])+' '+AY[+p[1]-1]+' '+p[0];}
  function az(){return (window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)||document.documentElement.classList.contains('mf-hafif');}
  function veri(){
    if(D)return Promise.resolve(D);
    if(!yuk)yuk=fetch('veri/salon.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){D=d;return d;})['catch'](function(e){yuk=null;throw e;});
    return yuk;
  }
  function geriKayit(k,fn){var G=window.LEX_GERI;if(G&&G.ekle&&G.ust()!==k)G.ekle(k,fn);}
  function geriDus(k){var G=window.LEX_GERI;if(G&&G.dus&&G.ust()===k)G.dus(k);}

  // ---------- haritadaki Oslo işareti (js/18-izinde.js haritaSvg çağırır) ----------
  function isaret(){
    var gece=document.documentElement.classList.contains('mf-gece'),ik=window.MF_IZ_KADEME&&MF_IZ_KADEME(),yeni=ik&&gorulen()&&ik.kademe>gorulen();
    return '<g class="iz-salon'+(yeni?' yeni':'')+'" style="transform:translate('+OSLO.x+'px,'+OSLO.y+'px) scale(var(--kd,1))">'+
      '<circle class="sl-hale" r="40" fill="#FF8A1F"/>'+
      '<circle r="27" fill="#141B3F" stroke="#FF8A1F" stroke-width="4"/>'+
      '<g fill="none" stroke="#FFD27A" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">'+
        '<path d="M-13 -5 A13 13 0 0 1 13 -5 Z"/><path d="M0 -18 V-22"/>'+
        '<path d="M-10 -2 V10 M-3.4 -2 V10 M3.4 -2 V10 M10 -2 V10"/><path d="M-15 13 H15"/></g>'+
      '<text y="52" text-anchor="middle" font-size="21" font-weight="800" font-family="system-ui,sans-serif" fill="'+(gece?'#FFD9A8':'#141B3F')+'" stroke="'+(gece?'#0B1030':'#fff')+'" stroke-width="5.5" paint-order="stroke" stroke-linejoin="round">Matematik Salonu</text>'+
      '<circle r="44" fill="transparent"/></g>';
  }
  function dokun(hx,hy,kd,ks){
    kd=kd||1;var d=Math.hypot(hx-OSLO.x,hy-OSLO.y),r=Math.max(36*kd,22/(ks||1));
    var et=Math.abs(hx-OSLO.x)<=Math.max(88*kd,r)&&hy>OSLO.y&&hy<=OSLO.y+62*kd;   // etiket alanı
    if(d<=r||et){ac();return true;}return false;
  }

  // ---------- ses: yalnız tören başında bir kez, ses tercihi açıksa; dosya yoksa sessiz ----------
  var AUD=null;
  function sesCal(){
    sesDur(true);
    if(depo('mf-iz-ses')!=='1')return;
    try{var a=new Audio('ses/tema/toren.m4a');a.preload='auto';a.volume=.8;AUD=a;a.onerror=a.onended=function(){if(AUD===a)AUD=null;};
      var p=a.play();if(p&&p.catch)p.catch(function(){});}catch(e){AUD=null;}
  }
  function sesDur(hemen){var a=AUD;AUD=null;if(!a)return;
    if(hemen){try{a.pause();}catch(e){}return;}
    var n=0,t=setInterval(function(){n++;try{a.volume=Math.max(0,a.volume-.1);}catch(e){}if(n>=8){clearInterval(t);try{a.pause();}catch(e){}}},100);}
  // ---------- v279: salon müziği — Grieg, Peer Gynt, Anitra'nın Dansı (ilk bölüm, Musopen Symphony, kamu malı) ----------
  // ses/tema/salon.m4a; yalnız ses tercihi açıksa (mf-iz-ses, duraklardaki müzik düğmesiyle aynı), alçak seste döngü; tören sesi bitince başlar
  var MZ=null,mzT=0,MZ_SES=.32;
  function sesAcik(){return depo('mf-iz-ses')==='1';}
  function muzikBasla(){
    if(MZ||!sesAcik()||document.hidden||!ekran||!ekran.classList.contains('acik'))return;
    if(AUD&&!AUD.ended&&!AUD.paused){var b=AUD;b.addEventListener('ended',function(){muzikBasla();},{once:true});return;}
    try{var a=new Audio('ses/tema/salon.m4a');a.loop=true;a.preload='auto';a.volume=0;MZ=a;
      a.onerror=function(){if(MZ===a)MZ=null;};
      var p=a.play();if(p&&p.catch)p.catch(function(){if(MZ===a)MZ=null;});
      mzSoldur(a,MZ_SES,1600);}catch(e){MZ=null;}
    sesDugme();
  }
  function mzSoldur(a,hedef,ms,sonra){clearInterval(mzT);var bas=a.volume,n=Math.max(1,Math.round(ms/80)),i=0;
    mzT=setInterval(function(){i++;try{a.volume=Math.max(0,Math.min(1,bas+(hedef-bas)*i/n));}catch(e){}if(i>=n){clearInterval(mzT);if(sonra)sonra();}},80);}
  function muzikDur(hemen){var a=MZ;MZ=null;sesDugme();if(!a)return;
    if(hemen){clearInterval(mzT);try{a.pause();}catch(e){}return;}
    mzSoldur(a,0,700,function(){try{a.pause();a.removeAttribute('src');a.load();}catch(e){}});}
  function sesDugme(){var b=ekran&&ekran.querySelector('.sl-ses');if(!b)return;var on=sesAcik();
    b.innerHTML='<svg class="ic" aria-hidden="true"><use href="#'+(on?'i-ses-ac':'i-ses-kapali')+'"/></svg>';
    b.setAttribute('aria-label',on?'Müziği kapat':'Müziği aç');b.setAttribute('aria-pressed',on?'true':'false');}
  document.addEventListener('visibilitychange',function(){if(MZ){try{if(document.hidden)MZ.pause();else{var p=MZ.play();if(p&&p.catch)p.catch(function(){});}}catch(e){}}});
  document.addEventListener('visibilitychange',function(){if(AUD){try{if(document.hidden)AUD.pause();else{var p=AUD.play();if(p&&p.catch)p.catch(function(){});}}catch(e){}}});

  // ---------- yerleşim: görsel kutusu (madalyon/platform katmanları görselle aynı kutuda) ----------
  function yerles(){
    if(!ekran||!D)return;
    var vw=ekran.clientWidth,vh=ekran.clientHeight,yatay=vw/vh>1.1,G=yatay?D.yatay:D.dikey,W=G.en,H=G.boy;
    var mn=1,mx=0;G.madalyon.forEach(function(m){mn=Math.min(mn,m.x-m.rx);mx=Math.max(mx,m.x+m.rx);});
    var need=(mx-mn)/100+.09,s=Math.max(Math.min(Math.max(vw/W,vh/H),vw/(need*W)),vw/W),iw=W*s,ih=H*s;
    var top=ih>=vh?-(ih-vh)*.25:(vh-ih);
    kutu.style.cssText='left:'+((vw-iw)/2).toFixed(1)+'px;top:'+top.toFixed(1)+'px;width:'+iw.toFixed(1)+'px;height:'+ih.toFixed(1)+'px;--u:'+iw.toFixed(1)+'px';
    kutu.className='sl-kutu '+(yatay?'yatay':'dikey')+(ih<vh?' bosluk':'');
    return {yatay:yatay,G:G};
  }
  var SON=null; // son çizilen yön
  function render(ik,eksik){
    var r=yerles();if(!r)return;
    var G=r.G,key=r.yatay?'y':'d';
    if(SON===key&&kutu.querySelector('.sl-md'))return;
    SON=key;var yol=r.yatay?'yatay':'dikey',pl=G.platform,W=G.en,H=G.boy;
    var mw=pl.rx*1.7,mh=mw*124/120*W/H,mtop=pl.ayak_y+1.2-mh;           // maskot: platformun üstünde, ayakları ayak_y'de
    var h='<picture><source type="image/webp" srcset="img/salon/salon-'+yol+'.webp"><img class="sl-g" alt="" draggable="false" src="img/salon/salon-'+yol+'.jpg"></picture>';
    h+='<div class="sl-pl" style="left:'+pl.x+'%;top:'+pl.y+'%;width:'+(pl.rx*2.6)+'%;height:'+(pl.ry*7)+'%"></div>';
    G.madalyon.forEach(function(m,i){
      var no=i+1;
      h+='<button type="button" class="sl-md kil" data-k="'+no+'" aria-label="'+no+'. kademe" style="left:'+(m.x-m.rx)+'%;top:'+(m.y-m.ry)+'%;width:'+(m.rx*2)+'%;height:'+(m.ry*2)+'%">'+
        '<i class="sl-ka"></i><img class="sl-hd" src="img/salon/mt-'+no+'-k.webp" alt="'+esc(mtBilgi(no).ad)+'" width="128" height="128" draggable="false"></button>';
    });
    h+='<div class="sl-patla" style="left:'+pl.x+'%;top:'+(pl.ayak_y-mh*.4)+'%;width:'+(mw*2.6)+'%;height:'+(mh*1.8)+'%"></div>';
    h+='<svg class="sl-mas" viewBox="0 0 120 124" aria-hidden="true" style="left:'+(pl.x-mw/2)+'%;top:'+mtop+'%;width:'+mw+'%;height:'+mh+'%"></svg>';
    h+='<svg class="sl-iz" viewBox="0 0 '+W+' '+H+'" preserveAspectRatio="none" aria-hidden="true"><g class="sl-iz-g"></g></svg>';
    kutu.innerHTML=h;
    sarHepsi(G,W,H);
    durumUygula(ik,eksik);
  }
  // v280: madalyonlar sütunun silindir yüzeyine sarılır. Daire biçimli madalyon, sütunda yarım açısı φ olan bir yay kaplar:
  // görünen en/boy = sinφ/φ (görseldeki oval çerçeveden gelir). Her ekran sütunu x için kaynak açı θ = asin(x·sinφ);
  // ortada ölçek 1 (yüz bozulmaz), kenarlara doğru sıkışır; kenarlar silindir gibi hafifçe gölgelenir.
  function phiBul(a){if(a>=.999)return .02;var lo=.01,hi=Math.PI/2;if(a<=2/Math.PI)return hi;
    for(var i=0;i<30;i++){var m=(lo+hi)/2;if(Math.sin(m)/m>a)lo=m;else hi=m;}return (lo+hi)/2;}
  function sar(img,a,al){al=al||0;
    try{
      var sw=img.naturalWidth,sh=img.naturalHeight;if(!sw||!sh)return;
      var H=Math.min(256,sh*2),W=Math.max(8,Math.round(H*a)),phi=phiBul(a),sp=Math.sin(phi);
      var c=document.createElement('canvas');c.width=W;c.height=H;var x=c.getContext('2d');if(!x)return;
      for(var i=0;i<W;i++){
        var x0=(i/W)*2-1,x1=((i+1)/W)*2-1;
        var u0=(Math.asin(Math.max(-1,Math.min(1,x0*sp)))/phi+1)/2*sw,u1=(Math.asin(Math.max(-1,Math.min(1,x1*sp)))/phi+1)/2*sw;
        // dikeyde: kaynak dairenin o dilimdeki yüksekliği, görseldeki oval çerçevenin o noktadaki yüksekliğine oturur (kenar çizgisi ovali izler)
        var xm=(x0+x1)/2,ur=Math.asin(Math.max(-1,Math.min(1,xm*sp)))/phi,hs=Math.sqrt(Math.max(.0004,1-ur*ur)),he=Math.sqrt(Math.max(0,1-xm*xm));
        x.drawImage(img,u0,sh/2*(1-hs),Math.max(.01,u1-u0),sh*hs,i,H/2*(1-he),1,H*he);
      }
      // v280 ışık: tek kaynak kubbedeki açıklık (üstte, salonun ortasında). al: ışığın silindir etrafındaki yatay açısı
      // (soldaki sütunlarda sağdan, sağdakilerde soldan gelir). Lambert: parlaklık ∝ cos(θ − al); üst yarı aydınlık, alt yarı gölgede;
      // parlama, ışığın yarı açısında (göz önde) dar dikey bir şerit olarak üst kısımda belirir — yaldızlı metal gibi.
      x.globalCompositeOperation='source-atop';
      var g=x.createLinearGradient(0,0,W,0),n=16,k;
      for(k=0;k<=n;k++){var xx=k/n*2-1,th=Math.asin(Math.max(-1,Math.min(1,xx*sp))),b=Math.max(0,Math.cos(th-al));
        g.addColorStop(k/n,'rgba(10,8,28,'+Math.min(.62,(1-b)*.85).toFixed(3)+')');}
      x.fillStyle=g;x.fillRect(0,0,W,H);
      var v=x.createLinearGradient(0,0,0,H);v.addColorStop(0,'rgba(10,8,28,0)');v.addColorStop(.5,'rgba(10,8,28,0)');v.addColorStop(1,'rgba(10,8,28,.38)');
      x.fillStyle=v;x.fillRect(0,0,W,H);
      x.globalCompositeOperation='lighter';
      var ths=al/2,xs=(Math.sin(ths)/sp+1)/2*W,ys=H*.24,rg=x.createRadialGradient(xs,ys,0,xs,ys,H*.42);
      rg.addColorStop(0,'rgba(255,214,150,.30)');rg.addColorStop(.45,'rgba(255,190,110,.10)');rg.addColorStop(1,'rgba(255,190,110,0)');
      x.save();x.translate(xs,ys);x.scale(.32,1);x.translate(-xs,-ys);x.fillStyle=rg;x.fillRect(-W*3,0,W*7,H);x.restore();
      var tp=x.createLinearGradient(0,0,0,H*.3);tp.addColorStop(0,'rgba(255,220,160,.16)');tp.addColorStop(1,'rgba(255,220,160,0)');
      x.fillStyle=tp;x.fillRect(0,0,W,H*.3);
      x.globalCompositeOperation='source-over';
      c.className=img.className;c.setAttribute('role','img');c.setAttribute('aria-label',img.alt||'');
      img.parentNode.replaceChild(c,img);
    }catch(e){} // olmazsa düz görsel kalır
  }
  function sarHepsi(G,W,H){
    var l=kutu.querySelectorAll('.sl-md .sl-hd'),L=G.kubbe_isik;
    [].forEach.call(l,function(img,i){var m=G.madalyon[i];if(!m||img.tagName!=='IMG')return;var a=m.rx*W/(m.ry*H);
      var dx=(L.x-m.x)*W/100,dy=Math.max(1,(m.y-L.y)*H/100),al=Math.max(-.75,Math.min(.75,.9*Math.atan(dx/dy)));
      // gölge yönü: ışığın ters yanına ve aşağı (CSS --gx)
      var md=img.parentNode;if(md)md.style.setProperty('--gx',(-Math.sin(al)).toFixed(3));
      if(img.complete&&img.naturalWidth)sar(img,a,al);else img.addEventListener('load',function(){sar(img,a,al);},{once:true});});
  }
  // kademe durumunu madalyon ve maskota yaz; yeniNo verilirse o madalyon ve yeni maskot tören sonunda açılır
  var DURUM={ik:null,gizle:0};
  function durumUygula(ik,gizle){
    DURUM.ik=ik;DURUM.gizle=gizle||0;
    var mds=kutu.querySelectorAll('.sl-md');
    for(var i=0;i<mds.length;i++){var no=i+1,ac=no<=ik.kademe&&no!==gizle;mds[i].classList.toggle('kil',!ac);mds[i].classList.toggle('yan',ac);}
    maskot(gizle?gizle-1:ik.kademe);
  }
  function maskot(no){
    var m=kutu.querySelector('.sl-mas');if(!m)return;
    m.innerHTML=no>0?'<ellipse cx="60" cy="118" rx="38" ry="6" fill="rgba(0,0,0,.35)"/><use href="#iz-m'+no+'"/>':'';
    m.setAttribute('data-no',no);
  }

  // ---------- bilgi kartı ----------
  function sonrakiMetin(ik){
    var b=ik.bekleyen;if(!b)return 'En üst kademedesin: tüm sütunlar aydınlık.';
    var eks=[];if(ik.toplam<b.adim)eks.push((b.adim-ik.toplam)+' set');if(ik.enUzun<b.seri)eks.push(b.seri+' günlük seri');
    return (b.no===4?'Aslana dönüşmek':'Sonraki kademe')+' için: '+(eks.length?eks.join(' + '):'bir set daha');
  }
  function kartNormal(ik){
    var ad=ik.adlar[ik.kademe-1],n='';for(var i=1;i<=6;i++)n+='<i'+(i<=ik.kademe?' class="on"':'')+'></i>';
    return '<div class="sl-k-ust"><small>'+ik.kademe+'. kademe</small><span class="sl-nok">'+n+'</span></div><b>'+esc(ad)+'</b><p class="sl-k-son">'+esc(sonrakiMetin(ik))+'</p><p class="sl-k-ac">Her kademe bir sütunu aydınlatır.</p>';
  }
  var BAL=null,balT=0,TB=null;
  function tbKaldir(){if(TB){if(TB.parentNode)TB.parentNode.removeChild(TB);TB=null;}}
  function balon(md,metin){
    if(!BAL){BAL=document.createElement('div');BAL.className='sl-balon';BAL.setAttribute('role','status');ekran.appendChild(BAL);}
    BAL.innerHTML=metin;BAL.classList.remove('gor');
    var r=md.getBoundingClientRect(),er=ekran.getBoundingClientRect();
    BAL.style.left='0px';BAL.style.top='0px';BAL.style.maxWidth=Math.min(240,er.width-24)+'px';
    var w=BAL.offsetWidth,hh=BAL.offsetHeight,cx=r.left+r.width/2-er.left;
    var x=Math.max(10,Math.min(er.width-w-10,cx-w/2)),y=r.bottom-er.top+10,alt=true;
    if(y+hh>er.height-150){y=r.top-er.top-hh-10;alt=false;}
    BAL.style.left=x.toFixed(0)+'px';BAL.style.top=y.toFixed(0)+'px';BAL.classList.toggle('ust',!alt);
    BAL.style.setProperty('--ok',(cx-x).toFixed(0)+'px');
    void BAL.offsetWidth;BAL.classList.add('gor');clearTimeout(balT);balT=setTimeout(function(){BAL.classList.remove('gor');},2800);
  }
  // madalyon büyütme: dokununca ekranın ortasında 384 sürüm + bilgi; dokun / geri tuşu ile kapanır
  var BU=null,buT=0;
  function buKapat(sessiz){
    if(!BU)return;var e=BU;BU=null;clearTimeout(buT);geriDus('sl-bu');
    e.classList.remove('gor');setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);},sessiz?0:260);
  }
  function madalyonDokun(md){
    var ik=DURUM.ik,no=+md.getAttribute('data-k');if(!ik)return;
    if(BAL)BAL.classList.remove('gor');buKapat(true);
    var ac=no<=ik.kademe,m=mtBilgi(no),t=tarihAd(no),h;
    h='<div class="sl-bu-k"><img src="img/salon/mt-'+no+'.webp" alt="'+esc(m.ad)+'" width="384" height="384" draggable="false"><b>Kademe '+no+' · '+esc(ik.adlar[no-1])+'</b>';
    if(ac)h+='<span>'+esc(m.ad)+' · '+esc(m.alt)+'</span><span class="sl-bu-s">'+(t?'Kazanıldı: '+esc(t):(no===1?'Yolculuğun başlangıcı':'Kazanıldı'))+'</span>';
    else h+='<span class="sl-bu-s">Henüz açılmadı</span>';
    h+='</div>';
    var e=document.createElement('div');e.className='sl-bu'+(ac?'':' kil');e.setAttribute('role','dialog');e.setAttribute('aria-label',esc(m.ad));e.innerHTML=h;
    e.addEventListener('click',function(ev){ev.stopPropagation();buKapat();});
    ekran.appendChild(e);BU=e;geriKayit('sl-bu',buKapat);
    void e.offsetWidth;e.classList.add('gor');
  }

  // ---------- v277: Ödüller köşesi (Abel Ödülü + Fields Madalyası) ----------
  // Matematiğin Nobel'i yok; en büyük iki ödül. Salon Oslo'da olduğu için vurgu Abel'de (Oslo'da verilir); Fields her kongrede başka şehirde.
  var OD=null;
  function odKapat(sessiz){
    if(!OD)return;var e=OD;OD=null;geriDus('sl-od');
    e.classList.remove('gor');setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);},sessiz?0:260);
  }
  function odAc(){
    if(OD||TORE)return;if(BAL)BAL.classList.remove('gor');buKapat(true);
    var h='<div class="sl-od-k" role="document">'+
      '<button type="button" class="sl-od-x" aria-label="Kapat"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="#fff" stroke-width="2.4" stroke-linecap="round" fill="none"/></svg></button>'+
      '<small class="sl-od-ust">Ödüller köşesi</small><h3>Matematiğin Nobel\'i yok</h3>'+
      '<p class="sl-od-gir">Nobel ödüllerinde matematik dalı yoktur. Matematikçilerin en büyük iki ödülü bunlardır:</p>'+
      '<section class="sl-od-c abel"><img class="sl-od-m" src="img/salon/od-abel.webp" alt="Niels Henrik Abel\'in portresi" width="192" height="192" draggable="false">'+'<div><b>Abel Ödülü</b><span class="sl-od-et">Bu salonun şehrinde, Oslo\'da verilir</span></div>'+
      '<ul><li>Her yıl Norveç Bilim ve Edebiyat Akademisi verir; ödülü Oslo\'da Norveç Kralı takdim eder.</li>'+
      '<li>Adını Norveçli matematikçi <b>Niels Henrik Abel</b>\'den (1802–1829) alır. Abel, 26 yaşında ölmeden önce beşinci dereceden genel denklemin kök formülüyle çözülemeyeceğini kanıtladı.</li>'+
      '<li>Yaş sınırı yoktur: bir ömrün çalışmasını ödüllendirir.</li>'+
      '<li>İlk kez 2003\'te verildi. 2019\'da Karen Uhlenbeck ödülü alan ilk kadın oldu.</li></ul></section>'+
      '<section class="sl-od-c fields"><img class="sl-od-m" src="img/salon/od-fields.webp" alt="Fields Madalyası, ön yüzde Arşimet" width="192" height="192" draggable="false">'+'<div><b>Fields Madalyası</b><span class="sl-od-et">Dört yılda bir, her seferinde başka bir şehirde</span></div>'+
      '<ul><li>Uluslararası Matematik Birliği, dört yılda bir toplanan Uluslararası Matematikçiler Kongresi\'nde verir.</li>'+
      '<li>Yalnız 40 yaşını doldurmamış matematikçiler alabilir; her seferinde 2 ile 4 kişi.</li>'+
      '<li>Adını, madalyayı vasiyetiyle kuran Kanadalı matematikçi <b>John Charles Fields</b>\'ten alır. İlk kez 1936\'da verildi. Ön yüzünde Arşimet\'in portresi ve Latince bir söz vardır: "Kendini aş, dünyayı kavra."</li>'+
      '<li>2014\'te <b>Maryam Mirzakhani</b> madalyayı alan ilk kadın oldu. Onunla Matematiğin İzinde yolculuğunda da karşılaşacaksın.</li></ul></section>'+
      '<p class="sl-od-son">Kısaca: <b>Abel</b> bir ömre, <b>Fields</b> parlak bir gençliğe verilir.</p>'+
      '<p class="sl-od-kay">Görseller: Fields Madalyası fotoğrafı Stefan Zachow / IMU · Abel portresi Johan Gørbitz, 1826 (kamu malı) · Salon müziği: Grieg, Peer Gynt, Anitra\'nın Dansı, Musopen Symphony (kamu malı)</p></div>';
    var e=document.createElement('div');e.className='sl-od';e.setAttribute('role','dialog');e.setAttribute('aria-modal','true');e.setAttribute('aria-label','Ödüller köşesi');e.innerHTML=h;
    e.addEventListener('click',function(ev){ev.stopPropagation();if(ev.target===e||ev.target.closest('.sl-od-x'))odKapat();});
    ekran.appendChild(e);OD=e;geriKayit('sl-od',odKapat);
    void e.offsetWidth;e.classList.add('gor');
  }

  // ---------- ekran ----------
  var KAPAN=null,ZAMAN=[],RAF=0,TORE=null;
  function temizle(){ZAMAN.forEach(clearTimeout);ZAMAN=[];if(RAF){cancelAnimationFrame(RAF);RAF=0;}}
  function at(ms,fn){ZAMAN.push(setTimeout(fn,ms));}
  function kur(){
    ekran=document.createElement('div');ekran.id='sl-ekran';ekran.className='sl-ekran';ekran.setAttribute('role','dialog');ekran.setAttribute('aria-modal','true');ekran.setAttribute('aria-label','Matematik Salonu');
    ekran.innerHTML='<div class="sl-kutu" id="sl-kutu"></div><div class="sl-karart"></div><div class="sl-ust"><b>Matematik Salonu</b><small>Oslo</small></div>'+
      '<button type="button" class="sl-kapat" aria-label="Kapat"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="#fff" stroke-width="2.4" stroke-linecap="round" fill="none"/></svg></button>'+
      '<button type="button" class="sl-ses"></button>'+
      '<button type="button" class="sl-odul" aria-label="Ödüller köşesi: Abel Ödülü ve Fields Madalyası"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="#FFD27A" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3l2.2 6M16 3l-2.2 6"/><circle cx="12" cy="15" r="6"/><path d="M12 12.2l.9 1.8 2 .3-1.45 1.4.35 2-1.8-.95-1.8.95.35-2L9.1 14.3l2-.3z" fill="#FFD27A" stroke="none"/></svg><span>Ödüller</span></button>'+
      '<div class="sl-kart" id="sl-kart"></div>';
    document.body.appendChild(ekran);kutu=$('sl-kutu');
    ekran.querySelector('.sl-kapat').addEventListener('click',function(e){e.stopPropagation();kapat();});
    ekran.querySelector('.sl-odul').addEventListener('click',function(e){e.stopPropagation();odAc();});
    ekran.querySelector('.sl-ses').addEventListener('click',function(e){e.stopPropagation();var on=!sesAcik();yaz('mf-iz-ses',on?'1':'0');if(on)muzikBasla();else{sesDur(true);muzikDur();}sesDugme();});
    kutu.addEventListener('click',function(e){var md=e.target.closest&&e.target.closest('.sl-md');if(md&&!TORE)madalyonDokun(md);});
    ['touchstart','touchmove'].forEach(function(t){ekran.addEventListener(t,function(e){e.stopPropagation();},{passive:true});});
    ekran.addEventListener('click',function(){if(TORE&&TORE.atla)TORE.atla();});
    window.addEventListener('resize',function(){if(ekran&&ekran.classList.contains('acik')){render(DURUM.ik,DURUM.gizle);}});
  }
  function ac(opt){
    opt=opt||{};
    if(ekran&&ekran.classList.contains('acik'))return;
    veri().then(function(){
      var ik=window.MF_IZ_KADEME&&MF_IZ_KADEME();if(!ik)return;
      if(!ekran)kur();
      var g=gorulen(),yukseldi=!opt.tore&&g&&ik.kademe>g;
      SON=null;
      if(opt.tore||yukseldi){var eski=opt.tore?opt.tore.eski:g;ekran.classList.add('torenli');render(ik,ik.kademe);ekran.classList.add('acik');geriKayit('sl-ekran',kapat);
        KAPAN=opt.sonra||null;toreBasla(ik,eski,ik.kademe);if(opt.acildi)opt.acildi();return;}
      ekran.classList.remove('torenli');TORE=null;
      render(ik,0);$('sl-kart').innerHTML=kartNormal(ik);
      if(!g||ik.kademe>g)yaz(KK,String(ik.kademe));
      if(ik.kademe>1)tarihYaz(ik.kademe);
      KAPAN=opt.sonra||null;
      ekran.classList.add('acik');geriKayit('sl-ekran',kapat);sesDugme();
      requestAnimationFrame(function(){ekran.classList.add('gor');});
      muzikBasla();
    })['catch'](function(){});
  }
  function kapat(){
    if(!ekran||!ekran.classList.contains('acik'))return;
    temizle();TORE=null;sesDur(false);muzikDur(false);buKapat(true);odKapat(true);tbKaldir();geriDus('sl-ekran');
    ekran.classList.remove('gor');ekran.classList.remove('acik');ekran.classList.remove('torenli','t-son');
    var k=KAPAN;KAPAN=null;if(BAL)BAL.classList.remove('gor');
    setTimeout(function(){if(!ekran.classList.contains('acik'))kutu.innerHTML='';SON=null;},350);
    if(k)setTimeout(k,300);
  }

  // ---------- TÖREN ----------
  // eğri: a→b arası S/sarmal iz (kubbeden sütuna, sütundan platforma)
  function egri(a,b,W,genlik,tur){
    var dx=b.x-a.x,dy=b.y-a.y,L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L,pts=[],N=70;
    for(var i=0;i<=N;i++){var t=i/N,s=Math.pow(Math.sin(Math.PI*t),.7),o=Math.sin(t*Math.PI*2*tur)*L*genlik*s;
      pts.push({x:a.x+dx*t+nx*o,y:a.y+dy*t+ny*o});}
    return pts;
  }
  function yolD(p){var d='M'+p[0].x.toFixed(1)+' '+p[0].y.toFixed(1);for(var i=1;i<p.length;i++)d+=' L'+p[i].x.toFixed(1)+' '+p[i].y.toFixed(1);return d;}
  var NS='http://www.w3.org/2000/svg';
  function sv(tag,at2){var e=document.createElementNS(NS,tag);for(var k in at2)e.setAttribute(k,at2[k]);return e;}
  function toreBasla(ik,eski,yeni){
    var G=SON==='y'?D.yatay:D.dikey,W=G.en,H=G.boy,ad=ik.adlar[yeni-1],kart=$('sl-kart'),sade=az(),bitti=false;
    var m=G.madalyon[yeni-1],pl=G.platform;
    var A={x:G.kubbe_isik.x*W/100,y:G.kubbe_isik.y*H/100},M={x:m.x*W/100,y:m.y*H/100},P={x:pl.x*W/100,y:(pl.y-pl.ry*.6)*H/100};
    var md=kutu.querySelectorAll('.sl-md')[yeni-1],g=kutu.querySelector('.sl-iz-g'),olc=W/1438;
    yaz(KK,String(yeni));tarihYaz(yeni);
    kart.innerHTML='';kart.classList.remove('gor');ekran.classList.remove('t-son','t-yazi');
    var kap=ekran.querySelector('.sl-kapat');kap.hidden=true;
    ekran.classList.add('t-kar');requestAnimationFrame(function(){ekran.classList.add('gor');});
    maskot(eski>=1&&eski<yeni?eski:0);
    kutu.querySelector('.sl-mas').classList.remove('belir');
    sesCal();
    function yazi(){
      if(ekran.classList.contains('t-yazi'))return;ekran.classList.add('t-yazi');
      kart.innerHTML='<div class="sl-k-ust"><small>Yeni kademe!</small></div><b>'+esc(ad)+'</b><p class="sl-k-son">'+yeni+'. kademe · '+esc(yeniMetin(yeni))+'</p><p class="sl-k-mt">'+esc(mtBilgi(yeni).ad)+' sütunu aydınlandı</p><button type="button" class="mt-btn sl-devam">Devam</button>';
      void kart.offsetWidth;kart.classList.add('gor');
      kart.querySelector('.sl-devam').addEventListener('click',function(e){e.stopPropagation();kapat();});
    }
    function devam(){kap.hidden=false;}
    function son(){   // son durum (atlama ya da akışın sonu)
      if(bitti)return;bitti=true;temizle();tbKaldir();g.innerHTML='';
      md.classList.remove('kil');md.classList.add('yan','t-yan');
      maskot(yeni);kutu.querySelector('.sl-mas').classList.add('belir','dur');
      ekran.classList.add('t-son');yazi();devam();TORE=null;sesDugme();muzikBasla();
    }
    TORE={atla:son};
    function ates(){md.classList.remove('kil');md.classList.add('yan','t-yan');
      var d=md.cloneNode(false);d.className='sl-dalga';d.removeAttribute('data-k');d.innerHTML='';kutu.appendChild(d);
      var d2=d.cloneNode(false);d2.style.animationDelay='.25s';kutu.appendChild(d2);
      setTimeout(function(){d.remove();d2.remove();},1700);}
    function patla(){maskot(yeni);var mm=kutu.querySelector('.sl-mas');mm.classList.add('belir');ekran.classList.add('t-pat');setTimeout(function(){ekran.classList.add('t-son');},300);}
    if(sade){   // hafif mod / azaltılmış hareket: iz ve parçacık yok, yalnız yumuşak belirme
      at(600,function(){md.classList.remove('kil');md.classList.add('yan','t-yan');});
      at(1500,function(){maskot(yeni);kutu.querySelector('.sl-mas').classList.add('belir','dur');ekran.classList.add('t-son');});
      at(2300,yazi);at(2900,devam);return;
    }
    function buyutGoster(){   // madalyon tutuştuktan sonra 1.2 sn üst-ortada büyüyüp yerine döner (hafif modda yok)
      if(bitti||sade)return;tbKaldir();
      var er=ekran.getBoundingClientRect(),mr=md.getBoundingClientRect(),T=Math.min(er.width*.5,260),tx=(er.width-T)/2,ty=Math.max(64,er.height*.13);
      var e=document.createElement('img');e.className='sl-tbuy';e.alt='';e.src='img/salon/mt-'+yeni+'.webp';
      e.style.cssText='left:'+tx.toFixed(0)+'px;top:'+ty.toFixed(0)+'px;width:'+T.toFixed(0)+'px;height:'+T.toFixed(0)+'px';
      var dx=mr.left+mr.width/2-er.left-(tx+T/2),dy=mr.top+mr.height/2-er.top-(ty+T/2),k=mr.width/T,bas='translate('+dx.toFixed(1)+'px,'+dy.toFixed(1)+'px) scale('+k.toFixed(3)+')';
      e.style.transform=bas;e.style.opacity='0';ekran.appendChild(e);TB=e;void e.offsetWidth;
      e.style.opacity='1';e.style.transform='none';
      at(750,function(){e.style.transform=bas;});at(1050,function(){e.style.opacity='0';});at(1200,function(){if(TB===e)tbKaldir();});
    }
    // iz çizimi
    var par=[];
    function iz(p,sure,bas,renk,biter,parti){
      var path=sv('path',{d:yolD(p),fill:'none'}),L=0;
      var glow=sv('path',{d:yolD(p),fill:'none',stroke:'rgba(255,170,60,.55)','stroke-width':30*olc,'stroke-linecap':'round','stroke-linejoin':'round'});
      var core=sv('path',{d:yolD(p),fill:'none',stroke:'#FFF1C4','stroke-width':8*olc,'stroke-linecap':'round','stroke-linejoin':'round'});
      var bas0=sv('circle',{r:17*olc,fill:'#FFFBEA'}),hale=sv('circle',{r:38*olc,fill:'rgba(255,200,90,.4)'});
      g.appendChild(glow);g.appendChild(core);g.appendChild(hale);g.appendChild(bas0);path.setAttribute('d',yolD(p));g.appendChild(path);
      L=path.getTotalLength();var seg=L*.5,t0=null;
      function kare(ts){
        if(bitti)return;if(!t0)t0=ts;var t=Math.min(1,(ts-t0)/sure),e=.5-.5*Math.cos(Math.PI*t),hd=L*e;
        [glow,core].forEach(function(q){q.setAttribute('stroke-dasharray',seg+' '+(L*2));q.setAttribute('stroke-dashoffset',(seg-hd).toFixed(1));});
        var pt=path.getPointAtLength(hd);bas0.setAttribute('cx',pt.x);bas0.setAttribute('cy',pt.y);hale.setAttribute('cx',pt.x);hale.setAttribute('cy',pt.y);
        if(parti)for(var k=0;k<2;k++)par.push(parcacik(pt));
        parcaGuncelle();
        if(t<1){RAF=requestAnimationFrame(kare);}
        else{bas0.remove();hale.remove();glow.style.transition=core.style.transition='opacity .9s';glow.style.opacity=core.style.opacity=0;setTimeout(function(){glow.remove();core.remove();path.remove();},1000);if(biter)biter();RAF=requestAnimationFrame(sonKare);}
      }
      RAF=requestAnimationFrame(kare);
    }
    function sonKare(){if(bitti)return;parcaGuncelle();if(par.length)RAF=requestAnimationFrame(sonKare);}
    function parcacik(pt){
      var c=sv('circle',{r:(2.5+Math.random()*5)*olc,fill:Math.random()<.5?'#FFE08A':'#FFB347',cx:pt.x,cy:pt.y});g.appendChild(c);
      var a=Math.random()*6.283,v=(.5+Math.random()*1.6)*olc;return {e:c,x:pt.x,y:pt.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v+.25*olc,o:1};
    }
    function parcaGuncelle(){for(var i=par.length-1;i>=0;i--){var q=par[i];q.x+=q.vx;q.y+=q.vy;q.vx*=.97;q.o-=.028;
      if(q.o<=0){q.e.remove();par.splice(i,1);continue;}q.e.setAttribute('cx',q.x);q.e.setAttribute('cy',q.y);q.e.setAttribute('opacity',q.o.toFixed(2));}}
    // zaman çizelgesi
    at(600,function(){iz(egri(A,M,W,.1,1.25),1900,0,0,function(){ates();},true);});
    at(2500,function(){var p2=egri(M,P,W,.06,1);iz(p2,1350,0,0,function(){ekran.classList.add('t-plat');},true);});
    at(3000,buyutGoster);
    at(3900,patla);
    at(4700,yazi);
    at(5800,devam);
    at(6800,function(){ekran.classList.add('t-son');});
  }
  function yeniMetin(n){return ['','','Yolculuğun ilk durakları geride kaldı.','Yelen belirmeye başladı; bilgin büyüyor.','Emeğin ve serin seni aslana dönüştürdü.','Avrupa’nın akademileri seni bekliyor.','Efsane oldun.'][n]||'';}

  // ---------- tören girişi: harita kamerası Oslo'ya uçar -> işaret nabız atar -> iris kararması -> salon + tören ----------
  function toreGiris(eski,yeni,sonra){
    var K=window.MF_IZ_KAMERA&&MF_IZ_KAMERA(),dogrudan=function(){ac({tore:{eski:eski,yeni:yeni},sonra:sonra});};
    if(!K)return dogrudan();
    veri().then(function(){
      K.hazir(function(tamam){
        if(!tamam)return dogrudan();
        var sade=az(),b=K.sinir(),w=b.w,kam=K.kam,bitti=false,kisa=false;
        var h1=K.merkez(1290,430,Math.max(b.min,w/800)),h2=K.merkez(OSLO.x,OSLO.y,Math.min(b.max,Math.max(b.min,w/420)));
        var kilit=document.createElement('div');kilit.className='sl-kilit';document.body.appendChild(kilit);
        function varis(){
          if(bitti)return;bitti=true;K.iptal();kam.s=h2.s;kam.x=h2.x;kam.y=h2.y;K.uygula();
          var g=document.querySelector('.iz-salon');
          var r=g?g.getBoundingClientRect():{left:innerWidth/2,top:innerHeight/2,width:0,height:0},cx=r.left+r.width/2,cy=r.top+r.height/2-(r.height?r.height*.12:0);
          if(g&&!kisa&&!sade)g.classList.add('nabiz');
          setTimeout(function(){if(g)g.classList.remove('nabiz');iris(cx,cy,kisa||sade);},kisa||sade?0:330);
        }
        function iris(cx,cy,hizli){
          var ir=document.createElement('div');ir.className='sl-iris';document.body.appendChild(ir);
          var R0=Math.hypot(innerWidth,innerHeight),t0=null,sure=hizli?260:520;
          function bit(){ir.style.background='#05071A';
            ac({tore:{eski:eski,yeni:yeni},sonra:sonra,acildi:function(){setTimeout(function(){ir.style.transition='opacity '+(hizli?.35:.55)+'s';ir.style.opacity='0';setTimeout(function(){ir.remove();kilit.remove();},650);},hizli?60:160);}});
            setTimeout(function(){if(ir.parentNode&&ir.style.opacity!=='0'){ir.remove();kilit.remove();}},4000);}
          if(hizli){ir.style.background='#05071A';ir.style.opacity='0';ir.style.transition='opacity .25s';void ir.offsetWidth;ir.style.opacity='1';setTimeout(bit,280);return;}
          (function kare(ts){if(!t0)t0=ts;var u=Math.min(1,(ts-t0)/sure),e=u*u*(3-2*u),r=R0*(1-e);
            ir.style.background='radial-gradient(circle at '+cx.toFixed(0)+'px '+cy.toFixed(0)+'px,rgba(5,7,26,0) '+r.toFixed(0)+'px,#05071A '+(r+70*(1-u)).toFixed(0)+'px)';
            if(u<1)requestAnimationFrame(kare);else bit();})(performance.now());
        }
        kilit.addEventListener('pointerdown',function(e){e.preventDefault();e.stopPropagation();if(!bitti){kisa=true;varis();}},true);
        kilit.addEventListener('click',function(e){e.stopPropagation();});
        if(sade){varis();return;}
        K.git(h1,1100,K.yumusak,function(){if(!bitti)K.git(h2,1500,K.yumusak,varis);});
      });
    })['catch'](dogrudan);
  }
  window.MF_SALON={isaret:isaret,dokun:dokun,ac:ac,tore:toreGiris};
  // Yolculuk kademe kartındaki "Salonu gör" bağlantısı
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.iz-salon-ln');if(b){e.preventDefault();ac();}});
})();

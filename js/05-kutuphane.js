
// ================= DERS DOSYALARI KÜTÜPHANESİ =================
(function(){
  var DB_AD='mf-kutuphane', MAX=100*1024*1024,BUYUK=50*1024*1024;
  var DERSLER=['Matematik','Geometri','Türkçe','Fizik','Kimya','Biyoloji','Edebiyat','Coğrafya','Tarih','İngilizce','Almanca','Fen Bilimleri','Sosyal Bilgiler','TYT Fen','TYT Sosyal','Felsefe','Din Kültürü','İnkılap Tarihi','Diğer'];
  var AY=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'];
  var $=function(i){return document.getElementById(i);};
  var kart=$('kt-kart');
  if(!kart)return;
  var durumEl=$('kt-durum'), listeEl=$('kt-liste'), icerik=$('kt-icerik');
  var dosyaBol=$('kt-dosya-bol'), soruBol=$('kt-soru-bol'), sekme='soru';
  var st={meta:[],acik:'',ara:'',db:null,hata:false};
  var durumT=0;

  // ---------- yardımcılar ----------
  function bildir(m,kalici){
    durumEl.textContent=m||'';
    clearTimeout(durumT);
    if(m&&!kalici)durumT=setTimeout(function(){if(durumEl.textContent===m)durumEl.textContent='';},6000);
  }
  function tr(s){return String(s||'').toLocaleLowerCase('tr');}
  function boyutYaz(b){
    if(b<1024*1024)return Math.max(1,Math.round(b/1024))+' KB';
    return (b/1048576).toFixed(b<10485760?1:0).replace('.',',')+' MB';
  }
  function tarihYaz(ms){var d=new Date(ms);return d.getDate()+' '+AY[d.getMonth()]+' '+d.getFullYear();}
  function yeniId(){return 'k'+Date.now().toString(36)+Math.random().toString(36).slice(2,8);}
  function dersler(){return DERSLER.slice();}
  function dosyalar(){return st.meta.filter(function(m){return m.tip!=='soru'&&m.tip!=='not';});}
  function sorular(){return st.meta.filter(function(m){return m.tip==='soru';});}
  function gunAy(ms){var d=new Date(ms);return d.getDate()+' '+AY[d.getMonth()];}
  function uzanti(m){
    if(m.tur==='pdf')return '.pdf';
    var t=(m.mime||'').toLowerCase();
    if(t.indexOf('png')>-1)return '.png';
    if(t.indexOf('webp')>-1)return '.webp';
    if(t.indexOf('gif')>-1)return '.gif';
    if(t.indexOf('heic')>-1)return '.heic';
    return '.jpg';
  }
  function guvenliAd(m){
    var a=String(m.ad||'dosya').replace(/[\\\/:*?"<>|\u0000-\u001f]+/g,'_').replace(/^\.+/,'').trim()||'dosya';
    return a.slice(0,120)+uzanti(m);
  }
  function uzantisiz(ad){return String(ad).replace(/\.(pdf|png|jpe?g|webp|gif|heic|heif|bmp|avif)$/i,'');}
  function yedekGerek(){
    if(!st.meta.length)return false;
    var n=parseInt(localStorage.getItem('mf-son-yedek'),10);
    return !n||(Date.now()-n)>30*86400000;
  }

  // ---------- IndexedDB ----------
  function idbAc(){
    if(st.db)return Promise.resolve(st.db);
    return new Promise(function(ok,hata){
      if(!window.indexedDB){hata(new Error('yok'));return;}
      var r;
      try{r=indexedDB.open(DB_AD,1);}catch(e){hata(e);return;}
      r.onupgradeneeded=function(){
        var d=r.result;
        if(!d.objectStoreNames.contains('meta'))d.createObjectStore('meta',{keyPath:'id'});
        if(!d.objectStoreNames.contains('veri'))d.createObjectStore('veri',{keyPath:'id'});
      };
      r.onsuccess=function(){
        st.db=r.result;
        st.db.onversionchange=function(){try{st.db.close();}catch(e){}st.db=null;};
        ok(st.db);
      };
      r.onerror=function(){hata(r.error||new Error('açılamadı'));};
      r.onblocked=function(){hata(new Error('engellendi'));};
    });
  }
  function islem(depolar,kip,fn){
    return idbAc().then(function(db){
      return new Promise(function(ok,hata){
        var t=db.transaction(depolar,kip), sonuc;
        t.oncomplete=function(){ok(sonuc);};
        t.onerror=function(){hata(t.error);};
        t.onabort=function(){hata(t.error||new Error('iptal'));};
        sonuc=fn(t);
      });
    });
  }
  function istek(r){return new Promise(function(ok,hata){r.onsuccess=function(){ok(r.result);};r.onerror=function(){hata(r.error);};});}
  function metaOku(){
    return idbAc().then(function(db){return istek(db.transaction('meta','readonly').objectStore('meta').getAll());});
  }
  function blobOku(id){
    return idbAc().then(function(db){return istek(db.transaction('veri','readonly').objectStore('veri').get(id));}).then(function(r){return r&&r.blob;});
  }
  function metaYaz(m){return islem('meta','readwrite',function(t){t.objectStore('meta').put(m);});}
  function hataMesaji(e){
    var ad=e&&e.name;
    if(ad==='QuotaExceededError')return 'Telefonda yeterli alan yok. Bazı dosyaları silip tekrar dene.';
    return 'İşlem yapılamadı. Tekrar dene.';
  }

  // ---------- liste ----------
  function yenile(){
    return metaOku().then(function(l){
      st.meta=l||[];st.hata=false;
    }).catch(function(){st.meta=[];st.hata=true;}).then(ciz);
  }
  function sayilar(){
    var s={};
    dosyalar().forEach(function(m){s[m.ders]=(s[m.ders]||0)+1;});
    return s;
  }
  function ciz(){var _t=performance.now();try{return ciz0.apply(this,arguments);}finally{if(window.MF_OLC_IS)MF_OLC_IS('raf çizimi',_t);}}
  function ciz0(){ciDosya();ciSoru();ciNot();}
  var DIG='Diğer';
  function dersOf(m){return m.ders||DIG;}
  var IK_UYARI='<svg class="ic" aria-hidden="true"><use href="#i-uyari"/></svg>';
  function satirHtml(m){
    return '<div class="kt-satir"><button type="button" class="kt-ac" data-id="'+m.id+'"><span class="kt-sim">'+(m.tur==='pdf'?'<svg class="ic" aria-hidden="true"><use href="#i-belge"/></svg>':'<svg class="ic" aria-hidden="true"><use href="#i-resim"/></svg>')+'</span><span class="kt-metin"><span class="kt-ad">'+esc(m.ad)+'</span><span class="kt-alt">'+boyutYaz(m.boyut)+' · '+tarihYaz(m.eklendi)+'</span></span></button><button type="button" class="kt-dd" data-id="'+m.id+'" aria-label="Seçenekler">⋯</button></div>';
  }
  // ---------- kitap başlıkları: kelime bölünmez, uzun başlık küçülür ----------
  var SESLI='aeıioöuüAEIİOÖUÜâîû';
  function sesli(c){return SESLI.indexOf(c)>=0;}
  function hece(w){ // basit Türkçe hecelendirme (son çare: kelime sığmıyorsa hece sınırından böl)
    var p=[],i,n=w.length,b=0;
    for(i=0;i<n;i++){
      if(!sesli(w.charAt(i)))continue;
      var j=i+1,k=j;while(k<n&&!sesli(w.charAt(k)))k++;
      if(k>=n)break;
      var u=k-j,kes=u<=1?j:j+1;
      if(kes-b>=2||u===0){p.push(w.slice(b,kes));b=kes;}
      i=kes-1;
    }
    p.push(w.slice(b));
    return p.length>1&&p[p.length-1].length<2?p.slice(0,-2).concat([p[p.length-2]+p[p.length-1]]):p;
  }
  var KB_OLCU={},KB_SIRA=[],KB_YUK=false,KB_FP='',KB_KIR=false,KB_ST=0,KB_LS='mf-kb-olcu',KB_MAX=300,KB_SON='',KB_D=null,KB_RAF='-',KB_LSN=null;   /* KB_D/KB_RAF/KB_LSN: yalnız ölçüm modunda teşhis notu için (js/32-olcum.js) */
  /* Ölçüler yeniden açılışta da geçerli kalsın (ilk Kütüphane girişinde uzun ölçüm yerine saklıdan okunur).
     Geçerlilik: başlık yazı biçimi + ekran yoğunluğu parmak izi (CSS değişirse değişir) ve biliniyorsa sürüm no (Ayarlar'daki yazıdan).
     Yalnız yazı tipleri yüklendikten sonra hesaplananlar saklanır (bitti kuralı); en eski girdiler atılır (300) */
  /* Pencere genişliği: window.innerWidth okumak bekleyen tüm stil+yerleşimi zorla yaptırır (Kütüphane yeni görünürken 100+ ms, hızlı çıkış yolunda bile).
     Bu yüzden yalnız ölçüm yolunda (zaten yerleşim okunuyor) okunur ve saklanır; pencere boyutu değişince (resize) sıfırlanır, bir sonraki geçişte yeniden okunur.
     0 iken (henüz okunmadı / boyut değişti) hızlı çıkış yoktur. Önbellek anahtarı biçimi eskisiyle aynı. */
  var KB_VW=0;
  try{window.addEventListener('resize',function(){KB_VW=0;});}catch(e){}
  function kbSurum(){var e=document.getElementById('ay-surum'),m=e&&/\d+/.exec(e.textContent||'');return m?m[0]:'';}
  function kbTema(){var c=document.documentElement.className||'',m=/(?:^|\s)mf-renk-\S+/.exec(c);return (/(?:^|\s)mf-gece(?:\s|$)/.test(c)?1:0)+(m?m[0].replace(/^\s/,''):'');}
  function kbYukle(el){
    if(!el.closest('#kt-kitaplar'))return;KB_YUK=true;   /* parmak izi yalnız raf başlığından (her oturumda aynı öğe türü) */
    try{var cs=getComputedStyle(el);KB_FP=[cs.fontFamily,cs.fontSize,cs.fontWeight,cs.lineHeight,cs.letterSpacing,window.devicePixelRatio||1].join('/');
      var o=JSON.parse(localStorage.getItem(KB_LS)||'null'),sv=kbSurum();
      KB_LSN=o?{f:o.fp,s:o.sv,v:sv,n:o.d?Object.keys(o.d).length:0}:0;   /* teşhis için (yalnız ölçüm modunda okunur) */
      if(o&&o.fp===KB_FP&&o.d&&(!sv||!o.sv||o.sv===sv)){KB_OLCU=o.d;KB_SIRA=Object.keys(o.d);}
      else if(o)localStorage.removeItem(KB_LS);}catch(e){}
  }
  /* teşhis: iki parmak izinin ilk farklı alanı */
  function kbFark(a,b){var x=String(a).split('/'),y=String(b).split('/'),ad=['aile','boyut','kalınlık','satır','harf','dpr'],i;for(i=0;i<y.length;i++)if(x[i]!==y[i])return ad[i]||i;return '?';}
  function kbSakla(){
    KB_ST=0;if(!KB_KIR||!KB_FP)return;KB_KIR=false;
    try{localStorage.setItem(KB_LS,JSON.stringify({fp:KB_FP,sv:kbSurum(),d:KB_OLCU}));}catch(e){}
  }
  /* zorla: boyut gözlemcisi (raf genişliği değişti) atlama kuralını aşar */
  function kbSigdir(zorla,kim){
    var _t=performance.now(),d=(window.MF_OLC_ON&&MF_OLC_ON())?(KB_D={kim:kim||'diğer',son:KB_SON,ye:0,ol:0,dok:0,sak:0,yc:0,yh:'-',ys:'-',on:0,bos:0,hz:false}):null;
    try{return kbSigdir0(zorla);}finally{if(window.MF_OLC_IS)MF_OLC_IS('başlık sığdırma',_t);if(d){KB_D=null;try{kbNot(d,zorla);}catch(x){}}}
  }
  /* teşhis notu (yalnız ölçüm modu): tek satır; süre ölçümü bittikten sonra yazılır */
  function kbNot(d,zorla){
    var f=document.fonts,raf=$('kt-raf'),l=document.querySelector('#kt-raf .kb-ad'),a,b,i,fark=[],ad=['genişlik','tema','sayı'];
    if(!d.yc&&l&&!d.hz){KB_D=d;kbYaziHazir(l);KB_D=null;d.ys+='(sonda)';}
    a=String(d.son).split('|');b=String(d.sig).split('|');
    if(d.son!==d.sig){if(!d.son)fark.push('KB_SON boş');else for(i=1;i<4;i++)if(a[i]!==b[i])fark.push(ad[i-1]+' '+a[i]+'→'+b[i]);}
    window.MF_OLC_NOT('sığdırma','sığdırma: '+d.kim+' imza '+d.sig.slice(1)+'→'+(d.son===d.sig?'aynı':'fark('+fark.join(', ')+')')+' pencere='+(KB_VW||'?')+' rafW='+(rafGen||'?')+
      ' hızlı='+(d.hz?'evet':'hayır('+[zorla?'zorla':'',!d.n?'raf boş':d.bos?'hep=hayır işaretsiz='+d.bos:'',d.son!==d.sig&&!d.bos&&d.n?'imza farklı':''].filter(Boolean).join(' ')+')')+
      ' fonts='+(f?f.status:'?')+' yaziHazir='+(d.yc?(d.yh?'evet':'hayır'):'-')+'('+d.ys+')'+
      ' KB_OLCU='+Object.keys(KB_OLCU).length+' önbellek '+d.on+'/'+d.n+' ölçülen='+d.ol+' dokunulmadı='+d.dok+' saklanan='+d.sak+
      ' ls='+(KB_LSN===null?'yüklenmedi':!KB_LSN?'yok':'fp='+(KB_LSN.f===KB_FP?'eşleşti':'fark('+kbFark(KB_LSN.f,KB_FP)+')')+' sv='+(!KB_LSN.v||!KB_LSN.s||KB_LSN.s===KB_LSN.v?'eşleşti':'fark('+KB_LSN.s+'→'+KB_LSN.v+')')+' d='+KB_LSN.n)+' raf='+KB_RAF);
    KB_RAF='-';
  }
  function kbSigdir0(zorla){
    var l=document.querySelectorAll('#kt-raf .kb-ad'),i,n=l.length,ek='|'+KB_VW+'|'+kbTema(),sig=ek+'|'+n,hep=n>0&&KB_VW>0,W=[],P=[],e,ad;
    for(i=0;i<n&&hep;i++)if(!l[i]._kb)hep=false;
    if(KB_D){KB_D.sig=sig;KB_D.n=n;if(!hep)for(i=0;i<n;i++)if(!l[i]._kb)KB_D.bos++;}
    if(hep&&!zorla&&KB_SON===sig){if(KB_D)KB_D.hz=true;return;}   /* hepsi o pencerede/temada sığdırılmış: yerleşim okumadan çık */
    if(!KB_VW){KB_VW=innerWidth;ek='|'+KB_VW+'|'+kbTema();sig=ek+'|'+n;if(KB_D)KB_D.sig=sig;}   /* yerleşim zaten okunacak: genişlik burada, bir kez */
    for(i=0;i<n&&!KB_YUK;i++)kbYukle(l[i]);
    /* önce hepsinin genişliği tek yerleşimle okunur; önbellekte olanlar sonra yalnız yazılır (öğe başına yaz-oku → N yerleşim idi) */
    for(i=0;i<n;i++)W[i]=l[i].clientWidth;
    for(i=0;i<n;i++){e=l[i];ad=e.getAttribute('data-ad');if(ad==null)ad=e.textContent;P[i]=W[i]&&KB_OLCU[ad+'|'+W[i]+ek]?W[i]:null;if(KB_D&&P[i]!==null)KB_D.on++;}
    for(i=0;i<n;i++)try{kbTek(l[i],ek,P[i]);}catch(x){}
    hep=n>0;for(i=0;i<n&&hep;i++)if(!l[i]._kb)hep=false;
    KB_SON=hep?sig:'';
    if(KB_KIR&&!KB_ST)KB_ST=setTimeout(function(){(window.requestIdleCallback||setTimeout)(kbSakla);},2000);   /* yazma boşta, girişi geciktirmesin */
  }
  /* document.fonts.status başka yazı tiplerinin (KaTeX, pdf.js) yüklemesi yüzünden 'loading' kalabilir; başlığın kendi yazı tipi için check() yeter (J8'de önbellek bu yüzden hiç tutmuyordu) */
  function kbYaziHazir(el){var f=document.fonts,r;
    if(KB_D){KB_D.yc++;try{var c0=getComputedStyle(el);KB_D.ys=c0.fontWeight+' '+c0.fontSize+' '+c0.fontFamily;}catch(e){}}
    if(!f||f.status==='loaded')r=true;else try{var c=getComputedStyle(el);r=!!f.check(c.fontWeight+' '+c.fontSize+' '+c.fontFamily);}catch(e){r=false;}
    if(KB_D)KB_D.yh=r;return r;}
  function kbTek(el,ek,w0){
    var ad=el.getAttribute('data-ad');
    if(ad==null){ad=el.textContent;el.setAttribute('data-ad',ad);}
    var ws;
    function kur(sh){ws=ws||ad.split(/\s+/).filter(Boolean);el.innerHTML=ws.map(function(w){return '<span class="kw">'+esc(sh?hece(w).join('­'):w)+'</span>';}).join(' ');}
    /* aynı ad + aynı genişlik + aynı pencere/tema için sonuç saklanır; öğe zaten o sonuçla duruyorsa hiç dokunulmaz */
    var W0=w0!=null?w0:el.clientWidth;if(!W0)return; // gizli: görünür olunca yeniden denenir
    var dar=null;   // [sıra, oran, kenar]: 8 pikselde bile taşan kelime (320 piksellik telefon) enine hafif daraltılır, bölünmez
    function daralt(){if(!dar)return;var s=el.querySelectorAll('.kw');dar.forEach(function(d){if(s[d[0]]){s[d[0]].style.transform='scaleX('+d[1]+')';s[d[0]].style.margin='0 '+d[2]+'px';}});}
    var key=ad+'|'+W0+(ek!=null?ek:'|'+(KB_VW||innerWidth)+'|'+kbTema()),hz=KB_OLCU[key];
    if(hz){if(el._kb===key){if(KB_D)KB_D.dok++;return;}
      el.style.cssText='';kur(hz.sh);dar=hz.dar||null;daralt();el.style.letterSpacing=hz.ls||'';el.style.overflowWrap='normal';el.style.wordBreak='normal';el.style.webkitHyphens='manual';el.style.hyphens='manual';el.style.fontSize=hz.fs+'px';el._kb=key;return;}
    if(KB_D)KB_D.ol++;
    el.style.cssText='';kur(false);
    var cs=getComputedStyle(el),ilk=parseFloat(cs.fontSize)||14,W=el.clientWidth;
    if(!W)return;
    var bitti=function(sh){if(kbYaziHazir(el)){if(!KB_OLCU[key]){KB_SIRA.push(key);if(KB_SIRA.length>KB_MAX)delete KB_OLCU[KB_SIRA.shift()];}KB_OLCU[key]={fs:parseFloat(el.style.fontSize)||ilk,sh:sh,ls:el.style.letterSpacing||'',dar:dar};el._kb=key;KB_KIR=true;if(KB_D)KB_D.sak++;}};
    el.style.overflowWrap='normal';el.style.wordBreak='normal';el.style.webkitHyphens='manual';el.style.hyphens='manual';
    var sp=el.querySelectorAll('.kw'),fs=ilk,taban=Math.min(ilk,Math.max(8,Math.floor(ilk*.6)));   // 8: Android WebView bundan küçük yazıyı 8'e yuvarlar, ölçü şaşar
    function genisSigdi(){for(var i=0;i<sp.length;i++)if(sp[i].getBoundingClientRect().width>W+.5)return false;return true;}
    function sigdi(){
      var lh=parseFloat(getComputedStyle(el).lineHeight)||fs*1.17;
      return genisSigdi()&&Math.round(el.getBoundingClientRect().height/lh)<=3;
    }
    // 1) kendi harf aralığıyla biraz küçülür  2) harf aralığı daralır, baştan denenir  3) son çare hece (yalnız çok uzun tek kelime)
    var adim=[['',Math.max(taban,ilk*.8)],['.02em',taban],['-.02em',taban]],ai;
    for(ai=0;ai<adim.length;ai++){
      el.style.letterSpacing=adim[ai][0];fs=ilk;
      while(true){
        el.style.fontSize=fs+'px';
        if(sigdi()){bitti(false);return;}
        if(fs<=adim[ai][1])break;
        fs=Math.max(adim[ai][1],fs-.5);
      }
    }
    if(genisSigdi()){bitti(false);return;}
    var tb=[],oz=true;for(var ki=0;ki<sp.length;ki++){var gw=sp[ki].offsetWidth;if(gw>W){var kr=Math.floor(W/gw*1000)/1000;if(kr<.78)oz=false;tb.push([ki,kr,-Math.ceil((gw-W)/2)]);}}
    if(oz&&tb.length){dar=tb;daralt();bitti(false);return;}
    kur(true);sp=el.querySelectorAll('.kw');
    el.style.fontSize=taban+'px';bitti(true);
  }
  // ---------- kitap açma: kapak animasyonu + kısa ses ----------
  var KAC=null,KNOISE=null;
  function kitapSes(gec){
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      if(!KAC)KAC=new C();
      var ac=KAC;if(ac.state==='suspended'&&ac.resume)ac.resume();
      var t=ac.currentTime+.02+(gec||0),m=ac.createGain();m.gain.value=.25;m.connect(ac.destination);
      if(!KNOISE){var n=Math.floor(ac.sampleRate*.6),b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0),i;for(i=0;i<n;i++)d[i]=Math.random()*2-1;KNOISE=b;}
      function gur(g,a,tb,tz,pk){g.gain.setValueAtTime(.0001,tb);g.gain.exponentialRampToValueAtTime(pk,tb+a);g.gain.exponentialRampToValueAtTime(.0001,tz);}
      // 1) kapak gıcırtısı: bandgeçiren gürültü, süzgeç yukarı kayar
      var s1=ac.createBufferSource();s1.buffer=KNOISE;var f1=ac.createBiquadFilter(),g1=ac.createGain();
      f1.type='bandpass';f1.Q.value=6;f1.frequency.setValueAtTime(380,t);f1.frequency.exponentialRampToValueAtTime(900,t+.32);
      gur(g1,.08,t,t+.34,.22);s1.connect(f1);f1.connect(g1);g1.connect(m);s1.start(t);s1.stop(t+.36);
      // 2) yumuşak tok vuruş
      var o=ac.createOscillator(),g2=ac.createGain();o.type='sine';o.frequency.setValueAtTime(120,t+.02);o.frequency.exponentialRampToValueAtTime(55,t+.2);
      gur(g2,.01,t+.02,t+.24,.8);o.connect(g2);g2.connect(m);o.start(t+.02);o.stop(t+.26);
      // 3) sayfa hışırtısı: iki kısa tiz gürültü
      [.16,.3].forEach(function(dt,i){
        var s=ac.createBufferSource();s.buffer=KNOISE;var f=ac.createBiquadFilter(),g=ac.createGain();
        f.type='bandpass';f.Q.value=.9;f.frequency.value=i?4200:3200;
        gur(g,.05,t+dt,t+dt+(i?.24:.18),i?.16:.2);s.connect(f);f.connect(g);g.connect(m);s.start(t+dt,i*.1);s.stop(t+dt+.28);
      });
    }catch(e){}
  }
  // v274: raftan kitap tutma sesi — parmakların cilde değdiği yumuşak tok ses + karton sürtünmesi + yandaki kitaba hafif tık
  function tutSes(){
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      if(!KAC)KAC=new C();
      var ac=KAC;if(ac.state==='suspended'&&ac.resume)ac.resume();
      var t=ac.currentTime+.015,m=ac.createGain();m.gain.value=.28;m.connect(ac.destination);
      if(!KNOISE){var n=Math.floor(ac.sampleRate*.6),b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0),i;for(i=0;i<n;i++)d[i]=Math.random()*2-1;KNOISE=b;}
      function gur(g,a,tb,tz,pk){g.gain.setValueAtTime(.0001,tb);g.gain.exponentialRampToValueAtTime(pk,tb+a);g.gain.exponentialRampToValueAtTime(.0001,tz);}
      // 1) parmak cilde değer: kısa, boğuk tok ses
      var o=ac.createOscillator(),g1=ac.createGain();o.type='sine';o.frequency.setValueAtTime(190,t);o.frequency.exponentialRampToValueAtTime(85,t+.09);
      gur(g1,.006,t,t+.11,.55);o.connect(g1);g1.connect(m);o.start(t);o.stop(t+.13);
      // 2) cilt rafta/komşu kitapta sürtünür: alçak geçiren gürültü, aşağı kayan süzgeç
      var s=ac.createBufferSource();s.buffer=KNOISE;var f=ac.createBiquadFilter(),g2=ac.createGain();
      f.type='lowpass';f.Q.value=1.2;f.frequency.setValueAtTime(1800,t+.03);f.frequency.exponentialRampToValueAtTime(700,t+.2);
      gur(g2,.03,t+.03,t+.22,.32);s.connect(f);f.connect(g2);g2.connect(m);s.start(t+.03,.2);s.stop(t+.24);
      // 3) yandaki kitaba hafif tık
      var s3=ac.createBufferSource();s3.buffer=KNOISE;var f3=ac.createBiquadFilter(),g3=ac.createGain();
      f3.type='bandpass';f3.Q.value=3;f3.frequency.value=2600;
      gur(g3,.003,t+.07,t+.11,.18);s3.connect(f3);f3.connect(g3);g3.connect(m);s3.start(t+.07,.4);s3.stop(t+.12);
    }catch(e){}
  }
  var KMESGUL=false;
  function kitapAc(btn,git){
    if(KMESGUL||ND_ANI||!btn)return;
    // v329: kitap ekran ortasına büyür, kapak sırttan açılır, sonra dosya listesine çapraz geçiş (ortak kapak animasyonu); ses kapağın açılmaya başladığı ana zamanlanır
    kaAcSade(btn,'kb',git,{sesAz:function(){kitapSes();},sesBasla:function(){kitapSes(.4);}});
  }
  // ---------- raf: ders kitapları ----------
  // kapak renkleri [açık ton, koyu ton]: MF'nin mavi/turuncu çizgisine uygun, neşeli ama sakin
  var RENKLER=[['#2F52E0','#1530A8'],['#FF8A2A','#D95F00'],['#17A2A8','#0B6F78'],['#2FA05A','#176B3A'],['#8B5CD6','#5B33A6'],['#E5484D','#A8262B'],['#27397F','#141F52'],['#F2A91E','#C27800'],['#E2579A','#A92C6C'],['#5F6E8C','#374260'],['#3E8EDE','#1D5DA8'],['#7BAA2F','#4D7512']];
  /* kitap rengi: her ders ilk görüldüğünde en az kullanılan renge atanır ve saklanır (yan yana aynı renk olmasın, renk sonra değişmesin) */
  var RMAP=null;
  // iki renkli temalar (sk/sl/sb/bm): kitap ve defterler temanın iki rengini alır; [açık,koyu] çiftleri
  var IKILI={sk:{m:['#BE1240','#86032A'],a:['#FDB912','#D99A00'],k:'#5C0A1E'},sl:{m:['#21497A','#0E2847'],a:['#FFED00','#DCCB00'],k:'#0E2847'},sb:{m:['#2E2E2E','#0F0F0F'],a:['#FFFFFF','#DADADA'],k:'#111111'},bm:{m:['#A23A3A','#702020'],a:['#6FCBF3','#2F9FD3'],k:'#4A1616'}};
  function ikiliTema(){var l=document.documentElement.classList,k;for(k in IKILI)if(l.contains('mf-renk-'+k))return IKILI[k];return null;}
  // tema rengi: tek=true → ana renk; değilse sırt indeksi çiftse ana, tekse vurgu rengi. [c1,c2,c3(şerit),c4(yazı)]
  function ikiliRenk(t,tek){/* 5. eleman c5: yaldız yazı rengi (kitap rafında koyu plaka üstünde) */var m=t.m,a=t.a;return tek?[m[0],m[1],a[0],'#FFFFFF',a[0]]:[a[0],a[1],m[0],t.k,a[0]];}
  function renkVar(r){return '--c1:'+r[0]+';--c2:'+r[1]+(r[2]?';--c3:'+r[2]+';--c4:'+r[3]+(r[4]?';--c5:'+r[4]:''):'');}
  // IKS: raftaki sıra (ders → konum); iki renkli temada renkler raf sırasına göre dönüşümlü (yan yana kitaplar hep farklı), her görünümde aynı ders aynı renk
  var IKS=null;
  function renkOf(ad,sira){ad=String(ad);
    if(!RMAP){try{RMAP=JSON.parse(localStorage.getItem('mf-kitap-renk')||'{}')||{};}catch(e){RMAP={};}}
    if(RMAP[ad]==null||!RENKLER[RMAP[ad]]){var say=RENKLER.map(function(){return 0;}),k,h=5381,i,en=1e9,sec=0;for(k in RMAP)if(RENKLER[RMAP[k]])say[RMAP[k]]++;
      for(i=0;i<ad.length;i++)h=((h<<5)+h+ad.charCodeAt(i))|0;h=(h>>>0)%RENKLER.length;
      for(i=0;i<RENKLER.length;i++){var j=(h+i)%RENKLER.length;if(say[j]<en){en=say[j];sec=j;}}
      RMAP[ad]=sec;try{localStorage.setItem('mf-kitap-renk',JSON.stringify(RMAP));}catch(e){}}
    var t=ikiliTema();if(t){if(!IKS){IKS={};try{rafSira().forEach(function(k,i){IKS[k.d]=i;});}catch(e){}}return ikiliRenk(t,(sira!=null?sira:IKS[ad]!=null?IKS[ad]:RMAP[ad])%2===0);}
    return RENKLER[RMAP[ad]];}
  // ---------- sınıfa göre dersler ----------
  var ORTA_L=['Matematik','Türkçe','Fen Bilimleri','Sosyal Bilgiler','İngilizce','Din Kültürü'];
  var LISE_L=['Matematik','Geometri','Türkçe','Edebiyat','Fizik','Kimya','Biyoloji','Tarih','Coğrafya','Felsefe','Din Kültürü','İngilizce'];
  var ALAN_L={SAY:['Matematik','Geometri','Fizik','Kimya','Biyoloji','Türkçe','TYT Sosyal'],EA:['Matematik','Geometri','Edebiyat','Tarih','Coğrafya','Türkçe','Felsefe','Din Kültürü','TYT Fen'],SOZ:['Edebiyat','Tarih','Coğrafya','Felsefe','Din Kültürü','Türkçe','Matematik','Geometri','TYT Fen'],DIL:['İngilizce','Almanca','Türkçe','Matematik','Geometri','TYT Fen','TYT Sosyal']};
  // öğrencinin sınıfına uygun ders listesi; sınıf seçilmediyse null (hepsi)
  function sinifDersler(){
    var f=null;try{f=window.MF_SINIF&&window.MF_SINIF();}catch(e){}
    if(!f)return null;
    var n=f.sinif;
    if(n==='5'||n==='6'||n==='7')return ORTA_L;
    if(n==='8')return ['Matematik','Türkçe','Fen Bilimleri','İnkılap Tarihi','İngilizce','Din Kültürü'];
    if((n==='11'||n==='12'||n==='Mezun')&&ALAN_L[f.alan])return ALAN_L[f.alan];
    return LISE_L;
  }
  // kitap kapağı çizgi resimleri (48x48, tek renk çizgi)
  // v285: kapak simgeleri — ince çizgili, derse özgü (kitap ve defterlerde ortak)
  var T='<text x="24" y="31" text-anchor="middle" font-size="19" font-weight="700" fill="currentColor" stroke="none" font-family="Georgia,\'Times New Roman\',serif">';
  var IKON={
    'Matematik':'<path d="M8 41h33M8 41V8M38.5 38.5 41 41l-2.5 2.5M5.5 10.5 8 8l2.5 2.5"/><path d="M12 35c5 0 7-22 15-22s9 13 14 8"/><circle cx="27" cy="13" r="1.7" fill="currentColor"/>',
    'Geometri':'<circle cx="24" cy="8.5" r="2.6"/><path d="M24 5.9V3M22.7 10.8 13.5 40M25.3 10.8 34.5 40M33.4 36.5l1.1 3.5 1.2-3.6"/><path d="M8 30.5q16 11 32 0"/>',
    'Türkçe':'<text x="24" y="37" text-anchor="middle" font-size="30" font-weight="400" fill="currentColor" stroke="none" font-family="Georgia,\'Times New Roman\',serif">Ğ</text>',
    'Edebiyat':'<g transform="translate(-2 0)"><path d="M14 34h18l-2 8H16zM18.5 34v-3h9v3"/><path d="M23 31C26 19 33 10 42 5c-1 9-7 17-16 21M23 31l14-21"/></g>',
    'Fizik':'<path d="M24 10 36 32H12z"/><path d="M2 28.5l15-5.3M31 22.5 46 15M31.6 24.2 46 23.5M32.2 25.8 46 32"/>',
    'Kimya':'<path d="M24 10l12.1 7v14L24 38l-12.1-7V17zM24 10V4.5M36.1 31l4.6 2.7M11.9 17l-4.6-2.7"/><circle cx="24" cy="24" r="7.6"/>',
    'Biyoloji':'<path d="M14 4c0 8 20 12 20 20s-20 12-20 20M34 4c0 8-20 12-20 20s20 12 20 20"/><path d="M16.5 8.6h15M20.5 13h7M20.5 35h7M16.5 39.4h15"/>',
    'Tarih':'<path d="M10 8h28M13 12h22M16 17v21M32 17v21M21.3 17v21M26.7 17v21M14 38h20M11 42h26"/><circle cx="12.4" cy="14.8" r="3"/><circle cx="35.6" cy="14.8" r="3"/>',
    'Coğrafya':'<circle cx="24" cy="20" r="13"/><ellipse cx="24" cy="20" rx="5.4" ry="13"/><path d="M11 20h26M12.6 13.5h22.8M12.6 26.5h22.8M24 33v8M17 42h14"/>',
    'Felsefe':'<path d="M12 8l5 5h14l5-5v26c0 6-5 10-12 10S12 40 12 34z"/><circle cx="19" cy="21" r="4.3"/><circle cx="29" cy="21" r="4.3"/><path d="M22.6 27h2.8L24 29.6z"/>',
    'Din Kültürü':'<path d="M12 12h24v24H12zM24 7 41 24 24 41 7 24z"/><circle cx="24" cy="24" r="5.5"/>',
    'İngilizce':'<path d="M9 7h30a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H22l-9 9v-9H9a4 4 0 0 1-4-4V11a4 4 0 0 1 4-4z"/><text x="24" y="25" text-anchor="middle" font-size="14" font-weight="700" letter-spacing="1" fill="currentColor" stroke="none" font-family="Georgia,serif">EN</text>',
    'Almanca':'<path d="M9 7h30a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H22l-9 9v-9H9a4 4 0 0 1-4-4V11a4 4 0 0 1 4-4z"/><text x="24" y="25" text-anchor="middle" font-size="14" font-weight="700" letter-spacing="1" fill="currentColor" stroke="none" font-family="Georgia,serif">DE</text>',
    'Fen Bilimleri':'<path d="M19 5.5l5.5 2-5.2 14.4-5.5-2zM16.4 21.5l-1 3M24.3 12.6c9 3 10.2 16 1 22M11 29h15M25.3 34.6V42M8 42h32"/>',
    'Sosyal Bilgiler':'<path d="M7 12l11-4 12 4 11-4v27l-11 4-12-4-11 4zM18 8v27M30 12v27"/><path d="M24 30s-4.6-4.7-4.6-8a4.6 4.6 0 0 1 9.2 0c0 3.3-4.6 8-4.6 8z"/><circle cx="24" cy="22" r="1.5" fill="currentColor"/>',
    'TYT Fen':'<path d="M18 5h10M20 5v12L9 37c-1 3 1 5 4 5h20c3 0 5-2 4-5L26 17V5M12.5 31h21"/><ellipse cx="23" cy="26" rx="11" ry="3.8" transform="rotate(-20 23 26)" stroke-width="1.2"/>',
    'TYT Sosyal':'<circle cx="14" cy="26" r="8.5"/><ellipse cx="14" cy="26" rx="3.4" ry="8.5"/><path d="M5.5 26h17M29 15h14M30 18h12M32 18v19M36 18v19M40 18v19M30 37h12M29 41h14"/>',
    'İnkılap Tarihi':'<path d="M11 41C3 33 3 17 11 7M37 41c8-8 8-24 0-34M6.5 31l4.5-1M4.8 23l4.6 1M7.6 15l4.4 2.6M41.5 31 37 30M43.2 23l-4.6 1M40.4 15 36 17.6" stroke-width="1.4"/><text x="24" y="28.6" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none" font-family="Georgia,serif">1923</text>',
    'Diğer':'<path d="M6 21V11a2 2 0 0 1 2-2h9l3 3h14a2 2 0 0 1 2 2v5M6 21h36v19a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2z"/>'
  };
  var IKON_GEN='<path d="M10 6h24a4 4 0 0 1 4 4v32H14a4 4 0 0 1-4-4zM10 38a4 4 0 0 1 4-4h24M17 14h14M17 20h10"/>';
  function ikonHtml(d){return '<svg class="kb-lo" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'+(IKON[d]||IKON_GEN)+'</svg>';}
  function kbBuyuk(t){t=String(t==null?'':t);try{return t.toLocaleUpperCase('tr');}catch(x){return t.replace(/i/g,'İ').replace(/ı/g,'I').toUpperCase();}}   // büyük harf JS'te (CSS text-transform tr yerelini yok sayabiliyor)
  function kitapHtml(d,n,sira){
    var r=renkOf(d,sira);
    return '<div class="kt-hucre"><button type="button" class="kt-bk'+(n?'':' bos')+'" data-ders="'+esc(d)+'" style="'+renkVar(r)+'" aria-label="'+esc(d)+', '+(n?n+' dosya':'dosya yok')+'"><span class="kb-sf" aria-hidden="true"><b>'+esc(d)+'</b></span><span class="kb-kap"><i class="kb-cilt"></i><span class="kb-ic">'+ikonHtml(d)+'<b class="kb-ad" lang="tr">'+esc(kbBuyuk(d))+'</b><small>'+kbBuyuk(n?n+' dosya':'boş')+'</small></span></span></button></div>';
  }
  // raftaki son satırı boş gözlerle tamamla (raf tahtası tam genişlikte görünsün)
  function dolgu(){
    var raf=$('kt-raf'),k=$('kt-kitaplar');if(!raf||!k||raf.hidden)return;
    [].forEach.call(k.querySelectorAll('.kt-hucre.bosluk'),function(e){e.parentNode.removeChild(e);});
    var n=k.querySelectorAll('.kt-hucre').length;
    if(!n)return;
    var c=getComputedStyle(raf).gridTemplateColumns.split(' ').length||1,e=(c-n%c)%c,i;
    for(i=0;i<e;i++){var d=document.createElement('div');d.className='kt-hucre bosluk';d.setAttribute('aria-hidden','true');k.appendChild(d);}
  }
  // raftaki kitap sırası: [{d:ders, n:dosya sayısı}] — rafta ve kitap içindeki sırt sırasında aynı
  function rafSira(){
    var say={},dolu=[],bos=[],gor={},sd=sinifDersler(),out=[];
    dosyalar().forEach(function(m){var d=dersOf(m);say[d]=(say[d]||0)+1;});
    var tum=dersler().filter(function(d){return d!==DIG;}),sira=[];
    if(sd)sd.forEach(function(d){if(sira.indexOf(d)<0)sira.push(d);});
    tum.forEach(function(d){if(sira.indexOf(d)<0)sira.push(d);});
    // sıra: sınıfın dersleri, sonra diğerleri; dosyası olan ders her zaman görünür, boşlar yalnız sınıfın listesindeyse (sınıf yoksa hepsi)
    sira.forEach(function(d){if(gor[d])return;gor[d]=1;if(say[d])dolu.push(d);else if(!sd||sd.indexOf(d)>=0)bos.push(d);});
    Object.keys(say).forEach(function(d){if(!gor[d]&&d!==DIG){gor[d]=1;dolu.push(d);}});
    dolu.forEach(function(d){out.push({d:d,n:say[d]});});
    if(say[DIG])out.push({d:DIG,n:say[DIG]});
    bos.forEach(function(d){out.push({d:d,n:0});});
    return out;
  }
  function rafCiz(){
    var rs=rafSira(),el=$('kt-kitaplar');IKS={};rs.forEach(function(k,i){IKS[k.d]=i;});
    /* içerik (ders sırası, dosya sayıları, renkler/tema) değişmediyse raf yeniden kurulmaz; başlıklar yeniden ölçülmez */
    var h=rs.map(function(k,i){return kitapHtml(k.d,k.n,i);}).join('');
    if(h===el._rafH&&el.firstChild){if(window.MF_OLC_ON&&MF_OLC_ON())KB_RAF='aynı';return false;}
    el.innerHTML=h;el._rafH=h;if(window.MF_OLC_ON&&MF_OLC_ON())KB_RAF='yeniden';return true;
  }
  // v273: kitap içinde, dosyaların altında öteki kitaplar rafa dikine dizili sırtlar olarak durur; sırta dokununca o kitaba geçilir
  function sirtHtml(d,n,sira){
    var r=renkOf(d,sira),h=0,i;for(i=0;i<d.length;i++)h=(h*31+d.charCodeAt(i))|0;
    var boy=88+((h>>>0)%4)*4, // sırt boyları hafif farklı (% olarak), gerçek raf gibi
        uw=d.split(/\s+/).reduce(function(m,w){return Math.max(m,w.length);},0); // en uzun kelime: yazı boyu
    return '<button type="button" class="kt-sr'+(n?'':' bos')+'" data-ders="'+esc(d)+'" style="'+renkVar(r)+';--sb:'+boy+'%;--sf:'+(uw<=7?11:uw<=8?10:uw<=9?9:8)+'px" aria-label="'+esc(d)+' kitabına geç, '+(n?n+' dosya':'dosya yok')+'">'+
      '<span class="sr-ic">'+ikonHtml(d)+'<b class="sr-ad" lang="tr">'+esc(kbBuyuk(d))+'</b><small>'+(n||'')+'</small></span></button>';
  }
  function sirtCiz(acik){
    var el=$('kt-sirtlar');if(!el)return;
    var l=rafSira().filter(function(k){return k.d!==acik;});
    el.hidden=!l.length;
    $('kt-sirt-raf').innerHTML=l.map(function(k,i){return sirtHtml(k.d,k.n,i);}).join('');
  }
  var rafGen=0,rafT=0;
  function rafDuzen(zorla){dolgu();kbSigdir(zorla===true,zorla===true?'ResizeObserver zorla':'rafDuzen');}
  try{
    if(window.ResizeObserver)new ResizeObserver(function(){var w=$('kt-raf').clientWidth;if(w&&w!==rafGen){rafGen=w;clearTimeout(rafT);rafT=setTimeout(function(){rafDuzen(true);},60);}}).observe($('kt-raf'));
    else window.addEventListener('resize',function(){clearTimeout(rafT);rafT=setTimeout(rafDuzen,100);});
  }catch(e){}
  // ---------- ders görünümü (rafta bir kitap açıkken) ----------
  var rafY=0;
  function dersAc(d){
    if(st.acik)return;
    rafY=window.scrollY||0;
    st.acik=d;st.ara='';$('kt-ara').value='';
    var rn=renkOf(d),dk=$('kt-dust');dk.style.setProperty('--c1',rn[0]);dk.style.setProperty('--c2',rn[1]);
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-ders',function(){dersKapat(true);});
    ciz();window.scrollTo(0,0);
  }
  function dersKapat(geriden){
    if(!st.acik)return;
    st.acik='';st.ara='';$('kt-ara').value='';
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-ders');
    ciz();window.scrollTo(0,rafY);
  }
  window.MF_KT_YENILE=function(){try{var rn,dk;if(st.acik){rn=renkOf(st.acik);dk=$('kt-dust');dk.style.setProperty('--c1',rn[0]);dk.style.setProperty('--c2',rn[1]);}ciz();}catch(e){}};
  window.addEventListener('mf-sinif-degisti',function(){try{ciz();}catch(e){}});
  function ciDosya(){
    var sr=$('kt-sirtlar');if(sr)sr.hidden=true;
    var arac=$('kt-arac'), ekle=$('kt-ekle'), ekle2=$('kt-ekle2'), serit=$('kt-serit'), raf=$('kt-raf'), dust=$('kt-dust'), ust=$('kt-ust'), bn=$('kt-bosnot');
    var acik=st.acik||'';
    if(st.hata||!window.indexedDB){
      ekle.hidden=ekle2.hidden=true;arac.hidden=true;serit.hidden=true;raf.hidden=true;dust.hidden=true;bn.hidden=true;ust.hidden=false;$('kt-depo').textContent='';
      listeEl.innerHTML='<div class="kt-bos"><div class="kt-bs">'+IK_UYARI+'</div><p>Bu tarayıcı dosya saklamayı desteklemiyor.</p></div>';
      return;
    }
    ekle.hidden=ekle2.hidden=false;
    serit.hidden=!!acik||!yedekGerek();
    var tum=dosyalar(), q=tr(st.ara).trim(), h='';
    ust.hidden=!!acik;dust.hidden=!acik;
    if(acik){
      // ders görünümü: yalnız bu dersin dosyaları
      var dl=tum.filter(function(m){return dersOf(m)===acik;});
      $('kt-dbas').textContent=acik;
      $('kt-dsay').textContent=dl.length?dl.length+' dosya':'Dosya yok';
      raf.hidden=true;bn.hidden=true;arac.hidden=!dl.length;
      if(!dl.length)h='<div class="kt-bos"><div class="kt-bs"><svg class="ic" aria-hidden="true"><use href="#i-klasor"/></svg></div><p>Bu derse henüz dosya eklemedin. <b>+ Dosya ekle</b> ile PDF ya da tahta fotoğrafı koy.</p></div>';
      else{
        dl=dl.filter(function(m){return !q||tr(m.ad).indexOf(q)>=0;});
        dl.sort(function(a,b){return b.eklendi-a.eklendi;});
        h=dl.length?dl.map(satirHtml).join(''):'<p class="pm-kucuk kt-yok">Eşleşen dosya yok.</p>';
      }
      listeEl.innerHTML=h;
      sirtCiz(acik);
    }else if(q){
      // arama: raf yerine, derslerin hepsinden eşleşen dosyalar düz liste (ders başlığı altında)
      raf.hidden=true;bn.hidden=true;arac.hidden=false;
      var gr={},sirali=dersler().concat([]);
      tum.forEach(function(m){if(tr(m.ad).indexOf(q)<0)return;(gr[dersOf(m)]=gr[dersOf(m)]||[]).push(m);});
      Object.keys(gr).forEach(function(d){if(sirali.indexOf(d)<0)sirali.push(d);});
      sirali.forEach(function(d){
        var l=gr[d];if(!l)return;
        l.sort(function(a,b){return b.eklendi-a.eklendi;});
        h+='<div class="kt-grup">'+esc(d)+'</div>'+l.map(satirHtml).join('');
      });
      listeEl.innerHTML=h||'<p class="pm-kucuk kt-yok">Eşleşen dosya yok.</p>';
    }else{
      raf.hidden=false;arac.hidden=!tum.length;bn.hidden=!!tum.length;
      listeEl.innerHTML='';
      if(rafCiz())rafDuzen();else kbSigdir(false,'diğer(raf aynı)');   /* raf aynıysa yalnız (gerekirse) başlık denetimi */
    }
    depoYaz();
  }
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function depoYaz(){
    var top=st.meta.reduce(function(a,m){return a+(m.boyut||0);},0);
    var el=$('kt-depo'), t='Kütüphane: '+boyutYaz(top);
    el.textContent=t;
    try{
      if(navigator.storage&&navigator.storage.estimate){
        navigator.storage.estimate().then(function(e){
          if(e&&e.quota!=null&&e.usage!=null){
            var bos=Math.max(0,e.quota-e.usage);
            el.textContent=t+' · Telefonda kullanılabilir alan: '+(bos>=1073741824?(bos/1073741824).toFixed(1).replace('.',',')+' GB':boyutYaz(bos));
          }
        }).catch(function(){});
      }
    }catch(e){}
  }

  // ---------- ekleme / düzenleme penceresi ----------
  var sh={kip:'',dosyalar:[],duz:null,ders:''};
  var shEl=$('kt-sheet');
  function dersSecenekleri(secili){
    var l=dersler(),sd=sinifDersler();
    if(sd){var on=sd.filter(function(d){return l.indexOf(d)>=0;});l=on.concat(l.filter(function(d){return on.indexOf(d)<0;}));}
    if(secili&&l.indexOf(secili)<0)l.splice(l.length-1,0,secili);
    $('kt-sh-ders').innerHTML=l.map(function(d){return '<option value="'+esc(d)+'"'+(d===secili?' selected':'')+'>'+esc(d)+'</option>';}).join('');
  }
  function shAc(){
    shEl.hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-sheet',function(){shEl.hidden=true;});
  }
  function shKapat(geriden){
    if(shEl.hidden)return;
    shEl.hidden=true;
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-sheet');
  }
  function onerilenDers(){
    var l=dersler(), d='';
    if(st.acik)return st.acik; // ders görünümündeyken o ders hazır seçili gelir
    try{d=JSON.parse(localStorage.getItem('pm-ayar')||'{}').ders||'';}catch(e){}
    if(l.indexOf(d)>-1)return d;
    d=localStorage.getItem('mf-kut-son-ders')||'';
    return l.indexOf(d)>-1?d:l[0];
  }
  function ekleSheet(dosyalar,reddedilen){
    sh.kip='ekle';sh.dosyalar=dosyalar;sh.duz=null;
    $('kt-sh-baslik').textContent=dosyalar.length>1?dosyalar.length+' dosya ekle':'Dosya ekle';
    var u=$('kt-sh-uyari');
    u.hidden=!reddedilen.length;u.textContent=reddedilen.join(' ');
    $('kt-sh-satirlar').innerHTML=dosyalar.map(function(f,i){
      return '<div class="kt-sh-satir"><span class="kt-sim">'+(f.tur==='pdf'?'<svg class="ic" aria-hidden="true"><use href="#i-belge"/></svg>':'<svg class="ic" aria-hidden="true"><use href="#i-resim"/></svg>')+'</span><input type="text" class="lex-in kt-ad-in" data-i="'+i+'" value="'+esc(f.ad)+'" maxlength="150" aria-label="Dosya adı"><span class="kt-boy">'+boyutYaz(f.file.size)+'</span></div>';
    }).join('');
    dersSecenekleri(onerilenDers());
    $('kt-sh-kaydet').textContent='Kaydet';
    shAc();
  }
  function duzenleSheet(m){
    sh.kip='duzenle';sh.duz=m;sh.dosyalar=[];
    $('kt-sh-baslik').textContent='Dersi değiştir';
    $('kt-sh-uyari').hidden=true;
    $('kt-sh-satirlar').innerHTML='<div class="kt-sh-satir"><span class="kt-sim">'+(m.tur==='pdf'?'<svg class="ic" aria-hidden="true"><use href="#i-belge"/></svg>':'<svg class="ic" aria-hidden="true"><use href="#i-resim"/></svg>')+'</span><input type="text" class="lex-in kt-ad-in" data-i="0" value="'+esc(m.ad)+'" maxlength="150" aria-label="Dosya adı"></div>';
    dersSecenekleri(m.ders);
    $('kt-sh-kaydet').textContent='Kaydet';
    shAc();
  }
  var kaydediyor=false;
  async function shKaydet(){
    if(kaydediyor)return;
    kaydediyor=true;$('kt-sh-kaydet').disabled=true;
    var ders=$('kt-sh-ders').value||'Diğer', girdiler=document.querySelectorAll('#kt-sh-satirlar .kt-ad-in');
    try{
      if(sh.kip==='duzenle'){
        var m=sh.duz, ad=(girdiler[0].value||'').trim();
        m.ad=uzantisiz(ad)||m.ad;m.ders=ders;
        await metaYaz(m);
        shKapat();bildir('Kaydedildi.');
      }else{
        var ilk=!st.meta.length, eklenen=0, hatali=0, son=null;
        for(var i=0;i<sh.dosyalar.length;i++){
          var f=sh.dosyalar[i], ad2=uzantisiz((girdiler[i].value||'').trim())||f.ad;
          var id=yeniId();
          var blob=f.file.slice(0,f.file.size,f.mime);
          var meta={id:id,ad:ad2,ders:ders,tur:f.tur,mime:f.mime,boyut:f.file.size,eklendi:Date.now(),sonSayfa:1};
          try{
            await islem(['meta','veri'],'readwrite',function(t){t.objectStore('veri').put({id:id,blob:blob});t.objectStore('meta').put(meta);});
            eklenen++;
          }catch(e){hatali++;son=e;}
        }
        if(eklenen){
          try{localStorage.setItem('mf-kut-son-ders',ders);}catch(e){}
          if(ilk&&navigator.storage&&navigator.storage.persist){try{navigator.storage.persist();}catch(e){}}
        }
        shKapat();
        if(hatali)bildir(eklenen?eklenen+' dosya eklendi, '+hatali+' dosya eklenemedi. '+hataMesaji(son):hataMesaji(son),true);
        else bildir(eklenen+' dosya eklendi.');
        // PDF görüntüleyiciyi internet varken önceden indir (sonra internetsiz açılsın)
        if(eklenen&&navigator.onLine!==false)['pdfjs.min.mjs','pdfjs.worker.min.mjs','jbig2.wasm','openjpeg.wasm'].forEach(function(u){try{fetch(u).catch(function(){});}catch(e){}});
      }
      await yenile();
    }catch(e){
      bildir(hataMesaji(e),true);
    }finally{kaydediyor=false;$('kt-sh-kaydet').disabled=false;}
  }
  shEl.addEventListener('click',function(e){
    if(e.target.getAttribute&&e.target.getAttribute('data-kapat'))shKapat();
  });
  $('kt-sh-iptal').addEventListener('click',function(){shKapat();});
  $('kt-sh-kaydet').addEventListener('click',shKaydet);

  // ---------- dosya seçimi ----------
  var inp=$('kt-dosya');
  // v272: kitap (ders görünümü) içindeki düğme de bağlanır; seçilen dosyalar o derse hazır seçili gelir (onerilenDers)
  ['kt-ekle','kt-ekle2'].forEach(function(id){var b=$(id);if(b)b.addEventListener('click',function(){inp.value='';inp.click();});});
  inp.addEventListener('change',function(){
    var fl=Array.prototype.slice.call(inp.files||[]), gecerli=[], red=[];
    fl.forEach(function(f){
      var t=(f.type||'').toLowerCase(), pdf=t==='application/pdf'||(!t&&/\.pdf$/i.test(f.name));
      var res=t.indexOf('image/')===0;
      if(!pdf&&!res){red.push('"'+f.name+'" PDF ya da resim olmadığı için eklenmedi.');return;}
      if(f.size>MAX){red.push('"'+f.name+'" '+boyutYaz(f.size)+' olduğu için eklenmedi (en çok 100 MB).');return;}
      if(f.size>BUYUK)red.push('"'+f.name+'" '+boyutYaz(f.size)+': büyük dosya, eski telefonlarda yavaş açılabilir.');
      gecerli.push({file:f,tur:pdf?'pdf':'resim',mime:pdf?'application/pdf':t,ad:uzantisiz(f.name)||'Dosya'});
    });
    inp.value='';
    if(!gecerli.length){if(red.length)bildir(red.join(' '),true);return;}
    bildir('');
    ekleSheet(gecerli,red);
  });

  // ---------- liste olayları ----------
  var araT=0;
  $('kt-ara').addEventListener('input',function(e){
    clearTimeout(araT);var v=e.target.value;
    araT=setTimeout(function(){st.ara=v;ciz();},120);
  });
  $('kt-kitaplar').addEventListener('click',function(e){
    var b=e.target.closest('.kt-bk');if(!b)return;
    var d=b.getAttribute('data-ders');
    kitapAc(b,function(){dersAc(d);});
  });
  $('kt-dgeri').addEventListener('click',function(){dersKapat(false);});
  // sırttan başka kitaba geç: kitap tutulma sesiyle hafifçe aşağı kımıldar, sayfa o kitapla yenilenir (geri tuşu yine rafa döner)
  $('kt-sirt-raf').addEventListener('click',function(e){
    var b=e.target.closest('.kt-sr');if(!b||KMESGUL||!st.acik)return;
    var d=b.getAttribute('data-ders'),az=false;try{az=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches);}catch(x){}
    function gec(){st.acik=d;st.ara='';$('kt-ara').value='';var rn=renkOf(d),dk=$('kt-dust');dk.style.setProperty('--c1',rn[0]);dk.style.setProperty('--c2',rn[1]);
      ciz();try{window.scrollTo({top:0,behavior:az?'auto':'smooth'});}catch(x){window.scrollTo(0,0);}}
    tutSes();if(az){gec();return;}
    // sırt tutulunca hafifçe aşağı kımıldar, sonra kitabın dosyaları gelir
    KMESGUL=true;b.classList.add('cek');
    setTimeout(function(){try{gec();}finally{KMESGUL=false;}},260);
  });
  $('kt-serit').addEventListener('click',function(){
    var y=$('yd-kart');
    if(y&&y.scrollIntoView)y.scrollIntoView({behavior:'smooth',block:'start'});
  });
  listeEl.addEventListener('click',function(e){
    var d=e.target.closest('.kt-dd');
    if(d){menuAc(d.getAttribute('data-id'));return;}
    var a=e.target.closest('.kt-ac');
    if(a)gorAc(a.getAttribute('data-id'));
  });
  function bul(id){for(var i=0;i<st.meta.length;i++)if(st.meta[i].id===id)return st.meta[i];return null;}

  // ---------- satır menüsü ----------
  var mnEl=$('kt-menu'), mnId=null;
  function menuAc(id){
    var m=bul(id);if(!m)return;
    mnId=id;$('kt-mn-ad').textContent=m.ad;
    ['ders','paylas'].forEach(function(i){mnEl.querySelector('[data-i="'+i+'"]').hidden=m.tip==='not';});   // not defterinde yalnız ad ve sil
    mnEl.hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-menu',function(){mnEl.hidden=true;});
  }
  function menuKapat(){
    if(mnEl.hidden)return;
    mnEl.hidden=true;
    if(window.LEX_GERI)window.LEX_GERI.dus('kt-menu');
  }
  mnEl.addEventListener('click',function(e){
    if(e.target.getAttribute&&e.target.getAttribute('data-kapat')){menuKapat();return;}
    var b=e.target.closest('.kt-mn-b');if(!b)return;
    var m=bul(mnId), i=b.getAttribute('data-i');
    menuKapat();
    if(!m)return;
    // geri tuşu kaydı kapanırken popstate asenkron; işlemi bir sonraki turda yap
    setTimeout(function(){
      if(i==='ad')adDegistir(m);
      else if(i==='ders')duzenleSheet(m);
      else if(i==='paylas')paylas(m);
      else if(i==='sil')sil(m);
    },window.LEX_GERI?60:0);
  });
  async function adDegistir(m){
    var y=prompt('Yeni ad',m.ad);
    if(y===null)return;
    y=m.tip==='not'?y.replace(/\s+/g,' ').trim().slice(0,40):uzantisiz(y.trim());
    if(!y)return;
    try{m.ad=y;await metaYaz(m);bildir('Yeniden adlandırıldı.');await yenile();}
    catch(e){bildir(hataMesaji(e),true);}
  }
  async function sil(m){
    var ns=m.tip==='not'?notSay(m):0;
    if(!confirm('"'+m.ad+'" '+(m.tip==='not'?'defteri silinsin mi? '+(ns?'İçindeki '+ns+' sayfa da silinecek. ':''):'silinsin mi? ')+'Bu işlem geri alınamaz.'))return;
    try{
      await islem(['meta','veri'],'readwrite',function(t){t.objectStore('meta').delete(m.id);t.objectStore('veri').delete(m.id);});
      bildir('Silindi.');await yenile();
    }catch(e){bildir(hataMesaji(e),true);}
  }
  async function paylas(m,blobHazir){
    try{
      var b=blobHazir||await blobOku(m.id);
      if(!b){bildir('Dosya bulunamadı.',true);return;}
      var f=new File([b],guvenliAd(m),{type:m.mime||b.type});
      if(navigator.canShare&&navigator.share&&navigator.canShare({files:[f]})){
        try{await navigator.share({files:[f],title:m.ad});return;}
        catch(e){if(e&&e.name==='AbortError')return;}
      }
      var u=URL.createObjectURL(f), a=document.createElement('a');
      a.href=u;a.download=f.name;document.body.appendChild(a);a.click();a.remove();
      setTimeout(function(){URL.revokeObjectURL(u);},30000);
    }catch(e){bildir('Paylaşılamadı.',true);}
  }

  // ---------- görüntüleyici ----------
  var gor=$('kt-gor'), kaydir=$('kt-gor-kaydir'), ic=$('kt-gor-ic'), msg=$('kt-gor-msg'), sayfaEl=$('kt-gor-sayfa');
  var G=null; // açık görüntüleyici durumu
  var NDB=false; // v321: defter açılış animasyonu sürerken kalem ipucu balonu bekletilir (sayfa oturunca çıkar)
  // ---------- tam ekran (kalemle yazarken alt çubuğa/dock'a değip uygulamadan çıkılmasın) ----------
  var FS_E=document.documentElement;
  function tamEkranMi(){return !!(document.fullscreenElement||document.webkitFullscreenElement);}
  // Android uygulamasında web tam ekran API'si kullanılmaz: WebView'de requestFullscreen Capacitor'ün "özel görünüm"ünü açar,
  // web görünümü bir an gizlenip yeniden kurulur (tablette gri ekran, raf kayması, takılma). Çubukları yerelTam (MfKilit) gizler.
  function yerelMi(){try{var C=window.Capacitor;return !!(C&&C.isNativePlatform&&C.isNativePlatform());}catch(e){return false;}}
  function tamEkranIste(){
    if(yerelMi())return;
    try{
      var p=FS_E.requestFullscreen?FS_E.requestFullscreen({navigationUI:'hide'}):FS_E.webkitRequestFullscreen&&FS_E.webkitRequestFullscreen();
      if(p&&p.catch)p.catch(function(){});
    }catch(e){}
  }
  function tamEkranBirak(){
    try{
      if(!tamEkranMi())return;
      var p=document.exitFullscreen?document.exitFullscreen():document.webkitExitFullscreen&&document.webkitExitFullscreen();
      if(p&&p.catch)p.catch(function(){});
    }catch(e){}
  }
  // ---------- yerleşim değişince (tam ekran, döndürme, çizim sütunu) sayfaları yeniden sığdır ----------
  var duzT=0,duzLw=0;
  function duzenIste(){clearTimeout(duzT);duzT=setTimeout(duzenUygula,140);}
  // kalem modunda sayfa ekrana sığar: genişliğe ya da yüksekliğe göre en büyük hâli (taşmaz, kaydırmadan tamamı görünür)
  var duzLh=0;
  function sigZoom(g){
    var s=g.m.tur==='pdf'?g.sayfalar[(g.sayfa||1)-1]:{w:g.nw,h:g.nh};
    if(!s||!s.w||!s.h)return g.zoom;
    var aw=Math.max(120,kaydir.clientWidth-16),ah=Math.max(120,kaydir.clientHeight-24);
    return Math.min(1,Math.floor(ah*s.w/(s.h*aw)*1000)/1000);
  }
  function duzenUygula(){
    var g=G;
    if(!g)return;
    var w=kaydir.clientWidth,h=kaydir.clientHeight,sig=CZ.acik&&CZ.sig;
    if(!w||(Math.abs(w-duzLw)<2&&(!sig||Math.abs(h-duzLh)<2)))return;
    if(PN||(CZ.ciziyor)){duzenIste();return;}
    duzLw=w;duzLh=h;secTemizle();
    if(sig)g.zoom=sigZoom(g);
    if(g.m.tur==='pdf'){
      if(!g.sayfalar.length||!g.obs)return;
      var oran=kaydir.scrollHeight>0?kaydir.scrollTop/kaydir.scrollHeight:0;
      yerlestir(g,g.sayfa);kaydir.scrollTop=oran*kaydir.scrollHeight;
    }else resimOlcek(g);
  }
  document.addEventListener('fullscreenchange',duzenIste);
  document.addEventListener('webkitfullscreenchange',duzenIste);
  window.addEventListener('resize',duzenIste);
  try{new ResizeObserver(duzenIste).observe(kaydir);}catch(e){}
  // çizim çubuğu, ipucu ve açılır panel görüntüleyici gövdesinde (kaydırma alanının yanında) durur
  var govde=document.createElement('div');govde.className='kt-gor-govde';
  kaydir.parentNode.insertBefore(govde,kaydir);govde.appendChild(kaydir);
  ['kt-ciz-ac','kt-ciz-bar','kt-ciz-fly','kt-ciz-ipucu','kt-nd-gez','kt-nd-atla'].forEach(function(k){govde.appendChild($(k));});   // kalem düğmesi: sol kenarda, aşağıya yakın (Lex Odak gibi)
  // Android uygulaması: kalem modunda gezinme ve durum çubukları gizlenir (web'in tam ekran isteği WebView'de bunu yapmıyor)
  function yerelTam(a){try{var K=window.Capacitor&&window.Capacitor.Plugins&&window.Capacitor.Plugins.MfKilit;if(K&&K.tamEkran)K.tamEkran({acik:!!a}).catch(function(){});}catch(e){}}
  document.addEventListener('visibilitychange',function(){if(!document.hidden&&CZ.acik&&!NDB)yerelTam(true);});   // v331: açılış animasyonu sürerken değil
  var pdfjsP=null;
  function pdfjsYukle(){
    if(!pdfjsP){
      pdfjsP=import(new URL('pdfjs.min.mjs',document.baseURI).href).then(function(m){
        m.GlobalWorkerOptions.workerSrc='./pdfjs.worker.min.mjs';
        return m;
      }).catch(function(e){pdfjsP=null;throw e;});
    }
    return pdfjsP;
  }
  var kilitEski=null;
  function kilitle(k){
    var h=document.documentElement,b=document.body;
    if(k){kilitEski=[h.style.overflow,b.style.overflow];h.style.overflow='hidden';b.style.overflow='hidden';}
    else if(kilitEski){h.style.overflow=kilitEski[0];b.style.overflow=kilitEski[1];kilitEski=null;}
  }
  function mesaj(t,dugme){
    msg.hidden=false;msg.innerHTML='';
    var p=document.createElement('div');p.textContent=t;msg.appendChild(p);
    if(dugme){var b=document.createElement('button');b.type='button';b.textContent=dugme.ad;b.addEventListener('click',dugme.fn);msg.appendChild(b);}
  }
  async function gorAc(id){
    if(G)return;
    var m=bul(id);if(!m)return;
    G={m:m,id:id,zoom:1,sayfalar:[],obs:null,pdf:null,url:null,kapali:false,sayfa:1,kayitT:0,raf:0,blob:null,gorev:[]};
    var g=G;
    $('kt-gor-ad').textContent=m.ad;
    sayfaEl.textContent='';sayfaEl.classList.remove('nd-say');sayfaEl.removeAttribute('aria-label');
    ic.innerHTML='';msg.hidden=true;
    $('kt-gor-eksi').disabled=$('kt-gor-arti').disabled=false;
    $('kt-ciz-ac').hidden=false;$('kt-ds-ac').hidden=false;
    krBasla(m);
    gor.hidden=false;kilitle(true);
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-gor',function(){gorGeri();});
    try{
      if(m.tip==='not'){notDefterAc(g);return;}
      g.blob=await blobOku(id);
      if(g.kapali)return;
      if(!g.blob){mesaj('Dosya bulunamadı.');return;}
      if(m.tur==='pdf')await pdfAc(g);else resimAc(g);
    }catch(e){
      if(!g.kapali)mesaj('Dosya açılamadı.',{ad:'Telefonda aç',fn:function(){paylas(m,g.blob);}});
    }
  }
  function kapat(){
    var g=G;if(!g||g.kapali)return;
    cizKapat(false);dsKapat(true);
    g.kapali=true;G=null;
    kaydet(g,true);notYaz(g,true);ndKapat(g);setTimeout(krBitir,350);
    if(g.obs)try{g.obs.disconnect();}catch(e){}
    g.gorev.forEach(function(t){try{t.cancel();}catch(e){}});
    if(g.url)URL.revokeObjectURL(g.url);
    if(g.pdf)try{g.pdf.destroy();}catch(e){}
    if(g.gorevPdf)try{g.gorevPdf.destroy();}catch(e){}
    ic.innerHTML='';msg.hidden=true;msg.innerHTML='';
    gor.hidden=true;kilitle(false);tamEkranBirak();yerelTam(false);
    ciz();
  }
  // v329: not defterinden çıkış animasyonlu (kapak kapanır, defter rafına küçülür); öbürleri ve animasyonsuz durumlar doğrudan kapanır
  function gorGeri(){
    var g=G;if(!g||g.kapali)return;
    if(g.nd&&!azHareket()&&document.documentElement.animate&&!gor.hidden&&document.body.classList.contains('s-kutuphane')&&ndKapa(g))return;
    kapat();
  }
  $('kt-gor-geri').addEventListener('click',function(){
    if(!G||ND_ANI)return;
    gorGeri();
    if(window.LEX_GERI)window.LEX_GERI.dus('kt-gor');
  });
  function kaydet(g,hemen){
    if(g.m.tur!=='pdf'||!g.sayfalar.length)return;
    clearTimeout(g.kayitT);
    var yaz=function(){
      g.m.sonSayfa=g.sayfa;
      metaYaz(g.m).catch(function(){});
    };
    if(hemen)yaz();else g.kayitT=setTimeout(yaz,700);
  }
  function zoomDegis(d){
    var g=G;if(!g)return;
    var z=Math.round((g.zoom+d)*100)/100;
    z=Math.max(.5,Math.min(4,z));
    if(z===g.zoom)return;
    g.zoom=z;CZ.sig=false;secTemizle();   // elle yakınlaştırınca kalem modundaki otomatik sığdırma bırakılır
    if(g.m.tur==='pdf')yerlestir(g,g.sayfa);else resimOlcek(g);
  }
  // iki parmakla yakınlaştır/uzaklaştır (tarayıcının sayfa zumu yerine belgeyi büyütür)
  var PN=null;
  function pnMesafe(t){var a=t[0],b=t[1];return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)||1;}
  function pnMerkez(t){var r=kaydir.getBoundingClientRect();return {x:(t[0].clientX+t[1].clientX)/2-r.left,y:(t[0].clientY+t[1].clientY)/2-r.top};}
  kaydir.addEventListener('touchstart',function(e){
    var g=G;if(!g||e.touches.length!==2)return;
    if(CZ.acik&&CZ.ciziyor&&CZ.ciziyor.tip==='pen')return;   // kalem açıkken de iki parmakla zum (kalem yazarken değil)
    if(CZ.acik&&CZ.kalemVar){   // avuç reddi: kalem yakınken / geniş temas varken zum başlamaz
      if(Date.now()-CZ.penT<800)return;
      for(var i=0;i<2;i++){var tc=e.touches[i],ry=Math.max(tc.radiusX||0,tc.radiusY||0);if(ry>22)return;}
    }
    if(CZ.acik)secTemizle();
    var c=pnMerkez(e.touches);
    PN={act:false,d0:pnMesafe(e.touches),c0:c,c:c,f:1,z0:g.zoom,ox:kaydir.scrollLeft+c.x-ic.offsetLeft,oy:kaydir.scrollTop+c.y-ic.offsetTop};
    ic.style.transformOrigin=PN.ox+'px '+PN.oy+'px';ic.style.willChange='transform';
  },{passive:true});
  kaydir.addEventListener('touchmove',function(e){
    if(!PN)return;if(e.touches.length<2)return;
    if(e.cancelable)e.preventDefault();
    var ds=pnMesafe(e.touches),cn=pnMerkez(e.touches);
    if(!PN.act){   // ölü bölge: küçük oynamalar zumu değiştirmez
      if(Math.abs(ds/PN.d0-1)<=.06&&Math.hypot(cn.x-PN.c0.x,cn.y-PN.c0.y)<=12)return;
      PN.act=true;PN.d0=ds;   // eşikte zıplamasın: ölçek 1'den başlar
    }
    var z=Math.max(.5,Math.min(4,PN.z0*ds/PN.d0));
    PN.f=z/PN.z0;PN.c=cn;
    ic.style.transform='translate('+(PN.c.x-PN.c0.x)+'px,'+(PN.c.y-PN.c0.y)+'px) scale('+PN.f+')';
    sayfaEl.textContent=Math.round(z*100)+'%';
  },{passive:false});
  function pnIptal(){   // kalem inince pinch'i geri al, zum değişmez
    if(!PN)return;PN=null;
    ic.style.transform='';ic.style.transformOrigin='';ic.style.willChange='';
    var g=G;if(!g)return;
    if(g.nd){ndSayfaYaz(g);return;}
    sayfaEl.textContent=g.m.tur==='pdf'?'':Math.round(g.zoom*100)+'%';if(g.m.tur==='pdf')sayfaGoster(g);
  }
  function pnBitir(){
    var p=PN,g=G;if(!p)return;PN=null;
    if(CZ.acik)CZ.kay=kaydirParmak();   // kalan parmakla kaydırma zıplamasın
    ic.style.transform='';ic.style.transformOrigin='';ic.style.willChange='';
    if(!g)return;
    var z=Math.round(p.z0*p.f*100)/100;z=Math.max(.5,Math.min(4,z));
    if(Math.abs(z-g.zoom)<.02){if(g.nd){ndSayfaYaz(g);return;}sayfaEl.textContent=g.m.tur==='pdf'?'':Math.round(g.zoom*100)+'%';if(g.m.tur==='pdf')sayfaGoster(g);return;}
    var oran=z/g.zoom;g.zoom=z;CZ.sig=false;secTemizle();
    if(g.m.tur==='pdf')yenidenOlcek(g);else resimOlcek(g);
    kaydir.scrollLeft=Math.max(0,p.ox*oran+ic.offsetLeft-p.c.x);
    kaydir.scrollTop=Math.max(0,p.oy*oran+ic.offsetTop-p.c.y);
    if(g.m.tur==='pdf'){sayfaGoster(g);cizGorunur(g);}
  }
  kaydir.addEventListener('touchend',function(e){if(PN&&e.touches.length<2)pnBitir();},{passive:true});
  kaydir.addEventListener('touchcancel',function(){if(PN)pnBitir();},{passive:true});
  $('kt-gor-eksi').addEventListener('click',function(){zoomDegis(-.25);});
  $('kt-gor-arti').addEventListener('click',function(){zoomDegis(.25);});

  // resim
  function resimAc(g){
    g.url=URL.createObjectURL(g.blob);
    var im=new Image();
    im.alt=g.m.ad;
    im.onload=function(){g.nw=im.naturalWidth;g.nh=im.naturalHeight;resimOlcek(g);};
    im.onerror=function(){mesaj('Resim açılamadı. (HEIC gibi bazı biçimler bu telefonda görüntülenemeyebilir.)',{ad:'Telefonda aç',fn:function(){paylas(g.m,g.blob);}});};
    // fotoğraf tek "sayfa" gibi davranır: çizimler 1. sayfa olarak fotoğrafa bağlı kaydedilir
    var sar=document.createElement('div');sar.className='kt-rs';sar.appendChild(im);
    g.resimS={n:1,w:0,h:0,el:sar,canvas:im,cw:0,ch:0};g.sayfalar=[g.resimS];
    ic.innerHTML='';ic.appendChild(sar);im.src=g.url;g.img=im;
  }
  function resimOlcek(g){
    if(g.nd)return notOlcek(g);
    if(!g.img||!g.nw)return;
    var w=Math.max(120,kaydir.clientWidth-16);duzLw=kaydir.clientWidth;
    var gen=Math.round(w*g.zoom);
    g.img.style.width=gen+'px';
    g.img.style.height='auto';
    sayfaEl.textContent=Math.round(g.zoom*100)+'%';
    var s=g.resimS;
    if(s){s.w=g.nw;s.h=g.nh;s.cw=gen;s.ch=Math.round(gen*g.nh/g.nw);notKatman(g,s);}
  }

  // PDF
  async function pdfAc(g){
    mesaj('PDF hazırlanıyor…');
    var lib;
    try{lib=await pdfjsYukle();}
    catch(e){
      if(g.kapali)return;
      mesaj('PDF görüntüleyici ilk kullanımda internetten bir kez yüklenir. İnternete bağlanıp tekrar dene.',{ad:'Telefonda aç',fn:function(){paylas(g.m,g.blob);}});
      return;
    }
    if(g.kapali)return;
    var data=new Uint8Array(await g.blob.arrayBuffer());
    if(g.kapali)return;
    var gorev=lib.getDocument({data:data,wasmUrl:'./',isEvalSupported:false,enableScripting:false});
    g.gorevPdf=gorev;
    gorev.onPassword=function(cb,neden){
      var p=prompt(neden===2?'Parola yanlış. Tekrar dene:':'Bu PDF şifreli. Parolayı gir:');
      if(p===null){try{gorev.destroy();}catch(e){}return;}
      cb(p);
    };
    var pdf;
    try{pdf=await gorev.promise;}
    catch(e){
      if(g.kapali)return;
      var pw=e&&e.name==='PasswordException';
      mesaj(pw?'Şifreli PDF açılmadı.':'PDF açılamadı. Dosya bozuk olabilir.',{ad:'Telefonda aç',fn:function(){paylas(g.m,g.blob);}});
      return;
    }
    if(g.kapali){try{pdf.destroy();}catch(e){}return;}
    g.pdf=pdf;
    // tüm sayfaların boyutu
    var n=pdf.numPages, i;
    for(i=1;i<=n;i++){
      var pg=await pdf.getPage(i);
      if(g.kapali)return;
      var vp=pg.getViewport({scale:1});
      g.sayfalar.push({n:i,w:vp.width,h:vp.height,page:null,el:null,canvas:null,gorev:null,is:0});
      pg.cleanup();
      if(i===1)mesaj('PDF hazırlanıyor… (1 / '+n+')');
    }
    msg.hidden=true;
    var ilk=Math.max(1,Math.min(n,parseInt(g.m.sonSayfa,10)||1));
    g.sayfa=ilk;
    kaydir.addEventListener('scroll',kaydirma,{passive:true});
    g.obs=new IntersectionObserver(function(es){
      es.forEach(function(e){
        var s=g.sayfalar[parseInt(e.target.getAttribute('data-n'),10)-1];
        if(e.isIntersecting)ciziliyor(g,s);else bosalt(s);
      });
    },{root:kaydir,rootMargin:'100% 0px 100% 0px',threshold:0});
    yerlestir(g,ilk);
  }
  function yerlestir(g,git){
    // tüm yer tutucuları (yeniden) kur
    if(g.obs)g.obs.disconnect();
    g.sayfalar.forEach(function(s){bosalt(s);});
    ic.innerHTML='';
    var gen=Math.max(120,kaydir.clientWidth-16)*g.zoom;
    g.sayfalar.forEach(function(s){
      var el=document.createElement('div');
      el.className='kt-sf';el.setAttribute('data-n',s.n);
      var oran=gen/s.w;
      s.cw=Math.round(gen);s.ch=Math.round(s.h*oran);s.oran=oran;
      el.style.width=s.cw+'px';el.style.height=s.ch+'px';
      s.el=el;ic.appendChild(el);
    });
    kaydir.scrollTop=0;
    var hedef=g.sayfalar[git-1];
    if(hedef)kaydir.scrollTop=Math.max(0,hedef.el.offsetTop-8);
    g.sayfalar.forEach(function(s){g.obs.observe(s.el);});
    sayfaGoster(g);
  }
  function yenidenOlcek(g){
    var gen=Math.max(120,kaydir.clientWidth-16)*g.zoom;
    g.sayfalar.forEach(function(s){
      if(s.gorev){try{s.gorev.cancel();}catch(e){}s.gorev=null;}
      s.is=0;
      var oran=gen/s.w;s.cw=Math.round(gen);s.ch=Math.round(s.h*oran);s.oran=oran;
      if(s.el){s.el.style.width=s.cw+'px';s.el.style.height=s.ch+'px';}
      if(s.canvas){if(s.eskiC){s.eskiC.width=0;s.eskiC.height=0;if(s.eskiC.parentNode)s.eskiC.parentNode.removeChild(s.eskiC);}s.eskiC=s.canvas;s.canvas=null;}
    });
  }
  function cizGorunur(g){g.sayfalar.forEach(function(s){if(s.el&&isGorunur(g,s))ciziliyor(g,s);else if(s.eskiC)bosalt(s);});}
  function sayfaGoster(g){
    sayfaEl.textContent=g.sayfa+' / '+g.sayfalar.length;
  }
  function kaydirma(){
    var g=G;if(!g||g.raf||!g.sayfalar.length)return;
    g.raf=requestAnimationFrame(function(){
      g.raf=0;
      if(G!==g)return;
      var y=kaydir.scrollTop+kaydir.clientHeight*0.35, bulunan=1, l=g.sayfalar, a=0, b=l.length-1;
      while(a<=b){
        var o=(a+b)>>1;
        if(l[o].el.offsetTop<=y){bulunan=l[o].n;a=o+1;}else b=o-1;
      }
      if(kaydir.scrollTop>0&&kaydir.scrollTop+kaydir.clientHeight>=kaydir.scrollHeight-2)bulunan=l[l.length-1].n;
      if(bulunan!==g.sayfa){g.sayfa=bulunan;sayfaGoster(g);kaydet(g,false);}
    });
  }
  var JET=0;
  async function ciziliyor(g,s){
    if(g.kapali||s.canvas||s.is)return;
    var j=s.is=++JET;
    try{
      var page=await g.pdf.getPage(s.n);
      if(g.kapali||s.is!==j||!s.el||!s.el.isConnected||!isGorunur(g,s)){if(s.is===j)s.is=0;try{page.cleanup();}catch(e){}return;}
      var dpr=Math.min(window.devicePixelRatio||1,2);
      var olcek=s.oran*dpr;
      var px=s.w*olcek*s.h*olcek;
      if(px>16e6)olcek*=Math.sqrt(16e6/px);
      var vp=page.getViewport({scale:olcek});
      var c=document.createElement('canvas');
      c.width=Math.max(1,Math.floor(vp.width));c.height=Math.max(1,Math.floor(vp.height));
      var gorev=page.render({canvasContext:c.getContext('2d'),viewport:vp});
      s.gorev=gorev;g.gorev.push(gorev);
      try{await gorev.promise;}finally{g.gorev=g.gorev.filter(function(t){return t!==gorev;});}
      if(g.kapali||s.is!==j){return;}
      s.gorev=null;s.canvas=c;s.el.insertBefore(c,s.el.firstChild);if(s.eskiC){s.eskiC.width=0;s.eskiC.height=0;if(s.eskiC.parentNode)s.eskiC.parentNode.removeChild(s.eskiC);s.eskiC=null;}s.is=0;notKatman(g,s);
      try{page.cleanup();}catch(e){}
    }catch(e){
      if(s.is===j){s.is=0;s.gorev=null;}
    }
  }
  function isGorunur(g,s){
    var r=s.el.getBoundingClientRect(), k=kaydir.getBoundingClientRect(), h=k.height;
    return r.bottom>k.top-h&&r.top<k.bottom+h;
  }
  function bosalt(s){
    if(!s)return;
    s.is=0;
    if(s.gorev){try{s.gorev.cancel();}catch(e){}s.gorev=null;}
    if(s.canvas){s.canvas.width=0;s.canvas.height=0;if(s.canvas.parentNode)s.canvas.parentNode.removeChild(s.canvas);s.canvas=null;}
    if(s.eskiC){s.eskiC.width=0;s.eskiC.height=0;if(s.eskiC.parentNode)s.eskiC.parentNode.removeChild(s.eskiC);s.eskiC=null;}
    if(s.not){s.not.width=0;s.not.height=0;if(s.not.parentNode)s.not.parentNode.removeChild(s.not);s.not=null;}
  }

  // ---------- bölüm seçimi ----------
  var SEK_AD='mf-kut-sek';
  function sekmeOku(){
    var s='',eski=false;try{s=localStorage.getItem(SEK_AD)||'';eski=!!localStorage.getItem('mf-kut-son-ders');}catch(e){}
    if(s==='dosya'||s==='not'||s==='soru')return s;
    return eski?'soru':'dosya';   // yeni kullanıcı en gösterişli raf olan Dosyalarım ile başlar; soru eklemiş eski kullanıcı soru defterinde kalır
  }
  function bolUygula(){
    var kb=document.querySelectorAll('#kt-bolumler .kt-bol');
    for(var i=0;i<kb.length;i++){
      var on=kb[i].getAttribute('data-bol')===sekme;
      kb[i].classList.toggle('on',on);
      kb[i].setAttribute('aria-pressed',on?'true':'false');
    }
    dosyaBol.hidden=sekme!=='dosya';
    soruBol.hidden=sekme!=='soru';
    $('kt-not-bol').hidden=sekme!=='not';
  }
  function bolSec(b){
    if(b===sekme||(b!=='soru'&&b!=='dosya'&&b!=='not'))return;
    if(st.acik)dersKapat(false);
    if(SQ.defter)defterKapat(false);
    sekme=b;
    try{localStorage.setItem(SEK_AD,b);}catch(e){}
    bolUygula();
    bildir('');
    ciz();
  }
  $('kt-bolumler').addEventListener('click',function(e){
    var b=e.target.closest('.kt-bol');if(b)bolSec(b.getAttribute('data-bol'));
  });

  // ---------- soru defteri: liste ----------
  var SQ={durum:'tekrar',ders:'',ara:'',defter:''};
  // v275: soru defteri — her ders bir spiralli defter; "Tüm sorular" defteri hepsini birlikte gösterir
  var TUM_D='\u0001tum',TUM_R=['#27397F','#141F52'];
  var DF_IKON='<path d="M12 8h22a4 4 0 0 1 4 4v28a4 4 0 0 1-4 4H12zM12 8v36M8 14h8M8 22h8M8 30h8M8 38h8M20 18h12M20 25h12M20 32h8"/>';
  function defterAd(d){return d===TUM_D?'Tüm sorular':d;}
  // iki renkli temada defterler kendi ızgara sırasına göre dönüşümlü (Tüm sorular 0. sırada, ana renk); DFS: defter → konum
  var DFS={};
  function defterRenk(d){var t=ikiliTema();if(d===TUM_D)return t?ikiliRenk(t,true):TUM_R;if(t&&DFS[d]!=null)return ikiliRenk(t,DFS[d]%2===0);return renkOf(d);}
  function defterHtml(d,top,tek,ogr,i){
    var r=defterRenk(d),eg=[-2.2,1.4,-.8,2,-1.6,.9][i%6];
    var ik='<svg class="df-lo" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+(d===TUM_D?DF_IKON:(IKON[d]||IKON_GEN))+'</svg>';
    var ad=defterAd(d),alt=(!top?'boş':tek?tek+' tekrar':'hepsi öğrenildi')+(ogr&&tek?' · '+ogr+' ✓':'');
    // v307: kapak katmanları — df-kap (karton/PP) > df-lo (kabartma amblem) + df-etiket (mikro başlık, ad, sayaç) + df-tab (köşe sekmesi); df-spiral tel; Tüm sorular .tum
    return '<div class="df-hucre"><button type="button" class="sq-df'+(top?'':' bos')+(d===TUM_D?' tum':'')+'" data-defter="'+esc(d)+'" style="'+renkVar(r)+';--eg:'+eg+'deg" aria-label="'+esc(ad)+' defteri, '+top+' soru">'+
      '<span class="df-sayfa" aria-hidden="true"></span><span class="df-kap">'+ik+'<span class="df-etiket"><em class="df-mik">'+(d===TUM_D?'ARŞİV':'SORU DEFTERİ')+'</em><b lang="tr">'+esc(ad)+'</b><small>'+alt+'</small></span><i class="df-tab"></i></span>'+
      '<span class="df-spiral" aria-hidden="true"></span></button></div>';
  }
  // defter açma sesi: spiral tel şıkırtısı + kapak/sayfa hışırtısı
  function defterSes(){
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      if(!KAC)KAC=new C();
      var ac=KAC;if(ac.state==='suspended'&&ac.resume)ac.resume();
      var t=ac.currentTime+.015,m=ac.createGain();m.gain.value=.25;m.connect(ac.destination);
      if(!KNOISE){var n=Math.floor(ac.sampleRate*.6),b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0),i;for(i=0;i<n;i++)d[i]=Math.random()*2-1;KNOISE=b;}
      function gur(g,a,tb,tz,pk){g.gain.setValueAtTime(.0001,tb);g.gain.exponentialRampToValueAtTime(pk,tb+a);g.gain.exponentialRampToValueAtTime(.0001,tz);}
      [0,.035,.075].forEach(function(dt,i){var o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.value=[3100,3700,2800][i];
        gur(g,.002,t+dt,t+dt+.05,.07);o.connect(g);g.connect(m);o.start(t+dt);o.stop(t+dt+.06);});
      var s=ac.createBufferSource();s.buffer=KNOISE;var f=ac.createBiquadFilter(),g2=ac.createGain();
      f.type='bandpass';f.Q.value=1.1;f.frequency.setValueAtTime(1800,t+.06);f.frequency.exponentialRampToValueAtTime(5200,t+.34);
      gur(g2,.06,t+.06,t+.38,.26);s.connect(f);f.connect(g2);g2.connect(m);s.start(t+.06,.1);s.stop(t+.4);
    }catch(e){}
  }
  function defterAc(btn,d){
    if(KMESGUL||ND_ANI||SQ.defter)return;
    function git(){SQ.defter=d;SQ.ders=d===TUM_D?'':d;SQ.ara='';$('sq-ara').value='';
      if(window.LEX_GERI)window.LEX_GERI.ekle('sq-defter',function(){defterKapat(true);});
      ciSoru();try{window.scrollTo(0,0);}catch(e){}}
    // v329: defter ekran ortasına büyür, kapak spiral telin çevresinde yukarı kalkar, sonra soru görünümüne çapraz geçiş
    kaAcSade(btn,'df',git,{sesAz:defterSes,sesAc:defterSes});
  }
  function defterKapat(geriden){
    if(!SQ.defter)return;
    SQ.defter='';SQ.ders='';SQ.ara='';$('sq-ara').value='';
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('sq-defter');
    ciSoru();
  }
  var sqUrls=[], sqGen=0;
  function sqUrlTemizle(){sqUrls.forEach(function(u){URL.revokeObjectURL(u);});sqUrls=[];}
  function soruBul(id){for(var i=0;i<st.meta.length;i++)if(st.meta[i].id===id&&st.meta[i].tip==='soru')return st.meta[i];return null;}
  function durumu(m){return m.durum==='ogrendim'?'ogrendim':'tekrar';}
  function sorularFiltre(){
    var q=tr(SQ.ara).trim();
    return sorular().filter(function(m){
      if(SQ.ders&&m.ders!==SQ.ders)return false;
      if(q&&tr(m.konu).indexOf(q)<0&&tr(m.not).indexOf(q)<0&&tr(m.kaynak).indexOf(q)<0)return false;
      return true;
    });
  }
  function ciSoru(){
    var hata=st.hata||!window.indexedDB;
    var tumu=hata?[]:sorular();
    var ust=$('sq-ust'), oz=$('sq-ozet-satir'), arac=$('sq-arac'), izg=$('sq-izgara'), bos=$('sq-bos');
    sqUrlTemizle();
    var gen=++sqGen;
    if(hata){
      ust.hidden=oz.hidden=arac.hidden=true;izg.innerHTML='';
      bos.hidden=false;bos.innerHTML='<div class="kt-bs"><svg class="ic" aria-hidden="true"><use href="#i-uyari"/></svg></div><p>Bu tarayıcı soru saklamayı desteklemiyor.</p>';
      return;
    }
    var dfr=$('sq-defterler'),dust=$('sq-dust'),bol=$('kt-soru-bol');
    dfr.hidden=true;dust.hidden=true;bol.classList.remove('df-acik');$('sq-ders-cip').hidden=true;
    // v284: defterler, kitaplar gibi soru olmasa da görünür (öğrencinin sınıfının dersleri); boş defterler soluk
    bos.hidden=true;bos.innerHTML='';
    ust.hidden=arac.hidden=false;oz.hidden=!tumu.length;
    var ogr=tumu.filter(function(m){return durumu(m)==='ogrendim';}).length;
    oz.innerHTML='Tekrar edilecek: <b>'+(tumu.length-ogr)+'</b> · Öğrendim: <b>'+ogr+'</b>';
    var sy={};
    tumu.forEach(function(m){sy[m.ders]=(sy[m.ders]||0)+1;});
    if(SQ.defter===TUM_D&&!tumu.length){if(window.LEX_GERI)window.LEX_GERI.dus('sq-defter');SQ.defter='';SQ.ders='';}
    if(SQ.ders&&!sy[SQ.ders])SQ.ders='';
    if(!SQ.defter){
      // kapalı: defter yığını (masada hafif eğik duran spiralli defterler)
      arac.hidden=true;izg.innerHTML='';dfr.hidden=false;
      var sd=sinifDersler(),sira=[];
      (sd||[]).concat(dersler(),Object.keys(sy)).forEach(function(d){if(d!==DIG&&sira.indexOf(d)<0)sira.push(d);});
      var dolu=sira.filter(function(d){return sy[d];}),bosD=sira.filter(function(d){return !sy[d]&&(!sd||sd.indexOf(d)>=0);});
      if(sy[DIG])dolu.push(DIG);
      var dl=(tumu.length?[TUM_D]:[]).concat(dolu,bosD);
      DFS={};dl.forEach(function(d,i){DFS[d]=i;});
      dfr.innerHTML=dl.map(function(d,i){
        var l=d===TUM_D?tumu:tumu.filter(function(m){return m.ders===d;}),o=l.filter(function(m){return durumu(m)==='ogrendim';}).length;
        return defterHtml(d,l.length,l.length-o,o,i);}).join('');
      if(!tumu.length){bos.hidden=false;bos.innerHTML='<p class="pm-kucuk sq-df-not">Çözemediğin ya da yanlış yaptığın soruların fotoğrafını çek; dersinin defterine girer. Sonra defterden tekrar et, öğrendiklerini işaretle. Hepsi yalnız bu cihazda saklanır.</p>';}
      return;
    }
    // açık defter: üst şerit + çizgili sayfa
    bol.classList.add('df-acik');dust.hidden=false;
    var dr=defterRenk(SQ.defter),dn=SQ.defter===TUM_D?tumu.length:(sy[SQ.defter]||0);
    dust.style.setProperty('--c1',dr[0]);dust.style.setProperty('--c2',dr[1]);
    $('sq-dbas').textContent=defterAd(SQ.defter);$('sq-dsay').textContent=dn?dn+' soru':'Boş defter';
    if(!dn){arac.hidden=true;izg.innerHTML='<p class="sq-df-bos">Bu deftere henüz soru eklemedin. Yukarıdan <b>Fotoğraf çek</b> ya da <b>Galeriden</b> ile ilk sorunu ekle.</p>';return;}
    var dc='<button type="button" class="sq-cip'+(SQ.ders?'':' on')+'" data-ders="">Tümü<i>'+tumu.length+'</i></button>';
    dersler().concat(Object.keys(sy).filter(function(d){return DERSLER.indexOf(d)<0;})).forEach(function(d){
      if(!sy[d])return;
      dc+='<button type="button" class="sq-cip'+(SQ.ders===d?' on':'')+'" data-ders="'+esc(d)+'">'+esc(d)+'<i>'+sy[d]+'</i></button>';
    });
    $('sq-ders-cip').innerHTML=dc;
    var DUR=[['tekrar','Tekrar edilecek'],['ogrendim','Öğrendim'],['hepsi','Tümü']];
    $('sq-durum-cip').innerHTML=DUR.map(function(d){return '<button type="button" class="sq-cip'+(SQ.durum===d[0]?' on':'')+'" data-dur="'+d[0]+'">'+d[1]+'</button>';}).join('');
    var filtreli=sorularFiltre();
    var tekrarSayi=filtreli.filter(function(m){return durumu(m)==='tekrar';}).length;
    var tb=$('sq-tekrar-et');
    tb.hidden=!tekrarSayi;tb.textContent='▶ Tekrar et ('+tekrarSayi+')';
    var liste=filtreli.filter(function(m){return SQ.durum==='hepsi'||durumu(m)===SQ.durum;});
    liste.sort(function(a,b){return b.eklendi-a.eklendi;});
    if(!liste.length){izg.innerHTML='<p class="pm-kucuk kt-yok">Eşleşen soru yok.</p>';return;}
    izg.innerHTML=liste.map(function(m){
      var ogr=durumu(m)==='ogrendim';
      return '<button type="button" class="sq-kart" data-id="'+esc(m.id)+'">'+
        '<span class="sq-resim"><img alt="" data-kucuk="'+esc(m.id)+'">'+(ogr?'<span class="sq-tik" aria-label="Öğrendim">✓</span>':'')+'</span>'+
        '<span class="sq-kb"><span class="sq-rozet">'+esc(m.ders)+'</span><span class="sq-konu">'+esc(m.konu||'Konu yok')+'</span>'+
        '<span class="sq-altk">'+(m.tekrar?m.tekrar+' kez tekrar':'Henüz tekrar yok')+' · '+gunAy(m.eklendi)+'</span></span></button>';
    }).join('');
    izg.querySelectorAll('img[data-kucuk]').forEach(function(im){
      var m=soruBul(im.getAttribute('data-kucuk'));
      if(!m)return;
      blobOku(m.kucuk||m.foto).then(function(b){
        if(!b)return;
        var u=URL.createObjectURL(b);
        if(gen!==sqGen){URL.revokeObjectURL(u);return;}
        sqUrls.push(u);im.src=u;
      }).catch(function(){});
    });
  }
  soruBol.addEventListener('click',function(e){
    var t=e.target;
    var ac=t.closest('[data-ac]');
    if(ac){
      var inp=$(ac.getAttribute('data-ac')==='cek'?'sq-kamera':'sq-galeri');
      inp.value='';inp.click();return;
    }
    var df=t.closest('.sq-df');
    if(df){defterAc(df,df.getAttribute('data-defter'));return;}
    if(t.closest('#sq-dgeri')){defterKapat(false);return;}
    var cip=t.closest('.sq-cip');
    if(cip){
      if(cip.hasAttribute('data-dur'))SQ.durum=cip.getAttribute('data-dur');
      else SQ.ders=cip.getAttribute('data-ders')||'';
      ciSoru();return;
    }
    if(t.closest('#sq-tekrar-et')){sqTekrarBaslat();return;}
    var sk=t.closest('.sq-kart');
    if(sk)sqGorAc(sk.getAttribute('data-id'));
  });
  var sqAraT=0;
  $('sq-ara').addEventListener('input',function(e){
    clearTimeout(sqAraT);var v=e.target.value;
    sqAraT=setTimeout(function(){SQ.ara=v;ciSoru();},120);
  });

  // ---------- soru defteri: fotoğraf küçültme ve ekleme ----------
  async function kucult(file, max, kalite){
    let img;
    try{ img = await createImageBitmap(file, {imageOrientation:'from-image'}); }
    catch(e){ img = await new Promise((ok,no)=>{const u=URL.createObjectURL(file);const i=new Image();i.onload=()=>{URL.revokeObjectURL(u);ok(i);};i.onerror=no;i.src=u;}); }
    const w=img.width,h=img.height,o=Math.min(1,max/Math.max(w,h));
    const c=document.createElement('canvas');c.width=Math.round(w*o);c.height=Math.round(h*o);
    c.getContext('2d').drawImage(img,0,0,c.width,c.height);
    return await new Promise(ok=>c.toBlob(ok,'image/jpeg',kalite));
  }
  async function kucultGuvenli(file,max,kalite){var b=await kucult(file,max,kalite);if(!b)throw new Error('kucult');return b;}
  var sqHazir=false;
  async function yeniFoto(f){
    if(sqHazir)return;
    sqHazir=true;
    bildir('Fotoğraf hazırlanıyor…',true);
    try{
      var foto=await kucultGuvenli(f,1600,0.82), kucuk=await kucultGuvenli(f,360,0.7);
      bildir('');
      sqShAc({kip:'ekle',m:null,foto:foto,kucuk:kucuk,cozum:null});
    }catch(e){bildir('Fotoğraf okunamadı. Başka bir fotoğraf dene.',true);}
    finally{sqHazir=false;}
  }
  ['sq-kamera','sq-galeri'].forEach(function(id){
    $(id).addEventListener('change',function(){
      var f=this.files&&this.files[0];this.value='';
      if(f)yeniFoto(f);
    });
  });

  // ---------- soru defteri: ekleme / düzenleme penceresi ----------
  var SS=null, ssEl=$('kt-soru-sheet'), ssUrl=null, sqKaydediyor=false;
  function sqDersDoldur(secili){
    var l=dersler();
    if(secili&&l.indexOf(secili)<0)l.splice(l.length-1,0,secili);
    $('sq-sh-ders').innerHTML=l.map(function(d){return '<option value="'+esc(d)+'">'+esc(d)+'</option>';}).join('');
    $('sq-sh-ders').value=secili||l[0];
  }
  function konuListesi(){
    var d=$('sq-sh-ders').value, gorulen={}, h='';
    sorular().forEach(function(m){
      if(m.ders!==d||!m.konu||m.konu==='Konu yok'||gorulen[m.konu])return;
      gorulen[m.konu]=1;h+='<option value="'+esc(m.konu)+'"></option>';
    });
    $('sq-konu-liste').innerHTML=h;
  }
  function cozumEtiket(){
    var b=$('sq-sh-cozum');
    if(SS&&SS.cozum)b.textContent='✓ Çözüm eklendi (değiştirmek için dokun)';
    else if(SS&&SS.m&&SS.m.cozum)b.textContent='✓ Çözüm var (değiştirmek için dokun)';
    else b.textContent='＋ Çözüm fotoğrafı ekle (isteğe bağlı)';
  }
  function onizleYaz(o){
    if(ssUrl){URL.revokeObjectURL(ssUrl);ssUrl=null;}
    var im=$('sq-onizle-img');im.removeAttribute('src');
    var kaynak=o.kucuk?Promise.resolve(o.kucuk):blobOku(o.m.kucuk||o.m.foto);
    kaynak.then(function(b){
      if(!b||SS!==o)return;
      ssUrl=URL.createObjectURL(b);im.src=ssUrl;
    }).catch(function(){});
  }
  function sqShAc(o){
    SS=o;
    $('sq-sh-baslik').textContent=o.kip==='duzenle'?'Soruyu düzenle':'Soru ekle';
    var u=$('sq-sh-uyari');u.hidden=true;u.textContent='';
    var m=o.m;
    $('sq-sh-konu').value=m&&m.konu&&m.konu!=='Konu yok'?m.konu:'';
    $('sq-sh-not').value=m?(m.not||''):'';
    $('sq-sh-kaynak').value=m?(m.kaynak||''):'';
    sqDersDoldur(m?m.ders:(SQ.defter&&SQ.defter!==TUM_D?SQ.defter:onerilenDers()));
    konuListesi();
    cozumEtiket();
    onizleYaz(o);
    ssEl.hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-soru-sheet',function(){sqShKapat(true);});
  }
  function sqShKapat(geriden){
    if(ssEl.hidden)return;
    ssEl.hidden=true;SS=null;
    if(ssUrl){URL.revokeObjectURL(ssUrl);ssUrl=null;}
    $('sq-onizle-img').removeAttribute('src');
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-soru-sheet');
  }
  async function sqShKaydet(){
    var o=SS;
    if(sqKaydediyor||!o)return;
    sqKaydediyor=true;$('sq-sh-kaydet').disabled=true;
    var ders=$('sq-sh-ders').value||'Diğer';
    var konu=($('sq-sh-konu').value||'').trim().slice(0,60)||'Konu yok';
    var not=($('sq-sh-not').value||'').trim().slice(0,200);
    var kaynak=($('sq-sh-kaynak').value||'').trim().slice(0,80);
    try{
      var ilk=!st.meta.length;
      if(o.kip==='duzenle'){
        var m=o.m, veriler=[], eskiC=m.cozum?await blobOku(m.cozum):null;
        m.ders=ders;m.konu=konu;m.not=not;m.kaynak=kaynak;
        if(o.cozum){
          if(!m.cozum)m.cozum='c'+yeniId();
          veriler.push({id:m.cozum,blob:o.cozum});
          m.boyut=(m.boyut||0)-(eskiC?eskiC.size:0)+o.cozum.size;
        }
        await islem(['meta','veri'],'readwrite',function(t){
          veriler.forEach(function(v){t.objectStore('veri').put(v);});
          t.objectStore('meta').put(m);
        });
        sqShKapat(false);
        bildir('Kaydedildi.');
        await yenile();
        if(SG&&SG.id===m.id){var g=soruBul(m.id);if(g)sqGoster(g);}
      }else{
        var fid='f'+yeniId(), kid='u'+yeniId(), cid=o.cozum?'c'+yeniId():null;
        var yeni={id:yeniId(),tip:'soru',ders:ders,konu:konu,not:not,kaynak:kaynak,durum:'tekrar',eklendi:Date.now(),tekrar:0,sonTekrar:null,foto:fid,kucuk:kid,cozum:cid,boyut:o.foto.size+o.kucuk.size+(o.cozum?o.cozum.size:0)};
        await islem(['meta','veri'],'readwrite',function(t){
          t.objectStore('veri').put({id:fid,blob:o.foto});
          t.objectStore('veri').put({id:kid,blob:o.kucuk});
          if(cid)t.objectStore('veri').put({id:cid,blob:o.cozum});
          t.objectStore('meta').put(yeni);
        });
        try{localStorage.setItem('mf-kut-son-ders',ders);}catch(e){}
        if(ilk&&navigator.storage&&navigator.storage.persist){try{navigator.storage.persist();}catch(e){}}
        sqShKapat(false);
        bildir('Soru kaydedildi.');
        await yenile();
      }
    }catch(e){bildir(hataMesaji(e),true);}
    finally{sqKaydediyor=false;$('sq-sh-kaydet').disabled=false;}
  }
  ssEl.addEventListener('click',function(e){
    if(e.target.getAttribute&&e.target.getAttribute('data-kapat'))sqShKapat(false);
  });
  $('sq-sh-iptal').addEventListener('click',function(){sqShKapat(false);});
  $('sq-sh-kaydet').addEventListener('click',sqShKaydet);
  $('sq-sh-ders').addEventListener('change',konuListesi);
  $('sq-sh-cozum').addEventListener('click',function(){var i=$('sq-cozum-in');i.value='';i.click();});
  $('sq-cozum-in').addEventListener('change',async function(){
    var f=this.files&&this.files[0];this.value='';
    if(!f||!SS)return;
    var o=SS;
    try{
      var b=await kucultGuvenli(f,1600,0.82);
      if(SS!==o)return;
      o.cozum=b;cozumEtiket();
    }catch(e){
      var u=$('sq-sh-uyari');u.textContent='Çözüm fotoğrafı okunamadı. Başka bir fotoğraf dene.';u.hidden=false;
    }
  });

  // ---------- soru defteri: tam ekran görünüm ve tekrar modu ----------
  var sqGor=$('kt-soru-gor'), sqGovde=$('sq-govde'), sqAlt=$('sq-alt'), sqOzet=$('sq-ozet'),
      sqFotoKap=$('sq-foto-kap'), sqFoto=$('sq-foto'), sqBilgi=$('sq-bilgi'), sqCozumBtn=$('sq-cozum-goster'),
      sqCozumKap=$('sq-cozum-kap'), sqCozumImg=$('sq-cozum-img'), sqIslemBtn=$('sq-islem'), sqTekrarSor=$('sq-tekrar-sor');
  var SG=null;
  function sqGorAcilis(){
    sqGor.hidden=false;
    document.body.style.overflow='hidden';
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-soru-gor',function(){sqGorKapat(true);});
  }
  function sqGorKapat(geriden){
    var s=SG;if(!s)return;
    SG=null;
    if(s.fotoUrl)URL.revokeObjectURL(s.fotoUrl);
    if(s.cozumUrl)URL.revokeObjectURL(s.cozumUrl);
    sqFoto.removeAttribute('src');sqCozumImg.removeAttribute('src');
    sqGor.hidden=true;
    document.body.style.overflow=s.ovf;
    sqGovde.hidden=false;sqAlt.hidden=false;sqOzet.hidden=true;
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-soru-gor');
    ciz();
  }
  function zoomUygula(){
    var s=SG;if(!s)return;
    var w=Math.max(120,sqFotoKap.clientWidth||0);
    sqFoto.style.width=s.zoom<=1?'100%':Math.round(w*s.zoom)+'px';
    $('sq-yuzde').textContent=Math.round(s.zoom*100)+'%';
    $('sq-eksi').disabled=s.zoom<=1;$('sq-arti').disabled=s.zoom>=3;
  }
  function altGuncelle(m){
    var ogr=durumu(m)==='ogrendim';
    sqIslemBtn.innerHTML=ogr?'<svg class="ic" aria-hidden="true"><use href="#i-tekrar"/></svg>Tekrar listesine al':'<svg class="ic" aria-hidden="true"><use href="#i-tamam"/></svg>Öğrendim';
    sqIslemBtn.setAttribute('data-islem',ogr?'geri':'ogren');
    sqIslemBtn.className='sq-alt-b'+(ogr?'':' sq-yesil');
  }
  function sqGoster(m){
    var s=SG;if(!s)return;
    var g=++s.gen;
    s.zoom=1;s.cozumAcik=false;
    if(s.fotoUrl){URL.revokeObjectURL(s.fotoUrl);s.fotoUrl=null;}
    if(s.cozumUrl){URL.revokeObjectURL(s.cozumUrl);s.cozumUrl=null;}
    sqFoto.removeAttribute('src');sqCozumImg.removeAttribute('src');
    sqCozumKap.hidden=true;
    sqGovde.hidden=false;sqAlt.hidden=false;sqOzet.hidden=true;
    $('sq-gor-ad').textContent=m.ders+' · '+(m.konu||'Konu yok');
    $('sq-gor-sayac').textContent=s.tekrar?(s.sira+1)+' / '+s.kuyruk.length:'';
    var h='';
    if(m.not)h+='<p>'+esc(m.not)+'</p>';
    if(m.kaynak)h+='<p class="sq-kaynak"><svg class="ic" aria-hidden="true"><use href="#i-kitap"/></svg>'+esc(m.kaynak)+'</p>';
    sqBilgi.innerHTML=h;sqBilgi.hidden=!h;
    sqCozumBtn.hidden=!m.cozum;sqCozumBtn.innerHTML='<svg class="ic" aria-hidden="true"><use href="#i-ampul"/></svg>Çözümü göster';
    altGuncelle(m);
    zoomUygula();
    sqFotoKap.scrollLeft=0;sqFotoKap.scrollTop=0;
    blobOku(m.foto).then(function(b){
      if(!b||SG!==s||s.gen!==g)return;
      s.fotoUrl=URL.createObjectURL(b);sqFoto.src=s.fotoUrl;
    }).catch(function(){});
  }
  function sqGorAc(id){
    if(SG)return;
    var m=soruBul(id);if(!m)return;
    SG={id:id,tekrar:false,kuyruk:[id],sira:0,islenen:0,ogrenilen:0,gen:0,zoom:1,cozumAcik:false,fotoUrl:null,cozumUrl:null,isleniyor:false,ovf:document.body.style.overflow};
    sqGorAcilis();
    sqGoster(m);
  }
  function sqTekrarBaslat(){
    if(SG)return;
    var kuy=sorularFiltre().filter(function(m){return durumu(m)==='tekrar';});
    if(!kuy.length)return;
    kuy.sort(function(a,b){
      var x=a.sonTekrar,y=b.sonTekrar;
      if(x==null&&y==null)return 0;
      if(x==null)return -1;
      if(y==null)return 1;
      return x-y;
    });
    SG={id:kuy[0].id,tekrar:true,kuyruk:kuy.map(function(m){return m.id;}),sira:0,islenen:0,ogrenilen:0,gen:0,zoom:1,cozumAcik:false,fotoUrl:null,cozumUrl:null,isleniyor:false,ovf:document.body.style.overflow};
    sqGorAcilis();
    sqGoster(kuy[0]);
  }
  function sqOzetGoster(){
    var s=SG;if(!s)return;
    sqGovde.hidden=true;sqAlt.hidden=true;sqOzet.hidden=false;
    $('sq-gor-sayac').textContent='';
    $('sq-ozet-metin').textContent=s.islenen+' soru tekrar ettin, '+s.ogrenilen+"'ünü öğrendin!";
  }
  function sqSonraki(){
    var s=SG;if(!s)return;
    s.sira++;
    while(s.sira<s.kuyruk.length){
      var m=soruBul(s.kuyruk[s.sira]);
      if(m){sqGoster(m);return;}
      s.sira++;
    }
    sqOzetGoster();
  }
  async function sqIsle(t){
    var s=SG;if(!s||s.isleniyor)return;
    var m=soruBul(s.id);
    if(!m){sqGorKapat(false);return;}
    s.isleniyor=true;
    try{
      if(t==='sor'||t==='ogren'){m.tekrar=(m.tekrar||0)+1;m.sonTekrar=Date.now();}
      if(t==='ogren'){m.durum='ogrendim';s.ogrenilen++;}
      if(t==='geri')m.durum='tekrar';
      await metaYaz(m);
      if(s.tekrar){s.islenen++;s.isleniyor=false;sqSonraki();}
      else sqGorKapat(false);
    }catch(e){bildir(hataMesaji(e),true);}
    finally{s.isleniyor=false;}
  }
  sqTekrarSor.addEventListener('click',function(){sqIsle('sor');});
  sqIslemBtn.addEventListener('click',function(){sqIsle(sqIslemBtn.getAttribute('data-islem'));});
  $('sq-gor-geri').addEventListener('click',function(){sqGorKapat(false);});
  $('sq-ozet-kapat').addEventListener('click',function(){sqGorKapat(false);});
  $('sq-arti').addEventListener('click',function(){if(!SG)return;SG.zoom=Math.min(3,Math.round((SG.zoom+.25)*100)/100);zoomUygula();});
  $('sq-eksi').addEventListener('click',function(){if(!SG)return;SG.zoom=Math.max(1,Math.round((SG.zoom-.25)*100)/100);zoomUygula();});
  sqCozumBtn.addEventListener('click',async function(){
    var s=SG;if(!s)return;
    if(s.cozumAcik){s.cozumAcik=false;sqCozumKap.hidden=true;sqCozumBtn.innerHTML='<svg class="ic" aria-hidden="true"><use href="#i-ampul"/></svg>Çözümü göster';return;}
    var m=soruBul(s.id);if(!m||!m.cozum)return;
    var b=await blobOku(m.cozum);
    if(SG!==s)return;
    if(!b){bildir('Çözüm fotoğrafı bulunamadı.',true);return;}
    if(s.cozumUrl)URL.revokeObjectURL(s.cozumUrl);
    s.cozumUrl=URL.createObjectURL(b);sqCozumImg.src=s.cozumUrl;
    s.cozumAcik=true;sqCozumKap.hidden=false;sqCozumBtn.innerHTML='<svg class="ic" aria-hidden="true"><use href="#i-goz-yok"/></svg>Çözümü gizle';
  });

  // soru menüsü: düzenle, paylaş, sil
  var sqMnEl=$('sq-menu'), sqMnId=null;
  function sqMenuAc(){
    var s=SG;if(!s)return;
    var m=soruBul(s.id);if(!m)return;
    sqMnId=m.id;
    $('sq-mn-ad').textContent=m.ders+' · '+(m.konu||'Konu yok');
    sqMnEl.hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('sq-menu',function(){sqMenuKapat(true);});
  }
  function sqMenuKapat(geriden){
    if(sqMnEl.hidden)return;
    sqMnEl.hidden=true;
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('sq-menu');
  }
  $('sq-gor-menu').addEventListener('click',function(){sqMenuAc();});
  sqMnEl.addEventListener('click',function(e){
    if(e.target.getAttribute&&e.target.getAttribute('data-kapat')){sqMenuKapat(false);return;}
    var b=e.target.closest('.sq-mn-b');if(!b)return;
    var i=b.getAttribute('data-i'), id=sqMnId;
    sqMenuKapat(false);
    setTimeout(function(){
      if(i==='duzenle')sqDuzenle(id);
      else if(i==='paylas')sqPaylas(id);
      else if(i==='sil')sqSil(id);
    },window.LEX_GERI?60:0);
  });
  function sqDuzenle(id){var m=soruBul(id);if(m)sqShAc({kip:'duzenle',m:m,cozum:null});}
  async function sqPaylas(id){
    var m=soruBul(id);if(!m)return;
    try{
      var b=await blobOku(m.foto);
      if(!b){bildir('Fotoğraf bulunamadı.',true);return;}
      var ad=String(m.konu||'soru').replace(/[\\\/:*?"<>|\u0000-\u001f]+/g,'_').slice(0,60)||'soru';
      var f=new File([b],'soru-'+ad+'.jpg',{type:'image/jpeg'});
      if(navigator.canShare&&navigator.share&&navigator.canShare({files:[f]})){
        try{await navigator.share({files:[f],title:m.konu||'Soru'});return;}
        catch(e){if(e&&e.name==='AbortError')return;}
      }
      var u=URL.createObjectURL(f),a=document.createElement('a');
      a.href=u;a.download=f.name;document.body.appendChild(a);a.click();a.remove();
      setTimeout(function(){URL.revokeObjectURL(u);},30000);
    }catch(e){bildir('Paylaşılamadı.',true);}
  }
  async function sqSil(id){
    var m=soruBul(id);if(!m)return;
    if(!confirm('Bu soru silinsin mi?'))return;
    var ids=[m.foto,m.kucuk,m.cozum].filter(Boolean);
    try{
      await islem(['meta','veri'],'readwrite',function(t){
        ids.forEach(function(x){t.objectStore('veri').delete(x);});
        t.objectStore('meta').delete(m.id);
      });
      if(SG&&SG.id===id)sqGorKapat(false);
      bildir('Silindi.');
      await yenile();
    }catch(e){bildir(hataMesaji(e),true);}
  }

  // ---------- sayaç açılmadan çalışma: gizli kronometre ----------
  var KR={aktif:0,son:0,dosya:null,ders:'',t:0},KR_K='lex-pdf-sure',ESIK=180000,BOS=600000;
  function sayacCalisiyor(){try{var d=JSON.parse(localStorage.getItem('pm-durum')||'null');return !!(d&&d.calisiyor);}catch(e){return false;}}
  function krKaydet(){try{if(KR.dosya&&KR.aktif>=ESIK)localStorage.setItem(KR_K,JSON.stringify({aktif:KR.aktif,ad:KR.ad,ders:KR.ders,t:Date.now()}));}catch(e){}}
  function krBasla(m){KR={aktif:0,son:Date.now(),dosya:m.id,ad:m.ad,ders:m.ders||'',t:Date.now()};}
  function etkin(){if(KR.dosya)KR.son=Date.now();}
  ['pointerdown','wheel','keydown','scroll'].forEach(function(o){gor.addEventListener(o,etkin,{passive:true,capture:true});});
  setInterval(function(){
    if(!KR.dosya||!G||gor.hidden)return;
    var simdi=Date.now(),adim=Math.min(simdi-KR.t,10000);KR.t=simdi;
    if(document.visibilityState!=='visible'||simdi-KR.son>BOS||sayacCalisiyor())return;
    KR.aktif+=adim;if(KR.aktif>=ESIK)krKaydet();
  },5000);
  document.addEventListener('visibilitychange',function(){if(KR.dosya){KR.t=Date.now();if(document.visibilityState!=='visible')krKaydet();}});
  function krBitir(){
    var k=KR;KR={aktif:0,dosya:null};
    try{localStorage.removeItem(KR_K);}catch(e){}
    if(k.aktif>=ESIK)sureSor({aktif:k.aktif,ad:k.ad,ders:k.ders});
  }
  var SURE=null;
  function sureSor(k){
    var dk=Math.max(1,Math.round(k.aktif/60000));SURE={dk:dk,sec:''};
    $('kt-sure-dk').textContent=dk+' dk';
    $('kt-sure-ac').textContent='“'+(k.ad||'Dosya')+'” açıkken sayaç kapalıydı. Bu süreyi çalışmana ekledik; dersini seç ya da genel çalışma olarak kaydet.';
    var DG=(typeof DIGER!=='undefined')?DIGER:'Diğer',L=dersler().filter(function(x){return x!==DG;});
    if(k.ders&&k.ders!==DG&&L.indexOf(k.ders)<0)L.unshift(k.ders);
    if(k.ders&&L.indexOf(k.ders)>0){L.splice(L.indexOf(k.ders),1);L.unshift(k.ders);}
    $('kt-sure-d').innerHTML=L.map(function(d){return '<button type="button" class="kt-eb" role="radio" aria-checked="false" data-d="'+esc(d)+'">'+esc(d)+(d===k.ders?'<small>bu dosyanın dersi</small>':'')+'</button>';}).join('');
    var ilk=k.ders&&$('kt-sure-d').querySelector('[data-d]');if(ilk&&ilk.getAttribute('data-d')===k.ders){ilk.classList.add('on');ilk.setAttribute('aria-checked','true');SURE.sec=k.ders;}
    $('kt-sure').hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-sure',function(){sureKapat('Genel çalışma',true);});
  }
  function sureKapat(ders,geriden){
    if(!SURE)return;var s=SURE;SURE=null;
    $('kt-sure').hidden=true;
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-sure');
    try{if(window.MF_KAYIT_EKLE)window.MF_KAYIT_EKLE(s.dk,ders,Date.now(),false);}catch(e){}
    bildir(s.dk+' dk “'+ders+'” olarak çalışmana eklendi.');
  }
  $('kt-sure-d').addEventListener('click',function(e){var b=e.target.closest('[data-d]');if(!b||!SURE)return;SURE.sec=b.getAttribute('data-d');[].forEach.call(this.querySelectorAll('[data-d]'),function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-checked',on?'true':'false');});});
  $('kt-sure-kaydet').addEventListener('click',function(){if(!SURE)return;sureKapat(SURE.sec||'Genel çalışma');});
  $('kt-sure-genel').addEventListener('click',function(){sureKapat('Genel çalışma');});
  $('kt-sure').addEventListener('click',function(e){if(e.target.getAttribute('data-kapat'))sureKapat('Genel çalışma');});
  // uygulama PDF açıkken kapandıysa: sonraki açılışta sor
  setTimeout(function(){try{var k=JSON.parse(localStorage.getItem(KR_K)||'null');if(k&&k.aktif>=ESIK&&Date.now()-k.t<12*3600000){localStorage.removeItem(KR_K);sureSor(k);}else if(k)localStorage.removeItem(KR_K);}catch(e){}},2500);
  // ---------- PDF / fotoğraf üzerine not (kalem, fosforlu, altını çiz, boya, şekil, damga, silgi) ----------
  // Kayıt biçimi (geriye uyumlu): {t:'k|f|c|b|d', r:renk, w:kalınlık(sayfa genişliği oranı), p:[x,y,...] (0-1 oranlı)}
  // İsteğe bağlı alanlar: q (kalem baskı çarpanları, nokta başına), d (damga adı; t='d')
  var DMG={"d": {"unlem": "M 9.5 5.5 A 2.5 2.5 0 0 1 14.5 5.5 L 14.5 12 A 2.5 2.5 0 0 1 9.5 12 Z M 12 16.2 A 2.3 2.3 0 0 1 12 20.8 A 2.3 2.3 0 0 1 12 16.2 Z", "simsek": "M 16 2 L 13 9.5 L 19 9.5 L 9.5 22 L 11 13.5 L 5 13.5 L 14 2 Z", "yildiz": "M 12 2 L 14.76 8.8 L 22.08 9.32 L 16.47 14.05 L 18.23 21.18 L 12 17.3 L 5.77 21.18 L 7.53 14.05 L 1.92 9.32 L 9.24 8.8 Z", "soru": "M 6.74 10.42 A 5.6 5.6 0 1 1 13.6 13.87 L 13.6 15.2 L 10.4 15.2 L 10.4 10.29 A 2.4 2.4 0 0 0 13.6 10.29 A 2.4 2.4 0 1 0 9.74 9.32 Z M 12 17.2 A 2 2 0 0 1 12 21.2 A 2 2 0 0 1 12 17.2 Z", "onay": "M 5.14 11.26 L 9.53 15.64 L 18.79 5.33 L 21.61 7.87 L 9.67 21.16 L 2.46 13.94 Z"}, "ad": {"unlem": "Ünlem", "simsek": "Şimşek", "yildiz": "Yıldız", "soru": "Soru", "onay": "Onay"}};
  var CZ={acik:false,arac:'k',renk:{k:'#1A237E',f:'#FFE600',c:'#C62828',b:'#FFE600',d:'#C62828',g:'#1A237E'},damga:'unlem',kalemVar:false,ciziyor:null,parmak:{},geri:[],yazT:0,cv:null,penT:0};
  var RENK={k:['#111111','#1A237E','#C62828','#2E7D32','#FF8A1F'],f:['#FFE600','#3DFF6E','#FF4FA8','#2EC5FF','#FF9A2E','#B388FF'],c:['#C62828','#FF8A1F','#1A5FD0','#2F8A5F','#111111','#1A237E'],b:['#FFE600','#FF9A2E','#C62828','#E0508F','#B388FF','#2E7BE0','#2EC5FF','#2F8A5F','#8A8F9C','#111111'],g:['#111111','#1A237E','#C62828','#2E7D32','#FF8A1F','#2E7BE0'],d:['#C62828','#FF8A1F','#2F8A5F','#1A237E','#111111','#2E7BE0']};
  // ---- geometrik şekiller (çember, 3B cisimler) ----
// SEKIL: geometrik tel-kafes sekiller (Canvas 2D). ES5, saf (DOM yok).
var SEKIL = (function () {
  var PI = Math.PI;

  function nb(x0, y0, x1, y1) {
    var l = Math.min(x0, x1), r = Math.max(x0, x1), t = Math.min(y0, y1), b = Math.max(y0, y1);
    return { l: l, r: r, t: t, b: b, w: r - l, h: b - t, cx: (l + r) / 2, cy: (t + b) / 2 };
  }

  // Sekil parametreleri (ciz ve kontur ortak kullanir)
  function geo(ad, B) {
    var l = B.l, r = B.r, t = B.t, b = B.b, w = B.w, h = B.h, g = { ad: ad }, m = Math.min(w, h);
    var ry, ox, oy, fw, fh, s;
    if (ad === 'cember') {
      g.cx = B.cx; g.cy = B.cy; g.rx = w / 2; g.ry = h / 2;
    } else if (ad === 'kure') {
      g.cx = B.cx; g.cy = B.cy; g.rx = g.ry = m / 2; g.ery = g.rx * 0.3;
    } else if (ad === 'kup') {
      s = m / 1.35; ox = oy = 0.35 * s;
      l = B.cx - (s + ox) / 2; t = B.cy - (s + oy) / 2;
      g.v = cuboid(l, t, s, s, ox, oy);
    } else if (ad === 'prizma') {
      ox = oy = 0.3 * m;
      g.v = cuboid(l, t, w - ox, h - oy, ox, oy);
    } else if (ad === 'silindir') {
      ry = Math.min(0.11 * w, 0.15 * h);
      g.cx = B.cx; g.rx = w / 2; g.ry = ry; g.l = l; g.r = r; g.yt = t + ry; g.yb = b - ry;
    } else if (ad === 'koni') {
      ry = Math.min(0.11 * w, 0.15 * h);
      g.cx = B.cx; g.rx = w / 2; g.ry = ry; g.l = l; g.r = r; g.t = t; g.yb = b - ry;
    } else if (ad === 'piramit') {
      ox = 0.3 * w; oy = 0.28 * h;
      g.FL = [l, b]; g.FR = [r - ox, b]; g.BL = [l + ox, b - oy]; g.BR = [r, b - oy]; g.A = [B.cx, t];
    } else if (ad === 'dikucgen') {          // v282: düzlem şekiller (dik açı solda altta)
      g.pg = [[l, t], [l, b], [r, b]]; g.dik = [l, b, 1, -1];
    } else if (ad === 'eskenar') {            // kutuya sığan en büyük eşkenar üçgen (taban altta)
      s = Math.min(w, h / 0.8660254); var e0 = B.cx - s / 2, eb = B.cy + s * 0.8660254 / 2;
      g.pg = [[e0, eb], [e0 + s, eb], [B.cx, eb - s * 0.8660254]]; g.cent = 3;
    } else if (ad === 'ikizkenar') {
      g.pg = [[l, b], [r, b], [B.cx, t]]; g.ikiz = 1;
    } else if (ad === 'cesitkenar') {
      g.pg = [[l, b], [r, b], [l + 0.72 * w, t]];
    } else if (ad === 'kare') {
      g.pg = [[l, t], [r, t], [r, b], [l, b]];
    } else if (ad === 'dikdortgen') {
      g.pg = [[l, t], [r, t], [r, b], [l, b]];
    } else if (ad === 'ucgen') {
      ox = 0.3 * w; oy = 0.28 * h; fw = w - ox; fh = h - oy;
      g.FL = [l, b]; g.FR = [l + fw, b]; g.FT = [l + fw / 2, t + oy];
      g.BL = [l + ox, b - oy]; g.BR = [r, b - oy]; g.BT = [l + ox + fw / 2, t];
    } else return null;
    return g;
  }

  // Kup/dikdortgen prizma kose noktalari: on yuz (l,t+oy, fw x fh), arka yuz (+ox,-oy)
  function cuboid(l, t, fw, fh, ox, oy) {
    var ft = t + oy;
    return {
      FTL: [l, ft], FTR: [l + fw, ft], FBL: [l, ft + fh], FBR: [l + fw, ft + fh],
      BTL: [l + ox, t], BTR: [l + fw + ox, t], BBL: [l + ox, t + fh], BBR: [l + fw + ox, t + fh]
    };
  }

  function path(ctx, pts, close) {
    var i;
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    for (i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
    if (close) ctx.closePath();
    ctx.stroke();
  }
  function lines(ctx, list) { // list: [[p,q],[p,q]...]
    var i;
    ctx.beginPath();
    for (i = 0; i < list.length; i++) { ctx.moveTo(list[i][0][0], list[i][0][1]); ctx.lineTo(list[i][1][0], list[i][1][1]); }
    ctx.stroke();
  }
  function arc(ctx, cx, cy, rx, ry, a0, a1) {
    ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, a0, a1, false); ctx.stroke();
  }
  function dash(ctx, lw, on) { ctx.setLineDash(on ? [lw * 3, lw * 2.5] : []); }

  function ciz(ctx, ad, x0, y0, x1, y1, lw, renk) {
    var B = nb(x0, y0, x1, y1);
    if (B.w < 2 || B.h < 2) return;
    var g = geo(ad, B);
    if (!g) return;
    var v = g.v;
    ctx.save();
    ctx.strokeStyle = renk; ctx.fillStyle = renk; ctx.lineWidth = lw;
    ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.setLineDash([]);
    if (g.pg) {
      path(ctx, g.pg, true);
      var ms = Math.max(lw * 4, Math.min(B.w, B.h) * 0.09);
      if (g.dik) { // dik açı işareti: küçük kare
        var dx = g.dik[0], dy = g.dik[1];
        ctx.save(); ctx.lineWidth = Math.max(1, lw * 0.7);
        path(ctx, [[dx, dy - ms], [dx + ms, dy - ms], [dx + ms, dy]]); ctx.restore();
      }
      if (g.ikiz || g.cent) { // eşit kenar çentikleri (ikizkenar: iki yan kenar · eşkenar: üç kenar)
        var P = g.pg, ti = Math.max(lw * 3, Math.min(B.w, B.h) * 0.05);
        ctx.save(); ctx.lineWidth = Math.max(1, lw * 0.8);
        (g.cent ? [[P[0], P[1]], [P[0], P[2]], [P[1], P[2]]] : [[P[0], P[2]], [P[1], P[2]]]).forEach(function (e) {
          var mx = (e[0][0] + e[1][0]) / 2, my = (e[0][1] + e[1][1]) / 2, vx = e[1][0] - e[0][0], vy = e[1][1] - e[0][1], L = Math.sqrt(vx * vx + vy * vy) || 1;
          var nx = -vy / L * ti, ny = vx / L * ti;
          lines(ctx, [[[mx - nx, my - ny], [mx + nx, my + ny]]]);
        });
        ctx.restore();
      }
    } else if (ad === 'cember' || ad === 'kure') {
      arc(ctx, g.cx, g.cy, g.rx, g.ry, 0, 2 * PI);
      if (ad === 'cember') {
        ctx.beginPath(); ctx.arc(g.cx, g.cy, lw * 1.2, 0, 2 * PI); ctx.fill();
      } else {
        arc(ctx, g.cx, g.cy, g.rx, g.ery, 0, PI);
        dash(ctx, lw, true); arc(ctx, g.cx, g.cy, g.rx, g.ery, PI, 2 * PI); dash(ctx, lw, false);
      }
    } else if (ad === 'kup' || ad === 'prizma') {
      path(ctx, [v.FTL, v.FTR, v.FBR, v.FBL], true);
      path(ctx, [v.FTL, v.BTL, v.BTR, v.BBR, v.FBR]);
      lines(ctx, [[v.FTR, v.BTR]]);
      dash(ctx, lw, true);
      path(ctx, [v.FBL, v.BBL, v.BBR]);
      lines(ctx, [[v.BBL, v.BTL]]);
      dash(ctx, lw, false);
    } else if (ad === 'silindir') {
      arc(ctx, g.cx, g.yt, g.rx, g.ry, 0, 2 * PI);
      lines(ctx, [[[g.l, g.yt], [g.l, g.yb]], [[g.r, g.yt], [g.r, g.yb]]]);
      arc(ctx, g.cx, g.yb, g.rx, g.ry, 0, PI);
      dash(ctx, lw, true); arc(ctx, g.cx, g.yb, g.rx, g.ry, PI, 2 * PI); dash(ctx, lw, false);
    } else if (ad === 'koni') {
      lines(ctx, [[[g.cx, g.t], [g.l, g.yb]], [[g.cx, g.t], [g.r, g.yb]]]);
      arc(ctx, g.cx, g.yb, g.rx, g.ry, 0, PI);
      dash(ctx, lw, true);
      arc(ctx, g.cx, g.yb, g.rx, g.ry, PI, 2 * PI);
      lines(ctx, [[[g.cx, g.t], [g.cx, g.yb]]]);
      dash(ctx, lw, false);
      ctx.beginPath(); ctx.arc(g.cx, g.yb, lw * 1.2, 0, 2 * PI); ctx.fill();
    } else if (ad === 'piramit') {
      path(ctx, [g.A, g.FL, g.FR], true);
      lines(ctx, [[g.FR, g.BR], [g.A, g.BR]]);
      dash(ctx, lw, true);
      path(ctx, [g.FL, g.BL, g.BR]);
      lines(ctx, [[g.A, g.BL]]);
      dash(ctx, lw, false);
    } else if (ad === 'ucgen') {
      path(ctx, [g.FL, g.FR, g.FT], true);
      path(ctx, [g.FR, g.BR, g.BT, g.FT]);
      dash(ctx, lw, true);
      path(ctx, [g.FL, g.BL, g.BR]);
      lines(ctx, [[g.BL, g.BT]]);
      dash(ctx, lw, false);
    }
    ctx.restore();
  }

  function sample(out, cx, cy, rx, ry, a0, a1, n) {
    var i, a;
    for (i = 0; i <= n; i++) { a = a0 + (a1 - a0) * i / n; out.push(cx + rx * Math.cos(a), cy + ry * Math.sin(a)); }
  }

  function hull(pts) { // pts: [[x,y],...] -> flat array (monotone chain)
    var p = pts.slice().sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
    var lo = [], up = [], i, out = [];
    function cr(o, a, b) { return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); }
    for (i = 0; i < p.length; i++) { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], p[i]) <= 0) lo.pop(); lo.push(p[i]); }
    for (i = p.length - 1; i >= 0; i--) { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], p[i]) <= 0) up.pop(); up.push(p[i]); }
    lo.pop(); up.pop(); lo = lo.concat(up);
    for (i = 0; i < lo.length; i++) out.push(lo[i][0], lo[i][1]);
    return out;
  }

  function kontur(ad, x0, y0, x1, y1) {
    var B = nb(x0, y0, x1, y1), g = geo(ad, B), o = [], k;
    if (!g) return o;
    if (g.pg) { for (k = 0; k < g.pg.length; k++) o.push(g.pg[k][0], g.pg[k][1]); return o; }
    if (ad === 'cember' || ad === 'kure') { sample(o, g.cx, g.cy, g.rx, g.ry, 0, 2 * PI, 48); o.length -= 2; return o; }
    if (ad === 'silindir') {
      sample(o, g.cx, g.yt, g.rx, g.ry, PI, 2 * PI, 24);   // ust yay (soldan saga)
      sample(o, g.cx, g.yb, g.rx, g.ry, 0, PI, 24);        // alt on yay (sagdan sola)
      return o;
    }
    if (ad === 'koni') {
      o.push(g.cx, g.t);
      sample(o, g.cx, g.yb, g.rx, g.ry, 0, PI, 24);
      return o;
    }
    if (ad === 'kup' || ad === 'prizma') {
      var v = g.v, pts = [];
      for (k in v) pts.push(v[k]);
      return hull(pts);
    }
    var q = [];
    for (k in g) if (g[k] instanceof Array) q.push(g[k]);
    return hull(q);
  }

  return {
    sira: ['dikucgen', 'eskenar', 'ikizkenar', 'cesitkenar', 'kare', 'dikdortgen', 'cember', 'kup', 'prizma', 'silindir', 'koni', 'kure', 'piramit', 'ucgen'],
    ad: { dikucgen: 'Dik üçgen', eskenar: 'Eşkenar üçgen', ikizkenar: 'İkizkenar üçgen', cesitkenar: 'Çeşitkenar üçgen', kare: 'Kare', dikdortgen: 'Dikdörtgen', cember: 'Çember', kup: 'Küp', prizma: 'Dikdörtgenler prizması', silindir: 'Silindir', koni: 'Koni', kure: 'Küre', piramit: 'Piramit', ucgen: 'Üçgen prizma' },
    kareMi: { cember: 1, kure: 1, kare: 1 },
    oran: { eskenar: 0.8660254 },
    ikon: {
      dikucgen: 'M5 4v15h15zM5 15.5h3.5V19',
      eskenar: 'M3.5 19.5h17L12 4.8zM12 18v3M6.6 11.2l2.4 1.4M17.4 11.2l-2.4 1.4',
      ikizkenar: 'M5 20h14L12 3zM7.6 11.6l1.5.6M16.4 11.6l-1.5.6',
      cesitkenar: 'M3 19.5h18L15.5 5z',
      kare: 'M5 5h14v14H5z',
      dikdortgen: 'M2.5 7h19v10h-19z',
      cember: 'M3 12a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 11.2a.8.8 0 1 0 0 1.6a.8.8 0 1 0 0-1.6',
      kup: 'M3 9h12v12H3zM3 9l6-6h12v12l-6 6M15 9l6-6',
      prizma: 'M2 10h14v11H2zM2 10l6-5h14v11l-6 5M16 10l6-5',
      silindir: 'M5 6a7 2.5 0 1 0 14 0a7 2.5 0 1 0-14 0M5 6v12M19 6v12M5 18a7 2.5 0 0 0 14 0',
      koni: 'M12 3L4 18M12 3l8 15M4 18a8 2.8 0 0 0 16 0',
      kure: 'M3 12a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12a9 3 0 0 0 18 0',
      piramit: 'M12 3L2 20h14zM16 20l6-5L12 3',
      ucgen: 'M2 20h14l-7-10zM16 20l6-5l-7-10l-6 5'
    },
    ciz: ciz,
    kontur: kontur
  };
})();
  var KAL={k:.0024,f:.022,c:.0032,b:.0018,d:.06,g:.0022};
  var KAT=[.55,1,1.8],KAT_AD=['İnce','Orta','Kalın'],KAT_K='mf-ciz-kalin';
  // v282: kalınlık artık sürekli bir çarpan (ses sürgüsü gibi kama biçimli sürgüyle); eski 3 kademeli seçim taşınır
  var KF_MIN=.4,KF_MAX=2.6,KF_K='mf-ciz-kalin2',KF={k:1,f:1,c:1,g:1};
  try{var kf=JSON.parse(localStorage.getItem(KF_K)||'null');
    if(kf&&typeof kf==='object')['k','f','c','g'].forEach(function(a){if(typeof kf[a]==='number'&&kf[a]>=KF_MIN&&kf[a]<=KF_MAX)KF[a]=kf[a];});
    else{var ks=JSON.parse(localStorage.getItem(KAT_K)||'null');if(ks&&typeof ks==='object')['k','f','c','g'].forEach(function(a){if(ks[a]===0||ks[a]===1||ks[a]===2)KF[a]=KAT[ks[a]];});}
  }catch(x){}
  function kfS(f){return Math.log(f/KF_MIN)/Math.log(KF_MAX/KF_MIN);}
  function sKf(v){return KF_MIN*Math.pow(KF_MAX/KF_MIN,Math.max(0,Math.min(1,v)));}
  // kalem ucu (standart / dolma), boya dolgusu (saydam / tam), şekil türü: cihazda hatırlanır
  var AYAR_K='mf-ciz-ayar',AYAR={uc:'s',dolu:0,sekil:'kup'};
  try{var ay=JSON.parse(localStorage.getItem(AYAR_K)||'null');if(ay){if(ay.uc==='d')AYAR.uc='d';if(ay.dolu===1)AYAR.dolu=1;if(typeof ay.sekil==='string')AYAR.sekil=ay.sekil;}}catch(x){}
  function ayarYaz(){try{localStorage.setItem(AYAR_K,JSON.stringify(AYAR));}catch(x){}}
  function kalinlik(t){return KF[t]===undefined?KAL[t]:Math.round(KAL[t]*KF[t]*1e5)/1e5;}
  var P2={};
  function dp(ad){return P2[ad]||(P2[ad]=new Path2D(DMG.d[ad]));}
  var bar=$('kt-ciz-bar'),acBtn=$('kt-ciz-ac'),ipucu=$('kt-ciz-ipucu');
  function notlar(g){if(!g.m.not||typeof g.m.not!=='object')g.m.not={};return g.m.not;}
  function notKatman(g,s){
    if(!s.el||!s.canvas)return;
    var c=s.not;
    if(!c){c=document.createElement('canvas');c.className='kt-not';s.not=c;}
    if(c.parentNode!==s.el)s.el.appendChild(c);
    var dpr=Math.min(window.devicePixelRatio||1,2);
    c.width=Math.max(1,Math.round(s.cw*dpr));c.height=Math.max(1,Math.round(s.ch*dpr));
    notCiz(g,s);
  }
  // yumuşatılmış yol (orta nokta eğrileri); ilk parça p0'dan başlar
  function yol(ctx,p,W,H){
    ctx.moveTo(p[0]*W,p[1]*H);
    if(p.length<=6){for(var i=2;i<p.length;i+=2)ctx.lineTo(p[i]*W,p[i+1]*H);return;}
    for(var i=2;i<p.length-2;i+=2){var mx=(p[i]+p[i+2])/2*W,my=(p[i+1]+p[i+3])/2*H;ctx.quadraticCurveTo(p[i]*W,p[i+1]*H,mx,my);}
    ctx.lineTo(p[p.length-2]*W,p[p.length-1]*H);
  }
  // baskılı kalemde parça parça çizim: k. noktanın eğrisi (1<=k<=n-2) ve son düz parça
  function parca(ctx,p,q,k,W,H,w){
    var x0=p[2*k-2]*W,y0=p[2*k-1]*H,x1=p[2*k]*W,y1=p[2*k+1]*H,x2=p[2*k+2]*W,y2=p[2*k+3]*H;
    var ax=k===1?x0:(x0+x1)/2,ay=k===1?y0:(y0+y1)/2;
    ctx.lineWidth=Math.max(1,w*W*(q&&q[k]?q[k]:1));
    ctx.beginPath();ctx.moveTo(ax,ay);ctx.quadraticCurveTo(x1,y1,(x1+x2)/2,(y1+y2)/2);ctx.stroke();
  }
  function sonParca(ctx,p,q,W,H,w){
    var n=p.length/2;if(n<3)return;
    var ax=(p[2*n-4]+p[2*n-2])/2*W,ay=(p[2*n-3]+p[2*n-1])/2*H;
    ctx.lineWidth=Math.max(1,w*W*(q&&q[n-1]?q[n-1]:1));
    ctx.beginPath();ctx.moveTo(ax,ay);ctx.lineTo(p[2*n-2]*W,p[2*n-1]*H);ctx.stroke();
  }
  // v282: mühürler — ince çizgili simgeler ve KaTeX yazı tipleriyle matematik işaretleri (24 birimlik kutuda).
  // c: çizgi öğeleri {d:yol, w:kalınlık, f:dolgu saydamlığı} / {o:[x,y,r]} nokta · t: yazı {s, f:M|MI|S2, h:mürekkep yüksekliği, x,y:mürekkep merkezi} · l: düz çizgi
  var MH={
    onay:{ad:'Doğru',c:[{d:'M5.4 12.7l4.2 4.3 9.2-9.6',w:1.5}]},
    yildiz:{ad:'Yıldız',c:[{d:'M12 3.7l2.45 5.2 5.7.72-4.2 3.93 1.08 5.65L12 16.45 6.97 19.2l1.08-5.65-4.2-3.93 5.7-.72z',w:1.1,f:.2}]},
    unlem:{ad:'Ünlem',c:[{d:'M12 4.4v10.2',w:1.6},{o:[12,19.2,1.2]}]},
    log:{ad:'log',t:[{s:'log',f:'M',h:9.6,x:12,y:12.6}]},
    ln:{ad:'ln',t:[{s:'ln',f:'M',h:8.4,x:12,y:12}]},
    lim:{ad:'Limit',t:[{s:'lim',f:'M',h:7.6,x:12,y:9.4},{s:'x',f:'MI',h:3.1,x:9.6,y:18.1},{s:'→',f:'M',h:2.4,x:14.4,y:17.6}]},
    integral:{ad:'İntegral',t:[{s:'∫',f:'S2',h:19,x:12,y:12}]},
    belirli:{ad:'Belirli integral',t:[{s:'∫',f:'S2',h:18,x:10.4,y:12},{s:'b',f:'MI',h:4.2,x:16.6,y:4.6},{s:'a',f:'MI',h:3.3,x:12.8,y:20.6}]},
    toplam:{ad:'Toplam',t:[{s:'∑',f:'S2',h:13.5,x:12,y:12}]},
    seri:{ad:'Seri',t:[{s:'∑',f:'S2',h:11.6,x:12,y:12},{s:'∞',f:'M',h:3,x:12,y:3.3},{s:'n',f:'MI',h:2.8,x:8.3,y:20.8},{s:'=1',f:'M',h:3.4,x:13.7,y:20.5}]},
    turev:{ad:'Türev',t:[{s:'dy',f:'MI',h:6.6,x:12,y:7.4},{s:'dx',f:'MI',h:5.2,x:12,y:17.1}],l:[[6.2,12.1,17.8,12.1,.9]]},
    kok:{ad:'Kök',c:[{d:'M4.2 13.4l2.3-1.2 3.6 8 4.4-16.2h5.3',w:1}]},
    pi:{ad:'Pi',t:[{s:'π',f:'M',h:9,x:12,y:12.4}]},
    sonsuz:{ad:'Sonsuz',t:[{s:'∞',f:'M',h:6.8,x:12,y:12}]},
    delta:{ad:'Delta',t:[{s:'Δ',f:'M',h:11,x:12,y:12}]}
  };
  var MH_SIRA=['onay','yildiz','unlem','log','ln','lim','integral','toplam','seri','turev','kok','pi','sonsuz','delta'];
  var MF_F={M:'MFKatexMain',MI:'MFKatexMathI',S2:'MFKatexSize2'},MOLC={},FY=null;
  function fontYukle(){
    if(FY)return FY;
    FY=Promise.resolve();
    try{
      if(!window.FontFace||!document.fonts)return FY;
      var L=[['MFKatexMain','KaTeX_Main-Regular'],['MFKatexMathI','KaTeX_Math-Italic'],['MFKatexSize2','KaTeX_Size2-Regular']].map(function(a){
        var ff=new FontFace(a[0],'url(lib/katex/fonts/'+a[1]+'.woff2) format("woff2")');document.fonts.add(ff);return ff.load();});
      FY=Promise.all(L).then(function(){MOLC={};try{if(CZ.arac==='d')damgaSatir();if(G&&G.sayfalar)G.sayfalar.forEach(function(sf){if(sf.not)notCiz(G,sf);});}catch(x){}}).catch(function(){});
    }catch(x){}
    return FY;
  }
  function fontAd(f,px){return px.toFixed(2)+'px '+MF_F[f]+',"Times New Roman",serif';}
  function olc(ctx,s,f){ // 100px'te mürekkep kutusu (önbellekli)
    var k=f+'|'+s;if(MOLC[k])return MOLC[k];
    ctx.save();ctx.font=fontAd(f,100);var m=ctx.measureText(s);ctx.restore();
    var r={a:m.actualBoundingBoxAscent||70,d:m.actualBoundingBoxDescent||0,l:m.actualBoundingBoxLeft||0,r:m.actualBoundingBoxRight||m.width||50};
    MOLC[k]=r;return r;
  }
  function mhCiz(ctx,ad,renk){
    var D=MH[ad];if(!D)return;
    ctx.save();ctx.lineCap='round';ctx.lineJoin='round';ctx.strokeStyle=renk;ctx.fillStyle=renk;
    (D.c||[]).forEach(function(o){
      if(o.o){ctx.beginPath();ctx.arc(o.o[0],o.o[1],o.o[2],0,Math.PI*2);ctx.fill();return;}
      var P=new Path2D(o.d);
      if(o.f){ctx.globalAlpha=o.f;ctx.fill(P);ctx.globalAlpha=1;}
      ctx.lineWidth=o.w;ctx.stroke(P);
    });
    (D.l||[]).forEach(function(l){ctx.lineWidth=l[4]||1;ctx.beginPath();ctx.moveTo(l[0],l[1]);ctx.lineTo(l[2],l[3]);ctx.stroke();});
    (D.t||[]).forEach(function(t){
      var m=olc(ctx,t.s,t.f),ih=(m.a+m.d)||70,px=100*t.h/ih,k=px/100;
      ctx.font=fontAd(t.f,px);ctx.textAlign='left';ctx.textBaseline='alphabetic';
      var bx=t.x-((m.r-m.l)/2)*k,by=t.y+((m.a-m.d)/2)*k;
      ctx.fillText(t.s,bx+m.l*k,by);
    });
    ctx.restore();
  }
  function damgaCiz(ctx,st,W,H){
    if(MH[st.d]){var s0=st.w*W/24;ctx.save();ctx.translate(st.p[0]*W,st.p[1]*H);ctx.scale(s0,s0);ctx.translate(-12,-12);mhCiz(ctx,st.d,st.r);ctx.restore();return;}
    if(!DMG.d[st.d])return;
    var s=st.w*W/24;ctx.save();ctx.translate(st.p[0]*W,st.p[1]*H);ctx.scale(s,s);ctx.translate(-12,-12);
    ctx.fillStyle=st.r;ctx.fill(dp(st.d));ctx.restore();
  }
  function cizgi(ctx,st,W,H,canli){
    var p=st.p;if(!p||p.length<2)return;
    if(st.t==='d'){damgaCiz(ctx,st,W,H);return;}
    if(st.t==='g'){if(typeof SEKIL!=='undefined'&&p.length>=4)SEKIL.ciz(ctx,st.g,p[0]*W,p[1]*H,p[2]*W,p[3]*H,Math.max(1,st.w*W),st.r);return;}
    ctx.save();
    ctx.lineCap=st.t==='f'?'butt':'round';ctx.lineJoin='round';
    ctx.strokeStyle=st.r;ctx.lineWidth=Math.max(1,st.w*W);
    if(st.t==='b'){
      if(p.length>=6){
        ctx.beginPath();yol(ctx,p,W,H);ctx.closePath();
        ctx.fillStyle=st.r;
        if(st.o===1){ctx.globalAlpha=.95;ctx.fill();}
        else if(st.o===0){ctx.globalAlpha=.55;if(!canli)ctx.globalCompositeOperation='multiply';ctx.fill();ctx.globalCompositeOperation='source-over';}
        else{ctx.globalAlpha=.35;ctx.fill();}
        if(!st.y){ctx.globalAlpha=.9;ctx.stroke();}
      }
      ctx.restore();return;
    }
    if(st.t==='f'){ctx.globalAlpha=.55;if(!canli)ctx.globalCompositeOperation='multiply';}
    if(st.t==='k'&&st.q&&p.length>=6){
      var n=p.length/2;for(var k=1;k<n-1;k++)parca(ctx,p,st.q,k,W,H,st.w);
      sonParca(ctx,p,st.q,W,H,st.w);ctx.restore();return;
    }
    ctx.beginPath();ctx.moveTo(p[0]*W,p[1]*H);
    if(p.length===2)ctx.lineTo(p[0]*W+.1,p[1]*H);
    else if(st.t==='k'&&p.length>6)yol(ctx,p,W,H);
    else for(var i=2;i<p.length;i+=2)ctx.lineTo(p[i]*W,p[i+1]*H);
    ctx.stroke();ctx.restore();
  }
  function notCiz(g,s){if(s.not)notCizHedef(g,s.not,s.n);}
  function notCizHedef(g,c,n){
    var ctx=c.getContext('2d'),W=c.width,H=c.height;
    ctx.clearRect(0,0,W,H);
    var L0=notlar(g)[n]||[];
    if(!FY&&L0.some(function(st){return st.t==='d'&&MH[st.d];}))fontYukle();
    L0.forEach(function(st){cizgi(ctx,st,W,H);});
  }
  // uygulama arka plana giderken bekleyen not kaydı hemen yazılsın
  function notAcil(){if(G&&CZ.yazT){clearTimeout(CZ.yazT);CZ.yazT=0;notYaz(G,true);}}
  document.addEventListener('visibilitychange',function(){if(document.hidden)notAcil();});
  window.addEventListener('pagehide',notAcil);
  function notYaz(g,hemen){
    clearTimeout(CZ.yazT);
    if(g.nd)ndCiltGuncelle(g);
    var yaz=function(){
      CZ.yazT=0;
      if(g.m.tip==='not'&&g.m.sanal){if(!notSay(g.m))return;delete g.m.sanal;}   // hazır defter ilk çizgiye kadar saklanmaz
      metaYaz(g.m).catch(function(){bildir('Not kaydedilemedi. Depolama dolu olabilir.');});
    };
    if(hemen){yaz();return;}
    // yazarken kaydetme: tüm kayıt (bütün sayfaların çizgileri) her seferinde kopyalanıp yazıldığı için sayfa doldukça kalem gecikiyordu.
    // Kalem 1,5 sn durunca, çizim sürmüyorsa ve tarayıcı boştayken yazılır; kapatırken/sayfa değişirken hemen yazılır.
    var dene=function(){
      if(CZ.ciziyor){CZ.yazT=setTimeout(dene,800);return;}
      if(window.requestIdleCallback)requestIdleCallback(yaz,{timeout:1500});else yaz();
    };
    CZ.yazT=setTimeout(dene,1500);
  }
  function damgaSatir(){
    var d=$('kt-ciz-damga');d.hidden=CZ.arac!=='d';
    if(CZ.arac!=='d'){d.innerHTML='';return;}
    if(!MH[CZ.damga])CZ.damga='onay';
    fontYukle();
    d.innerHTML=MH_SIRA.map(function(ad){return '<button type="button" data-dm="'+ad+'" aria-label="'+esc(MH[ad].ad)+'"'+(CZ.damga===ad?' class="sec"':'')+'><canvas width="64" height="64" aria-hidden="true"></canvas></button>';}).join('');
    [].forEach.call(d.querySelectorAll('canvas'),function(cv){var ad=cv.parentNode.getAttribute('data-dm'),x=cv.getContext('2d');if(!x)return;x.scale(64/24,64/24);mhCiz(x,ad,CZ.renk.d);});
  }
  function ucSatir(){
    var d=$('kt-ciz-uc'),a=CZ.arac;
    if(a==='k'){d.hidden=false;d.innerHTML='<button type="button" data-uc="s"'+(AYAR.uc==='s'?' class="sec"':'')+'>Standart</button><button type="button" data-uc="d"'+(AYAR.uc==='d'?' class="sec"':'')+'>Dolma kalem</button>';}
    else if(a==='b'){d.hidden=false;d.innerHTML='<button type="button" data-dl="0"'+(AYAR.dolu?'':' class="sec"')+'>Saydam</button><button type="button" data-dl="1"'+(AYAR.dolu?' class="sec"':'')+'>Tam renk</button>';}
    else{d.hidden=true;d.innerHTML='';}
  }
  function sekilSatir(){
    var d=$('kt-ciz-sk');if(CZ.arac!=='g'||typeof SEKIL==='undefined'){d.hidden=true;d.innerHTML='';return;}
    if(SEKIL.sira.indexOf(AYAR.sekil)<0)AYAR.sekil=SEKIL.sira[0];
    d.hidden=false;
    d.innerHTML=SEKIL.sira.map(function(ad){return '<button type="button" data-sk="'+ad+'" aria-label="'+esc(SEKIL.ad[ad]||ad)+'"'+(AYAR.sekil===ad?' class="sec"':'')+'><svg viewBox="0 0 24 24" aria-hidden="true"><path stroke="'+(CZ.renk.g||'#1A237E')+'" d="'+SEKIL.ikon[ad]+'"/></svg></button>';}).join('');
  }
  // kalınlık sürgüsü: ses düzeyi göstergesi gibi soldan sağa kalınlaşan kama; dolu kısım kalem renginde, solda gerçek kalınlık önizlemesi
  var KZ={x0:10,x1:190,cy:16,h0:1.3,h1:9.5};
  function kzYol(xs){var h=function(x){return KZ.h0+(KZ.h1-KZ.h0)*(x-KZ.x0)/(KZ.x1-KZ.x0);};
    return 'M'+KZ.x0+' '+(KZ.cy-KZ.h0)+'L'+xs.toFixed(1)+' '+(KZ.cy-h(xs)).toFixed(2)+'L'+xs.toFixed(1)+' '+(KZ.cy+h(xs)).toFixed(2)+'L'+KZ.x0+' '+(KZ.cy+KZ.h0)+'Z';}
  function kzGuncelle(d){
    var a=CZ.arac,v=kfS(KF[a]),xs=KZ.x0+v*(KZ.x1-KZ.x0),el=d.querySelector('.kz');if(!el)return;
    el.querySelector('.kz-dolu').setAttribute('d',kzYol(Math.max(KZ.x0+.5,xs)));
    var kn=el.querySelector('.kz-tut');kn.setAttribute('cx',xs.toFixed(1));
    el.setAttribute('aria-valuenow',Math.round(v*100));
    // önizleme: sayfada (normal yakınlıkta) çizginin yaklaşık kalınlığı
    var pw=G&&G.sayfalar&&G.sayfalar[0]&&G.sayfalar[0].el?G.sayfalar[0].el.getBoundingClientRect().width:360,on=Math.max(3,Math.min(26,kalinlik(a)*pw));
    var o=d.querySelector('.kz-on i');o.style.width=o.style.height=on.toFixed(1)+'px';
  }
  function kalSatir(){
    var d=$('kt-ciz-kal'),a=CZ.arac;d.hidden=KF[a]===undefined;
    if(d.hidden){d.innerHTML='';return;}
    var renk=CZ.renk[a]||'#fff',ac=a==='f'?.75:1;
    d.innerHTML='<span class="kz-on" aria-hidden="true"><i style="background:'+renk+';opacity:'+ac+'"></i></span>'+
      '<div class="kz" role="slider" tabindex="0" aria-label="Kalınlık" aria-valuemin="0" aria-valuemax="100"><svg viewBox="0 0 200 32" aria-hidden="true">'+
      '<path class="kz-iz" d="'+kzYol(KZ.x1)+'"/><path class="kz-dolu" style="fill:'+renk+';stroke:'+renk+';opacity:'+ac+'"/>'+
      '<circle class="kz-tut" cy="'+KZ.cy+'" r="7.5"/></svg></div>';
    kzGuncelle(d);
    var el=d.querySelector('.kz'),cek=false;
    function ayarla(ev){var r=el.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width*200;KF[CZ.arac]=Math.round(sKf((x-KZ.x0)/(KZ.x1-KZ.x0))*1000)/1000;kzGuncelle(d);}
    function kaydet(){try{localStorage.setItem(KF_K,JSON.stringify(KF));}catch(x){}}
    el.addEventListener('pointerdown',function(ev){cek=true;try{el.setPointerCapture(ev.pointerId);}catch(x){}ayarla(ev);ev.preventDefault();});
    el.addEventListener('pointermove',function(ev){if(cek)ayarla(ev);});
    ['pointerup','pointercancel'].forEach(function(t){el.addEventListener(t,function(){if(cek){cek=false;kaydet();}});});
    el.addEventListener('keydown',function(ev){var k=ev.key==='ArrowRight'||ev.key==='ArrowUp'?1:ev.key==='ArrowLeft'||ev.key==='ArrowDown'?-1:0;if(!k)return;ev.preventDefault();
      KF[CZ.arac]=Math.round(sKf(kfS(KF[CZ.arac])+k*.05)*1000)/1000;kzGuncelle(d);kaydet();});
  }
  function renkCiz(){
    var r=$('kt-ciz-renk'),f=$('kt-ciz-fly');damgaSatir();kalSatir();ucSatir();sekilSatir();
    if(CZ.arac==='s'||CZ.arac==='e'){r.innerHTML='';f.hidden=true;return;}
    f.hidden=!CZ.fly;
    r.innerHTML=RENK[CZ.arac].map(function(k){return '<button type="button" data-r="'+k+'" aria-label="Renk" style="background:'+k+'"'+(CZ.renk[CZ.arac]===k?' class="sec"':'')+'></button>';}).join('');
    flyKonum();
  }
  function ipucuYaz(){
    var t={k:'Kalemle yaz',f:'Yazının üzerinden geç, düz boyanır',c:'Yazının altından çiz, düz çizgi olur',b:'Kapalı bir şekil çiz ya da çizdiğin şeklin içine dokun: içi boyanır',g:'Sürükle: şekil o boyda çizilir · dokun: normal boy',d:'Kalemle sürükle: damga o boyda çizilir · dokun: normal boy',s:'Silmek istediğin çizginin üzerinden geç',e:'Çevresini çizerek seç · çerçeveyi sürükle · köşeden büyüt'}[CZ.arac];
    ipucuGoster(t+(CZ.kalemVar?' · parmakla kaydır, iki parmakla yakınlaştır':' · iki parmakla kaydır ve yakınlaştır')+(CZ.arac!=='s'&&CZ.arac!=='e'?' · renk/kalınlık için araca dokun':''));
  }
  var ipT=0;
  function ipucuGoster(t){if(NDB)return;ipucu.textContent=t;ipucu.classList.add('goster');clearTimeout(ipT);ipT=setTimeout(function(){ipucu.classList.remove('goster');},3800);}
  // yan açılır (renk / damga): seçili aracın hizasında, sütunun sağına
  function flyKonum(){
    var f=$('kt-ciz-fly');if(f.hidden)return;
    var b=bar.querySelector('[data-a].sec'),gr=govde.getBoundingClientRect();if(!b)return;
    var br=b.getBoundingClientRect(),h=f.offsetHeight,t=br.top-gr.top+br.height/2-Math.min(h,48)/2-6;
    t=Math.max(8,Math.min(t,gr.height-h-8));f.style.top=Math.round(t)+'px';
  }
  $('kt-ciz-ar').addEventListener('scroll',flyKonum,{passive:true});
  function cizAc(){
    var g=G;if(!g||CZ.acik)return;
    CZ.acik=true;CZ.geri=[];CZ.fly=false;gor.classList.add('ciz');bar.hidden=false;acBtn.setAttribute('aria-pressed','true');
    renkCiz();ipucuYaz();
    if(!NDB){if(!tamEkranMi())tamEkranIste();yerelTam(true);}   // v331: defter açılış animasyonunda tam ekran animasyon bitince
    CZ.z0=g.zoom;CZ.sig=true;duzLw=0;
    duzenIste();
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-ciz',function(){cizKapat(false,true);});
  }
  function cizKapat(sessiz,geriden){
    if(!CZ.acik)return;
    secTemizle();CZ.acik=false;if(G&&G.ndS)eyIptal(G.ndS);if(CZ.ciziyor){cancelAnimationFrame(CZ.ciziyor.raf);canliKaldir(CZ.ciziyor);}CZ.ciziyor=null;CZ.parmak={};gor.classList.remove('ciz');bar.hidden=true;$('kt-ciz-fly').hidden=true;ipucu.classList.remove('goster');
    yerelTam(false);if(G&&CZ.sig){G.zoom=CZ.z0||1;}CZ.sig=false;duzLw=0;duzenIste();acBtn.setAttribute('aria-pressed','false');
    ['cv','cv2'].forEach(function(k){var v=CZ[k];if(v){v.width=0;v.height=0;if(v.parentNode)v.parentNode.removeChild(v);CZ[k]=null;}});
    if(G)notYaz(G,true);
    if(!geriden&&!sessiz&&window.LEX_GERI)window.LEX_GERI.dus('kt-ciz');
  }
  acBtn.addEventListener('click',function(){if(CZ.acik)cizKapat();else cizAc();});
  $('kt-ciz-bitti').addEventListener('click',function(){cizKapat();});
  function cizTik(e){
    var b=e.target.closest('[data-a]');
    if(b){var ayni=CZ.arac===b.getAttribute('data-a');if(!ayni)secTemizle();CZ.fly=ayni?!CZ.fly:true;CZ.arac=b.getAttribute('data-a');[].forEach.call(bar.querySelectorAll('[data-a]'),function(x){x.classList.toggle('sec',x===b);});renkCiz();ipucuYaz();return;}
    var r=e.target.closest('[data-r]');
    if(r){CZ.renk[CZ.arac]=r.getAttribute('data-r');CZ.fly=false;renkCiz();return;}
    var uc=e.target.closest('[data-uc]');
    if(uc){AYAR.uc=uc.getAttribute('data-uc');ayarYaz();ucSatir();return;}
    var dl=e.target.closest('[data-dl]');
    if(dl){AYAR.dolu=+dl.getAttribute('data-dl');ayarYaz();ucSatir();return;}
    var sk=e.target.closest('[data-sk]');
    if(sk){AYAR.sekil=sk.getAttribute('data-sk');ayarYaz();sekilSatir();return;}
    var d=e.target.closest('[data-dm]');
    if(d){CZ.damga=d.getAttribute('data-dm');damgaSatir();}
  }
  bar.addEventListener('click',cizTik);$('kt-ciz-fly').addEventListener('click',cizTik);
  $('kt-ciz-geri').addEventListener('click',function(){
    var g=G;if(!g)return;var x=CZ.geri.pop();if(!x){ipucuGoster('Geri alınacak bir şey yok');return;}
    var L=notlar(g)[x.n]=notlar(g)[x.n]||[];
    secTemizle();
    if(x.tur==='sec')secGeriYukle(L,x.snap);
    else if(x.tur==='ekle'){var i=L.indexOf(x.st);if(i>=0)L.splice(i,1);}else{L.splice(Math.min(x.i,L.length),0,x.st);}
    var s=g.sayfalar.filter(function(q){return q.n===x.n;})[0];if(s)notCiz(g,s);notYaz(g);
  });
  function sayfaBul(g,x,y){
    for(var i=0;i<g.sayfalar.length;i++){var s=g.sayfalar[i];if(!s.el)continue;var r=s.el.getBoundingClientRect();if(y>=r.top&&y<=r.bottom&&x>=r.left&&x<=r.right)return {s:s,r:r};}
    return null;
  }
  function nokta(b,e){return [Math.round((e.clientX-b.r.left)/b.r.width*1e4)/1e4,Math.round((e.clientY-b.r.top)/b.r.height*1e4)/1e4];}
  function icinde(p,q,en,es){
    var qx=q[0]*en,qy=q[1]*es,ic=false;
    for(var i=0,j=p.length-2;i<p.length;j=i,i+=2){
      var xi=p[i]*en,yi=p[i+1]*es,xj=p[j]*en,yj=p[j+1]*es;
      if((yi>qy)!==(yj>qy)&&qx<(xj-xi)*(qy-yi)/(yj-yi)+xi)ic=!ic;
    }
    return ic;
  }
  // silgi: bir dokunuş noktası için; silinen çizgi varsa true
  function notSil1(g,b,e){
    var q=nokta(b,e),L=notlar(g)[b.s.n]||[],en=b.r.width,es=b.r.height,yar=14;
    for(var i=L.length-1;i>=0;i--){
      var p=L[i].p,ek=Math.max(yar,L[i].w*en/2),vur=L[i].t==='b'&&p.length>=6&&icinde(p,q,en,es);
      if(L[i].t==='g'&&p.length>=4){var kx0=Math.min(p[0],p[2])*en-yar,kx1=Math.max(p[0],p[2])*en+yar,ky0=Math.min(p[1],p[3])*es-yar,ky1=Math.max(p[1],p[3])*es+yar,qx=q[0]*en,qy=q[1]*es;vur=qx>=kx0&&qx<=kx1&&qy>=ky0&&qy<=ky1;p=[];}
      for(var j=0;j<p.length&&!vur;j+=2){
        var dx=(p[j]-q[0])*en,dy=(p[j+1]-q[1])*es;
        var bas=j>=2?[p[j-2],p[j-1]]:null,yakin=dx*dx+dy*dy<=ek*ek;
        if(!yakin&&bas){var ax=bas[0]*en,ay=bas[1]*es,bx=p[j]*en,by=p[j+1]*es,qx=q[0]*en,qy=q[1]*es,vx=bx-ax,vy=by-ay,L2=vx*vx+vy*vy,t=L2?Math.max(0,Math.min(1,((qx-ax)*vx+(qy-ay)*vy)/L2)):0,cx=ax+t*vx-qx,cy=ay+t*vy-qy;yakin=cx*cx+cy*cy<=ek*ek;}
        if(yakin)vur=true;
      }
      if(vur){var st=L.splice(i,1)[0];CZ.geri.push({tur:'sil',n:b.s.n,st:st,i:i});return true;}
    }
    return false;
  }
  function notSil(g,b,evs){
    var d=false;for(var i=0;i<evs.length;i++)if(notSil1(g,b,evs[i]))d=true;
    if(d){notCiz(g,b.s);notYaz(g);}
  }
  // ---------- Seç: kementle seç · çerçeveyi sürükle · köşeden büyüt · kopyala · sil ----------
  // SEC: {s:sayfa, n:sayfa no, L:seçili çizgi nesneleri (sayfa dizisindeki aynı nesneler), bb:[x0,y0,x1,y1] oranlı}
  // Geri alma: her işlem sayfa dizisinin anlık görüntüsünü ({tur:'sec',n,snap}) yığına koyar; geri alınca nesneler yerinde eski hâline döner
  // (böylece önceki 'ekle' girdilerinin nesne göndermeleri bozulmaz).
  var SEC=null,SECOV=null,SEC_PAD=6;
  var SEC_IK={kopya:'<svg class="lx-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 9h10.5v10.5H9z"/><path d="M15 9V4.5H4.5V15H9"/></svg>',sil:'<svg class="lx-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 7h15M9.5 7V4.5h5V7"/><path d="M6.5 7l.9 12.5h9.2L17.5 7"/><path d="M10 10.5v6M14 10.5v6"/></svg>'};
  function secOv(){
    if(SECOV)return SECOV;
    var d=document.createElement('div');d.className='kt-sel';d.hidden=true;
    d.innerHTML='<div class="kt-sel-cr"></div><i class="kt-sel-h"></i><i class="kt-sel-h"></i><i class="kt-sel-h"></i><i class="kt-sel-h"></i>'+
      '<div class="kt-sel-pil" role="toolbar" aria-label="Seçim işlemleri"><button type="button" data-sa="kopya">'+SEC_IK.kopya+'<span>Kopyala</span></button><button type="button" data-sa="sil">'+SEC_IK.sil+'<span>Sil</span></button></div>';
    kaydir.parentNode.insertBefore(d,kaydir.nextSibling);
    d.querySelector('.kt-sel-pil').addEventListener('click',function(e){
      var b=e.target.closest('[data-sa]');if(!b||!SEC)return;
      if(b.getAttribute('data-sa')==='kopya')secKopya();else secSil();
    });
    SECOV=d;return d;
  }
  function secTemizle(yenile){
    var s=SEC&&SEC.s;SEC=null;
    if(SECOV)SECOV.hidden=true;
    if(yenile&&s&&G&&s.not)notCiz(G,s);
  }
  function secSnap(L){return {arr:L.slice(),js:L.map(function(x){return JSON.stringify(x);})};}
  function secGeriYukle(L,sn){
    L.length=0;
    sn.arr.forEach(function(o,i){var k,v=JSON.parse(sn.js[i]);for(k in o)delete o[k];for(k in v)o[k]=v[k];L.push(o);});
  }
  // bir çizginin kapladığı alan (oranlı); a = sayfa genişliği / yüksekliği (çizgi kalınlığı genişliğin oranı)
  function secBb(st,a){
    var p=st.p,x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,i;
    if(st.t==='d'){x0=x1=p[0];y0=y1=p[1];}
    else if(st.t==='g'&&p.length>=4){x0=Math.min(p[0],p[2]);x1=Math.max(p[0],p[2]);y0=Math.min(p[1],p[3]);y1=Math.max(p[1],p[3]);}
    else for(i=0;i<p.length;i+=2){x0=Math.min(x0,p[i]);x1=Math.max(x1,p[i]);y0=Math.min(y0,p[i+1]);y1=Math.max(y1,p[i+1]);}
    var h=(st.w||0)/2;
    return [x0-h,y0-h*a,x1+h,y1+h*a];
  }
  function secBbBirlesik(list,a){
    var b=[1e9,1e9,-1e9,-1e9];
    list.forEach(function(st){var q=secBb(st,a);b[0]=Math.min(b[0],q[0]);b[1]=Math.min(b[1],q[1]);b[2]=Math.max(b[2],q[2]);b[3]=Math.max(b[3],q[3]);});
    return b;
  }
  // seçim sınama noktaları (oranlı, düz dizi): damga/şekil → merkez; çizgiler → noktalar + uzun parçalarda ara noktalar
  function secNok(st,en,es){
    var p=st.p,o=[],i;
    if(st.t==='d')return [p[0],p[1]];
    if(st.t==='g'&&p.length>=4)return [(p[0]+p[2])/2,(p[1]+p[3])/2];
    for(i=0;i<p.length;i+=2){
      o.push(p[i],p[i+1]);
      if(i+3<p.length){
        var dx=(p[i+2]-p[i])*en,dy=(p[i+3]-p[i+1])*es,n=Math.floor(Math.sqrt(dx*dx+dy*dy)/24);
        for(var k=1;k<=n;k++)o.push(p[i]+(p[i+2]-p[i])*k/(n+1),p[i+1]+(p[i+3]-p[i+1])*k/(n+1));
      }
    }
    return o;
  }
  function secSec(L,poly,en,es){
    return L.filter(function(st){
      if(!st.p||st.p.length<2)return false;
      var o=secNok(st,en,es),n=o.length/2,ic=0,i;
      for(i=0;i<o.length;i+=2)if(icinde(poly,[o[i],o[i+1]],en,es))ic++;
      var b=secBb(st,en/es),kucuk=Math.hypot((b[2]-b[0])*en,(b[3]-b[1])*es)<14;
      return kucuk?ic>0:ic/n>=.6;
    });
  }
  // çerçeve (tarayıcı pikseli): bb + SEC_PAD
  function secCerceve(){
    var r=SEC.s.el.getBoundingClientRect(),b=SEC.bb;
    return {x0:r.left+b[0]*r.width,y0:r.top+b[1]*r.height,x1:r.left+b[2]*r.width,y1:r.top+b[3]*r.height};
  }
  function secGoster(){
    var o=secOv();
    if(!SEC||!SEC.s.el||!SEC.s.el.isConnected||!CZ.acik){o.hidden=true;if(SEC&&!(SEC.s.el&&SEC.s.el.isConnected))SEC=null;return;}
    var kr=kaydir.getBoundingClientRect(),f=secCerceve(),P=SEC_PAD;
    o.hidden=false;
    o.style.cssText='left:'+kr.left+'px;top:'+kr.top+'px;width:'+kr.width+'px;height:'+kr.height+'px';
    var x0=f.x0-kr.left-P,y0=f.y0-kr.top-P,x1=f.x1-kr.left+P,y1=f.y1-kr.top+P;
    var cr=o.querySelector('.kt-sel-cr');cr.style.cssText='left:'+x0+'px;top:'+y0+'px;width:'+(x1-x0)+'px;height:'+(y1-y0)+'px';
    var hs=o.querySelectorAll('.kt-sel-h'),C=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]];
    for(var i=0;i<4;i++){hs[i].style.left=(C[i][0]-16)+'px';hs[i].style.top=(C[i][1]-16)+'px';}
    var pil=o.querySelector('.kt-sel-pil'),pw=pil.offsetWidth||170,ph=pil.offsetHeight||40;
    var pl=Math.max(4,Math.min(kr.width-pw-4,(x0+x1)/2-pw/2)),pt=y0-ph-10;
    if(pt<4)pt=Math.min(kr.height-ph-4,y1+10);
    pil.style.left=pl+'px';pil.style.top=pt+'px';
  }
  kaydir.addEventListener('scroll',function(){if(SEC)secGoster();},{passive:true});
  function secKur(g,s,list){
    var r=s.el.getBoundingClientRect();
    SEC={s:s,n:s.n,L:list,bb:secBbBirlesik(list,r.width/r.height)};
    secGoster();
  }
  // önizleme: seçili çizgilerin yerine çalışma kopyaları çizilir (kayıt değişmez)
  function secOnizle(g,c,wc){
    var cv=c.s.not;if(!cv||!SEC)return;
    var ctx=cv.getContext('2d'),W=cv.width,H=cv.height,L=notlar(g)[c.s.n]||[];
    ctx.clearRect(0,0,W,H);
    L.forEach(function(st){var i=SEC.L.indexOf(st);cizgi(ctx,i>=0?wc[i]:st,W,H);});
    SEC.bb=secBbBirlesik(wc,c.r.width/c.r.height);
    secGoster();
  }
  function sec4(x){return Math.round(x*1e4)/1e4;}
  // c.mod 'tasi': (a,b)=öteleme · 'buyut': (a,b)=sabit köşe (oranlı), k=ölçek
  function secDonustur(c){
    var r=c.r,mod=c.mod,a,b,k=1,dx=0,dy=0,o0=c.bb0;
    if(mod==='tasi'){
      dx=(c.px-c.ax)/r.width;dy=(c.py-c.ay)/r.height;
      dx=Math.max(.04-o0[2],Math.min(.96-o0[0],dx));dy=Math.max(.04-o0[3],Math.min(.96-o0[1],dy));
    }else{
      // sabit köşe A, tutulan köşe C0 (piksel); yeni ölçek = işaretçinin C0 yönündeki izdüşümü (oran bozulmaz)
      var vx=c.c0[0]-c.A[0],vy=c.c0[1]-c.A[1],ux=c.px-c.A[0],uy=c.py-c.A[1],vv=vx*vx+vy*vy||1;
      k=(ux*vx+uy*vy)/vv;
      var fw=Math.abs(vx),fh=Math.abs(vy),kmin=Math.max(.2,Math.min(1,20/Math.max(1,Math.min(fw,fh))));
      k=Math.max(kmin,Math.min(5,k));
    }
    var ax=(c.A?(c.A[0]-r.left)/r.width:0),ay=(c.A?(c.A[1]-r.top)/r.height:0);
    return {dx:dx,dy:dy,k:k,ax:ax,ay:ay,degisti:mod==='tasi'?(Math.abs(dx*r.width)>.5||Math.abs(dy*r.height)>.5):Math.abs(k-1)>.002,
      wc:c.orig.map(function(js){
        var st=JSON.parse(js),p=st.p,i;
        if(mod==='tasi'){for(i=0;i<p.length;i+=2){p[i]=sec4(p[i]+dx);p[i+1]=sec4(p[i+1]+dy);}}
        else{for(i=0;i<p.length;i+=2){p[i]=sec4(ax+(p[i]-ax)*k);p[i+1]=sec4(ay+(p[i+1]-ay)*k);}st.w=Math.round((st.w||0)*k*1e5)/1e5;}
        return st;
      })};
  }
  function secBasla(g,b,e){
    if(SEC&&SEC.s!==b.s)secTemizle();
    var tip=e.pointerType,r=b.r,c;
    if(SEC){
      var f=secCerceve(),P=SEC_PAD,X0=f.x0-P,Y0=f.y0-P,X1=f.x1+P,Y1=f.y1+P,C=[[X0,Y0],[X1,Y0],[X1,Y1],[X0,Y1]],U=[[f.x0,f.y0],[f.x1,f.y0],[f.x1,f.y1],[f.x0,f.y1]],h=-1,dm=24,i;
      for(i=0;i<4;i++){var d=Math.hypot(e.clientX-C[i][0],e.clientY-C[i][1]);if(d<dm){dm=d;h=i;}}
      var temel={id:e.pointerId,s:b.s,r:r,tip:tip,sec:true,raf:0,px:e.clientX,py:e.clientY,ax:e.clientX,ay:e.clientY,bb0:SEC.bb.slice(),orig:SEC.L.map(function(x){return JSON.stringify(x);}),snap:secSnap(notlar(g)[b.s.n]||[])};
      if(h>=0){temel.mod='buyut';temel.A=U[(h+2)%4];temel.c0=U[h];CZ.ciziyor=temel;return;}
      if(e.clientX>=X0&&e.clientX<=X1&&e.clientY>=Y0&&e.clientY<=Y1){temel.mod='tasi';CZ.ciziyor=temel;return;}
      secTemizle();
    }
    c={id:e.pointerId,s:b.s,r:r,tip:tip,sec:true,mod:'kement',raf:0,pts:[[e.clientX,e.clientY]],W:b.s.not.width,H:b.s.not.height};
    CZ.ciziyor=c;
  }
  function secKementCiz(c){
    if(!CZ.cv){CZ.cv=document.createElement('canvas');CZ.cv.className='kt-ust';}
    var ctx=ustKur(CZ.cv,c),kr=kaydir.getBoundingClientRect(),sx=CZ.cv.width/kr.width;
    c.cv=CZ.cv;c.ctx=ctx;
    ctx.setTransform(sx,0,0,sx,-kr.left*sx,-kr.top*sx);
    ctx.beginPath();c.pts.forEach(function(q,i){if(i)ctx.lineTo(q[0],q[1]);else ctx.moveTo(q[0],q[1]);});
    var tr=(getComputedStyle(document.documentElement).getPropertyValue('--m-1e3bd6-rgb')||'46,123,224').trim();   // kement tema renginde
    ctx.closePath();ctx.fillStyle='rgba('+tr+',.10)';ctx.fill();
    ctx.setLineDash([8,6]);ctx.lineWidth=2;ctx.lineJoin='round';ctx.strokeStyle='rgb('+tr+')';ctx.stroke();
  }
  function secHareket(g,c,L){
    var son=L[L.length-1];
    if(c.mod==='kement'){
      L.forEach(function(v){var q=c.pts[c.pts.length-1];if(Math.abs(v.clientX-q[0])+Math.abs(v.clientY-q[1])>=2)c.pts.push([v.clientX,v.clientY]);});
    }else{c.px=son.clientX;c.py=son.clientY;}
    if(c.raf)return;
    c.raf=requestAnimationFrame(function(){
      c.raf=0;if(CZ.ciziyor!==c||!SEC&&c.mod!=='kement')return;
      if(c.mod==='kement')secKementCiz(c);else secOnizle(g,c,secDonustur(c).wc);
    });
  }
  function secBirak(g,c,e){
    var iptal=e.type==='pointercancel';
    if(c.mod==='kement'){
      canliKaldir(c);
      if(iptal||c.pts.length<3){return;}
      var r=c.r,poly=[];c.pts.forEach(function(q){poly.push((q[0]-r.left)/r.width,(q[1]-r.top)/r.height);});
      var xs=c.pts.map(function(q){return q[0];}),ys=c.pts.map(function(q){return q[1];});
      if((Math.max.apply(null,xs)-Math.min.apply(null,xs))<10||(Math.max.apply(null,ys)-Math.min.apply(null,ys))<10)return;
      var sec=secSec(notlar(g)[c.s.n]||[],poly,r.width,r.height);
      if(sec.length)secKur(g,c.s,sec);else secTemizle();
      return;
    }
    if(!SEC){notCiz(g,c.s);return;}
    if(!iptal){c.px=e.clientX;c.py=e.clientY;}
    var d=secDonustur(c);
    if(iptal||!d.degisti){notCiz(g,c.s);if(SEC)SEC.bb=c.bb0;secGoster();return;}
    SEC.L.forEach(function(st,i){var k,v=d.wc[i];for(k in st)delete st[k];for(k in v)st[k]=v[k];});
    CZ.geri.push({tur:'sec',n:c.s.n,snap:c.snap});
    SEC.bb=secBbBirlesik(SEC.L,c.r.width/c.r.height);
    notCiz(g,c.s);notYaz(g);secGoster();
  }
  function secKopya(){
    var g=G;if(!g||!SEC)return;
    var s=SEC.s,r=s.el.getBoundingClientRect(),L=notlar(g)[SEC.n]||(notlar(g)[SEC.n]=[]);
    var sn=secSnap(L),dx=.03,dy=.03*r.width/r.height,b=SEC.bb;
    if(b[2]+dx>.99)dx=-dx;if(b[3]+dy>.99)dy=-dy;
    var yeni=SEC.L.map(function(st){
      var k=JSON.parse(JSON.stringify(st));
      for(var i=0;i<k.p.length;i+=2){k.p[i]=sec4(k.p[i]+dx);k.p[i+1]=sec4(k.p[i+1]+dy);}
      L.push(k);return k;
    });
    CZ.geri.push({tur:'sec',n:SEC.n,snap:sn});
    SEC.L=yeni;SEC.bb=secBbBirlesik(yeni,r.width/r.height);
    notCiz(g,s);notYaz(g);secGoster();
  }
  function secSil(){
    var g=G;if(!g||!SEC)return;
    var s=SEC.s,L=notlar(g)[SEC.n]||[],sn=secSnap(L),sil=SEC.L,n=SEC.n;
    for(var i=L.length-1;i>=0;i--)if(sil.indexOf(L[i])>=0)L.splice(i,1);
    CZ.geri.push({tur:'sec',n:n,snap:sn});
    secTemizle();notCiz(g,s);notYaz(g);
  }
  function kaydirParmak(){
    var ids=Object.keys(CZ.parmak);if(!ids.length)return null;
    var x=0,y=0;ids.forEach(function(k){x+=CZ.parmak[k].x;y+=CZ.parmak[k].y;});return {x:x/ids.length,y:y/ids.length,n:ids.length};
  }
  // uç genişliği: standart = basınca hafif duyarlı; dolma = 45° kesik uç (yöne göre ince-kalın) + basınç
  function ucGen(tip,e,dolma){
    var pr=tip==='pen'&&e.pressure>0?Math.min(1,e.pressure*1.5):.6;
    return dolma?(.75+.5*pr)*.8:(.6+.7*pr);
  }
  function baski(e){var pr=e.pressure>0?e.pressure:.5;pr=Math.min(1,pr*1.5);return .35+1.15*Math.pow(pr,.8);}
  kaydir.addEventListener('contextmenu',function(e){if(CZ.acik)e.preventDefault();});
  kaydir.addEventListener('pointerdown',function(e){
    var g=G;if(!CZ.acik||!g||g.ndBusy)return;
    if(e.target&&e.target.closest&&e.target.closest('.nd-bas'))return;   // konu başlığı satırı: çizgi başlatmaz
    if(CZ.fly){CZ.fly=false;$('kt-ciz-fly').hidden=true;}
    var c0=CZ.ciziyor;
    if(e.pointerType==='pen'){
      if(!CZ.kalemVar){CZ.kalemVar=true;ipucuYaz();}
      pnIptal();
      CZ.parmak={};CZ.kay=null; // kalem inince bekleyen avuç/parmak izleri atılır
      if(c0&&c0.id!==e.pointerId){cancelAnimationFrame(c0.raf);CZ.ciziyor=null;canliKaldir(c0);notCiz(g,c0.s);}
    }
    // kalemle yazarken (ve hemen sonrasında) gelen dokunuşlar avuçtur: yok say
    if(e.pointerType==='touch'&&((c0&&c0.tip==='pen')||Date.now()-CZ.penT<350)){if(e.cancelable)e.preventDefault();return;}
    if(e.pointerType==='touch'&&CZ.kalemVar&&Math.max(e.width||0,e.height||0)>44){if(e.cancelable)e.preventDefault();return;}   // geniş temas = avuç
    var parmakla=e.pointerType==='touch'&&(CZ.kalemVar||Object.keys(CZ.parmak).length>0);
    if(e.pointerType==='touch'){CZ.parmak[e.pointerId]={x:e.clientX,y:e.clientY};}
    if(parmakla||(e.pointerType==='touch'&&Object.keys(CZ.parmak).length>1)){
      if(CZ.ciziyor&&CZ.ciziyor.id!==e.pointerId){var cs=CZ.ciziyor;CZ.ciziyor=null;cancelAnimationFrame(cs.raf);canliKaldir(cs);notCiz(g,cs.s);}
      CZ.kay=kaydirParmak();return;
    }
    var b=sayfaBul(g,e.clientX,e.clientY);if(!b||!b.s.not)return;
    e.preventDefault();try{kaydir.setPointerCapture(e.pointerId);}catch(x){}
    var t=CZ.arac,tip=e.pointerType;
    if(tip==='pen')CZ.penT=Date.now();
    if(t==='s'){CZ.ciziyor={id:e.pointerId,s:b.s,r:b.r,silgi:true,tip:tip};notSil(g,b,[e]);return;}
    if(t==='e'){secBasla(g,b,e);return;}
    var q=nokta(b,e),st={t:t,r:CZ.renk[t],w:kalinlik(t),p:q.slice()};
    if(t==='d')st.d=CZ.damga;
    if(t==='g')st.g=AYAR.sekil;
    if(t==='b')st.o=AYAR.dolu;
    var dolma=t==='k'&&AYAR.uc==='d';if(dolma)st.u='d';
    var pen=t==='k'&&(tip==='pen'||dolma),qs=pen?ucGen(tip,e,dolma):1;
    if(pen)st.q=[Math.round(qs*100)/100];
    CZ.ciziyor={id:e.pointerId,s:b.s,r:b.r,st:st,tip:tip,pen:pen,qs:qs,di:1,raf:0,ax:e.clientX,ay:e.clientY,boy:false};
    canliKur(CZ.ciziyor);
  });

  // canlı katman: sayfa boyutunda değil, yalnız görünen alan boyutunda (zumda bile küçük kalır → hızlı)
  function ustKur(cv,c){
    var kr=kaydir.getBoundingClientRect(),dpr=Math.min(window.devicePixelRatio||1,2);
    var pw=Math.max(1,Math.round(kr.width*dpr)),ph=Math.max(1,Math.round(kr.height*dpr));
    if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph;}
    cv.style.cssText='position:fixed;left:'+kr.left+'px;top:'+kr.top+'px;width:'+kr.width+'px;height:'+kr.height+'px;pointer-events:none;z-index:2';
    if(cv.parentNode!==kaydir.parentNode||cv.previousSibling!==kaydir)kaydir.parentNode.insertBefore(cv,kaydir.nextSibling);
    var ctx=cv.getContext('2d');ctx.setTransform(1,0,0,1,0,0);ctx.setLineDash([]);   // kement kesikli çizgisi canlı kaleme bulaşmasın
    ctx.clearRect(0,0,pw,ph);
    // sayfa tuvali koordinatları (0..W) → görünen alan pikseli: mevcut çizim kodu değişmeden çalışır
    var sx=pw/kr.width,k=c.r.width*sx/c.W;
    ctx.setTransform(k,0,0,k,(c.r.left-kr.left)*sx,(c.r.top-kr.top)*sx);
    return ctx;
  }
  // Ink API: kalemin ucunu tarayıcı yerine işletim sistemi çizer (destek yoksa hiçbir şey yapmaz)
  function inkHazirla(el){
    if(CZ.inkEl===el)return;
    CZ.inkEl=el;CZ.ink=null;
    try{
      if(!navigator.ink||!navigator.ink.requestPresenter)return;
      navigator.ink.requestPresenter({presentationArea:el}).then(function(pr){if(CZ.inkEl===el)CZ.ink=pr;}).catch(function(){});
    }catch(x){}
  }
  function inkIz(c,e){
    var pr=CZ.ink;if(!pr||!c.pen||CZ.inkEl!==c.cv2)return false;
    try{pr.updateInkTrailStartPoint(e,{color:c.st.r,diameter:Math.max(1,c.st.w*c.r.width*c.qs)});return true;}catch(x){return false;}
  }
  function temizle(ctx){if(!ctx)return;ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,ctx.canvas.width,ctx.canvas.height);ctx.restore();}
  function canliKur(c){
    var s=c.s;c.W=s.not.width;c.H=s.not.height;
    if(!CZ.cv){CZ.cv=document.createElement('canvas');CZ.cv.className='kt-ust';}
    var ctx=ustKur(CZ.cv,c);c.cv=CZ.cv;c.ctx=ctx;var W=c.W,H=c.H;
    if(c.st.t==='k'){ // kuyruk katmanı: çizginin ucu + kalemin tahmini yönü, her harekette silinip yeniden çizilir
      if(!CZ.cv2){CZ.cv2=document.createElement('canvas');CZ.cv2.className='kt-ust';}
      c.ctx2=ustKur(CZ.cv2,c);c.cv2=CZ.cv2;c.kb=null;c.pr=null;
      if(c.pen)inkHazirla(CZ.cv2);
    }
    ctx.lineCap=c.st.t==='f'?'butt':'round';ctx.lineJoin='round';ctx.strokeStyle=c.st.r;ctx.fillStyle=c.st.r;ctx.lineWidth=Math.max(1,c.st.w*W);
    if(c.st.t==='k'){var p=c.st.p;ctx.lineWidth=Math.max(1,c.st.w*W*c.qs);ctx.beginPath();ctx.moveTo(p[0]*W,p[1]*H);ctx.lineTo(p[0]*W+.1,p[1]*H);ctx.stroke();}
    else if(c.st.t==='d')canliCiz(c);
  }
  function canliKaldir(c){if(c&&c.cv){temizle(c.ctx);c.cv=null;c.ctx=null;}if(c&&c.cv2){temizle(c.ctx2);c.cv2=null;c.ctx2=null;}}
  function plan(c){if(c.raf)return;c.raf=requestAnimationFrame(function(){c.raf=0;canliCiz(c);});}
  // rAF başına bir kez: yalnız yeni parçalar çizilir
  function canliCiz(c){
    var ctx=c.ctx;if(!ctx)return;
    var st=c.st,t=st.t,p=st.p,W=c.W,H=c.H;
    if(c.duz){temizle(ctx);if(c.ctx2){temizle(c.ctx2);c.kb=null;}cizgi(ctx,st,W,H,true);return;}
    if(t==='d'||t==='c'||t==='f'||t==='g'){temizle(ctx);ctx.lineCap=t==='f'?'butt':'round';ctx.lineJoin='round';ctx.strokeStyle=st.r;ctx.fillStyle=st.r;cizgi(ctx,st,W,H,true);return;}
    var n=p.length/2;
    ctx.lineWidth=Math.max(1,st.w*W);
    while(c.di<=n-2){parca(ctx,p,st.q,c.di,W,H,st.w);c.di++;}
    if(c.ctx2)kuyruk(c);
  }
  // kalıcı eğri son iki noktanın ortasında biter; ucu gerçek son noktaya ve tahmini yöne kadar uzat (gecikme hissi gider)
  function kuyruk(c){
    var x=c.ctx2,p=c.st.p,n=p.length/2,W=c.W,H=c.H;
    if(c.kb){x.clearRect(c.kb[0],c.kb[1],c.kb[2],c.kb[3]);c.kb=null;}
    if(n<2)return;
    var w=Math.max(1,c.st.w*W*(c.pen?c.qs:1)),ax=(p[2*n-4]+p[2*n-2])/2*W,ay=(p[2*n-3]+p[2*n-1])/2*H;
    var xs=[ax],ys=[ay];
    x.lineCap='round';x.lineJoin='round';x.strokeStyle=c.st.r;x.lineWidth=w;
    x.beginPath();x.moveTo(ax,ay);
    var lx=p[2*n-2]*W,ly=p[2*n-1]*H;x.lineTo(lx,ly);xs.push(lx);ys.push(ly);
    var P=c.pr||[];for(var i=0;i<P.length;i++){var qx=P[i][0]*W,qy=P[i][1]*H;x.lineTo(qx,qy);xs.push(qx);ys.push(qy);}
    x.stroke();
    var x0=Math.min.apply(null,xs)-w-2,y0=Math.min.apply(null,ys)-w-2,x1=Math.max.apply(null,xs)+w+2,y1=Math.max.apply(null,ys)+w+2;
    c.kb=[x0,y0,x1-x0,y1-y0];
  }
  function ekleNokta(c,ev){
    var r=c.r,p=c.st.p,x=(ev.clientX-r.left)/r.width,y=(ev.clientY-r.top)/r.height;
    var lx=p[p.length-2],ly=p[p.length-1];
    if(Math.abs((x-lx)*r.width)+Math.abs((y-ly)*r.height)<0.5)return false;
    p.push(Math.round(x*1e4)/1e4,Math.round(y*1e4)/1e4);
    if(c.pen){
      var pr=c.tip==='pen'&&ev.pressure>0?Math.min(1,ev.pressure*1.5):.6,hedef;
      if(c.st.u==='d'){var a=Math.atan2((y-ly)*r.height,(x-lx)*r.width);hedef=(.3+1.15*Math.abs(Math.sin(a+Math.PI/4)))*(.75+.5*pr);}
      else hedef=.6+.7*pr;
      c.qs=c.qs*(c.st.u==='d'?.6:.45)+hedef*(c.st.u==='d'?.4:.55);c.st.q.push(Math.round(c.qs*100)/100);
    }
    return true;
  }
  // v282: kalemle çizerken uç bir an (≈0,5 sn) durursa ve çizgi kabaca düzse, cetvelle çekilmiş düz çizgiye dönüşür;
  // kalem kalkana kadar ucu oynatarak boy/yön ayarlanır (yataya, dikeye ve 45°'ye yakınken oraya yapışır)
  function duzUc(c,q){
    var r=c.r,A=[c.st.p[0],c.st.p[1]],dx=(q[0]-A[0])*r.width,dy=(q[1]-A[1])*r.height,L=Math.sqrt(dx*dx+dy*dy);
    if(L>0){var an=Math.atan2(dy,dx),st=Math.PI/4,yk=Math.round(an/st)*st;if(Math.abs(an-yk)<.07){dx=Math.cos(yk)*L;dy=Math.sin(yk)*L;}}
    c.st.p=[A[0],A[1],Math.round((A[0]+dx/r.width)*1e4)/1e4,Math.round((A[1]+dy/r.height)*1e4)/1e4];
  }
  function duzDene(c){
    if(CZ.ciziyor!==c||c.duz||c.st.t!=='k')return;
    var p=c.st.p,n=p.length/2,r=c.r;if(n<4)return;
    var ax=p[0]*r.width,ay=p[1]*r.height,zx=p[p.length-2]*r.width,zy=p[p.length-1]*r.height,vx=zx-ax,vy=zy-ay,L=Math.sqrt(vx*vx+vy*vy);
    if(L<40)return;
    var md=0,yl=0,px=ax,py=ay;
    for(var i=2;i<p.length;i+=2){var x=p[i]*r.width,y=p[i+1]*r.height;md=Math.max(md,Math.abs((x-ax)*vy-(y-ay)*vx)/L);yl+=Math.sqrt((x-px)*(x-px)+(y-py)*(y-py));px=x;py=y;}
    if(md>Math.max(6,L*.06)||yl>L*1.2)return;
    c.duz=true;c.ink=null;c.pr=[];
    if(c.st.q&&c.st.q.length){var t=0;c.st.q.forEach(function(v){t+=v;});c.st.w=Math.round(c.st.w*(t/c.st.q.length)*1e5)/1e5;delete c.st.q;}
    delete c.st.u;
    duzUc(c,[p[p.length-2],p[p.length-1]]);
    try{if(navigator.vibrate)navigator.vibrate(12);}catch(x){}
    canliCiz(c);
  }
  function duzIzle(c,ev){
    var d=c.dA?Math.abs(ev.clientX-c.dA[0])+Math.abs(ev.clientY-c.dA[1]):99;
    if(d>4){c.dA=[ev.clientX,ev.clientY];clearTimeout(c.dT);c.dT=setTimeout(function(){duzDene(c);},550);}
  }
  function hareket(e){
    var g=G,c=CZ.ciziyor;if(!g||!c||c.id!==e.pointerId)return;
    if(e.cancelable)e.preventDefault();
    var L=(e.getCoalescedEvents&&e.getCoalescedEvents())||[];if(!L.length)L=[e];
    if(c.tip==='pen')CZ.penT=Date.now();
    if(c.silgi){notSil(g,{s:c.s,r:c.r},L);return;}
    if(c.sec){secHareket(g,c,L);return;}
    var r=c.r,t=c.st.t,p=c.st.p,son=L[L.length-1];
    if(t==='g'){
      var gx=son.clientX-c.ax,gy=son.clientY-c.ay;
      if(!c.boy&&Math.max(Math.abs(gx),Math.abs(gy))<8)return;
      c.boy=true;
      if(SEKIL.oran&&SEKIL.oran[c.st.g]){var o=SEKIL.oran[c.st.g],m2=Math.max(Math.abs(gx),Math.abs(gy)/o);gx=(gx<0?-1:1)*m2;gy=(gy<0?-1:1)*m2*o;}
      else if(SEKIL.kareMi&&SEKIL.kareMi[c.st.g]){var m=Math.max(Math.abs(gx),Math.abs(gy));gx=(gx<0?-1:1)*m;gy=(gy<0?-1:1)*m;}
      c.st.p=[Math.round((c.ax-r.left)/r.width*1e4)/1e4,Math.round((c.ay-r.top)/r.height*1e4)/1e4,Math.round((c.ax+gx-r.left)/r.width*1e4)/1e4,Math.round((c.ay+gy-r.top)/r.height*1e4)/1e4];
      canliCiz(c);return;
    }
    if(t==='d'){
      // damga: çapa köşesi + sürükleme = o boyda kare (her yöne); kısa dokunuş = varsayılan boy
      var ddx=son.clientX-c.ax,ddy=son.clientY-c.ay,big=Math.max(Math.abs(ddx),Math.abs(ddy));
      if(!c.boy&&big<8)return;
      c.boy=true;
      var sz=Math.max(.05*r.width,Math.min(.6*r.width,big)),sx=ddx<0?-1:1,sy=ddy<0?-1:1;
      c.st.w=Math.round(sz/r.width*1e4)/1e4;
      c.st.p=[Math.round((c.ax+sx*sz/2-r.left)/r.width*1e4)/1e4,Math.round((c.ay+sy*sz/2-r.top)/r.height*1e4)/1e4];
      canliCiz(c);return;
    }
    if(t==='c'||t==='f'){
      var q=[(son.clientX-r.left)/r.width,(son.clientY-r.top)/r.height];
      var dx=(q[0]-p[0])*r.width,dy=(q[1]-p[1])*r.height;
      c.st.p=[p[0],p[1],Math.round(q[0]*1e4)/1e4,Math.abs(dy)<Math.max(10,Math.abs(dx)*.12)?p[1]:Math.round(q[1]*1e4)/1e4];
      canliCiz(c);return;
    }
    if(t==='k'&&c.duz){duzUc(c,[(son.clientX-r.left)/r.width,(son.clientY-r.top)/r.height]);canliCiz(c);return;}
    var yeni=false;for(var i=0;i<L.length;i++)if(ekleNokta(c,L[i]))yeni=true;
    if(t==='k')duzIzle(c,son);
    if(c.ctx2){
      var PE=c.ink?[]:(e.getPredictedEvents&&e.getPredictedEvents())||[];
      c.pr=PE.slice(0,3).map(function(v){return [(v.clientX-r.left)/r.width,(v.clientY-r.top)/r.height];});
      yeni=true;
    }
    if(yeni)canliCiz(c);
    if(c.ctx2)c.ink=inkIz(c,e);
  }
  ['pointermove','pointerover','pointerenter'].forEach(function(n){kaydir.addEventListener(n,function(e){if(e.pointerType==='pen')CZ.penT=Date.now();});});   // kalem havadayken de izle (avuç reddi)
  kaydir.addEventListener('pointermove',function(e){
    var g=G;if(!CZ.acik||!g)return;
    if(e.pointerType==='touch'&&CZ.parmak[e.pointerId]){
      CZ.parmak[e.pointerId]={x:e.clientX,y:e.clientY};
      if(!CZ.ciziyor||CZ.ciziyor.id!==e.pointerId){
        var k=kaydirParmak();if(!PN&&CZ.kay&&k&&k.n===CZ.kay.n){kaydir.scrollLeft-=k.x-CZ.kay.x;kaydir.scrollTop-=k.y-CZ.kay.y;}   // zum sürerken kaydırmayı zum yapar
        CZ.kay=k;return;
      }
    }
    hareket(e);
  });
  function birak(e){
    var g=G;
    if(CZ.parmak[e.pointerId]){delete CZ.parmak[e.pointerId];CZ.kay=kaydirParmak();}
    var c=CZ.ciziyor;if(!c||c.id!==e.pointerId||!g)return;
    CZ.ciziyor=null;cancelAnimationFrame(c.raf);c.raf=0;
    if(c.tip==='pen')CZ.penT=Date.now();
    if(c.silgi)return;
    if(c.sec){secBirak(g,c,e);return;}
    clearTimeout(c.dT);
    var st=c.st,t=st.t,iptal=e.type==='pointercancel';
    if(iptal&&!(t==='k'&&st.p.length>=4)){canliKaldir(c);return;}
    if(!iptal&&(t==='k'||t==='b')){if(c.duz)duzUc(c,[(e.clientX-c.r.left)/c.r.width,(e.clientY-c.r.top)/c.r.height]);else ekleNokta(c,e);}
    if(t==='b'){
      var xs=[],ys=[];for(var i=0;i<st.p.length;i+=2){xs.push(st.p[i]);ys.push(st.p[i+1]);}
      var gen=(Math.max.apply(null,xs)-Math.min.apply(null,xs))*c.r.width,yuk=(Math.max.apply(null,ys)-Math.min.apply(null,ys))*c.r.height;
      if(st.p.length<6||gen<12||yuk<12){canliKaldir(c);if(!iptal)boyaDokun(g,c,st);return;}
    }
    if(t==='g'){
      if(iptal){canliKaldir(c);return;}
      if(!c.boy){var hw=.09,hh=hw*c.r.width/c.r.height,cx=st.p[0],cy=st.p[1];st.p=[Math.round((cx-hw)*1e4)/1e4,Math.round((cy-hh)*1e4)/1e4,Math.round((cx+hw)*1e4)/1e4,Math.round((cy+hh)*1e4)/1e4];}
    }
    var L=notlar(g)[c.s.n]=notlar(g)[c.s.n]||[];
    L.push(st);CZ.geri.push({tur:'ekle',n:c.s.n,st:st});
    // aynı karede: kalıcı tuvale yalnız bu çizgi, canlı tuval temizlenir (titreme/sıçrama yok)
    var nc=c.s.not;
    if(nc&&nc.width===c.W&&nc.height===c.H)cizgi(nc.getContext('2d'),st,nc.width,nc.height);else notCiz(g,c.s);
    canliKaldir(c);notYaz(g);
  }
  // boya: kapalı bir çizginin / şeklin içine dokununca o şeklin içini doldur
  function kapali(st,en,es){
    if(st.t==='g'&&st.p.length>=4&&typeof SEKIL!=='undefined'){
      var k=SEKIL.kontur(st.g,st.p[0]*en,st.p[1]*es,st.p[2]*en,st.p[3]*es)||[];
      return k.map(function(v,i){return Math.round(v/(i%2?es:en)*1e4)/1e4;});
    }
    if(st.t!=='k'&&st.t!=='b')return null;
    var p=st.p;if(!p||p.length<12)return null;
    var x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(var i=0;i<p.length;i+=2){x0=Math.min(x0,p[i]*en);x1=Math.max(x1,p[i]*en);y0=Math.min(y0,p[i+1]*es);y1=Math.max(y1,p[i+1]*es);}
    var cap=Math.hypot(x1-x0,y1-y0);if(cap<16)return null;
    // uçlar birbirine yakınsa kapalı say (çizginin sonu başına değmese de)
    var dx=(p[0]-p[p.length-2])*en,dy=(p[1]-p[p.length-1])*es;
    return Math.hypot(dx,dy)<=Math.max(24,cap*.2)?p.slice():null;
  }
  function alan(p,en,es){var a=0;for(var i=0,j=p.length-2;i<p.length;j=i,i+=2)a+=(p[j]*en)*(p[i+1]*es)-(p[i]*en)*(p[j+1]*es);return Math.abs(a/2);}
  function boyaDokun(g,c,st){
    var L=notlar(g)[c.s.n]||[],en=c.r.width,es=c.r.height,q=[st.p[0],st.p[1]],bul=-1,poly=null,enk=1e18;
    for(var i=0;i<L.length;i++){
      if(L[i].t==='b'&&L[i].y)continue;
      var k=kapali(L[i],en,es);if(!k||k.length<6||!icinde(k,q,en,es))continue;
      var a=alan(k,en,es);if(a<enk){enk=a;bul=i;poly=k;}
    }
    if(bul<0){ipucuGoster('Önce kalemle kapalı bir şekil çiz, sonra içine dokun');return;}
    var yeni={t:'b',r:st.r,w:st.w,p:poly,o:AYAR.dolu,y:1};
    // dolgu, şeklin çizgisinin altına girer: çizgi üstte kalır
    L.splice(bul,0,yeni);notlar(g)[c.s.n]=L;CZ.geri.push({tur:'ekle',n:c.s.n,st:yeni});
    notCiz(g,c.s);notYaz(g);
  }
  kaydir.addEventListener('pointerup',birak);
  kaydir.addEventListener('pointercancel',birak);

  // ---------- çizimli dışa aktarma: PDF (notlu sayfalar / tümü), bu sayfa JPG, fotoğraf PNG/JPG ----------
  function notSay(m){var o=m&&m.not,b=m&&m.baslik,u={},k;if(o&&typeof o==='object')for(k in o)if(o[k]&&o[k].length)u[k]=1;if(b&&typeof b==='object')for(k in b)if(b[k])u[k]=1;return Object.keys(u).length;}
  var DS=null,DS_TUM_SINIR=150;
  // defter: en son dolu sayfa (yazı ya da başlık)
  function ndSon(m){var o=m&&m.not||{},b=m&&m.baslik||{},n;for(n=ND_SAYFA;n>=1;n--)if((o[n]&&o[n].length)||b[n])return n;return 0;}
  function dsAc(m,g){
    DS={m:m,g:g,dosya:null,calis:false,iptal:false};
    var ns=notSay(m),nb=m.tip==='not',pdf=!nb&&m.tur==='pdf';
    $('kt-ds-ad').textContent=m.ad+(nb?(ns?' · '+ns+' sayfa dolu':' · henüz yazı yok'):ns?(pdf?' · '+ns+' sayfada not var':' · çizimli'):' · henüz çizim yok');
    ['notlu','tum','resim'].forEach(function(k){$('kt-ds-'+k).hidden=!pdf;});
    ['png','jpg'].forEach(function(k){$('kt-ds-'+k).hidden=pdf||nb;});
    ['nbu','nar','ntum'].forEach(function(k){$('kt-ds-'+k).hidden=!nb;});
    $('kt-ds-arf').hidden=true;
    if(nb){
      var son=ndSon(m),cur=g&&g.ndS?g.ndS.n:Math.max(1,Math.min(ND_SAYFA,parseInt(m.sayfa,10)||1));
      $('kt-ds-nbu').textContent='Bu sayfa · PDF (s. '+cur+')';
      $('kt-ds-ntum').disabled=!son;$('kt-ds-ntum').textContent=son?'Bütün defter · PDF ('+son+' sayfa)':'Bütün defter · PDF (defter boş)';
      $('kt-ds-a1').value=cur;$('kt-ds-a2').value=Math.max(cur,son);
    }
    $('kt-ds-notlu').disabled=!ns;$('kt-ds-notlu').textContent='Notlu sayfalar · PDF'+(ns?' ('+ns+' sayfa)':'');
    $('kt-ds-sec').hidden=false;$('kt-ds-is').hidden=true;$('kt-ds-hazir').hidden=true;
    $('kt-ds').hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-ds',function(){dsKapat(true);});
  }
  function dsKapat(geriden){
    if($('kt-ds').hidden)return;$('kt-ds').hidden=true;if(DS)DS.iptal=true;DS=null;
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-ds');
  }
  $('kt-ds').addEventListener('click',function(e){if(e.target.getAttribute('data-kapat'))dsKapat();});
  $('kt-ds-ac').addEventListener('click',function(){
    var g=G;if(!g)return;
    if(CZ.acik){cizKapat(false);setTimeout(function(){if(G===g)dsAc(g.m,g);},350);}else dsAc(g.m,g);
  });
  $('kt-ds-sec').addEventListener('click',function(e){var b=e.target.closest('[data-s]');if(!b||b.disabled||!DS||DS.calis)return;
    var t=b.getAttribute('data-s');
    if(t==='nd-ar'){$('kt-ds-arf').hidden=!$('kt-ds-arf').hidden;return;}
    if(t==='nd-bu'){var c=DS.g&&DS.g.ndS?DS.g.ndS.n:1;ndDsUret(DS,c,c);return;}
    if(t==='nd-tum'){ndDsUret(DS,1,ndSon(DS.m),true);return;}
    dsUret(DS,t);});
  $('kt-ds-ar-ok').addEventListener('click',function(){
    var d=DS;if(!d||d.calis)return;
    var a=parseInt($('kt-ds-a1').value,10),b=parseInt($('kt-ds-a2').value,10);
    if(isNaN(a)||isNaN(b)){bildir('Başlangıç ve bitiş sayfasını yaz.',true);return;}
    a=Math.max(1,Math.min(ND_SAYFA,a));b=Math.max(1,Math.min(ND_SAYFA,b));
    $('kt-ds-a1').value=a;$('kt-ds-a2').value=b;
    if(a>b){bildir('Başlangıç, bitişten büyük olamaz.',true);return;}
    ndDsUret(d,a,b);
  });
  function dsDurum(t,o){$('kt-ds-durum').textContent=t;if(o!=null)$('kt-ds-dolu').style.width=Math.round(o*100)+'%';}
  function filigran(ctx,W,H){
    var f=Math.max(11,Math.round(W*.016));
    ctx.save();ctx.font='600 '+f+'px system-ui, sans-serif';ctx.textAlign='right';ctx.textBaseline='bottom';
    ctx.fillStyle='rgba(255,255,255,.85)';var t='MF Odak · mustafaktoriyel.com',w=ctx.measureText(t).width;
    ctx.fillRect(W-w-f*1.4,H-f*2.1,w+f*1.0,f*1.6);
    ctx.fillStyle='rgba(255,122,26,.95)';ctx.fillText(t,W-f*.9,H-f*.65);ctx.restore();
  }
  function blobYap(c,tip,kal){return new Promise(function(ok){c.toBlob(ok,tip,kal);});}
  // dışa aktarırken çizimler, görüntüleyicideki gibi ayrı saydam katmanda çizilip resmin üstüne konur.
  // (Fosforlu/boya 'multiply' ile doğrudan resmin üstüne çizilince koyu zeminde kararıp siyahımsı çıkıyordu.)
  function notlariBas(ctx,notL,W,H){
    if(!notL||!notL.length)return;
    var cok=notL.some(function(st){return st.t==='f'||(st.t==='b'&&st.o===0);});
    if(!cok){notL.forEach(function(st){cizgi(ctx,st,W,H);});return;}
    var k=null;try{k=document.createElement('canvas');k.width=W;k.height=H;var kx=k.getContext('2d');if(!kx)throw 0;
      notL.forEach(function(st){cizgi(kx,st,W,H);});ctx.drawImage(k,0,0);}
    catch(e){notL.forEach(function(st){cizgi(ctx,st,W,H,true);});}   // bellek yetmezse: katmansız, karartmadan
    if(k){k.width=k.height=0;}
  }
  async function sayfaResmi(pdf,n,notL){
    var page=await pdf.getPage(n),v1=page.getViewport({scale:1});
    var olcek=Math.min(2.2,1700/Math.max(v1.width,1));if(v1.width*v1.height*olcek*olcek>6e6)olcek=Math.sqrt(6e6/(v1.width*v1.height));
    var vp=page.getViewport({scale:olcek}),c=document.createElement('canvas');
    c.width=Math.max(1,Math.floor(vp.width));c.height=Math.max(1,Math.floor(vp.height));
    var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,c.width,c.height);
    await page.render({canvasContext:ctx,viewport:vp}).promise;
    notlariBas(ctx,notL,c.width,c.height);
    filigran(ctx,c.width,c.height);
    try{page.cleanup();}catch(e){}
    var b=await blobYap(c,'image/jpeg',.86);
    var r={pw:c.width,ph:c.height,w:v1.width,h:v1.height,jpg:new Uint8Array(await b.arrayBuffer()),blob:b};
    c.width=c.height=0;return r;
  }
  // fotoğraf: kendi çözünürlüğünde (en çok ~16 MP) çizimlerle birlikte PNG / JPG
  async function fotoResmi(d,tur){
    var blob=await blobOku(d.m.id);if(!blob)throw new Error('yok');
    var url=URL.createObjectURL(blob);
    try{
      var im=await new Promise(function(ok,hata){var i=new Image();i.onload=function(){ok(i);};i.onerror=function(){hata(new Error('resim'));};i.src=url;});
      var w=im.naturalWidth,h=im.naturalHeight,k=Math.min(1,4096/Math.max(w,h));if(w*h*k*k>16e6)k=Math.sqrt(16e6/(w*h));
      var c=document.createElement('canvas');c.width=Math.max(1,Math.round(w*k));c.height=Math.max(1,Math.round(h*k));
      var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,c.width,c.height);ctx.drawImage(im,0,0,c.width,c.height);
      var notL=(d.m.not&&d.m.not[1])||[];
      notlariBas(ctx,notL,c.width,c.height);
      var b=await blobYap(c,tur==='png'?'image/png':'image/jpeg',.92);c.width=c.height=0;
      if(!b)throw new Error('uretim');return b;
    }finally{URL.revokeObjectURL(url);}
  }
  function pdfYap(sayfalar){
    var enc=new TextEncoder(),par=[],off=[],boy=0;
    function yaz(x){var u=typeof x==='string'?enc.encode(x):x;par.push(u);boy+=u.length;}
    function obj(i,f){off[i]=boy;yaz(i+' 0 obj\n');f();yaz('\nendobj\n');}
    var n=sayfalar.length,kids=[];
    for(var i=0;i<n;i++)kids.push((3+i*3)+' 0 R');
    yaz('%PDF-1.4\n%\xE2\xE3\xCF\xD3\n');
    obj(1,function(){yaz('<< /Type /Catalog /Pages 2 0 R >>');});
    obj(2,function(){yaz('<< /Type /Pages /Count '+n+' /Kids ['+kids.join(' ')+'] >>');});
    sayfalar.forEach(function(s,i){
      var p=3+i*3,w=s.w.toFixed(2),h=s.h.toFixed(2),ic_='q '+w+' 0 0 '+h+' 0 0 cm /Im0 Do Q';
      obj(p,function(){yaz('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+w+' '+h+'] /Resources << /XObject << /Im0 '+(p+2)+' 0 R >> >> /Contents '+(p+1)+' 0 R >>');});
      obj(p+1,function(){yaz('<< /Length '+ic_.length+' >>\nstream\n'+ic_+'\nendstream');});
      obj(p+2,function(){yaz('<< /Type /XObject /Subtype /Image /Width '+s.pw+' /Height '+s.ph+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+s.jpg.length+' >>\nstream\n');yaz(s.jpg);yaz('\nendstream');});
    });
    var top=3+n*3,xr=boy,t='xref\n0 '+top+'\n0000000000 65535 f \n';
    for(var j=1;j<top;j++)t+=('0000000000'+off[j]).slice(-10)+' 00000 n \n';
    yaz(t+'trailer\n<< /Size '+top+' /Root 1 0 R >>\nstartxref\n'+xr+'\n%%EOF\n');
    return new Blob(par,{type:'application/pdf'});
  }
  /* metni koruyan notlu PDF: orijinal sayfaların üstüne yalnızca notlar şeffaf katman olarak eklenir */
  var pdfLibP=null;
  function pdfLibYukle(){if(window.PDFLib)return Promise.resolve(window.PDFLib);if(pdfLibP)return pdfLibP;
    pdfLibP=new Promise(function(ok,hata){var sc=document.createElement('script');sc.src='lib/pdf-lib.min.js';sc.onload=function(){window.PDFLib?ok(window.PDFLib):hata(new Error('pdflib'));};sc.onerror=function(){pdfLibP=null;hata(new Error('pdflib'));};document.head.appendChild(sc);});return pdfLibP;}
  async function katmanResmi(pdf,n,notL){
    var page=await pdf.getPage(n),v1=page.getViewport({scale:1});
    var olcek=Math.min(2.2,1700/Math.max(v1.width,1));if(v1.width*v1.height*olcek*olcek>6e6)olcek=Math.sqrt(6e6/(v1.width*v1.height));
    var c=document.createElement('canvas');c.width=Math.max(1,Math.floor(v1.width*olcek));c.height=Math.max(1,Math.floor(v1.height*olcek));
    var ctx=c.getContext('2d');(notL||[]).forEach(function(st){cizgi(ctx,st,c.width,c.height);});
    filigran(ctx,c.width,c.height);try{page.cleanup();}catch(e){}
    var b=await blobYap(c,'image/png');var r=new Uint8Array(await b.arrayBuffer());c.width=c.height=0;return r;
  }
  async function metinliPdf(d,pdf,liste,notlarM){
    var L=await pdfLibYukle(),blob=await blobOku(d.m.id);if(!blob)throw new Error('yok');
    var doc=await L.PDFDocument.load(new Uint8Array(await blob.arrayBuffer()),{ignoreEncryption:true,updateMetadata:false});
    var pages=doc.getPages();if(pages.length!==pdf.numPages)throw new Error('sayfa');
    var i;for(i=0;i<liste.length;i++){if((pages[liste[i]-1].getRotation().angle||0)%360)throw new Error('donuk');}
    for(i=0;i<liste.length;i++){
      if(d.iptal||DS!==d)return null;
      dsDurum('Sayfa '+(i+1)+' / '+liste.length+' hazırlanıyor…',i/liste.length);
      var pg=pages[liste[i]-1],cb=pg.getCropBox(),png=await katmanResmi(pdf,liste[i],notlarM[liste[i]]);
      var im=await doc.embedPng(png);pg.drawImage(im,{x:cb.x,y:cb.y,width:cb.width,height:cb.height,blendMode:L.BlendMode.Multiply});
    }
    var cikis=await L.PDFDocument.create();var kop=await cikis.copyPages(doc,liste.map(function(n){return n-1;}));kop.forEach(function(k){cikis.addPage(k);});
    var bayt=await cikis.save({useObjectStreams:true});
    var dog=await L.PDFDocument.load(bayt,{ignoreEncryption:true});if(dog.getPageCount()!==liste.length)throw new Error('dogrulama');
    return new Blob([bayt],{type:'application/pdf'});
  }
  // defter sayfası -> kâğıt (CSS .kt-nd-* ile aynı oranlar: kare = sayfa genişliği/34, kenar çizgisi %11, başlık %13..95) + yazı katmanı
  var ND_W=1240,ND_H=Math.round(1240*1.414);
  function ndKagitRenk(){
    var cs=getComputedStyle(document.documentElement),ok=/^\d+\s*,\s*\d+\s*,\s*\d+$/;
    var iz=(cs.getPropertyValue('--m-1e3bd6-rgb')||'').trim(),ke=(cs.getPropertyValue('--nd-kenar')||'').trim();
    return {iz:ok.test(iz)?iz:'30,59,214',ke:ok.test(ke)?ke:'220,70,75'};
  }
  function ndKagitCiz(ctx,W,H,kagit,renk){
    var k=W/34,cz=Math.max(2,Math.round(k*.05)),x,y;
    ctx.fillStyle='#FFFEF9';ctx.fillRect(0,0,W,H);
    if(kagit==='kare'){
      ctx.fillStyle='rgba('+renk.iz+',.17)';   // 2 px çizgi: ekrandaki 1 px ağırlığına denk
      for(y=0;y<H;y+=k)ctx.fillRect(0,y,W,cz);
      for(x=0;x<W;x+=k)ctx.fillRect(x,0,cz,H);
    }else if(kagit==='cizgi'){
      ctx.fillStyle='rgba('+renk.iz+',.19)';
      for(y=-cz;y<H;y+=k)ctx.fillRect(0,y,W,cz);   // ilk satır 2k'da biter (CSS: background-position)
      ctx.fillStyle='rgba('+renk.ke+',.45)';ctx.fillRect(W*.11,0,cz,H);
    }
  }
  function ndBaslikCiz(ctx,W,t){
    var k=W/34,x=W*.13,gen=W*.82;
    ctx.save();ctx.font='600 '+(k*1.35)+'px system-ui,-apple-system,"Segoe UI",Roboto,sans-serif';
    ctx.fillStyle='#2B3350';ctx.textBaseline='middle';ctx.textAlign='left';
    if(ctx.measureText(t).width>gen){while(t.length>1&&ctx.measureText(t+'…').width>gen)t=t.slice(0,-1);t+='…';}
    ctx.fillText(t,x,k*.2+k*1.4);ctx.restore();
  }
  async function ndSayfaResmi(m,n,renk){
    var L=(m.not&&m.not[n])||[],c=document.createElement('canvas');c.width=ND_W;c.height=ND_H;
    var ctx=c.getContext('2d');if(!ctx)throw new Error('canvas');
    if(L.some(function(st){return st.t==='d'&&MH[st.d];}))await fontYukle();
    ndKagitCiz(ctx,ND_W,ND_H,m.kagit||'bos',renk);
    var b=m.baslik&&m.baslik[n];if(b)ndBaslikCiz(ctx,ND_W,String(b));
    notlariBas(ctx,L,ND_W,ND_H);
    var bl=await blobYap(c,'image/jpeg',.9);c.width=c.height=0;if(!bl)throw new Error('uretim');
    return {pw:ND_W,ph:ND_H,w:595.28,h:595.28*ND_H/ND_W,jpg:new Uint8Array(await bl.arrayBuffer())};
  }
  async function ndDsUret(d,a,b,tum){
    if(!(b>=a&&a>=1)){dsDurum('Kaydedilecek sayfa yok.',0);return;}
    d.calis=true;$('kt-ds-sec').hidden=true;$('kt-ds-is').hidden=false;$('kt-ds-hazir').hidden=true;dsDurum('Hazırlanıyor…',0);
    try{
      var m=d.m,ad=uzantisiz(m.ad||'defter').replace(/[\\\/:*?"<>|\u0000-\u001f]+/g,'_').slice(0,100),renk=ndKagitRenk(),S=[],n=b-a+1,i;
      for(i=0;i<n;i++){
        if(d.iptal||DS!==d)return;
        dsDurum('Sayfa '+(i+1)+' / '+n+' hazırlanıyor…',i/n);
        S.push(await ndSayfaResmi(m,a+i,renk));
      }
      if(d.iptal||DS!==d)return;
      var ek=tum?'':(a===b?' - s.'+a:' - s.'+a+'-'+b);
      dsHazir(d,new File([pdfYap(S)],ad+ek+'.pdf',{type:'application/pdf'}));
      S=null;
    }catch(e){
      if(DS===d)dsDurum('Hazırlanamadı. Bellek yetmemiş olabilir; daha az sayfa dene.',0);
    }finally{d.calis=false;}
  }
  function dsHazir(d,dosya){
    d.dosya=dosya;
    dsDurum('Hazır: '+dosya.name+' · '+boyutYaz(dosya.size),1);$('kt-ds-hazir').hidden=false;
    $('kt-ds-paylas').hidden=!(window.Capacitor||(navigator.canShare&&navigator.share&&navigator.canShare({files:[dosya]})));
  }
  async function dsUret(d,tur){
    d.calis=true;$('kt-ds-sec').hidden=true;$('kt-ds-is').hidden=false;$('kt-ds-hazir').hidden=true;dsDurum('Hazırlanıyor…',0);
    var pdf=null,gorev=null,kendi=false;
    try{
      var ad=uzantisiz(d.m.ad||'dosya').replace(/[\\\/:*?"<>|\u0000-\u001f]+/g,'_').slice(0,100);
      if(tur==='png'||tur==='jpg'){
        var fb=await fotoResmi(d,tur);if(d.iptal||DS!==d)return;
        dsHazir(d,new File([fb],ad+' (çizimli).'+tur,{type:tur==='png'?'image/png':'image/jpeg'}));return;
      }
      if(d.g&&d.g.pdf&&!d.g.kapali)pdf=d.g.pdf;
      else{
        var lib=await pdfjsYukle(),blob=await blobOku(d.m.id);if(!blob)throw new Error('yok');
        gorev=lib.getDocument({data:new Uint8Array(await blob.arrayBuffer()),wasmUrl:'./',isEvalSupported:false,enableScripting:false});
        pdf=await gorev.promise;kendi=true;
      }
      var notlarM=(d.m.not&&typeof d.m.not==='object')?d.m.not:{},liste=[],i;
      if(tur==='resim')liste=[(d.g&&d.g.sayfa)||1];
      else if(tur==='notlu'){for(i=1;i<=pdf.numPages;i++)if(notlarM[i]&&notlarM[i].length)liste.push(i);}
      else{if(pdf.numPages>DS_TUM_SINIR){dsDurum('Bu PDF '+pdf.numPages+' sayfa. Telefon zorlanmasın diye bütün PDF en çok '+DS_TUM_SINIR+' sayfa olabilir; notlu sayfaları kaydet.',0);d.calis=false;return;}
        for(i=1;i<=pdf.numPages;i++)liste.push(i);}
      if(!liste.length){dsDurum('Kaydedilecek notlu sayfa yok.',0);d.calis=false;return;}
      if(tur!=='resim'){
        var mb=null;try{mb=await metinliPdf(d,pdf,liste,notlarM);}catch(e){mb=null;}
        if(d.iptal||DS!==d)return;
        if(mb){dsHazir(d,new File([mb],ad+' (notlu).pdf',{type:'application/pdf'}));return;}
      }
      var S=[];
      for(i=0;i<liste.length;i++){
        if(d.iptal||DS!==d)return;
        dsDurum('Sayfa '+(i+1)+' / '+liste.length+' hazırlanıyor…',i/liste.length);
        S.push(await sayfaResmi(pdf,liste[i],notlarM[liste[i]]));
      }
      if(d.iptal||DS!==d)return;
      if(tur==='resim')dsHazir(d,new File([S[0].blob],ad+' - s'+liste[0]+'.jpg',{type:'image/jpeg'}));
      else dsHazir(d,new File([pdfYap(S)],ad+' (notlu).pdf',{type:'application/pdf'}));
      S=null;
    }catch(e){
      if(DS===d)dsDurum('Hazırlanamadı. Dosya çok büyük ya da bozuk olabilir.',0);
    }finally{
      d.calis=false;
      if(kendi&&pdf)try{pdf.destroy();}catch(e){}else if(gorev)try{gorev.destroy();}catch(e){}
    }
  }
  $('kt-ds-paylas').addEventListener('click',async function(){
    var d=DS;if(!d||!d.dosya)return;
    try{await navigator.share({files:[d.dosya],title:d.dosya.name});dsKapat();}
    catch(e){if(!(e&&e.name==='AbortError'))bildir('Paylaşılamadı; İndir ile kaydedebilirsin.',true);}
  });
  $('kt-ds-indir').addEventListener('click',async function(){
    var d=DS,bt=this;if(!d||!d.dosya||bt.disabled)return;
    bt.disabled=true;var y=bt.textContent;bt.textContent='Kaydediliyor…';   // basıldığı görünsün, iki kez kaydetmesin
    try{
      if(window.Capacitor&&window.MF_DOSYA_KAYDET){await window.MF_DOSYA_KAYDET(d.dosya,d.dosya.name);bildir('Belgeler › MF Odak klasörüne kaydedildi.');dsKapat();}
      else{
        var u=URL.createObjectURL(d.dosya),a=document.createElement('a');
        a.href=u;a.download=d.dosya.name;a.style.display='none';document.body.appendChild(a);a.click();
        setTimeout(function(){try{document.body.removeChild(a);}catch(_){}URL.revokeObjectURL(u);},30000);
        bildir('İndirilenler klasörüne kaydedildi.');dsKapat();
      }
    }catch(e){bildir('Kaydedilemedi.',true);}
    finally{bt.disabled=false;bt.textContent=y;}
  });

  // ---------- yedek kancası ----------
  window.LEX_KUT_YEDEK={
    topla:async function(){
      var out=[], meta;
      try{meta=await metaOku();}catch(e){return out;}
      var gecerli=[];
      for(var i=0;i<meta.length;i++){
        var m=meta[i], parca=[], ana=false;
        if(m.tip==='not'){
          gecerli.push(m);
          continue;
        }
        if(m.tip==='soru'){
          var sira=[['foto','soru.jpg'],['kucuk','kucuk.jpg'],['cozum','cozum.jpg']];
          for(var j=0;j<sira.length;j++){
            if(!m[sira[j][0]])continue;
            var sb=await blobOku(m[sira[j][0]]);
            if(sb){parca.push({yol:'dosyalar/'+m.id+'/'+sira[j][1],blob:sb});if(sira[j][0]==='foto')ana=true;}
          }
        }else{
          var b=await blobOku(m.id);
          if(b){parca.push({yol:'dosyalar/'+m.id+'/'+guvenliAd(m),blob:b});ana=true;}
        }
        if(ana){out=out.concat(parca);gecerli.push(m);}
      }
      out.push({yol:'dosyalar/_liste.json',blob:new Blob([JSON.stringify(gecerli)],{type:'application/json'})});
      return out;
    },
    yukle:async function(dosyalar){
      var liste=null, parcalar={}, i;
      for(i=0;i<dosyalar.length;i++){
        var yol=String(dosyalar[i].yol||'');
        if(yol==='dosyalar/_liste.json'){
          try{
            var tx=dosyalar[i].blob.text?await dosyalar[i].blob.text():await new Promise(function(ok,h){var r=new FileReader();r.onload=function(){ok(r.result);};r.onerror=h;r.readAsText(dosyalar[i].blob);});
            liste=JSON.parse(tx);
          }catch(e){liste=null;}
        }else{
          var p=yol.split('/');
          if(p.length===3&&p[0]==='dosyalar'){(parcalar[p[1]]=parcalar[p[1]]||{})[p[2]]=dosyalar[i].blob;}
        }
      }
      if(!Array.isArray(liste))liste=[];
      var db=await idbAc();
      await islem(['meta','veri'],'readwrite',function(t){
        t.objectStore('meta').clear();t.objectStore('veri').clear();
        liste.forEach(function(m){
          if(m&&m.id&&m.tip==='not'){delete m.sanal;t.objectStore('meta').put(m);return;}
          if(!m||!m.id||!parcalar[m.id])return;
          var pc=parcalar[m.id];
          if(m.tip==='soru'){
            if(!pc['soru.jpg'])return;
            [['foto','soru.jpg'],['kucuk','kucuk.jpg'],['cozum','cozum.jpg']].forEach(function(r){
              if(!m[r[0]])return;
              if(!pc[r[1]]){m[r[0]]=null;return;}
              t.objectStore('veri').put({id:m[r[0]],blob:pc[r[1]]});
            });
          }else{
            var ad=Object.keys(pc)[0], b=pc[ad];
            var tip=m.mime||'';
            if(tip&&b.type!==tip)b=b.slice(0,b.size,tip);
            t.objectStore('veri').put({id:m.id,blob:b});
          }
          t.objectStore('meta').put(m);
        });
      });
      yenile();
    }
  };

  // ---------- v309: not defterleri (elle not; dosya yok) ----------
  // kayıt: meta'da {id:'nd-…',tip:'not',ad,ders,kagit:'kare'|'cizgi'|'bos',sayfa,not:{sayfaNo:[çizgiler]},eklendi}; veri deposunda blob yok.
  // hazır defterler (sınıfın dersleri) ilk çizgiye kadar yalnız bellekte durur (m.sanal) ve o zaman kaydedilir.
  var ND_SAYFA=80, ND_KARE={'Matematik':1,'Fizik':1,'Kimya':1,'Geometri':1,'Fen Bilimleri':1,'TYT Fen':1};
  var KAGIT_AD={kare:'Kareli',cizgi:'Çizgili',bos:'Çizgisiz'};
  function azHareket(){try{return !!(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches);}catch(e){return false;}}
  function hazirId(d){return 'nd-h-'+String(d).replace(/\s+/g,'_');}
  function hazirYap(d){return {id:hazirId(d),tip:'not',ad:d,ders:d,kagit:ND_KARE[d]?'kare':'cizgi',sayfa:1,not:{},eklendi:Date.now(),sanal:true};}
  function ndListe(){
    var sd=sinifDersler()||LISE_L,l=[],ids={};
    sd.forEach(function(d){var id=hazirId(d);if(ids[id])return;ids[id]=1;var m=bul(id);l.push(m||{id:id,tip:'not',ad:d,ders:d,kagit:ND_KARE[d]?'kare':'cizgi',not:{},sanal:true,gecici:true});});
    st.meta.filter(function(m){return m.tip==='not'&&!ids[m.id];}).sort(function(a,b){return (a.eklendi||0)-(b.eklendi||0);}).forEach(function(m){l.push(m);});
    return l;
  }
  function trBuyuk(t){t=String(t==null?'':t);try{return t.toLocaleUpperCase('tr');}catch(x){return t.replace(/i/g,'İ').replace(/ı/g,'I').toUpperCase();}}   // CSS text-transform tr yerelini yok sayabiliyor: büyük harf JS'te
  // not defteri kapağı açılırken: sırtın esneme sesi + havalanan kapağın hışırtısı + sonda kapağın yatışı (kalın karton/kumaş)
  function kapakSes(){
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      if(!KAC)KAC=new C();
      var ac=KAC;if(ac.state==='suspended'&&ac.resume)ac.resume();
      var t=ac.currentTime+.02,m=ac.createGain();m.gain.value=.55;m.connect(ac.destination);
      if(!KNOISE){var n=Math.floor(ac.sampleRate*.6),b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0),i;for(i=0;i<n;i++)d[i]=Math.random()*2-1;KNOISE=b;}
      function gur(g,a,tb,tz,pk){g.gain.setValueAtTime(.0001,tb);g.gain.exponentialRampToValueAtTime(pk,tb+a);g.gain.exponentialRampToValueAtTime(.0001,tz);}
      function gurultu(tb,sure,tip,f0,f1,q,pk,atak,ofs){
        var s=ac.createBufferSource();s.buffer=KNOISE;var f=ac.createBiquadFilter(),g=ac.createGain();
        f.type=tip;f.Q.value=q;f.frequency.setValueAtTime(f0,tb);f.frequency.exponentialRampToValueAtTime(f1,tb+sure);
        gur(g,atak,tb,tb+sure,pk);s.connect(f);f.connect(g);g.connect(m);s.start(tb,ofs||0);s.stop(tb+sure+.02);
      }
      gurultu(t,.12,'bandpass',260,520,5,.30,.03);          // 1) sırt esner: kısa, boğuk gıcırtı
      gurultu(t+.05,.34,'bandpass',700,2200,1.1,.34,.12,.2); // 2) kapak havalanır: yükselen hışırtı (hava akımı)
      var o=ac.createOscillator(),g2=ac.createGain();       // 3) kapak yatar: yumuşak tok vuruş
      o.type='sine';o.frequency.setValueAtTime(140,t+.38);o.frequency.exponentialRampToValueAtTime(60,t+.56);
      gur(g2,.008,t+.38,t+.6,.7);o.connect(g2);g2.connect(m);o.start(t+.38);o.stop(t+.62);
      gurultu(t+.38,.16,'lowpass',2600,900,.8,.22,.006,.35); // 4) yatarken kâğıt sürtünmesi
    }catch(e){}
  }
  function klipsSes(){   // mıknatıslı kapama dili: çok kısa "tık"
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      if(!KAC)KAC=new C();
      var ac=KAC;if(ac.state==='suspended'&&ac.resume)ac.resume();
      var t=ac.currentTime+.01;
      if(!KNOISE){var n=Math.floor(ac.sampleRate*.6),b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0),i;for(i=0;i<n;i++)d[i]=Math.random()*2-1;KNOISE=b;}
      var s=ac.createBufferSource();s.buffer=KNOISE;var f=ac.createBiquadFilter(),g2=ac.createGain();
      f.type='bandpass';f.frequency.value=4200;f.Q.value=.9;
      g2.gain.setValueAtTime(.0001,t);g2.gain.exponentialRampToValueAtTime(.05,t+.002);g2.gain.exponentialRampToValueAtTime(.0001,t+.017);
      s.connect(f);f.connect(g2);g2.connect(ac.destination);s.start(t,0,.03);
      var o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.setValueAtTime(150,t);o.frequency.exponentialRampToValueAtTime(70,t+.05);
      g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.03,t+.006);g.gain.exponentialRampToValueAtTime(.0001,t+.07);
      o.connect(g);g.connect(ac.destination);o.start(t);o.stop(t+.09);
    }catch(x){}
  }
  function ndHtml(m,i,hazir){   // hazir: sınıfın ders defteri (rafta hep durur, silinmez)
    var r=renkOf(m.ders||m.ad,i),n=notSay(m),bos=!n;
    var ik='<svg class="nd-lo" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+(IKON[m.ders]||IKON_GEN)+'</svg>';
    return '<div class="nd-hucre"><button type="button" class="nd-df'+(bos?' bos':'')+'" data-nd="'+esc(m.id)+'" data-ders="'+esc(m.ders||'')+'" style="'+renkVar(r)+'" aria-label="'+esc(m.ad)+' defteri, '+(n?n+' sayfa':'boş')+'">'+
      '<span class="nd-sayfa" aria-hidden="true"></span><span class="nd-kap"><span class="nd-cilt" aria-hidden="true"></span>'+ik+
      '<span class="nd-etiket"><b lang="tr" data-ad="'+esc(trBuyuk(m.ad))+'">'+esc(trBuyuk(m.ad))+'</b><small>'+trBuyuk(n?n+' sayfa':'Boş')+'</small></span><i class="nd-klips" aria-hidden="true"></i></span></button>'+
      (hazir?'':'<button type="button" class="nd-uc" data-uc="'+esc(m.id)+'" aria-label="'+esc(m.ad)+' defteri: yeniden adlandır, sil"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg></button>')+'</div>';
  }
  // kapak adı: kelime bölünmez; sığmazsa yazı küçülür, harf aralığı kapanır, en çok 3 satır; tek kelime yine sığmazsa heceden, kalan "…"
  function ndSigdir(){
    var l=document.querySelectorAll('#nd-izgara .nd-etiket b'),i;
    for(i=0;i<l.length;i++)try{ndTek(l[i]);}catch(x){}
  }
  function ndTek(el){
    var W=el.clientWidth-8;if(W<=0)return;   // gizli sekme: görünür olunca ResizeObserver yeniden çağırır
    var ad=el.getAttribute('data-ad')||'',ws=ad.split(/\s+/).filter(Boolean),ilk=10.5,en=8,fs,ls,sh=String.fromCharCode(173);
    if(el._nd===ad+'|'+W)return;
    var bol={};   // yalnız tek başına satıra sığmayan kelimeler heceden bölünür
    function kur(L){el.innerHTML='<span class="nd-ad">'+L.map(function(w,i){return '<span class="'+(bol[i]?'':'kw')+'">'+esc(bol[i]?hece(w).join(sh):w)+'</span>';}).join(' ')+'</span>';}
    function satir(){return Math.round(el.firstChild.getBoundingClientRect().height/(olcek()*fs*1.15));}
    function olcek(){var r=el.getBoundingClientRect();return el.offsetWidth?r.width/el.offsetWidth:1;}
    function genis(){var s=el.querySelectorAll('.kw'),k,o=olcek();for(k=0;k<s.length;k++)if(s[k].getBoundingClientRect().width>W*o+.5)return false;return true;}
    function bit(){el.parentNode.classList.toggle('uc',satir()>=2);el._nd=ad+'|'+W;}
    kur(ws);
    for(var t=0;t<2;t++){
      ls=t?'0':'.04em';el.style.letterSpacing=ls;
      for(fs=ilk;fs>=en;fs-=.5){el.style.fontSize=fs+'px';if(genis()&&satir()<=(fs>9?2:3)){bit();return;}}
    }
    fs=en;el.style.fontSize=fs+'px';
    var sp=el.querySelectorAll('.kw'),o=olcek(),k;for(k=0;k<sp.length;k++)if(sp[k].getBoundingClientRect().width>W*o+.5)bol[k]=1;
    kur(ws);
    var m=ad;
    while(satir()>3&&m.length>1){m=m.slice(0,-1).replace(/\s+$/,'');kur((m+'…').split(/\s+/));}
    bit();
  }
  function ciNot(){
    var el=$('nd-izgara');if(!el)return;
    if(st.hata||!window.indexedDB){el.innerHTML='<p class="sq-df-bos">Bu tarayıcı defter saklamayı desteklemiyor.</p>';return;}
    var hz={};(sinifDersler()||LISE_L).forEach(function(d){hz[hazirId(d)]=1;});
    el.innerHTML=ndListe().map(function(m,i){return ndHtml(m,i,!!hz[m.id]);}).join('')+
      '<div class="nd-hucre"><button type="button" class="nd-yeni" aria-label="Yeni defter"><span class="nd-yeni-k"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></span><b>Yeni defter</b></button></div>';
    ndSigdir();
  }
  try{if(window.ResizeObserver)new ResizeObserver(function(){ndSigdir();}).observe($('nd-izgara'));else window.addEventListener('resize',ndSigdir);}catch(e){}
  async function ndYap(ad,kagit,ders){
    var m={id:'nd-'+yeniId(),tip:'not',ad:ad,ders:ders||null,kagit:kagit,sayfa:1,not:{},eklendi:Date.now()};
    await metaYaz(m);st.meta.push(m);return m;
  }
  // v329: kapak animasyonu (ortak) — not defteri, soru defteri, kitap.
  // Tasarım: son yerleşim animasyondan ÖNCE belirlenir. Not defterinde gerçek görüntüleyici görünmez (nd-gizli) açılır, ekran/yerleşim
  // oturunca gerçek sayfa ölçülür; kaplama o ölçüde, SON boyutta kurulur ve raf kutusundan oraya FLIP ile (yalnız transform/opacity) büyür.
  // Kapak sırttan açılınca altındaki sayfa gerçek sayfayla aynı yer/boyuttadır; geçişte sıçrama olmaz. Sonradan boyut değişirse kaplama
  // yeniden hedeflenir (kaRz). Kapanışta aynısı tersinden: sayfa kapanır, defter rafındaki yerine küçülür.
  var ND_ANI=null,KA_EZ='cubic-bezier(.2,.75,.25,1)';
  function kaEl(c,p){var d=document.createElement('div');d.className=c;if(p)p.appendChild(d);return d;}
  function kaKutu(b){var r=b.getBoundingClientRect();return {cx:r.left+r.width/2,cy:r.top+r.height/2,w:r.width,h:r.height};}
  function kaRaf(b){var r=b.getBoundingClientRect();return {cx:r.left+r.width/2,cy:r.top+r.height/2,w:b.offsetWidth||r.width,h:b.offsetHeight||r.height};}   // dönük/basılı kutuda yerleşim boyutu
  function kaDonus(L,V){return 'translate('+(V.cx-L.cx)+'px,'+(V.cy-L.cy)+'px) scale('+(V.w/L.w)+','+(V.h/L.h)+')';}
  function kaAyni(a,b){return Math.abs(a.cx-b.cx)<.5&&Math.abs(a.cy-b.cy)<.5&&Math.abs(a.w-b.w)<.5&&Math.abs(a.h-b.h)<.5;}
  function kaAn(A,x,kf,o,t){o.fill='forwards';var a=x.animate(kf,o);A.an.push(a);return t?kaTaze(a):a;}
  // takılma ilk boyamadan önce animasyonun başını yutmasın: sonraki karede ilerlemişse bir kez baştan oynat
  function kaTaze(a){requestAnimationFrame(function(){try{if(a.playState==='running'&&a.currentTime>40)a.currentTime=0;}catch(x){}});return a;}
  function ndFlt(id){var l=document.querySelectorAll('#nd-izgara .nd-df'),i;for(i=0;i<l.length;i++)if(l[i].getAttribute('data-nd')===id)return l[i];return null;}
  function kaGorun(b){var r=b.getBoundingClientRect();if(r.top<0||r.bottom>window.innerHeight){try{b.scrollIntoView({block:'center',behavior:'instant'});}catch(x){try{b.scrollIntoView({block:'center'});}catch(y){}}}}
  // kaplama: raf kutusunun kopyası (aynı CSS bağlamı), son dikdörtgen R'de (merkez+boyut). say: not defteri sayfası (altta durur)
  function kaKur(A,b,tur,R,say){
    var r=kaRaf(b),s=R.w/r.w;
    A.btn=b;A.r=r;A.s=s;A.L=R;
    if(!A.kok){A.kok=kaEl('nd-ani');A.ort=kaEl('nd-ani-ort',A.kok);document.body.appendChild(A.kok);}
    var kit=kaEl('nd-ani-kit',A.kok);A.kit=kit;
    kit.style.cssText='left:'+(R.cx-R.w/2)+'px;top:'+(R.cy-R.h/2)+'px;width:'+R.w+'px;height:'+R.h+'px';
    if(say){
      var sy=kaEl('nd-ani-say kt-nd-sayfa kt-nd-'+(say.kagit||'bos'),kit);sy.style.setProperty('--k',say.k);sy.style.visibility='hidden';
      if(say.baslik){var h=document.createElement('input');h.type='text';h.className='nd-bas';h.value=say.baslik;h.readOnly=true;h.tabIndex=-1;h.setAttribute('aria-hidden','true');h.style.pointerEvents='none';sy.appendChild(h);}   // gerçek sayfadaki gibi input: metin konumu birebir aynı
      if(say.not&&say.not.width){var cv=document.createElement('canvas');cv.className='kt-not';cv.width=say.not.width;cv.height=say.not.height;cv.getContext('2d').drawImage(say.not,0,0);sy.appendChild(cv);}
      A.say=sy;A.gol=kaEl('nd-ani-gol',kit);
    }
    var zw=kaEl('nd-ani-zw nd-ani-ctx'+(tur==='kb'?' kt-raf':''),kit);A.zw=zw;   // raf kutusu yerel boyutunda kurulur, zoom ile son boyuta ölçeklenir (yazı keskin kalır)
    zw.style.cssText='width:'+r.w+'px;height:'+(R.h/s)+'px;zoom:'+s;
    var kl=b.cloneNode(true);A.kl=kl;
    ['data-nd','data-defter','data-ders','aria-label','id'].forEach(function(a){kl.removeAttribute(a);});
    kl.setAttribute('aria-hidden','true');kl.tabIndex=-1;kl.classList.remove('ac','yak','cek');
    kl.style.cssText+=';position:absolute;left:0;top:0;width:100%;height:100%;max-width:none;margin:0;padding:0;aspect-ratio:auto;visibility:visible;pointer-events:none;transition:none'+(tur==='df'?'':';perspective:'+(tur==='kb'?900:r.w*3.2)+'px;perspective-origin:50% 50%');
    zw.appendChild(kl);
    var kap=kl.querySelector(tur==='nd'?'.nd-kap':tur==='df'?'.df-kap':'.kb-kap');
    if(kap){   // kapak: sarmalayıcı döner; ön yüz kapağın kendisi, arka (iç) yüz krem kâğıt
      var kp=kaEl('nd-ani-kapak');kap.parentNode.insertBefore(kp,kap);kp.appendChild(kap);
      if(tur==='df')kp.style.transformOrigin='50% 0';else kaEl('nd-ani-ic',kp);
      A.kapak=kp;
    }
    var las=tur==='nd'&&kl.querySelector('.nd-klips');   // klips kapakla dönmesin: kendi 3B sarmalayıcısına taşınır
    if(las){las.parentNode.removeChild(las);var lar=kaEl('nd-ani-klips',kl);lar.appendChild(las);kaEl('nd-klips-ar',lar);A.lar=lar;}
    A.kenar=tur==='nd'?kl.querySelector('.nd-sayfa'):null;
    A.eg=parseFloat(b.style.getPropertyValue('--eg'))||0;
  }
  function kaYerles(A,R){
    A.L=R;A.s=R.w/A.r.w;
    var k=A.kit.style;k.left=(R.cx-R.w/2)+'px';k.top=(R.cy-R.h/2)+'px';k.width=R.w+'px';k.height=R.h+'px';
    A.zw.style.height=(R.h/A.s)+'px';A.zw.style.zoom=A.s;
    if(A.say&&A.kFn)A.say.style.setProperty('--k',A.kFn());
  }
  // kit'i bulunduğu görsel yerden T dikdörtgenine taşır (FLIP; devam eden hareketin yerine geçer)
  function kaGit(A,T,dur,cb,from,taze){
    var V=from||kaKutu(A.kit);
    if(A.mv){try{A.mv.cancel();}catch(x){}A.mv=null;}
    A.mvCb=cb||null;A.kit.style.willChange='transform';
    var a=A.kit.animate([{transform:kaDonus(A.L,V)},{transform:kaDonus(A.L,T)}],{duration:dur,easing:KA_EZ,fill:'forwards'});
    A.mv=a;A.an.push(a);if(taze)kaTaze(a);
    a.onfinish=function(){if(A.mv!==a)return;var c=A.mvCb;A.mvCb=null;if(c)c();};
  }
  // boyut/yerleşim oturana dek bekler: imza ≥90 ms değişmezse (en az min ms sonra) ya da en çok cap ms sonra cb. İptal işlevi döner
  function kaOtur(oku,cb,min,cap){
    var t0=performance.now(),son=t0,sg=oku(),bit=false,tm=0,vp=window.visualViewport;
    function rz(){son=performance.now();}
    function temizle(){bit=true;clearTimeout(tm);window.removeEventListener('resize',rz);if(vp)vp.removeEventListener('resize',rz);}
    function yokla(){
      if(bit)return;var n=performance.now(),s2=oku();
      if(s2!==sg){sg=s2;son=n;}
      if((n-t0>=min&&n-son>=90)||n-t0>=cap){temizle();cb();}else tm=setTimeout(yokla,30);
    }
    window.addEventListener('resize',rz);if(vp)vp.addEventListener('resize',rz);
    tm=setTimeout(yokla,30);
    return temizle;
  }
  // hareket sürerken ekran boyutu değişirse: yeni son dikdörtgeni ölçüp kaplamayı oraya yeniden hedefler (sıçrama yok)
  function kaRz(A){
    if(A.bitti||!A.hedef||!A.kit)return;
    clearTimeout(A.rzT);
    A.rzT=setTimeout(function(){
      if(A.bitti)return;
      var T=A.hedef();if(!T)return;
      if(A.kapanis){if(A.kucul)kaGit(A,T,200,A.mvCb);return;}
      if(kaAyni(T,A.L))return;
      var V=kaKutu(A.kit);kaYerles(A,T);kaGit(A,T,200,A.mvCb,V);
    },90);
  }
  // v331: tam ekrana geç; sayfa yeni alana yumuşak büyür (FLIP: eski dikdörtgenden yenisine)
  function ndTamGir(){
    var g=G,el=g&&g.ndS&&g.ndS.el,r0=el&&el.getBoundingClientRect();
    if(!tamEkranMi())tamEkranIste();
    yerelTam(true);
    if(!el||azHareket()||!el.animate||!r0||!r0.width)return;
    var son=function(){return window.innerWidth+','+window.innerHeight+','+el.getBoundingClientRect().width;};
    kaOtur(son,function(){
      if(G!==g||!el.isConnected)return;
      clearTimeout(duzT);try{duzenUygula();}catch(x){}
      var r1=el.getBoundingClientRect();
      if(!r1.width||(Math.abs(r1.width-r0.width)<2&&Math.abs(r1.left-r0.left)<2&&Math.abs(r1.top-r0.top)<2))return;
      var sx=r0.width/r1.width,sy=r0.height/r1.height,an=el.animate([{transformOrigin:'0 0',transform:'translate('+(r0.left-r1.left)+'px,'+(r0.top-r1.top)+'px) scale('+sx+','+sy+')'},{transformOrigin:'0 0',transform:'none'}],{duration:260,easing:KA_EZ});
      var iptal=function(){try{an.cancel();}catch(x){}kaydir.removeEventListener('pointerdown',iptal,true);};   // çizim başlarsa koordinatlar bozulmasın
      kaydir.addEventListener('pointerdown',iptal,true);
      an.onfinish=an.oncancel=function(){kaydir.removeEventListener('pointerdown',iptal,true);};
    },160,600);
  }
  function ndAniBitir(a,iptal){
    if(!a||a.bitti)return;
    a.bitti=true;clearTimeout(a.zt);clearTimeout(a.zt2);clearTimeout(a.rzT);
    if(a.otIptal){try{a.otIptal();}catch(x){}a.otIptal=null;}
    (a.an||[]).forEach(function(x){try{x.cancel();}catch(e){}});
    if(a.rzF)window.removeEventListener('resize',a.rzF);
    if(a.kok&&a.kok.parentNode)a.kok.parentNode.removeChild(a.kok);
    gor.classList.remove('nd-gizli');
    if(a.kind==='nd'&&a.m){var f2=ndFlt(a.m.id);if(f2)f2.style.visibility='';}
    if(a.btn)a.btn.style.visibility='';
    if(a.tur==='ac'&&NDB){NDB=false;if(!iptal&&G&&CZ.acik)ipucuYaz();}
    if(a.tur==='ac'&&a.kind==='nd'&&!iptal&&G&&G.m===a.m&&CZ.acik)ndTamGir();   // v331: tam ekrana animasyondan sonra geçilir
    if(a.g2&&window.LEX_GERI&&!a.geriden)window.LEX_GERI.dus('nd-ani');
    if(a.tur==='ac'&&iptal){
      if(G&&G.m===a.m){kapat();if(window.LEX_GERI)window.LEX_GERI.dus('kt-gor');}
      else if(!G){yerelTam(false);tamEkranBirak();}   // görüntüleyici açılmadan iptal: sistem çubukları geri gelsin
    }
    if(ND_ANI===a)ND_ANI=null;
    KMESGUL=false;
    if(iptal&&a.tur==='ac'&&a.yeni&&a.m.sanal&&!notSay(a.m)){var i=st.meta.indexOf(a.m);if(i>=0)st.meta.splice(i,1);}
  }
  function kaSol(A){   // kaplama yalnız soluyor (ölçüm/raf yok): sade ve sıçramasız
    gor.classList.remove('nd-gizli');
    if(A.kok)kaAn(A,A.kok,[{opacity:1},{opacity:0}],{duration:200,easing:'ease-out'});
    A.zt2=setTimeout(function(){ndAniBitir(A,false);},230);
  }
  // v335: Dosyalarım'daki kitap gibi — raf kutusu ortada ölçülü büyür, klips açılır, kapak açılır; ağır görüntüleyici işi animasyon DURUNCA yapılır, sonra çapraz geçiş
  function ndAc(btn,id,ders){
    if(KMESGUL||G||ND_ANI)return;
    var m=bul(id),yeni=false;
    if(!m){m=hazirYap(ders||id);st.meta.push(m);yeni=true;}
    KMESGUL=true;
    if(btn&&!btn.isConnected)btn=null;
    if(!btn)btn=ndFlt(m.id);
    if(azHareket()||!btn||!document.documentElement.animate){try{if(!tamEkranMi())tamEkranIste();yerelTam(true);}catch(x){}KMESGUL=false;gorAc(m.id);return;}
    var A={tur:'ac',kind:'nd',m:m,yeni:yeni,btn:btn,bitti:false,an:[]};ND_ANI=A;
    function merkez(){   // kaAcSade ile aynı: ekranı kaplamaz, ortada ölçülü
      var vw=window.innerWidth,vh=window.innerHeight,w=btn.offsetWidth||1,h=btn.offsetHeight||1,sc=Math.max(1,Math.min(vw*.5/w,vh*.42/h,2.4));
      return {cx:vw/2,cy:vh*.5,w:w*sc,h:h*sc};
    }
    var R=merkez();
    kaGorun(btn);
    kaKur(A,btn,'nd',R,{kagit:m.kagit,k:Math.max(4,Math.round(R.w/34))+'px',baslik:m.baslik&&m.baslik[m.sayfa||1],not:null});   // k: gerçek sayfadaki gibi w/34
    btn.style.visibility='hidden';
    A.kit.style.transform=kaDonus(A.L,{cx:A.r.cx,cy:A.r.cy,w:A.r.w,h:A.r.h});   // raftaki boyutta başlar
    kaAn(A,A.ort,[{opacity:0},{opacity:1}],{duration:300,easing:'ease-out'},1);
    if(A.eg)kaAn(A,A.kl,[{transform:'rotate('+A.eg+'deg)'},{transform:'rotate(0deg)'}],{duration:400,easing:KA_EZ});
    if(window.LEX_GERI){window.LEX_GERI.ekle('nd-ani',function(){A.geriden=true;ndAniBitir(A,true);});A.g2=true;}
    A.zt=setTimeout(function(){adim3();},4000);
    A.rzF=function(){   // ekran dönerse ortaya yeniden yerleş (yalnız büyüme bittikten sonra, görüntüleyici açılmadan)
      if(A.bitti||!A.a2||A.gb)return;
      if(A.mv){try{A.mv.cancel();}catch(x){}A.mv=null;}
      A.kit.style.transform='';kaYerles(A,merkez());
    };
    window.addEventListener('resize',A.rzF);
    requestAnimationFrame(function(){requestAnimationFrame(function(){
      if(A.bitti)return;
      kaGit(A,A.L,400,adim2,{cx:A.r.cx,cy:A.r.cy,w:A.r.w,h:A.r.h},1);
      A.zt2=setTimeout(adim2,1300);
    });});
    function adim2(){   // mıknatıslı kapama dili: hafif kalkar, sağ kenar çevresinde arkaya devrilir
      if(A.bitti||A.a2)return;A.a2=true;clearTimeout(A.zt2);
      if(!A.lar){adim2b();return;}
      klipsSes();
      var g1=kaAn(A,A.lar,[{transform:'scale(1)',filter:'drop-shadow(0 0 0 rgba(0,0,0,0))'},{transform:'scale(1.03)',filter:'drop-shadow(0 3px 3px rgba(0,0,0,.45))'}],{duration:70,easing:'ease-out'},1);
      g1.onfinish=function(){
        if(A.bitti)return;
        var g2=kaAn(A,A.lar,[{transform:'scale(1.03) rotateY(0deg)',opacity:1,filter:'drop-shadow(0 3px 3px rgba(0,0,0,.45))'},{transform:'scale(1) rotateY(-110deg)',opacity:1,offset:.55},{transform:'scale(1) rotateY(-170deg)',opacity:0,filter:'drop-shadow(0 1px 1px rgba(0,0,0,.2))'}],{duration:200,easing:'ease-in-out'},1);
        g2.onfinish=adim2b;
        A.zt2=setTimeout(adim2b,800);
      };
      A.zt2=setTimeout(adim2b,700);
    }
    function adim2b(){   // kapak sırttan açılır, altındaki sayfa görünür
      if(A.bitti||A.a2b)return;A.a2b=true;clearTimeout(A.zt2);
      kapakSes();
      A.say.style.visibility='';
      var k=kaAn(A,A.kapak,[{transform:'rotateY(0deg)'},{transform:'rotateY(-112deg)'}],{duration:450,easing:'cubic-bezier(.4,.05,.3,1)'},1);
      kaAn(A,A.gol,[{opacity:1},{opacity:0}],{duration:450,easing:'ease-out'});
      if(A.kenar)kaAn(A,A.kenar,[{opacity:1},{opacity:0}],{duration:200,easing:'ease-out'});
      k.onfinish=adim3;A.zt2=setTimeout(adim3,1200);
    }
    function adim3(){   // kapak açık, kaplama durağan: görüntüleyici ŞİMDİ (görünmez) açılır; takılma görünmez
      if(A.bitti||A.a3)return;A.a3=true;clearTimeout(A.zt2);clearTimeout(A.zt);
      NDB=true;
      if(!tamEkranMi())tamEkranIste();yerelTam(true);   // v336: tam ekran görüntüleyici kurulmadan önce (kaplama durağan, ekranı örter)
      var pr=document.createElement('div');pr.style.cssText='position:fixed;left:0;top:0;width:0;height:0;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';document.body.appendChild(pr);   // uygulama kenardan kenara: çubuklar gizlenince pencere değil güvenli alan değişir
      A.otIptal=kaOtur(function(){var v=window.visualViewport,c=getComputedStyle(pr);return window.innerWidth+','+window.innerHeight+','+document.documentElement.clientHeight+','+(v?Math.round(v.height):0)+','+c.paddingTop+','+c.paddingBottom+','+c.paddingLeft+','+c.paddingRight;},function(){
        if(pr.parentNode)pr.parentNode.removeChild(pr);
        A.otIptal=null;if(A.bitti)return;
        A.gb=true;window.removeEventListener('resize',A.rzF);
        if(!kaAyni(merkez(),A.L)){if(A.mv){try{A.mv.cancel();}catch(x){}A.mv=null;}A.kit.style.transform='';kaYerles(A,merkez());}   // pencere değiştiyse ortala
        goster();
      },60,300);   // v338: Android'de pencere boyu sabit (MainActivity çubuk payını dondurur); web tam ekranı için kısa bekleme
      function goster(){
      gor.classList.add('nd-gizli');
      try{gorAc(m.id);}catch(x){setTimeout(function(){throw x;},0);}
      var g=G,ss=g&&g.nd&&g.ndS;
      if(!ss||g.m!==m){ndAniBitir(A,true);return;}
      A.zt=setTimeout(function(){ndAniBitir(A,false);},2500);
      requestAnimationFrame(function(){requestAnimationFrame(function(){
        if(A.bitti)return;
        clearTimeout(duzT);try{duzenUygula();}catch(x){}
        A.otIptal=kaOtur(function(){var q=ss.el.getBoundingClientRect();return window.innerWidth+','+window.innerHeight+','+q.left+','+q.top+','+q.width;},coz,60,350);
      });});
      function coz(){   // görüntüleyici oturdu: altta görünür, kaplama solar
        A.otIptal=null;
        if(A.bitti)return;
        if(G!==g||g.kapali){ndAniBitir(A,true);return;}
        gor.classList.remove('nd-gizli');
        kaAn(A,A.kok,[{opacity:1},{opacity:0}],{duration:240,easing:'ease-out'});
        A.zt2=setTimeout(function(){ndAniBitir(A,false);},270);
      }
      }
    }
  }
  // v329: kapanış — sayfa ve kapak kapanır, defter rafındaki yerine küçülür. true: animasyon başladı (görüntüleyici zaten kapandı)
  function ndKapa(g){
    var ss=g.ndS,m=g.m;
    if(!ss||!ss.el||ND_ANI||KMESGUL)return false;
    if(!ndFlt(m.id))return false;
    var say={kagit:m.kagit,k:'',baslik:m.baslik&&m.baslik[ss.n],not:null};
    if(ss.not&&ss.not.width){var cv=document.createElement('canvas');cv.width=ss.not.width;cv.height=ss.not.height;cv.getContext('2d').drawImage(ss.not,0,0);say.not=cv;}   // şu anki sayfa çizgileri
    kapat();   // görüntüleyici aynı görevde kapanır (kayıt, tam ekrandan çıkış, raf yenileme)
    var b=ndFlt(m.id);
    if(!b)return true;
    var A={tur:'kapa',kind:'nd',m:m,btn:b,bitti:false,an:[],kapanis:true};ND_ANI=A;KMESGUL=true;
    kaGorun(b);
    var vw=window.innerWidth,vh=window.innerHeight,bw=b.offsetWidth||1,bh=b.offsetHeight||1,sc=Math.max(1,Math.min(vw*.5/bw,vh*.42/bh,2.4));   // açılıştaki gibi ortada ölçülü kitap boyu
    var R={cx:vw/2,cy:vh*.5,w:bw*sc,h:bh*sc};
    say.k=Math.max(4,Math.round(R.w/34))+'px';
    kaKur(A,b,'nd',R,say);
    A.ort.style.opacity='1';A.say.style.visibility='';A.gol.style.opacity='0';
    if(A.kapak){A.kapak.style.transform='rotateY(-112deg)';A.kapak.style.opacity='0';}
    if(A.lar)A.lar.style.opacity='0';
    if(A.kenar)A.kenar.style.opacity='0';
    kaAn(A,A.kit,[{opacity:0},{opacity:1}],{duration:150,easing:'ease-out'});   // ortada birden belirmesin
    b.style.visibility='hidden';
    setTimeout(function(){   // geri kaydı: kapat'ın kendi geri işlemleri bittikten sonra
      if(A.bitti||!window.LEX_GERI)return;
      window.LEX_GERI.ekle('nd-ani',function(){A.geriden=true;ndAniBitir(A,true);});A.g2=true;
    },0);
    A.zt=setTimeout(function(){ndAniBitir(A,false);},3500);
    A.rzF=function(){kaRz(A);};window.addEventListener('resize',A.rzF);
    A.hedef=function(){var f=ndFlt(m.id);if(!f)return null;kaGorun(f);return kaRaf(f);};
    A.otIptal=kaOtur(function(){var f=ndFlt(m.id);if(!f)return 'x';kaGorun(f);var r=f.getBoundingClientRect();return window.innerWidth+','+window.innerHeight+','+r.left+','+r.top+','+r.width+','+r.height;},function(){
      A.otIptal=null;A.hazir=true;if(A.hCb){var f=A.hCb;A.hCb=null;f();}
    },0,350);
    kapakSes();
    var k=kaAn(A,A.kapak,[{transform:'rotateY(-112deg)',opacity:0},{transform:'rotateY(-70deg)',opacity:1,offset:.2},{transform:'rotateY(0deg)',opacity:1}],{duration:330,easing:'cubic-bezier(.45,.05,.55,.95)'});
    kaAn(A,A.gol,[{opacity:0},{opacity:1}],{duration:330,easing:'ease-in'});
    if(A.kenar)kaAn(A,A.kenar,[{opacity:0},{opacity:0,offset:.7},{opacity:1}],{duration:330});
    k.onfinish=adim2;A.zt2=setTimeout(adim2,700);
    function adim2(){   // klips yerine oturur
      if(A.bitti||A.c2)return;A.c2=true;clearTimeout(A.zt2);
      if(!A.lar){kucul();return;}
      klipsSes();
      var c=kaAn(A,A.lar,[{transform:'scale(1) rotateY(-170deg)',opacity:0},{transform:'scale(1) rotateY(-110deg)',opacity:1,offset:.5},{transform:'scale(1.03) rotateY(0deg)',opacity:1,offset:.85},{transform:'scale(1) rotateY(0deg)',opacity:1}],{duration:170,easing:'ease-in-out'});
      c.onfinish=kucul;A.zt2=setTimeout(kucul,500);
    }
    function kucul(){
      if(A.bitti||A.c3)return;clearTimeout(A.zt2);
      if(!A.hazir){A.hCb=kucul;return;}   // raf ölçümü (ekran oturması) bitmeden küçülme başlamaz
      A.c3=true;
      var T=A.hedef();
      A.say.style.visibility='hidden';A.gol.style.visibility='hidden';   // kapak tam kapalı: köşelerden sayfa taşmasın
      if(!T){kaSol(A);return;}
      A.kucul=true;
      kaGit(A,T,380,function(){ndAniBitir(A,false);});
      kaAn(A,A.ort,[{opacity:1},{opacity:0}],{duration:340,easing:'ease-out'});
    }
    return true;
  }
  // v329: soru defteri ve kitap — raftaki kutu ekran ortasına büyür, kapak açılır, sonra klasör görünümüne çapraz geçiş (git: mevcut açılış işlevi)
  function kaAcSade(btn,tur,git,o){
    var r=btn&&btn.getBoundingClientRect();
    if(azHareket()||!btn||!r.width||!r.height||!document.documentElement.animate){if(o.sesAz)o.sesAz();git();return;}
    var vw=window.innerWidth,vh=window.innerHeight,w=btn.offsetWidth||r.width,h=btn.offsetHeight||r.height,sc=Math.max(1,Math.min(vw*.5/w,vh*.42/h,2.4));   // v331: ekranı kaplamasın, ortada ölçülü büyüsün
    var A={tur:tur,kind:tur,btn:btn,bitti:false,an:[]};ND_ANI=A;KMESGUL=true;
    kaKur(A,btn,tur,{cx:vw/2,cy:vh*.5,w:w*sc,h:h*sc},null);
    btn.style.visibility='hidden';
    A.git=function(){if(A.gitti)return;A.gitti=true;git();};
    kaAn(A,A.ort,[{opacity:0},{opacity:1}],{duration:300,easing:'ease-out'},1);
    if(o.sesBasla)o.sesBasla();
    if(A.eg)kaAn(A,A.kl,[{transform:'rotate('+A.eg+'deg)'},{transform:'rotate(0deg)'}],{duration:400,easing:KA_EZ});
    A.zt=setTimeout(function(){A.git();ndAniBitir(A,false);},4000);
    A.kit.style.transform=kaDonus(A.L,{cx:A.r.cx,cy:A.r.cy,w:A.r.w,h:A.r.h});   // beklerken raftaki boyutta
    requestAnimationFrame(function(){requestAnimationFrame(function(){   // v331: ağır kare boyansın, sonra büyüsün
      if(A.bitti)return;
      kaGit(A,A.L,400,ac,{cx:A.r.cx,cy:A.r.cy,w:A.r.w,h:A.r.h},1);
      A.zt2=setTimeout(ac,1300);
    });});
    function ac(){
      if(A.bitti||A.a2)return;A.a2=true;clearTimeout(A.zt2);
      if(o.sesAc)o.sesAc();
      if(tur==='kb'){   // v350: Lex Odak'taki gibi kapak yalnız yarıya kadar aralanır (arkası görünmez, kapak kaybolmaz)
        var kk=A.kapak.querySelector('.kb-kap');
        if(kk)kaAn(A,kk,[{boxShadow:getComputedStyle(kk).boxShadow},{boxShadow:'-6px 6px 14px rgba(20,27,63,.35)'}],{duration:480,easing:'cubic-bezier(.5,.1,.3,1)'});
        var k=kaAn(A,A.kapak,[{transform:'rotateY(0deg)'},{transform:'rotateY(-72deg)'}],{duration:480,easing:'cubic-bezier(.5,.1,.3,1)'},1);
        k.onfinish=bit;A.zt2=setTimeout(bit,1200);return;
      }
      var kf=tur==='df'?[{transform:'rotateX(0deg)'},{transform:'rotateX(100deg)'}]:[{transform:'rotateY(0deg)'},{transform:'rotateY(-112deg)'}];
      var k=kaAn(A,A.kapak,kf,{duration:450,easing:'cubic-bezier(.4,.05,.3,1)'},1);
      k.onfinish=bit;A.zt2=setTimeout(bit,1200);
    }
    function bit(){
      if(A.bitti||A.a3)return;A.a3=true;clearTimeout(A.zt2);
      A.git();   // klasör görünümü kaplamanın altında kurulur
      kaAn(A,A.kok,[{opacity:1},{opacity:0}],{duration:240,easing:'ease-out'});
      A.zt2=setTimeout(function(){ndAniBitir(A,false);},270);
    }
  }
  $('nd-izgara').addEventListener('click',function(e){
    if(ndUzun){ndUzun=false;return;}
    if(e.target.closest('.nd-yeni')){ndShAc();return;}
    var uc=e.target.closest('.nd-uc');if(uc){menuAc(uc.getAttribute('data-uc'));return;}
    var b=e.target.closest('.nd-df');if(b)ndAc(b,b.getAttribute('data-nd'),b.getAttribute('data-ders'));
  });
  // uzun basış: ⋮ ile aynı menü (yalnız kendi oluşturduğu defterler)
  var ndUzun=false,ndUT=0,ndUX=0,ndUY=0;
  function ndUDur(){clearTimeout(ndUT);ndUT=0;}
  $('nd-izgara').addEventListener('pointerdown',function(e){
    ndUzun=false;ndUDur();
    var h=e.target.closest('.nd-hucre'),u=h&&h.querySelector('.nd-uc');if(!u||e.target.closest('.nd-uc')||e.button>0)return;
    ndUX=e.clientX;ndUY=e.clientY;
    ndUT=setTimeout(function(){ndUT=0;ndUzun=true;try{navigator.vibrate&&navigator.vibrate(15);}catch(x){}menuAc(u.getAttribute('data-uc'));},500);
  });
  $('nd-izgara').addEventListener('pointermove',function(e){if(ndUT&&Math.hypot(e.clientX-ndUX,e.clientY-ndUY)>10)ndUDur();});
  ['pointerup','pointercancel','pointerleave'].forEach(function(t){$('nd-izgara').addEventListener(t,ndUDur);});
  // yeni defter formu
  var ndSh=$('kt-not-sheet'),ndKagit='kare';
  function ndKagitSec(k){
    ndKagit=k;
    [].forEach.call($('nd-sh-kagit').querySelectorAll('[data-k]'),function(b){var on=b.getAttribute('data-k')===k;b.classList.toggle('sec',on);b.setAttribute('aria-pressed',on?'true':'false');});
  }
  function ndShAc(){
    $('nd-sh-ad').value='';ndKagitSec('kare');
    var u=$('nd-sh-uyari');u.hidden=true;u.textContent='';
    ndSh.hidden=false;
    if(window.LEX_GERI)window.LEX_GERI.ekle('kt-not-sheet',function(){ndShKapat(true);});
    setTimeout(function(){try{$('nd-sh-ad').focus();}catch(e){}},50);
  }
  function ndShKapat(geriden){
    if(ndSh.hidden)return;
    ndSh.hidden=true;
    if(!geriden&&window.LEX_GERI)window.LEX_GERI.dus('kt-not-sheet');
  }
  ndSh.addEventListener('click',function(e){if(e.target.getAttribute&&e.target.getAttribute('data-kapat'))ndShKapat(false);});
  $('nd-sh-kagit').addEventListener('click',function(e){var b=e.target.closest('[data-k]');if(b)ndKagitSec(b.getAttribute('data-k'));});
  $('nd-sh-iptal').addEventListener('click',function(){ndShKapat(false);});
  var ndOlusuyor=false;
  async function ndShOlustur(){
    if(ndOlusuyor)return;
    var ad=($('nd-sh-ad').value||'').replace(/\s+/g,' ').trim().slice(0,40),u=$('nd-sh-uyari');
    if(!ad){u.textContent='Defterine bir ad yaz.';u.hidden=false;$('nd-sh-ad').focus();return;}
    ndOlusuyor=true;
    try{
      var m=await ndYap(ad,ndKagit,null);
      ndShKapat(false);ciz();
      ndAc(null,m.id);
    }catch(e){u.textContent=hataMesaji(e);u.hidden=false;}
    finally{ndOlusuyor=false;}
  }
  $('nd-sh-olustur').addEventListener('click',ndShOlustur);
  $('nd-sh-ad').addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();ndShOlustur();}});

  // açık defter: tek sayfa öğesi; kâğıt çizgileri yalnız CSS ile çizilir (çizgilere karışmaz)
  var ndGez=$('kt-nd-gez'),ndAtla=$('kt-nd-atla'),ndNo=$('kt-nd-no');
  function ndSayfaYaz(g){if(!g.ndS)return;sayfaEl.classList.add('nd-say');sayfaEl.setAttribute('aria-label','İçindekiler');sayfaEl.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/></svg><span>'+g.ndS.n+' / '+ND_SAYFA+'</span>';}
  function ndOk(g){$('kt-nd-geri').disabled=g.ndS.n<=1;$('kt-nd-ileri').disabled=g.ndS.n>=ND_SAYFA;}
  function ndCiltGuncelle(g){
    var s=g.ndS,b=$('kt-nd-cilt');if(!s||!b)return;
    b.hidden=!(s.n===ND_SAYFA&&(notlar(g)[ND_SAYFA]||[]).length);
  }

  // ---- Kalemle başlık yazma (yalnız Android uygulaması: yerel eklenti MfElYazisi, ML Kit el yazısı tanıma) ----
  // Kalem modunda başlık şeridine kalemle yazılan vuruşlar deftere değil geçici tampona girer; durunca tanınıp aday çipleri çıkar.
  var EYH=null,EYS=null;   // model durumu: null bilinmiyor, 'kontrol', true hazır, false indirilmemiş, 'iniyor', 'hata'
  function eyP(){try{var C=window.Capacitor;return (C&&C.isNativePlatform&&C.isNativePlatform()&&C.Plugins&&C.Plugins.MfElYazisi)||null;}catch(e){return null;}}
  var EY_TIK='<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function eyKur(g,s,sar,bi){
    if(!eyP())return;
    var cv=document.createElement('canvas');cv.className='nd-ey-cv';sar.appendChild(cv);
    var br=document.createElement('div');br.className='nd-ey-bar';br.hidden=true;sar.appendChild(br);
    ['pointerdown','click'].forEach(function(o){br.addEventListener(o,function(ev){ev.stopPropagation();});});
    s.eyV=[];s.eyCv=cv;s.eyBar=br;s.eyBi=bi;s.eyTok=0;s.eyT=0;s.eyAk=null;s.eyPen=false;
    bi.addEventListener('mousedown',function(ev){if(s.eyPen)ev.preventDefault();});   // kalemle yazarken klavye açılmasın
    // Android'in kendi "kalemle metin kutusuna yaz" özelliği düzenlenebilir kutuda kalemi yakalıyordu: kutu salt okunur durur,
    // parmakla dokunulunca (klavye) yazılabilir olur
    bi.readOnly=true;
    bi.addEventListener('blur',function(){bi.readOnly=true;});
    bi.addEventListener('pointerdown',function(ev){
      var ok=ev.pointerType==='pen'||(ev.pointerType==='touch'&&CZ.acik&&!CZ.kalemVar);
      if(!ok||G!==g||g.ndBusy||EYH==='hata'||!eyP()){bi.readOnly=false;return;}
      ev.preventDefault();ev.stopPropagation();s.eyPen=true;
      try{bi.setPointerCapture(ev.pointerId);}catch(x){}
      clearTimeout(s.eyT);s.eyTok++;
      var r=bi.getBoundingClientRect(),dpr=Math.min(window.devicePixelRatio||1,2),pw=Math.max(1,Math.round(r.width*dpr)),ph=Math.max(1,Math.round(r.height*dpr));
      if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph;s.eyV=[];}
      if(!s.eyV.length)s.eyT0=ev.timeStamp;
      s.eyR=r;s.eyD=dpr;
      s.eyAk={id:ev.pointerId,p:[],x0:ev.clientX,y0:ev.clientY,ta:ev.timeStamp,boy:0,ci:0};
      if(EYH===null&&eyP())eyDurum(g,s);
      eyNokta(s,ev);
      if(s.eyBar&&!s.eyBar.hidden&&s.eyKip==='aday')eyBarYaz(g,s,'yaz');
    });
    function son(ev){
      var a=s.eyAk;if(!a||a.id!==ev.pointerId)return;
      s.eyAk=null;s.eyPen=false;
      try{bi.releasePointerCapture(ev.pointerId);}catch(x){}
      if(ev.type==='pointercancel'||(!s.eyV.length&&a.boy<6&&ev.timeStamp-a.ta<450)){   // dokunuş: klavye ile yazma
        if(ev.type==='pointerup'){bi.readOnly=false;try{bi.focus();}catch(x){}}
        eyCiz(s);return;
      }
      if(a.p.length)s.eyV.push(a.p);
      eyCiz(s);eyBarYaz(g,s,'yaz');
      s.eyT=setTimeout(function(){eyTani(g,s);},900);
    }
    bi.addEventListener('pointermove',function(ev){
      var a=s.eyAk;if(!a||a.id!==ev.pointerId)return;
      var l=ev.getCoalescedEvents?ev.getCoalescedEvents():null;
      if(l&&l.length)l.forEach(function(e2){eyNokta(s,e2);});else eyNokta(s,ev);
      a.boy=Math.max(a.boy,Math.hypot(ev.clientX-a.x0,ev.clientY-a.y0));
      if(!s.eyRaf)s.eyRaf=requestAnimationFrame(function(){s.eyRaf=0;eyCizEk(s);});   // karede bir, yalnız yeni parça
    });
    bi.addEventListener('pointerup',son);bi.addEventListener('pointercancel',son);
  }
  function eyNokta(s,ev){
    var a=s.eyAk,r=s.eyR;if(!a||!r)return;
    a.p.push(Math.round((ev.clientX-r.left)*10)/10,Math.round((ev.clientY-r.top)*10)/10,Math.max(0,Math.round(ev.timeStamp-s.eyT0)));
  }
  function eyCiz(s){   // şeritteki canlı mürekkep: ince çizgi
    var cv=s.eyCv;if(!cv)return;
    var x=cv.getContext('2d'),k=s.eyD||1,L=s.eyV.slice();if(s.eyAk)L.push(s.eyAk.p);
    if(s.eyBi)s.eyBi.classList.toggle('ey-yaz',L.length>0);   // mürekkep varken yer tutucu/eski başlık gizlensin
    x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.setTransform(k,0,0,k,0,0);
    x.strokeStyle='#1B2559';x.lineWidth=1.6;x.lineCap='round';x.lineJoin='round';
    L.forEach(function(p){
      x.beginPath();x.moveTo(p[0],p[1]);
      if(p.length<=3)x.lineTo(p[0]+.1,p[1]);
      for(var i=3;i<p.length;i+=3)x.lineTo(p[i],p[i+1]);
      x.stroke();
    });
  }
  // canlı çizimde yalnız son çizilen noktadan sonrasını ekle (tüm mürekkebi her harekette baştan çizmek uzun yazıda kalemi geride bırakıyordu)
  function eyCizEk(s){
    var cv=s.eyCv,a=s.eyAk;if(!cv||!a)return;
    var p=a.p,n=p.length;if(n<3)return;
    var x=cv.getContext('2d'),k=s.eyD||1;
    if(s.eyBi&&!s.eyBi.classList.contains('ey-yaz'))s.eyBi.classList.add('ey-yaz');
    x.setTransform(k,0,0,k,0,0);x.strokeStyle='#1B2559';x.lineWidth=1.6;x.lineCap='round';x.lineJoin='round';
    var i=Math.max(0,a.ci-3);
    x.beginPath();x.moveTo(p[i],p[i+1]);
    if(n<=3)x.lineTo(p[0]+.1,p[1]);
    for(var j=i+3;j<n;j+=3)x.lineTo(p[j],p[j+1]);
    x.stroke();a.ci=n;
  }
  function eyIptal(s){   // tamponu ve şeridi temizle
    if(!s||!s.eyBar)return;
    clearTimeout(s.eyT);s.eyTok++;s.eyV=[];s.eyAk=null;s.eyPen=false;s.eyAday=null;s.eyKip='';
    s.eyBar.hidden=true;s.eyBar.textContent='';if(s.eyBi)s.eyBi.classList.remove('ey-yaz');
    if(s.eyCv){var x=s.eyCv.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,s.eyCv.width,s.eyCv.height);}
  }
  function eyDu(t,c,f){var b=document.createElement('button');b.type='button';b.className=c;if(t.charAt(0)==='<')b.innerHTML=t;else b.textContent=t;b.addEventListener('click',function(ev){ev.preventDefault();f();});return b;}
  // kip: yaz (✓ tanı + Sil) · tani · aday · indir · iniyor · hata · bos
  function eyBarYaz(g,s,kip,ek){
    var br=s.eyBar;if(!br)return;
    s.eyKip=kip;br.textContent='';br.hidden=false;
    function ileti(t){var d=document.createElement('span');d.className='nd-ey-msg';d.textContent=t;br.appendChild(d);}
    var sil=function(){eyIptal(s);};
    if(kip==='yaz'){
      var t=eyDu(EY_TIK,'nd-ey-tik',function(){eyTani(g,s);});t.setAttribute('aria-label','Yazıyı tanı');br.appendChild(t);
      br.appendChild(eyDu('Sil','nd-ey-sil',sil));
    }else if(kip==='tani'){ileti('Tanınıyor…');}
    else if(kip==='aday'){
      s.eyAday=ek;
      ek.forEach(function(c,i){br.appendChild(eyDu(c,'nd-ey-cip'+(i===0?' on':''),function(){eyKabul(g,s,c);}));});
      var o=eyDu(EY_TIK,'nd-ey-tik',function(){eyKabul(g,s,ek[0]);});o.setAttribute('aria-label','İlk adayı seç');br.appendChild(o);
      br.appendChild(eyDu('Sil','nd-ey-sil',sil));
    }else if(kip==='indir'){
      ileti('El yazısı tanıma hazırlanıyor.');
      br.appendChild(eyDu('Şimdi indir','nd-ey-cip on',function(){eyIndir(g,s);}));
      br.appendChild(eyDu('Sil','nd-ey-sil',sil));
    }else if(kip==='iniyor'){ileti('El yazısı tanıma hazırlanıyor…');}
    else if(kip==='hata'){ileti('İndirilemedi, internet bağlantısını kontrol et');}
    else if(kip==='bos'){ileti('Okunamadı, yeniden yaz.');br.appendChild(eyDu('Sil','nd-ey-sil',sil));}
  }
  function eyKabul(g,s,c){
    if(G!==g||!g.nd||!c)return;
    if(s.bas)s.bas.value=c;
    ndBaslikYaz(g,s,c,true);eyIptal(s);
  }
  function eyDurum(g,s){
    var P=eyP();if(!P)return Promise.resolve(false);
    if(EYS)return EYS;
    if(EYH!==null)return Promise.resolve(EYH===true);
    EYH='kontrol';
    EYS=Promise.resolve().then(function(){return P.durum();}).then(function(r){EYH=r&&r.hazir?true:false;EYS=null;return EYH===true;},function(){EYH=false;EYS=null;return false;});
    return EYS;
  }
  // açık defterde şeritte bekleyen mürekkep varsa (model inerken yazılmış) şimdi tanı
  function eyBekleyen(){
    var g=G,s=g&&g.nd&&g.sayfalar&&g.sayfalar[0];
    if(s&&s.eyV&&s.eyV.length)eyTani(g,s);else if(s&&s.eyBar&&s.eyKip==='iniyor')eyIptal(s);
  }
  // Android uygulamasında model, açılıştan bir süre sonra sormadan arka planda bir kez indirilir (~20 MB)
  function eyArkaPlan(){
    var P=eyP();if(!P)return;
    eyDurum().then(function(hazir){
      if(hazir||EYH!==false)return;
      EYH='iniyor';
      Promise.resolve().then(function(){return P.indir();}).then(function(){EYH=true;eyBekleyen();},function(){
        EYH=false;   // sessiz deneme başarısız: kullanıcı yazınca "Şimdi indir" çıkar; sonraki açılışta yine denenir
        var g=G,s=g&&g.nd&&g.sayfalar&&g.sayfalar[0];if(s&&s.eyBar&&s.eyKip==='iniyor')eyBarYaz(g,s,'indir');
      });
    });
  }
  setTimeout(eyArkaPlan,15000);
  function eyIndir(g,s){
    var P=eyP();if(!P)return;
    EYH='iniyor';eyBarYaz(g,s,'iniyor');
    Promise.resolve().then(function(){return P.indir();}).then(function(){
      EYH=true;eyBekleyen();
    },function(){
      EYH='hata';
      if(G===g&&s.eyBar){eyBarYaz(g,s,'hata');setTimeout(function(){eyIptal(s);},4000);}   // klavyeye dön
    });
  }
  function eyTani(g,s){
    var P=eyP();if(!P||!s.eyV||!s.eyV.length||G!==g)return;
    clearTimeout(s.eyT);
    var tok=++s.eyTok;
    if(EYH==='kontrol'||EYH===null){   // model durumu henüz bilinmiyor: önce sor
      eyDurum(g,s).then(function(){if(tok===s.eyTok)eyTani2(g,s,tok);});return;
    }
    eyTani2(g,s,tok);
  }
  function eyTani2(g,s,tok){
    var P=eyP();if(!P||G!==g||tok!==s.eyTok||!s.eyV.length)return;
    if(EYH==='iniyor'){eyBarYaz(g,s,'iniyor');return;}   // indirme sürüyor: bitince eyBekleyen tanımayı başlatır
    if(EYH!==true){eyBarYaz(g,s,EYH==='hata'?'hata':'indir');return;}
    eyBarYaz(g,s,'tani');
    var r=s.eyR||s.bas.getBoundingClientRect();
    P.tani({vurus:s.eyV,w:Math.round(r.width),h:Math.round(r.height),onYazi:''}).then(function(res){
      if(G!==g||tok!==s.eyTok)return;
      var l=((res&&res.adaylar)||[]).filter(function(x){return x&&String(x).trim();}).slice(0,3);
      if(l.length)eyBarYaz(g,s,'aday',l);else eyBarYaz(g,s,'bos');
    },function(){if(G===g&&tok===s.eyTok)eyBarYaz(g,s,'bos');});
  }
  function notDefterAc(g){
    var m=g.m;g.nd=true;g.nw=1000;g.nh=1414;
    var sar=document.createElement('div');sar.className='kt-nd-sayfa kt-nd-'+(m.kagit||'bos');
    var n=Math.max(1,Math.min(ND_SAYFA,parseInt(m.sayfa,10)||1));
    var bi=document.createElement('input');bi.type='text';bi.className='nd-bas';bi.maxLength=60;bi.placeholder='Konu başlığı';
    bi.setAttribute('aria-label','Konu başlığı');bi.setAttribute('autocomplete','off');bi.setAttribute('enterkeyhint','done');
    bi.value=(m.baslik&&m.baslik[n])||'';sar.appendChild(bi);   // çizim katmanının altında kalır (canvas pointer-events:none)
    var s={n:n,w:g.nw,h:g.nh,el:sar,canvas:sar,cw:0,ch:0,bas:bi};
    bi.addEventListener('input',function(){ndBaslikYaz(g,s,bi.value,false);});
    bi.addEventListener('blur',function(){ndBaslikYaz(g,s,bi.value,true);});
    bi.addEventListener('keydown',function(ev){if(ev.key==='Enter'){ev.preventDefault();bi.blur();}ev.stopPropagation();});
    eyKur(g,s,sar,bi);
    g.sayfalar=[s];g.ndS=s;
    ic.innerHTML='';ic.appendChild(sar);
    ndGez.hidden=false;ndAtla.hidden=true;
    cizAc();   // v321: kalem defterle aynı karede açılır (önceden 90 ms sonra: ikinci yerleşim kayması); sayfa, çubuk dahil son yerleşime göre ölçeklenir
    if(CZ.acik&&CZ.sig)g.zoom=sigZoom(g);
    notOlcek(g);duzLh=kaydir.clientHeight;ndOk(g);ndCiltGuncelle(g);
    sayfaEl.classList.add('kt-nd-tik');sayfaEl.setAttribute('role','button');sayfaEl.setAttribute('tabindex','0');sayfaEl.setAttribute('aria-label','Sayfaya git');
  }
  function notOlcek(g){
    var s=g.ndS;if(!s)return;
    var w=Math.max(136,kaydir.clientWidth-16);duzLw=kaydir.clientWidth;
    var k=Math.max(4,Math.round(w*g.zoom/34)),gen=k*34,yuk=Math.round(gen*1.414);   // kareler tam piksel: ızgara bulanmaz
    s.el.style.width=gen+'px';s.el.style.height=yuk+'px';s.el.style.setProperty('--k',k+'px');
    s.cw=gen;s.ch=yuk;
    ndSayfaYaz(g);notKatman(g,s);
    if(s.eyV&&s.eyV.length)eyIptal(s);
  }
  function ndBaslikYaz(g,s,v,bitti){
    if(G!==g||!g.nd)return;
    var t=String(v||'').replace(/\s+/g,' ').trim().slice(0,60),m=g.m;
    if(!m.baslik||typeof m.baslik!=='object')m.baslik={};
    var eski=m.baslik[s.n]||'';
    if(t)m.baslik[s.n]=t;else delete m.baslik[s.n];
    if(bitti&&s.bas&&s.bas.value!==t)s.bas.value=t;
    if(t!==eski||bitti)notYaz(g,bitti);
  }
  // v310: sayfa kıvrılması — sağ alt köşeden sola doğru soyulur (geri: tersi). Katlama çizgisi dönen bir çerçevede durur;
  // kalan sayfa ile kıvrık arka yüz çerçevenin iki yanında overflow:hidden kutularıdır (yalnız transform; clip-path/yerleşim yok)
  function sayfaSes(){
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      if(!KAC)KAC=new C();
      var ac=KAC;if(ac.state==='suspended'&&ac.resume)ac.resume();
      if(!KNOISE){var n=Math.floor(ac.sampleRate*.6),b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0),i;for(i=0;i<n;i++)d[i]=Math.random()*2-1;KNOISE=b;}
      var t=ac.currentTime+.01,sr=ac.createBufferSource(),f=ac.createBiquadFilter(),h=ac.createBiquadFilter(),g=ac.createGain();
      sr.buffer=KNOISE;f.type='bandpass';f.Q.value=.7;f.frequency.setValueAtTime(2400,t);f.frequency.exponentialRampToValueAtTime(5600,t+.17);
      h.type='highpass';h.frequency.value=1100;
      g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.2,t+.03);g.gain.exponentialRampToValueAtTime(.07,t+.1);g.gain.exponentialRampToValueAtTime(.0001,t+.18);
      sr.connect(f);f.connect(h);h.connect(g);g.connect(ac.destination);sr.start(t,Math.random()*.3);sr.stop(t+.2);
    }catch(e){}
  }
  function ndKopya(g,s,n,kopya){   // sayfanın görüntüsü: kâğıt + konu başlığı + çizgiler
    var d=document.createElement('div');d.className='nd-cv-pg kt-nd-'+(g.m.kagit||'bos');
    d.style.width=s.cw+'px';d.style.height=s.ch+'px';d.style.setProperty('--k',s.el.style.getPropertyValue('--k'));
    var b=g.m.baslik&&g.m.baslik[n];
    if(b){var h=document.createElement('div');h.className='nd-bas nd-bas-st';h.textContent=b;d.appendChild(h);}
    if(s.not){var c=document.createElement('canvas');c.className='kt-not';c.width=s.not.width;c.height=s.not.height;
      if(kopya)c.getContext('2d').drawImage(s.not,0,0);else notCizHedef(g,c,n);
      d.appendChild(c);}
    return d;
  }
  function ndKivrim(s,pg){
    var W=s.cw,H=s.ch,F0=.87,hyp=Math.ceil(Math.hypot(W,H))+4,vt=Math.ceil(W*Math.sin(F0))+4,KH=H+vt+4;
    function e(c,ata){var d=document.createElement('div');d.className=c;if(ata)ata.appendChild(d);return d;}
    var lay=e('nd-cv'),fr=e('nd-cv-fr',lay),ra=e('nd-cv-k',fr),fl=e('nd-cv-k',fr);
    [ra,fl].forEach(function(k){k.style.left=-hyp+'px';k.style.top=-vt+'px';k.style.width=hyp+'px';k.style.height=KH+'px';});
    pg.classList.add('nd-cv-i');ra.appendChild(pg);
    var gl=e('nd-cv-gl',ra);gl.style.width=Math.round(W*.1)+'px';
    var ar=e('nd-cv-arka',fl);ar.style.width=W+'px';ar.style.height=H+'px';
    var fg=e('nd-cv-fg',fl);fg.style.width=Math.round(W*.16)+'px';
    s.el.appendChild(lay);
    function yaz(p){   // p: 0 = sayfa yerinde, 1 = tamamen soyuldu
      var q=p*p*(3-2*p),ph=F0*Math.pow(1-q,.85),c=Math.cos(ph),sn=Math.sin(ph),Q=W*c+H*sn;
      var t=Q*(1-q)-.03*Q*q,fx=t*c,fy=t*sn;
      fr.style.transform='translate('+fx+'px,'+fy+'px) rotate('+ph+'rad)';
      var ters='rotate('+(-ph)+'rad) translate('+(-fx)+'px,'+(-fy)+'px)';
      pg.style.transform='translate('+hyp+'px,'+vt+'px) '+ters;
      ar.style.transform='translate('+hyp+'px,'+vt+'px) scale(-1,1) '+ters;
      lay.style.visibility=q<=0?'hidden':'';
    }
    return {lay:lay,yaz:yaz};
  }
  function ndGit(g,n,yon){
    var s=g.ndS;if(!s)return;
    n=Math.max(1,Math.min(ND_SAYFA,n|0));
    if(n===s.n||g.ndBusy||CZ.ciziyor)return;
    var uzak=Math.abs(n-s.n)>1;
    yon=yon||(n>s.n?1:-1);
    var el=s.el,onceki=s.n;
    function degis(){
      s.n=n;g.m.sayfa=n;CZ.geri=[];eyIptal(s);secTemizle();
      if(s.bas)s.bas.value=(g.m.baslik&&g.m.baslik[n])||'';
      notCiz(g,s);ndSayfaYaz(g);ndOk(g);ndCiltGuncelle(g);notYaz(g);
    }
    if(s.bas&&document.activeElement===s.bas)s.bas.blur();
    sayfaSes();
    if(azHareket()||!el.animate){degis();return;}
    g.ndBusy=true;
    if(uzak){   // uzak sayfa: kısa solma
      var a1=el.animate([{opacity:1},{opacity:0}],{duration:110,easing:'ease-in'});
      a1.onfinish=function(){
        if(G!==g)return;
        degis();var a2=el.animate([{opacity:0},{opacity:1}],{duration:140,easing:'ease-out'});
        a2.onfinish=a2.oncancel=function(){g.ndBusy=false;};
      };
      return;
    }
    var ileri=yon>0,cv=ndKivrim(s,ndKopya(g,s,ileri?onceki:n,ileri));
    var D=450,t0=0,bitti=false;
    function son(){
      if(bitti)return;bitti=true;
      if(G===g&&!ileri)degis();
      if(cv.lay.parentNode)cv.lay.parentNode.removeChild(cv.lay);
      g.ndBusy=false;
    }
    if(ileri)degis();   // yeni sayfa (çizgileriyle) altta hazır; eski sayfa kıvrılırken kendi çizgilerini taşır
    cv.yaz(ileri?0:1);
    function kare(ts){
      if(bitti)return;
      if(G!==g||g.kapali){bitti=true;g.ndBusy=false;return;}
      if(!t0)t0=ts;
      var p=Math.min(1,(ts-t0)/D);
      cv.yaz(ileri?p:1-p);
      if(p>=1)son();else requestAnimationFrame(kare);
    }
    requestAnimationFrame(kare);
    setTimeout(son,D+600);
  }
  $('kt-nd-geri').addEventListener('click',function(){var g=G;if(g&&g.nd)ndGit(g,g.ndS.n-1,-1);});
  $('kt-nd-ileri').addEventListener('click',function(){var g=G;if(g&&g.nd)ndGit(g,g.ndS.n+1,1);});
  // İçindekiler: başlıklı sayfalar + sayfa numarasıyla gitme
  var ndAra=$('kt-nd-ara'),ndListeEl=$('kt-nd-liste'),ndBosEl=$('kt-nd-bos');
  function ndIcListe(){
    var g=G;if(!g||!g.nd)return;
    var b=g.m.baslik||{},q=String(ndAra.value||'').toLocaleLowerCase('tr').trim(),h=[],k;
    for(k in b)if(b[k])h.push([parseInt(k,10),String(b[k])]);
    h.sort(function(x,y){return x[0]-y[0];});
    ndAra.hidden=h.length<=8;
    var sn=q?h.filter(function(x){return x[1].toLocaleLowerCase('tr').indexOf(q)>=0;}):h;
    ndListeEl.innerHTML=sn.map(function(x){return '<button type="button" class="nd-ic-sat" data-s="'+x[0]+'"><b>s. '+x[0]+'</b><span> — '+esc(x[1])+'</span></button>';}).join('');
    ndListeEl.hidden=!sn.length;
    ndBosEl.hidden=!!sn.length;
    ndBosEl.textContent=h.length?'Eşleşen başlık yok.':'Henüz başlık yok. Sayfanın üstündeki satıra konu yazabilirsin.';
  }
  function ndAtlaAc(){
    var g=G;if(!g||!g.nd)return;
    if(!ndAtla.hidden){ndAtla.hidden=true;return;}
    ndAra.value='';ndIcListe();
    ndAtla.hidden=false;ndNo.value=g.ndS.n;
  }
  function ndAtlaKapat(){
    ndAtla.hidden=true;
  }
  function ndAtlaGit(){
    var g=G;if(!g||!g.nd)return;
    var n=parseInt(ndNo.value,10);
    if(!(n>=1))n=1;
    ndAtlaKapat();ndGit(g,Math.min(ND_SAYFA,n));
  }
  ndAra.addEventListener('input',ndIcListe);
  ndListeEl.addEventListener('click',function(e){
    var b=e.target.closest('.nd-ic-sat'),g=G;if(!b||!g||!g.nd)return;
    var n=parseInt(b.getAttribute('data-s'),10);
    ndAtlaKapat();ndGit(g,n);
  });
  sayfaEl.addEventListener('click',ndAtlaAc);
  $('kt-nd-ic').addEventListener('click',ndAtlaAc);
  sayfaEl.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();ndAtlaAc();}});
  $('kt-nd-git').addEventListener('click',ndAtlaGit);
  ndNo.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();ndAtlaGit();}else if(e.key==='Escape')ndAtlaKapat();});
  $('kt-nd-atla-kapat').addEventListener('click',ndAtlaKapat);
  document.addEventListener('keydown',function(e){
    var g=G;if(!g||!g.nd||e.target&&/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;
    if(e.key==='ArrowRight')ndGit(g,g.ndS.n+1,1);else if(e.key==='ArrowLeft')ndGit(g,g.ndS.n-1,-1);
  });
  // kalem kapalıyken sağdan sola / soldan sağa kaydırınca sayfa çevrilir
  var NSW=null;
  kaydir.addEventListener('touchstart',function(e){
    var g=G;if(!g||!g.nd||CZ.acik||e.touches.length!==1||(e.target.closest&&e.target.closest('.nd-bas'))){NSW=null;return;}
    var t=e.touches[0];NSW={x:t.clientX,y:t.clientY,t:Date.now()};
  },{passive:true});
  kaydir.addEventListener('touchend',function(e){
    var w=NSW;NSW=null;var g=G;if(!w||!g||!g.nd||CZ.acik||PN)return;
    var t=e.changedTouches[0],dx=t.clientX-w.x,dy=t.clientY-w.y;
    if(Date.now()-w.t>700||Math.abs(dx)<70||Math.abs(dy)>Math.abs(dx)*.6)return;
    if(kaydir.scrollWidth>kaydir.clientWidth+4)return;   // yakınlaştırılmışsa kaydırma
    ndGit(g,g.ndS.n+(dx<0?1:-1),dx<0?1:-1);
  },{passive:true});
  // 80. sayfa dolunca yeni cilt önerisi
  var ndCiltYapiyor=false;
  $('kt-nd-cilt').addEventListener('click',async function(){
    var g=G;if(!g||!g.nd||ndCiltYapiyor)return;
    ndCiltYapiyor=true;
    try{
      var m=g.m,mt=/^(.*) (\d+)\. cilt$/.exec(m.ad),taban=mt?mt[1]:m.ad,no=mt?parseInt(mt[2],10)+1:2;
      var y=await ndYap(taban+' '+no+'. cilt',m.kagit||'kare',m.ders);
      if(G!==g)return;
      kapat();if(window.LEX_GERI)window.LEX_GERI.dus('kt-gor');
      ciz();gorAc(y.id);
    }catch(e){bildir(hataMesaji(e));}
    finally{ndCiltYapiyor=false;}
  });
  function ndKapat(g){
    if(!g.nd)return;
    ndGez.hidden=true;ndAtla.hidden=true;$('kt-nd-cilt').hidden=true;
    sayfaEl.classList.remove('kt-nd-tik','nd-say');sayfaEl.removeAttribute('role');sayfaEl.removeAttribute('tabindex');sayfaEl.removeAttribute('aria-label');
    if(g.m.sanal&&!notSay(g.m)){var i=st.meta.indexOf(g.m);if(i>=0)st.meta.splice(i,1);}   // boş hazır defter saklanmaz
  }

  // ---------- dışa açılan ----------
  window.LEX_KUT=function(){
    if(G)return;
    return yenile();
  };
  sekme=sekmeOku();bolUygula();
  if(window.indexedDB)yenile();else ciz();
})();

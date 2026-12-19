
(function(){
  var $=function(i){return document.getElementById(i);};
  var saat=$('pm-saat'),bb=$('pm-basla'),sy=$('pg-sayac');if(!saat||!bb||!sy)return;
  var az=matchMedia('(prefers-reduced-motion: reduce)');
  // Geçiş süresi/eğrisi Lex Odak ile aynı (CSS --oeT/--oeE); eski 'mf-hafif' otomatik hafif mod kaldırıldı, anahtarlar temizlenir
  try{localStorage.removeItem('mf-hafif');localStorage.removeItem('mf-hafif-n');localStorage.removeItem('mf-hafif2');localStorage.removeItem('mf-hafif2-n');}catch(e){}
  function sure(){return az.matches?0:620;}
  window.MF_HAFIF=function(){return false;};
  // yüksekliği ölçerek yumuşak katla / aç
  // iki aşamalı: katla1 yazar ve (animasyonlu ise) 2. aşamayı döndürür; katla tek öğe için ikisini arka arkaya çalıştırır
  function katla1(e,k,aninda,hm){
    if(!e)return;var tok=(e._oeTok||0)+1;e._oeTok=tok;
    var bitir=function(){if(e._oeTok!==tok)return;if(k){e.style.height='0px';}else{e.classList.remove('oe-kt');e.style.height='';e.style.overflow='';e.style.boxSizing='';}mo.takeRecords();};   // kendi yazımımız önbelleği düşürmesin
    if(k){
      if(e._oeK)return;e._oeK=1;e.inert=true;e.setAttribute('aria-hidden','true');
      e.classList.remove('seans-gizli');
      var h=aninda?0:(hm!=null?hm:e.getBoundingClientRect().height);   // anında kapanışta yükseklik kullanılmaz: ölçüp yerleşim zorlama
      e.style.boxSizing='border-box';e.style.overflow='hidden';
      if(aninda||!sure()||!h){e.classList.add('oe-kt','oe-kapan');e.style.height='0px';return;}
      e.classList.remove('oe-kt');e.style.height=h+'px';
      return function(){e.classList.add('oe-kt','oe-kapan');e.style.height='0px';setTimeout(bitir,sure()+60);};
    }else{
      if(!e._oeK)return;e._oeK=0;e.inert=false;e.removeAttribute('aria-hidden');e.classList.remove('seans-gizli');
      e.classList.remove('oe-kt','oe-kapan');e.style.height='auto';
      var h2=aninda?0:(e._oeH2!=null?e._oeH2:e.getBoundingClientRect().height);e._oeH2=null;
      if(aninda||!sure()||!h2){e.style.height='';e.style.overflow='';e.style.boxSizing='';return;}
      e.classList.add('oe-kapan');e.style.height='0px';
      return function(){e.classList.add('oe-kt');e.classList.remove('oe-kapan');e.style.height=h2+'px';setTimeout(bitir,sure()+60);};
    }
  }
  function katla(e,k,aninda){var f=katla1(e,k,aninda,(k&&!aninda&&gec(e))?e._oeC:null);if(f){void e.offsetHeight;f();}}
  /* Açık yükseklik önbelleği: katlanan kök öğelerin (hedefler + maskot) açık yüksekliği boştayken (dinlenme yerleşiminde) bir kez ölçülür, basışta yeniden ölçülmez.
     cg: geçerlilik sayacı; boyut/yazı tipi/tema olayı ve kök içindeki her içerik değişimi artırır (mo). */
  var cg=1,pT=0,tSon=0,mo=new MutationObserver(function(r){var m=etki(r);if(m){cgA('içerik'+(dAc?'('+ad(m.target)+')':''));planla(700);}});
  /* Teşhis (yalnız ölçüm modu, js/32-olcum.js): dAc modu, cgR önbellek düşme nedenleri (cg değerine göre halka), olR olc sıfırlama nedeni, TD bu basışın kaydı */
  var dAc=false,cgR=[],olR='',olPen='-',TD=null,TL=0;
  try{dAc=localStorage.getItem('mf-olcum')==='1';}catch(_){}
  addEventListener('mf-olcum-degisti',function(){try{dAc=localStorage.getItem('mf-olcum')==='1';}catch(_){dAc=false;}});
  function cgA(ne){cg++;bek=[];if(dAc)cgR[cg&63]=ne;}
  function olS(ne){olK=0;if(dAc)olR=ne;}
  function lap(a){if(!TD)return;var t=performance.now();if(TD.ad[a]===undefined)TD.sr.push(a);TD.ad[a]=(TD.ad[a]||0)+(t-TL);TL=t;}
  function neden(e){if(!e._oeR)return 'izlenmiyor';if(e._oeC==null)return 'ölçülmemiş';var g=e._oeG,r={},i,k=[];if(cg-g>63)return 'eski';
    for(i=g+1;i<=cg;i++)r[cgR[i&63]||'?']=1;for(i in r)k.push(i);return k.join('+');}
  function tdOnb(hl,on){var L=hl.concat([mk]),i,e,tp={},ok=0,top=0,r,k=[];
    var mK=!on||maskotsuz;for(i=0;i<L.length;i++){e=L[i];if(!e||!((i<hl.length?on:mK)?!e._oeK:!!e._oeK))continue;top++;if(gec(e))ok++;else{r=neden(e);tp[r]=(tp[r]||0)+1;}}
    for(r in tp)k.push(r+':'+tp[r]);
    TD.onb=!top?'ilgili öğe yok':ok===top?'geçerli '+ok+'/'+top:'geçersiz('+k.join(',')+') '+ok+'/'+top+' geçerli';}
  function katNot(d){if(!window.MF_OLC_NOT)return;var ad=d.sr.map(function(a){return a+' '+Math.round(d.ad[a]);}).join('/');
    window.MF_OLC_NOT('katlama','katlama: odak='+(d.on?'aç(Başlat)':'kapat(Duraklat)')+' kip='+d.kip+' yol='+d.yol+' önbellek='+d.onb+' olc='+(d.olc.length?d.olc.join('+'):'çağrılmadı')+
      ' flip='+d.flip+' ölçülen='+(d.top+d.ac+d.kap)+'(toplu '+d.top+', açılan '+d.ac+', kapanış '+d.kap+') adımlar '+ad);}
  function ilg(m){var t=m.target;t=t.nodeType===1?t:t.parentNode;return !(t&&t.closest&&t.closest(GW<760?'.tb-sayfa,#tb-yol':'.tb-sayfa'));}   // üst bantta sayfa başlığı (tarih) değişimi yüksekliği etkilemez; yol kartı (08-tablet) yalnız tablette görünür, telefonda gizli kartın her yeniden çizimi önbelleği düşürmesin
  /* Yüksekliği değiştirebilecek ilk kayıt (yoksa null). Değeri aynı kalan yazımlar (aynı içeriğin yeniden yazılması: 08-tablet ciz() 30 sn'de, 07-sinif-sinav kartGuncelle 60 sn'de, 13-koc-mesaj ciz),
     aynı değere atanan öznitelik/metin ve erişilebilirlik öznitelikleri önbelleği düşürmez; düşen önbellek boşta (sayaç görünürken) prime ile yeniden ölçülür */
  /* Yerleşimi etkilemeyen öznitelik/sınıf değişimleri (ör. Başlat'ta #pm-sinav'ın disabled olması): kök öğelerin ALTINDAKİ bu öğeler için prime anındaki hesaplanmış yerleşim stili
     (display, boyut, boşluk, yazı...) anlık görüntü olarak saklanır; katlıyken/öncesinde gelen öznitelik değişimi önbelleği hemen düşürmez, bekletilir ve önbellek gerekince (gec) görüntüyle karşılaştırılır:
     aynıysa önbellek geçerli kalır, farklıysa düşer. Görüntüsü olmayan öğe (ilk kez değişen) eski kuralla düşürür ve izlenir listesine alınır; childList/characterData bu yoldan geçmez. */
  var bek=[],snp=new WeakMap(),snCg=0,izl=[],LP=['display','position','float','boxSizing','width','height','minWidth','minHeight','maxWidth','maxHeight','paddingTop','paddingRight','paddingBottom','paddingLeft','marginTop','marginRight','marginBottom','marginLeft','borderTopWidth','borderRightWidth','borderBottomWidth','borderLeftWidth','fontSize','fontWeight','fontFamily','lineHeight','letterSpacing','textTransform','whiteSpace','gap','flexGrow','flexShrink','flexBasis','flexDirection','flexWrap','alignSelf','order','overflow','verticalAlign'];
  function snF(e){var l=e.getElementsByTagName('*'),n=l.length,i,j,c,s='';if(n>12)return null;
    for(i=-1;i<n;i++){c=getComputedStyle(i<0?e:l[i]);for(j=0;j<LP.length;j++)s+=c[LP[j]]+'|';s+=';';}
    return s;}
  function ert(t){   // true: değişim bekletildi (önbellek düşmez)
    if(!t||t.nodeType!==1)return false;
    if(snCg===cg&&snp.has(t)){if(bek.indexOf(t)<0)bek.push(t);return true;}
    if(!t._oeR&&!t._oeL&&izl.length<64){t._oeL=1;izl.push(t);}   // kök değil: bir sonraki prime'da görüntüsü alınır
    return false;}
  function dogrula(){var b=bek,i,e;if(!b.length)return;bek=[];
    for(i=0;i<b.length;i++){e=b[i];if(!e.isConnected||snF(e)!==snp.get(e)){cgA('içerik'+(dAc?'('+ad(e)+')':''));return;}}}
  function snAl(){if(snCg===cg)return;var i,e,v;
    for(i=0;i<izl.length;i++){e=izl[i];if(!e.isConnected){snp.delete(e);continue;}v=snF(e);if(v==null)snp.delete(e);else snp.set(e,v);}
    snCg=cg;}
  var NG=/^(aria-|title$|tabindex$|role$)/;
  function ayni(a,b){var n=a.length,i;if(n!==b.length)return false;for(i=0;i<n;i++)if(!a[i].isEqualNode(b[i]))return false;return true;}
  function etki(r){var i,m;for(i=0;i<r.length;i++){m=r[i];if(!ilg(m))continue;
      if(m.type==='attributes'){if(NG.test(m.attributeName)||m.oldValue===m.target.getAttribute(m.attributeName)||ert(m.target))continue;}
      else if(m.type==='characterData'){if(m.oldValue===m.target.data)continue;}
      else if(ayni(m.removedNodes,m.addedNodes))continue;
      return m;}
    return null;}
  function ad(n){var s='',i=0,x;n=n&&n.nodeType===1?n:n&&n.parentNode;while(n&&n.nodeType===1&&i<3){x=n.id?'#'+n.id:n.tagName.toLowerCase()+(typeof n.className==='string'&&n.className?'.'+n.className.split(' ')[0]:'');s=s?s+'<'+x:x;if(n.id)break;n=n.parentNode;i++;}return s||'?';}
  function gec(e){if(bek.length)dogrula();return !!e&&e._oeR&&e._oeG===cg&&e._oeC!=null;}
  function sakla(e,h){if(e&&e._oeR){e._oeC=h;e._oeG=cg;}}
  // çok öğe: önce hepsini ölç (tek yerleşim; önbellek geçerliyse hiç ölçmez), sonra yaz, tek stil akışı zorlayıp animasyonu başlat
  // mE/mK: aynı toplu işte ters yönde katlanan tek ek öğe (maskot)
  function toplu(l,k,aninda,mE,mK){
    var L=mE?l.concat([mE]):l,n=l.length,h=[],f=[],o=[],i,e,ki;
    lap('diğer');
    if(!aninda&&sure()){
      for(i=0;i<L.length;i++){e=L[i];ki=i<n?k:mK;if(e&&ki&&!e._oeK){if(e.classList.contains('seans-gizli'))e.classList.remove('seans-gizli');if(gec(e))h[i]=e._oeC;else o.push(i);}}
      for(i=0;i<o.length;i++){e=L[o[i]];h[o[i]]=e.getBoundingClientRect().height;sakla(e,h[o[i]]);}
      var ac=[];   // açılacaklar: önce hepsi 'auto' yapılır, sonra hepsi okunur (öğe başına yaz-oku yerleşimi yok)
      for(i=0;i<L.length;i++){e=L[i];if(e&&!(i<n?k:mK)&&e._oeK&&e._oeH2==null){e.classList.remove('seans-gizli','oe-kt','oe-kapan');e.style.height='auto';ac.push(e);}}
      for(i=0;i<ac.length;i++)ac[i]._oeH2=ac[i].getBoundingClientRect().height;
      if(TD){TD.top=o.length;TD.ac=ac.length;}
    }
    lap('ölç');
    for(i=0;i<L.length;i++)f[i]=katla1(L[i],i<n?k:mK,aninda,h[i]);
    lap('yaz');
    var v=false;for(i=0;i<f.length;i++)if(f[i])v=true;
    if(v){void getComputedStyle(document.body).opacity;for(i=0;i<f.length;i++)if(f[i])f[i]();}
    lap('stil');   // yalnız stil akışı yeter (başlangıç değeri işlensin); yerleşim hesabı gerekmez
  }
  window.LV_KATLA=katla;
  function hedefler(){
    // MF: ilk kart içinde mod sekmeleri, tur sırası, bildirim satırı ve ayar bloğu (sınav/ders/süre/sıkı mod) katlanır
    var l=[document.querySelector('header.ust'),sy.querySelector('.pm-mod'),$('pm-domates'),sy.querySelector('.bl-satir'),sy.querySelector('.pm-ayar')];
    var ilk=sy.querySelector('section.kart');
    [].forEach.call(sy.children,function(c){if(c!==ilk&&c!==mk)l.push(c);});
    // ilk kartta pm-kutu dışındakiler (ör. masaüstü klavye kısayolu ipucu .tb-kisa) da katlanır
    if(ilk)[].forEach.call(ilk.children,function(c){if(!c.classList.contains('pm-kutu'))l.push(c);});
    l=l.filter(Boolean);
    l.forEach(function(e){if(!e._oeR){e._oeR=1;mo.observe(e,{childList:true,characterData:true,attributes:true,subtree:true,attributeOldValue:true,characterDataOldValue:true});
        ['pm-sinav','sn-say','pm-siki','pm-sik-bas'].forEach(function(i){var c=$(i);if(c&&e.contains(c)&&!c._oeL){c._oeL=1;izl.push(c);}});}});   // Başlat/Duraklat'ın bilinen yazdığı öğeler baştan izlenir; diğerleri ilk değişimde öğrenilir
    return l;
  }
  var mk=document.createElement('div');mk.className='oe-maskot';mk.id='oe-maskot';mk.setAttribute('aria-hidden','true');mk._oeR=1;
  var dg=document.querySelector('#pg-sayac .pm-dugmeler');if(dg&&dg.parentNode)dg.parentNode.insertBefore(mk,dg.nextSibling);
  var mkS=null;
  function maskot(){var as=!!($('pm-siki')&&$('pm-siki').checked);if(mkS===as&&mk.firstChild)return;mkS=as;
    mk.innerHTML='<div class="om-i"><svg viewBox="0 0 120 120"><use href="#'+(as?'mf-aslan':'mf-kedi')+'"/></svg></div>';}
  // pencere genişliği: innerWidth okuması yerleşim zorlar; yalnız boyut olaylarında yenilenir
  var GW=innerWidth;function genis(){return GW>=760;}
  function gvh(){var v=innerHeight;try{if(window.visualViewport&&visualViewport.height)v=Math.min(v,Math.round(visualViewport.height));}catch(_){}return v;}
  var olK=0,olKa='';   // olK: ölçü geçerli; pencere boyutu/yazı tipi/kadran değişmedikçe yeniden ölçülmez (resize, orientationchange, viewport, fonts, html sınıfı, kadran anahtarı, saat kutusu ölçüsü sıfırlar)
  var cgW=innerWidth;   // önbelleğin son düşürüldüğü pencere genişliği: kaydırma/adres çubuğu/klavye gibi yalnız yükseklik değişen resize'lar telefonda öğe yüksekliklerini etkilemez
  function sifirla(ne){var w=innerWidth,ayn=ne==='resize'&&w===cgW&&w<760;GW=w;cgW=w;olS(ne);if(!ayn)cgA(ne);planla(700);}
  addEventListener('resize',function(){sifirla('resize');});addEventListener('orientationchange',function(){sifirla('resize');});try{visualViewport.addEventListener('resize',function(){sifirla('resize');});}catch(_){}try{document.fonts.addEventListener('loadingdone',function(){sifirla('font');});}catch(_){}
  try{new MutationObserver(function(){olS('tema');cgA('tema');planla(700);}).observe(document.documentElement,{attributes:true,attributeFilter:['class']});}catch(_){}
  // değişmeyen değeri yazma (özel özellik yazımı tüm alt ağacın stilini bozar); sess: ilk gerçek yazımdan önce geçişsiz sınıfı ekle. Değer değiştiyse true döner
  function olc(sess){
    var ka=window.MF_KD_ANAHTAR?MF_KD_ANAHTAR():'';
    if(olK&&olKa===ka){if(TD)TD.olc.push('hayır(önbellek)');return false;}
    if(TD){var pn=innerWidth+'x'+gvh(),df=[];if(pn!==olPen)df.push('pencere '+olPen+'→'+pn);if(olKa!==ka)df.push('kadran '+olKa+'→'+ka);if(!df.length)df.push('olK=0:'+olR);TD.olc.push('evet('+df.join(' ')+')');olPen=pn;}
    var B=Math.max(saat.offsetWidth,saat.offsetHeight)||230,kdUzun=!saat.classList.contains('kd-dj'),gen=innerWidth>=760,nav=$('alt-nav');GW=innerWidth;
    var nr=nav?nav.getBoundingClientRect():null;
    // alttaki menü şeridi (mobil/dikey tablet) yer kaplar; yatay tablette menü solda dikey, yer kaplamaz
    var navH=(nr&&nr.left<5&&nr.width>=innerWidth*.9)?Math.max(0,innerHeight-nr.top):0;
    var avW=gen?(sy.clientWidth-60):(innerWidth-20);
    var H=gvh()-navH,EK=OE_EK+(gen?28:0),Wt=Math.min(avW,680),M,om,ust,S,I,LM;
    if(!kdUzun&&H-EK-64-10>=Wt){M=Math.round(Math.min(112,H-EK-10-Wt));}else{M=0;}
    maskotsuz=!M;om=(M||64)+'px';
    var kd=window.MF_KD_ORAN&&window.MF_KD_ORAN();
    if(kd){ // yeni kadranlar kare değil: ölçek, en-boy oranına (+ etiket) göre ekrana sığacak şekilde; animasyon yine transform (scale) ile akıcı
      var pw=(saat.parentNode&&saat.parentNode.clientWidth)||avW;
      // geniş ekranda sütunlar akarak birleşir (animasyon sürerken kart henüz dar): son genişliği kartın kenar payından hesapla
      if(gen){var kt=sy.querySelector('section.kart');if(kt&&saat.parentNode){var pay=kt.offsetWidth-saat.parentNode.clientWidth;pw=Math.max(pw,sy.clientWidth-pay);}}
      if(!gen)pw=innerWidth-12; // telefonda kadran kart kenarına takılmasın: ekran genişliğine yakın büyüsün
      var Wm=Math.min(pw,gen?760:560),Bw=saat.offsetWidth||300,Bh=Bw*kd.ra+kd.e;
      maskotsuz=true;M=0;om='64px';
      var Sk=Math.max(1,Math.min(Wm/Bw,(H-EK-12)/Bh));
      S=Sk;LM=(Bh*(Sk-1)/2).toFixed(1)+'px';ust=Math.max(8,Math.round((H-(Bh*Sk+EK))/2));
    }else{
      var W=Math.max(B,Math.min(Wt,H-EK-(M?M+10:0)));S=W/B;
      var bos=H-(W+EK+(M?M+10:0));ust=Math.max(8,Math.round(bos/2));LM=((W-B)/2).toFixed(1)+'px';
    }
    I=1/S;
    var ch=false,bd=document.body;
    function w(el,n,v){if(el.style.getPropertyValue(n)!==v){if(sess&&!ch)bd.classList.add('oe-olc');ch=true;el.style.setProperty(n,v);}}
    w(bd,'--omS',om);w(bd,'--oeUst',ust+'px');
    w(saat,'--lvS',S.toFixed(4));w(saat,'--lvI',I.toFixed(4));w(saat,'--lvM',LM);
    if(saat.offsetWidth){olK=1;olKa=ka;}
    return ch;
  }
  var acik=null,maskotsuz=false,OE_EK=115;
  var ortalaT=null;
  function ortala(){if(!acik||GW<760)return;var dg=sy.querySelector('.pm-dugmeler');if(!dg)return;
    var nav=$('alt-nav'),nr=nav?nav.getBoundingClientRect():null,navH=(nr&&nr.left<5&&nr.width>=innerWidth*.9)?Math.max(0,innerHeight-nr.top):0;
    var ust=saat.getBoundingClientRect().top,alt=dg.getBoundingClientRect().bottom,blok=alt-ust,H=gvh()-navH;
    var simdi=parseFloat(getComputedStyle(document.body).getPropertyValue('--oeUst'))||14,hedef=Math.max(8,Math.round(simdi+((H-blok)/2-ust)));
    if(Math.abs(hedef-simdi)>4)document.body.style.setProperty('--oeUst',hedef+'px');}
  addEventListener('resize',function(){if(acik){clearTimeout(ortalaT);ortalaT=setTimeout(ortala,300);}});
  // Tablette son (odak) yerleşimini geçişsiz, görünmeden ölçüp --oeUst'u baştan doğru ayarlar: geçiş bitince ikinci bir ortalama kayması olmasın
  function sonOlc(hl){
    if(GW<760)return;var B=document.body,had=B.classList.contains('lv-odak');
    var sv=hl.map(function(e){return[e,e.getAttribute('class'),e.getAttribute('style')];});
    B.classList.add('oe-olc','lv-odak');
    hl.forEach(function(e){e.classList.remove('seans-gizli');e.classList.add('oe-kapan');e.style.boxSizing='border-box';e.style.overflow='hidden';e.style.height='0px';});
    void B.offsetWidth;ortala();
    sv.forEach(function(a){if(a[1]==null)a[0].removeAttribute('class');else a[0].setAttribute('class',a[1]);if(a[2]==null)a[0].removeAttribute('style');else a[0].setAttribute('style',a[2]);});
    if(!had)B.classList.remove('lv-odak');
    void B.offsetWidth;B.classList.remove('oe-olc');void B.offsetWidth;
  }
  function sayacSayfasi(){return !/(^|\s)s-(program|istat|mantik|mevzuat|kutuphane)(\s|$)/.test(document.body.className);}
  // ---- Tablet geçişi (>=760px): sayfa düzeni geçiş sırasında HİÇ değişmez; kadran/düğmeler yalnız transform (FLIP, Web Animations), kartlar opacity ile akar.
  // Düzen (grid sütunları, kart yükseklikleri, kenar boşlukları) geçiş başında/sonunda tek seferde, görünmeden uygulanır; son görüntü eskisiyle birebir aynı.
  var gecisBit=null,gecisT2=0;
  function bitirGecis(){if(!gecisBit)return;var f=gecisBit;gecisBit=null;clearTimeout(gecisT2);f();}
  function easeCss(){try{return (getComputedStyle(document.documentElement).getPropertyValue('--oeE')||'ease').trim()||'ease';}catch(_){return 'ease';}}
  function dugmeler(){return [].filter.call(sy.querySelectorAll('.pm-dugmeler button'),function(b){return b.offsetWidth>0;});}
  function rects(l){return l.map(function(e){return e.getBoundingClientRect();});}
  // a kutusunu b kutusuna indiren dönüşüm: ters=true ise kimlikten o dönüşüme (açılış, düzen eski yerinde), değilse o dönüşümden kimliğe (kapanış)
  function flip(e,r0,r1,ters){ // r0: hedef görünüm, r1: gerçek düzen kutusu
    var dx=r0.left+r0.width/2-(r1.left+r1.width/2),dy=r0.top+r0.height/2-(r1.top+r1.height/2),sx=r0.width/(r1.width||1),sy=sx; // her zaman tekdüze ölçek (rakamlar/kadran asla esnemesin)
    var ters0={translate:dx.toFixed(1)+'px '+dy.toFixed(1)+'px',scale:sx.toFixed(4)+' '+sy.toFixed(4)},son={translate:'0px 0px',scale:'1 1'};
    try{if(e._flA)e._flA.cancel();e._flA=e.animate(ters?[son,ters0]:[ters0,son],{duration:sure(),easing:easeCss(),fill:ters?'forwards':'none'});}catch(_){}
  }
  function flipIptal(l){l.forEach(function(e){if(e._flA){try{e._flA.cancel();}catch(_){}e._flA=null;}});}
  function stilYika(){try{getComputedStyle(document.body).display;}catch(_){}} // yalnız stil hesabı (yerleşim yok)
  // Kadran içeriği: kutu (saat) yerine çocukları (svg, etiket) ayrı ayrı akıtılır; kutu yüksekliği farkı (kompakt kenar boşlukları) ölçeği esnetmesin
  function cocuklar(){return [].filter.call(saat.children,function(c){return c.getBoundingClientRect().width>0&&!c.matches('.pm-muzik,.ay-btn');});}
  // dijital: kompakt→açık kenar boşluğu (kd-bm) geçişi ilk başlatmada tablet akışına karışmasın: eski değerle ölç, geçiş sonunda uygula
  function bmOnce(){if(!saat.classList.contains('kd-dj')||saat._bmO==null||performance.now()-saat._bmT>250)return null;return {cur:saat.classList.contains('kd-bm'),pv:saat._bmO};}
  function bmYap(v){saat.classList.toggle('kd-bm',!!v);}
  function tabAc(hl){
    var B=document.body,bm=bmOnce();if(bm){bmYap(bm.pv);saat._bmK=true;}
    var bt=dugmeler(),kc=cocuklar(),r0=rects(kc.concat(bt)),had=B.classList.contains('lv-odak');
    olc();
    // son yerleşimi geçişsiz ve görünmeden ölç: tüm hedefler katlanmış + lv-odak; ortala() ile dikey ortalama da burada oturur
    var sv=hl.map(function(e){return[e,e.getAttribute('class'),e.getAttribute('style')];});
    B.classList.add('oe-olc','lv-odak');if(bm)bmYap(bm.cur);
    hl.forEach(function(e){e.classList.remove('seans-gizli');e.classList.add('oe-kapan');e.style.boxSizing='border-box';e.style.overflow='hidden';e.style.height='0px';});
    void B.offsetWidth;ortala();var r1=rects(kc.concat(bt));
    sv.forEach(function(a){if(a[1]==null)a[0].removeAttribute('class');else a[0].setAttribute('class',a[1]);if(a[2]==null)a[0].removeAttribute('style');else a[0].setAttribute('style',a[2]);});
    if(!had)B.classList.remove('lv-odak');if(bm)bmYap(bm.pv);
    stilYika();B.classList.remove('oe-olc'); // oe-olc kalkışı ile oe-gecis eklenişi aynı hesapta: süs geçişleri doğru başlar
    // görsel akış: yalnız transform/opacity (kompozitörde); süs sınıfı (oe-gecis) ilk kartın şeffaflaşması ve müzik düğmesinin solmasını CSS ile yürütür
    B.classList.add('oe-gecis');
    var ak=kc.concat(bt);ak.forEach(function(b,i){flip(b,r1[i],r0[i],true);});
    hl.forEach(function(e){e.inert=true;try{if(e._flO)e._flO.cancel();e._flO=e.animate([{opacity:1},{opacity:0}],{duration:450,easing:'ease',fill:'forwards'});}catch(_){}});
    gecisBit=function(){
      B.classList.add('oe-olc','lv-odak');B.classList.remove('oe-gecis');
      hl.forEach(function(e){if(e._flO){try{e._flO.cancel();}catch(_){}e._flO=null;}katla(e,true,true);});
      maskot();katla(mk,maskotsuz,true);
      if(bm){saat._bmK=false;bmYap(bm.cur);}flipIptal(ak);
      stilYika();B.classList.remove('oe-olc');
    };
    gecisT2=setTimeout(bitirGecis,sure()+30);
  }
  function tabKap(hl){
    var B=document.body,bm=bmOnce();if(bm)bmYap(bm.pv);
    var bt=dugmeler(),kc=cocuklar(),r0=rects(kc.concat(bt));
    // son (dinlenme) yerleşimine anında geç; süs sınıfı sürerken görünüm odaktaki gibi kalır, sonra CSS ile akar
    B.classList.add('oe-gecis','oe-olc');B.classList.remove('lv-odak');
    hl.forEach(function(e){katla(e,false,true);});katla(mk,true,true);if(bm)bmYap(bm.cur);
    void B.offsetWidth;var bt1=dugmeler(),kc1=cocuklar(),r1=rects(kc1.concat(bt1)),ak0=kc.concat(bt),ak1=kc1.concat(bt1);
    B.classList.remove('oe-olc');
    ak1.forEach(function(b,i){var j=ak0.indexOf(b);if(j>=0)flip(b,r0[j],r1[i],false);});
    hl.forEach(function(e){try{e.animate([{opacity:0},{opacity:1}],{duration:450,delay:100,easing:'ease',fill:'backwards'});}catch(_){}});
    B.classList.remove('oe-gecis');
  }
  // Çalışma açıkken (odak yerleşimi) yana kaydırma önizlemesi: gelen sekme, odak kenar boşluğuyla değil kesin yerleşimdeki yerinde belirsin; fark (px, çoğunlukla negatif) önizleme üst konumuna eklenir
  /* Kaydırma önizlemesi kökleri geçici olarak açıp kapatır ve eski haline döndürür: bu kendi yazımlarımız önbelleği düşürmesin (başkasının bekleyen değişimi önce işlenir) */
  function ozOnce(){var tm=etki(mo.takeRecords());if(tm)cgA('içerik'+(dAc?'('+ad(tm.target)+')':''));}
  window.MF_ODAK_FARK=function(){
    try{if(!acik||!document.body.classList.contains('lv-odak'))return 0;
      var B=document.body,m=$('pm');if(!m)return 0;ozOnce();var h=document.querySelector('header.ust'),t0=m.getBoundingClientRect().top;
      var a=h?[h.getAttribute('class'),h.getAttribute('style')]:null;
      B.classList.add('oe-olc');B.classList.remove('lv-odak');
      if(h){h.classList.remove('oe-kt','oe-kapan','seans-gizli');h.style.height='auto';h.style.overflow='';}
      var t1=m.getBoundingClientRect().top;
      B.classList.add('lv-odak');
      if(h){if(a[0]==null)h.removeAttribute('class');else h.setAttribute('class',a[0]);if(a[1]==null)h.removeAttribute('style');else h.setAttribute('style',a[1]);}
      void B.offsetWidth;B.classList.remove('oe-olc');mo.takeRecords();
      return t1-t0;}catch(e){return 0;}
  };
  // Yana kaydırırken Çalışma önizlemesi (sayaç çalışıyor): önizleme son odak yerleşimiyle gelir, kaydırma bitince hiçbir şey değişmez.
  // Gövdeye lv-odak ve önizleme sayfasının katlanabilirleri uygulanır; giden sayfanın kayması (.ana kenar boşluğu) yatay kaydırma dönüşümüne eklenen dikey ty ile giderilir. Başlık (paylaşılan) bitişe kadar açık kalır.
  var onz=null;
  window.MF_ODAK_ONIZLE=function(){
    try{if(onz)return onz.r;if(!/Duraklat/.test(bb.textContent)||sayacSayfasi())return null;
      var B=document.body,m=$('pm'),h=document.querySelector('header.ust');if(!m)return null;
      ozOnce();B.classList.add('oe-olc');var t0=m.getBoundingClientRect().top;
      B.classList.add('lv-odak');var hl=hedefler().filter(function(e){return e!==h;});
      hl.forEach(function(e){katla(e,true,true);});maskot();katla(mk,maskotsuz,true);
      olc();var t1=m.getBoundingClientRect().top,tf=t1;
      if(h){katla(h,true,true);tf=m.getBoundingClientRect().top;katla(h,false,true);}
      onz={hl:hl,t0:t0,r:{ty:t0-t1,top:tf-t0}};void B.offsetWidth;B.classList.remove('oe-olc');mo.takeRecords();return onz.r;
    }catch(e){onz=null;return null;}
  };
  // Tablette son dikey ortalama (ortala) kaydırma bitince uygulanırdı: önizleme konumlandıktan sonra bir kez burada uygula, ty/üst konumu yeniden hesapla
  window.MF_ODAK_ONIZLE_SON=function(){
    try{if(!onz||GW<760)return null;var B=document.body,m=$('pm'),h=document.querySelector('header.ust'),a0=acik;
      ozOnce();B.classList.add('oe-olc');acik=true;try{ortala();}finally{acik=a0;}
      var tr=m.style.transform;m.style.transform='';   // ölçüm kaydırma dönüşümü olmadan
      var t1=m.getBoundingClientRect().top,tf=t1;if(h){katla(h,true,true);tf=m.getBoundingClientRect().top;katla(h,false,true);}
      m.style.transform=tr;var t0=onz.t0;onz.r={ty:t0-t1,top:tf-t0};void B.offsetWidth;B.classList.remove('oe-olc');mo.takeRecords();return onz.r;
    }catch(e){return null;}
  };
  window.MF_ODAK_ONIZLE_KAPAT=function(kal){
    if(!onz)return;var o=onz;onz=null;if(kal)return;
    var B=document.body;ozOnce();B.classList.add('oe-olc');B.classList.remove('lv-odak');
    o.hl.forEach(function(e){katla(e,false,true);});katla(mk,true,true);void B.offsetWidth;B.classList.remove('oe-olc');mo.takeRecords();
  };
  function guncelle(){var _t=performance.now();try{return guncelle0.apply(this,arguments);}finally{if(window.MF_OLC_IS)MF_OLC_IS('sayaç katlama',_t);if(TD){var d=TD;TD=null;try{katNot(d);}catch(_){}}}}
  function guncelle0(aninda){
    var on=/Duraklat/.test(bb.textContent)&&sayacSayfasi();
    if(on===acik)return;var ilk=acik===null;acik=on;tSon=Date.now();
    if(dAc){TD={on:on,kip:'',yol:'',onb:'',olc:[],flip:'hayır',top:0,ac:0,kap:0,ad:{},sr:[]};TL=performance.now();}
    bitirGecis();
    var hl=hedefler(),B=document.body,uz=!aninda&&!ilk&&sure(),fl=on&&uz&&genis(),r0=null;   // FLIP yalnız tablet düzeninde (>=760 px) gerekir: dar ekranda kadran yeri değişmez
    var tm=etki(mo.takeRecords());if(tm)cgA('içerik'+(dAc?'('+ad(tm.target)+')':''));   // bu görevde başkasının yaptığı içerik değişimi önbelleği düşürsün; aşağıdaki kendi yazımlarımız sayılmaz
    if(TD){TD.kip=aninda?'anında':ilk?'ilk':uz?'animasyonlu':'animasyonsuz';TD.yol=genis()?'tablet':'telefon';tdOnb(hl,on);lap('hedef');}
    if(uz&&genis()&&saat.animate&&sy.querySelector('.pm-dugmeler')){
      if(TD){TD.yol='tablet '+(on?'aç':'kapat')+'(FLIP)';TD.flip='evet';}
      if(on){tabAc(hl);clearTimeout(ortalaT);ortalaT=setTimeout(ortala,sure()+120);window.scrollTo({top:0,behavior:az.matches?'auto':'smooth'});}else tabKap(hl);
      lap('tablet');mo.takeRecords();planla(on?1500:900);
      return;}
    gecisSon=uz?performance.now()+sure()+120:0;
    if(on){olc();if(uz)sonOlc(hl);}   // olc: önbellek geçerliyse ölçmez
    lap('olc');
    if(fl)r0=saat.getBoundingClientRect();
    // Kapanırken: önce son (dinlenme) yerleşiminde, geçişsiz ve TÜM hedefler açıkken ölç (FLIP); geçiş sürerken ölçmek 0fr sütununda şişmiş yükseklik veriyordu.
    // Önbellek geçerliyse (boşta, dinlenme yerleşiminde ölçülmüştü) bu ölçü bloğu (tam stil + yerleşim x3) atlanır.
    if(!on&&uz){
      var sv=hl.filter(function(e){return e._oeK;});
      if(sv.every(gec))sv.forEach(function(e){e._oeH2=e._oeC;});
      else{
        if(TD)TD.kap=sv.length;
        sv=sv.map(function(e){return[e,e.className,e.style.height];});
        B.classList.add('oe-olc');B.classList.remove('lv-odak');
        sv.forEach(function(a){a[0].classList.remove('oe-kt','oe-kapan');a[0].style.height='auto';});
        sv.forEach(function(a){a[0]._oeH2=a[0].getBoundingClientRect().height;sakla(a[0],a[0]._oeH2);});
        sv.forEach(function(a){a[0].className=a[1];a[0].style.height=a[2];});
        B.classList.add('lv-odak');void B.offsetWidth;B.classList.remove('oe-olc');void B.offsetWidth;
      }
    }
    lap('kapölç');
    if(!on)B.classList.remove('lv-odak');
    if(on)maskot();
    mk._oeH2=(on&&mk._oeK&&gec(mk))?mk._oeC:null;   // maskot açılırken yüksekliği önbellekten
    toplu(hl,on,aninda||ilk,mk,!on||maskotsuz);
    if(on)B.classList.add('lv-odak');
    // Açılış FLIP: tablette sınıf değişince dinlenme yerleşimi anında kalkar; fark kadar ters öteleyip 0'a oynat (Web Animations: stil yeniden hesaplatmadan)
    if(fl){var r1=saat.getBoundingClientRect(),dx=r0.left+r0.width/2-(r1.left+r1.width/2),dy=r0.top+r0.height/2-(r1.top+r1.height/2);
      if((Math.abs(dx)>.5||Math.abs(dy)>.5)&&saat.animate){
        try{if(saat._flA)saat._flA.cancel();var cs=getComputedStyle(document.documentElement);
          if(TD)TD.flip='evet';saat._flA=saat.animate([{translate:dx.toFixed(1)+'px '+dy.toFixed(1)+'px'},{translate:'0px 0px'}],{duration:sure(),easing:(cs.getPropertyValue('--oeE')||'ease').trim()||'ease'});}catch(_){}}}
    // geniş ekranda: geçiş bitince görünen bloğun (kadran → düğmeler) gerçek yüksekliğini ölçüp dikeyde tam ortala
    if(on){clearTimeout(ortalaT);ortalaT=setTimeout(ortala,(aninda||ilk)?60:sure()+120);}
    if(on&&!ilk&&!aninda)window.scrollTo({top:0,behavior:az.matches?'auto':'smooth'});
    mo.takeRecords();planla(on?1500:900);lap('son');
  }
  /* boşta, dinlenme yerleşiminde açık yükseklikleri bir kez ölç: basışta ölçüm/yerleşim zorlaması olmasın */
  function planla(ms){clearTimeout(pT);pT=setTimeout(function(){(window.requestIdleCallback||setTimeout)(prime);},ms);}
  function prime(){
    pT=0;if(acik!==false||document.hidden||!sayacSayfasi()||onz)return;
    if(Date.now()-tSon<1200){planla(600);return;}   // geçiş animasyonu sürerken dokunma
    if(!sy.offsetWidth)return;
    var hl=hedefler(),i,yaz=[];
    for(i=0;i<hl.length;i++){if(hl[i]._oeK||/oe-kt/.test(hl[i].className)){planla(600);return;}if(!gec(hl[i]))yaz.push(hl[i]);}
    olc();
    if(!yaz.length&&(maskotsuz||gec(mk))){snAl();return;}
    yaz.forEach(function(e){sakla(e,e.getBoundingClientRect().height);});
    if(!maskotsuz&&!gec(mk)){maskot();var sc=mk.className,sh=mk.style.height;mk.classList.remove('oe-kt','oe-kapan');mk.style.height='auto';var h=mk.getBoundingClientRect().height;mk.className=sc;mk.style.height=sh;sakla(mk,h);}
    snAl();mo.takeRecords();
  }
  // yükleme ekranı: ölçüler ilk Başlat'tan önce, beklemeden alınsın
  window.MF_ODAK_ON=function(){clearTimeout(pT);tSon=0;prime();};
  new MutationObserver(function(){guncelle(false);}).observe(bb,{childList:true,characterData:true,subtree:true});
  // Sekme değişimi (s-* sınıfları) sırasında odak yerleşimi geçişsiz, tek seferde değişir: yoksa gelen sekme dikey kayar, dönüşte kadran yeniden ölçeklenir
  var sonSekme='';
  // geçişsiz sınıfı stil hesaplandıktan SONRAKİ karede kaldır: eşzamanlı yerleşim zorlamaz (görünüm aynı: o iki karede de geçiş yok)
  var olT=0;function olBirak(){cancelAnimationFrame(olT);olT=requestAnimationFrame(function(){olT=requestAnimationFrame(function(){olT=0;document.body.classList.remove('oe-olc');});});}
  function sekmeOf(){var m=/(?:^|\s)(s-(?:program|istat|mantik|mevzuat|kutuphane))(?:\s|$)/.exec(document.body.className);return m?m[1]:'';}
  sonSekme=sekmeOf();
  new MutationObserver(function(){
    var yeni=sekmeOf(),B=document.body;
    if(yeni!==sonSekme){sonSekme=yeni;B.classList.add('oe-olc');bitirGecis();guncelle(true);if(acik){clearTimeout(ortalaT);ortala();}olBirak();if(!yeni)planla(700);return;}
    guncelle(true);
  }).observe(document.body,{attributes:true,attributeFilter:['class']});
  addEventListener('resize',function(){if(acik)olc();});
  // seansGizle, LV_KATLA'dan önce çalıştıysa seans-gizli ile gizlenmiş öğeleri katla durumuna al
  ['pm-ders-k','pm-odak-k','pm-ozel-k'].forEach(function(i){var e=$(i);if(e&&e.classList.contains('seans-gizli'))katla(e,true,true);});
  // odak açıkken sayfaya sonradan eklenen kartlar da katlansın
  // (boştayken eklenen kart de önbelleğe alınsın: önbellek düşmeyince kimse yeniden ölçmezdi)
  new MutationObserver(function(ms){var yeni=false;ms.forEach(function(m){if(m.addedNodes.length)yeni=true;});if(yeni)planla(700);if(!acik)return;ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){if(n.nodeType===1&&n!==mk&&n.parentNode===sy&&n!==sy.querySelector('section.kart'))katla(n,true,true);});});}).observe(sy,{childList:true});
  // Kadran kutusu sonradan ölçü değiştirir (yeni kadran yüklenince 230 → 340 px): odak ölçeği yanlış ölçüyle hesaplanıp taşacak kadar büyük kalmasın; ölçü değişince geçişsiz yeniden sığdır
  function goster(){if(!saat._gizIlk)return;saat._gizIlk=0;saat.style.visibility='';}
  // Odak geçişi sürerken (Başlat'a basınca kadran büyürken) kutu ölçüsü değişirse geçiş kesilmez: yalnız hedef ölçek yenilenir, CSS geçişi oradan yumuşakça devam eder.
  // (Geçişsiz oe-olc burada kadranı tek karede son boyutuna sıçratıyordu: telefonda 'sert açılma'.)
  var gecisSon=0;
  function yenidenSigdir(){if(!acik){goster();return;}olS('saat ölçüsü');if(performance.now()<gecisSon){olc();return;}
    var B=document.body,tb=genis();
    // telefonda geçişsiz sınıf ve zorlanan yerleşim yalnız ölçü gerçekten değiştiyse gerekir (olc değişmeyen değeri yazmaz)
    if(tb)B.classList.add('oe-olc');var ch=olc(!tb);
    if(tb){clearTimeout(ortalaT);ortala();}
    if(tb||ch){void B.offsetWidth;B.classList.remove('oe-olc');}
    if(window.MF_KD_ORAN&&saat.querySelector('svg.kd'))goster();}
  window.MF_ODAK_SIGDIR=yenidenSigdir;
  try{var roW=saat.offsetWidth,roH=saat.offsetHeight;new ResizeObserver(function(){var w=saat.offsetWidth,h=saat.offsetHeight;if(w===roW&&h===roH)return;roW=w;roH=h;yenidenSigdir();}).observe(saat);}catch(_){}
  (function(){var B=document.body;B.classList.add('oe-olc');guncelle(true);void B.offsetWidth;B.classList.remove('oe-olc');})();
  // Açılışta çalışan sayaç: kadran dosyası (19) henüz yüklenmedi, kadran yer tutucu ölçüsünde; yanlış ölçekle bir kare bile görünmesin, ilk doğru sığdırmaya kadar gizli
  if(acik&&!window.MF_KD_ORAN){saat._gizIlk=1;saat.style.visibility='hidden';setTimeout(function(){yenidenSigdir();goster();},1500);}
})();

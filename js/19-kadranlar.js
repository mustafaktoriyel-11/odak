// Kadranlar: Dijital (varsayılan), Zaman diski, Birim çember, Kum saati, Fibonacci spirali, Ay evreleri. (Eski İletki kadranı 22 Kasım'da kaldırıldı.)
// Seçim: Odak ayarlarında "Kadran" çipleri, localStorage 'mf-kadran'. Sayaç durumu 01-sayac.js ciz() → window.MF_KADRAN(s).
// Rakamlar: MF rakamları — yalnız doğru parçası ve çember yayıyla (cetvel + pergel) çizilmiş özel glifler; yalnız sayaçta kullanılır.
(function(){
  'use strict';
  var h=document.getElementById('pm-saat'),kap=document.getElementById('pm-kadran-c');if(!h||!kap)return;
  var NS='http://www.w3.org/2000/svg',K='mf-kadran',SECIM=[['dj','Dijital'],['zd','Zaman diski'],['bc','Birim çember'],['ks','Kum saati'],['fb','Fibonacci'],['ay','Ay evreleri']];
  var secim='dj';try{secim=localStorage.getItem(K)||'dj';}catch(e){}
  if(!SECIM.some(function(x){return x[0]===secim;}))secim='dj';
  function f(n){return n.toFixed(2);}
  // Kadran saniyede 4 kez çiziliyor: aynı değeri yeniden yazmak sayfadaki tüm MutationObserver'ları (21-secim, 14-sayac-katla, 08-tablet, 31-kilit) boşuna uyandırır; yalnız değişince yaz
  function yT(e,v){if(e.textContent!==v)e.textContent=v;}
  function yA(e,a,v){v=String(v);if(e.getAttribute(a)!==v)e.setAttribute(a,v);}
  function yS(e,a,v){if(e.style[a]!==v)e.style[a]=v;}
  function yH(e,v){if(e._h!==v){e._h=v;e.innerHTML=v;}}
  function iki(n){return (n<10?'0':'')+n;}
  // ---------- MF rakamları (60x100 kutu) ----------
  var GLIF={
   '0':'M10 32A20 20 0 0 1 50 32V68A20 20 0 0 1 10 68Z','1':'M17 25L33 12V88','2':'M12.5 31A18.5 18.5 0 1 1 45 43.5L12 88H50',
   '3':'M14 13H47L29 42A22 22 0 1 1 10.5 74','4':'M40 88V12L9 66H52','5':'M47 12H19L17 46A22 22 0 1 1 10.5 75',
   '6':'M42 11L12.5 52M8 64A22 22 0 1 0 52 64A22 22 0 1 0 8 64','7':'M10 12H50L23 88',
   '8':'M14 29A16 16 0 1 0 46 29A16 16 0 1 0 14 29M10 68A20 20 0 1 0 50 68A20 20 0 1 0 10 68',
   '9':'M18 89L47.5 48M52 36A22 22 0 1 0 8 36A22 22 0 1 0 52 36'};
  function rakamlar(str,boy,renk,kal){var k=boy/100,o='',cx=0;kal=kal||12;
    for(var i=0;i<str.length;i++){var c=str[i];
      if(c===':'){o+='<g transform="translate('+f(cx)+' '+f(-boy)+') scale('+k+')"><circle cx="12" cy="35" r="7.5" class="kd-v"/><circle cx="12" cy="68" r="7.5" class="kd-v"/></g>';cx+=24*k;continue;}
      o+='<path transform="translate('+f(cx)+' '+f(-boy)+') scale('+k+')" d="'+GLIF[c]+'" style="fill:none;stroke:'+renk+';stroke-width:'+kal+';stroke-linecap:round;stroke-linejoin:round"/>';cx+=66*k;}
    return [o,cx-6*k];}
  // ---------- durum ----------
  var S=null,djGecen=false;try{djGecen=localStorage.getItem('mf-kadran-gecen')==='1';}catch(e){}
  function kNow(){return S.calisiyor?Math.max(0,S.bitis-Date.now()):S.k;}
  // Kronometre (ileri): ilk saat 00:00:00 = dakika:saniye:salise, sonra 01:00:00 = saat:dakika:saniye.
  // Geri sayım: salise yok; 1 saatten azsa dakika:saniye, fazlaysa saat:dakika:saniye.  [büyük, küçük|null]
  function parcalar(k){
    if(S.serbest){var g=Math.max(0,S.toplam-k);
      if(g<3600000)return [iki(Math.floor(g/60000))+':'+iki(Math.floor(g%60000/1000)),iki(Math.floor(g%1000/10))];
      return [iki(Math.floor(g/3600000))+':'+iki(Math.floor(g%3600000/60000)),iki(Math.floor(g%60000/1000))];}
    var x=djGecen&&secim==='dj'?S.toplam-k:k,s=djGecen&&secim==='dj'?Math.floor(x/1000):Math.ceil(x/1000);
    if(s>=3600)return [iki(Math.floor(s/3600))+':'+iki(Math.floor(s%3600/60))+':'+iki(s%60),null];
    return [iki(Math.floor(s/60))+':'+iki(s%60),null];}
  function saliseVar(){return S&&S.serbest&&S.calisiyor&&(S.toplam-kNow())<3600000;}
  // Rakam grubu (#kd-z) HER ZAMAN odak (büyük) ölçüsünde çizilir; dinlenmede küçük görünüm CSS transform (ölçek+öteleme) ile verilir.
  // Böylece odak geçişinde viewBox/innerHTML değişmez; geçişi yalnız CSS (--oeT/--oeE) yürütür. bR/yR: dinlenme boyu/taban çizgisi, bF/yF: odak; mR/mF: sığması gereken en büyük genişlik
  function zOlc(p,b,renk){var kc=p[1]!=null,A=rakamlar(p[0],b,renk||'var(--kd-yazi)'),B=kc?rakamlar(':'+p[1],b*.42,'var(--kd-sn)'):['',0];return [A,B,A[1]+(kc?6+B[1]:0)];}
  function zBoy(p,boy,maxW){var m=zOlc(p,boy);return maxW&&m[2]>maxW?boy*maxW/m[2]:boy;}
  function zamanSvg(p,boy,y,renk){var kc=p[1]!=null,m=zOlc(p,boy,renk),A=m[0],B=m[1],x0=150-m[2]/2;
    return '<g transform="translate('+f(x0)+' '+y+')">'+A[0]+'</g>'+(kc?'<g transform="translate('+f(x0+A[1]+6)+' '+y+')">'+B[0]+'</g>':'');}
  function zYaz(k,bR,yR,bF,yF,renk,mR,mF){var p=parcalar(k),el=$('kd-z');if(!el)return;
    var kz=p[0]+'|'+p[1]+'|'+bR+','+yR+','+bF+','+yF+','+renk+','+mR+','+mF;if(el._k===kz)return;el._k=kz;   // aynı girdi: çizim ve stil yazımı yok
    var bf=zBoy(p,bF,mF),br=zBoy(p,bR,mR),h=zamanSvg(p,bf,yF,renk);
    if(el._h!==h){el._h=h;el.innerHTML=h;} // değişmediyse DOM'a dokunma (bc/ks her karede çiziliyor)
    el.style.setProperty('--kzk',(br/bf).toFixed(4));el.style.setProperty('--kzy',(yR-yF).toFixed(1));el.style.transformOrigin='150px '+yF+'px';}
  function oran(k){if(S.serbest)return ((S.toplam-k)%3600000)/3600000;return S.toplam?Math.min(1,Math.max(0,1-k/S.toplam)):0;}
    // ---------- çizimler ----------
  var svg=document.createElementNS(NS,'svg');svg.setAttribute('class','kd');svg.setAttribute('aria-hidden','true');svg.setAttribute('focusable','false');
  h.insertBefore(svg,h.querySelector('.pm-yazi'));
  var C=150,R=104,kurulan='';
  function $(i){return svg.querySelector('#'+i);}
  function L(id,a,b,c,d){var e=$(id);if(!e)return;e.setAttribute('x1',f(a));e.setAttribute('y1',f(b));e.setAttribute('x2',f(c));e.setAttribute('y2',f(d));}
  function kurBc(){
    var o='<line class="bc-eksen" x1="34" y1="150" x2="266" y2="150"/><line class="bc-eksen" x1="150" y1="266" x2="150" y2="34"/><path class="bc-dilim" id="bc-dilim"/><circle class="bc-cember" cx="150" cy="150" r="'+R+'"/>';
    var et=['0','π/2','π','3π/2'];
    for(var i=0;i<12;i++){var a=i*Math.PI/6,c=Math.cos(a),s=Math.sin(a);
      o+='<line class="bc-tik" x1="'+f(C+(R-6)*c)+'" y1="'+f(C-(R-6)*s)+'" x2="'+f(C+(R+6)*c)+'" y2="'+f(C-(R+6)*s)+'"/>';
      if(i%3===0)o+='<text class="bc-yazi" x="'+f(C+(R+22)*c)+'" y="'+f(C-(R+22)*s+4)+'">'+et[i/3]+'</text>';}
    o+='<path class="bc-ilerleme" id="bc-il"/><line class="bc-kesik" id="bc-k1"/><line class="bc-kesik" id="bc-k2"/><line class="bc-cos" id="bc-cos"/><line class="bc-sin" id="bc-sin"/>'+
      '<line class="bc-yaricap" id="bc-r"/><path class="bc-teta" id="bc-teta"/><text class="bc-etk" id="bc-tt">θ</text><text class="bc-etk bc-ec" id="bc-ec">cos θ</text><text class="bc-etk bc-es" id="bc-es">sin θ</text>'+
      '<g id="bc-oz" class="bc-oz" opacity="0"></g><circle class="bc-hale" id="bc-hale" r="13"/><circle class="bc-n" id="bc-n" r="7"/><circle cx="150" cy="150" r="3.5" class="kd-y"/><g id="kd-z"></g>';
    svg.setAttribute('viewBox','0 0 300 398');svg.innerHTML=o;}
  // Özel açılar: ibre 30°, 45°, 60° ve öteki bölgelerdeki karşılıklarından (12 nokta) geçerken o bölgenin köşesinde
  // koordinat (cos θ mavi, sin θ turuncu) ve radyan değeri belirir; yaklaşık 1,5 sn kalır, yumuşakça söner.
  var OZ=[[30,'√3','1','π','6'],[45,'√2','√2','π','4'],[60,'1','√3','π','3'],[120,'-1','√3','2π','3'],[135,'-√2','√2','3π','4'],[150,'-√3','1','5π','6'],
          [210,'-√3','-1','7π','6'],[225,'-√2','-√2','5π','4'],[240,'-1','-√3','4π','3'],[300,'1','-√3','5π','3'],[315,'√2','-√2','7π','4'],[330,'√3','-1','11π','6']];
  var ozSon=-1;
  function genis(t){var w=0;for(var i=0;i<t.length;i++)w+=(t[i]==='√'?8:t[i]==='π'?7.5:7.2);return w;}
  function kesir(x,pay,payda,cls){ // x: sol kenar; dönen: [svg, genişlik]
    var eks=pay.charAt(0)==='-',p=eks?pay.slice(1):pay,o='',w=0;
    if(eks){o+='<text x="'+f(x+1)+'" y="4" class="bc-oz-i '+cls+'">−</text>';x+=9;w+=9;}
    var gw=Math.max(genis(p),genis(payda))+4;
    o+='<text x="'+f(x+gw/2)+'" y="-3" class="bc-oz-p '+cls+'" text-anchor="middle">'+p+'</text><line x1="'+f(x)+'" y1="1" x2="'+f(x+gw)+'" y2="1" class="bc-oz-c '+cls+'"/><text x="'+f(x+gw/2)+'" y="13" class="bc-oz-p '+cls+'" text-anchor="middle">'+payda+'</text>';
    return [o,w+gw];}
  function ozKur(i){var z=OZ[i],o='',x=0,a;
    o+='<text x="0" y="5" class="bc-oz-i">(</text>';x=6;
    a=kesir(x,z[1],'2','bc-oz-cos');o+=a[0];x+=a[1]+2;
    o+='<text x="'+f(x)+'" y="5" class="bc-oz-i">,</text>';x+=8;
    a=kesir(x,z[2],'2','bc-oz-sin');o+=a[0];x+=a[1]+2;
    o+='<text x="'+f(x)+'" y="5" class="bc-oz-i">)</text>';x+=6;
    o+='<text x="'+f(x/2)+'" y="32" class="bc-oz-r" text-anchor="middle">θ = '+z[3]+'/'+z[4]+'</text>';
    var d=z[0],sag=d<90||d>270,ust=d<180,tx=sag?294-x:6,ty=ust?20:256;
    var g=$('bc-oz');g.innerHTML='<rect x="-6" y="-20" width="'+f(x+12)+'" height="58" rx="10" class="bc-oz-z"/>'+o;g.setAttribute('transform','translate('+f(tx)+' '+f(ty)+')');ozSon=i;}
  function ozCiz(th){var d=th*180/Math.PI,en=-1,fark=99;for(var i=0;i<OZ.length;i++){var u=Math.abs(d-OZ[i][0]);if(u<fark){fark=u;en=i;}}
    var op=Math.max(0,Math.min(1,(6-fark)/1.6));var g=$('bc-oz');if(!g)return;
    if(op>0&&en!==ozSon)ozKur(en);g.setAttribute('opacity',op.toFixed(2));}
  function cizBc(k){var p=((S.toplam-k)%60000)/60000,th=p*2*Math.PI,c=Math.cos(th),s=Math.sin(th),x=C+R*c,y=C-R*s;
    if(p<=0.0005){$('bc-il').setAttribute('d','');$('bc-dilim').setAttribute('d','');}
    else{var d='M'+(C+R)+' '+C+'A'+R+' '+R+' 0 '+(th>Math.PI?1:0)+' 0 '+f(x)+' '+f(y);$('bc-il').setAttribute('d',d);$('bc-dilim').setAttribute('d','M150 150L'+d.slice(1)+'Z');}
    L('bc-r',C,C,x,y);L('bc-k1',x,y,x,C);L('bc-k2',x,y,C,y);L('bc-cos',C,C,x,C);L('bc-sin',x,C,x,y);
    ['bc-n','bc-hale'].forEach(function(i){$(i).setAttribute('cx',f(x));$(i).setAttribute('cy',f(y));});
    ozCiz(th);
    var r=24;$('bc-teta').setAttribute('d',th<0.02?'':'M'+(C+r)+' '+C+'A'+r+' '+r+' 0 '+(th>Math.PI?1:0)+' 0 '+f(C+r*Math.cos(th))+' '+f(C-r*Math.sin(th)));
    var tm=th/2;$('bc-tt').setAttribute('x',f(C+38*Math.cos(tm)-4));$('bc-tt').setAttribute('y',f(C-38*Math.sin(tm)+4));
    $('bc-ec').setAttribute('x',f((C+x)/2-16));$('bc-ec').setAttribute('y',f(C+(s>=0?17:-9)));
    $('bc-es').setAttribute('x',f(x+(c>=0?8:-40)));$('bc-es').setAttribute('y',f((C+y)/2+4));
    zYaz(k,52,352,72,380,null,276,276);
    $('bc-tt').style.opacity=th>0.25&&th<6.1?1:0;$('bc-es').style.opacity=Math.abs(s)>0.18?1:0;$('bc-ec').style.opacity=Math.abs(c)>0.18?1:0;}
  // kum saati
  var UST=46,BOGAZ=150,ALT=254,KUM=0,taneler=[],sonSaat=-1,sonP=0,donT=0;
  function yan(y){var u=Math.min(1,Math.abs(y-BOGAZ)/(BOGAZ-UST));return 5+57*(1-Math.pow(1-u,2.2))*(u<.92?1:1-(u-.92)*1.2);}
  function alan(a,b){var t=0;for(var y=Math.ceil(a);y<=b;y++)t+=2*yan(y);return t;}
  function sev(fn,hedef,a,b){var lo=a,hi=b;for(var i=0;i<26;i++){var m=(lo+hi)/2;if(fn(m)>hedef)lo=m;else hi=m;}return (lo+hi)/2;}
  function camYol(){var s='M'+f(150-yan(UST))+' '+UST;for(var y=UST;y<=ALT;y+=2)s+='L'+f(150-yan(y))+' '+y;for(y=ALT;y>=UST;y-=2)s+='L'+f(150+yan(y))+' '+y;return s+'Z';}
  function kurKs(){KUM=0.82*alan(UST,BOGAZ);
    var o='<defs><linearGradient id="kdKum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="kd-st1"/><stop offset="1" class="kd-st2"/></linearGradient><clipPath id="kdKap"><path d="'+camYol()+'"/></clipPath></defs>';
    o+='<g id="ks-don" class="ks-don"><line class="ks-direk" x1="74" y1="40" x2="74" y2="260"/><line class="ks-direk" x1="226" y1="40" x2="226" y2="260"/>'+
      '<g clip-path="url(#kdKap)"><path id="ks-ust" fill="url(#kdKum)"/><path id="ks-alt" fill="url(#kdKum)"/><line class="ks-akis" id="ks-akis" x1="150" x2="150"/><g id="ks-tane"></g></g>'+
      '<path class="ks-cam" d="'+camYol()+'"/><path class="ks-parlak" d="M'+f(150-yan(70)+9)+' 70Q'+f(150-yan(100)+12)+' 108 '+f(150-yan(128)+8)+' 132"/>'+
      '<path class="ks-parlak" d="M'+f(150+yan(230)-12)+' 230Q'+f(150+yan(205)-16)+' 198 '+f(150+yan(182)-13)+' 177"/>'+
      '<rect class="ks-kapak" x="62" y="28" width="176" height="16" rx="8"/><rect class="ks-kapak" x="62" y="256" width="176" height="16" rx="8"/></g><g id="ks-bon"></g><g id="kd-z"></g>';
    svg.setAttribute('viewBox','0 0 300 398');svg.innerHTML=o;taneler=[];}
  function cizKs(k,dt){var p=oran(k),akan=S.calisiyor&&p>0&&p<1&&!donT;
    if(S.serbest){var saat=Math.floor((S.toplam-k)/3600000);if(sonSaat>=0&&saat>sonSaat)cevir();sonSaat=saat;}
    else if(sonP>0.02&&p===0&&!S.calisiyor)cevir();
    sonP=p;if(donT)p=1;
    var kal=KUM*(1-p),u=kal>0.5?sev(function(m){return alan(m,BOGAZ);},kal,UST,BOGAZ):BOGAZ,cuk=Math.min(10,(BOGAZ-u)*.35)*(p>0&&p<1?1:0);
    $('ks-ust').setAttribute('d',kal>0.5?'M80 '+f(u)+'L128 '+f(u)+'Q150 '+f(u+cuk*2)+' 172 '+f(u)+'L220 '+f(u)+'L220 '+BOGAZ+'L80 '+BOGAZ+'Z':'');
    var dol=KUM*p,a=dol>0.5?sev(function(m){return alan(m,ALT);},dol,BOGAZ,ALT):ALT,tepe=Math.min(16,(ALT-a)*.6+4)*(dol>0.5?1:0),gn=Math.max(14,yan(a)*.9);
    $('ks-alt').setAttribute('d',dol>0.5?'M80 '+ALT+'L80 '+f(a)+'L'+f(150-gn)+' '+f(a)+'Q150 '+f(a-tepe*2)+' '+f(150+gn)+' '+f(a)+'L220 '+f(a)+'L220 '+ALT+'Z':'');
    var ak=$('ks-akis');ak.setAttribute('y1',BOGAZ-2);ak.setAttribute('y2',f(a-tepe));ak.style.opacity=akan?.9:0;
    if(akan&&Math.random()<.5)taneler.push({y:BOGAZ,x:150+(Math.random()-.5)*2,v:40+Math.random()*30});
    var o='',hd=a-tepe;taneler=akan?taneler.filter(function(t){t.v+=420*dt;t.y+=t.v*dt;if(t.y>hd)return false;o+='<circle class="kd-v" cx="'+f(t.x)+'" cy="'+f(t.y)+'" r="1.4"/>';return true;}):[];
    $('ks-tane').innerHTML=o;
    var bo='';if(S.serbest){var n=Math.min(8,Math.floor((S.toplam-k)/3600000));for(var i=0;i<n;i++)bo+='<circle class="kd-v" cx="'+(150-(n-1)*7+i*14)+'" cy="286" r="4.5"/>';}
    $('ks-bon').innerHTML=bo;
    zYaz(k,52,356,72,382,null,276,276);}
  function cevir(){var g=$('ks-don');if(!g||donT)return;donT=1;g.classList.add('don');g.style.transform='rotate(180deg)';
    setTimeout(function(){g.classList.remove('don');g.style.transform='';donT=0;},900);}
  // zaman diski (Time Timer tarzı): kalan süre renkli dilim; dilimin kenarı saat yönünde 0'a doğru ilerler.
  // Ölçek süreye uyar (v302): 1, 5, 10, 15, 20, 30, 60 dk, sonra 60'ın katları; 1 dk'da etiketler saniye. Serbestte 60 dk (geçen süre büyür).
  // ZO: [ölçek dk, etiket sayısı, etiket adımı, birim]
  var ZR=100,zdOl=0,ZO=[[1,12,5,'sn'],[5,5,1,'dk'],[10,10,1,'dk'],[15,15,1,'dk'],[20,10,2,'dk'],[30,6,5,'dk'],[60,12,5,'dk']];
  function zdN(a,r){return [C+r*Math.sin(a),C-r*Math.cos(a)];}
  function kurZd(){
    var o='<circle class="zd-yuz" cx="150" cy="150" r="120"/>';
    for(var i=0;i<60;i++){var a=i*Math.PI/30,p=zdN(a,104),q=zdN(a,111);
      o+='<line class="zd-tik" id="zd-t'+i+'" x1="'+f(p[0])+'" y1="'+f(p[1])+'" x2="'+f(q[0])+'" y2="'+f(q[1])+'"/>';}
    for(i=0;i<15;i++)o+='<text class="zd-et" id="zd-e'+i+'"></text>';
    o+='<text class="zd-birim" id="zd-birim" x="160" y="19.5"></text><path class="zd-dilim" id="zd-dilim"/><line class="zd-kenar" id="zd-kenar" x1="150" y1="150"/><circle class="zd-dugme" cx="150" cy="150" r="15"/><circle cx="150" cy="150" r="4" class="kd-y"/><g id="kd-z"></g>';
    svg.setAttribute('viewBox','0 0 300 398');svg.innerHTML=o;zdOl=0;}
  function zdOlcek(){if(S.serbest)return ZO[6];var t=S.toplam/60000-1e-6;
    for(var i=0;i<ZO.length;i++)if(t<=ZO[i][0])return ZO[i];var m=Math.ceil(t/60)*60;return [m,12,m/12,'dk'];}
  function cizZd(k){var z=zdOlcek(),dk=z[0],n=z[1];
    if(dk!==zdOl){zdOl=dk;var uz=60/n;
      for(var i=0;i<60;i++){var u=i%uz===0,t=$('zd-t'+i),q=zdN(i*Math.PI/30,u?116:111);t.setAttribute('class','zd-tik'+(u?' u':''));t.setAttribute('x2',f(q[0]));t.setAttribute('y2',f(q[1]));}
      for(i=0;i<15;i++){var e=$('zd-e'+i);if(i>=n){e.textContent='';continue;}var c=zdN(-i*2*Math.PI/n,135);
        e.setAttribute('x',f(c[0]));e.setAttribute('y',f(c[1]+4.5));e.textContent=String(i*z[2]);}
      $('zd-birim').textContent=z[3];}
    var q=S.serbest?oran(k):Math.min(1,k/(dk*60000)),a=q*2*Math.PI,d='';
    if(q>=0.9999)d='M150 '+(C-ZR)+'A'+ZR+' '+ZR+' 0 1 1 150 '+(C+ZR)+'A'+ZR+' '+ZR+' 0 1 1 150 '+(C-ZR)+'Z';
    else if(q>0.0005){var p=zdN(-a,ZR);d='M150 150L'+f(p[0])+' '+f(p[1])+'A'+ZR+' '+ZR+' 0 '+(a>Math.PI?1:0)+' 1 150 '+(C-ZR)+'Z';}
    $('zd-dilim').setAttribute('d',d);
    var kn=$('zd-kenar'),pk=zdN(-a,ZR);kn.setAttribute('x2',f(pk[0]));kn.setAttribute('y2',f(pk[1]));kn.style.opacity=q>0.0005&&q<0.9999?1:0;
    zYaz(k,52,352,72,380,null,276,276);}
  // Fibonacci spirali: 1,1,2,3,5,8,13,21 kareleri (34×21 altın dikdörtgen). Spiral içten dışa çizilir;
  // her kareye kenarıyla orantılı süre düşer (yay uzunluğu), geçerli karenin çeyrek dairesi dolar.
  // FB: [x, y, kenar, merkez x, merkez y, başlangıç x, y, bitiş x, y] (birim kare), yaylar teğet sürekli.
  var FB=[[24,5,1,25,6,24,6,25,5],[25,5,1,25,6,25,5,26,6],[24,6,2,24,6,26,6,24,8],[21,5,3,24,5,24,8,21,5],[21,0,5,26,5,21,5,26,0],[26,0,8,26,8,26,0,34,8],[21,8,13,21,8,34,8,21,21],[0,0,21,21,0,21,21,0,0]],
      FS=8.4,FX=7.2,FY=16,FT=54,fbI=[];
  FB.forEach(function(b){var t0=Math.atan2(b[6]-b[4],b[5]-b[3]),t1=Math.atan2(b[8]-b[4],b[7]-b[3]),dl=t1-t0;
    while(dl>Math.PI)dl-=2*Math.PI;while(dl<-Math.PI)dl+=2*Math.PI;
    fbI.push({cx:FX+b[3]*FS,cy:FY+b[4]*FS,r:b[2]*FS,t0:t0,dl:dl,s:b[2]});});
  function fbN(g,u){var t=g.t0+g.dl*u;return [g.cx+g.r*Math.cos(t),g.cy+g.r*Math.sin(t)];}
  function fbYay(g,u){var p=fbN(g,u);return 'A'+f(g.r)+' '+f(g.r)+' 0 0 '+(g.dl>0?1:0)+' '+f(p[0])+' '+f(p[1]);}
  var FO=[.34,.3,.27,.24,.2,.17,.14,.11];
  function kurFb(){var o='',iz='',a=fbN(fbI[0],0);
    FB.forEach(function(b,i){var g=fbI[i],x=FX+b[0]*FS,y=FY+b[1]*FS,w=b[2]*FS;
      o+='<path class="fb-dilim" id="fb-d'+i+'" style="fill-opacity:'+FO[i]+'"/><rect class="fb-kare" x="'+f(x)+'" y="'+f(y)+'" width="'+f(w)+'" height="'+f(w)+'"/>';
      if(b[2]>=5){var fs=Math.min(30,w*.32);o+='<text class="fb-sayi" x="'+f(x+w/2)+'" y="'+f(y+w/2+fs*.35)+'" style="font-size:'+f(fs)+'px">'+b[2]+'</text>';}
      iz+=fbYay(g,1);});
    o+='<path class="fb-iz" d="M'+f(a[0])+' '+f(a[1])+iz+'"/><path class="fb-yol" id="fb-yol"/><text class="fb-oran" id="fb-oran" x="'+f(FX+0.7*FS)+'" y="'+f(FY+20.3*FS)+'"></text><circle class="bc-hale" id="fb-hale" r="11"/><circle class="bc-n" id="fb-n" r="6"/><g id="kd-z"></g>';
    svg.setAttribute('viewBox','0 0 300 304');svg.innerHTML=o;fbSon=-1;}
  function cizFb(k){var p=oran(k)*FT,a=fbN(fbI[0],0),d='M'+f(a[0])+' '+f(a[1]),uc=a;
    for(var i=0;i<fbI.length;i++){var g=fbI[i],u=Math.max(0,Math.min(1,(p-(i?fbOn[i]:0))/g.s)),dd=$('fb-d'+i);
      if(u<=0){dd.setAttribute('d','');continue;}
      var b=fbN(g,0);d+=fbYay(g,u);uc=fbN(g,u);
      dd.setAttribute('d','M'+f(g.cx)+' '+f(g.cy)+'L'+f(b[0])+' '+f(b[1])+fbYay(g,u)+'Z');}
    var ak=0;while(ak<fbI.length-1&&p>=fbOn[ak+1])ak++;if(ak!==fbSon){fbSon=ak;$('fb-oran').textContent=fbOran(ak);}
    $('fb-yol').setAttribute('d',p>0.01?d:'');
    ['fb-n','fb-hale'].forEach(function(i){$(i).setAttribute('cx',f(uc[0]));$(i).setAttribute('cy',f(uc[1]));});
    zYaz(k,52,262,72,292,null,276,276);}
  // Ardışık Fibonacci oranı altın orana yaklaşır: geçerli karede F(n)/F(n-1) gösterilir (ilk karede φ'nin kendisi)
  var fbSon=-1;function vir(x){return String(+x.toFixed(3)).replace('.',',');}
  function fbOran(i){return i<1?'φ ≈ 1,618':'φ ≈ '+FB[i][2]+'/'+FB[i-1][2]+' = '+vir(FB[i][2]/FB[i-1][2]);}
  var fbOn=[0];for(var j=1;j<FB.length;j++)fbOn.push(fbOn[j-1]+FB[j-1][2]);
  // Ay evreleri: süre ilerledikçe ay yeni aydan dolunaya büyür (aydınlık taraf sağda, Kuzey Yarımküre'den görünüş).
  // Evre açısı θ = oran·π; ayrım çizgisi (terminatör) yatay yarıçapı R·|cos θ| olan yarım elips. Çevrede turuncu ilerleme halkası.
  var AY=[150,140,92],ayEv='';
  function kurAy(){var x=AY[0],y=AY[1],r=AY[2],o='<defs><clipPath id="ayKes"><path id="ay-kes"/></clipPath></defs>';
    o+='<circle class="ay-iz" cx="'+x+'" cy="'+y+'" r="110"/><path class="ay-il" id="ay-il"/><circle class="ay-gok" cx="'+x+'" cy="'+y+'" r="'+r+'"/>';
    o+='<g clip-path="url(#ayKes)"><circle class="ay-isik" cx="'+x+'" cy="'+y+'" r="'+r+'"/>';
    [[-30,-34,17],[28,-8,12],[-14,30,22],[40,40,9],[-48,8,8],[10,-56,7],[52,-36,6]].forEach(function(c){o+='<circle class="ay-krater" cx="'+(x+c[0])+'" cy="'+(y+c[1])+'" r="'+c[2]+'"/>';});
    o+='</g><text class="ay-ad" id="ay-ad" x="150" y="276"></text><g id="kd-z"></g>';
    svg.setAttribute('viewBox','0 0 300 398');svg.innerHTML=o;ayEv='';}
  function cizAy(k){var p=oran(k),x=AY[0],y=AY[1],r=AY[2],th=p*Math.PI,rx=Math.abs(Math.cos(th))*r,d='';
    if(p>0.004)d='M'+x+' '+(y-r)+'A'+r+' '+r+' 0 0 1 '+x+' '+(y+r)+'A'+f(rx)+' '+r+' 0 0 '+(th<Math.PI/2?0:1)+' '+x+' '+(y-r)+'Z';
    $('ay-kes').setAttribute('d',d);
    var a=p*2*Math.PI,R2=110;$('ay-il').setAttribute('d',p<=0.0005?'':p>=0.9999?'M'+x+' '+(y-R2)+'A'+R2+' '+R2+' 0 1 1 '+x+' '+(y+R2)+'A'+R2+' '+R2+' 0 1 1 '+x+' '+(y-R2):
      'M'+x+' '+(y-R2)+'A'+R2+' '+R2+' 0 '+(a>Math.PI?1:0)+' 1 '+f(x+R2*Math.sin(a))+' '+f(y-R2*Math.cos(a)));
    var ad=p<0.04?'Yeni ay':p<0.46?'Hilal':p<0.54?'İlk dördün':p<0.96?'Şişkin ay':'Dolunay',
        ev=ad+' · %'+Math.round(50*(1-Math.cos(th)))+' aydınlık';
    if(ev!==ayEv){ayEv=ev;$('ay-ad').textContent=ev;}
    zYaz(k,52,352,72,380,null,276,276);}
  // dijital
  function kurDj(){svg.setAttribute('viewBox','0 0 300 222'); // kutu hep odak ölçüsünde; dinlenmede kompakt görünüm CSS negatif kenar boşluğuyla (kd-bas/kd-dn sınıfları)
    svg.innerHTML='<g id="dj-ust-g" class="dj-ust-g"><rect id="dj-ust-r" class="dj-ust-r" y="10" height="22" rx="11"/><text class="dj-ust" id="dj-ust" x="150" y="25"></text></g>'+
      '<g id="kd-z"></g><text class="dj-bitis" id="dj-bitis" x="150" y="140"></text>'+
      '<g class="dj-panel" id="dj-pnl"><rect class="dj-pn" x="64" y="154" width="172" height="62" rx="13"/><line class="dj-ara" x1="76" y1="185" x2="224" y2="185"/>'+
      '<text class="dj-e" x="78" y="174" id="dj-e1">PLAN</text><g id="dj-v1" data-y="176"></g><text class="dj-e" x="78" y="205" id="dj-e2">KALAN</text><g id="dj-v2" data-y="207"></g></g>';
    $('dj-pnl').insertAdjacentHTML('beforeend','<rect id="dj-link-alan" x="64" y="186" width="172" height="30" fill="transparent" style="display:none;cursor:pointer;pointer-events:all"/>');
    $('dj-link-alan').addEventListener('click',programAc);$('dj-pnl').addEventListener('click',function(e){e.stopPropagation();});
    $('dj-ust-g').addEventListener('click',function(e){e.stopPropagation();if(S.serbest)return;djGecen=!djGecen;try{localStorage.setItem('mf-kadran-gecen',djGecen?'1':'0');}catch(x){}ciz(0);});}
  function saatYaz(t){var d=new Date(t);return iki(d.getHours())+':'+iki(d.getMinutes());}
  var bdR=null,bdG='',bdV=0;   // bugünkü dakika: kayıt metni (yüzlerce günlük) ancak değişince yeniden ayrıştırılır
  function bugunDk(){try{var r=localStorage.getItem('pm-kayit')||'{}',d=new Date(),gk=d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate();if(r===bdR&&gk===bdG)return bdV;var k=JSON.parse(r),g=k[gk];bdR=r;bdG=gk;bdV=g&&g.dk||0;return bdV;}catch(e){return 0;}}
  function mini(id,dk,renk){var y=+$(id).getAttribute('data-y'),x=224,o='',h2=Math.floor(dk/60),m=Math.round(dk%60),par=[];
    if(m===60){h2++;m=0;}if(h2)par.push([h2+'','sa']);if(m||!h2)par.push([m+'','dk']);
    for(var i=par.length-1;i>=0;i--){x-=13;o+='<text x="'+f(x)+'" y="'+y+'" class="dj-birim">'+par[i][1]+'</text>';x-=3.5;
      var g=rakamlar(par[i][0],16,renk);x-=g[1];o+='<g transform="translate('+f(x)+' '+y+')">'+g[0]+'</g>';x-=9;}
    yH($(id),o);}
  // Takip sekmesinin düğmesi son açılana göre 'program' ya da 'istat' olur; bu yüzden düğmeye değil doğrudan sayfa geçişine git
  function programAc(e){e.stopPropagation();if(e.preventDefault)e.preventDefault();
    if(window.MF_SAYFA){window.MF_SAYFA('program');try{window.scrollTo(0,0);}catch(x){}}
    else{var b=document.querySelector('#alt-nav [data-takip]');if(b){b.dataset.s='program';b.click();}}}
  function yaziYaz(id,t,cls){yH($(id),'<text x="224" y="'+(+$(id).getAttribute('data-y')-1)+'" class="dj-yazi '+(cls||'')+'">'+t+'</text>');}
  function cizDj(k){
    var dur=!S.calisiyor&&k!==S.toplam&&(S.serbest||k>0),son5=!S.serbest&&S.mod!=='kisa'&&S.mod!=='uzun'&&S.toplam>=900000&&k>0&&k<=300000;
    zYaz(k,80,110,80,110,son5?'var(--kd-v)':null,206,282);
    yS($('kd-z'),'opacity','1'); // duraklatılınca da canlı (diğer kadranlarla aynı); durum üstteki DURAKLATILDI yazısıyla belli
    var u=S.serbest?'':(S.mod==='deneme'?'DENEME':(S.mola?'MOLA':'ODAK'))+' · '+(djGecen?'GEÇEN ⇄':'KALAN ⇄');if(dur)u='DURAKLATILDI';
    var basladi=S.calisiyor||k!==S.toplam;if(!basladi)u='';
    h.classList.toggle('kd-bas',!!basladi);
    if(!h._bmK){var bo=h.classList.contains('kd-bm');if(bo!==!!basladi){h._bmO=bo;h._bmT=performance.now();h.classList.toggle('kd-bm',!!basladi);}} // kenar boşluğu sınıfı (tablet geçişi kilitleyebilir)
    var t=$('dj-ust');yT(t,u);t.classList.toggle('dur',dur);yS($('dj-ust-g'),'display',u?'':'none');
    var w=Math.max(70,u.length*7.6+22);yA($('dj-ust-r'),'x',f(150-w/2));yA($('dj-ust-r'),'width',f(w));
    yH($('dj-bitis'),!basladi?'':S.serbest?(k!==S.toplam?'Başlangıç <tspan class="dj-bs">'+saatYaz(Date.now()-(S.toplam-k))+'</tspan>':''):(k>0?'Bitiş <tspan class="dj-bs">'+saatYaz(Date.now()+k)+'</tspan>':'Süre doldu'));
    var pl=window.MF_PR_GUN?window.MF_PR_GUN():null,canli=(S.mod==='odak'&&!S.mola)?(S.toplam-k)/60000:0;
    // BUGÜN: bugün çalışılan (süren oturum dahil) · KALAN: programa göre kalan
    yS($('dj-pnl'),'display',S.mod==='deneme'?'none':'');
    var bg=bugunDk()+canli;yT($('dj-e1'),'BUGÜN');yT($('dj-e2'),'KALAN');mini('dj-v1',bg,'var(--kd-yazi)');
    if(pl&&pl.hed){var kl=Math.max(0,pl.hed-bg);if(kl>0.5)mini('dj-v2',kl,'var(--kd-v)');else yaziYaz('dj-v2','tamam ✓','dj-tamam');}
    else{yaziYaz('dj-v2','Program yap ›','dj-link');}
    yS($('dj-link-alan'),'display',(pl&&pl.hed)?'none':'');
  }
  // ---------- yönetim ----------
  var son=0,raf=0,sonCiz=0;
  // v270: odak geçişinde kadranı seyreltme (saniyede 4 çizim) kaldırıldı — bc/ks başlatırken kesik kesik ilerliyordu.
  // Tablette geçiş artık FLIP (transform) ile yürüdüğü için her kare çizim, odak ekranındaki normal çizimle aynı yükte.
  function ciz(dt){if(!S)return;var k=kNow();
    if(kurulan!==secim){kurulan=secim;if(secim==='bc')kurBc();else if(secim==='ks')kurKs();else if(secim==='zd')kurZd();else if(secim==='fb')kurFb();else if(secim==='ay')kurAy();else kurDj();}
    if(secim==='bc')cizBc(k);else if(secim==='ks')cizKs(k,dt||0);else if(secim==='zd')cizZd(k);else if(secim==='fb')cizFb(k);else if(secim==='ay')cizAy(k);else cizDj(k);}
  function dongu(t){raf=0;if(!S||document.hidden)return;var dt=Math.min(.1,(t-son)/1000);son=t;
    // birim çember ve kum saati her karede; dijital, zaman diski, Fibonacci, ay saniyede 4 kez yeter (pil)
    var gizli=/(^|\s)s-(kutuphane|program|istat|mantik)(\s|$)/.test(document.body.className);   // Çalışma sekmesi görünmüyorsa (başka sekme / kaydırma) kare başına çizme: ana iş parçacığı serbest kalsın
    if(gizli?t-sonCiz>(S.calisiyor?1000:500):(secim==='bc'||secim==='ks'||saliseVar()||t-sonCiz>250)){sonCiz=t;ciz(dt);}
    if(S.calisiyor||donT)raf=requestAnimationFrame(dongu);}
  function uyan(){if(!raf){son=performance.now();raf=requestAnimationFrame(dongu);}}
  // odak ekranı yerleşimi için (14-sayac-katla.js): odak hâlindeki en-boy oranı, etiket yüksekliği, maskot olur mu
  window.MF_KD_ORAN=function(){var y=h.querySelector('.pm-yazi'),e=(y?y.offsetHeight:20)+6;
    if(secim==='dj')return {ra:(222-(S&&S.mod==='deneme'?66:0))/300,e:e,maskot:false};return {ra:(secim==='fb'?304:398)/300,e:e,maskot:false};};
  window.MF_KD_ANAHTAR=function(){return secim+(S&&S.mod==='deneme'?'d':'');};   // 14-sayac-katla.js ölçü önbelleği için: yerleşimi etkileyen kadran durumu (yerleşim okumadan)
  window.MF_KADRAN=function(s){S=s;h.classList.toggle('kd-mola',!!s.mola);h.classList.toggle('kd-deneme',s.mod==='deneme'&&!s.mola);h.classList.toggle('kd-dn',s.mod==='deneme');ciz(0);uyan();};
  document.addEventListener('visibilitychange',function(){if(!document.hidden)uyan();});
  new MutationObserver(function(){if(S){ciz(0);uyan();}}).observe(document.body,{attributes:true,attributeFilter:['class']});
  function uygula(){['kd-bc','kd-ks','kd-zd','kd-fb','kd-ay','kd-dj'].forEach(function(c){h.classList.remove(c);});h.classList.add('kd-'+secim);
    kurulan='';svg.innerHTML='';ciz(0);uyan();
    [].forEach.call(kap.children,function(b){var on=b.dataset.v===secim;b.classList.toggle('on',on);b.setAttribute('aria-checked',on);});}
  // v305: seçici düğmelerinde küçük önizleme (48×48; çizgi currentColor, vurgu turuncu/tema vurgusu)
  function mini(v){var A='var(--kd-mv,var(--v-ff8a1f))',o='';
    if(v==='dj'){var r=rakamlar('25:00',14,'currentColor',13);o='<g transform="translate('+f(24-r[1]/2)+' 31)">'+r[0].replace(/class="kd-v"/g,'fill="'+A+'"')+'</g>';}
    else if(v==='zd'){var a=-150*Math.PI/180;o='<circle cx="24" cy="24" r="19" fill="none" stroke="currentColor" stroke-width="2"/><path d="M24 24L'+f(24+16*Math.sin(a))+' '+f(24-16*Math.cos(a))+'A16 16 0 0 1 24 8Z" fill="'+A+'"/><circle cx="24" cy="24" r="2.6" fill="currentColor"/>';}
    else if(v==='bc'){var t=50*Math.PI/180,x=24+16*Math.cos(t),y=24-16*Math.sin(t);o='<path d="M5 24H43M24 43V5" stroke="currentColor" stroke-width="1.2" opacity=".5"/><circle cx="24" cy="24" r="16" fill="none" stroke="currentColor" stroke-width="2"/><path d="M40 24A16 16 0 0 0 '+f(x)+' '+f(y)+'" fill="none" stroke="'+A+'" stroke-width="3.4" stroke-linecap="round"/><path d="M24 24L'+f(x)+' '+f(y)+'" stroke="currentColor" stroke-width="2"/><circle cx="'+f(x)+'" cy="'+f(y)+'" r="3" fill="'+A+'"/>';}
    else if(v==='ks'){o='<path d="M13 7H35M13 41H35" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><path d="M16 9C16 19 23 21 23 24C23 27 16 29 16 39H32C32 29 25 27 25 24C25 21 32 19 32 9Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M18.3 15H29.7C28.6 19 25.5 20.6 24 22.6C22.5 20.6 19.4 19 18.3 15Z" fill="'+A+'"/><path d="M17.6 38.2C19 33.6 22 32 24 31C26 32 29 33.6 30.4 38.2Z" fill="'+A+'"/>';}
    else if(v==='fb'){var k=42/34/FS,X=function(x){return 3+(x-FX)*k;},Y=function(y){return 11+(y-FY)*k;},a0=fbN(fbI[0],0),d='M'+f(X(a0[0]))+' '+f(Y(a0[1]));
      FB.forEach(function(b,i){var g=fbI[i],e=fbN(g,1),r=g.r*k;o+='<rect x="'+f(3+b[0]*42/34)+'" y="'+f(11+b[1]*42/34)+'" width="'+f(b[2]*42/34)+'" height="'+f(b[2]*42/34)+'" fill="none" stroke="currentColor" stroke-width=".9" opacity=".55"/>';
        d+='A'+f(r)+' '+f(r)+' 0 0 '+(g.dl>0?1:0)+' '+f(X(e[0]))+' '+f(Y(e[1]));});
      o+='<path d="'+d+'" fill="none" stroke="'+A+'" stroke-width="2.4" stroke-linecap="round"/>';}
    else if(v==='ay'){var th=.62*Math.PI,rx=Math.abs(Math.cos(th))*17;o='<circle cx="24" cy="24" r="17" fill="currentColor" opacity=".22"/><path d="M24 7A17 17 0 0 1 24 41A'+f(rx)+' 17 0 0 '+(th<Math.PI/2?0:1)+' 24 7Z" fill="'+A+'"/><circle cx="24" cy="24" r="17" fill="none" stroke="currentColor" stroke-width="1.6"/>';}
    return '<svg class="kd-mini" viewBox="0 0 48 48" aria-hidden="true" focusable="false">'+o+'</svg>';}
  SECIM.forEach(function(x){var b=document.createElement('button');b.type='button';b.setAttribute('role','radio');b.dataset.v=x[0];b.innerHTML=mini(x[0])+'<span>'+x[1]+'</span>';
    b.addEventListener('click',function(){secim=x[0];try{localStorage.setItem(K,secim);}catch(e){}uygula();});kap.appendChild(b);});
  uygula();
  // Kadran dosyası sayaçtan sonra yüklenir: ilk çizim ilk saniye tiğine (1 sn) kalırsa açılışta kadran boş/yanlış ölçüde görünüyordu; durumu hemen çiz (geçişsiz)
  if(window.MF_SAYAC_CIZ){var B=document.body;B.classList.add('oe-olc');try{window.MF_SAYAC_CIZ();}catch(e){}void B.offsetWidth;B.classList.remove('oe-olc');if(window.MF_ODAK_SIGDIR)try{window.MF_ODAK_SIGDIR();}catch(e){}}
})();

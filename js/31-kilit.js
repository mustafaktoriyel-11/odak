// ---- Açık kart/pencere varken arka plan sayfası kaydırılmaz (merkezî kilit) ----
// html.mf-kilit: herhangi bir alt sayfa / ortalanmış pencere / Yolculuk penceresi / Kütüphane sayfası açıkken.
// Konum korunur (position:fixed kullanılmaz; overflow:hidden kaydırma konumunu bozmaz).
// MF_KILIT.acikMi(): kaydırma/geçiş hareketleri için tek "kaplama açık mı" sorusu.
(function(){
  var KAPLAMA='.pm-sheet.acik,#alarm.acik,#sik-sor.acik,#pm-curu.acik,#koc-onay.acik,#pm-not.acik,#pm-dnm.acik,#sil-p.acik,#alm-izn.acik,#bil-izn.acik,#sik-izn.acik,#ders-sec.acik,#gzl.acik,'+
    '.kt-ort:not([hidden]),.el-ort:not([hidden]),.iz-pencere,.iz-sahne,.sl-ekran.acik,.sl-od';
  // Kendi kaydırma/çizim/dokunuş yönetimi olan tam ekran görüntüleyiciler: arka planı kilitler ama dokunuşlarına karışılmaz
  var TAM='#kt-gor:not([hidden]),#kt-soru-gor:not([hidden])';
  var KENDI='#kt-gor,#kt-soru-gor,.sl-ekran,.sl-od,.iz-sahne,.nd-ani,.tb-mini,.tb-hat,.sl-kilit,.sl-iris,#mf-acilis,input,textarea,select,canvas,[contenteditable]';
  var kok=document.documentElement,kilitli=false,sx=0,sy=0,dokun=false,teker=0,bekle=0;

  function acikMi(){return !!document.querySelector(KAPLAMA);}
  function kilitMi(){return acikMi()||!!document.querySelector(TAM);}
  function denetle(){
    bekle=0;var k=kilitMi();if(k===kilitli)return;
    kilitli=k;
    if(k){sx=window.pageXOffset;sy=window.pageYOffset;}
    kok.classList.toggle('mf-kilit',k);
  }
  function planla(){if(!bekle)bekle=requestAnimationFrame(denetle);}
  new MutationObserver(planla).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['class','hidden']});
  denetle();

  // Bu yönde gerçekten kayabilen, kaplamanın içindeki en yakın kaydırılabilir öğe var mı?
  function kayabilir(t,kok2,dx,dy){
    var yatay=Math.abs(dx)>Math.abs(dy);
    for(var n=t;n&&n.nodeType===1;n=n.parentNode){
      var cs=getComputedStyle(n);
      if(yatay){
        if((cs.overflowX==='auto'||cs.overflowX==='scroll')&&n.scrollWidth>n.clientWidth+1){
          if(dx>0&&n.scrollLeft>0)return true;
          if(dx<0&&n.scrollLeft<n.scrollWidth-n.clientWidth-1)return true;}
      }else{
        if((cs.overflowY==='auto'||cs.overflowY==='scroll')&&n.scrollHeight>n.clientHeight+1){
          if(dy>0&&n.scrollTop>0)return true;
          if(dy<0&&n.scrollTop<n.scrollHeight-n.clientHeight-1)return true;}
      }
      if(n===kok2||n===document.body)break;
    }
    return false;
  }
  var ly=0,lx=0;
  document.addEventListener('touchstart',function(e){dokun=true;var p=e.touches[0];if(p){lx=p.clientX;ly=p.clientY;}},{passive:true,capture:true});
  function bitti(e){if(!e.touches||!e.touches.length)dokun=false;}
  document.addEventListener('touchend',bitti,{passive:true,capture:true});
  document.addEventListener('touchcancel',bitti,{passive:true,capture:true});
  document.addEventListener('touchmove',function(e){
    if(!kilitli||e.touches.length!==1||!e.cancelable)return;
    var p=e.touches[0],dx=p.clientX-lx,dy=p.clientY-ly;lx=p.clientX;ly=p.clientY;
    if(!dx&&!dy)return;
    var t=e.target;if(!t||!t.closest)return;
    if(t.closest(KENDI))return;
    var kap=t.closest(KAPLAMA);
    if(kap&&kayabilir(t,kap,dx,dy))return;
    e.preventDefault();
  },{passive:false,capture:true});
  document.addEventListener('wheel',function(e){
    if(!kilitli||e.ctrlKey||!e.cancelable)return;teker=Date.now();
    var t=e.target;if(!t||!t.closest)return;
    if(t.closest('#kt-gor,#kt-soru-gor,.sl-ekran,.sl-od,.iz-sahne,.nd-ani,textarea'))return;
    var kap=t.closest(KAPLAMA);
    if(kap&&kayabilir(t,kap,-e.deltaX,-e.deltaY))return;
    e.preventDefault();
  },{passive:false,capture:true});
  // Son güvence: kullanıcı hareketi (dokunuş/tekerlek) sırasında sayfa yine de kaydıysa konuma geri al
  window.addEventListener('scroll',function(){
    if(!kilitli)return;
    if((dokun||Date.now()-teker<250)&&(window.pageYOffset!==sy||window.pageXOffset!==sx))window.scrollTo(sx,sy);
  },{passive:true});
  window.MF_KILIT={acikMi:function(){return acikMi()||!!document.querySelector(TAM);},kaplamaAcikMi:acikMi};
})();

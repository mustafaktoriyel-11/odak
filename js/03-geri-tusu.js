
// ================= GERİ TUŞU =================
(function(){
  var G=[];   // {k:anahtar, fn:geri dönüş, iptal}
  try{history.scrollRestoration='manual';}catch(e){}
  function ust(){return G[G.length-1];}
  // yenilemeden kalan eski geri kaydı: bu sayfada karşılığı yok, nötrle
  try{if(history.state&&history.state.lex)history.replaceState(null,'');}catch(e){}
  // history.back() eşzamansız: bekleyen bir geri varken yeni pencere eklenirse o geri yeni pencereyi kapatıyordu.
  // Bu yüzden geri bekleniyorsa ekleme, popstate gelince (ya da en geç 400 ms sonra) yapılır.
  var bekle=0,sira=[],bekleT=0;
  function gercekEkle(k,fn){G.push({k:k,fn:fn});try{history.pushState({lex:G.length},'');}catch(e){}}
  function siraBosalt(){bekle=0;clearTimeout(bekleT);var s=sira;sira=[];s.forEach(function(x){gercekEkle(x[0],x[1]);});}
  function geriBekle(){bekle++;clearTimeout(bekleT);bekleT=setTimeout(siraBosalt,400);}
  function ekle(k,fn){if(bekle){sira.push([k,fn]);return;}gercekEkle(k,fn);}
  function dus(k){
    for(var i=sira.length-1;i>=0;i--)if(!k||sira[i][0]===k){sira.splice(i,1);return true;}   // henüz eklenmemiş olanı sıradan çıkar
    // üstte iptal edilmiş (geri çekilmesi süren) kayıtlar olabilir: onları atlayıp ilk canlı kayda bak
    var j=G.length-1;while(j>=0&&G[j].iptal)j--;
    var u=G[j];if(!u||(k&&u.k!==k))return false;
    u.iptal=true;
    if(j===G.length-1){geriBekle();history.back();}
    else if(!bekle){geriBekle();history.go(-(G.length-j));}   // geri çekilme bekleyen yoksa üstteki iptallerle birlikte çek
    // bekleyen geri çekilme varsa popstate, iptal edilmiş kayıtları (bunu da) zaten atlar
    return true;}
  function hepsi(){sira=[];if(!G.length)return;
    var canli=G.filter(function(x){return !x.iptal&&x.k!=='tab';}).reverse();
    G.forEach(function(x){x.iptal=true;});geriBekle();history.go(-G.length);
    canli.forEach(function(x){try{x.fn();}catch(_){}});}   // açık pencereler de kapansın
  addEventListener('popstate',function(e){
    var d=(e.state&&e.state.lex)||0,cal=[];
    if(bekle>0&&--bekle===0)setTimeout(siraBosalt,0);
    while(G.length>d)cal.push(G.pop());
    cal.forEach(function(x){if(!x.iptal)try{x.fn();}catch(_){}});
    var k=0;for(var i=G.length-1;i>=0&&G[i].iptal;i--)k++;   // iptal edilmiş kayıtları atla
    if(k)history.go(-k);
  });
  function sekme(){var c=document.body.classList;return c.contains('s-mevzuat')?'mevzuat':c.contains('s-mantik')?'mantik':c.contains('s-program')?'program':c.contains('s-istat')?'istat':c.contains('s-kutuphane')?'kutuphane':'sayac';}
  // sekme değişimi (alt menü ya da kaydırma): geri tuşu ana sekmeye (Sayaç) döner
  function sekmeGec(h){var c=sekme();if(!h||h===c)return;
    if(h==='sayac'){hepsi();return;}
    var canli=G.filter(function(x){return !x.iptal;});
    if(canli.length===1&&canli[0]===ust()&&ust().k==='tab')return;
    G.forEach(function(x){x.iptal=true;});
    ekle('tab',function(){if(window.MF_SAYFA)window.MF_SAYFA('sayac');});
  }
  window.LEX_GERI={ekle:ekle,dus:dus,hepsi:hepsi,sekme:sekmeGec,ust:function(){var u=ust();return u&&!u.iptal?u.k:null;}};
  window.LEX_SEKME=sekme;
  // Android uygulaması (Capacitor): donanım/hareket geri tuşu web'deki geri mantığına bağlanır; gidecek yer yoksa uygulama kapanır
  try{
    var CAP=window.Capacitor,APP=CAP&&CAP.Plugins&&CAP.Plugins.App;
    if(APP&&APP.addListener)APP.addListener('backButton',function(){
      if(G.some(function(x){return !x.iptal;}))history.back();
      else if(sekme()!=='sayac'&&window.MF_SAYFA)window.MF_SAYFA('sayac');
      else{   // sayaç ya da alarm çalışıyorsa kapatma, arka plana al (kilit ekranı sayacı ve ses sürsün)
        var cal=false;try{var dd=JSON.parse(localStorage.getItem('pm-durum')||'null');cal=!!(dd&&dd.calisiyor);}catch(e){}
        if(!cal&&document.getElementById('alarm')&&document.getElementById('alarm').classList.contains('acik'))cal=true;
        if(cal&&APP.minimizeApp)APP.minimizeApp();else APP.exitApp();
      }
    });
  }catch(e){}
  var nav=document.getElementById('alt-nav');
  if(nav)nav.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button[data-s]');if(b)sekmeGec(b.dataset.s);},true);
})();

// ================= SORU HATASI BİLDİRME (Yolculuk) =================
// Serbest metin yok, yalnız 5 seçenek. Gönderilen: soru kimliği, set günü, sıra, neden, sınıf, cihaz kimliği (C-XXXXXX), sürüm.
// Apps Script v20: tip:'sorubildir' → "SoruHatalari" sayfası. Çevrimdışıyken 'mf-sb-kuyruk'ta bekler (yedeğe girmez).
// Aynı soruyu aynı cihaz bir kez bildirir: 'mf-sb-gitti' {soruId: neden} (yedeğe girer, geri yüklemede tekrar bildirim olmaz).
(function(){
  var NEDEN=['Cevap yanlış','Soru hatalı','Seçenekler hatalı','Yazım hatası','Şekil hatalı'];
  var KQ='mf-sb-kuyruk',KG='mf-sb-gitti',mesgul=false;
  function oku(k,v){try{var x=JSON.parse(localStorage.getItem(k)||'null');return x==null?v:x;}catch(e){return v;}}
  function yaz(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
  function url(){return typeof KOC_URL!=='undefined'&&KOC_URL?KOC_URL:'';}
  function surum(){var e=document.getElementById('ay-surum'),m=String(e&&e.textContent||'').match(/\d+/);return m?'v'+m[0]:'';}
  function cihaz(){var c='';try{c=localStorage.getItem('mf-cihaz')||'';if(!c){c='C-'+Math.random().toString(36).slice(2,8).toUpperCase();localStorage.setItem('mf-cihaz',c);}}catch(e){}return c;}
  function sinif(){try{var x=JSON.parse(localStorage.getItem('mf-sinif')||'null');return x&&x.sinif?String(x.sinif)+(x.alan?' '+x.alan:''):'';}catch(e){return '';}}
  function gonder(){
    var u=url(),q=oku(KQ,[]);if(!u||!q.length||mesgul||navigator.onLine===false)return;
    mesgul=true;var n=q.length;
    fetch(u,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain'},body:JSON.stringify({tip:'sorubildir',liste:q.slice(0,20)})})
      .then(function(){yaz(KQ,oku(KQ,[]).slice(Math.min(n,20)));})['catch'](function(){})
      .then(function(){mesgul=false;if(oku(KQ,[]).length&&n>20)setTimeout(gonder,1500);});
  }
  window.addEventListener('online',gonder);setTimeout(gonder,6000);

  window.MF_SB_VAR=function(id){return !!oku(KG,{})[id];};
  // o: {id, gun, sira}; bitti(neden) bildirim kaydedilince çağrılır
  window.MF_SORU_BILDIR=function(o,bitti){
    if(!o||!o.id)return;
    var G=window.LEX_GERI,p=document.createElement('div');p.className='iz-pencere sb-pen';
    var h='<div class="iz-p-ic" role="dialog" aria-modal="true" aria-labelledby="sb-bas"><h3 id="sb-bas"><svg class="ic" aria-hidden="true"><use href="#i-bayrak"/></svg>Hata bildir</h3>';
    if(window.MF_SB_VAR(o.id))h+='<p class="sb-acik">Bu soruyu daha önce bildirdin (<b>'+oku(KG,{})[o.id]+'</b>). Teşekkürler, inceleniyor.</p><button type="button" class="mt-btn sb-kapat">Tamam</button></div>';
    else{h+='<p class="sb-acik">Bu soruda ne yanlış? Seçimin soruyu düzeltmemize yardım eder. Kişisel bilgi gönderilmez.</p><div class="sb-liste">';
      NEDEN.forEach(function(n,i){h+='<button type="button" class="sb-sec" data-i="'+i+'">'+n+'</button>';});
      h+='</div><button type="button" class="mt-btn2 sb-kapat">Vazgeç</button></div>';}
    p.innerHTML=h;document.body.appendChild(p);requestAnimationFrame(function(){p.classList.add('acik');});
    var kapandi=false;function kapat(){if(kapandi)return;kapandi=true;if(G&&G.dus&&G.ust&&G.ust()==='sb-pen')G.dus('sb-pen');p.classList.remove('acik');setTimeout(function(){p.remove();},250);}
    if(G&&G.ekle)G.ekle('sb-pen',kapat);
    p.addEventListener('click',function(e){if(e.target===p)kapat();});
    [].forEach.call(p.querySelectorAll('.sb-kapat'),function(b){b.onclick=kapat;});
    [].forEach.call(p.querySelectorAll('.sb-sec'),function(b){b.onclick=function(){
      var neden=NEDEN[+b.getAttribute('data-i')],g=oku(KG,{});
      if(!g[o.id]){g[o.id]=neden;yaz(KG,g);
        var q=oku(KQ,[]);q.push({id:String(o.id).slice(0,30),gun:String(o.gun||'').slice(0,10),sira:(+o.sira||0)+1,neden:neden,sinif:sinif(),cihaz:cihaz(),surum:surum(),zaman:Date.now()});
        yaz(KQ,q.slice(-100));gonder();}
      kapat();if(bitti)bitti(neden);
    };});
  };
})();

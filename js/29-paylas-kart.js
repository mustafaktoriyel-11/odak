// ================= YOLCULUK PAYLAŞIM KARTI (Instagram hikâyesi, 1080×1920) =================
// Günün seti bitince sonuç ekranındaki "Paylaş" açar. Görsel tamamen telefonda canvas ile çizilir; hiçbir yere gönderilmez.
// Android: navigator.share (00-android.js köprüsü), web: navigator.share dosyayla, yoksa indirilir.
// Telifli öğe yok; ikonlar uygulamanın kendi SVG setinden (index.html <symbol>).
(function(){
  var W=1080,H=1920,MAVI='#1E3BD6',TUR='#FF8A1F',LAC='#141B3F',LAC2='#0E1660',YES='#1FA463',KIR='#E5484D';
  var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
  var F='Inter, Roboto, "Segoe UI", Arial, sans-serif';
  var IG_K='mf-pk-ig';
  function font(a,b){return a+' '+b+'px '+F;}
  function yuvarlak(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
  // index.html'deki <symbol> ikonunu renkli bir resme çevirir
  function ikon(id,renk,kalin){
    return new Promise(function(ok){
      var s=document.getElementById(id);if(!s){ok(null);return;}
      var vb=s.getAttribute('viewBox')||'0 0 24 24';
      var svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="'+vb+'" width="96" height="96" fill="'+(s.getAttribute('fill')||'none')+'" stroke="'+renk+'" stroke-width="'+(kalin||s.getAttribute('stroke-width')||2)+'" stroke-linecap="round" stroke-linejoin="round" color="'+renk+'">'+s.innerHTML.replace(/currentColor/g,renk)+'</svg>';
      var im=new Image();im.onload=function(){ok(im);};im.onerror=function(){ok(null);};
      im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
    });
  }
  function resim(u){return new Promise(function(ok){var im=new Image();im.onload=function(){ok(im);};im.onerror=function(){ok(null);};im.src=u;});}
  function ciz(d,ig){
    var cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');
    return Promise.all([ikon('i-pusula','#FFFFFF',2),ikon('i-alev',TUR,2.2),ikon('i-konum',MAVI,2.2),ikon('i-tamam','#FFFFFF',3),ikon('i-yanlis','#FFFFFF',3),resim('icon-512.png'),
      document.fonts&&document.fonts.ready?document.fonts.ready['catch'](function(){}):null]).then(function(I){
      var iPus=I[0],iAlev=I[1],iKonum=I[2],iOk=I[3],iX=I[4],iLogo=I[5];
      // zemin: lacivert-mavi radyal degrade + ince ızgara
      var g=c.createLinearGradient(0,0,W,H);g.addColorStop(0,'#2346F5');g.addColorStop(1,'#0F1E8C');   // uygulamanın başlık degradesi (135°)
      c.fillStyle=g;c.fillRect(0,0,W,H);
      c.strokeStyle='rgba(255,255,255,.06)';c.lineWidth=2;
      for(var x=0;x<=W;x+=60){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke();}
      for(var y=0;y<=H;y+=60){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}
      // üst: logo (mavi kare, beyaz M, turuncu !) + MF Odak
      var lx=90,ly=130;c.textBaseline='alphabetic';c.textAlign='left';
      if(iLogo){c.fillStyle='rgba(255,255,255,.55)';yuvarlak(c,lx-4,ly-4,128,128,32);c.fill();c.drawImage(iLogo,lx,ly,120,120);}
      c.fillStyle='#FFFFFF';c.font=font('800',58);c.fillText('MF Odak',lx+150,ly+70);
      c.fillStyle='rgba(255,255,255,.75)';c.font=font('600',32);c.fillText('günlük 5 soru · dünya turu',lx+150,ly+112);
      // başlık
      c.textAlign='center';
      if(iPus)c.drawImage(iPus,W/2-48,370,96,96);
      c.fillStyle='#FFFFFF';c.font=font('800',76);c.fillText('Matematiğin İzinde',W/2,550);
      c.fillStyle='rgba(255,255,255,.8)';c.font=font('600',38);c.fillText(d.tarih,W/2,612);
      // ana kart
      var kx=90,ky=680,kw=W-180,kh=760;
      c.save();c.shadowColor='rgba(8,12,50,.45)';c.shadowBlur=60;c.shadowOffsetY=24;c.fillStyle='#FFFFFF';yuvarlak(c,kx,ky,kw,kh,48);c.fill();c.restore();
      c.fillStyle=LAC;c.font=font('900',240);c.fillText(d.d+'/'+d.n,W/2,ky+290);
      c.fillStyle='#5A6699';c.font=font('700',40);c.fillText('doğru',W/2,ky+356);
      // 5 nokta: doğru yeşil, yanlış turuncu
      var r=46,ara=124,bx=W/2-ara*(d.n-1)/2;
      for(var i=0;i<d.n;i++){var dg=d.sonuc[i];c.fillStyle=dg?YES:TUR;c.beginPath();c.arc(bx+i*ara,ky+460,r,0,Math.PI*2);c.fill();
        var ic=dg?iOk:iX;if(ic)c.drawImage(ic,bx+i*ara-28,ky+460-28,56,56);}
      c.fillStyle=MAVI;c.font=font('800',50);c.fillText(d.mesaj,W/2,ky+600);
      // alt bilgiler: seri ve durak
      c.strokeStyle='#DCE2FF';c.lineWidth=3;c.beginPath();c.moveTo(kx+60,ky+650);c.lineTo(kx+kw-60,ky+650);c.stroke();
      c.textAlign='left';
      var sx=kx+70,sy=ky+712;
      if(iAlev)c.drawImage(iAlev,sx,sy-46,56,56);
      c.fillStyle=LAC;c.font=font('800',40);c.fillText(d.seri>0?d.seri+' günlük seri':'Seri başladı',sx+70,sy);
      c.textAlign='right';
      if(iKonum)c.drawImage(iKonum,kx+kw-70-56-c.measureText(d.durak).width-14,sy-46,56,56);
      c.fillText(d.durak,kx+kw-70,sy);
      // kart altı: kademe ve toplam set
      c.textAlign='center';c.fillStyle='#FFFFFF';c.font=font('700',42);
      var alt=d.kademe+' kademesi · '+d.toplam+' set tamamlandı';
      var aw=c.measureText(alt).width;
      c.fillStyle='rgba(255,255,255,.14)';yuvarlak(c,W/2-aw/2-44,1500,aw+88,92,46);c.fill();
      c.fillStyle='#FFFFFF';c.fillText(alt,W/2,1561);
      c.fillStyle='rgba(255,255,255,.9)';c.font=font('700',44);c.fillText('Sen de her gün 5 soruyla yola çık.',W/2,1680);
      // en alt: adres ve isteğe bağlı Instagram adı
      var og=c.createLinearGradient(W/2-330,0,W/2+330,0);og.addColorStop(0,'#FFA040');og.addColorStop(1,'#FF7A00');c.fillStyle=og;yuvarlak(c,W/2-330,1730,660,4,2);c.fill();
      c.fillStyle='#FFFFFF';c.font=font('800',40);c.fillText('MF Odak · odak.mustafaktoriyel.com',W/2,1800);
      if(ig){c.fillStyle='rgba(255,255,255,.75)';c.font=font('600',34);c.fillText('@mustafaktoriyel',W/2,1856);}
      return cv;
    });
  }
  function blob(cv){return new Promise(function(ok,hata){try{cv.toBlob(function(b){b?ok(b):hata(new Error('blob'));},'image/png');}catch(e){hata(e);}});}
  function indir(b,ad){var u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download=ad;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u);},30000);}
  function paylas(b,ad){
    var f=null;try{f=new File([b],ad,{type:'image/png'});}catch(e){}
    if(f&&navigator.share&&(!navigator.canShare||navigator.canShare({files:[f]})))
      return navigator.share({files:[f],title:'MF Odak · Matematiğin İzinde'}).then(function(){return 'ok';},function(e){if(e&&e.name==='AbortError')return 'iptal';indir(b,ad);return 'indi';});
    indir(b,ad);return Promise.resolve('indi');
  }
  // d: {gun, d, n, sonuc:[bool], seri, durak, kademe, toplam}
  window.MF_PAYLAS_KART=function(d){
    var gt=d.gun.split('-');d.tarih=(+gt[2])+' '+AY[+gt[1]-1]+' '+gt[0];
    d.mesaj=d.d===d.n?'Kusursuz!':d.d>=d.n*.75?'Harika iş!':d.d>=d.n/2?'İyi gidiyorsun.':'Her set bir adım.';
    var ig=true;try{ig=localStorage.getItem(IG_K)!=='0';}catch(e){}
    var G=window.LEX_GERI,p=document.createElement('div');p.className='iz-pencere pk-pen';
    p.innerHTML='<div class="iz-p-ic" role="dialog" aria-modal="true" aria-labelledby="pk-bas"><h3 id="pk-bas"><svg class="ic" aria-hidden="true"><use href="#i-paylas"/></svg>Sonucunu paylaş</h3>'+
      '<div class="pk-on"><img alt="Paylaşım kartı önizlemesi" hidden><span>Hazırlanıyor…</span></div>'+
      '<label class="pk-ig"><input type="checkbox"'+(ig?' checked':'')+'> @mustafaktoriyel adını ekle</label>'+
      '<button type="button" class="mt-btn pk-git" disabled>Paylaş</button><button type="button" class="mt-btn2 pk-kapat">Vazgeç</button></div>';
    document.body.appendChild(p);requestAnimationFrame(function(){p.classList.add('acik');});
    var kapandi=false,son=null,url=null,img=p.querySelector('img'),bek=p.querySelector('.pk-on span'),git=p.querySelector('.pk-git'),cb=p.querySelector('.pk-ig input');
    function kapat(){if(kapandi)return;kapandi=true;if(G&&G.dus&&G.ust&&G.ust()==='pk-pen')G.dus('pk-pen');p.classList.remove('acik');setTimeout(function(){p.remove();if(url)URL.revokeObjectURL(url);},250);}
    if(G&&G.ekle)G.ekle('pk-pen',kapat);
    p.addEventListener('click',function(e){if(e.target===p)kapat();});p.querySelector('.pk-kapat').onclick=kapat;
    function hazirla(){git.disabled=true;son=null;
      ciz(d,ig).then(blob).then(function(b){if(kapandi)return;son=b;if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(b);img.src=url;img.hidden=false;bek.hidden=true;git.disabled=false;})
        ['catch'](function(){bek.hidden=false;bek.textContent='Görsel hazırlanamadı.';});}
    cb.onchange=function(){ig=cb.checked;try{localStorage.setItem(IG_K,ig?'1':'0');}catch(e){}hazirla();};
    git.onclick=function(){if(!son)return;git.disabled=true;paylas(son,'mf-odak-yolculuk-'+d.gun+'.png').then(function(r){git.disabled=false;if(r==='ok')kapat();else if(r==='indi')bek.hidden=false,bek.textContent='Görsel kaydedildi. Instagram’da hikâyene ekleyebilirsin.';});};
    hazirla();
  };
  window.MF_PAYLAS_CIZ=ciz; // test için
})();

// ================= YOLCULUK PAYLAŞIM KARTI (Instagram hikâyesi, 1080×1920) =================
// Günün seti bitince sonuç ekranındaki "Paylaş" açar. Görsel tamamen telefonda canvas ile çizilir; hiçbir yere gönderilmez.
// Android: navigator.share (00-android.js köprüsü), web: navigator.share dosyayla, yoksa indirilir.
// Telifli öğe yok; ikonlar uygulamanın kendi SVG setinden (index.html <symbol>).
(function(){
  var W=1080,H=1920,MAVI='#1E3BD6',TUR='#FF8A1F',LAC='#141B3F',LAC2='#0E1660',YES='#1FA463',KIR='#E5484D';
  var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
  var F='Inter, Roboto, "Segoe UI", Arial, sans-serif';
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
  function maskot(no){
    var top={},sira=['iz-m'+no],defs='';
    while(sira.length){var id=sira.shift();if(top[id])continue;top[id]=1;var e=document.getElementById(id);if(!e)continue;
      var h=e.outerHTML;defs+=h;(h.match(/(?:href="#|url\(#)([^")]+)/g)||[]).forEach(function(r){sira.push(r.replace(/^(href="#|url\(#)/,''));});}
    if(!defs)return Promise.resolve(null);
    var svg='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 120 124" width="720" height="744"><defs>'+defs+'</defs><use href="#iz-m'+no+'"/></svg>';
    return resim('data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg));
  }
  function resim(u){return new Promise(function(ok){var im=new Image();im.onload=function(){ok(im);};im.onerror=function(){ok(null);};im.src=u;});}
  function ciz(d){
    var cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');
    return Promise.all([ikon('i-pusula','#FFFFFF',2),ikon('i-alev',TUR,2.2),ikon('i-konum',MAVI,2.2),ikon('i-tamam','#FFFFFF',3),ikon('i-yanlis','#FFFFFF',3),resim('icon-512.png'),maskot(6),
      document.fonts&&document.fonts.ready?document.fonts.ready['catch'](function(){}):null]).then(function(I){
      var iPus=I[0],iAlev=I[1],iKonum=I[2],iOk=I[3],iX=I[4],iLogo=I[5],iAslan=I[6];
      // zemin: uygulamanın başlık degradesi + ince ızgara
      var g=c.createLinearGradient(0,0,W,H);g.addColorStop(0,'#2346F5');g.addColorStop(1,'#0F1E8C');
      c.fillStyle=g;c.fillRect(0,0,W,H);
      c.strokeStyle='rgba(255,255,255,.06)';c.lineWidth=2;
      for(var x=0;x<=W;x+=60){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke();}
      for(var y=0;y<=H;y+=60){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}
      // üst: logo + MF Odak
      var lx=90,ly=120;c.textBaseline='alphabetic';c.textAlign='left';
      if(iLogo){c.fillStyle='rgba(255,255,255,.55)';yuvarlak(c,lx-4,ly-4,112,112,28);c.fill();c.drawImage(iLogo,lx,ly,104,104);}
      c.fillStyle='#FFFFFF';c.font=font('800',56);c.fillText('MF Odak',lx+136,ly+52);
      c.fillStyle='rgba(255,255,255,.75)';c.font=font('600',32);c.fillText('Hedefine odaklan',lx+136,ly+96);
      // başlık
      c.textAlign='center';
      if(iPus)c.drawImage(iPus,W/2-44,300,88,88);
      c.fillStyle='#FFFFFF';c.font=font('800',76);c.fillText('Matematiğin İzinde',W/2,470);
      c.fillStyle='rgba(255,255,255,.8)';c.font=font('600',38);c.fillText(d.tarih,W/2,530);
      // sonuç kartı
      var kx=90,ky=600,kw=W-180,kh=740;
      c.save();c.shadowColor='rgba(8,12,50,.45)';c.shadowBlur=60;c.shadowOffsetY=24;c.fillStyle='#FFFFFF';yuvarlak(c,kx,ky,kw,kh,48);c.fill();c.restore();
      c.fillStyle=LAC;c.font=font('900',240);c.fillText(d.d+'/'+d.n,W/2,ky+280);
      c.fillStyle='#5A6699';c.font=font('700',40);c.fillText('doğru',W/2,ky+345);
      var r=46,ara=124,bx=W/2-ara*(d.n-1)/2;
      for(var i=0;i<d.n;i++){var dg=d.sonuc[i];c.fillStyle=dg?YES:TUR;c.beginPath();c.arc(bx+i*ara,ky+450,r,0,Math.PI*2);c.fill();
        var ic=dg?iOk:iX;if(ic)c.drawImage(ic,bx+i*ara-28,ky+450-28,56,56);}
      c.fillStyle=MAVI;c.font=font('800',52);c.fillText(d.mesaj,W/2,ky+580);
      c.strokeStyle='#DCE2FF';c.lineWidth=3;c.beginPath();c.moveTo(kx+60,ky+630);c.lineTo(kx+kw-60,ky+630);c.stroke();
      c.textAlign='left';var sy=ky+693;c.fillStyle=LAC;c.font=font('800',40);
      if(iAlev)c.drawImage(iAlev,kx+70,sy-46,56,56);
      c.fillText(d.seri>0?d.seri+' günlük seri':'Seri başladı',kx+140,sy);
      if(d.durak){c.textAlign='right';c.fillText(d.durak,kx+kw-70,sy);if(iKonum)c.drawImage(iKonum,kx+kw-70-56-c.measureText(d.durak).width-14,sy-46,56,56);}
      // bilge aslan: kartın altında, yumuşak ışık halkası üstünde
      if(iAslan){
        var aw=500,ah=aw*124/120,ax=W/2-aw/2,ay=H-ah-50;
        var hl=c.createRadialGradient(W/2,ay+ah*.62,20,W/2,ay+ah*.62,aw*.62);hl.addColorStop(0,'rgba(255,176,64,.32)');hl.addColorStop(1,'rgba(255,176,64,0)');
        c.fillStyle=hl;c.fillRect(0,ay-40,W,ah+90);
        c.fillStyle='rgba(8,12,50,.35)';c.beginPath();c.ellipse(W/2,ay+ah*.955,aw*.34,aw*.05,0,0,Math.PI*2);c.fill();
        c.drawImage(iAslan,ax,ay,aw,ah);
      }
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
    var G=window.LEX_GERI,p=document.createElement('div');p.className='iz-pencere pk-pen';
    p.innerHTML='<div class="iz-p-ic" role="dialog" aria-modal="true" aria-labelledby="pk-bas"><h3 id="pk-bas"><svg class="ic" aria-hidden="true"><use href="#i-paylas"/></svg>Sonucunu paylaş</h3>'+
      '<div class="pk-on"><img alt="Paylaşım kartı önizlemesi" hidden><span>Hazırlanıyor…</span></div>'+
      '<button type="button" class="mt-btn pk-git" disabled>Paylaş</button><button type="button" class="mt-btn2 pk-kapat">Vazgeç</button></div>';
    document.body.appendChild(p);requestAnimationFrame(function(){p.classList.add('acik');});
    var kapandi=false,son=null,url=null,img=p.querySelector('img'),bek=p.querySelector('.pk-on span'),git=p.querySelector('.pk-git');
    function kapat(){if(kapandi)return;kapandi=true;if(G&&G.dus&&G.ust&&G.ust()==='pk-pen')G.dus('pk-pen');p.classList.remove('acik');setTimeout(function(){p.remove();if(url)URL.revokeObjectURL(url);},250);}
    if(G&&G.ekle)G.ekle('pk-pen',kapat);
    p.addEventListener('click',function(e){if(e.target===p)kapat();});p.querySelector('.pk-kapat').onclick=kapat;
    function hazirla(){git.disabled=true;son=null;
      ciz(d).then(blob).then(function(b){if(kapandi)return;son=b;if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(b);img.src=url;img.hidden=false;bek.hidden=true;git.disabled=false;})
        ['catch'](function(){bek.hidden=false;bek.textContent='Görsel hazırlanamadı.';});}
    git.onclick=function(){if(!son)return;git.disabled=true;paylas(son,'mf-odak-yolculuk-'+d.gun+'.png').then(function(r){git.disabled=false;if(r==='ok')kapat();else if(r==='indi')bek.hidden=false,bek.textContent='Görsel kaydedildi. Instagram’da hikâyene ekleyebilirsin.';});};
    hazirla();
  };
  window.MF_PAYLAS_CIZ=ciz; // test için
})();

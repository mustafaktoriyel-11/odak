/* Matematiğin İzinde – harita canlıları (boz ayı, kutup ayısı, kanguru, panda, ren geyiği, balina, yelkenli, deve).
   Yeni hayvan eklemek için: CANLILAR dizisine {id,x,y,px,cizim,animler,kart} ekle, çizimi yaz, css/uygulama.css'te ".cn-<id>" kurallarını ekle.
   x,y harita koordinatı (rota.json ile aynı); px: görününce ekrandaki SABİT boyut (100x100 kutu, px); cizim() 100x100 kutuda, alt orta (50,95) zemine basar.
   Görünürlük: uzak zoomda canlılar HİÇ görünmez; harita ölçeği (--ks) eşiği geçince pop-in ile belirir (eşik: açılış ölçeğinin 1,8 katı, en az en uzak ölçeğin 3,5 katı); eşiğin altında yumuşakça kaybolur.
   animler: [{ad, sinif, sure(ms), ara:[min,max](sn) -> rastgele aralık, cift:(0-1) çift tekrar olasılığı, dokun:true -> dokununca oynar, dongu:true -> görünürken sürekli döner}]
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

  // ---- ortak çizim yardımcıları (aynı dil: radyal gradyan gövde, kalın koyu hat, büyük göz + beyaz parıltı, allık) ----
  function gr(id,a,b,c){return '<radialGradient id="cn-'+id+'" cx="42%" cy="32%" r="75%"><stop offset="0" stop-color="'+a+'"/><stop offset=".6" stop-color="'+b+'"/><stop offset="1" stop-color="'+c+'"/></radialGradient>';}
  function goz(cx,cy,s,renk,beyaz){s=s||1;return '<g class="goz">'+(beyaz?'<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+(4.6*s)+'" ry="'+(5.4*s)+'" fill="#fff"/><ellipse cx="'+(cx+.4)+'" cy="'+(cy+.4)+'" rx="'+(3.4*s)+'" ry="'+(4.2*s)+'" fill="'+renk+'"/>':'<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+(4.2*s)+'" ry="'+(5*s)+'" fill="'+(renk||'#2B1A0C')+'"/>')+'<circle cx="'+(cx+1.4*s)+'" cy="'+(cy-1.8*s)+'" r="'+(1.7*s)+'" fill="#fff"/><circle cx="'+(cx-1.3*s)+'" cy="'+(cy+2*s)+'" r="'+(.8*s)+'" fill="#fff" opacity=".8"/></g>';}
  function golge(cx,rx,renk){return '<ellipse class="golge" cx="'+(cx+3)+'" cy="95" rx="'+rx+'" ry="7" fill="'+renk+'" opacity=".24"/>';}
  function allik(x,y,rx){return '<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+(rx*.6)+'" fill="#E8727A" opacity=".38"/>';}
  function isik(x,y,rx,ry,r){return '<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" transform="rotate('+(r||-20)+' '+x+' '+y+')" fill="#fff" opacity=".75"/>';}

  // ---- kutup ayısı ----
  function kutupCizim(){
    var k='#3E5878';
    return '<defs>'+gr('kt-g','#FFFFFF','#EAF2FA','#C5D8EA')+gr('kt-b','#FFFFFF','#F3EEE4','#E3D9C8')+'</defs>'+
    '<path d="M3 95 L12 68 L21 95Z" fill="#CFE9F7" stroke="#6C93B8" stroke-width="2" stroke-linejoin="round"/><path d="M12 68 L8 85 L12 82Z" fill="#fff" opacity=".8"/>'+
    '<path d="M79 96 L89 61 L100 96Z" fill="#CFE9F7" stroke="#6C93B8" stroke-width="2" stroke-linejoin="round"/><path d="M89 61 L84 82 L89 78Z" fill="#fff" opacity=".8"/>'+
    '<ellipse cx="16" cy="96" rx="16" ry="5" fill="#F7FBFF" stroke="#A9C3DA" stroke-width="1.6"/><ellipse cx="86" cy="97" rx="15" ry="4.5" fill="#F7FBFF" stroke="#A9C3DA" stroke-width="1.6"/>'+
    '<g class="tum">'+golge(50,36,'#3C5E80')+
    '<ellipse cx="50" cy="70" rx="27" ry="25" fill="url(#cn-kt-g)" stroke="'+k+'" stroke-width="2.6"/>'+
    '<ellipse cx="51" cy="75" rx="15" ry="15" fill="#fff" opacity=".7"/>'+
    '<ellipse cx="26" cy="72" rx="8" ry="14" transform="rotate(16 26 72)" fill="url(#cn-kt-g)" stroke="'+k+'" stroke-width="2.4"/>'+
    '<ellipse cx="76" cy="72" rx="8" ry="14" transform="rotate(-16 76 72)" fill="url(#cn-kt-g)" stroke="'+k+'" stroke-width="2.4"/>'+
    '<g class="ayak-a"><ellipse cx="34" cy="90" rx="12" ry="7.5" fill="#E4EEF8" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="34" cy="91" rx="6.5" ry="4" fill="#9FB4CA"/></g>'+
    '<g class="ayak-b"><ellipse cx="67" cy="90" rx="12" ry="7.5" fill="#E4EEF8" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="67" cy="91" rx="6.5" ry="4" fill="#9FB4CA"/></g>'+
    '<g class="bas">'+
      '<circle cx="30" cy="22" r="9" fill="#EEF5FB" stroke="'+k+'" stroke-width="2.4"/><circle cx="31" cy="23" r="4.8" fill="#F2C4C4"/>'+
      '<circle cx="70" cy="22" r="9" fill="#EEF5FB" stroke="'+k+'" stroke-width="2.4"/><circle cx="69" cy="23" r="4.8" fill="#F2C4C4"/>'+
      '<ellipse cx="50" cy="40" rx="25" ry="21" fill="url(#cn-kt-g)" stroke="'+k+'" stroke-width="2.6"/>'+
      isik(38,27,7,3)+
      '<ellipse cx="55" cy="47" rx="13" ry="10" fill="url(#cn-kt-b)" stroke="#B9CBDC" stroke-width="1.2"/>'+
      allik(38,45,4.2)+allik(70,44,3.8)+
      '<g class="gozler">'+goz(42,36,1,'#1E2A38')+goz(62,36,1,'#1E2A38')+'</g>'+
      '<g class="burun"><ellipse cx="55" cy="43" rx="4.6" ry="3.2" fill="#26323F"/><ellipse cx="53.6" cy="41.9" rx="1.6" ry=".9" fill="#fff" opacity=".8"/></g>'+
      '<path d="M55 46 v2 M55 48 q-3.2 3 -6.4 .4 M55 48 q3.2 3 6.4 .4" stroke="#26323F" stroke-width="1.8" fill="none" stroke-linecap="round"/>'+
    '</g></g>';
  }

  // ---- kanguru ----
  function kanguruCizim(){
    var k='#5E3017';
    return '<defs>'+gr('kg-g','#E8AB78','#C77A42','#A25A2B')+gr('kg-b','#FFF0D8','#F6DDB8','#E9C597')+'</defs>'+
    // kızıl toprak zemin + taşlar
    '<ellipse cx="16" cy="97" rx="24" ry="6" fill="#E3A47A" stroke="#B26B44" stroke-width="1.6"/><ellipse cx="86" cy="98" rx="18" ry="5" fill="#E3A47A" stroke="#B26B44" stroke-width="1.6"/>'+
    '<path d="M84 95 q2 -8 8 -7 q5 1 4 7Z" fill="#C98A66" stroke="#8A4E2C" stroke-width="1.6" stroke-linejoin="round"/><path d="M6 92 q1 -5 6 -4 q3 1 3 4Z" fill="#C98A66" stroke="#8A4E2C" stroke-width="1.4" stroke-linejoin="round"/>'+
    golge(46,32,'#6A3A1A')+
    '<g class="tum">'+
    // kalın uzun kuyruk (yere dayalı, üçüncü ayak)
    '<g class="kuyruk"><path d="M38 70 Q22 80 8 91 Q4 95 10 96 Q26 96 44 90Z" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.6" stroke-linejoin="round"/><path d="M14 93 Q26 90 38 82" fill="none" stroke="#F2C08E" stroke-width="2" stroke-linecap="round" opacity=".7"/></g>'+
    // koca arka bacak (uyluk) + uzun ayak
    '<ellipse cx="44" cy="76" rx="17" ry="17" transform="rotate(-12 44 76)" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.6"/>'+
    '<path d="M36 88 Q38 94 52 94 L76 94 Q82 93 80 89 Q76 86 66 87 L54 86 Q46 80 40 82Z" fill="#B96B38" stroke="'+k+'" stroke-width="2.5" stroke-linejoin="round"/><path d="M72 90.5 h5 M68 91.5 h3" stroke="#5E3017" stroke-width="1.4" stroke-linecap="round"/>'+
    // gövde (öne eğik)
    '<ellipse cx="48" cy="55" rx="17" ry="25" transform="rotate(14 48 55)" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.6"/>'+
    '<ellipse cx="52" cy="60" rx="9" ry="14" transform="rotate(14 52 60)" fill="url(#cn-kg-b)"/>'+
    // karın kesesi + minik yavru
    '<g class="yavru"><circle cx="54" cy="62" r="5.4" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="1.8"/><ellipse cx="51.6" cy="56.6" rx="1.9" ry="3.2" transform="rotate(-14 51.6 56.6)" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="1.4"/><ellipse cx="57.4" cy="56.8" rx="1.9" ry="3.2" transform="rotate(14 57.4 56.8)" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="1.4"/><circle cx="52.4" cy="61.4" r="1.1" fill="#2B1A0C"/><circle cx="56.4" cy="61.4" r="1.1" fill="#2B1A0C"/></g>'+
    '<path d="M44 65 Q53 73 61 66" fill="#F6DDB8" stroke="#A8703C" stroke-width="2" stroke-linecap="round"/>'+
    // küçük ön kol (göğüste)
    '<ellipse cx="60" cy="47" rx="3.8" ry="7" transform="rotate(-38 60 47)" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.2"/><circle cx="55.4" cy="51" r="2.4" fill="#A25A2B" stroke="'+k+'" stroke-width="1.6"/>'+
    // baş
    '<g class="bas">'+
      '<g class="kulak-a"><path d="M49 22 Q46 8 52 8 Q58 9 58 22Z" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.3" stroke-linejoin="round"/><path d="M51 20 Q50 12 53 12 Q56 13 56 20Z" fill="#F2B3A8"/></g>'+
      '<g class="kulak-b"><path d="M60 21 Q61 8 67 8 Q71 10 67 22Z" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.3" stroke-linejoin="round"/><path d="M62 19 Q63 12 66 12 Q68 14 65 20Z" fill="#F2B3A8"/></g>'+
      '<ellipse cx="58" cy="29" rx="13" ry="11" fill="url(#cn-kg-g)" stroke="'+k+'" stroke-width="2.6"/>'+
      '<ellipse cx="71" cy="34" rx="12" ry="6.6" transform="rotate(12 71 34)" fill="url(#cn-kg-b)" stroke="#C99A62" stroke-width="1.3"/>'+
      isik(52,22,5,2.2)+
      allik(52,34,3.4)+
      '<g class="gozler">'+goz(54,27,.9)+goz(63,26,.9)+'</g>'+
      '<ellipse cx="80" cy="33" rx="3.4" ry="2.7" fill="#3A2412"/><ellipse cx="79" cy="32" rx="1.1" ry=".7" fill="#fff" opacity=".8"/>'+
      '<path d="M72 38 Q76 41 80 38" stroke="#3A2412" stroke-width="1.6" fill="none" stroke-linecap="round"/>'+
    '</g></g>';
  }

  // ---- panda ----
  function pandaCizim(){
    var k='#26262B',bb='<defs>'+gr('pn-g','#FFFFFF','#F3F3F1','#D9D9D4')+gr('pn-k','#5C5C62','#33333A','#1E1E23')+'</defs>';
    function sap(x,h,r){return '<g transform="rotate('+r+' '+x+' 96)"><rect x="'+(x-3.4)+'" y="'+(96-h)+'" width="6.8" height="'+h+'" rx="3" fill="#8CCB62" stroke="#3F7A2A" stroke-width="2"/>'+
      '<path d="M'+(x-3.4)+' '+(96-h*.35)+'h6.8 M'+(x-3.4)+' '+(96-h*.68)+'h6.8" stroke="#3F7A2A" stroke-width="1.6"/><path d="M'+(x+3)+' '+(96-h*.68)+' q9 -3 11 -10 q-9 0 -11 10Z M'+(x-3)+' '+(96-h*.35)+' q-9 -3 -11 -10 q9 0 11 10Z" fill="#9AD66E" stroke="#3F7A2A" stroke-width="1.4" stroke-linejoin="round"/></g>';}
    return bb+sap(9,86,-3)+sap(19,64,2)+sap(91,80,4)+sap(82,56,-2)+
    golge(50,34,'#2A3A20')+
    '<g class="tum">'+
    // gövde
    '<ellipse cx="50" cy="72" rx="26" ry="23" fill="url(#cn-pn-g)" stroke="'+k+'" stroke-width="2.6"/><ellipse cx="50" cy="79" rx="15" ry="13" fill="#fff" opacity=".6"/>'+
    // bacaklar
    '<ellipse cx="30" cy="88" rx="12" ry="8.5" fill="url(#cn-pn-k)" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="30" cy="90" rx="6" ry="3.8" fill="#8E8E96"/>'+
    '<ellipse cx="70" cy="88" rx="12" ry="8.5" fill="url(#cn-pn-k)" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="70" cy="90" rx="6" ry="3.8" fill="#8E8E96"/>'+
    // sağ kol (el sallar)
    '<g class="pati"><ellipse cx="73" cy="68" rx="8" ry="14" transform="rotate(-20 73 68)" fill="url(#cn-pn-k)" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="68" cy="80" rx="4.4" ry="3.2" fill="#8E8E96"/></g>'+
    // sol kol + bambu
    '<g class="bambu"><path d="M30 82 L46 49" stroke="#3F7A2A" stroke-width="8.6" stroke-linecap="round"/><path d="M30 82 L46 49" stroke="#8CCB62" stroke-width="5.6" stroke-linecap="round"/><path d="M33.5 74 l5 2.4 M38 64.6 l5 2.4" stroke="#3F7A2A" stroke-width="1.6" stroke-linecap="round"/><path d="M46 49 q8 -4 12 -14 q-10 2 -12 14Z" fill="#9AD66E" stroke="#3F7A2A" stroke-width="1.4" stroke-linejoin="round"/></g>'+
    '<ellipse cx="29" cy="66" rx="8" ry="14" transform="rotate(26 29 66)" fill="url(#cn-pn-k)" stroke="'+k+'" stroke-width="2.4"/><ellipse cx="39.5" cy="63.5" rx="5.2" ry="4.4" transform="rotate(26 39.5 63.5)" fill="#2E2E34" stroke="'+k+'" stroke-width="1.8"/>'+
    // baş
    '<g class="bas">'+
      '<circle cx="29" cy="19" r="9.5" fill="url(#cn-pn-k)" stroke="'+k+'" stroke-width="2.4"/><circle cx="71" cy="19" r="9.5" fill="url(#cn-pn-k)" stroke="'+k+'" stroke-width="2.4"/>'+
      '<ellipse cx="50" cy="38" rx="25" ry="21" fill="url(#cn-pn-g)" stroke="'+k+'" stroke-width="2.6"/>'+
      isik(37,24,7,3)+
      '<ellipse cx="38" cy="36" rx="6.8" ry="8.6" transform="rotate(22 38 36)" fill="#2A2A30"/><ellipse cx="62" cy="36" rx="6.8" ry="8.6" transform="rotate(-22 62 36)" fill="#2A2A30"/>'+
      '<g class="gozler">'+goz(39,36,.85,'#1B1B20',1)+goz(61,36,.85,'#1B1B20',1)+'</g>'+
      allik(31,47,3.6)+allik(69,47,3.6)+
      '<ellipse cx="50" cy="44" rx="4.8" ry="3.3" fill="#26262B"/><ellipse cx="48.6" cy="42.8" rx="1.6" ry=".9" fill="#fff" opacity=".8"/>'+
      '<path class="agiz-k" d="M50 47 v2 M50 49 q-3.4 3 -6.8 .4 M50 49 q3.4 3 6.8 .4" stroke="#26262B" stroke-width="1.8" fill="none" stroke-linecap="round"/>'+
      '<g class="agiz-a"><ellipse cx="50" cy="51.5" rx="5.4" ry="5.6" fill="#5A1E1A" stroke="#26262B" stroke-width="1.6"/><ellipse cx="50" cy="54.8" rx="3.2" ry="2.1" fill="#E56A6A"/></g>'+
    '</g></g>';
  }

  // ---- ren geyiği ----
  function renCizim(){
    var k='#5A3418';
    function dal(){var d='M78 28 Q74 16 82 8 M80 20 Q86 18 90 12 M78 16 Q73 12 72 5';return '<path d="'+d+'" fill="none" stroke="#7A4E23" stroke-width="5.6" stroke-linecap="round" stroke-linejoin="round"/><path d="'+d+'" fill="none" stroke="#EBD3A6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>';}
    return '<defs>'+gr('rn-g','#D9A56E','#B27840','#8E5A2C')+gr('rn-b','#FFF3DE','#F4E0BD','#E5CB9B')+'</defs>'+
    '<ellipse cx="12" cy="97" rx="20" ry="5.5" fill="#F7FBFF" stroke="#A9C3DA" stroke-width="1.6"/><ellipse cx="82" cy="98" rx="22" ry="5" fill="#F7FBFF" stroke="#A9C3DA" stroke-width="1.6"/>'+
    '<g transform="translate(7 93) scale(.7)"><path d="M-9 -1 L0 -15 L9 -1 Z M-7.5 -9 L0 -22 L7.5 -9 Z" fill="#2F6B4F" stroke="#2F6B4F" stroke-width="2.4" stroke-linejoin="round"/><path d="M-5 -17 L0 -26 L5 -17Z" fill="#F7FBFF" opacity=".9"/></g>'+
    golge(46,34,'#3C5E80')+
    '<g class="tum"><g transform="translate(-7 0)">'+
    // boyun + baş
    '<g class="bas">'+
      '<path d="M54 66 Q56 44 66 32 L80 40 Q74 52 74 68Z" fill="url(#cn-rn-g)" stroke="'+k+'" stroke-width="2.6" stroke-linejoin="round"/><path d="M62 62 Q64 50 70 42 L74 48 Q70 56 70 64Z" fill="url(#cn-rn-b)"/>'+
      '<g class="kulak"><ellipse cx="73" cy="29" rx="4" ry="8" transform="rotate(-40 73 29)" fill="url(#cn-rn-g)" stroke="'+k+'" stroke-width="2.2"/><ellipse cx="73" cy="30" rx="1.8" ry="5" transform="rotate(-40 73 30)" fill="#F2B3A8"/></g>'+
      dal()+
      '<ellipse cx="80" cy="36" rx="13" ry="10.5" transform="rotate(14 80 36)" fill="url(#cn-rn-g)" stroke="'+k+'" stroke-width="2.6"/>'+
      '<ellipse cx="91" cy="41" rx="7.4" ry="6" transform="rotate(14 91 41)" fill="url(#cn-rn-b)" stroke="#C9A872" stroke-width="1.2"/>'+
      '<ellipse cx="96.4" cy="40.4" rx="3.4" ry="2.8" fill="#3A2412"/><ellipse cx="95.6" cy="39.4" rx="1.1" ry=".7" fill="#fff" opacity=".8"/>'+
      allik(82,44,3.6)+
      '<g class="gozler">'+goz(82,34,1)+'</g>'+
      '<path d="M91 46 q3 2.4 6 .6" stroke="#3A2412" stroke-width="1.6" fill="none" stroke-linecap="round"/>'+
    '</g>'+
    // uzak bacaklar
    '<rect x="37" y="72" width="7.4" height="22" rx="3.4" fill="#8E5A2C" stroke="'+k+'" stroke-width="2.2"/><rect x="63" y="72" width="7.4" height="22" rx="3.4" fill="#8E5A2C" stroke="'+k+'" stroke-width="2.2"/>'+
    '<path d="M36.6 92 h8.2 v3 h-8.2Z M62.6 92 h8.2 v3 h-8.2Z" fill="#3A2412"/>'+
    // kuyruk
    '<ellipse cx="19" cy="60" rx="5.4" ry="4.4" fill="#FFF3DE" stroke="'+k+'" stroke-width="2"/>'+
    // gövde
    '<ellipse cx="46" cy="66" rx="27" ry="15.5" fill="url(#cn-rn-g)" stroke="'+k+'" stroke-width="2.6"/><ellipse cx="46" cy="75" rx="19" ry="6.4" fill="url(#cn-rn-b)"/>'+
    isik(34,58,8,2.6,-12)+
    // yakın bacaklar
    '<rect x="29" y="72" width="8" height="22" rx="3.6" fill="url(#cn-rn-g)" stroke="'+k+'" stroke-width="2.4"/><rect x="55" y="72" width="8" height="22" rx="3.6" fill="url(#cn-rn-g)" stroke="'+k+'" stroke-width="2.4"/>'+
    '<path d="M28.6 92 h8.8 v3.4 h-8.8Z M54.6 92 h8.8 v3.4 h-8.8Z" fill="#3A2412" stroke="'+k+'" stroke-width="1.4" stroke-linejoin="round"/>'+
    '</g></g>';
  }

  // ---- balina ----
  function balinaCizim(){
    var k='#1F3F6B';
    return '<defs>'+gr('bl-g','#7DB6EA','#4C86C6','#33619B')+gr('bl-b','#F4FAFF','#DCEBF8','#BFD7EE')+'</defs>'+
    '<ellipse cx="50" cy="93" rx="46" ry="6" fill="#2D5B86" opacity=".2"/>'+
    '<g class="tum"><g transform="translate(47 90) scale(.93) translate(-50 -90)">'+
    // fıskiye
    '<g transform="translate(30 50)"><g class="fisk"><path d="M0 0 Q-1 -16 0 -26 M0 -10 Q-9 -20 -14 -16 M0 -10 Q9 -20 14 -16" fill="none" stroke="#E8F5FF" stroke-width="5" stroke-linecap="round"/><path d="M0 0 Q-1 -16 0 -26 M0 -10 Q-9 -20 -14 -16 M0 -10 Q9 -20 14 -16" fill="none" stroke="#7FB8E6" stroke-width="2.2" stroke-linecap="round"/>'+
      '<circle cx="-16" cy="-8" r="2.8" fill="#E8F5FF" stroke="#7FB8E6" stroke-width="1.2"/><circle cx="16" cy="-9" r="2.6" fill="#E8F5FF" stroke="#7FB8E6" stroke-width="1.2"/><circle cx="-6" cy="-30" r="2.2" fill="#E8F5FF" stroke="#7FB8E6" stroke-width="1.2"/><circle cx="7" cy="-28" r="2.4" fill="#E8F5FF" stroke="#7FB8E6" stroke-width="1.2"/></g></g>'+
    // kuyruk (arkada)
    '<g class="kuyruk"><path d="M78 74 Q86 64 84 52 Q80 44 76 40 Q84 40 90 36 Q96 44 92 52 Q98 48 100 42 Q100 56 92 66 Q88 74 84 80Z" fill="url(#cn-bl-g)" stroke="'+k+'" stroke-width="2.6" stroke-linejoin="round"/><path d="M86 46 Q90 52 86 60" stroke="#A5D0F4" stroke-width="2" fill="none" stroke-linecap="round" opacity=".8"/></g>'+
    // gövde
    '<path d="M8 74 Q6 54 28 50 Q52 44 74 58 Q88 66 82 80 Q70 90 40 90 Q12 90 8 74Z" fill="url(#cn-bl-g)" stroke="'+k+'" stroke-width="2.8" stroke-linejoin="round"/>'+
    '<path d="M10 78 Q30 92 70 86 Q58 92 36 91 Q14 90 10 78Z" fill="url(#cn-bl-b)"/><path d="M26 84 q4 3 8 3 M38 85 q4 3 9 3 M50 85 q4 2 8 2" stroke="#9FBEDC" stroke-width="1.6" fill="none" stroke-linecap="round"/>'+
    isik(34,56,12,3,-12)+
    '<ellipse cx="30" cy="50" rx="3.2" ry="1.6" fill="#1F3F6B" opacity=".55"/>'+
    '<path d="M44 80 Q50 86 56 82 Q52 76 44 80Z" fill="#5D97D4" stroke="'+k+'" stroke-width="2" stroke-linejoin="round"/>'+
    allik(24,72,4.6)+
    '<g class="gozler">'+goz(24,64,1.2)+'</g>'+
    '<path d="M10 76 q5 5 12 3" stroke="'+k+'" stroke-width="2" fill="none" stroke-linecap="round"/>'+
    '</g></g>'+
    // dalgalar (önde)
    '<path d="M2 88 q6 -5 12 0 t12 0 t12 0 t12 0 t12 0 t12 0 t12 0 t12 0 V100 H2Z" fill="#5FA3D6" stroke="#2D6FA8" stroke-width="1.8" stroke-linejoin="round" opacity=".95"/>'+
    '<path d="M8 91 q5 -3 10 0 M34 92 q5 -3 10 0 M62 91 q5 -3 10 0 M84 93 q4 -3 8 0" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".85"/>';
  }

  // ---- yelkenli ----
  function yelkenCizim(){
    var k='#4A2E1A';
    return '<defs>'+gr('ye-g','#FFFFFF','#FDF3E0','#EBD9B8')+gr('ye-h','#E8794F','#C65A33','#9E3F1F')+'</defs>'+
    '<ellipse cx="50" cy="94" rx="44" ry="5.5" fill="#2D5B86" opacity=".2"/>'+
    '<g class="tum"><g transform="translate(50 94) scale(.92) translate(-50 -99)">'+
    '<line x1="48" y1="86" x2="48" y2="12" stroke="'+k+'" stroke-width="3.4" stroke-linecap="round"/>'+
    '<g class="bayrak"><path d="M48 14 L48 4 Q58 2 66 8 Q58 12 48 12Z" fill="#FF8A1F" stroke="#B85A00" stroke-width="1.8" stroke-linejoin="round"/></g>'+
    '<g class="yelken"><path d="M45 18 Q22 46 14 78 L45 78Z" fill="url(#cn-ye-g)" stroke="#8A7A5A" stroke-width="2.2" stroke-linejoin="round"/><path d="M45 28 Q32 46 26 70" fill="none" stroke="#fff" stroke-width="2.6" opacity=".8" stroke-linecap="round"/></g>'+
    '<g class="yelken2"><path d="M51 26 Q74 50 84 78 L51 78Z" fill="url(#cn-ye-g)" stroke="#8A7A5A" stroke-width="2.2" stroke-linejoin="round"/><path d="M56 40 Q68 54 74 70" fill="none" stroke="#fff" stroke-width="2.4" opacity=".8" stroke-linecap="round"/></g>'+
    '<path d="M6 78 H94 Q88 94 70 94 H30 Q12 94 6 78Z" fill="url(#cn-ye-h)" stroke="'+k+'" stroke-width="2.8" stroke-linejoin="round"/>'+
    '<path d="M10 82 H90" stroke="#FFD9A8" stroke-width="2.2" stroke-linecap="round" opacity=".8"/>'+
    '<g class="gozler">'+goz(38,86,.62)+goz(58,86,.62)+'</g>'+
    allik(29,90,2.6)+allik(67,90,2.6)+'<path d="M45 91 q3 2 6 0" stroke="'+k+'" stroke-width="1.4" fill="none" stroke-linecap="round"/>'+
    '</g></g>'+
    '<path d="M2 90 q6 -5 12 0 t12 0 t12 0 t12 0 t12 0 t12 0 t12 0 t12 0 V100 H2Z" fill="#5FA3D6" stroke="#2D6FA8" stroke-width="1.8" stroke-linejoin="round" opacity=".95"/>'+
    '<path d="M8 93 q5 -3 10 0 M34 94 q5 -3 10 0 M62 93 q5 -3 10 0 M84 95 q4 -3 8 0" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".85"/>';
  }

  // ---- deve ----
  function deveCizim(){
    var k='#6B4420';
    function bac(x,on){   // dizden kırık, ince bacak + yassı ayak (x: bacağın sol kenarı)
      var f=on?'url(#cn-dv-g)':'#B5823A';
      return '<path d="M'+x+' 50 L'+(x+6.4)+' 50 L'+(x+6.4)+' 68 Q'+(x+8.2)+' 72 '+(x+5.6)+' 76 L'+(x+5.2)+' 92 L'+(x+0.6)+' 92 L'+(x+0.8)+' 76 Q'+(x-1.6)+' 72 '+x+' 68Z" fill="'+f+'" stroke="'+k+'" stroke-width="2.3" stroke-linejoin="round"/>'+
        '<ellipse cx="'+(x+3)+'" cy="93.4" rx="7.6" ry="2.9" fill="'+(on?'#A9763A':'#8A6030')+'" stroke="'+k+'" stroke-width="1.7"/>';
    }
    return '<defs>'+gr('dv-g','#EBC27E','#D9A65A','#C08A3E')+gr('dv-b','#FFF1D2','#F3DDAE','#E4C687')+'</defs>'+
    '<ellipse cx="18" cy="97" rx="26" ry="6.5" fill="#F6E3B0" stroke="#CFAE6A" stroke-width="1.6"/><ellipse cx="86" cy="98" rx="20" ry="5.5" fill="#F6E3B0" stroke="#CFAE6A" stroke-width="1.6"/>'+
    '<g transform="translate(6 92) scale(.8)"><rect x="-3" y="-24" width="6" height="25" rx="3" fill="#6DB36A" stroke="#2F6B3A" stroke-width="1.8"/><path d="M3 -9 H9 V-17" fill="none" stroke="#2F6B3A" stroke-width="6.6" stroke-linecap="round"/><path d="M3 -9 H9 V-17" fill="none" stroke="#6DB36A" stroke-width="3.6" stroke-linecap="round"/></g>'+
    golge(46,36,'#6A4A1A')+
    '<g class="tum"><g transform="translate(-6 0)">'+
    // U/S kıvrımlı boyun + uzun baş (gövdenin arkasından başlar)
    '<g class="bas">'+
      '<path d="M62 44 C71 48 79 46 79 38 C79 31 81 27 85 26" fill="none" stroke="'+k+'" stroke-width="11.6" stroke-linecap="round"/><path d="M62 44 C71 48 79 46 79 38 C79 31 81 27 85 26" fill="none" stroke="#D9A65A" stroke-width="8.2" stroke-linecap="round"/>'+
      '<path d="M65 43 C72 46 76 44 76.4 38" fill="none" stroke="#F3DDAE" stroke-width="2.4" stroke-linecap="round" opacity=".8"/>'+
      '<g class="kulak"><circle cx="85" cy="19.6" r="2.7" fill="url(#cn-dv-g)" stroke="'+k+'" stroke-width="2"/></g>'+
      '<g transform="rotate(-9 90 25)"><ellipse cx="90" cy="25" rx="10.5" ry="5.8" fill="url(#cn-dv-g)" stroke="'+k+'" stroke-width="2.5"/>'+
      '<g class="cene"><ellipse cx="97.4" cy="25.4" rx="6.2" ry="4.6" fill="url(#cn-dv-b)" stroke="#C9A268" stroke-width="1.2"/><ellipse cx="96.4" cy="30.6" rx="5" ry="2.7" fill="#EBB69A" stroke="#B9835F" stroke-width="1.4"/><ellipse cx="101.6" cy="23.4" rx="1.2" ry="1" fill="#3A2412"/><path d="M91.6 28.6 q4.4 2.2 9.2 .2" stroke="#3A2412" stroke-width="1.5" fill="none" stroke-linecap="round"/></g>'+
      '<g class="gozler">'+goz(88.4,23.4,.7)+'</g>'+
      '<path d="M84.2 23.4 A4.2 4.2 0 0 1 92.6 23.4Z" fill="#D9A65A" stroke="'+k+'" stroke-width="1.4" stroke-linejoin="round"/><path d="M84 22 q-2 -1.4 -3.4 -1.2 M85.4 20.6 q-1.6 -2.2 -3 -2.4 M88 19.8 q-.6 -2.6 -2 -3.4" stroke="#3A2412" stroke-width="1.2" fill="none" stroke-linecap="round"/></g>'+
    '</g>'+
    // uzak bacaklar
    bac(40,false)+bac(66,false)+bac(26,true)+bac(54,true)+
    // ince kuyruk + püskül
    '<path d="M16 44 Q8 48 9.6 60" fill="none" stroke="'+k+'" stroke-width="2.4" stroke-linecap="round"/><ellipse cx="9.8" cy="62.4" rx="2.6" ry="4" fill="#7A4E26" stroke="'+k+'" stroke-width="1.5"/>'+
    // yatay ince gövde + üstünde yumuşak hörgüç
    '<path d="M15 47 C15 41 21 39 28 38 C30 30 35 25 41 25 C47 25 52 31 55 37 C61 38 68 39 70 43 C73 49 70 55 62 56 C52 58 34 58 26 56 C18 54 15 51 15 47Z" fill="url(#cn-dv-g)" stroke="'+k+'" stroke-width="2.7" stroke-linejoin="round"/>'+
    '<ellipse cx="44" cy="52" rx="19" ry="3.4" fill="url(#cn-dv-b)" opacity=".8"/>'+
    isik(40,31,5,2.4,-30)+isik(32,44,7,2,-8)+
    '</g></g>';
  }

  // px: görününce ekrandaki SABİT kutu boyutu (100x100 çizim kutusu, px); yakınlaşıp uzaklaştıkça değişmez.
  var CANLILAR=[
    {id:'ayi',x:441,y:392,px:44,cizim:ayiCizim,
     animler:[
       {ad:'kirp',sinif:'a-kirp',sure:230,ara:[4,9],cift:.3},
       {ad:'cevir',sinif:'a-cevir',sure:2600,ara:[10,18]},
       {ad:'esne',sinif:'a-esne',sure:2900,ara:[25,40]},
       {ad:'sal',sinif:'a-sal',sure:1050,dokun:true}],
     kart:null},   // kart opsiyonel: {id:'hudson',gecikme:600} verilirse dokununca bilgi kartı da açılır
    {id:'kutup',x:880,y:252,px:44,cizim:kutupCizim,
     animler:[
       {ad:'kirp',sinif:'a-kirp',sure:230,ara:[4,9],cift:.3},
       {ad:'yuru',sinif:'a-yuru',sure:5600,ara:[14,24]},
       {ad:'kokla',sinif:'a-kokla',sure:2600,ara:[9,16]},
       {ad:'salla',sinif:'a-salla',sure:1200,dokun:true}],kart:null},
    {id:'kanguru',x:2192,y:1098,px:44,cizim:kanguruCizim,
     animler:[
       {ad:'kirp',sinif:'a-kirp',sure:230,ara:[4,9],cift:.3},
       {ad:'zipla',sinif:'a-zipla',sure:1000,ara:[8,15],cift:.5},
       {ad:'kulak',sinif:'a-kulak',sure:800,ara:[5,10]},
       {ad:'buyuk',sinif:'a-buyuk',sure:1500,dokun:true}],kart:null},
    {id:'panda',x:1955,y:678,px:44,cizim:pandaCizim,
     animler:[
       {ad:'kirp',sinif:'a-kirp',sure:230,ara:[4,9],cift:.3},
       {ad:'cigne',sinif:'a-cigne',sure:2700,ara:[7,13]},
       {ad:'sal',sinif:'a-sal',sure:1300,dokun:true}],kart:null},
    {id:'ren',x:2120,y:300,px:46,cizim:renCizim,
     animler:[
       {ad:'otla',sinif:'a-otla',sure:4600,ara:[10,18]},
       {ad:'kulak',sinif:'a-kulak',sure:700,ara:[4,8],cift:.3},
       {ad:'bak',sinif:'a-bak',sure:2400,dokun:true}],kart:null},
    {id:'balina',x:2500,y:620,px:56,cizim:balinaCizim,
     animler:[
       {ad:'fiskiye',sinif:'a-fiskiye',sure:2200,ara:[6,12]},
       {ad:'kuyruk',sinif:'a-kuyruk',sure:2600,ara:[12,20]},
       {ad:'buyuk',sinif:'a-buyuk',sure:2800,dokun:true}],kart:null},
    {id:'yelken',x:1110,y:1100,px:56,cizim:yelkenCizim,
     animler:[
       {ad:'dalga',sinif:'a-dalga',dongu:true},
       {ad:'sisme',sinif:'a-sisme',sure:2800,ara:[6,11]},
       {ad:'bayrak',sinif:'a-bayrak',sure:1600,dokun:true}],kart:null},
    {id:'deve',x:1350,y:735,px:46,cizim:deveCizim,
     animler:[
       {ad:'kirp',sinif:'a-kirp',sure:230,ara:[4,9],cift:.3},
       {ad:'gevis',sinif:'a-gevis',sure:3300,ara:[7,13]},
       {ad:'cevir',sinif:'a-cevir',sure:2800,ara:[12,20]},
       {ad:'sal',sinif:'a-sal',sure:1500,dokun:true}],kart:null}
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
      h+='<g class="cn cn-'+c.id+'" data-cn="'+c.id+'" style="transform:translate('+c.x+'px,'+c.y+'px) scale(calc('+(c.px/100)+'/var(--ks,.3))) translate(-50px,-95px)"><g class="cn-i">'+c.cizim()+'</g></g>';
    });
    kat.innerHTML=h;ic.appendChild(kat);
    if(io){try{io.disconnect();}catch(e){}}
    io=window.IntersectionObserver?new IntersectionObserver(function(es){es.forEach(function(e){
      for(var i=0;i<K.length;i++)if(K[i].el===e.target)K[i].gor=e.isIntersecting;});guncelle();},{threshold:0.2}):null;
    CANLILAR.forEach(function(c){
      var el=kat.querySelector('[data-cn="'+c.id+'"]'),d={c:c,el:el,gor:!io,acik:false,z:false,mesgul:false,tm:[]};K.push(d);if(io)io.observe(el);
    });
    guncelle();
  }

  function temizle(d){d.tm.forEach(clearTimeout);d.tm=[];d.mesgul=false;d.c.animler.forEach(function(a){d.el.classList.remove(a.sinif);});}
  function durdur(){K.forEach(temizle);calisiyor=false;}

  function planla(d,a,bekle){
    if(a.dokun||a.dongu)return;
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
  // zoom eşiği: harita ölçeği (--ks) açılış ölçeğinin 1,8 katını (en az en uzak ölçeğin 3,5 katını) geçince canlılar belirir
  function ksOku(){var ic=$('iz-ic');if(!ic)return 0;var v=parseFloat(ic.style.getPropertyValue('--ks'));return isNaN(v)?0:v;}
  function esik(){
    var k=$('iz-harita');if(!k)return 1e9;var w=k.clientWidth||360,h=k.clientHeight||300,mn=Math.max(w/W,h/H),acilis=Math.max(mn,w/900);
    return Math.max(1.8*acilis,3.5*mn);
  }
  function zoomAcik(d){var ks=ksOku(),e=esik();return d.z?ks>=e*.94:ks>=e;}
  function gorduMu(id){try{return (JSON.parse(localStorage.getItem('mf-canli-gordu')||'[]')).indexOf(id)>=0;}catch(e){return false;}}
  function gorduYaz(id){try{var l=JSON.parse(localStorage.getItem('mf-canli-gordu')||'[]');if(l.indexOf(id)<0){l.push(id);localStorage.setItem('mf-canli-gordu',JSON.stringify(l));}}catch(e){}}
  // ilk kez görününce pop-in biter bitmez küçük bir tepki oynar (bir kez; hafif modda/azaltılmış harekette yok)
  function ilkGorus(d){
    if(gorduMu(d.c.id))return;gorduYaz(d.c.id);
    if(hareketsiz())return;
    setTimeout(function(){if(d.acik&&!hareketsiz())selam(d);},650);
  }
  function guncelle(){
    var uygun=document.visibilityState!=='hidden'&&sekmeAcik()&&!hareketsiz()&&K.length>0;
    // her canlı kendi görünürlüğüne göre: görünmeyen canlının zamanlayıcıları durur
    var herhangi=false;
    K.forEach(function(d){
      d.z=zoomAcik(d);var ac=d.z&&d.gor,ok=uygun&&ac;   // ekranda görünen ve zoom eşiğini geçen canlı belirir (ekrana yeni girince de pop-in)
      if(ac!==d.acik){d.acik=ac;d.el.classList.toggle('gor',ac);if(ac)ilkGorus(d);}
      if(ok){herhangi=true;if(!d._calisiyor){d._calisiyor=true;calisiyor=true;d.c.animler.forEach(function(a){if(a.dongu)d.el.classList.add(a.sinif);else planla(d,a);});}}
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
      if(!d.acik||!b.width)continue;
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

  window.MF_CANLI={yut:yut,liste:CANLILAR,kur:kur,esik:esik,durum:function(){return K.map(function(d){return {id:d.c.id,gor:d.gor,acik:d.acik,calisiyor:!!d._calisiyor,sinif:d.el.getAttribute('class')};});}};

  window.addEventListener('mf-iz-hazir',kur);
  document.addEventListener('visibilitychange',guncelle);
  try{new MutationObserver(guncelle).observe(document.body,{attributes:true,attributeFilter:['class']});}catch(e){}
  try{new MutationObserver(guncelle).observe(document.documentElement,{attributes:true,attributeFilter:['class']});}catch(e){}
  try{var mq=matchMedia('(prefers-reduced-motion: reduce)');(mq.addEventListener||mq.addListener).call(mq,'change',guncelle);}catch(e){}
  var sonKs=-1,gT=0;
  function ksIzle(){var v=ksOku();if(v===sonKs)return;sonKs=v;if(!gT)gT=requestAnimationFrame(function(){gT=0;guncelle();});}
  function icIzle(){var ic=$('iz-ic');if(ic&&ic.__cnIz!==1){ic.__cnIz=1;try{new MutationObserver(ksIzle).observe(ic,{attributes:true,attributeFilter:['style']});}catch(e){}}}
  window.addEventListener('mf-iz-hazir',icIzle);
  kur();icIzle();
})();

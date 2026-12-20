// Adım 0 senaryosu: node izinde-arac/senaryo.js ESKI_VERI YENI_VERI [son gün]
// 1) başlangıçtan önceki günlerin setleri yeni veriyle AYNI mı  2) sonrasında her tekrar bilerek konmuş mu  3) set kuralları
var fs=require('fs'),path=require('path');global.window={};require('../js/izinde-secim.js');var S=window.IZINDE_SECIM;
var E=process.argv[2],Y=process.argv[3],SON=process.argv[4]||'2027-02-07',N=5,ok=(d,f)=>JSON.parse(fs.readFileSync(path.join(d,f))),no=s=>Date.parse(s)/864e5,iso=n=>new Date(n*864e5).toISOString().slice(0,10);
var me=ok(E,'mufredat.json'),my=ok(Y,'mufredat.json'),bas=my.secim.baslangic,sm=my.secim.somestr,kotu=0;
for(var s of Object.keys(my.siniflar)){
  var qe=ok(E,'sorular-'+s+'.json').sorular,qy=ok(Y,'sorular-'+s+'.json').sorular,B={},eskiGun=0,fark=0,gor=new Set();qy.forEach(q=>B[q.id]=q);
  for(var t=no('2026-11-23');t<no(bas);t++){var a=S.gununSeti(qe,me,s,iso(t),N).map(q=>q.id).join();var b=S.gununSeti(qy,my,s,iso(t),N).map(q=>q.id);eskiGun++;if(a!==b.join())fark++;}
  for(var t=no('2026-11-23');t<no(bas);t++)S.gununSeti(qy,my,s,iso(t),N).forEach(q=>gor.add(q.id));
  var r={kacak:0,erken:0,kapali:0,ayniKonu:0,yeni:0,tekrar:0,boy:0,yakin:0,sEsit:0,zor:{1:0,2:0,3:0},karma:0},sonGor={};gor.forEach(i=>sonGor[i]=-1e9);
  for(var t=no('2026-11-23');t<no(bas);t++)S.gununSeti(qy,my,s,iso(t),N).forEach(q=>sonGor[q.id]=t);
  var yeniDizi=[];
  for(var t=no(bas);t<=no(SON);t++){var d=iso(t),st=S.gununSeti(qy,my,s,d,N),bil=S.bilincliTekrar(d),kon=new Set(st.map(q=>q.konu)),som=d>=sm[0]&&d<=sm[1],yeniG=0;
    if(st.length!==N)r.boy++;if(som&&kon.size<N)r.ayniKonu++;
    st.forEach(q=>{var eskiMi=sonGor[q.id]!==undefined;if(eskiMi){r.tekrar++;if(!bil[q.id])r.kacak++;if(t-sonGor[q.id]<15)r.yakin++;}else{r.yeni++;yeniG++;}
      if(q.ilk&&q.ilk>d)r.erken++;if(q.bitis&&q.bitis<=d)r.kapali++;r.zor[q.zorluk]++;});
    if(!som&&yeniG!==4)r.sEsit++;yeniDizi.push(yeniG);st.forEach(q=>sonGor[q.id]=t);}
  var kal=qy.filter(q=>q.ilk&&sonGor[q.id]===undefined).length;
  var hata=fark+r.kacak+r.erken+r.kapali+r.boy+r.yakin;kotu+=hata;
  console.log((hata?'HATA ':'tamam ')+s.padEnd(5),'geçmiş gün',eskiGun,'değişen',fark,'| yeni',r.yeni,'bilinçli tekrar',r.tekrar,'kaçak',r.kacak,'| erken',r.erken,'kapalı',r.kapali,'15 günden yakın',r.yakin,'| 4 yeni olmayan gün',r.sEsit,'sömestrde aynı konu',r.ayniKonu,'| çıkmayan yeni',kal,'zor',Object.values(r.zor).join('/'));
  if(process.env.AYRINTI)console.log('   ',yeniDizi.join(''));
}
process.exit(kotu?1:0);

// node taze.js SORULAR.json YENI_MUFREDAT.json : 11. sınıf seçici denemesi (yeni takvimle); çalışma klasörü depo kökü
var fs=require('fs');global.window={};require(process.cwd()+'/js/izinde-secim.js');var S=window.IZINDE_SECIM,m0=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json')),m=JSON.parse(fs.readFileSync(process.argv[3]));
var P=JSON.parse(fs.readFileSync(process.argv[2])),ids=new Set(P.map(x=>x.soru.id)),e=JSON.parse(fs.readFileSync('veri/izinde/sorular-11.json')).sorular.filter(x=>!ids.has(x.id)),q=e.concat(P.map(x=>Object.assign({},x.soru,{ilk:x.ilk})));
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,g={},h={},deg=0,erken=0;
for(var t=no('2026-11-23');t<=no('2027-05-16');t++){var d=iso(t),y=0,z=S.gununSeti(q,m,'11',d,5);if(d<'2027-04-08'&&z.map(x=>x.id).join()!=S.gununSeti(e,m0,'11',d,5).map(x=>x.id).join())deg++;z.forEach(x=>{if(x.ilk&&x.ilk>d)erken++;if(!g[x.id])y++;g[x.id]=1});if(d>='2027-03-29'){var k=iso(t-((t+3)%7));(h[k]=h[k]||[]).push(y)}}
console.log('değişen eski gün',deg,'erken',erken);Object.entries(h).forEach(x=>console.log(x[0],x[1].join(' ')));

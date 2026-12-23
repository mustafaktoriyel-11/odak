var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var P=JSON.parse(fs.readFileSync(process.argv[2])),yid={};P.forEach(x=>yid[x.soru.id]=1);
var e=JSON.parse(fs.readFileSync('veri/izinde/sorular-9.json')).sorular.filter(q=>!yid[q.id]),q=e.concat(P.map(x=>Object.assign({},x.soru,{ilk:x.ilk})));
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,g={},h={},deg=0,erken=0;
for(var t=no('2026-11-23');t<=no('2027-06-25');t++){var d=iso(t),y=0,z=S.gununSeti(q,m,'9',d,5);if(d<'2027-06-04'&&z.map(x=>x.id).join()!=S.gununSeti(e,m,'9',d,5).map(x=>x.id).join())deg++;z.forEach(x=>{if(x.ilk&&x.ilk>d)erken++;if(!g[x.id])y++;g[x.id]=1});if(d>='2027-05-31'){var k=iso(t-((t+3)%7));(h[k]=h[k]||[]).push(y)}}
console.log('değişen eski gün',deg,'erken',erken,'kullanılmayan',P.filter(x=>!g[x.soru.id]).length);Object.entries(h).forEach(x=>console.log(x[0],x[1].join(' ')));
var c={};P.forEach(x=>c[x.ilk]=(c[x.ilk]||0)+1);console.log(c);

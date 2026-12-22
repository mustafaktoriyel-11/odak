// 10. sınıf seçici denemesi: node taze.js SORULAR.json (veri/ + yeni parti)
var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var y=JSON.parse(fs.readFileSync(process.argv[2])),k=new Set(y.map(x=>x.soru.id)),e=JSON.parse(fs.readFileSync('veri/izinde/sorular-10.json')).sorular.filter(q=>!k.has(q.id)),q=e.concat(y.map(x=>Object.assign({},x.soru,{ilk:x.ilk})));
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,g={},h={},deg=0,erken=0;
for(var t=no('2026-11-23');t<=no('2027-05-16');t++){var d=iso(t),n=0,z=S.gununSeti(q,m,'10',d,5);if(d<'2027-04-09'&&z.map(x=>x.id).join()!=S.gununSeti(e,m,'10',d,5).map(x=>x.id).join())deg++;z.forEach(x=>{if(x.ilk&&x.ilk>d)erken++;if(!g[x.id])n++;g[x.id]=1});if(d>='2027-04-05'){var w=iso(t-((t+3)%7));(h[w]=h[w]||[]).push(n)}}
console.log('değişen eski gün',deg,'erken',erken);Object.entries(h).forEach(x=>console.log(x[0],x[1].join(' ')));

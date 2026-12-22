var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var q=JSON.parse(fs.readFileSync('veri/izinde/sorular-10.json')).sorular;
if(process.argv[2])q=q.concat(JSON.parse(fs.readFileSync(process.argv[2])).map(x=>Object.assign({},x.soru,{ilk:x.ilk})));
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,g={},h={};
for(var t=no('2026-11-23');t<=no('2027-04-25');t++){var y=0;S.gununSeti(q,m,'10',iso(t),5).forEach(x=>{if(!g[x.id])y++;g[x.id]=1});var k=iso(t-((t+3)%7));h[k]=(h[k]||0)+y}
console.log(h);var c={};q.forEach(x=>{if(!g[x.id])c[x.konu]=(c[x.konu]||0)+1});console.log('kalan',c)

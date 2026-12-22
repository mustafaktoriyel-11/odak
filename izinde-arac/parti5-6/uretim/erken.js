// 24 Mayıs 2027'den önce değişen gün, erken soru, 4 yeniden az gün: node erken.js SORULAR.json [ONCEKI.json ...]  (öncekiler: yayında olmayan partiler)
var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var oku=f=>JSON.parse(fs.readFileSync(f)).map(x=>Object.assign({},x.soru,{ilk:x.ilk}));
var q=JSON.parse(fs.readFileSync('veri/izinde/sorular-5.json')).sorular;process.argv.slice(3).forEach(f=>{q=q.concat(oku(f))});var h=q.concat(oku(process.argv[2])),yeniId={};oku(process.argv[2]).forEach(x=>yeniId[x.id]=1);
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,d=0,e=0,g={},az=[],top=0,L=no('2027-05-24');
for(var t=no('2026-11-23');t<=no('2027-06-25');t++){var a=S.gununSeti(q,m,'5',iso(t),5).map(x=>x.id).join(),b=S.gununSeti(h,m,'5',iso(t),5),n=0;if(t<L&&a!=b.map(x=>x.id).join())d++;b.forEach(x=>{if(x.ilk&&x.ilk>iso(t))e++;if(!g[x.id]){n++;if(yeniId[x.id])top++}g[x.id]=1});if(t>=no('2027-04-26')&&n<4)az.push(iso(t)+':'+n)}
console.log('24 Mayıs öncesi değişen gün',d,'erken soru',e,'kullanılan yeni',top,'4 yeniden az olan günler',az.join(' '))

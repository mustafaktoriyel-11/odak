// 26 Nisan 2027'den önceki günler değişiyor mu, erken soru var mı: node erken.js SORULAR.json
var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var q=JSON.parse(fs.readFileSync('veri/izinde/sorular-5.json')).sorular,y=JSON.parse(fs.readFileSync(process.argv[2])).map(x=>Object.assign({},x.soru,{ilk:x.ilk})),h=q.concat(y);
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,d=0,e=0,g={},az=[];
for(var t=no('2026-11-23');t<=no('2027-05-30');t++){var a=S.gununSeti(q,m,'5',iso(t),5).map(x=>x.id).join(),b=S.gununSeti(h,m,'5',iso(t),5),n=0;if(t<no('2027-04-26')&&a!=b.map(x=>x.id).join())d++;b.forEach(x=>{if(x.ilk&&x.ilk>iso(t))e++;if(!g[x.id])n++;g[x.id]=1});if(t>=no('2027-04-26')&&n<4)az.push(iso(t)+':'+n)}
console.log('26 Nisan öncesi değişen gün',d,'erken soru',e,'4 yeniden az olan günler',az.join(' '))

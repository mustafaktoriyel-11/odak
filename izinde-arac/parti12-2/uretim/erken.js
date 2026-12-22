var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var e=JSON.parse(fs.readFileSync('veri/izinde/sorular-12.json')).sorular,y=e.concat(JSON.parse(fs.readFileSync('/home/claude/parti12/sorular.json')).map(x=>Object.assign({},x.soru,{ilk:x.ilk})));
var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,d=0,er=0,g={},az=[];
for(var t=no('2026-11-23');t<=no('2027-03-20');t++){var a=S.gununSeti(y,m,'12',iso(t),5),b=S.gununSeti(e,m,'12',iso(t),5);if(t<no('2027-02-08')&&a.map(x=>x.id).join()!=b.map(x=>x.id).join())d++;a.forEach(x=>{if(x.ilk&&x.ilk>iso(t))er++});var n=a.filter(x=>!g[x.id]).length;a.forEach(x=>g[x.id]=1);if(t>=no('2027-02-08')&&n<4)az.push(iso(t)+':'+n)}
console.log('8 Şubat öncesi değişen gün',d,'erken soru',er,'4ten az yeni',az.join(' '));

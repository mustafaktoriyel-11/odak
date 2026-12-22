// 12. sınıf seçici denemesi: erken.js ESKI_SON_GUN(bu günden önce set değişmemeli) SON_GUN
var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var e=JSON.parse(fs.readFileSync('veri/izinde/sorular-12.json')).sorular,v={};e.forEach(q=>v[q.id]=1);
var y=e.concat(JSON.parse(fs.readFileSync('/home/claude/parti12/sorular.json')).map(x=>Object.assign({},x.soru,{ilk:x.ilk})).filter(q=>!v[q.id]));
var B=process.argv[2],E=process.argv[3],iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,d=0,er=0,g={},az=[],ge={};
for(var t=no('2026-11-23');t<=no(E);t++){var i=iso(t),a=S.gununSeti(y,m,'12',i,5),b=S.gununSeti(e,m,'12',i,5);if(i<B&&a.map(x=>x.id).join()!=b.map(x=>x.id).join())d++;a.forEach(x=>{if(x.ilk&&x.ilk>i)er++});var n=a.filter(x=>!g[x.id]).length;a.forEach(x=>g[x.id]=1);b=b.filter(x=>!ge[x.id]&&(ge[x.id]=1)).length;if(i>=B&&n<4)az.push(i+':'+n)}
console.log(B,'öncesi değişen gün',d,'erken soru',er,'4ten az yeni',az.join(' ')||'yok');

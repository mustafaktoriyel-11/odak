var fs=require('fs');global.window={};process.chdir('/home/claude/odak');require('/home/claude/odak/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var e=JSON.parse(fs.readFileSync('veri/izinde/sorular-6.json')).sorular,P=JSON.parse(fs.readFileSync(process.argv[2])),y=e.concat(P.map(x=>Object.assign({},x.soru,{ilk:x.ilk})));
var ilk={};y.forEach(q=>ilk[q.id]=q.ilk||'');var iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5,g={},ge={},d=0,er=0,H={},az=[];
for(var t=no('2026-11-23');t<=no('2027-06-25');t++){var D=iso(t),a=S.gununSeti(e,m,'6',D,5).map(q=>q.id),b=S.gununSeti(y,m,'6',D,5).map(q=>q.id);
 if(D<'2027-06-06'&&a.join()!=b.join())d++;b.forEach(i=>{if(ilk[i]>D)er++});var n=b.filter(i=>!g[i]).length,o=a.filter(i=>!ge[i]).length;b.forEach(i=>g[i]=1);a.forEach(i=>ge[i]=1);if(D>='2027-02-08'){H[D]=n;if(n<4)az.push(D+':'+n+'(eski '+o+')')}}
console.log('6 Haziran öncesi değişen gün',d,'erken soru',er);console.log('4ten az',az.join(' '));
console.log('kullanılmayan yeni',P.filter(x=>!g[x.soru.id]).length);var c={};P.forEach(x=>c[x.ilk+' '+x.soru.konu]=(c[x.ilk+' '+x.soru.konu]||0)+1);console.log(c)

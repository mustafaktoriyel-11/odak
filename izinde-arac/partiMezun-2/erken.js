// Mezun seçici denemesi: node erken.js DEPO ESKI.json YENI.json
var fs=require('fs'),R=process.argv[2];global.window={};require(R+'/js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync(R+'/veri/izinde/mufredat.json')),oku=f=>JSON.parse(fs.readFileSync(f)).sorular;
var e=oku(process.argv[3]),y=oku(process.argv[4]),d=0,er=0,az=[],g={},tam=0,k=0,Q={},kul={};y.forEach(q=>Q[q.id]=q);
for(var t=Date.parse('2026-11-23');t<=Date.parse('2027-06-25');t+=864e5){var i=new Date(t).toISOString().slice(0,10),a=S.gununSeti(y,m,'Mezun',i,5),b=S.gununSeti(e,m,'Mezun',i,5);
if(i<'2027-02-08'&&a.map(x=>x.id).join()!=b.map(x=>x.id).join())d++;a.forEach(x=>{if(x.ilk&&x.ilk>i)er++});var n=a.filter(x=>!g[x.id]);a.forEach(x=>g[x.id]=1);
if(i>='2027-02-08'){if(n.length<4)az.push(i+':'+n.length);if(n.filter(x=>x.gun==i).length==4)tam++;if(new Set(a.map(x=>x.konu)).size==a.length)k++}}
console.log('8 Şubat öncesi değişen gün',d,'erken soru',er,'4ten az yeni',az.length,az.slice(0,5).join(' '),'| o güne ayrılan 4 soru çıkan gün',tam,'| 5 sorusu 5 ayrı konudan gün',k,'| kullanılmayan yeni',y.filter(q=>q.ilk>='2027-02-08'&&!g[q.id]).length)

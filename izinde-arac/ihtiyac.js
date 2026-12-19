// Günlük soru ihtiyacı: havuzdaki sorular yıl sonuna (25 Haziran 2027) kadar yetiyor mu, ilk tekrar ne zaman?
// node izinde-arac/ihtiyac.js [günlük soru=5] [YYYY-AA-GG=bugün]
var fs=require('fs');global.window={};process.chdir(require('path').join(__dirname,'..'));require('../js/izinde-secim.js');var S=window.IZINDE_SECIM,m=JSON.parse(fs.readFileSync('veri/izinde/mufredat.json'));
var N=+process.argv[2]||5,BUGUN=process.argv[3]||new Date().toISOString().slice(0,10),iso=n=>new Date(n*864e5).toISOString().slice(0,10),no=s=>Date.parse(s)/864e5;
for(var s of ['5','6','7','8','9','10','11','12','Mezun']){var q=JSON.parse(fs.readFileSync('veri/izinde/sorular-'+s+'.json')).sorular,g={},ilk=null,t0=no(BUGUN),t1=no('2027-06-25'),yeni=0,gun=0,kul=new Set();
for(var t=no('2026-11-23');t<=t1;t++){var st=S.gununSeti(q,m,s,iso(t),N);var r=0;st.forEach(x=>{if(g[x.id])r++;g[x.id]=1});if(t>=t0){gun++;yeni+=st.length-r;if(r&&!ilk)ilk=iso(t)}}
console.log(s,'soru',q.length,'ilk tekrar',ilk,'kalan gun',gun,'gereken',gun*N,'mevcuttan taze',yeni,'eksik',gun*N-yeni)}

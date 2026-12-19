const fs=require('fs'),S=process.argv[2],P=process.argv[5]||`/home/claude/parti${S}/`,SEC=process.argv[3].split(',');
const K=require('/home/claude/odak/lib/katex/katex.min.js');
const Q=(process.argv[4]||P).split(',').flatMap(d=>JSON.parse(fs.readFileSync(d+'/sorular.json','utf8'))).filter(x=>SEC.includes(x.soru.id));
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const m=t=>t.split('$').map((p,i)=>i%2?K.renderToString(p,{throwOnError:true,output:'html'}):esc(p)).join('');
const MU=JSON.parse(fs.readFileSync('/home/claude/odak/veri/izinde/mufredat.json','utf8')).siniflar;const KL=Object.keys(MU).filter(k=>/^\d+$/.test(k)).flatMap(k=>MU[k].uniteler).flatMap(u=>u.konular);const KONU={};for(const k of KL)if(Q.some(x=>x.soru.konu===k.id))KONU[k.id]=k.ad;
const Z={1:'Kolay',2:'Orta',3:'Zor'};
const gun=s=>{const a=['','Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],p=s.split('-');return +p[2]+' '+a[+p[1]]};
let no=0,html='';
for(const k in KONU){
  const L=Q.filter(x=>x.soru.konu===k);
  html+=`<section id="k${k.replace(/\./g,'-')}"><h2>${KONU[k]} <small>${L.length} soru</small></h2>`;
  for(const x of L){const q=x.soru;no++;
    html+=`<article data-id="${q.id}"><p class="ust"><b>${no}</b><span>${Z[q.zorluk]}</span><span>${q.id}</span></p>
<p class="kok">${m(q.s)}</p>${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}
<ol>${q.o.map((o,i)=>`<li class="${i===q.c?'d':''}"><i>${'ABCDE'[i]}</i><div>${m(o)}${i===q.c?'':`<em>${m(x.hata[i])}</em>`}</div></li>`).join('')}</ol>
<p class="coz"><b>Çözüm.</b> ${m(q.a)}</p>
<div class="not"><div class="sec" role="group" aria-label="Soru ${no} için karar">${['Olur','Düzelt','At'].map(t=>`<button type="button" data-v="${t}" aria-pressed="false">${t}</button>`).join('')}</div>
<textarea id="n${q.id}" rows="1" placeholder="Notun (isteğe bağlı)" aria-label="Soru ${no} notu"></textarea></div></article>`;}
  html+='</section>';
}
const t=fs.readFileSync('/home/claude/ort/sablon.html','utf8').replace(/SINIF_NO/g,S).replace(/SINIFX/g,process.argv[6]||S).replace('<!--SORULAR-->',()=>html);
fs.writeFileSync(P+'sayfa/index.html',t);console.log(no,'soru',t.length);

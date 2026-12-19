const fs=require('fs'),P='/home/claude/parti8/';
const K=require('/home/claude/odak/lib/katex/katex.min.js');
const Q=JSON.parse(fs.readFileSync(P+'sorular.json','utf8'));
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const m=t=>t.split('$').map((p,i)=>i%2?K.renderToString(p,{throwOnError:true,output:'html'}):esc(p)).join('');
const KONU={'8.1.1':'Çarpanlar ve katlar','8.2.1':'Üslü ifadeler','8.3.1':'Kareköklü ifadeler','8.4.1':'Veri analizi','8.5.1':'Olasılık','8.6.1':'Cebirsel ifadeler'};
const Z={1:'Kolay',2:'Orta',3:'Zor'};
const gun=s=>{const a=['','Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],p=s.split('-');return +p[2]+' '+a[+p[1]]};
let no=0,html='';
for(const k in KONU){
  const L=Q.filter(x=>x.soru.konu===k);
  html+=`<section id="k${k.replace(/\./g,'-')}"><h2>${KONU[k]} <small>${L.length} soru</small></h2>`;
  for(const x of L){const q=x.soru;no++;
    html+=`<article data-id="${q.id}"><p class="ust"><b>${no}</b><span>${Z[q.zorluk]}</span><span>Kazanım ${x.kazanim}, işlendiği hafta ${gun(x.hafta)}${x.hafta>'2026-12-14'?`, ${gun(x.ilk)} gününden sonra sorulur`:''}</span></p>
<p class="kok">${m(q.s)}</p>${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}
<ol>${q.o.map((o,i)=>`<li class="${i===q.c?'d':''}"><i>${'ABCD'[i]}</i><div>${m(o)}${i===q.c?'':`<em>${m(x.hata[i])}</em>`}</div></li>`).join('')}</ol>
<p class="coz"><b>Çözüm.</b> ${m(q.a)}</p>
<div class="not"><div class="sec" role="group" aria-label="Soru ${no} için karar">${['Olur','Düzelt','At'].map(t=>`<button type="button" data-v="${t}" aria-pressed="false">${t}</button>`).join('')}</div>
<textarea id="n${q.id}" rows="1" placeholder="Notun (isteğe bağlı)" aria-label="Soru ${no} notu"></textarea></div></article>`;}
  html+='</section>';
}
const t=fs.readFileSync(P+'arac/sablon.html','utf8').replace('<!--NAV-->',Object.keys(KONU).map(k=>`<a href="#k${k.replace(/\./g,'-')}">${KONU[k]}</a>`).join('')).replace('<!--SORULAR-->',()=>html);
fs.writeFileSync(P+'sayfa/index.html',t);console.log(no,'soru',t.length);

# A.json + B.json -> sorular.json (id, karışık şık, sekil, ilk) ve kör çözüm dosyaları
import json,sys,random,datetime,html,subprocess,os
sys.path.insert(0,'/home/claude/parti8/arac'); import grafik
P='/home/claude/parti8/'
H={x['kod']:max(w['pazartesi'] for w in x['haftalar']) for x in json.load(open('/home/claude/odak/izinde-arac/haftalar-ortaokul.json'))['siniflar']['8']}
Q=sum((json.load(open(P+f'yazim/{d}.json')) for d in 'ABC'),[])
sira=['8.1.1','8.2.1','8.3.1','8.4.1','8.5.1','8.6.1']; assert [sira.index(q['konu']) for q in Q]==sorted(sira.index(q['konu']) for q in Q)
rng=random.Random(84); yer=[i%4 for i in range(len(Q))]; rng.shuffle(yer)
for i,q in enumerate(Q):
    if 'sabit' in q:
        y=q['sabit'].index(q['o'][0]); j=next(j for j in range(len(Q)) if yer[j]==y and j!=i) if yer[i]!=y else i
        yer[i],yer[j]=yer[j],yer[i]
out=[]
for i,(q,y) in enumerate(zip(Q,yer)):
    o=[(t,h) for t,h in zip(q['o'],['DOĞRU']+q['hata'])]
    d=o[0]; r=o[1:]; rng.shuffle(r); r.insert(y,d)
    if 'sabit' in q: r.sort(key=lambda t:q['sabit'].index(t[0]))
    ilk=(datetime.date.fromisoformat(H[q['kazanim']])+datetime.timedelta(14)).isoformat()
    n=dict(id='8-%04d'%(159+i),konu=q['konu'],zorluk=q['zorluk'],s=q['s'],o=[a for a,_ in r],c=y,a=q['a'])
    if q.get('grafik'): n['sekil']=grafik.ciz(q['grafik'])
    n['kaynak']='ozgun'
    out.append(dict(soru=n,tip=q['tip'],kazanim=q['kazanim'],hafta=H[q['kazanim']],ilk=ilk,hata=[b for _,b in r]))
json.dump(out,open(P+'sorular.json','w'),ensure_ascii=False,indent=1)
for ad,sec in(('kolay',(1,)),('ortazor',(2,3))):
    L=[]
    for x in out:
        q=x['soru']
        if q['zorluk'] in sec:
            L.append(f"## {q['id']}\n{q['s']}\n"+"\n".join(f"{'ABCD'[i]}) {t}" for i,t in enumerate(q['o'])))
            if 'sekil' in q:
                k=P+f"kor/{q['id']}"
                open(k+'.svg','w').write(q['sekil'].replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1))
                subprocess.run(['rsvg-convert','-w','700','-b','white',k+'.svg','-o',k+'.png'],check=True); os.remove(k+'.svg')
                L[-1]+=f"\nŞekil: {k}.png"
    open(P+f'kor/{ad}.md','w').write("\n\n".join(L)+"\n")
    print(ad,len(L))

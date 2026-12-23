# kullanım: hazirla.py SINIF  -> /home/claude/partiN/sorular.json, kor/*.md, cikti/ ; kör cevaplar varsa karşılaştırır
import json,sys,random,datetime,subprocess,os,glob,collections,re
sys.path.insert(0,'/home/claude/ort'); sys.path.insert(0,'/home/claude/odak/izinde-arac'); sys.dont_write_bytecode=True
import grafik, dogrula, izinde_ortak as ort
S=sys.argv[1]; P=sys.argv[2] if len(sys.argv)>2 else f'/home/claude/parti{S}/'; R='/home/claude/odak/'
W={}; KW={}  # KW: 12. sınıfta alt kazanımın son haftası (soruda `kazanim` varsa)
for f in('haftalar-ortaokul.json','haftalar-lise.json'):
    d=json.load(open(R+'izinde-arac/'+f))['siniflar'].get(S)
    for x in d or []:
        KW[x['kod']]=max(w['pazartesi'] for w in x['haftalar'])
        for k in ([x['konu']] if isinstance(x['konu'],str) else x['konu']): W[k]=max([W.get(k,'')]+[w['pazartesi'] for w in x['haftalar']])
# 6. sınıf veri: tek çıktı (6.5.1) altı hafta; iç sıra mufredat.json'daki başlangıçlardan TAHMİN
W.update({k:v for k,v in {'6.2.1':'2026-12-21','6.2.2':'2026-12-21','6.2.3':'2027-01-04','6.2.4':'2027-01-04'}.items() if S=='6'})
# 9.6.1 ve 9.7.2 iç sırası: Mustafa onayladı (23 Aralık 2026)
if S=='9': KW.update({'9.7.2-1':'2027-05-31','9.7.2-2':'2027-06-07','9.6.1-1':'2027-04-19','9.6.1-2':'2027-04-26','9.6.1-3':'2027-05-03','9.6.1-4':'2027-05-10','9.6.1-5':'2027-05-17'})
Q=sum((json.load(open(f)) for f in sorted(glob.glob(P+'yazim/[A-Z].json'))),[])
eski=json.load(open(R+f'veri/izinde/sorular-{S}.json'))['sorular']
for f in glob.glob(R+f'izinde-arac/parti{S}-*/sorular.json')+(glob.glob(R+'izinde-arac/pilot-8/sorular.json') if S=='8' else []):
    if os.path.exists(P+'BITTI'): continue
    eski+=[x['soru'] for x in json.load(open(f))]
eski=list({q['id']:q for q in eski}.values())  # yayımlanan partiler veri/ içinde de var
bas=max(int(q['id'].split('-')[1]) for q in eski)+1
ns=4 if S in'5678' else 5
rng=random.Random(int(S) if S.isdigit() else 99); yer=[i%ns for i in range(len(Q))]; rng.shuffle(yer)
for i,q in enumerate(Q):
    if 'sabit' in q:
        y=q['sabit'].index(q['o'][0]); j=i if yer[i]==y else next(j for j in range(len(Q)) if yer[j]==y and 'sabit' not in Q[j]); yer[i],yer[j]=yer[j],yer[i]
out=[]
for i,(q,y) in enumerate(zip(Q,yer)):
    o=list(zip(q['o'],['DOĞRU']+q['hata'])); d=o[0]; r=o[1:]; rng.shuffle(r); r.insert(y,d)
    if 'sabit' in q: r.sort(key=lambda t:q['sabit'].index(t[0]))
    n=dict(id='%s-%04d'%(S,bas+i),konu=q['konu'],zorluk=q['zorluk'],s=q['s'],o=[a for a,_ in r],c=y,a=q['a'])
    if q.get('grafik'): n['sekil']=grafik.ciz(q['grafik'])
    n['kaynak']='ozgun'
    h=max([KW.get(q.get('kazanim')) or W.get(q['konu'],'')]+[W[k] for k in q.get('konular',[]) if not str(q.get('kazanim')).startswith(k+'-')]) or None; ilk=(datetime.date.fromisoformat(h)+datetime.timedelta(14)).isoformat() if h else None
    if ilk and len(sys.argv)>3: ilk=max(ilk,sys.argv[3])  # 3. değer: partinin en erken günü
    out.append(dict(soru=n,**({'konular':q['konular'],'harman':True} if q.get('konular') else {}),**({'kazanim':q['kazanim']} if q.get('kazanim') else {}),tip=q['tip'],hafta=h,ilk=ilk,hata=[b for _,b in r]))
json.dump(out,open(P+'sorular.json','w'),ensure_ascii=False,indent=1)
yol=P+f'cikti/sorular-{S}.json'
json.dump({'sinif':S,'surum':1,'sorular':eski+[x['soru'] for x in out]},open(yol,'w'),ensure_ascii=False)
H,U,b=dogrula.dosya_denetle(yol,ort.mufredat_yukle()); print('dogrula',len(H),'HATA',len(U),'UYARI',H[:5],U[:5])
print(len(out),collections.Counter(x['soru']['zorluk'] for x in out),collections.Counter(x['soru']['c'] for x in out),'şekilli',sum('sekil' in x['soru'] for x in out),out[0]['soru']['id'],out[-1]['soru']['id'])
C={c['id']:c for f in glob.glob(P+'kor/*-cevap.json') for c in json.load(open(f))}
if C:
    n=0
    for x in out:
        q=x['soru']; c=C.get(q['id']); d='ABCDE'[q['c']]
        if not c or c['cevap']!=d or c['sorun']: n+=1; print(q['id'],x['tip'],'anahtar',d,q['o'][q['c']],'| kör',c)
    print(len(C),'çözüm',n,'işaretli'); sys.exit()
L=collections.defaultdict(list)
for x in out:
    q=x['soru']; t=f"## {q['id']}\n{q['s']}\n"+"\n".join(f"{'ABCDE'[i]}) {v}" for i,v in enumerate(q['o']))
    if 'sekil' in q:
        k=P+f"kor/{q['id']}"; open(k+'.svg','w').write(q['sekil'].replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1))
        subprocess.run(['rsvg-convert','-w','600','-b','white',k+'.svg','-o',k+'.png'],check=True); os.remove(k+'.svg'); t+=f"\nŞekil: {k}.png"
    L['hepsi'].append(t)
m=(len(L['hepsi'])+1)//2; L={'haiku1':L['hepsi'][:m],'haiku2':L['hepsi'][m:]}
for k,v in L.items(): open(P+f'kor/{k}.md','w').write("\n\n".join(v)+"\n"); print(k,len(v))

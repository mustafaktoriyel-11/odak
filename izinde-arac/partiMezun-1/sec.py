# Mezun 1. parti: YENİ SORU YAZILMAZ; 9-12 partilerinden sınıf başına 28 soru seçilir, Mezun konusuna eşlenir.
# python3 -I sec.py -> sorular.json (grup 1..28: her grupta 9, 10, 11 ve 12'den birer soru)
import json,os,random,collections
B=os.path.dirname(os.path.abspath(__file__)); A=os.path.dirname(B); R=os.path.dirname(A)
SEC={
'9':{'M.1.1':'0181','M.1.6':'0211 0246 0257','M.1.7':'0251 0252 0258','M.1.8':'0149 0151 0156','M.1.9':'0153 0155 0161','M.1.10':'0187 0189 0216','M.1.19':'0249','M.1.22':'0224 0230 0233','M.2.2':'0262 0263 0264 0270 0271','M.2.9':'0232','M.4.3':'0203 0205'},
'10':{'M.1.1':'0220 0221 0222','M.1.3':'0239 0245 0247','M.1.4':'0230 0232 0235','M.1.19':'0197 0202','M.2.3':'0170','M.2.4':'0166 0168 0174 0176','M.2.6':'0178 0181','M.3.1':'0251 0255 0259','M.3.4':'0264 0267 0275','M.3.5':'0156 0158 0163 0187'},
'11':{'M.2.3':'0200 0203 0213','M.2.5':'0209 0211 0239','M.3.4':'0237','M.2.7':'0162 0170 0172 0176 0177 0180 0184 0189 0190 0191 0196 0199 0201 0202 0205 0207 0214 0218 0225 0236 0242'},
'12':{'M.3.5':'0212 0214 0216 0222 0225 0238 0231 0239 0246','M.3.6':'0153 0161 0163 0164 0165 0158 0170 0171 0174 0180 0181','M.3.7':'0190 0192 0194 0188 0196 0206','M.4.3':'0254 0262'}}
L={}
for s,d in SEC.items():
    P={x['soru']['id']:x for x in json.load(open(f'{A}/parti{s}-1/sorular.json'))}
    L[s]=[dict(P[f'{s}-{n}'],_k=k) for k,v in d.items() for n in v.split()]
    assert len(L[s])==28==len({x['soru']['id'] for x in L[s]}),(s,len(L[s]))
def ceza(G):
    t=0; son={}
    for i,g in enumerate(G):
        k=[x['_k'] for x in g]; z=sorted(x['soru']['zorluk'] for x in g)
        t+=30*(4-len(set(k)))+6*abs(sum(z)-8)+(8 if len(set(z))<2 else 0)+(5 if z[0]==3 or z.count(3)>2 else 0)
        t+=0 if any(a[:3] in('M.2','M.4') for a in k) else 60  # günde en az bir geometri
        for a in set(k):
            if a!='M.2.7' and a in son: t+=max(0,5-(i-son[a]))**2
            son[a]=i
    return t
rng=random.Random(2026); S=[L[s][:] for s in SEC]
for l in S: rng.shuffle(l)
import math
c=ceza(list(zip(*S))); n=60000
for it in range(n):
    l=rng.choice(S); i,j=rng.sample(range(28),2); l[i],l[j]=l[j],l[i]; y=ceza(list(zip(*S)))
    if y<=c or rng.random()<math.exp((c-y)/(8*(1-it/n)+.01)): c=y
    else: l[i],l[j]=l[j],l[i]
bas=max(int(q['id'].split('-')[1]) for q in json.load(open(f'{R}/veri/izinde/sorular-Mezun.json'))['sorular'])+1
out=[]
for g,t in enumerate(zip(*S),1):
    for x in t:
        q=dict(x['soru']); asil=q['id']; q['id']='Mezun-%04d'%(bas+len(out)); q['konu']=x['_k']
        out.append(dict(soru=q,asil=asil,asil_konu=x['soru']['konu'],grup=g,ilk=None,hata=x['hata']))
json.dump(out,open(B+'/sorular.json','w'),ensure_ascii=False,indent=1)
C=collections.Counter
print('ceza',c,len(out),out[0]['soru']['id'],out[-1]['soru']['id'],C(x['soru']['zorluk'] for x in out),C(x['soru']['c'] for x in out),'şekilli',sum('sekil' in x['soru'] for x in out)); print(sorted(C(x['soru']['konu'] for x in out).items()))

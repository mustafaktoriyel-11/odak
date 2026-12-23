# konu kotalarına göre aday seçer -> aday.json {sınıf:{konu kodu:[...]}}; yeniden çalıştırınca CIKAR listesindekiler yerine başkası gelir
import json,glob,re,sys,os,random
R='/home/claude/odak/'; K='/home/claude/mezun2/'
KOTA={'9':{'9.1.1':14,'9.1.2':8,'9.1.3':6,'9.1.4':10,'9.2.1':6,'9.2.2':10,'9.2.3':8,'9.3.1':8,'9.4.2':8,'9.4.3':6,'9.4.4':18,'9.4.5':10,'9.5.2':10,'9.6.1':8,'9.7.2':8},
'10':{'10.1.1':8,'10.1.2':10,'10.1.3':12,'10.1.4':10,'10.3.1':6,'10.3.2':8,'10.3.3':6,'10.4.2':14,'10.4.5':8,'10.4.6':14,'10.5.1':18,'10.6.1':10,'10.6.2':8,'10.7.1':6},
'11':{'11.2.1':16,'11.2.2':8,'11.2.4':12,'11.2.5':10,'11.3.1':18,'11.3.2':10,'11.4.1':8,'11.4.2':6,'11.4.3':10,'11.4.4':14,'11.5.1':16,'11.5.2':10},
'12':{'12.1.1':3,'12.1.2':3,'12.1.3':4,'12.2.1':14,'12.3.1':12,'12.3.2':8,'12.4.1':10,'12.5.1':18,'12.5.2':16,'12.5.3':16,'12.6.1':8,'12.6.2':16,'12.7.1':10}}
YASAK=re.compile(r'referans|nitel|algoritma|akış|histogram|kutu graf|serpme|çeyrek|sözde|çizge|göreli sıkl|yönteml|veri topla|örneklem|ispat|kanıt|istatistiksel|deneysel|simülasyon|regresyon|kök-yaprak|araştırma soru',re.I)
used={x['asil'] for x in json.load(open(R+'izinde-arac/partiMezun-1/sorular.json'))}
CIKAR=set(open(K+'cikar.txt').read().split()) if os.path.exists(K+'cikar.txt') else set()
TUT=set(json.load(open(K+'tut.json'))) if os.path.exists(K+'tut.json') else set()
tok=lambda s:set(re.findall(r'[a-zçğıöşü\\]{2,}|[^\s\w$]',re.sub(r'\d+','',s.lower())))
sim=lambda a,b:len(a&b)/max(1,len(a|b))
mez=[tok(q['s']) for q in json.load(open(R+'veri/izinde/sorular-Mezun.json'))['sorular']]
S={};top=0; yeni=[]
for s,k_ in KOTA.items():
    assert sum(k_.values())==138,(s,sum(k_.values()))
    H=[x for f in sorted(glob.glob(R+f'izinde-arac/parti{s}-*/sorular.json')) for x in json.load(open(f))]
    S[s]={}
    for k,n in k_.items():
        A=[x for x in H if x['soru']['konu']==k and x['soru']['id'] not in used|CIKAR and not YASAK.search(x['soru']['s']+x['soru']['a']+' '.join(x['soru']['o'])) and all(c in k_ or c.split('.')[0]!=s for c in x.get('konular',[]))]
        random.Random(k).shuffle(A); al=[x for x in A if x['soru']['id'] in TUT]
        hed={1:round(n*.2),3:round(n*.25)}; hed[2]=n-hed[1]-hed[3]
        T=[tok(x['soru']['s']) for x in al]
        while len(al)<n:
            say=lambda z:sum(y['soru']['zorluk']==z for y in al)
            B=[x for x in A if x not in al]; assert B,(k,len(al),n)
            z=max((1,2,3),key=lambda z:(any(x['soru']['zorluk']==z for x in B),hed[z]-say(z)))
            b=min((x for x in B if x['soru']['zorluk']==z),key=lambda x:max([sim(tok(x['soru']['s']),t) for t in T+mez]))
            al.append(b); T.append(tok(b['soru']['s'])); yeni.append(b)
        S[s][k]=[x['soru']['id'] for x in al]
json.dump(S,open(K+'aday.json','w'))
ids=[i for d in S.values() for l in d.values() for i in l]; json.dump(ids,open(K+'son.json','w'))
print(len(ids),len(set(ids)))
son=None
for x in yeni:
    q=x['soru']
    if q['konu']!=son: son=q['konu']; print('##',son)
    print(q['id'],q['zorluk'],('Ş ' if 'sekil' in q else '')+q['s'])

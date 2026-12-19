# Bağımsız hesap: her tip için cevap sıfırdan hesaplanır, seçili şıkla karşılaştırılır.
import json,math,re
from fractions import Fraction as F
X={x['tip']:x for x in json.load(open('/home/claude/pilot/sorular.json'))}
G={q['tip']:q.get('grafik') for d in 'AB' for q in json.load(open(f'/home/claude/pilot/yazim/{d}.json'))}
g=math.gcd; r=math.sqrt
def seri(t): return G[t]['etiketler'],[s['degerler'] for s in G[t]['seriler']]
B={}
b=[d for d in range(1,37) if 36%d==0]; assert len(b)==9; B['C1']=f'${b[4]+b[7]}$' if 0 else str(b[4]+b[7])
B['C2']=str(next(t for t in range(1,99) if 18*t%12==0))+' tur'
B['C3']=str(sum(g(a,10)==1 and g(a,21)>1 for a in range(10,50)))
B['C4']=str(sum((t+4)%12==0 and (t+10)%18==0 for t in range(1,101)))
pw=lambda s:eval(re.sub(r'\{|\}|\$','',s).replace('^','**'))
B['U1']=[o for o in X['U1']['soru']['o'] if pw(o)==(2**3)**2]
assert F(3050702,10000)==3*100+5+F(7,100)+F(2,10**4); B['U2']=str(2+0-2-4)
v=F(2500,10**6); a=next(a for a in range(-20,20) if 25*F(10)**a==v); c=next(a for a in range(-20,20) if F(5,2)*F(10)**a==v); B['U3']=str(a+c)
B['U4']='<'.join(sorted('ABCD',key=dict(A=4.5e-7,B=.52e-6,C=2.1e-7,D=3e-8).get))
B['U5']=str(next(t for t in range(50) if F(5*2**t)==F(1280,2**t)))
B['K1']=[o for o in X['K1']['soru']['o'] if 7<r(int(re.findall(r'\d+',o)[0]))<8 and abs(r(int(re.findall(r'\d+',o)[0]))-G['K1']['noktalar'][0]['deger'])<.05]
ad=[(r(27),3*r(3)),(2*r(12),4*r(3)),(3*r(3)+4*r(3),7*r(3)),(7*r(3),r(21))]; B['K2']='Adım %d'%(1+next(i for i,(x,y) in enumerate(ad) if abs(x-y)>1e-9))
def kok(s):
    s=s.replace('$',''); s=s.replace('{,}','.'); s=re.sub(r'\\sqrt\{([\d.]+)\}',r'*r(\1)',s); s=re.sub(r'(^|[+\-=(])\*',r'\1',s); return s
def kv(s): return eval(kok(s))
uz=60/r(15)
for t,val in(('K3',2*(uz+r(15))),('K4',r(50)+r(18))): B[t]=[o for o in X[t]['soru']['o'] if abs(kv(o)-val)<1e-9]
B['K5']=[o for o in X['K5']['soru']['o'] if abs((z:=2*r(18)*kv(o))-round(z))<1e-9]
B['K6']=[o for o in X['K6']['soru']['o'] if abs(eval(kok(o).replace('=','-')))<1e-9]
e,(k,d)=seri('V1'); B['V1']=str(sum(x-y>=20 for x,y in zip(k,d)))
e,(k,d)=seri('V2'); w=[f'{e[i]} - {e[i+1]}' for i in range(5) if k[i+1]>k[i] and d[i+1]<d[i]]; assert len(w)==1; B['V2']=w[0]
e,S=seri('V3'); sb=[sum(s[i] for s in S) for i in range(4)]; assert sb.count(max(sb))==1; B['V3']=str(max(S,key=sum)[sb.index(max(sb))])
D=lambda t:{x['ad']:x['aci'] for x in G[t]['dilimler']}
d=D('V4'); B['V4']=str(F(18*d['Robotik'],d['Satranç']))
B['V5']=str(F(10*360,30))+r'^\circ'
e,(s,)=seri('V6'); B['V6']=', '.join(str(F(x*360,sum(s)))+r'^\circ' for x in s)
d=D('V8'); k=F(8,d['Roman']-d['Hikâye']); B['V8']=str(k*(d['Şiir']+d['Deneme'])); assert all((k*x).denominator==1 for x in d.values())
B['O1']=str(7+12+6)
c=G['O2']['dilimler'].count; assert c('mavi')>c('gri')==c('yesil')>c('turuncu')
B['O3']=str(min(3*n-15 for n in range(8,30)))
B['O4']=str(max(s for s in range(1,13) for y in range(1,13) if s>y>12-s-y>=1))
bad=0
for t,x in X.items():
    q=x['soru']; sec=q['o'][q['c']]
    if t not in B: print(t,'elle:',sec); continue
    v=B[t]; ok=(v==[sec]) if isinstance(v,list) else v==sec.replace('$','')
    bad+=not ok; 
    if not ok: print('UYUŞMAZ',t,v,sec)
print(len(B),'soru hesaplandı,',bad,'uyuşmazlık')

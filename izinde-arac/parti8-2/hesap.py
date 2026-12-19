# Bağımsız hesap (2. parti): her cevap sıfırdan bulunur, seçili şıkla karşılaştırılır.
import json,math,re
from fractions import Fraction as F
from itertools import product
P='/home/claude/parti8/'
X=json.load(open(P+'sorular.json')); n=[len(json.load(open(P+f'yazim/{d}.json'))) for d in 'ABC']
G=sum((json.load(open(P+f'yazim/{d}.json')) for d in 'ABC'),[])
off=dict(A=0,B=n[0],C=n[0]+n[1]); g,l,r=math.gcd,math.lcm,math.sqrt
R={}
def ser(b,i): return [s['degerler'] for s in G[off[b]+i]['grafik']['seriler']]
def dai(b,i): return {d['ad']:d['aci'] for d in G[off[b]+i]['grafik']['dilimler']}
A=lambda i,v:R.__setitem__(off['A']+i,v); B=lambda i,v:R.__setitem__(off['B']+i,v); C=lambda i,v:R.__setitem__(off['C']+i,v)
def us(m,p):
    k=0
    while m%p==0:m//=p;k+=1
    return k
A(0,1260//36+36//4); A(1,sum(us(12*18*20,p) for p in(2,3,5)))
A(2,[b-a for a in range(1,145) for b in range(a,145) if a*b==144 and a+b==30][0])
A(3,min(a+420//a for a in range(2,420,2) if 420%a==0 and 420//a%2==0))
A(4,g(8*9*5,4*81*7)); A(5,l(72,60)); A(6,(156+234)//g(156,234)+1)
t=6*60+3*l(40,75); assert t==36*60; A(7,['Ertesi gün 12.00'])
A(8,[x for x in range(1,999) if g(14,x)==1 and l(14,x)==210][0]); A(9,[2*a+2 for a in range(2,999,2) if l(a,a+2)==840][0])
V={'(-3)^{3}\\cdot(-2)^{2}':F(-3)**3*4,'(-2)^{-2}':F(-2)**-2,'-(-3)^{3}':-F(-3)**3,'(-3)^{2}\\cdot(-2)^{4}':F(9*16)}
neg=[k for k,v in V.items() if v<0]; assert len(neg)==1; A(10,['$'+neg[0]+'$'])
A(11,'<'.join(sorted('abc',key=dict(a=-4,b=F(1,4),c=-F(1,4)).get)))
A(12,[a for a in range(20) if 2**a*5==2*(2**3+2**5)][0]); A(13,[x for x in range(60) if 2**x==2*2**10+2**11+2**12][0])
dec=lambda v:format(float(v),'.10f').rstrip('0').rstrip('.').replace('.','{,}')
A(14,dec(F(900)+F(3,100)+F(7,10))); d=F(739125,100)-F(735129,100); A(15,['$'+dec(d)+'$ azalır'])
A(16,dec(F(52000,1000)+F(52000,100000)))
bad=[o for o,v in {'0{,}72\\cdot10^{-2}':F(72,10**4),'72\\cdot10^{-5}':F(72,10**5),'7{,}2\\cdot10^{-4}':F(72,10**5),'720\\cdot10^{-6}':F(720,10**6)}.items() if v!=F(72,10**5)]; A(17,['$'+bad[0]+'$'])
v=F(72,10**9); A(18,[k for k in range(-20,5) if 1<=v/F(10)**k<10][0]); assert F(8,10**5)/F(2,10**9)==4*10**4; A(19,['$4\\cdot10^{4}$'])
A(20,math.isqrt(256)); A(21,sum(k%2==0 and 8-r(k)<r(k)-7 for k in range(50,64)))
kv=lambda s:eval(re.sub(r'(^|[+\-=(])\*',r'\1',re.sub(r'\\sqrt\{?([\d.]+)\}?',r'*r(\1)',s.replace('$','').replace('{,}','.'))))
def bul(i,f): return [o for o in X[off['A']+i]['soru']['o'] if f(kv(o))]
yak=lambda a:lambda x:abs(x-a)<1e-9
A(22,bul(22,lambda x:abs(x-r(72))>1e-9)); A(23,[a for a in range(1,45) if 4*a==45-a][0]); A(24,bul(24,yak(2*r(6)/r(3)))); A(25,bul(25,yak((r(2)+r(8))*r(6))))
A(26,round((5*r(12)-r(27))/r(3),9)); A(27,bul(27,yak(2*r(72)-r(50))))
A(28,sum(math.isqrt(8*k)**2==8*k for k in(2,3,18,6,18,32))); A(29,sum(math.isqrt(12*k)**2==12*k for k in range(1,61))); A(30,[f'${round(r(2.56)*4*15)}$ TL'])
A(31,['$\\sqrt{50}$'])
s,a=ser('B',0); assert s[1]==a[1] and not s[2]>a[2] and not a[2]>a[1] and max(range(4),key=lambda i:s[i]+a[i])!=1
k,o,gy=ser('B',1); assert gy[3]>k[3] and k==sorted(k) and o==sorted(o,reverse=True) and k[1]==gy[1]
(y,)=ser('B',2); B(2,y[1]-y[4]); m,y=ser('B',3); i=[i for i in range(6) if m[i]==y[i]]; assert len(i)==1; B(3,m[i[0]]-m[i[0]-1])
gi,ci=ser('B',4); st=60; L=[]
for p,q in zip(gi,ci): st+=p-q; L.append(st)
B(4,min(L)); B(5,F(60*dai('B',5)['Dans'],360)); d=dai('B',6); B(6,F(72*(d['Basketbol']-d['Tenis']),360))
tp=30*360//120; B(7,f'{(tp-75)*360//tp}^\\circ'); (u,)=ser('B',8); B(8,[x for x in range(1,999) if 4*x==x+sum(u)][0])
d=dai('B',10); assert d['Servis']==4*d['Bisiklet']; d=dai('B',11); B(11,f"{F(d['Müzik']*36,360)*360/40}^\\circ")
B(12,26); B(14,F(1,20)); B(15,24); B(17,1); B(18,[F(p,q) for q in range(1,30) for p in range(1,q) if F(p,q)==4*(1-F(p,q))][0]); B(19,sum(0<F(x,12)<1 for x in range(-5,30)))
B(20,F(sum(math.isqrt(x)**2==x for x in range(1,26)),25)); B(21,F(17,20)); B(22,F(7+5,20)); B(23,F(sum(x//10+x%10==9 for x in range(10,100)),90))
B(24,[2*e+4 for e in range(1,99) if F(e+4,2*e+4)==F(7,12)][0]); B(25,F(10,18)-F(4,12)); B(26,[x for x in range(10) if F(10,20-x)==F(2,3)][0])
(u,)=ser('B',27); B(27,F(u[1],sum(u))); d=dai('B',28); B(28,F(d['Sosyal'],360-d['Fen'])); B(29,min(x for x in range(13) if F(x,12)>F(3,8)))
# cebir: şıklar sayısal değer koyarak sınanır; tam olarak biri özdeş olmalı
def ev(o,x,**k):
    t=o.replace('$','').replace('\\cdot','*').replace('^','**').replace('{','').replace('}','')
    t=re.sub(r'(\d)([a-zA-Z(])',r'\1*\2',t); t=re.sub(r'([a-z])([a-z(])',r'\1*\2',t); t=re.sub(r'\)\(',')*(',t); return eval(t,{'x':x,**k})
def oz(i,f,**kw):
    C(i,[o for o in X[off['C']+i]['soru']['o'] if all(abs(ev(o,x)-f(x))<1e-9 for x in(3,5,7.5,11))])
C(0,3-5+7-4); oz(2,lambda x:3*(2*x-1)-2*(x-4))
def tel(x): b=2*x+3; i=b-(x-1); return b+i+2*i+4
oz(3,tel); oz(4,lambda x:2*(3*x-2)-3*(x+4))
C(5,[o for o in X[off['C']+5]['soru']['o'] if all(ev(re.sub(r'\^\{?(\d)\}?([ab])',r'^\1*\2',o),0,a=a,b=b)==(-3*a*a*b)*(4*a*b**3) for a,b in((2,3),(5,7)))])
C(6,[a for a in range(60) if 4*2*(a*2-5)==12*4-40][0]); oz(7,lambda x:(x+4)*(2*x-3)-x*(x-2)); oz(8,lambda x:(2*x+3)*(x+4)); oz(9,lambda x:(x+6)*(x+4)-24)
oz(10,lambda x:(3*x+4)*(x+9)-3*x*(x+5)); oz(11,lambda x:(3*x-5)**2); C(12,[a+a*a for a in range(50) if 4*a==12][0]); C(13,12); C(14,128**2-72**2)
oz(15,lambda x:(x+3)**2-(x-2)**2); C(16,[a+b for a in range(1,60) for b in range(a,60) if a*a+b*b==53 and a*b==14][0])
kok=[o for o in X[off['C']+17]['soru']['o'] if abs(ev(o,1.5))<1e-9]; C(17,kok)
oz(18,lambda x:(3*x-5)+(3*x+5)); oz(19,lambda x:4*r(9*x*x-24*x+16)); C(20,[o for o in X[off['C']+20]['soru']['o'] if o=='$2x-3$' and abs(ev(o,1.5))<1e-9])
C(21,[a+b for a,b in product(range(1,13),range(-12,13)) if all(a*(x-b)**2==3*x*x-12*x+12 for x in(1,2,5))][0])
def eq(v,o):
    o=o.replace('$','')
    if isinstance(v,F) and v.denominator>1: return o==f'\\dfrac{{{v.numerator}}}{{{v.denominator}}}'
    if isinstance(v,float): v=round(v)
    return o==str(v)
kotu=0
for i,x in enumerate(X):
    q=x['soru']; s=q['o'][q['c']]
    if i not in R: print('elle',i,q['id'],x['tip'],s); continue
    v=R[i]; ok=v==[s] if isinstance(v,list) else eq(v,s)
    if not ok: kotu+=1; print('UYUŞMAZ',i,q['id'],x['tip'],v,s)
print(len(R),'hesaplandı,',kotu,'uyuşmazlık')

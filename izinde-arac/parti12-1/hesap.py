# cevapları sorulardan bağımsız hesapla, anahtarla sayısal karşılaştır
import json,re
from math import *
Q={x['soru']['id'][3:]:x['soru'] for x in json.load(open('/home/claude/parti12/sorular.json'))}
def deger(t):
    t=t.replace('$','').replace(r'\,','').replace('{,}','.').replace(r'^\circ','')
    for _ in range(4): t=re.sub(r'\\dfrac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*)\}',r'((\1)/(\2))',t); t=re.sub(r'\\dfrac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}(\d)',r'((\1)/(\2))',t); t=re.sub(r'\\dfrac(\d|\\pi)\{([^{}]*)\}',r'((\1)/(\2))',t); t=re.sub(r'\\dfrac(\d|\\pi)(\d)',r'((\1)/(\2))',t)
    t=re.sub(r'\\sqrt\{([^{}]*)\}',r'sqrt(\1)',t); t=re.sub(r'\\sqrt(\d)',r'sqrt(\1)',t); t=t.replace(r'\pi','pi').replace('^','**').replace('{','(').replace('}',')')
    t=re.sub(r'(\d|\))(?=(sqrt|pi|\())',r'\1*',t); return float(eval(t))
r=radians; S=lambda f,a,b,n=200001:[a+(b-a)*i/n for i in range(n) if f(a+(b-a)*i/n)*f(a+(b-a)*(i+1)/n)<0 or f(a+(b-a)*i/n)==0]
def dizi(n):
    a=[2,3]
    while len(a)<n:a.append(a[-1]-a[-2])
    return a[n-1]
w=[10+2*i for i in range(100)]
C={'0147':16/5,'0148':30,'0149':-2**2+3,'0150':sum(1 for a in range(4,60) if a>4 and -a>=-7),'0151':13,'0152':2.25,'0153':5**-1-3,'0154':len(S(lambda x:2**x-x*x,-3.0001,9.0003)),
'0158':log(e**2*e**(1/3))-log(1/e),'0159':6-2.5,'0160':2**4+2,'0161':hypot(5,5),'0162':len(str(4**15*5**22)),'0163':e**3-1 if 0 else None,'0164':floor(log(100,2))*floor(log(100,5)),'0165':4,'0167':125-8,'0168':log(2**3/2)/log(2*2**3),
'0169':sum(all(x*x-2*m*x+m+6>0 for x in [m+i/50 for i in range(-300,301)]) for m in range(-20,20)),'0174':10**1.5,'0175':9,'0176':4.1,'0177':[t for t in range(99) if abs(20+80*.5**(t/10)-40)<1e-9][0],'0178':-1/3,'0179':3,'0180':100,
'0182':sum(m for m in range(-5,9) if 16-4*m>0 and m>0),'0183':[t for t in range(99) if abs(500*2**(t/3)-2000*2**(t/6))<1e-6][0],'0184':[x*y for x in range(-9,9) for y in range(-9,9) if x+2*y==5 and x+y==4][0],
'0186':4,'0187':9,'0190':max(n for n in range(99) if 3*n+2*(n+1)<=190),'0191':dizi(2026),'0192':4*6*8,'0193':6+9,'0194':max(range(1,60),key=lambda n:sum(43-4*k for k in range(1,n+1))),'0195':sum(range(7,50,3)),
'0196':[n for n in range(1,99) if sum(w[:n])==22*n][0],'0197':128+2*(64+32+16+8),'0198':34,'0199':len({3*n+2 for n in range(1,61)}&{5*n-3 for n in range(1,999)}),'0200':sum(range(106,121)),'0201':20,'0202':3,'0203':15/16,'0204':[n for n in range(1,30) if 3*(2**n-1)==3069][0],'0205':log(16,2)-1+log(8,2)-1,'0206':3,
'0210':cos(r(15))**2-sin(r(15))**2,'0213':sin(r(210)),'0214':tan(atan(3)-atan(1/3)),'0215':tan(atan(1)-atan(.5)),'0216':sin(atan(3/4)+atan(12/5)),'0217':6*tan(2*atan(1/3)),'0219':sin(-atan(.75)+pi-asin(8/17)),'0220':cos(pi-2*acos(1/3)),'0221':tan(atan(4)-atan(.5)),'0222':cos(2*acos(.8)),'0223':tan(pi-2*atan(.75)),'0224':tan(atan(1)-atan(1/3)),'0225':(1.25-2)/2,'0226':3/(1-.5),'0227':cos(pi-acos(.6)-acos(5/13)),'0228':50*sin(pi-2*atan(.5)),
'0236':len(S(lambda x:3*sin(2*x)-1.5,0.0001,4*pi)),'0237':13*pi/3,'0238':3*pi,'0239':sum(S(lambda x:cos(x/2)-sqrt(3)/2,0.0001,6*pi)),'0240':8,'0241':2*10*sin(r(60))-2*10*sin(r(30)),'0242':S(lambda t:4*sin(pi*t/2)-2*sqrt(2),.0001,4)[1],'0243':120,'0244':2,'0245':sum(S(lambda x:sin(x)-cos(x),.0001,2*pi)),'0246':sum(S(lambda x:1.5+3*sin(x),.0001,2*pi)),'0247':7,'0248':max((sin(x)+sqrt(3)*cos(x),x) for x in [i*pi/6000 for i in range(12000)])[1],'0249':sum(S(lambda x:sin(x)-.4,.0001,4*pi)),
'0253':5,'0257':hypot(2,4),'0260':25,'0262':10,'0265':log(sin(r(15))*cos(r(15)),2),'0266':cos(r(45))+6*sin(r(30)),'0267':1.5*pi,'0268':sum(S(lambda x:sin(x)*cos(x)-.25,.0001,pi/2)),'0269':.8}
k=b=0
for i,v in C.items():
    if v is None: continue
    q=Q[i]
    try: d=deger(q['o'][q['c']])
    except Exception as h: print(i,'okunamadı',q['o'][q['c']],v); continue
    if abs(d-v)>2e-3*max(1,abs(v)): print('FARK',i,d,v,q['s'][:70]); b+=1
    else: k+=1
print(k,'uyuşan',b,'fark')

import math
K="#141B3F"; R=["#1E3BD6","#FF8A1F","#1FA463","#9AA3C7"]
RAD={"mavi":R[0],"turuncu":R[1],"yesil":R[2],"gri":R[3]}
def f(v): return ("%.1f"%v).rstrip("0").rstrip(".")
def T(x,y,t,a="middle",s=10,w=""):
    if isinstance(t,float): t=f(t).replace(".",",")
    t=str(t).replace("&","&amp;").replace("<","&lt;")
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{s}" text-anchor="{a}" fill="{K}"{w}>{t}</text>'
def L(x1,y1,x2,y2,c=K,w=1.5,d=""):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{c}" stroke-width="{w}"{d}/>'
def eksenli(g):
    E=g["etiketler"]; S=g["seriler"]; goster=g.get("deger_goster",True); adim=g.get("adim") or 10
    tb=g.get("taban",0); mx=max(v for s in S for v in s["degerler"] if v is not None); ust=mx if goster else math.ceil(mx/adim)*adim
    W=300; x0=30 if not goster else 14; x1=W-6; yb=150; yt=34 if len(S)>1 else 24
    yt+=12 if g.get("baslik") else 0
    Y=lambda v: yb-(yb-yt)*(v-tb)/(ust-tb)
    if tb: assert not goster and g["tur"]=="sutun" and all(v is None or v>=tb for s in S for v in s["degerler"]),"taban: deger_goster false, değerler tabandan büyük olmalı"
    o=[]
    if g.get("baslik"): o.append(T(W/2,11,g["baslik"],s=10,w=' font-weight="bold"'))
    if not goster:
        v=tb
        while v<=ust:
            if v!=tb: o.append(L(x0,Y(v),x1,Y(v),"#9AA3C7",0.6,' stroke-dasharray="3 3"'))
            o.append(T(x0-4,Y(v)+3,v,"end",9)); v+=adim
    bw=(x1-x0)/len(E)
    if g["tur"]=="sutun":
        w=min(26,bw*0.8/len(S))
        for i in range(len(E)):
            for j,s in enumerate(S):
                x=x0+bw*(i+.5)-w*len(S)/2+j*w; v=s["degerler"][i]
                if v is None: o.append(T(x+w/2,yb-6,"?",s=14,w=' font-weight="bold"')); continue
                o.append(f'<rect x="{f(x)}" y="{f(Y(v))}" width="{f(w)}" height="{f(yb-Y(v))}" fill="{R[j]}" stroke="{K}" stroke-width="0.8"/>')
                if goster: o.append(T(x+w/2,Y(v)-3,v,s=9))
    else:
        for j,s in enumerate(S):
            P=[(x0+bw*(i+.5),Y(v)) for i,v in enumerate(s["degerler"])]
            d=' stroke-dasharray="6 3"' if j==1 else ''
            o.append(f'<polyline points="{" ".join(f(a)+","+f(b) for a,b in P)}" fill="none" stroke="{R[j]}" stroke-width="2"{d}/>')
            for i,(a,b) in enumerate(P):
                o.append(f'<circle cx="{f(a)}" cy="{f(b)}" r="2.6" fill="{R[j]}" stroke="{K}" stroke-width="0.8"/>')
                if goster:
                    digerleri=[q["degerler"][i] for q in S if q is not s]
                    alt=any(q>s["degerler"][i] for q in digerleri)
                    o.append(T(a,b+12 if alt else b-6,s["degerler"][i],s=9))
    o.append(L(x0,yb,x1,yb)); o.append(L(x0,yb,x0,yt-6))
    for i,e in enumerate(E): o.append(T(x0+bw*(i+.5),yb+13,e))
    if len(S)>1:
        gen=[14+6*len(s["ad"])+10 for s in S]; x=W/2-sum(gen)/2; yy=24 if g.get("baslik") else 12
        for j,s in enumerate(S):
            o.append(f'<rect x="{f(x)}" y="{yy-8}" width="9" height="9" fill="{R[j]}" stroke="{K}" stroke-width="0.8"/>')
            o.append(T(x+12,yy,s["ad"],"start")); x+=gen[j]
    return f'<svg viewBox="0 0 {W} 168">'+"".join(o)+"</svg>"
def dilim(cx,cy,r,a,b,c):
    p=lambda t:(cx+r*math.sin(math.radians(t)),cy-r*math.cos(math.radians(t)))
    (x1,y1),(x2,y2)=p(a),p(b)
    return f'<path d="M {cx} {cy} L {f(x1)} {f(y1)} A {r} {r} 0 {int(b-a>180)} 1 {f(x2)} {f(y2)} Z" fill="{c}" stroke="{K}" stroke-width="1.2"/>'
def egri(q,a,b,c,d,m_=60):
    # {"f":"2**x-1","x1":..,"x2":..}: pencere içinde kalan kesintisiz parçalar (üstel, logaritma, sin/cos)
    ad=dict(__builtins__={},sin=math.sin,cos=math.cos,pi=math.pi,ln=math.log,log=lambda v,t=10:math.log(v)/math.log(t),e=math.e,sqrt=math.sqrt)
    def F(x):
        try: return eval(q["f"],ad,{"x":x})
        except (ValueError,ZeroDivisionError,OverflowError): return None
    ic=lambda x:(lambda y:y is not None and c<=y<=d)(F(x))
    x1,x2=max(a,q.get("x1",a)),min(b,q.get("x2",b)); n=600; X=[x1+(x2-x1)*i/n for i in range(n+1)]; P=[]; son=[]
    def sinir(u,v):
        for _ in range(40):
            m=(u+v)/2
            if ic(m): u=m
            else: v=m
        return u
    for i,x in enumerate(X):
        if ic(x):
            if not son and i: son.append(sinir(x,X[i-1]))
            son.append(x)
        elif son: son.append(sinir(X[i-1],x)); P.append(son); son=[]
    if son: P.append(son)
    assert P,"eğri pencere dışında"
    out=[]
    for r in P:
        # pencereye oranlı yay uzunluğuna göre en çok m_ nokta; uçlar kalır
        u=[0]
        for p,q_ in zip(r,r[1:]): u.append(u[-1]+math.hypot((q_-p)/(b-a),(F(q_)-F(p))/(d-c)))
        t=[r[min(range(len(r)),key=lambda i:abs(u[i]-u[-1]*j/(m_-1)))] for j in range(m_)]; t=sorted(set(t))
        out.append([[round(x,4),min(d,max(c,round(F(x),4)))] for x in t])
    return out
def ciz(g):
    t=g["tur"]
    if t in("sutun","cizgi"): return eksenli(g)
    if t=="daire":
        o=[];a=0;D=g["dilimler"]
        for i,d in enumerate(D):
            o.append(dilim(75,75,62,a,a+d["aci"],R[i])); a+=d["aci"]
            y=75-(len(D)-1)*11+i*22
            o.append(f'<rect x="155" y="{f(y-8)}" width="10" height="10" fill="{R[i]}" stroke="{K}" stroke-width="0.8"/>')
            o.append(T(170,y+1,(d["ad"]+" "+d.get("yazi","")).strip(),"start",11))
        return '<svg viewBox="0 0 290 150">'+"".join(o)+"</svg>"
    if t=="tablo":
        S=g["satirlar"]; n=len(S[0]); w=280/n; h=20; o=[]
        o.append(f'<rect x="5" y="5" width="280" height="{h}" fill="#9AA3C7" stroke="none"/>')
        for i in range(len(S)+1): o.append(L(5,5+i*h,285,5+i*h,w=1))
        for j in range(n+1): o.append(L(5+j*w,5,5+j*w,5+len(S)*h,w=1))
        for i,r in enumerate(S):
            for j,c in enumerate(r): o.append(T(5+(j+.5)*w,19+i*h,c,s=11,w=' font-weight="bold"' if i==0 else ''))
        return f'<svg viewBox="0 0 290 {10+len(S)*h}">'+"".join(o)+"</svg>"
    if t=="dogru":
        a,b=g["min"],g["max"]; X=lambda v:20+260*(v-a)/(b-a); o=[L(6,40,294,40)]
        for v in range(a,b+1): o+= [L(X(v),35,X(v),45),T(X(v),59,g["yazi"][v-a] if g.get("yazi") else v,s=11)]
        n=g.get("bolme",1)
        for i in range((b-a)*n+1):
            if i%n: o.append(L(X(a+i/n),37,X(a+i/n),43,w=1))
        for p in g["noktalar"]:
            o.append(f'<circle cx="{f(X(p["deger"]))}" cy="40" r="3.5" fill="#FF8A1F" stroke="{K}" stroke-width="1"/>')
            o.append(T(X(p["deger"]),28,p["ad"],s=12,w=' font-weight="bold"'))
        return '<svg viewBox="0 0 300 68">'+"".join(o)+"</svg>"
    if t=="cark":
        D=g["dilimler"]; n=len(D); s=360/n
        o=[dilim(80,85,68,(i-.5)*s,(i+.5)*s,RAD[c]) for i,c in enumerate(D)]
        o.append(f'<polygon points="74,4 86,4 80,20" fill="{K}"/>')
        ad={"mavi":"Mavi","turuncu":"Turuncu","yesil":"Yeşil","gri":"Gri"}
        if g.get("yazi"):
            if len(g["yazi"])!=n: raise ValueError("cark: yazi sayısı dilim sayısına eşit olmalı")
            for i,y in enumerate(g["yazi"]):
                w=math.radians(i*s); o.append(T(round(80+46*math.sin(w),1),round(89-46*math.cos(w),1),str(y),"middle",13))
            if len(set(D))==1: return '<svg viewBox="0 0 160 160">'+"".join(o)+"</svg>"
        for i,c in enumerate(dict.fromkeys(D)):
            o.append(f'<rect x="170" y="{50+i*22}" width="10" height="10" fill="{RAD[c]}" stroke="{K}" stroke-width="0.8"/>'); o.append(T(185,59+i*22,ad[c],"start",11))
        return '<svg viewBox="0 0 260 160">'+"".join(o)+"</svg>"
    if t=="alan":
        U,S,C=g["ust"],g["sol"],g["ic"]; W=[float(x) for x in g.get("en",[3]*len(U))]; H=[float(x) for x in g.get("boy",[3]*len(S))]
        k=min(200/sum(W),120/sum(H)); o=[]; y=24
        for i,r in enumerate(S):
            x=60; h=H[i]*k
            o.append(T(52,y+h/2+4,r,"end",12))
            for j,u in enumerate(U):
                w=W[j]*k
                o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{"none" if C[i][j]=="" else R[3] if (i+j)%2 else "none"}" stroke="{K}" stroke-width="1.2"/>')
                o.append(T(x+w/2,y+h/2+4,C[i][j],s=12))
                if i==0: o.append(T(x+w/2,17,u,s=12))
                x+=w
            y+=h
        return f'<svg viewBox="0 0 280 {f(y+8)}">'+"".join(o)+"</svg>"
    if t=="kesik":
        a,b=g["buyuk"],g["kucuk"]; s=g.get("oran",0.35)*120
        return '<svg viewBox="0 0 220 150">'+f'<polygon points="50,20 {f(170-s)},20 {f(170-s)},{f(20+s)} 170,{f(20+s)} 170,140 50,140" fill="#9AA3C7" stroke="{K}" stroke-width="1.4"/><polyline points="{f(170-s)},20 170,20 170,{f(20+s)}" fill="none" stroke="{K}" stroke-width="1" stroke-dasharray="4 3"/>'+T(40,84,a,"end",13)+T(170-s/2,15,b,s=13)+T(176,20+s/2+4,b,"start",13)+"</svg>"
    if t=="kup":
        Hh=g["yukseklik"]; nr=len(Hh); nc=max(map(len,Hh)); u=22; dx=u*0.5; dy=u*0.36; mh=max(max(r) for r in Hh)
        x0=14; yb=mh*u+nr*dy+14; o=[]
        pl=lambda P,c:'<polygon points="'+" ".join(f(a)+","+f(b) for a,b in P)+f'" fill="{c}" stroke="{K}" stroke-width="1"/>'
        for r in range(nr):
            k=nr-1-r
            for c in range(nc):
                for z in range(Hh[r][c] if c<len(Hh[r]) else 0):
                    x=x0+c*u+k*dx; y=yb-z*u-k*dy
                    o.append(pl([(x,y),(x+u,y),(x+u,y-u),(x,y-u)],"none").replace('fill="none"','fill="#FF8A1F"'))
                    o.append(pl([(x+u,y),(x+u+dx,y-dy),(x+u+dx,y-dy-u),(x+u,y-u)],"#1E3BD6"))
                    o.append(pl([(x,y-u),(x+u,y-u),(x+u+dx,y-u-dy),(x+dx,y-u-dy)],"#9AA3C7"))
        W=x0+nc*u+nr*dx+14
        o.append(T(x0+nc*u/2,yb+14,"Ön",s=11)); return f'<svg viewBox="0 0 {f(max(W,150))} {f(yb+20)}">'+"".join(o)+"</svg>"
    if t in("plan","gorunum"):
        P=[dict(ad=g.get("ad","Ön"),kareler=g["sayilar"])] if t=="plan" else g["parcalar"]; u=24; x=14; o=[]; mh=max(len(p["kareler"]) for p in P)
        for p in P:
            S=p["kareler"]; nc=max(map(len,S)); y0=8+(mh-len(S))*u
            for i,r in enumerate(S):
                for j,v in enumerate(r):
                    if v in("",0): continue
                    o.append(f'<rect x="{x+j*u}" y="{y0+i*u}" width="{u}" height="{u}" fill="none" stroke="{K}" stroke-width="1.3"/>')
                    if t=="plan": o.append(T(x+j*u+u/2,y0+i*u+u/2+4,v,s=12))
            w=max(nc*u,7*len(p["ad"])); o.append(T(x+nc*u/2,8+mh*u+15,p["ad"],s=11)); x+=w+26
        return f'<svg viewBox="0 0 {max(x-12,150)} {8+mh*u+22}">'+"".join(o)+"</svg>"
    if t=="prizma":
        a,b,c=g["oran"]; k=min(150/(a+b*.45),100/(c+b*.35)); A,C=a*k,c*k; dx,dy=b*k*.45,b*k*.35; x=50; y=18+dy+C; o=[]
        if g.get("su"):
            h=C*g["su"]; o.append(f'<rect x="{f(x)}" y="{f(y-h)}" width="{f(A)}" height="{f(h)}" fill="#9AA3C7" stroke="none"/>')
            o.append(f'<polygon points="{f(x+A)},{f(y)} {f(x+A+dx)},{f(y-dy)} {f(x+A+dx)},{f(y-dy-h)} {f(x+A)},{f(y-h)}" fill="#9AA3C7" stroke="none"/>')
        o.append(f'<rect x="{f(x)}" y="{f(y-C)}" width="{f(A)}" height="{f(C)}" fill="none" stroke="{K}" stroke-width="1.5"/>')
        for p in([x,y-C,x+dx,y-C-dy],[x+A,y-C,x+A+dx,y-C-dy],[x+A,y,x+A+dx,y-dy],[x+dx,y-C-dy,x+A+dx,y-C-dy],[x+A+dx,y-C-dy,x+A+dx,y-dy]): o.append(L(*p))
        for p in([x,y,x+dx,y-dy],[x+dx,y-dy,x+A+dx,y-dy],[x+dx,y-dy,x+dx,y-dy-C]): o.append(L(*p,w=0.8,d=' stroke-dasharray="4 3"'))
        o+=[T(x+A/2,y+15,g["en"],s=12),T(x+A+dx/2+6,y-dy/2+10,g["derinlik"],"start",12),T(x-6,y-C/2+4,g["yuk"],"end",12)]
        return f'<svg viewBox="0 0 {f(x+A+dx+52)} {f(y+22)}">'+"".join(o)+"</svg>"
    if t=="acinim":
        a,b,c=g["a"],g["b"],g["c"]; k=min(230/(2*a+2*b),130/(c+2*b)); A,B,C=a*k,b*k,c*k; x=24; y=10+B; o=[]; X=x
        for w in(A,B,A,B): o.append(f'<rect x="{f(X)}" y="{f(y)}" width="{f(w)}" height="{f(C)}" fill="none" stroke="{K}" stroke-width="1.4"/>'); X+=w
        for yy in(y-B,y+C): o.append(f'<rect x="{f(x)}" y="{f(yy)}" width="{f(A)}" height="{f(B)}" fill="#9AA3C7" stroke="{K}" stroke-width="1.4"/>')
        Y=g.get("yazi",{}); o+=[T(x+A/2,y+14,Y.get("a",""),s=11),T(x+A+B/2,y+14,Y.get("b",""),s=11),T(x+2*A+2*B+5,y+C/2+4,Y.get("c",""),"start",11)]
        return f'<svg viewBox="0 0 {f(x+2*A+2*B+48)} {f(y+C+B+10)}">'+"".join(o)+"</svg>"
    if t=="nokta":
        a,b,s=g["min"],g["max"],g.get("adim",1); n=(b-a)//s; w=260/max(n,1); mx=max(g["adet"].values()); y=20+mx*11; o=[]
        if g.get("baslik"): o.append(T(150,11,g["baslik"],s=10,w=' font-weight="bold"'))
        o.append(L(8,y,292,y))
        for i in range(n+1):
            v=a+i*s; X=20+i*w; o+=[L(X,y-3,X,y+3,w=1),T(X,y+15,v,s=11)]
            for j in range(g["adet"].get(str(v),0)): o.append(f'<circle cx="{f(X)}" cy="{f(y-9-j*11)}" r="4" fill="#1E3BD6"/>')
        return f'<svg viewBox="0 0 300 {y+22}">'+"".join(o)+"</svg>"
    if t=="noktaka":
        # kategorik nokta grafiği: her nokta bir veri
        E,A=g["etiketler"],g["adet"]; assert len(E)==len(A)<=6 and max(A)<=12; n=len(E); w=280/n; y=(20 if g.get("baslik") else 8)+max(A)*11; o=[]
        if g.get("baslik"): o.append(T(150,11,g["baslik"],s=10,w=' font-weight="bold"'))
        o.append(L(8,y,292,y))
        for i,(e,a) in enumerate(zip(E,A)):
            X=10+(i+.5)*w; o.append(T(X,y+15,e,s=11))
            for j in range(a): o.append(f'<circle cx="{f(X)}" cy="{f(y-7-j*11)}" r="4" fill="#1E3BD6"/>')
        return f'<svg viewBox="0 0 300 {y+22}">'+"".join(o)+"</svg>"
    if t=="sekilg":
        # şekil grafiği: satırda daire (yarım daire olabilir), altta anahtar
        S=g["satirlar"]; assert len(S)<=6 and all(0<=b<=8 and (2*b)%1==0 for _,b in S); o=[]; hh=24
        for i,(a,b) in enumerate(S):
            y=6+i*hh; o+=[L(8,y,292,y,w=0.8),T(14,y+16,a,"start",11)]
            for j in range(int(b)): o.append(f'<circle cx="{100+j*22}" cy="{y+12}" r="8" fill="#FF8A1F" stroke="{K}" stroke-width="0.8"/>')
            if b%1: X=100+int(b)*22; o.append(f'<path d="M {X} {y+4} A 8 8 0 0 0 {X} {y+20} Z" fill="#FF8A1F" stroke="{K}" stroke-width="0.8"/>')
        y=6+len(S)*hh; o+=[L(8,y,292,y,w=0.8),L(8,6,8,y,w=0.8),L(292,6,292,y,w=0.8),L(84,6,84,y,w=0.8)]
        o+=[f'<circle cx="100" cy="{y+16}" r="8" fill="#FF8A1F" stroke="{K}" stroke-width="0.8"/>',T(114,y+20,"= "+g["anahtar"],"start",11)]
        return f'<svg viewBox="0 0 300 {y+30}">'+"".join(o)+"</svg>"
    if t=="cetele":
        S=g["satirlar"]; B=g.get("baslik",["Tür","Çetele"]); assert len(S)<=6 and all(0<=b<=25 for _,b in S); h=22; o=[f'<rect x="5" y="5" width="280" height="{h}" fill="#9AA3C7" stroke="none"/>',T(50,20,B[0],s=11,w=' font-weight="bold"'),T(190,20,B[1],s=11,w=' font-weight="bold"')]
        for i,(a,b) in enumerate(S):
            y=5+(i+1)*h; o.append(T(50,y+15,a,s=11)); p=""
            for k in range(b):
                X=106+(k//5)*34; p+=f"M{X-3} {y+17}L{X+21} {y+5}" if k%5==4 else f"M{X+(k%5)*6} {y+4}v14"
            if p: o.append(f'<path d="{p}" fill="none" stroke="{K}" stroke-width="1.6"/>')
        H=len(S)+1
        for i in range(H+1): o.append(L(5,5+i*h,285,5+i*h,w=1))
        for x in(5,95,285): o.append(L(x,5,x,5+H*h,w=1))
        return f'<svg viewBox="0 0 290 {10+H*h}">'+"".join(o)+"</svg>"
    if t=="kareli":
        n,m=g["en"],g["boy"]; u=min(22,300/n); P=lambda x,y:(10+x*u,10+(m-y)*u); o=[]
        R2=["#9AA3C7","#FF8A1F","#1FA463"]; pt=lambda c:" ".join(",".join(map(f,P(*q))) for q in c)
        for i,c in enumerate(g.get("cokgen",[])): o.append(f'<polygon points="{pt(c)}" fill="{R2[i%3]}" stroke="none"/>')
        for i in range(n+1): o.append(L(*P(i,0),*P(i,m),"#141B3F" if g.get("cokgen") else "#9AA3C7",0.4))
        for i in range(m+1): o.append(L(*P(0,i),*P(n,i),"#141B3F" if g.get("cokgen") else "#9AA3C7",0.4))
        for c in g.get("cokgen",[]): o.append(f'<polygon points="{pt(c)}" fill="none" stroke="{K}" stroke-width="2"/>')
        for d in g.get("dogru",[]):
            o.append(L(*P(*d[:2]),*P(*d[2:4]),w=2))
            if len(d)>4: q=P(*d[2:4]); o.append(T(q[0]+8,q[1]+10,d[4],"start",13,' font-weight="bold"'))
        for x,y,ad in g.get("nokta",[]):
            q=P(x,y); o.append(f'<circle cx="{f(q[0])}" cy="{f(q[1])}" r="3.2" fill="{K}"/>'); o.append(T(q[0]+5,q[1]-5,ad,"start",12,' font-weight="bold"'))
        return f'<svg viewBox="0 0 {f(n*u+30)} {f(m*u+20)}">'+"".join(o)+"</svg>"
    if t=="geo":
        N=g["nokta"]; k=g.get('olcek',14); xs=[p[0] for p in N.values()]+[a[0] for a in g.get("yazi",[])]; ys=[p[1] for p in N.values()]+[a[1] for a in g.get("yazi",[])]
        for m,r_ in g.get("cember",[]): xs+=[N[m][0]-r_,N[m][0]+r_]; ys+=[N[m][1]-r_,N[m][1]+r_]
        x0,y1=min(xs),max(ys); P=lambda q:(24+(q[0]-x0)*k,22+(y1-q[1])*k); o=[]
        for a,b in g.get("dogru",[]): o.append(L(*P(N[a]),*P(N[b])))
        for a,b in g.get("kesik",[]): o.append(L(*P(N[a]),*P(N[b]),w=1.2,d=' stroke-dasharray="5 3"'))
        for m,r_ in g.get("cember",[]): q=P(N[m]); o.append(f'<circle cx="{f(q[0])}" cy="{f(q[1])}" r="{f(r_*k)}" fill="none" stroke="#1E3BD6" stroke-width="1.5"/>')
        for m,R_,s1,s2 in g.get("yay",[]):
            q=P(N[m]); e=lambda t:(q[0]+R_*k*math.cos(math.radians(t)),q[1]-R_*k*math.sin(math.radians(t))); a,b=e(s1),e(s2)
            o.append(f'<path d="M {f(a[0])} {f(a[1])} A {f(R_*k)} {f(R_*k)} 0 {int(s2-s1>180)} 0 {f(b[0])} {f(b[1])}" fill="none" stroke="#FF8A1F" stroke-width="1.6"/>')
        for m,u1,u2 in g.get("dik",[]):
            q=P(N[m]); V=[]
            for u in(u1,u2): t_=P(N[u]); n_=math.hypot(t_[0]-q[0],t_[1]-q[1]); V.append(((t_[0]-q[0])/n_*8,(t_[1]-q[1])/n_*8))
            assert abs(V[0][0]*V[1][0]+V[0][1]*V[1][1])<2,"dik işaretli açı 90 derece değil: "+m
            o.append(f'<polyline points="{f(q[0]+V[0][0])},{f(q[1]+V[0][1])} {f(q[0]+V[0][0]+V[1][0])},{f(q[1]+V[0][1]+V[1][1])} {f(q[0]+V[1][0])},{f(q[1]+V[1][1])}" fill="none" stroke="{K}" stroke-width="1.1"/>')
        cx=sum(xs)/len(xs); cy=sum(ys)/len(ys)
        for ad,p in N.items():
            q=P(p)
            if not (g.get("noktasiz") and ad.startswith("_")): o.append(f'<circle cx="{f(q[0])}" cy="{f(q[1])}" r="2.2" fill="{K}"/>')
            if not ad.startswith("_"): o.append(T(q[0]+(10 if p[0]>=cx else -10),q[1]+(-5 if p[1]>=cy else 14),ad,s=13,w=' font-weight="bold"'))
        for x,y,s in g.get("yazi",[]): o.append(T(*P((x,y)),s,s=11))
        return f'<svg viewBox="0 0 {f(48+(max(xs)-x0)*k)} {f(46+(y1-min(ys))*k)}">'+"".join(o)+"</svg>"
    if t=="kokyaprak":
        R_=g["satirlar"]; o=[T(50,16,"Kök",s=12,w=' font-weight="bold"'),T(96,16,"Yaprak","start",12,' font-weight="bold"'),L(12,22,230,22),L(80,4,80,30+20*len(R_))]
        for i,(k,y) in enumerate(R_): o+=[T(50,40+20*i,k,s=13),T(96,40+20*i,"  ".join(str(y).split()),"start",13)]
        h=36+20*len(R_)
        if g.get("anahtar"): o.append(T(12,h+12,"Anahtar: "+g["anahtar"],"start",11)); h+=18
        return f'<svg viewBox="0 0 240 {h}">'+"".join(o)+"</svg>"
    if t=="serit":
        o=[]; y=6
        for r in g["seritler"]:
            n=r["parca"]; w=220/n; x=10
            if r.get("ad"): o.append(T(236,y+18,r["ad"],"start",12))
            for i in range(n): o.append(f'<rect x="{f(x+i*w)}" y="{y}" width="{f(w)}" height="26" fill="{"#9AA3C7" if i<r.get("boyali",0) else "none"}" stroke="{K}" stroke-width="1.3"/>')
            y+=36
        return f'<svg viewBox="0 0 290 {y}">'+"".join(o)+"</svg>"
    if t=="yuzluk":
        B=g["boyali"]; B=B if isinstance(B,list) else [B]; u=12; o=[]; x=8
        assert len(B)<=3 and all(0<=b<=100 for b in B)
        for i,b in enumerate(B):
            q,r=divmod(b,10); y=8
            if g.get("sekil")=="satir":
                p=(f"M{x} {y}h{10*u}v{q*u}h{-10*u}z" if q else "")+(f"M{x} {y+q*u}h{r*u}v{u}h{-r*u}z" if r else "")
            else:
                p=(f"M{x} {y}h{q*u}v{10*u}h{-q*u}z" if q else "")+(f"M{x+q*u} {y}h{u}v{r*u}h{-u}z" if r else "")
            if p: o.append(f'<path d="{p}" fill="{R[1]}" stroke="none"/>')
            o.append(f'<path d="'+"".join(f"M{x+k*u} {y}v{10*u}M{x} {y+k*u}h{10*u}" for k in range(1,10))+f'" fill="none" stroke="{K}" stroke-width="0.5"/>')
            o.append(f'<rect x="{x}" y="{y}" width="{10*u}" height="{10*u}" fill="none" stroke="{K}" stroke-width="1.5"/>')
            if g.get("ad"): o.append(T(x+5*u,y+10*u+15,g["ad"][i],s=12))
            x+=10*u+16
        return f'<svg viewBox="0 0 {max(x-8,136) if len(B)>1 else 136} {10*u+(28 if g.get("ad") else 16)}">'+"".join(o)+"</svg>"
    if t=="pay":
        o=[]; D=g["daireler"]; assert len(D)<=4
        for i,d in enumerate(D):
            n,b=d["parca"],d["boyali"]; cx,cy,r=40+i*74,38,31; assert 0<=b<=n and n>1
            for k in range(n): o.append(dilim(cx,cy,r,k*360/n,(k+1)*360/n,R[1] if k<b else "none"))
            if d.get("ad"): o.append(T(cx,86,d["ad"],s=12))
        return f'<svg viewBox="0 0 {max(6+len(D)*74,150)} {92 if any(d.get("ad") for d in D) else 76}">'+"".join(o)+"</svg>"
    if t=="iletki":
        cx,cy,r=150,142,118; e=lambda t,R_:(cx+R_*math.cos(math.radians(t)),cy-R_*math.sin(math.radians(t))); o=[]
        o.append(f'<path d="M {cx-r} {cy} A {r} {r} 0 0 1 {cx+r} {cy} Z" fill="none" stroke="{K}" stroke-width="1.3"/>')
        for d in range(0,181,10):
            a,b=e(d,r),e(d,r-(9 if d%30==0 else 6)); o.append(L(*a,*b,w=1))
            u=3 if d%180 else -3; p=e(d,r-16); o.append(T(p[0],p[1]+u,d,s=7.5)); p=e(d,r-32)
            if d%30==0: o.append(T(p[0],p[1]+u,180-d,s=7.5))
        for i in g["isinlar"]:
            b=e(i["aci"],r+8); o.append(L(cx,cy,*b,c="#FF8A1F",w=2.2)); p=e(i["aci"],r+19); o.append(T(p[0],p[1]+4,i["ad"],s=13,w=' font-weight="bold"'))
        o.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{K}"/>'); o.append(T(cx,cy+15,"O",s=12,w=' font-weight="bold"'))
        return '<svg viewBox="0 0 300 162">'+"".join(o)+"</svg>"
    if t=="koor":
        (a,b),(c,d)=g["x"],g["y"]; sx,sy=g.get("xadim",1),g.get("yadim",1); nx,ny=(b-a)/sx,(d-c)/sy
        if g.get("parabol"):
            g=dict(g); g["cizgi"]=list(g.get("cizgi",[]))
            for q in g["parabol"]:
                F=lambda x:q["a"]*(x-q["r"])**2+q["k"]; x1,x2=max(a,q.get("x1",a)),min(b,q.get("x2",b))
                w=[((y_-q["k"])/q["a"]) for y_ in(c,d)]; m_=math.sqrt(max(0,*w)); x1,x2=max(x1,q["r"]-m_),min(x2,q["r"]+m_); assert x1<x2,"parabol pencere dışında"
                V=sorted({x1+(x2-x1)*i/40 for i in range(41)}|({q["r"]} if x1<q["r"]<x2 else set()))
                g["cizgi"].append([[round(x,3),min(d,max(c,round(F(x),3)))] for x in V])
        if g.get("egri"):
            g=dict(g); g["cizgi"]=list(g.get("cizgi",[]))
            for q in g["egri"]: g["cizgi"]+=egri(q,a,b,c,d,max(55,(120 if g.get("izgara",True) else 200)//len(g["egri"])))
        for cz in g.get("cizgi",[])+g.get("kesik",[])+g.get("cokgen",[]):
            for p in cz: assert a<=p[0]<=b and c<=p[1]<=d,"çizgi noktası eksen sınırı dışında: %s"%(p,)
        esit=sx==sy and g.get("esit",True); ux=min(250/nx,200/ny) if esit else 240/nx; uy=ux if esit else 170/ny
        pad=max(0,(290-52-nx*ux)/2); X=lambda v:26+pad+(v-a)/sx*ux; Y=lambda v:16+(d-v)/sy*uy; o=[]; x0,y0=min(max(0,a),b),min(max(0,c),d)
        iz=g.get("izgara",True); say=lambda v:f(v).replace(".",",").replace("-","\u2212")
        if iz: o.append('<path d="'+"".join(f"M{f(X(a+i*sx))} {f(Y(c))}V{f(Y(d))}" for i in range(int(round(nx))+1))+"".join(f"M{f(X(a))} {f(Y(c+i*sy))}H{f(X(b))}" for i in range(int(round(ny))+1))+'" fill="none" stroke="#9AA3C7" stroke-width="0.5"/>')
        for i in range(int(round(nx))+1):
            v=a+i*sx
            if v!=0 and (v in g["xe"] if "xe" in g else True): o+=[L(X(v),Y(y0)-2.5,X(v),Y(y0)+2.5,w=1),T(X(v),Y(y0)+12,say(v),s=9)]
        for i in range(int(round(ny))+1):
            v=c+i*sy
            if v!=0 and (v in g["ye"] if "ye" in g else True): o+=[L(X(x0)-2.5,Y(v),X(x0)+2.5,Y(v),w=1),T(X(x0)-4,Y(v)+(-4 if any(p[1]==q[1]==v and p[0]<x0<=q[0] for cz in g.get("cizgi",[]) for p,q in zip(cz,cz[1:])) else 3),say(v),"end",9)]
        o+=[L(X(a)-4,Y(y0),X(b)+10,Y(y0),w=1.3),L(X(x0),Y(c)+4,X(x0),Y(d)-10,w=1.3),T(X(x0)-5,Y(y0)+11,"0","end",9)]
        o+=[f'<polygon points="{f(X(b)+14)},{f(Y(y0))} {f(X(b)+7)},{f(Y(y0)-3)} {f(X(b)+7)},{f(Y(y0)+3)}" fill="{K}"/>',f'<polygon points="{f(X(x0))},{f(Y(d)-14)} {f(X(x0)-3)},{f(Y(d)-7)} {f(X(x0)+3)},{f(Y(d)-7)}" fill="{K}"/>']
        def kay(v):  # eğri eksen yazısının üstünden geçiyorsa yazıyı boş yana al
            for cz in g.get("cizgi",[]):
                for p,q in zip(cz,cz[1:]):
                    if p[0]<=v+.02*(b-a) and q[0]>=v-.02*(b-a) and min(p[1],q[1])<=.02*(d-c) and max(p[1],q[1])>=-.02*(d-c) and p[1]!=q[1]: return -3 if q[1]<p[1] else 3
            return 0
        for v,m in g.get("xyazi",[]): o+=[L(X(v),Y(y0)-2.5,X(v),Y(y0)+2.5,w=1),T(X(v)+kay(v),Y(y0)+12,m,s=10,a="middle" if not kay(v) else "end" if kay(v)<0 else "start")]
        for v,m in g.get("yyazi",[]): o+=[L(X(x0)-2.5,Y(v),X(x0)+2.5,Y(v),w=1),T(X(x0)-5,Y(v)+3,m,"end",10)]
        xa=g.get("xad","x"); ya=g.get("yad","y"); o+=[T(X(b)+12,Y(y0)-6 if len(xa)<3 else Y(y0)+24,xa,"start" if len(xa)<3 else "end",11),T(X(x0)+6,Y(d)-6,ya,"start",11)]
        for i,cz in enumerate(g.get("cokgen",[])): o.append(f'<polygon points="{" ".join(f(X(p[0]))+","+f(Y(p[1])) for p in cz)}" fill="none" stroke="{[K,R[1],R[2]][i%3]}" stroke-width="2"/>')
        for i,cz in enumerate(g.get("cizgi",[])): o.append(f'<polyline points="{" ".join(f(X(p[0]))+","+f(Y(p[1])) for p in cz)}" fill="none" stroke="{[R[0],R[1],R[2]][i%3]}" stroke-width="2"/>')
        for cz in g.get("kesik",[]): o.append(f'<polyline points="{" ".join(f(X(p[0]))+","+f(Y(p[1])) for p in cz)}" fill="none" stroke="{K}" stroke-width="1" stroke-dasharray="4 3"/>')
        for x,y,ad in g.get("nokta",[]):
            o.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="2.8" fill="{K}"/>')
            if ad: o.append(T(X(x)+5,Y(y)-5,ad,"start",12,' font-weight="bold"'))
        for x,y in g.get("acik",[]): o.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="3" fill="none" stroke="{K}" stroke-width="1.6"/>')
        return f'<svg viewBox="0 0 {f(52+nx*ux+2*pad)} {f(32+ny*uy+(14 if len(xa)>2 else 0))}">'+"".join(o)+"</svg>"
    if t=="aralik":
        a,b=g["min"],g["max"]; A=g["aralik"]; y=14+22*len(A); X=lambda v:30+240*(v-a)/(b-a); o=[]; ad=g.get("adim",1)
        ak=sorted(X(r[k]) for r in A if len(A)==1 for k in"ab" if r.get(k) is not None and r.get(k+"u")!="kapali"); x=8
        for q in ak: o.append(L(x,y,q-4,y)); x=q+4
        o.append(L(x,y,292,y))
        for v in range(a,b+1):
            if (v-a)%ad==0: o+=[L(X(v),y-4,X(v),y+4,w=1)]*(X(v) not in ak)+[T(X(v),y+17,str(v).replace("-","\u2212"),s=11)]
        for i,r in enumerate(A):
            h=y-22*(i+1)+6 if len(A)>1 else y; x1=X(r["a"]) if r.get("a") is not None else 10; x2=X(r["b"]) if r.get("b") is not None else 290; c=R[i%3]
            o.append(L(x1+(4 if r.get("a") is not None and r.get("au")!="kapali" else 0),h,x2-(4 if r.get("b") is not None and r.get("bu")!="kapali" else 0),h,c,3.2))
            for k,xx,uc in(("a",x1,r.get("au")),("b",x2,r.get("bu"))):
                if r.get(k) is not None: o.append(f'<circle cx="{f(xx)}" cy="{f(h)}" r="4" fill="{c if uc=="kapali" else "none"}" stroke="{c}" stroke-width="1.8"/>')
            if r.get("ad"): o.append(T(6,h+4,r["ad"],s=12,w=' font-weight="bold"') if r.get("a") is not None else T(296,h-6,r["ad"],"end",12,' font-weight="bold"'))
        return f'<svg viewBox="0 0 300 {y+24}">'+"".join(o)+"</svg>"
    if t=="kod":
        # numaralı adımlar (doğal dil ya da sözde kod): {"tur":"kod","satirlar":["Başla","n sayısını al"]}
        S=g["satirlar"]; o=[]
        if len(S)>8 or max(map(len,S))>42: raise ValueError("kod: en çok 8 satır, satır en çok 42 karakter")
        o.append(f'<rect x="5" y="5" width="280" height="{12+21*len(S)}" rx="6" fill="none" stroke="#9AA3C7" stroke-width="1.5"/>')
        for i,r in enumerate(S): o+=[T(26,24+21*i,f"{i+1}.","end",12,' font-weight="bold"'),T(33,24+21*i,r,"start",12)]
        return f'<svg viewBox="0 0 290 {22+21*len(S)}">'+"".join(o)+"</svg>"
    if t=="akis":
        # akış şeması: adim=[{"tip":"uc|veri|islem|karar","yazi":".."}]; kararda evet aşağı iner; "hayir": geri dönülen adım no (0'dan) ya da {"yazi":"..","tip":"islem","git":adım no}
        S=g["adim"]; Y=[]; y=6; o=[]; cx=118 if any(isinstance(a.get("hayir"),dict) for a in S) else 150
        if len(S)>8: raise ValueError("akis: en çok 8 adım")
        B=lambda a:max(64,len(a["yazi"])*6.3+(30 if a["tip"]=="veri" else 18))
        for a in S:
            if len(a["yazi"])>(18 if a["tip"]=="karar" else 26): raise ValueError("akis: yazı uzun: "+a["yazi"])
            h=46 if a["tip"]=="karar" else 24; Y.append((y,h)); y+=h+17
        def ok(x,y,yon): return '<polygon points="'+{"a":f"{f(x)},{f(y)} {f(x-3.5)},{f(y-7)} {f(x+3.5)},{f(y-7)}","g":f"{f(x)},{f(y)} {f(x-7)},{f(y-3.5)} {f(x-7)},{f(y+3.5)}","l":f"{f(x)},{f(y)} {f(x+7)},{f(y-3.5)} {f(x+7)},{f(y+3.5)}"}[yon]+f'" fill="{K}"/>'
        def kutu(cx,y,h,a):
            w=B(a); l,r=cx-w/2,cx+w/2; e=f'fill="none" stroke="#1E3BD6" stroke-width="1.6"'
            if a["tip"]=="uc": z=f'<rect x="{f(l)}" y="{f(y)}" width="{f(w)}" height="{h}" rx="12" {e}/>'
            elif a["tip"]=="veri": z=f'<polygon points="{f(l+9)},{f(y)} {f(r)},{f(y)} {f(r-9)},{f(y+h)} {f(l)},{f(y+h)}" {e}/>'
            elif a["tip"]=="islem": z=f'<rect x="{f(l)}" y="{f(y)}" width="{f(w)}" height="{h}" {e}/>'
            else: raise ValueError("akis tip: "+a["tip"])
            return z+T(cx,y+h/2+4,a["yazi"],s=12)
        for i,a in enumerate(S):
            y0,h=Y[i]
            if a["tip"]=="karar":
                w=max(100,len(a["yazi"])*7.4+44); o.append(f'<polygon points="{cx},{f(y0)} {f(cx+w/2)},{f(y0+h/2)} {cx},{f(y0+h)} {f(cx-w/2)},{f(y0+h/2)}" fill="none" stroke="#FF8A1F" stroke-width="1.6"/>'+T(cx,y0+h/2+4,a["yazi"],s=12)); ym=y0+h/2; N=a["hayir"]
                o.append(T(cx+5,y0+h+12,"Evet","start",10))
                if isinstance(N,dict):
                    b=dict(N,tip=N.get("tip","islem")); bx=297-B(b)/2; bl=bx-B(b)/2
                    if bl<cx+w/2+30: raise ValueError("akis: yan kutu sığmıyor, yazıları kısalt")
                    o+=[L(cx+w/2,ym,bl,ym,w=1.2),ok(bl+(4 if b["tip"]=="veri" else 0),ym,"g"),T((cx+w/2+bl)/2-2,ym-4,"Hayır",s=10),kutu(bx,ym-12,24,b)]
                    gy,gh=Y[N["git"]]; gx=cx+B(S[N["git"]])/2; o+=[L(bx,ym+12,bx,gy+gh/2,w=1.2),L(bx,gy+gh/2,gx,gy+gh/2,w=1.2),ok(gx,gy+gh/2,"l")]
                else:
                    gy,gh=Y[N]; gx=cx-B(S[N])/2; xs=12
                    o+=[L(cx-w/2,ym,xs,ym,w=1.2),L(xs,ym,xs,gy+gh/2,w=1.2),L(xs,gy+gh/2,gx,gy+gh/2,w=1.2),ok(gx+(4 if S[N]["tip"]=="veri" else 0),gy+gh/2,"g"),T(cx-w/2-4,ym-4,"Hayır","end",10)]
            else: o.append(kutu(cx,y0,h,a))
            if i+1<len(S): o+=[L(cx,y0+h,cx,Y[i+1][0],w=1.2),ok(cx,Y[i+1][0],"a")]
        return f'<svg viewBox="0 0 300 {y-10}">'+"".join(o)+"</svg>"
    if t=="terazi":
        # dengedeki eşit kollu terazi; kefelerde kutular: "x" turuncu, sayı gri
        o=[L(45,96,245,96,w=2.5),f'<polygon points="145,96 130,128 160,128" fill="#9AA3C7" stroke="{K}" stroke-width="1.4"/>',L(110,128,180,128,w=2)]
        for cx,B in((75,g["sol"]),(215,g["sag"])):
            assert 1<=len(B)<=8,"terazi: kefede 1-8 kutu"; o+=[L(cx,96,cx,86,w=1.5),L(cx-58,86,cx+58,86,w=2.5)]
            for i,b in enumerate(B):
                n=min(4,len(B)-i//4*4); x=cx-n*13+(i%4)*26; y=60-(i//4)*25; b=str(b); kt=b=="kutu"; b="" if kt else b; assert len(b)<=3,"terazi yazısı uzun"
                o+=[f'<rect x="{x+1}" y="{y}" width="24" height="24" fill="{"#FF8A1F" if kt else "none"}" stroke="{K}" stroke-width="1.2"/>',T(x+13,y+16,b,s=11)]
        return '<svg viewBox="0 0 290 136">'+"".join(o)+"</svg>"
    if t=="oruntu":
        # şekil örüntüsü: adimlar=[{"kare":[[x,y]..],"daire":[[x,y]..],"cop":[[x1,y1,x2,y2]..]}], y yukarı doğru
        A=g["adimlar"]; assert 2<=len(A)<=4,"oruntu: 2-4 adım"; o=[]; kut=[]
        for a in A:
            P=[p for x,y in a.get("kare",[])+a.get("daire",[]) for p in((x,y),(x+1,y+1))]+[p for c in a.get("cop",[]) for p in((c[0],c[1]),(c[2],c[3]))]
            for ad in("kare","daire","cop"): assert len({tuple(c) for c in a.get(ad,[])})==len(a.get(ad,[])),"oruntu: üst üste binen parça"
            kut.append((min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)))
        gen=sum(max(k[1]-k[0],1) for k in kut); boy=max(k[3]-k[2] for k in kut); u=min(26,(282-22*len(A))/gen,110/boy); assert u>=7,"oruntu: şekil sığmıyor, adımları küçült"
        bos=(300-gen*u)/(len(A)); x=bos/2; yb=8+boy*u
        for i,(a,k) in enumerate(zip(A,kut)):
            X=lambda v:x+(v-k[0])*u; Y=lambda v:yb-(v-k[2])*u; w=(k[1]-k[0])*u
            for p,q in a.get("kare",[]): o.append(f'<rect x="{f(X(p))}" y="{f(Y(q+1))}" width="{f(u)}" height="{f(u)}" fill="#9AA3C7" stroke="{K}" stroke-width="1.1"/>')
            for p,q in a.get("daire",[]): o.append(f'<circle cx="{f(X(p+.5))}" cy="{f(Y(q+.5))}" r="{f(u*.42)}" fill="#FF8A1F" stroke="{K}" stroke-width="1"/>')
            for c in a.get("cop",[]): o+=[L(X(c[0]),Y(c[1]),X(c[2]),Y(c[3]),"#1E3BD6",2.4)]+[f'<circle cx="{f(X(c[0]))}" cy="{f(Y(c[1]))}" r="2.2" fill="#FF8A1F"/>']
            o.append(T(x+w/2,yb+17,g.get("yazi",[f"{j+1}. adım" for j in range(len(A))])[i],s=11)); x+=max(w,u)+bos
        return f'<svg viewBox="0 0 300 {f(yb+24)}">'+"".join(o)+"</svg>"
    if t=="torba":
        # içi görünen torbalar: {"torbalar":[{"ad":"A","toplar":{"mavi":3,"turuncu":1}}]}; topta rengin baş harfi yazar
        B=g["torbalar"]; assert 1<=len(B)<=3; o=[]; W=290/len(B)
        for i,b in enumerate(B):
            top=[c for c,n in b["toplar"].items() for _ in range(n)]; assert 1<=len(top)<=12,"torba: 1-12 top"; cx=5+W*(i+.5); kat=4 if len(B)<3 else 3; assert len(top)<=kat*3,"torba: 3 torbada en çok 9 top"
            top=[top[j] for j in sorted(range(len(top)),key=lambda j:(j*5)%len(top) if len(top)%5 else (j*3)%len(top))]; hw=kat*10+6
            o.append(f'<path d="M {f(cx-hw+8)} 8 L {f(cx-hw)} 22 L {f(cx-hw)} 78 A 10 10 0 0 0 {f(cx-hw+10)} 88 L {f(cx+hw-10)} 88 A 10 10 0 0 0 {f(cx+hw)} 78 L {f(cx+hw)} 22 L {f(cx+hw-8)} 8" fill="none" stroke="{K}" stroke-width="1.6"/>')
            for j,c in enumerate(top):
                X=cx+(j%kat-(kat-1)/2)*20; Y=76-(j//kat)*21
                o+=[f'<circle cx="{f(X)}" cy="{Y}" r="9" fill="{RAD.get(c,"none")}" stroke="{K}" stroke-width="1"/>',T(X,Y+4,{"beyaz":"B","turuncu":"T","yesil":"Y","gri":"G"}[c],s=10,w=' font-weight="bold"').replace(f'fill="{K}"',f'fill="{K if c in("turuncu","gri") else K}"')]
            if b.get("ad"): o.append(T(cx,105,b["ad"],s=12,w=' font-weight="bold"'))
        return '<svg viewBox="0 0 300 112">'+"".join(o)+"</svg>"
    if t=="spektrum":
        # olasılık spektrumu 0-1; "bolme" ile eş aralık çizgileri
        o=[L(20,40,280,40,w=2)]; X=lambda v:20+260*v; n=g.get("bolme",2)
        for i in range(n+1): o.append(L(X(i/n),34 if i in(0,n) else 36,X(i/n),46 if i in(0,n) else 44,w=1.4 if i in(0,n) else 1))
        o+=[T(20,60,"0",s=12),T(280,60,"1",s=12)]
        if g.get("sozlu",True): o+=[T(6,75,"imkânsız","start",10),T(294,75,"kesin","end",10)]
        for p in g["noktalar"]:
            assert 0<=p["deger"]<=1; o+=[f'<circle cx="{f(X(p["deger"]))}" cy="40" r="4" fill="#FF8A1F" stroke="{K}" stroke-width="1"/>',T(X(p["deger"]),27,p["ad"],s=12,w=' font-weight="bold"')]
        return '<svg viewBox="0 0 300 80">'+"".join(o)+"</svg>"
    raise ValueError(t)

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
    mx=max(max(s["degerler"]) for s in S); ust=mx if goster else math.ceil(mx/adim)*adim
    W=300; x0=30 if not goster else 14; x1=W-6; yb=150; yt=34 if len(S)>1 else 24
    yt+=12 if g.get("baslik") else 0
    Y=lambda v: yb-(yb-yt)*v/ust
    o=[]
    if g.get("baslik"): o.append(T(W/2,11,g["baslik"],s=10,w=' font-weight="bold"'))
    if not goster:
        v=0
        while v<=ust:
            if v: o.append(L(x0,Y(v),x1,Y(v),"#9AA3C7",0.6,' stroke-dasharray="3 3"'))
            o.append(T(x0-4,Y(v)+3,v,"end",9)); v+=adim
    bw=(x1-x0)/len(E)
    if g["tur"]=="sutun":
        w=min(26,bw*0.8/len(S))
        for i in range(len(E)):
            for j,s in enumerate(S):
                x=x0+bw*(i+.5)-w*len(S)/2+j*w; v=s["degerler"][i]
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
    ad=dict(__builtins__={},sin=math.sin,cos=math.cos,tan=math.tan,pi=math.pi,ln=math.log,log=lambda v,t=10:math.log(v)/math.log(t),e=math.e,sqrt=math.sqrt)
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
        for v in range(a,b+1): o+= [L(X(v),35,X(v),45),T(X(v),59,v,s=11)]
        n=g.get("bolme",1)
        for i in range((b-a)*n+1):
            if i%n: o.append(L(X(a+i/n),37,X(a+i/n),43,w=1))
        for p in g["noktalar"]:
            o.append(f'<circle cx="{f(X(p["deger"]))}" cy="40" r="3.5" fill="#FF8A1F" stroke="{K}" stroke-width="1"/>')
            o.append(T(X(p["deger"]),28,p["ad"],s=12,w=' font-weight="bold"'))
        return '<svg viewBox="0 0 300 68">'+"".join(o)+"</svg>"
    if t=="carklar":  # yan yana iki eş dilimli, yazılı çark
        C=g["carklar"]; assert len(C)==2; o=[]
        for j,Y in enumerate(C):
            n=len(Y); a=360/n; cx=75+150*j; assert 2<=n<=10
            o+=[dilim(cx,88,58,(i-.5)*a,(i+.5)*a,[R[3],"none"][i%2] if n%2==0 else "none") for i in range(n)]
            o.append(f'<polygon points="{cx-6},16 {cx+6},16 {cx},32" fill="{K}"/>')
            for i,y in enumerate(Y): w=math.radians(i*a); o.append(T(round(cx+39*math.sin(w),1),round(92-39*math.cos(w),1),str(y),"middle",13))
            o.append(T(cx,12,g.get("ad",["1. çark","2. çark"])[j],s=11,w=' font-weight="bold"'))
        return '<svg viewBox="0 0 300 152">'+"".join(o)+"</svg>"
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
    if t=="noktalar":
        # iki-üç nokta grafiği alt alta, ortak eksen
        a,b,ad=g["min"],g["max"],g.get("adim",1); G=g["gruplar"]; X=lambda v:58+232*(v-a)/(b-a); o=[]; y=12
        if len(G)>3: raise ValueError("noktalar: en çok 3 grup")
        for r in G:
            mx=max(r["adet"].values()); yb=y+mx*10+6
            for k,n in r["adet"].items():
                v=float(k)
                if not a<=v<=b: raise ValueError("noktalar: değer eksen dışında")
                for i in range(n): o.append(f'<circle cx="{f(X(v))}" cy="{f(yb-7-i*10)}" r="3.8" fill="{R[0]}" stroke="none"/>')
            o+=[L(50,yb,298,yb),T(4,yb-4,r["ad"],"start",10,' font-weight="bold"')]
            v=a
            while v<=b+1e-9: o+=[L(X(v),yb-2,X(v),yb+3,w=1),T(X(v),yb+13,f(v).replace(".",","),s=9)]; v+=ad
            y=yb+24
        if g.get("baslik"): o.append(T(174,y+2,g["baslik"],s=10)); y+=12
        return f'<svg viewBox="0 0 304 {f(y-4)}">'+"".join(o)+"</svg>"
    if t=="histogram":
        # sinir: eşit aralıklı grup sınırları (n+1), siklik: n değer; goster: sütun üstünde sayı; xad/yad
        S=g["sinir"]; F=g["siklik"]; n=len(F); g_=g.get("goster",True)
        if len(S)!=n+1 or len({round(S[i+1]-S[i],6) for i in range(n)})!=1: raise ValueError("histogram: sınırlar eşit aralıklı ve sıklıktan bir fazla olmalı")
        if not 3<=n<=8: raise ValueError("histogram: 3-8 grup")
        mx=max(v for v in F if v is not None); ad=g.get("adim",1 if mx<=8 else 2); ust=math.ceil(mx/ad)*ad; yb=140; yt=26; o=[]
        Y=lambda v:yb-(yb-yt)*v/ust; X=lambda i:38+250*i/n
        if not g_ and any(v is not None and v%ad for v in F): raise ValueError("histogram: goster false ise sıklık adımın katı olmalı")
        v=0
        while v<=ust:
            if v: o.append(L(34,Y(v),288,Y(v),"#9AA3C7",0.6,' stroke-dasharray="3 3"'))
            o.append(T(31,Y(v)+3,v,"end",9)); v+=ad
        for i,v in enumerate(F):
            if v is None: o.append(T((X(i)+X(i+1))/2,yb-8,"?",s=13,w=' font-weight="bold"')); continue
            if v: o.append(f'<rect x="{f(X(i))}" y="{f(Y(v))}" width="{f(250/n)}" height="{f(yb-Y(v))}" fill="{R[0]}" stroke="{K}" stroke-width="1"/>')
            if g_: o.append(T((X(i)+X(i+1))/2,Y(v)-3,v,s=10))
        o+=[L(34,yb,294,yb),L(34,yb,34,yt-6)]
        for i,v in enumerate(S): o+=[L(X(i),yb,X(i),yb+4,w=1),T(X(i),yb+14,f(v).replace(".",","),s=10)]
        o+=[T(163,yb+28,g.get("xad",""),s=10),T(4,11,g.get("yad","Sıklık"),"start",10)]
        return '<svg viewBox="0 0 300 172">'+"".join(o)+"</svg>"
    if t=="kutu":
        # kutular: [{"ad":"A","deger":[enk,Ç1,ortanca,Ç3,enb]}]; goster: beş sayıyı kutunun üstüne yazar
        a,b,ad=g["min"],g["max"],g["adim"]; G=g["kutular"]; X=lambda v:58+232*(v-a)/(b-a); o=[]; y=8; gs=g.get("goster",False)
        if len(G)>3: raise ValueError("kutu: en çok 3 kutu")
        if (b-a)/ad>12: raise ValueError("kutu: en çok 12 bölme")
        alt=8+len(G)*(44 if gs else 32)+4; v=a
        while v<=b+1e-9: o+=[L(X(v),4 if not gs else alt-3,X(v),alt,"#9AA3C7",0.6,' stroke-dasharray="3 3"'),L(X(v),alt,X(v),alt+4,w=1),T(X(v),alt+14,f(v).replace(".",","),s=9)]; v+=ad
        for r in G:
            D=r["deger"]
            if len(D)!=5 or sorted(D)!=list(D) or D[0]<a or D[4]>b: raise ValueError("kutu: 5 sıralı değer, eksen içinde")
            if not gs and any(abs((x-a)/ad*2-round((x-a)/ad*2))>1e-6 for x in D): raise ValueError("kutu: goster false ise değerler bölmede ya da tam ortasında olmalı")
            if gs: y+=12
            m=y+11; h=9
            o+=[L(X(D[0]),m,X(D[1]),m),L(X(D[3]),m,X(D[4]),m),L(X(D[0]),m-5,X(D[0]),m+5),L(X(D[4]),m-5,X(D[4]),m+5)]
            o.append(f'<rect x="{f(X(D[1]))}" y="{f(m-h)}" width="{f(X(D[3])-X(D[1]))}" height="{2*h}" fill="#9AA3C7" stroke="{K}" stroke-width="1.5"/>')
            o+=[L(X(D[2]),m-h,X(D[2]),m+h,"#1E3BD6",3),T(4,m+4,r.get("ad",""),"start",10,' font-weight="bold"')]
            if gs:
                son=-99
                for x in D:
                    if X(x)-son<13: raise ValueError("kutu: sayılar üst üste biniyor, goster false kullan ya da değerleri aç")
                    son=X(x); o.append(T(X(x),m-h-3,f(x).replace(".",","),s=9))
            y+=32
        o.append(L(50,alt,298,alt)); 
        if g.get("xad"): o.append(T(174,alt+27,g["xad"],s=10))
        return f'<svg viewBox="0 0 304 {f(alt+(32 if g.get("xad") else 19))}">'+"".join(o)+"</svg>"
    if t=="nokta":
        a,b,s=g["min"],g["max"],g.get("adim",1); n=(b-a)//s; w=260/max(n,1); mx=max(g["adet"].values()); y=20+mx*11; o=[]
        if g.get("baslik"): o.append(T(150,11,g["baslik"],s=10,w=' font-weight="bold"'))
        o.append(L(8,y,292,y))
        for i in range(n+1):
            v=a+i*s; X=20+i*w; o+=[L(X,y-3,X,y+3,w=1),T(X,y+15,v,s=11)]
            for j in range(g["adet"].get(str(v),0)): o.append(f'<circle cx="{f(X)}" cy="{f(y-9-j*11)}" r="4" fill="#1E3BD6"/>')
        return f'<svg viewBox="0 0 300 {y+22}">'+"".join(o)+"</svg>"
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
    if t=="birim":
        # birim çember: nokta = [{"aci":130,"ad":"P","yazi":"P(a, b)","dik":true,"yari":true}], aci=[[0,130,"α"]] (yönlü yay), teget=true x=1 doğrusu
        R_=78; cx,cy=130,112; e=lambda a,r=R_:(cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a))); o=[]
        o+=[L(14,cy,250,cy,w=1.2),L(cx,212,cx,14,w=1.2),f'<polygon points="256,{cy} 248,{cy-3} 248,{cy+3}" fill="{K}"/>',f'<polygon points="{cx},8 {cx-3},16 {cx+3},16" fill="{K}"/>',T(256,cy-6,"x"),T(cx+9,16,"y")]
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R_}" fill="none" stroke="#1E3BD6" stroke-width="1.8"/>')
        if g.get("eksen",True): o+=[T(cx+R_+4,cy+12,"1","start",10),T(cx-R_-4,cy+12,"\u22121","end",10),T(cx+5,cy-R_-4,"1","start",10),T(cx+5,cy+R_+12,"\u22121","start",10)]
        o.append(T(cx-7,cy+12,"O",s=11))
        for i,(s1,s2,ya) in enumerate(g.get("aci",[])):
            r=20+9*i; a,b=e(s1,r),e(s2,r); d=s2-s1; m=e((s1+s2)/2,r+11)
            o.append(f'<path d="M {f(a[0])} {f(a[1])} A {r} {r} 0 {int(abs(d)>180)} {int(d<0)} {f(b[0])} {f(b[1])}" fill="none" stroke="#FF8A1F" stroke-width="1.8"/>')
            y=math.radians(s2)+(math.pi/2 if d>0 else -math.pi/2); p=[(b[0]+u*math.cos(y+w),b[1]-u*math.sin(y+w)) for u,w in((4,0),(4,2.3),(4,-2.3))]
            o.append(f'<polygon points="{" ".join(f(q[0])+","+f(q[1]) for q in p)}" fill="#FF8A1F"/>'); o.append(T(m[0],m[1]+4,ya,s=12))
        if g.get("teget"): o+=[L(cx+R_,20,cx+R_,205,w=1.2),T(cx+R_+4,204,"x = 1","start",10)]
        for n in g.get("nokta",[]):
            q=e(n["aci"])
            if n.get("yari",True): o.append(L(cx,cy,*q))
            if n.get("dik"): o+=[L(*q,q[0],cy,w=1,d=' stroke-dasharray="4 3"'),L(*q,cx,q[1],w=1,d=' stroke-dasharray="4 3"')]
            if g.get("teget") and n.get("uzat"):
                z=cy-R_*math.tan(math.radians(n["aci"])); assert 20<z<205,"teğet kesişimi pencere dışında"; o+=[L(*q,cx+R_,z,w=1,d=' stroke-dasharray="4 3"'),f'<circle cx="{f(cx+R_)}" cy="{f(z)}" r="2.8" fill="{K}"/>',T(cx+R_+6,z-4,n["uzat"],"start",12,' font-weight="bold"')]
            o.append(f'<circle cx="{f(q[0])}" cy="{f(q[1])}" r="3" fill="{K}"/>'); c_=math.cos(math.radians(n["aci"])); w=e(n["aci"],R_+9)
            o.append(T(w[0],w[1]+(4 if abs(math.sin(math.radians(n["aci"])))<.9 else 0),n.get("yazi",n.get("ad","")),"start" if c_>=0 else "end",12,' font-weight="bold"'))
        return '<svg viewBox="-30 0 330 222">'+"".join(o)+"</svg>"
    if t=="paralel":
        # d // l yatay; kesenler: alt = l üzerindeki x, aci = sağa göre eğim; aralik = uzaklık
        h=g.get("aralik",5); dn=math.radians(g.get("don",0)); N={}; Y={}; H=[0,h]; ks=g["kesen"]; A=[]
        egim=[1/math.tan(math.radians(k["aci"])) for k in ks]; X=lambda i,y:ks[i]["alt"]+y*egim[i]; tas=g.get("tasma",2.2)
        u1=[-tas]*len(ks); u2=[h+tas]*len(ks); kx=[X(i,y) for i in range(len(ks)) for y in H]; so,sa=min(kx)-3,max(kx)+3
        for i in range(len(ks)): N[f"_a{i}"]=[X(i,u1[i]),u1[i]]; N[f"_u{i}"]=[X(i,u2[i]),u2[i]]; N[f"_0{i}"]=[X(i,0),0]; N[f"_1{i}"]=[X(i,h),h]
        for s_,y in(("l",0),("d",h)): N["_s"+s_]=[so,y]; N["_e"+s_]=[sa,y]
        for q in g.get("aci",[]):
            i=q["kesen"]; b=1 if q["dogru"]=="d" else 0; yk,al=(f"_u{i}",f"_a{i}"); sol,sag="_s"+q["dogru"],"_e"+q["dogru"]
            c={"sagust":(sag,yk),"solust":(yk,sol),"solalt":(sol,al),"sagalt":(al,sag)}[q["yer"]]; A.append([f"_{b}{i}",*c,q["yazi"]])
        if g.get("kesisim"):
            i,j=0,1; y=(ks[1]["alt"]-ks[0]["alt"])/(egim[0]-egim[1]); assert -tas<y<h+tas,"kesenler çizim içinde kesişmiyor (y=%.1f)"%y
            q=g["kesisim"]; N["_k"]=[X(0,y),y]; a_=(f"_a{i}",f"_a{j}"); b_=(f"_u{i}",f"_u{j}")
            sl,sr=sorted((0,1),key=lambda i:X(i,y+1)); c={"ust":b_,"alt":a_,"sol":(f"_u{sl}",f"_a{sr}"),"sag":(f"_a{sl}",f"_u{sr}")}[q["yer"]]; A.append(["_k",*c,q["yazi"]])
        yz=[[sa+1.1,h-.25,g.get("adlar",["d","l"])[0]],[sa+1.1,-.25,g.get("adlar",["d","l"])[1]]]+[[X(i,u2[i])+egim[i]*.7+.5,u2[i]+.6,k["ad"]] for i,k in enumerate(ks) if k.get("ad")]
        D=lambda p:[p[0]*math.cos(dn)-p[1]*math.sin(dn),p[0]*math.sin(dn)+p[1]*math.cos(dn)]
        return ciz({"tur":"geo","noktasiz":True,"olcek":g.get("olcek",14),"nokta":{k:D(v) for k,v in N.items()},"ok":[["_sl","_el"],["_sd","_ed"]]+[[f"_a{i}",f"_u{i}"] for i in range(len(ks))],"aci":A,"yazi":[D(p[:2])+[p[2]] for p in yz]})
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
        for m,r_a,r_b,yz in g.get("aci",[]):
            # köşe m, kollar r_a ve r_b; yay ve yazı kendiliğinden; sayısal yazı çizimle 6 dereceden çok ayrılamaz
            q=N[m]; a1,a2=[math.degrees(math.atan2(N[u][1]-q[1],N[u][0]-q[0]))%360 for u in(r_a,r_b)]
            if (a2-a1)%360>180: a1,a2=a2,a1
            w_=(a2-a1)%360; sy=str(yz).replace("°","").replace(",",".")
            if sy.replace(".","",1).isdigit() and str(yz).endswith("°"): assert abs(float(sy)-w_)<=6,"açı yazısı %s, çizimde %.0f derece (köşe %s)"%(yz,w_,m)
            q=P(q); R_=13 if w_>50 else 19; e=lambda t,r:(q[0]+r*math.cos(math.radians(t)),q[1]-r*math.sin(math.radians(t))); A_,B_=e(a1,R_),e(a1+w_,R_)
            o.append(f'<path d="M {f(A_[0])} {f(A_[1])} A {R_} {R_} 0 0 0 {f(B_[0])} {f(B_[1])}" fill="none" stroke="#FF8A1F" stroke-width="1.6"/>')
            c_=e(a1+w_/2,R_+(13 if w_>35 else 18)); o.append(T(c_[0],c_[1]+4,yz,s=11))
        for a,b in g.get("ok",[]):
            p,q=P(N[a]),P(N[b]); n_=math.hypot(q[0]-p[0],q[1]-p[1]); u=((q[0]-p[0])/n_,(q[1]-p[1])/n_); o.append(L(*p,*q))
            for z,y_ in((q,1),(p,-1)): o.append(f'<polygon points="{f(z[0]+7*y_*u[0])},{f(z[1]+7*y_*u[1])} {f(z[0]-3.5*u[1])},{f(z[1]+3.5*u[0])} {f(z[0]+3.5*u[1])},{f(z[1]-3.5*u[0])}" fill="{K}"/>')
        for a,b,c_ in g.get("es",[]):
            p,q=P(N[a]),P(N[b]); n_=math.hypot(q[0]-p[0],q[1]-p[1]); u=((q[0]-p[0])/n_,(q[1]-p[1])/n_)
            for i in range(c_):
                h_=(i-(c_-1)/2)*4; x_,y_=(p[0]+q[0])/2+u[0]*h_,(p[1]+q[1])/2+u[1]*h_; o.append(L(x_-5*u[1],y_+5*u[0],x_+5*u[1],y_-5*u[0],w=1.4))
        cx=sum(xs)/len(xs); cy=sum(ys)/len(ys)
        for ad,p in N.items():
            if g.get("noktasiz") and ad.startswith("_"): continue
            q=P(p); o.append(f'<circle cx="{f(q[0])}" cy="{f(q[1])}" r="2.2" fill="{K}"/>')
            if not ad.startswith("_"): o.append(T(q[0]+(10 if p[0]>=cx else -10),q[1]+(-5 if p[1]>=cy else 14),ad,s=13,w=' font-weight="bold"'))
        for x,y,s in g.get("yazi",[]): o.append(T(*P((x,y)),s,s=11))
        W_=48+(max(xs)-x0)*k; e_=max(0,(260-W_)/2)  # dar şekil telefonda aşırı büyümesin
        return f'<svg viewBox="{f(-e_)} 0 {f(W_+2*e_)} {f(46+(y1-min(ys))*k)}">'+"".join(o)+"</svg>"
    if t=="kod":
        # numaralı algoritma adımları; baştaki her 2 boşluk bir girinti
        S=g["satir"]; assert 2<=len(S)<=10,"kod: 2-10 satır"; o=[]; n=1-(1 if g.get("numarasiz") else 0)
        for i,r in enumerate(S):
            u=len(r)-len(r.lstrip()); assert len(r.strip())*5.6+u*6<=262,"kod satırı uzun (en çok 46 harf): "+r
            y=22+17*i
            if n: o.append(T(22,y,str(i+1)+".","end",10,' font-weight="bold"'))
            o.append(T((28 if n else 12)+u*6,y,r.strip(),"start",11))
        h=17*len(S)+20
        return f'<svg viewBox="0 0 300 {h}"><rect x="2" y="4" width="296" height="{h-8}" rx="6" fill="none" stroke="{R[3]}" stroke-width="1.2"/>'+"".join(o)+"</svg>"
    if t=="akis":
        # kutu: ad -> [tur, yazı, sütun, sıra]; ok: [kaynak, hedef, "Evet"/"Hayır"/"", "sol"/"sag"/""]
        B=g["kutu"]; ns=max(b[2] for b in B.values())+1; assert ns<=2,"akis: en çok 2 sütun"
        assert max(b[3] for b in B.values())<=7,"akis: en çok 8 sıra"
        assert len({(b[2],b[3]) for b in B.values()})==len(B),"akis: iki kutu aynı yerde"
        cx=[150] if ns==1 else [78,226]; bw=(170 if ns==1 else 104); pit=54; o=[]
        Y=lambda b:24+pit*b[3]; hh=lambda b:19 if b[0]=="karar" else 13; ww=lambda b:(bw/2+(4 if ns==2 else 0)) if b[0]=="karar" else (34 if b[0]=="oval" else bw/2)
        for k,(tr,yz,c,r) in B.items():
            b=B[k]; x,y,w,h=cx[c],Y(b),ww(b),hh(b); sin={"karar":bw*.80,"oval":60}.get(tr,bw-8)
            assert len(yz)*5.4<=sin,"akis yazısı sığmıyor (%s): %s"%(tr,yz)
            a=f' fill="none" stroke="{K}" stroke-width="1.4"/>'
            if tr=="oval": o.append(f'<rect x="{f(x-w)}" y="{y-h}" width="{f(2*w)}" height="{2*h}" rx="13"'+a)
            elif tr=="islem": o.append(f'<rect x="{f(x-w)}" y="{y-h}" width="{f(2*w)}" height="{2*h}"'+a)
            elif tr=="giris": o.append(f'<polygon points="{f(x-w+6)},{y-h} {f(x+w+4)},{y-h} {f(x+w-6)},{y+h} {f(x-w-4)},{y+h}"'+a)
            elif tr=="karar": o.append(f'<polygon points="{f(x-w)},{y} {f(x)},{y-h} {f(x+w)},{y} {f(x)},{y+h}"'+a)
            else: raise ValueError("akis kutu türü: "+tr)
            o.append(T(x,y+4,yz,s=10.5 if tr!="karar" else 10))
        def uc(x,y,dx,dy): return f'<polygon points="{f(x)},{f(y)} {f(x-6*dx+3*dy)},{f(y-6*dy+3*dx)} {f(x-6*dx-3*dy)},{f(y-6*dy-3*dx)}" fill="{K}"/>'
        cik={}
        for e in g["ok"]:
            k,m=e[0],e[1]; yz=e[2] if len(e)>2 else ""; yon=e[3] if len(e)>3 else ""; a,b=B[k],B[m]; xa,ya,xb,yb=cx[a[2]],Y(a),cx[b[2]],Y(b)
            if a[0]=="karar": assert yz,"karar çıkışına Evet/Hayır yaz: "+k
            if yon:
                d=-1 if yon=="sol" else 1; assert not(ns==2 and ((d<0 and max(a[2],b[2])==1) or (d>0 and min(a[2],b[2])==0))),"akis: yandan dönüş öbür sütunu keser"
                lx=(12 if d<0 else 288) if ns==2 else 150+d*(118); P=[(xa+d*ww(a),ya),(lx,ya),(lx,yb),(xb+d*(ww(b)+(0)),yb)]; son=(-d,0); ty=(P[0][0]+d*3,ya-4,"end" if d<0 else "start"); yn="yan%d"%d
            elif a[2]==b[2]:
                assert b[3]==a[3]+1,"akis: %s-%s ardışık değil; sol/sag yaz"%(k,m); P=[(xa,ya+hh(a)),(xb,yb-hh(b))]; son=(0,1); ty=(xa+5,ya+hh(a)+9,"start"); yn="alt"
            else:
                d=1 if xb>xa else -1; yn="yan%d"%d
                if a[3]==b[3]: P=[(xa+d*ww(a),ya),(xb-d*ww(b),yb)]; son=(d,0)
                else:
                    s_=1 if yb>ya else -1; P=[(xa+d*ww(a),ya),(xb,ya),(xb,yb-s_*hh(b))]; son=(0,s_)
                    assert not any(q[2]==b[2] and min(a[3],b[3])-(s_<0)*0<=q[3]<=max(a[3],b[3]) and q is not b for q in B.values()),"akis: ok kutunun üstünden geçer %s-%s"%(k,m)
                ty=(P[0][0]+d*2,ya-5,"start" if d>0 else "end")
            assert (k,yn) not in cik,"akis: %s kutusundan aynı yönde iki ok"%k
            cik[k,yn]=1
            o.append(f'<polyline points="{" ".join(f(p)+","+f(q) for p,q in P)}" fill="none" stroke="{K}" stroke-width="1.2"/>'); o.append(uc(*P[-1],*son))
            if yz: o.append(T(ty[0],ty[1],yz,ty[2],9,' font-weight="bold"'))
        return f'<svg viewBox="0 0 300 {24+pit*max(b[3] for b in B.values())+24}">'+"".join(o)+"</svg>"
    if t=="cizge":
        # nokta: ad -> [x,y] (0-18 x 0-11), kenar: [["A","B",5],...] (sayı isteğe bağlı)
        N=g["nokta"]; xs=[p[0] for p in N.values()]; ys=[p[1] for p in N.values()]; u=min(250/((max(xs)-min(xs)) or 1),180/((max(ys)-min(ys)) or 1),26)
        gen=(max(xs)-min(xs))*u; yuk=(max(ys)-min(ys))*u; C={k:(150-gen/2+(p[0]-min(xs))*u,18+yuk-(p[1]-min(ys))*u) for k,p in N.items()}; r=11; o=[]; seg=[]
        uz=lambda p,a,b:(lambda q:math.hypot(p[0]-a[0]-q*(b[0]-a[0]),p[1]-a[1]-q*(b[1]-a[1])))(max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2))))
        for a in C:
            for b in C: assert a==b or math.dist(C[a],C[b])>40,"çizge: %s-%s çok yakın"%(a,b)
        assert len({frozenset(e[:2]) for e in g["kenar"]})==len(g["kenar"]),"çizge: yinelenen kenar"
        for e in g["kenar"]:
            a,b=C[e[0]],C[e[1]]; m=math.dist(a,b); dx,dy=(b[0]-a[0])/m,(b[1]-a[1])/m; seg.append((a,b))
            for k in C: assert k in e[:2] or uz(C[k],a,b)>r+3,"çizge: %s-%s kenarı %s düğümünden geçiyor"%(e[0],e[1],k)
            q0,q1=(a[0]+dx*r,a[1]+dy*r),(b[0]-dx*r,b[1]-dy*r)
            if g.get("yonlu"): o.append(L(*q0,*q1,w=1.4)); o.append(f'<polygon points="{f(q1[0])},{f(q1[1])} {f(q1[0]-7*dx+3.5*dy)},{f(q1[1]-7*dy-3.5*dx)} {f(q1[0]-7*dx-3.5*dy)},{f(q1[1]-7*dy+3.5*dx)}" fill="{K}"/>')
            else: o.append(L(*q0,*q1,w=1.4))
        yer=[]
        for e,(a,b) in zip(g["kenar"],seg):
            if len(e)<3: continue
            m=math.dist(a,b); n=((b[1]-a[1])/m,-(b[0]-a[0])/m); en=None
            for q in(.5,.42,.58,.34,.66,.28,.72):
                for s_ in(1,-1):
                    p=(a[0]+q*(b[0]-a[0])+s_*9*n[0],a[1]+q*(b[1]-a[1])+s_*9*n[1])
                    d=min([uz(p,*z) for z in seg if z!=(a,b)]+[math.dist(p,c)-r+1 for c in C.values()]+[math.dist(p,z)/2 for z in yer]+[30])
                    if en is None or d>en[0]+(0 if q==.5 else 1.5): en=(d,p)
            assert en[0]>=8,"çizge: %s-%s sayısı sığmıyor, noktaları aç"%(e[0],e[1]); yer.append(en[1]); o.append(T(en[1][0],en[1][1]+4,e[2],s=11.5,w=' font-weight="bold"'))
        for k,(x,y) in C.items():
            assert len(k)<=2,"çizge düğüm adı en çok 2 harf"; o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="none" stroke="{R[0]}" stroke-width="1.8"/>'+T(x,y+4,k,s=11,w=' font-weight="bold"'))
        return f'<svg viewBox="0 0 300 {f(yuk+36)}">'+"".join(o)+"</svg>"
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
            g["_r"]=list(range(len(g["cizgi"]))); son_=len(g["cizgi"])
            for i_,q in enumerate(g["egri"]): e_=egri(q,a,b,c,d,max(30 if "tan" in q["f"] else 55,(120 if g.get("izgara",True) else 200)//len(g["egri"])//(2 if "tan" in q["f"] else 1))); g["cizgi"]+=e_; g["_r"]+=[son_+i_]*len(e_)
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
            for cz in g.get("cizgi",[])+g.get("kesik",[]):
                for p,q in zip(cz,cz[1:]):
                    if p[0]<=v+.02*(b-a) and q[0]>=v-.02*(b-a) and min(p[1],q[1])<=.02*(d-c) and max(p[1],q[1])>=-.02*(d-c) and p[1]!=q[1]: return -3 if q[1]<p[1] else 3
            return 0
        for v,m in g.get("xyazi",[]): o+=[L(X(v),Y(y0)-2.5,X(v),Y(y0)+2.5,w=1),T(X(v)+kay(v),Y(y0)+12,m,s=10,a="middle" if not kay(v) else "end" if kay(v)<0 else "start")]
        for v,m in g.get("yyazi",[]): o+=[L(X(x0)-2.5,Y(v),X(x0)+2.5,Y(v),w=1),T(X(x0)-5,Y(v)+3,m,"end",10)]
        xa=g.get("xad","x"); ya=g.get("yad","y"); o+=[T(X(b)+12,Y(y0)-6 if len(xa)<3 else Y(y0)+24,xa,"start" if len(xa)<3 else "end",11),T(X(x0)+6,Y(d)-6,ya,"start",11)]
        for i,cz in enumerate(g.get("cokgen",[])): o.append(f'<polygon points="{" ".join(f(X(p[0]))+","+f(Y(p[1])) for p in cz)}" fill="none" stroke="{[K,R[1],R[2]][i%3]}" stroke-width="2"/>')
        for i,cz in enumerate(g.get("cizgi",[])): o.append(f'<polyline points="{" ".join(f(X(p[0]))+","+f(Y(p[1])) for p in cz)}" fill="none" stroke="{[R[0],R[1],R[2]][0 if g.get("tekrenk") else (g["_r"][i] if "_r" in g else i)%3]}" stroke-width="2"/>')
        for cz in g.get("kesik",[]): o.append(f'<polyline points="{" ".join(f(X(p[0]))+","+f(Y(p[1])) for p in cz)}" fill="none" stroke="{K}" stroke-width="1" stroke-dasharray="4 3"/>')
        for x,y,ad in g.get("nokta",[]):
            o.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="2.8" fill="{K}"/>')
            if ad: o.append(T(X(x)+5,Y(y)-5,ad,"start",12,' font-weight="bold"'))
        for x,y in g.get("acik",[]): o.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="3" fill="none" stroke="{K}" stroke-width="1.6"/>')
        return f'<svg viewBox="0 0 {f(52+nx*ux+2*pad)} {f(32+ny*uy+(14 if len(xa)>2 else 0))}">'+"".join(o)+"</svg>"
    if t=="agac":  # ağaç şeması: iç içe sözlük; "?" yazısı da olur
        def yap(d): return sum(yap(v) for v in d.values()) if d else 1
        def der(d): return 1+max(der(v) for v in d.values()) if d else 0
        D=g["dal"]; n=yap(D); k=der(D); B=g.get("baslik") or []
        assert 2<=n<=12 and 1<=k<=3,"agac: 2-12 uç, 1-3 aşama"; assert not B or len(B)==k,"agac: her aşamaya bir başlık"
        h=20 if n<=8 else 17; ust=26 if B else 10; dx=88 if k==3 else 112; o=[]
        for i,b in enumerate(B): assert len(b)<=12; o.append(T(34+dx*(i+1),13,b,s=10,w=' font-weight="bold"'))
        def ciz_(d,x,y0,y,kok):
            for ad,v in d.items():
                assert len(str(ad))<=7,"agac: yazı en çok 7 harf"
                m=yap(v); yy=y0+h*m/2; w=6+3.1*len(str(ad)); xx=x+dx
                o.append(L(x+kok,y,xx-w-2,yy,w=1.2)); o.append(T(xx,yy+4,ad,s=11.5)); ciz_(v,xx,y0,yy,w+2); y0+=h*m
        y=ust+h*n/2; o.append(f'<circle cx="34" cy="{f(y)}" r="3" fill="{K}"/>'); ciz_(D,34,ust,y,4)
        return f'<svg viewBox="0 0 {34+dx*k+36} {f(ust+h*n+6)}">'+"".join(o)+"</svg>"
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
    raise ValueError(t)

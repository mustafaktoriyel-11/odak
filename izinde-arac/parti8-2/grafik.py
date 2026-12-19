import math
K="#141B3F"; R=["#1E3BD6","#FF8A1F","#1FA463","#9AA3C7"]
RAD={"mavi":R[0],"turuncu":R[1],"yesil":R[2],"gri":R[3]}
def f(v): return ("%.1f"%v).rstrip("0").rstrip(".")
def T(x,y,t,a="middle",s=10,w=""):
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
        for p in g["noktalar"]:
            o.append(f'<circle cx="{f(X(p["deger"]))}" cy="40" r="3.5" fill="#FF8A1F" stroke="{K}" stroke-width="1"/>')
            o.append(T(X(p["deger"]),28,p["ad"],s=12,w=' font-weight="bold"'))
        return '<svg viewBox="0 0 300 68">'+"".join(o)+"</svg>"
    if t=="cark":
        D=g["dilimler"]; n=len(D); s=360/n
        o=[dilim(80,85,68,i*s,(i+1)*s,RAD[c]) for i,c in enumerate(D)]
        o.append(f'<polygon points="74,4 86,4 80,20" fill="{K}"/>')
        ad={"mavi":"Mavi","turuncu":"Turuncu","yesil":"Yeşil","gri":"Gri"}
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
    raise ValueError(t)

import json,sys,re
sys.path.insert(0,'/home/claude/odak/izinde-arac'); sys.path.insert(0,'/home/claude/parti8/arac')
import dogrula as d, grafik
n=0
def hata(q,m):
    global n; n+=1; print("HATA",q.get("tip"),m)
Q=json.load(open(sys.argv[1]))
for q in Q:
    h=lambda m:hata(q,m)
    for k in("tip","konu","kazanim","zorluk","s","o","a","hata"):
        if k not in q: h("eksik alan "+k)
    d.metin_denetle("s",q["s"],380,h); d.metin_denetle("a",q["a"],380,h)
    if len(q["o"])!=4 or len(set(q["o"]))!=4: h("4 farklı şık olmalı")
    for x in q["o"]: d.metin_denetle("o",x,110,h)
    if len(q["hata"])!=3: h("hata 3 öge olmalı")
    g=q.get("grafik")
    if g:
        try:
            s=grafik.ciz(g); d.svg_denetle(s,h)
            if g["tur"]=="daire" and abs(sum(x["aci"] for x in g["dilimler"])-360)>1e-6: h("açı toplamı 360 değil")
            if g["tur"] in("sutun","cizgi"):
                for r in g["seriler"]:
                    if len(r["degerler"])!=len(g["etiketler"]): h("seri uzunluğu")
                    if not g.get("deger_goster",True) and any(v%g["adim"] for v in r["degerler"]): h("değer adımın katı değil")
        except Exception as e: h("grafik çizilemedi: %r"%e)
    if not re.fullmatch(r"8\.\d+\.1",q["konu"]): h("konu kimliği 8.x.1 olmalı, ad değil")
    if "\\frac" in q["s"]+q["a"]+"".join(q["o"]): h("\\frac yerine \\dfrac")
print(len(Q),"soru,",n,"HATA")

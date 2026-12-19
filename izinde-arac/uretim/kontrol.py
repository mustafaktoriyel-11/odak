import json,sys,re
sys.path.insert(0,'/home/claude/odak/izinde-arac'); sys.path.insert(0,'/home/claude/ort')
import dogrula as d, grafik
n=0
def hata(q,m):
    global n; n+=1; print("HATA",q.get("tip"),m)
Q=json.load(open(sys.argv[1]))
for q in Q:
    h=lambda m:hata(q,m)
    for k in("tip","konu","zorluk","s","o","a","hata"):
        if k not in q: h("eksik alan "+k)
    d.metin_denetle("s",q["s"],380,h); d.metin_denetle("a",q["a"],380,h)
    nsik=4 if q["konu"].split(".")[0] in "5678" else 5
    if len(q["o"])!=nsik or len(set(q["o"]))!=nsik: h("%d farklı şık olmalı"%nsik)
    for x in q["o"]: d.metin_denetle("o",x,110,h)
    if len(q["hata"])!=nsik-1: h("hata sayısı")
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
    if not re.fullmatch(r"\w+\.\d+\.\d+",q["konu"]): h("konu, kimlik olmalı, ad değil")
    if "\\frac" in q["s"]+q["a"]+"".join(q["o"]): h("\\frac yerine \\dfrac")
for q in Q:
    for m in (d.matematik_parcalar(q["s"]+q["a"]) or []):
        if len(re.sub(r"\\[a-zA-Z]+|[{}$^_]","",m))>38 and "=" not in m and "<" not in m: hata(q,"uzun tek formül, parçala: "+m[:40])
print(len(Q),"soru,",n,"HATA")

# Tüm vurgu temalarını :root'taki --m-* değerlerinden yeniden üretir.
import re,colorsys
p='css/uygulama.css'; s=open(p).read()
kok=re.search(r':root\{(--m-[^}]*)\}',s).group(1)
def lin(x): return x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4
def lum(r,g,b): return .2126*lin(r)+.7152*lin(g)+.0722*lin(b)
def kaydir(k,gece):
    def f(r,g,b):
        H,L,S=colorsys.rgb_to_hls(r,g,b);H=(H+k/360)%1
        if gece and 0.45<=L<=0.75: S*=0.72;L=min(L,0.58)
        return colorsys.hls_to_rgb(H,L,S)
    return f
def parlak(hue,sk,tavan,gece):
    def f(r,g,b):
        H,L,S=colorsys.rgb_to_hls(r,g,b);hedef=lum(r,g,b);S2=min(S*sk,tavan if L>0.8 else 1)
        if gece and 0.45<=L<=0.75: S2*=0.62
        lo,hi=0,1
        for _ in range(40):
            m=(lo+hi)/2
            if lum(*colorsys.hls_to_rgb(hue/360,m,S2))<hedef: lo=m
            else: hi=m
        return colorsys.hls_to_rgb(hue/360,lo,S2)
    return f
T=[('html.mf-renk-mor',kaydir(33,0)),('html.mf-gece.mf-renk-mor',kaydir(33,1)),
   ('html.mf-renk-zumrut',parlak(158,.9,.32,0)),
   ('html.mf-renk-bordo',parlak(343,.85,.55,0)),('html.mf-gece.mf-renk-bordo',parlak(343,.85,.55,1))]
s=re.sub(r'html\.(mf-gece\.)?mf-renk-[a-z]+\{--m-[^}]*\}\n','',s)
satirlar=''
for sec,f in T:
    o=[]
    for k,v in re.findall(r'(--m-[0-9a-f]{6}(?:-rgb)?):([^;]+);',kok):
        rgb=[int(x)/255 for x in v.split(',')] if k.endswith('-rgb') else [int(v[i:i+2],16)/255 for i in (1,3,5)]
        c=[round(x*255) for x in f(*rgb)]
        o.append('%s:%d,%d,%d;'%((k,)+tuple(c)) if k.endswith('-rgb') else '%s:#%02X%02X%02X;'%((k,)+tuple(c)))
    satirlar+=sec+'{'+''.join(o)+'}\n'
i=s.index('}\n',s.index(':root{--m-'))+2
s=s[:i]+satirlar+s[i:]; open(p,'w').write(s)
for sec,_ in T: print(sec, re.search(re.escape(sec)+r'\{[^}]*--m-e6eafa:(#\w+)',s).group(1), re.search(re.escape(sec)+r'\{[^}]*--m-1e3bd6:(#\w+)',s).group(1))

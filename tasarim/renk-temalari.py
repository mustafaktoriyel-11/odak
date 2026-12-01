# Vurgu rengi temalarını css/uygulama.css içindeki :root değerlerinden yeniden üretir.
# Depo kökünde çalıştır: python3 tasarim/renk-temalari.py
#  --m-*  canlı vurgu tonları (tüm temalar ezer)
#  --z-*  nötr mavi-griler, gece lacivert zeminleri, gri metinler (yalnız Grafit/Vizon ezer)
import re, colorsys

YOL = 'css/uygulama.css'
s = open(YOL).read()
M = re.search(r':root\{(--m-[^}]*)\}', s).group(1)
Z = re.search(r':root\{(--z-[^}]*)\}', s).group(1)

def lin(x): return x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4
def lum(r, g, b): return .2126*lin(r)+.7152*lin(g)+.0722*lin(b)

def bul(hue, S, hedef):
    """Verilen ton/doygunlukta bağıl parlaklığı `hedef` olan rengi bulur."""
    lo, hi = 0, 1
    for _ in range(40):
        m = (lo+hi)/2
        if lum(*colorsys.hls_to_rgb(hue/360, m, S)) < hedef: lo = m
        else: hi = m
    return colorsys.hls_to_rgb(hue/360, lo, S)

def kaydir(k, gece):            # mor: ton kaydırma
    def f(r, g, b):
        H, L, S = colorsys.rgb_to_hls(r, g, b); H = (H+k/360) % 1
        if gece and 0.45 <= L <= 0.75: S *= 0.72; L = min(L, 0.58)
        return colorsys.hls_to_rgb(H, L, S)
    return f

def parlak(hue, sk, tavan, gece, us=1.0, sabitS=None):   # aynı bağıl parlaklık
    def f(r, g, b):
        H, L, S = colorsys.rgb_to_hls(r, g, b)
        S2 = sabitS if sabitS is not None else min(S*sk, tavan if L > 0.8 else 1)
        if gece and 0.45 <= L <= 0.75: S2 *= 0.62
        l = lum(r, g, b)
        # us<1 (açma) yalnız koyu/orta tonlara: açık zeminler ve çubuklar beyazlaşmasın
        hedef = l + (l**us - l)*max(0, 1-l/0.5) if us < 1 else l**us
        return bul(hue, S2, hedef)
    return f

# (seçici, --m fonksiyonu, --z fonksiyonu ya da None)
T = [
    ('html.mf-renk-mor',              kaydir(33, 0), None),
    ('html.mf-gece.mf-renk-mor',      kaydir(33, 1), None),
    ('html.mf-renk-zumrut',           parlak(158, .9, .32, 0), None),
    ('html.mf-renk-bordo',            parlak(343, .85, .55, 0), None),
    ('html.mf-gece.mf-renk-bordo',    parlak(343, .85, .55, 1), None),
    # Lacivert: mavinin koyu, ağırbaşlı hâli
    ('html.mf-renk-lacivert',         parlak(228, 0, 0, 0, us=1.55, sabitS=.5), None),
    # Petrol mavisi (koyu turkuaz)
    ('html.mf-renk-petrol',           parlak(190, .8, .4, 0), None),
    ('html.mf-gece.mf-renk-petrol',   parlak(190, .8, .4, 1), None),
    # Mürdüm (erik moru): mor ile bordo arası
    ('html.mf-renk-murdum',           parlak(300, .6, .45, 0), None),
    ('html.mf-gece.mf-renk-murdum',   parlak(300, .6, .45, 1), None),
    # Haki: zeytin yeşili
    ('html.mf-renk-haki',             parlak(54, 0, 0, 0, us=.85, sabitS=.3), parlak(60, 0, 0, 0, sabitS=.05)),
    ('html.mf-gece.mf-renk-haki',     parlak(54, 0, 0, 0, us=1.05, sabitS=.3), parlak(60, 0, 0, 0, sabitS=.05)),
    # Grafit: vurgular koyulaştırılmış nötr gri (lum^1.3), zeminler aynı parlaklıkta nötr
    ('html.mf-renk-grafit',           parlak(220, 0, 0, 0, us=1.3, sabitS=.06), parlak(220, 0, 0, 0, sabitS=.04)),
    # Vizon: sıcak gri-kahve vurgu, zeminler sıcak nötr
    ('html.mf-renk-vizon',            parlak(32, 0, 0, 0, us=.6, sabitS=.14), parlak(32, 0, 0, 0, sabitS=.06)),
    # gece: düğme tonları açılmasın (beyaz yazı okunsun)
    ('html.mf-gece.mf-renk-vizon',    parlak(32, 0, 0, 0, us=.9, sabitS=.14), parlak(32, 0, 0, 0, sabitS=.06)),
]

def yaz(kok, f):
    o = []
    for k, v in re.findall(r'(--[mz]-[0-9a-f]{6}(?:-rgb)?):([^;]+);', kok):
        rgb = [int(x)/255 for x in v.split(',')] if k.endswith('-rgb') else [int(v[i:i+2], 16)/255 for i in (1, 3, 5)]
        c = tuple(round(x*255) for x in f(*rgb))
        o.append('%s:%d,%d,%d;' % ((k,)+c) if k.endswith('-rgb') else '%s:#%02X%02X%02X;' % ((k,)+c))
    return ''.join(o)

s = re.sub(r'html\.(mf-gece\.)?mf-renk-[a-z]+\{--[mz]-[^}]*\}\n', '', s)
satir = ''.join(sec+'{'+yaz(M, fm)+(yaz(Z, fz) if fz else '')+'}\n' for sec, fm, fz in T)
i = s.index('}', s.index(':root{--z-'))+1
s = s[:i]+'\n'+satir.rstrip('\n')+s[i:]
open(YOL, 'w').write(s)
for sec, _, _ in T:
    print(sec, *[re.search(re.escape(sec)+r'\{[^}]*--%s:(#\w+)' % t, s).group(1) for t in ('m-1e3bd6', 'm-3d5afe', 'm-dce2ff')])

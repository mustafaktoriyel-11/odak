# Vurgu rengi temalarını css/uygulama.css içindeki :root değerlerinden yeniden üretir.
# Depo kökünde çalıştır: python3 tasarim/renk-temalari.py
#  --m-*  canlı vurgu tonları (tüm temalar ezer)
#  --z-*  nötr mavi-griler, gece lacivert zeminleri, gri metinler (yalnız Grafit/Vizon ezer)
#  --v-*  turuncu eylem rengi ailesi (yalnız ikili temalar ezer): --v-yazi (vurgu üstü yazı),
#         --vy-* (vurgunun metin olarak kullanımı; okunurluk için gündüz koyulaşır, gece açılır)
import re, colorsys

YOL = 'css/uygulama.css'
s = open(YOL).read()
M = re.search(r':root\{(--m-[^}]*)\}', s).group(1)
Z = re.search(r':root\{(--z-[^}]*)\}', s).group(1)
Vk = re.search(r':root\{(--v-yazi[^}]*)\}', s).group(1)   # --v-*, --v-*-rgb, --vy-*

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


# ---- İkili temalar: ana renk mavinin, ikinci renk turuncunun yerine geçer ----
def hls_s(h): return colorsys.rgb_to_hls(*[int(h[i:i+2], 16)/255 for i in (1, 3, 5)])
TABAN_M, TABAN_V = '#1E3BD6', '#FF8A1F'

def ana_renk(hexa, tavan, us_gece=1.0):
    """--m: ton sabit, aynı bağıl parlaklık; üs ve doygunluk çarpanı taban mavi (#1E3BD6) tam `hexa` olacak biçimde çözülür.
    Gece: üs 1 (orta tonlar yumuşar, düğme/bağlantı tonları koyu zeminde okunur kalır)."""
    H, L, S = hls_s(hexa); Hb, Lb, Sb = hls_s(TABAN_M)
    rgb = [int(hexa[i:i+2], 16)/255 for i in (1, 3, 5)]
    rb = [int(TABAN_M[i:i+2], 16)/255 for i in (1, 3, 5)]
    # lum(taban)**us = lum(hedef)  (parlaklık üzerinde ikili bölme)
    lo, hi = 0.2, 4.0
    for _ in range(60):
        m = (lo+hi)/2
        if lum(*rb)**m > lum(*rgb): lo = m
        else: hi = m
    us = (lo+hi)/2
    sk = S/Sb                       # taban doygunluğu hedefe oturur
    def mk(gece):
        if S < 1e-6: return parlak(0, 0, 0, gece, us=1.0 if gece else us, sabitS=0)
        return parlak(H*360, sk, tavan, gece, us=1.0 if gece else us)
    return mk(0), mk(1)

def vurgu(hexa, mono=None):
    """--v: turuncu ailesi için hedef vurgu. (h,l,s) -> H'=hedef ton, S'=min(1, s*st/sb), L'=l+(lt-lb)*w
    (açık tonlar açık kalsın: w=(1-l)/(1-lb)). mono='gunduz'/'gece': nötr gri aile."""
    ht, lt, st = hls_s(hexa); hb, lb, sb = hls_s(TABAN_V)
    def f(r, g, b):
        h, l, s = colorsys.rgb_to_hls(r, g, b)
        if mono == 'gunduz':
            L2 = lt*l/lb if l <= lb else lt+(l-lb)*(1-lt)/(1-lb)
            return colorsys.hls_to_rgb(0, L2, 0)
        if mono == 'gece':
            L2 = 1-(lb-l)*1.3 if l <= lb else 1-(l-lb)*.25
            return colorsys.hls_to_rgb(0, max(0, min(1, L2)), 0)
        w = 1 if l <= lb else (1-l)/(1-lb)
        return colorsys.hls_to_rgb(ht, max(0, min(1, l+(lt-lb)*w)), min(1, s*st/sb))
    return f

def kontrast(a, b):
    la, lb = sorted((lum(*a), lum(*b)), reverse=True); return (la+.05)/(lb+.05)

def metin_vurgu(f, gece):
    """--vy: vurgunun metin rengi. Gündüz: beyaza karşı kontrast >= 3 olana dek koyulaştır; gece: #141B3F'e karşı >= 4.5 olana dek aç."""
    zem, esik = ((20/255, 27/255, 63/255), 4.5) if gece else ((1, 1, 1), 3.0)
    def g(r, gg, b):
        c = tuple(round(x*255)/255 for x in f(r, gg, b))
        h, l, s = colorsys.rgb_to_hls(*c); adim = .005 if gece else -.005
        while kontrast(c, zem) < esik and 0 < l < 1:
            l += adim; c = tuple(round(x*255)/255 for x in colorsys.hls_to_rgb(h, l, s))
        return c
    return g

# (seçici, --m fonksiyonu, --z fonksiyonu ya da None, --v ayarı ya da None)
#  --v ayarı: (--v fonksiyonu, --v-yazi, --vy gündüz mü/gece mi); eski temalarda yok (varsayılan turuncu kalır)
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

def yaz_v(f, fy, yazi):
    """--v-yazi, --v-*, --v-*-rgb (fonksiyon f) ve --vy-* (fonksiyon fy)."""
    o = ['--v-yazi:%s;' % yazi.upper()]
    for k, v in re.findall(r'(--vy?-[0-9a-f]{6}(?:-rgb)?):([^;]+);', Vk):
        rgb = [int(x)/255 for x in v.split(',')] if k.endswith('-rgb') else [int(v[i:i+2], 16)/255 for i in (1, 3, 5)]
        c = tuple(round(x*255) for x in (fy if k.startswith('--vy-') else f)(*rgb))
        o.append('%s:%d,%d,%d;' % ((k,)+c) if k.endswith('-rgb') else '%s:#%02X%02X%02X;' % ((k,)+c))
    return ''.join(o)

# İkili temalar (renklerle anılır): ad -> (ana, ikinci, --v-yazi gündüz, gece, ana tavan, --z gündüz, --z gece)
#  sk: koyu kızıl + altın sarısı;  sl: lacivert + limon sarısı;  sb: siyah/beyaz (tek renk);  bm: koyu kırmızı (bordo) + gök mavisi
IKILI = [
    ('sk', '#A90432', '#FDB912', '#5C0019', '#5C0019', .55, None, None),
    ('sl', '#163962', '#FFED00', '#163962', '#163962', .5, None, None),
    ('sb', '#151515', None,      '#FFFFFF', '#151515', 0,  parlak(220, 0, 0, 0, sabitS=.04), parlak(220, 0, 0, 0, sabitS=.02)),
    ('bm', '#902F2F', '#4FBFF0', '#4A1414', '#4A1414', .5, None, None),
]
IKILI_SATIR = []   # (seçici, m fn, z fn, v bilgisi)
for ad, ana, ikinci, yz_g, yz_n, tavan, z_g, z_n in IKILI:
    mg, mn = ana_renk(ana, tavan)
    fg = vurgu('#151515', 'gunduz') if ikinci is None else vurgu(ikinci)   # tek renk: gündüz #151515 + gri aile
    fn = vurgu('#FFFFFF', 'gece') if ikinci is None else fg                 # gece: beyaz + açık gri aile
    IKILI_SATIR.append(('html.mf-renk-'+ad, mg, z_g, (fg, metin_vurgu(fg, 0), yz_g)))
    IKILI_SATIR.append(('html.mf-gece.mf-renk-'+ad, mn, z_n, (fn, metin_vurgu(fn, 1), yz_n)))

s = re.sub(r'html\.(mf-gece\.)?mf-renk-[a-z]+\{--[mz]-[^}]*\}\n', '', s)
satir = ''.join(sec+'{'+yaz(M, fm)+(yaz(Z, fz) if fz else '')+'}\n' for sec, fm, fz in T)
satir += ''.join(sec+'{'+yaz(M, fm)+(yaz(Z, fz) if fz else '')+yaz_v(*v)+'}\n' for sec, fm, fz, v in IKILI_SATIR)
i = s.index('}', s.index(':root{--v-yazi'))+1
s = s[:i]+'\n'+satir.rstrip('\n')+s[i:]
open(YOL, 'w').write(s)
for sec, *_ in T+IKILI_SATIR:
    print(sec, *[re.search(re.escape(sec)+r'\{[^}]*--%s:(#\w+)' % t, s).group(1) for t in ('m-1e3bd6', 'm-3d5afe', 'm-dce2ff')],
          *(re.search(re.escape(sec)+r'\{[^}]*--%s:(#\w+)' % t, s).group(1) for t in ('v-ff8a1f',) if '--v-ff8a1f' in re.search(re.escape(sec)+r'\{[^}]*\}', s).group(0)))

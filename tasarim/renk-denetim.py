# Renk paletini denetler: okunurluk (WCAG kontrast), birbirinden ayırt edilebilirlik ve turuncudan uzaklık (CIEDE2000).
# Depo kökünde çalıştır: python3 tasarim/renk-denetim.py
import re, math

s = open('css/uygulama.css').read()
kok = dict(re.findall(r'--m-([0-9a-f]{6}):(#\w+);', re.search(r':root\{(--m-[^}]*)\}', s).group(1)))
temalar = {'mavi': (kok, kok)}
for ad in re.findall(r'html\.mf-renk-([a-z]+)\{', s):
    g = dict(re.findall(r'--m-([0-9a-f]{6}):(#\w+);', re.search(r'html\.mf-renk-%s\{([^}]*)\}' % ad, s).group(1)))
    gm = re.search(r'html\.mf-gece\.mf-renk-%s\{([^}]*)\}' % ad, s)
    gc = dict(g, **dict(re.findall(r'--m-([0-9a-f]{6}):(#\w+);', gm.group(1)))) if gm else g
    temalar[ad] = (g, gc)

def rgb(h): return [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
def lin(x): return x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4
def lum(h): r, g, b = map(lin, rgb(h)); return .2126*r+.7152*g+.0722*b
def kontrast(a, b): la, lb = sorted((lum(a), lum(b)), reverse=True); return (la+.05)/(lb+.05)
def lab(h):
    r, g, b = map(lin, rgb(h))
    x = (r*.4124+g*.3576+b*.1805)/.95047; y = r*.2126+g*.7152+b*.0722; z = (r*.0193+g*.1192+b*.9505)/1.08883
    f = lambda t: t**(1/3) if t > .008856 else 7.787*t+16/116
    return 116*f(y)-16, 500*(f(x)-f(y)), 200*(f(y)-f(z))
def de2000(h1, h2):
    L1, a1, b1 = lab(h1); L2, a2, b2 = lab(h2)
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2); Cm = (C1+C2)/2
    G = .5*(1-math.sqrt(Cm**7/(Cm**7+25**7))); a1p, a2p = a1*(1+G), a2*(1+G)
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360; h2p = math.degrees(math.atan2(b2, a2p)) % 360
    dL, dC = L2-L1, C2p-C1p
    dh = 0 if C1p*C2p == 0 else (h2p-h1p if abs(h2p-h1p) <= 180 else h2p-h1p-360 if h2p > h1p else h2p-h1p+360)
    dH = 2*math.sqrt(C1p*C2p)*math.sin(math.radians(dh/2))
    Lm, Cmp = (L1+L2)/2, (C1p+C2p)/2
    hm = h1p+h2p if C1p*C2p == 0 else ((h1p+h2p)/2 if abs(h1p-h2p) <= 180 else (h1p+h2p+360)/2 if h1p+h2p < 360 else (h1p+h2p-360)/2)
    T = 1-.17*math.cos(math.radians(hm-30))+.24*math.cos(math.radians(2*hm))+.32*math.cos(math.radians(3*hm+6))-.2*math.cos(math.radians(4*hm-63))
    SL = 1+.015*(Lm-50)**2/math.sqrt(20+(Lm-50)**2); SC = 1+.045*Cmp; SH = 1+.015*Cmp*T
    RT = -2*math.sqrt(Cmp**7/(Cmp**7+25**7))*math.sin(math.radians(60*math.exp(-((hm-275)/25)**2)))
    return math.sqrt((dL/SL)**2+(dC/SC)**2+(dH/SH)**2+RT*(dC/SC)*(dH/SH))

TUR, BEYAZ, GECE_ZEMIN = '#FF8A1F', '#FFFFFF', '#1A2142'
print('%-9s %-8s %6s %6s %6s %6s %7s' % ('renk', 'ana', 'düğme', 'bağl.', 'gece-d', 'gece-y', 'turuncu'))
sorun = []
for ad, (g, gc) in temalar.items():
    ana, gd, gy = g['1e3bd6'], gc['3d5afe'], gc['9fb2ff']
    k1, k2, k3, k4 = kontrast(ana, BEYAZ), kontrast(ana, '#FAFBFF'), kontrast(gd, BEYAZ), kontrast(gy, GECE_ZEMIN)
    dt = de2000(ana, TUR)
    print('%-9s %-8s %6.2f %6.2f %6.2f %6.2f %7.1f' % (ad, ana, k1, k2, k3, k4, dt))
    for ad2, deg, esik in (('düğme beyaz yazı', k1, 4.5), ('bağlantı yazısı', k2, 4.5), ('gece düğme', k3, 4.5), ('gece açık yazı', k4, 4.5), ('turuncu farkı', dt, 20)):
        if deg < esik: sorun.append('%s: %s %.2f (eşik %s)' % (ad, ad2, deg, esik))
print('\nBirbirine en yakın çiftler (ΔE2000; <15 karışabilir):')
ad = list(temalar); ciftler = sorted((de2000(temalar[a][0]['1e3bd6'], temalar[b][0]['1e3bd6']), a, b) for i, a in enumerate(ad) for b in ad[i+1:])
for d, a, b in ciftler[:8]: print('  %-9s %-9s %5.1f' % (a, b, d))
for d, a, b in ciftler:
    if d < 15: sorun.append('%s ~ %s karışabilir (ΔE %.1f)' % (a, b, d))
print('\nSorunlar:' if sorun else '\nSorun yok.'); [print('  -', x) for x in sorun]

# ---- İkili temalar: eylem rengi (--v) denetimi ----
def blok(sec):
    m = re.search(re.escape(sec)+r'\{([^}]*)\}', s)
    return dict(re.findall(r'--([a-z0-9-]+):([^;]+);', m.group(1))) if m else {}
print('\nİkili temalar (eylem rengi --v):')
print('%-4s %-6s %8s %8s %-8s %-8s %9s %9s' % ('tema', 'mod', 'ana', '--v', 'yazı', '--vy', 'yazı/v', 'vy-zemin'))
sorun2 = []
for ad in ('sk', 'sl', 'sb', 'bm'):
    gun = blok('html.mf-renk-'+ad); gec = dict(gun, **blok('html.mf-gece.mf-renk-'+ad))
    for mod, d, zem, esik in (('gündüz', gun, BEYAZ, 3.0), ('gece', gec, '#141B3F', 4.5)):
        ana, v, yz, vy = d['m-1e3bd6'], d['v-ff8a1f'], d['v-yazi'], d['vy-ff8a1f']
        k1, k2 = kontrast(yz, v), kontrast(vy, zem)
        print('%-4s %-6s %8s %8s %-8s %-8s %9.2f %9.2f' % (ad, mod, ana, v, yz, vy, k1, k2))
        if k1 < 4.5: sorun2.append('%s %s: --v-yazi / --v-ff8a1f kontrastı %.2f (<4.5)' % (ad, mod, k1))
        if k2 < esik: sorun2.append('%s %s: --vy-ff8a1f / zemin kontrastı %.2f (<%s)' % (ad, mod, k2, esik))
HEDEF = {'sk': ('#A90432', '#FDB912'), 'sl': ('#163962', '#FFED00'), 'sb': ('#151515', '#151515'), 'bm': ('#902F2F', '#4FBFF0')}
for ad, (m, v) in HEDEF.items():
    g = blok('html.mf-renk-'+ad)
    fark = max(abs(a-b) for a, b in zip([int(g['m-1e3bd6'][i:i+2], 16) for i in (1, 3, 5)], [int(m[i:i+2], 16) for i in (1, 3, 5)]))
    if fark > 3: sorun2.append('%s: ana ton hedeften %d/255 uzak' % (ad, fark))
    if g['v-ff8a1f'].upper() != v: sorun2.append('%s: taban vurgu %s (hedef %s)' % (ad, g['v-ff8a1f'], v))
print('\nİkili tema sorunları:' if sorun2 else '\nİkili temalarda sorun yok.'); [print('  -', x) for x in sorun2]

# Sürüm tek yerden: sw.js SURUM, index.html'deki css/js adreslerinin ?v= eki ve sw.js ön yükleme listesi birlikte değişir.
# Neden: web'de güncellemeden sonraki ilk açılışta yeni HTML ağdan, CSS/JS eski service worker önbelleğinden geliyordu (v358'de biçimsiz ekran).
# Adres sürümle değişince eski service worker yeni adresi önbellekte bulamaz, ağdan alır; HTML ile CSS/JS hep aynı sürümden gelir.
# Kullanım (depo kökünde):
#   python3 tasarim/surum.py          -> SURUM +1 ve her şeyi eşitle (yeni sürüm hazırlarken bunu çalıştır)
#   python3 tasarim/surum.py --esitle -> SURUM aynı kalır, yalnız ?v= ekleri eşitlenir
#   python3 tasarim/surum.py --denetle -> uyumsuzluk varsa hata kodu 1
import re, sys

def oku(y): return open(y, encoding='utf-8').read()
def yaz(y, s): open(y, 'w', encoding='utf-8').write(s)

sw, html = oku('sw.js'), oku('index.html')
m = re.search(r"var SURUM = 'mf-odak-v(\d+)';", sw)
if not m: sys.exit('sw.js içinde SURUM bulunamadı')
n = int(m.group(1))
kip = sys.argv[1] if len(sys.argv) > 1 else ''

# index.html: yerel css/ ve js/ dosyaları (lib/ ve dış adresler hariç)
HTML_RE = re.compile(r'''((?:href|src)=")((?:css|js)/[^"?]+\.(?:css|js))(?:\?v=\d+)?(")''')
# sw.js ön yükleme listesi: './css/…' ve './js/…'
SW_RE = re.compile(r"('\./)((?:css|js)/[^'?]+\.(?:css|js))(?:\?v=\d+)?(')")

if kip == '--denetle':
    hata = []
    h = [a + b for a, b in re.findall(r'''(?:href|src)="((?:css|js)/[^"?]+\.(?:css|js))(\?v=\d+)?"''', html)]
    s = [a + b for a, b in re.findall(r"'\./((?:css|js)/[^'?]+\.(?:css|js))(\?v=\d+)?'", sw)]
    for x in h + s:
        if not x.endswith('?v=%d' % n): hata.append(x)
    eksik = [x for x in h if x not in s]
    if hata: print('Sürümü uymayan adresler (SURUM %d):' % n, *hata, sep='\n  ')
    if eksik: print('index.html’de olup sw.js ön yüklemesinde olmayan:', *eksik, sep='\n  ')
    sys.exit(1 if hata or eksik else 0)

if kip != '--esitle':
    n += 1
    sw = sw.replace(m.group(0), "var SURUM = 'mf-odak-v%d';" % n)
ek = '?v=%d' % n
html = HTML_RE.sub(lambda r: r.group(1) + r.group(2) + ek + r.group(3), html)
sw = SW_RE.sub(lambda r: r.group(1) + r.group(2) + ek + r.group(3), sw)
yaz('sw.js', sw); yaz('index.html', html)
print('SURUM mf-odak-v%d; index.html ve sw.js adresleri ?v=%d' % (n, n))

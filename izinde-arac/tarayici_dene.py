# Adım 0 tarayıcı denemesi. Önce: /tmp/eski = main kopyası, /tmp/site = dal kopyası + yayinla.py çıktısı, /tmp/v28 = yayinla.py 2026-12-28 --yaz --cikti /tmp/v28
import json,threading,http.server,functools,datetime
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def srv(d,p):
    h=http.server.ThreadingHTTPServer(('127.0.0.1',p),functools.partial(H,directory=d)); threading.Thread(target=h.serve_forever,daemon=True).start()
srv('/tmp/site',8101); srv('/tmp/eski',8102)
B={}
for s in ['5','6','7','8','9','10','11','12','Mezun']:
    for q in json.load(open(f'/tmp/v28/sorular-{s}.json'))['sorular']: B[q['id']]=q
with sync_playwright() as p:
    b=p.chromium.launch()
    def ac(port,s,gun,kayit=None,native=None,ctx=None):
        c=ctx or b.new_context(viewport={'width':412,'height':915},service_workers='block',timezone_id='Europe/Istanbul')
        pg=c.new_page(); hat=[]; pg.on('pageerror',lambda e:hat.append(str(e)))
        pg.clock.install(time=datetime.datetime.fromisoformat(gun+'T10:00:00+03:00'))
        pg.add_init_script("if(!localStorage.getItem('_k')){localStorage.setItem('_k','1');localStorage.setItem('mf-sinif',JSON.stringify({sinif:%s,alan:''}));%s}"%(json.dumps(s),"localStorage.setItem('mf-izinde',%s);"%json.dumps(json.dumps(kayit)) if kayit else ''))
        if native: pg.add_init_script("window.Capacitor={platform:'android',isNativePlatform:function(){return true},Plugins:{}};")
        pg.goto(f'http://127.0.0.1:{port}/index.html#mantik'); pg.clock.run_for(8000); pg.wait_for_timeout(700)
        return c,pg,hat
    kotu=0
    for s in ['5','6','7','8','9','10','11','12','Mezun']:
        for gun in ('2026-12-28','2027-01-13','2027-01-29'):
            c,pg,hat=ac(8101,s,gun)
            if s=='5' and gun=='2026-12-28': print([x.inner_text()[:40] for x in pg.query_selector_all('#mt-giris button')][:12]); pg.screenshot(path='/tmp/g1.png')
            bt=pg.query_selector('#iz-basla') or pg.query_selector('#mt-giris .mt-btn')
            if not bt: print(s,gun,'BAŞLAT YOK',hat[:2]); kotu+=1; c.close(); continue
            bt.click(); pg.clock.run_for(1500); pg.wait_for_timeout(500)
            ham=svg=0
            for i in range(5):
                ham+=pg.locator('#mt-test .iz-ham, #mt-test .katex-error').count(); svg+=pg.locator('#mt-test .iz-sekil svg').count()
                if i==0 and gun=='2026-12-28' and s in('12','Mezun'): pg.screenshot(path=f'/tmp/u{s}.png',full_page=True)
                pg.locator('.iz-sec').nth(0).click(); pg.clock.run_for(200); pg.locator('#iz-sonraki').click(); pg.clock.run_for(500)
            pg.wait_for_timeout(300); r=json.loads(pg.evaluate("localStorage.getItem('mf-izinde')"))['g'][gun]
            coz=pg.locator('#mt-sonuc .iz-coz').count(); som=gun>'2027-01-24'
            yeni=sum(1 for i in r['ids'] if i in B and B[i].get('ilk')); mn=sum(i not in B for i in r['ids'])
            ok=len(r['ids'])==5 and coz==5 and r.get('bit') and not hat and not ham and mn==0 and all(not B[i].get('ilk') or B[i]['ilk']<=gun for i in r['ids'])
            kotu+=not ok; print('tamam' if ok else 'HATA',s,gun,'yeni parti',yeni,'mantık',mn,'şekil',svg,'sonuç',coz,'doğru',r['d'],'=',sum(B[i]['c']==0 for i in r['ids']),hat[:1],ham)
            c.close()
    # B) kapatılan sorunun bulunduğu eski kayıtlı set hâlâ açılıyor mu
    k={'g':{'2026-12-28':{'s':'9','ids':['9-0007','9-0001','9-0025','9-0002','9-0003'],'cev':[0,1,2,None,None]}},'gor':{'dr':[],'k':0}}
    c,pg,hat=ac(8101,'9','2026-12-28',k); (pg.query_selector('#iz-basla') or pg.query_selector('#mt-giris .mt-btn')).click(); pg.clock.run_for(1500); pg.wait_for_timeout(400)
    print('B kapalı sorulu kayıt:',pg.locator('.iz-test-ust span').inner_text(),hat[:1]); c.close()
    # C) Android: eski uygulama yeni dosyayı almaz; yeni uygulama ikinci açılışta alır
    for ad,port in(('eski uygulama',8102),('yeni uygulama',8101)):
        c=b.new_context(viewport={'width':412,'height':915},service_workers='block',timezone_id='Europe/Istanbul')
        def yol(r):
            f='/tmp/v28/'+r.request.url.split('/veri/izinde/')[-1].split('?')[0]
            import os
            r.fulfill(path=f,headers={'Access-Control-Allow-Origin':'*','Content-Type':'application/json'}) if '/veri/izinde/' in r.request.url and os.path.exists(f) else r.abort()
        c.route('https://odak.mustafaktoriyel.com/**',yol)
        if port==8101:  # uygulama içindeki kopya eski olsun
            c.route('http://127.0.0.1:8101/veri/izinde/**',lambda r:r.fulfill(path='/tmp/eski/veri/izinde/'+r.request.url.split('/veri/izinde/')[-1].split('?')[0]))
        n=[]
        for t in(1,2):
            _,pg,hat=ac(port,'12','2026-12-28',native=True,ctx=c); pg.wait_for_timeout(1500)
            n.append(pg.evaluate("caches.open('mf-veri-uzak').then(c=>c.match('https://odak.mustafaktoriyel.com/veri/izinde/sorular-12.json')).then(r=>r?r.json().then(d=>d.sorular.length):'kopya yok')"))
            bt=pg.query_selector('#iz-basla') or pg.query_selector('#mt-giris .mt-btn')
            if t==2: bt.click(); pg.clock.run_for(1500); pg.wait_for_timeout(500); ids=json.loads(pg.evaluate("localStorage.getItem('mf-izinde')"))['g']['2026-12-28']['ids']
            pg.close()
        print('C',ad,'uzak kopya',n,'yeni soru',sum(1 for i in ids if i in B and B[i].get('ilk')),ids,hat[:1]); c.close()
    print('kötü',kotu); b.close()

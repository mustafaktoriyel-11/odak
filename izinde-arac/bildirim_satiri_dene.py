# v359 §0b-1: Ayarlar > Bildirimler satırı kayboluyor mu? Kullanım: python3 izinde-arac/bildirim_satiri_dene.py <site klasörü> <port>. Düzeltmeden önce 2 ve 3 KAYIP, sonra hepsi GORUNUYOR olmalı.
import threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
PORT=int(sys.argv[2]);h=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(H,directory=sys.argv[1]));threading.Thread(target=h.serve_forever,daemon=True).start()
S="localStorage.setItem('mf-sinif',JSON.stringify({sinif:'11',alan:'SAY'}));if(!localStorage.getItem('mf-bildirim'))localStorage.setItem('mf-bildirim',JSON.stringify({acik:true}));window.__iz='%s';var P=function(v){return function(){return Promise.resolve(v)}},C=function(){return new Promise(function(r){setTimeout(function(){r({display:window.__iz})},%d)})};window.Capacitor={platform:'android',isNativePlatform:function(){return true},getPlatform:function(){return 'android'},Plugins:{LocalNotifications:{checkPermissions:C,requestPermissions:C,cancel:P(),schedule:P(),createChannel:P(),addListener:P()}}};"
G="()=>{var d=document.getElementById('bl-deg'),s=d.parentNode,r=d.getBoundingClientRect(),c=getComputedStyle(s);return {yer:s.parentNode.id||s.parentNode.className,sinif:s.className,satirY:Math.round(s.getBoundingClientRect().height),dugme:Math.round(r.height),op:c.opacity,inert:s.inert}}"
def ayar(pg):
    pg.evaluate("document.getElementById('ay-btn').click()");pg.wait_for_timeout(700);r=pg.evaluate(G);ok=r['satirY']>=44 and r['op']=='1' and not r['inert'] and r['yer']=='ay-bl'
    if ok:
        try:pg.locator('#bl-deg').click(timeout=2000);pg.wait_for_timeout(400);ok=pg.locator('#bl-p').is_visible()
        except Exception as e:ok=False
    return ('GORUNUYOR ve aciliyor' if ok else 'KAYIP'),r
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,HH in((412,915),(1000,700)):
      for gec in(50,1500):
        c=b.new_context(viewport={'width':W,'height':HH},service_workers='block');pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
        pg.add_init_script(S%('granted',gec));pg.goto('http://127.0.0.1:%d/index.html'%PORT);pg.wait_for_timeout(7500)
        print(W,gec,'1 normal acilis:',ayar(pg)[0]);pg.reload();pg.wait_for_timeout(7500)
        pg.locator('#pm-basla').click();pg.wait_for_timeout(2500);pg.reload();pg.wait_for_timeout(8000)
        print(W,gec,'2 sayac calisirken yeniden acildi:',pg.locator('#pm-basla').inner_text())
        pg.locator('#pm-basla').click();pg.wait_for_timeout(1500)
        print('   durdurunca ayarlar:',*ayar(pg),er[:1]);c.close()
      # izin sayac calisirken veriliyor, durunca bakiliyor; sonra izin geri aliniyor
      c=b.new_context(viewport={'width':W,'height':HH},service_workers='block');pg=c.new_page();pg.add_init_script(S%('prompt',50));pg.goto('http://127.0.0.1:%d/index.html'%PORT);pg.wait_for_timeout(7000)
      pg.locator('#pm-basla').click();pg.wait_for_timeout(2000);pg.evaluate("window.__iz='granted';document.dispatchEvent(new Event('visibilitychange'))");pg.wait_for_timeout(1000);pg.locator('#pm-basla').click();pg.wait_for_timeout(1500)
      print(W,'3 izin calisirken verildi:',*ayar(pg))
      pg.reload();pg.evaluate("window.__iz='prompt'");pg.wait_for_timeout(7000);pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))");pg.wait_for_timeout(800);print(W,'4 izin alindi, uyari sayfada:',pg.evaluate(G));c.close()

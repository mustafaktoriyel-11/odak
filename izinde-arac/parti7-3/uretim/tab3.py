import json,sys,subprocess,re; sys.path.insert(0,'/home/claude/ort'); import grafik as g
h='<meta charset=utf8><body style="background:#fff;margin:4px;font:13px sans-serif">'
for a in sys.argv[2:]:
    f,i=a.split(':'); q=json.load(open(f'/home/claude/parti7/yazim/{f}.json'))[int(i)]
    h+=f'<div style="display:inline-block;width:225px;height:300px;vertical-align:top"><b>{a} {q["tip"]}</b><div class=k>'+g.ciz(q['grafik'])+'</div></div>'
h+='<style>.k svg{max-width:215px;max-height:275px;width:215px;height:275px}</style>'
open('/tmp/t.html','w').write(h)
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu',f'--window-size=1400,{20+305*-(-(len(sys.argv)-2)//6)}',f'--screenshot={sys.argv[1]}','file:///tmp/t.html'],capture_output=True)

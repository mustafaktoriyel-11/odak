# şekilleri tek görüntüde toplar: tabaka.py DOSYA CIKTI
import json,sys,subprocess; sys.path.insert(0,'/home/claude/ort'); import grafik as g
H=sys.argv[3] if len(sys.argv)>3 else '165'
Q=json.load(open(sys.argv[1])); n=sum(bool(q.get('grafik')) for q in Q)
open('/tmp/t.html','w').write('<meta charset=utf8><body style="background:#fff;margin:6px;font:13px sans-serif">'+''.join(f'<div style="display:inline-block;width:228px;height:{H}px;overflow:hidden;vertical-align:top"><b>{i} {q["tip"]}</b><div style="width:215px">'+g.ciz(q['grafik'])+'</div></div>' for i,q in enumerate(Q) if q.get('grafik')))
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu',f'--window-size=1400,{20+(int(H)+3)*-(-n//6)}',f'--screenshot={sys.argv[2]}','file:///tmp/t.html'],capture_output=True)

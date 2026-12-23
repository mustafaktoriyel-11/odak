# tipkur.py LISTE.py : tip/*.md üretir (parti11-5 sürümünden; bileşke geçen sorular 11.5.1'e, f+g geçenler 11.5.2'ye sayılır; geometri/istatistik kökleri kısa yazılır)
import json,sys,runpy,re
L=runpy.run_path(sys.argv[1])['L']; R='/home/claude/odak/'; P='/home/claude/parti11/'
Q=[q for s in('11','12','Mezun') for q in json.load(open(R+f'veri/izinde/sorular-{s}.json'))['sorular']]
O=[x for f in('parti11-2','parti11-3','parti11-4','parti11-5') for x in json.load(open(R+f'izinde-arac/{f}/sorular.json'))]
for q in Q:
    if 'circ ' in q['s'].replace('^\\circ',''): q['konu']='11.5.1'
    if re.search(r'f\s*[+-]\s*g|f\\cdot\s*g|frac\{f\}\{g\}|frac fg',q['s']): q['konu']='11.5.2'
for d,(ks,t) in L.items():
    g=[]
    for q in Q:
        k=q['s'][:105 if q['konu'][:4] in('11.1','11.2') else 115 if d=='B' else 190]
        if q['konu'] in ks and k not in g: g.append(k)
    t+='\n## ZATEN VAR (bunlara benzer yazma)\n'+''.join('- '+k+'\n' for k in g)
    t+='\n## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)\n'
    for x in O:
        if x['soru']['id'] in('11-0353','11-0576','11-0671'):
            q=x['soru'];t+=json.dumps(dict(s=q['s'],o=q['o'],dogru=q['o'][q['c']],hata=x['hata'],a=q['a']),ensure_ascii=False)+'\n'
    open(P+f'tip/{d}.md','w').write(t);print(d,len(t),len(g))
open(P+'tip/bicim.md','w').write(open('/home/claude/ort/bicim.md').read())

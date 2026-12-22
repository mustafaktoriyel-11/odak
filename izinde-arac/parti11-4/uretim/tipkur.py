# tipkur.py SINIF LISTE.py : LISTE içinde L={'A':([konular],metin)}; tip/*.md üretir (parti11-3 sürümünden; M.3.1 bileşke ve "circ" geçen sorular 11.5.1'e sayılır)
import json,sys,runpy,re
S=sys.argv[1]; L=runpy.run_path(sys.argv[2])['L']; R='/home/claude/odak/'; P=f'/home/claude/parti{S}/'
Q=[q for s in(S,'12','Mezun') for q in json.load(open(R+f'veri/izinde/sorular-{s}.json'))['sorular']]
O=[x for f in('parti12-1','parti11-2','parti11-3') for x in json.load(open(R+f'izinde-arac/{f}/sorular.json'))]
gor=set()
for q in Q:
    if 'circ ' in q['s'].replace('^\\circ',''): q['konu']='11.5.1'
    if q['konu']=='M.3.6': q['konu']='12.1.3'
for d,(ks,t) in L.items():
    z=[c for m in re.findall(r'\| z ([\d,]+) \|',t) for c in m.split(',')]; g=[]
    for q in Q:
        k=q['s'][:190]
        if q['konu'] in ks and k not in g: g.append(k)
    t+='\n## ZATEN VAR (bunlara benzer yazma)\n'+''.join('- '+k+'\n' for k in g)
    t+='\n## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)\n'
    for x in O:
        if x['soru']['id'] in('12-0150','11-0353','11-0466'):
            q=x['soru'];t+=json.dumps(dict(s=q['s'],o=q['o'],dogru=q['o'][q['c']],hata=x['hata'],a=q['a']),ensure_ascii=False)+'\n'
    open(P+f'tip/{d}.md','w').write(t);print(d,len(z),'soru',{k:z.count(k) for k in'123'},len(t),len(g))
open(P+'tip/bicim.md','w').write(open('/home/claude/ort/bicim.md').read())

import json,re,runpy,collections
P='/home/claude/parti5/';L=runpy.run_path(P+'tip/liste.py')['L']
Q=json.load(open('/home/claude/odak/veri/izinde/sorular-5.json'))['sorular']
O=[x for f in('parti5-2','parti5-3','parti5-4','parti5-5') for x in json.load(open(f'/home/claude/odak/izinde-arac/{f}/sorular.json'))]
far=lambda q:'{,}' in q['s']+''.join(q['o']) or '%' in q['s']+''.join(q['o'])
for d,(ks,t) in L.items():
    z=[c for m in re.findall(r'\| z ([\d,]+) \|',t) for c in m.split(',')]
    e=[q for q in Q if q['konu'] in ks]
    if e: t+='\n## ZATEN VAR (bunlara benzer yazma; ok işaretinden sonrası cevabı)\n'+''.join('- '+q['s'][:170 if q['konu']=='5.1.4' and far(q) else 95].replace('\n',' ')+' => '+q['o'][q['c']][:50]+'\n' for q in e)
    t+='\n## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al)\n'
    for x in O:
        if x['soru']['id'] in('5-0277','5-0371','5-0496','5-0597'):
            q=x['soru'];t+=json.dumps(dict(s=q['s'],o=q['o'],dogru=q['o'][q['c']],hata=x['hata'],a=q['a']),ensure_ascii=False)+'\n'
    open(P+f'tip/{d}.md','w').write(t);print(d,len(z),collections.Counter(z),len(t))

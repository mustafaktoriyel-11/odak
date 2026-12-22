import json,re,runpy,collections
P='/home/claude/parti5/';L=runpy.run_path(P+'tip/liste.py')['L']
Q=json.load(open('/home/claude/odak/veri/izinde/sorular-5.json'))['sorular']
O=[x for f in('parti5-2','parti5-3') for x in json.load(open(f'/home/claude/odak/izinde-arac/{f}/sorular.json'))]
for d,(ks,t) in L.items():
    z=[c for m in re.findall(r'\| z ([\d,]+) \|',t) for c in m.split(',')]
    t+='\n## ZATEN VAR (bunlara benzer yazma; ok işaretinden sonrası cevabı)\n'+''.join('- '+q['s'][:150].replace('\n',' ')+' => '+q['o'][q['c']][:60]+'\n' for q in Q if q['konu'] in ks)
    t+='\n## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al)\n'
    for x in O:
        if x['soru']['id'] in('5-0277','5-0300','5-0331','5-0371'):
            q=x['soru'];t+=json.dumps(dict(s=q['s'],o=q['o'],dogru=q['o'][q['c']],hata=x['hata'],a=q['a']),ensure_ascii=False)+'\n'
    open(P+f'tip/{d}.md','w').write(t);print(d,len(z),collections.Counter(z),len(t))

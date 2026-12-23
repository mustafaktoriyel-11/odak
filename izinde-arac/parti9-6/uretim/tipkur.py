# tipkur.py SINIF LISTE.py : LISTE içinde L={'A':([konular],metin)}; tip/*.md üretir
import json,sys,runpy,glob,re
S=sys.argv[1]; L=runpy.run_path(sys.argv[2])['L']; R='/home/claude/odak/'; P=f'/home/claude/parti{S}/'
Q=json.load(open(R+f'veri/izinde/sorular-{S}.json'))['sorular']
for f in glob.glob(R+f'izinde-arac/parti{S}-*/sorular.json'): Q+=[x['soru'] for x in json.load(open(f))]
Q=list({q['id']:q for q in Q}.values())
SEC=runpy.run_path(sys.argv[2])['SEC']; HR=[x['soru'] for f in glob.glob(R+f'izinde-arac/parti{S}-*/sorular.json') for x in json.load(open(f)) if x.get('harman')]
ES=''.join('- '+q['s'][:105]+'\n' for z,k in(('7','7.9'),('8','8.5')) for q in json.load(open(R+f'veri/izinde/sorular-{z}.json'))['sorular'] if q['konu'].startswith(k))
O=[x for f in('parti9-1',) for x in json.load(open(R+f'izinde-arac/{f}/sorular.json'))]
for d,(ks,t) in L.items():
    n=sum(len(m.split(',')) for m in re.findall(r'\| z ([\d,]+) \|',t)); z=[c for m in re.findall(r'\| z ([\d,]+) \|',t) for c in m.split(',')]
    t+='\n## ZATEN VAR (bunlara benzer yazma)\n'+''.join('- '+q['s'][:170]+'\n' for q in Q if q['konu'] in ks)+(ES if 'SEKIZYEDI' in ks else '')+(''.join('- (harman) '+q['s'][:170]+'\n' for q in HR) if 'harman' in ks else '')
    t+='\n## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)\n'
    for x in O:
        if x['soru']['id'] in SEC:
            q=x['soru'];t+=json.dumps(dict(s=q['s'],o=q['o'],dogru=q['o'][q['c']],hata=x['hata'],a=q['a']),ensure_ascii=False)+'\n'
    open(P+f'tip/{d}.md','w').write(t);print(d,n,'soru',{k:z.count(k) for k in'123'},len(t))
open(P+'tip/bicim.md','w').write(open('/home/claude/ort/bicim.md').read())

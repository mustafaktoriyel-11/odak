# tipkur.py SINIF LISTE.py : LISTE içinde L={'A':([konular],metin)}; tip/*.md üretir
import json,sys,runpy,glob,re
S=sys.argv[1]; L=runpy.run_path(sys.argv[2])['L']; R='/home/claude/odak/'; P=f'/home/claude/parti{S}/'
Q=json.load(open(R+f'veri/izinde/sorular-{S}.json'))['sorular']
for f in glob.glob(R+f'izinde-arac/parti{S}-*/sorular.json'): Q+=[x['soru'] for x in json.load(open(f))]
Q=list({q['id']:q for q in Q}.values())
EK=[q for q in json.load(open(R+'veri/izinde/sorular-Mezun.json'))['sorular'] if q['konu'] in('M.1.25','M.3.8')]; AN=[q for q in json.load(open(R+'veri/izinde/sorular-Mezun.json'))['sorular'] if q['konu'] in('M.2.9','M.4.1')]; OL=[q for q in json.load(open(R+'veri/izinde/sorular-Mezun.json'))['sorular'] if q['konu']=='M.1.26' or (q['konu']=='M.3.8' and 'lasıl' in q['s'])]+[q for q in Q if q['konu']=='10.2.1']; AL=[q for q in json.load(open(R+'veri/izinde/sorular-9.json'))['sorular'] if q['konu']=='9.5.1']  # Mezun sayma ve analitik, 9. sınıf algoritma
SEC=runpy.run_path(sys.argv[2])['SEC']; HR=[x['soru'] for f in glob.glob(R+f'izinde-arac/parti{S}-*/sorular.json') for x in json.load(open(f)) if x.get('harman')]
O=[x for f in('parti10-3','parti10-5','pilot-8') for x in json.load(open(R+f'izinde-arac/{f}/sorular.json'))]
for d,(ks,t) in L.items():
    n=sum(len(m.split(',')) for m in re.findall(r'\| z ([\d,]+) \|',t)); z=[c for m in re.findall(r'\| z ([\d,]+) \|',t) for c in m.split(',')]
    t+='\n## ZATEN VAR (bunlara benzer yazma)\n'+''.join('- '+q['s'][:170]+'\n' for q in Q if q['konu'] in ks)+(''.join('- (harman) '+q['s'][:170]+'\n' for q in HR) if 'harman' in ks else '')+''.join('- (başka konu/sınıf) '+q['s'][:120]+'\n' for k,l in(('10.5.1',EK),('10.6.2',AN),('10.7.1',OL),('10.5.2',AL)) if k in ks for q in l)
    t+='\n## Onaylanan ölçü (düzeyi, dili, hata yazımını örnek al; konusu farklı olabilir)\n'
    for x in O:
        if x['soru']['id'] in SEC:
            q=x['soru'];t+=json.dumps(dict(s=q['s'],o=q['o'],dogru=q['o'][q['c']],hata=x['hata'],a=q['a']),ensure_ascii=False)+'\n'
    open(P+f'tip/{d}.md','w').write(t);print(d,n,'soru',{k:z.count(k) for k in'123'},len(t))
open(P+'tip/bicim.md','w').write(open('/home/claude/ort/bicim.md').read())

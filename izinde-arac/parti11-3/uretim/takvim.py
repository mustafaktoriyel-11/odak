# takvim.py MUFREDAT.json : 11. sınıf konu başlangıç haftalarını Mustafa'nın sırasına çeker. parti11-3 ile BİRLİKTE yayınlanır ("gönder" ister).
# Bu yapılmazsa uygulama 11.3.2'yi 15 Mart'tan, 11.4.*'ü 29 Mart'tan önce açmaz. Bu konularda daha önce soru olmadığı için geçmiş setler değişmez.
import json,sys
Y={'11.3.2':'2027-01-18','11.4.1':'2027-02-08','11.4.2':'2027-02-15','11.4.3':'2027-02-22'}
f=sys.argv[1]; t=open(f,encoding='utf-8').read(); m=json.loads(t); n=0
def gez(o):
    global n
    if isinstance(o,dict):
        if o.get('id') in Y and 'hafta' in o: o['hafta']=Y[o['id']]; n+=1
        for v in o.values(): gez(v)
    elif isinstance(o,list):
        for v in o: gez(v)
gez(m); assert n==4,n
open(f,'w',encoding='utf-8').write(json.dumps(m,ensure_ascii=False,indent=1)+'\n'); print('4 konunun haftası değişti')

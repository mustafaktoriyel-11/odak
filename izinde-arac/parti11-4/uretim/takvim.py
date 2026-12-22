# takvim.py MUFREDAT.json : 11. sınıf konu başlangıç haftalarını Mustafa'nın sırasına çeker. parti11-4 ile BİRLİKTE yayınlanır ("gönder" ister).
# Bu yapılmazsa uygulama 11.4.4'ü 10 Mayıs'tan, 11.5.1'i 17 Mayıs'tan önce açmaz. Bu konularda daha önce soru olmadığı için geçmiş setler değişmez.
import json,sys
Y={'11.4.4':'2027-03-22','11.5.1':'2027-04-05','11.5.2':'2027-05-03'}
f=sys.argv[1]; t=open(f,encoding='utf-8').read(); m=json.loads(t); n=0
def gez(o):
    global n
    if isinstance(o,dict):
        if o.get('id') in Y and 'hafta' in o: o['hafta']=Y[o['id']]; n+=1
        for v in o.values(): gez(v)
    elif isinstance(o,list):
        for v in o: gez(v)
gez(m); assert n==3,n
open(f,'w',encoding='utf-8').write(json.dumps(m,ensure_ascii=False,indent=1)+'\n'); print('3 konunun haftası değişti')

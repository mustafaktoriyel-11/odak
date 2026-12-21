# ic_hafta.py SORULAR.json : 11.3.1'in ÖNERİLEN iç sırası (MEB ünite 281 uygulama sırası + hafta tablosundan TAHMİN).
# YALNIZ Mustafa onaylarsa çalıştır. ilk = bölümün son haftası + 14 gün. hazirla.py yeniden çalışırsa ardından bu da çalışır.
import json,sys,datetime,collections
H={'a':'2027-01-11','b':'2027-02-08','c':'2027-02-15','d':'2027-02-22'}
Q=json.load(open(sys.argv[1]))
for x in Q:
    if x.get('bolum'): x['hafta']=H[x['bolum']]; x['ilk']=max('2027-02-08',(datetime.date.fromisoformat(x['hafta'])+datetime.timedelta(14)).isoformat())
json.dump(Q,open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(sorted(collections.Counter(x['ilk'] for x in Q).items()))

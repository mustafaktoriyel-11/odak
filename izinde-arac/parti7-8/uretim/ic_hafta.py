# hazirla.py'den SONRA: 7.8.4 soruları 21 Haziran 2027'de açılır (Mustafa, 23 Aralık 2026; konu 14-18 Haziran'da işlenir)
import json,sys
f=sys.argv[1]; Q=json.load(open(f))
for x in Q:
    if x['soru']['konu']=='7.8.4': x['ilk']='2027-06-21'
json.dump(Q,open(f,'w'),ensure_ascii=False,indent=1)

# hazirla.py'den SONRA: 5.6.2 14 gün kuralının istisnası, konu 14-18 Haziran'da işlenir, 21 Haziran'da açılır (mufredat.json 5.6.2 hafta 2027-06-07)
import json,sys
D=json.load(open(sys.argv[1]))
for x in D:
    if x['soru']['konu']=='5.6.2': x['ilk']='2027-06-21'
json.dump(D,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)

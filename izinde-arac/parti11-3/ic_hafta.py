# ic_hafta.py SORULAR.json : 11. sınıf 2. dönem haftaları (Mustafa, 22 Aralık 2026 03:13, 03:23): 11.3.2 1. dönemde biter, 11.4.* 8 Şubat'ta başlar.
# Resmî planın saatleri 8 Şubat'a çekildi (8-12 Mart ara tatil): 11.4.1 8-21 Şubat, 11.4.2 15-28 Şubat, 11.4.3 22 Şubat - 26 Mart (TAHMİN).
# 11.4.3 bolum a (grafik, dönüşüm, nitel özellik) 1 Mart haftası, b (işlem özellikleri) 22 Mart haftası. ilk = o hafta + 14 gün, en erken 11 Mart.
# hazirla.py yeniden çalışırsa ardından bu da çalışır.
import json,sys,collections,datetime
H={'11.3.2':'2027-01-18','11.4.1':'2027-02-15','11.4.2':'2027-02-22','a':'2027-03-01','b':'2027-03-22'}
Q=json.load(open(sys.argv[1]))
for x in Q:
    x['hafta']=H[x.get('bolum') or x['soru']['konu']]
    x['ilk']=max('2027-03-11',(datetime.date.fromisoformat(x['hafta'])+datetime.timedelta(14)).isoformat())
json.dump(Q,open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(sorted(collections.Counter(x['ilk'] for x in Q).items()))

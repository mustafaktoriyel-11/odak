# ic_hafta.py SORULAR.json : 11. sınıf 2. dönem 3. parti (8 Nisan - 5 Mayıs 2027). Mustafa'nın sırası (22 Aralık 2026 03:13): 11.4.* 8 Şubat'ta başlar.
# Resmî planın saatleri 8 Şubat'a çekildi (8-12 Mart ara tatil, haftada 6 saat): 11.4.4 22 Mart - 2 Nisan, 11.5.1 5 Nisan - 7 Mayıs, 11.5.2 3-14 Mayıs (TAHMİN).
# 11.5.1 iç sırası da TAHMİN: a (tanım, kural, koşul, ayırma) 5 Nisan, b (nitel özellikler, ters, bağlam) 12 Nisan haftası. ilk = o hafta + 14 gün, en erken 8 Nisan.
# hazirla.py yeniden çalışırsa ardından bu da çalışır.
import json,sys,collections,datetime
H={'11.3.2':'2027-01-18','11.4.1':'2027-02-15','11.4.2':'2027-02-22','11.4.3':'2027-03-22','11.4.4':'2027-03-29','a':'2027-04-05','b':'2027-04-12'}
Q=json.load(open(sys.argv[1]))
for x in Q:
    x['hafta']=H[x['bolum'] if x['soru']['konu']=='11.5.1' else x['soru']['konu']]
    x['ilk']=max('2027-04-08',(datetime.date.fromisoformat(x['hafta'])+datetime.timedelta(14)).isoformat())
json.dump(Q,open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(sorted(collections.Counter(x['ilk'] for x in Q).items()))

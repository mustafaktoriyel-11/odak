# ic_hafta.py SORULAR.json : 11. sınıf 2. dönem 5. (son) parti (3 - 25 Haziran 2027). Bütün konular 24 Mayıs'a kadar açılmıştır; ilk hepsinde 3 Haziran.
# hafta: sorunun en geç işlenen konusunun haftası (parti11-4 ve parti11-5'teki sıra). hazirla.py yeniden çalışırsa ardından bu da çalışır.
import json,sys,collections
Q=json.load(open(sys.argv[1]))
for x in Q:
    k={x['soru']['konu'],*x.get('konular',[])}
    h='2027-05-10' if '11.5.2' in k else '2027-04-12' if '11.5.1' in k else '2027-03-29' if '11.4.4' in k else None
    x['ilk']='2027-06-03'
    if h: x['hafta']=h
    else: x.pop('hafta',None)
json.dump(Q,open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(sorted(collections.Counter(x['ilk'] for x in Q).items()))

# ic_hafta.py SORULAR.json : 11. sınıf 2. dönem 4. parti (6 Mayıs - 2 Haziran 2027). Haftalar parti11-4'teki sıradır (Mustafa 23 Aralık 2026 02:22'de tabloyu görüp "Gönder" dedi).
# 11.5.2 3-14 Mayıs'ta işlenir: ilk = 10 Mayıs haftası + 14 gün = 24 Mayıs. Kalan her konu 6 Mayıs'tan önce işlenmiştir (11.5.1 b: 12 Nisan haftası + 14 gün = 26 Nisan).
# hazirla.py yeniden çalışırsa ardından bu da çalışır.
import json,sys,collections
Q=json.load(open(sys.argv[1]))
for x in Q:
    k={x['soru']['konu'],*x.get('konular',[])}
    x['hafta'],x['ilk']=('2027-05-10','2027-05-24') if '11.5.2' in k else ('2027-04-12' if '11.5.1' in k else '2027-03-29' if '11.4.4' in k else None,'2027-05-06')
    if x['hafta'] is None: del x['hafta']
json.dump(Q,open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(sorted(collections.Counter(x['ilk'] for x in Q).items()))

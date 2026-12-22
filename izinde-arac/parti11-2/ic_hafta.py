# ic_hafta.py SORULAR.json : 11.3.1 aralıkta işlendi (Mustafa, 22 Aralık 2026 02:59); bütün bölümler tek tarihte açılır.
# 11 Ocak = mufredat.json'daki konu başlangıcı (28 Aralık) + 14 gün; uygulama konuyu daha önce açmaz.
# hazirla.py yeniden çalışırsa ardından bu da çalışır.
import json,sys,collections
Q=json.load(open(sys.argv[1]))
for x in Q:
    if x.get('bolum'): x['hafta']='2026-12-28'; x['ilk']='2027-01-11'
json.dump(Q,open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(sorted(collections.Counter(x['ilk'] for x in Q).items()))

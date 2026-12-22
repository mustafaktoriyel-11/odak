# parti5-3: 5.1.3'ün iç haftaları (Mustafa'nın 22 Aralık 2026 02:22'de onayladığı sıra). ilk = hafta + 14 gün. hazirla.py'den SONRA çalıştırılır, yeniden çalıştırılabilir.
import json, os, datetime, collections
Y = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sorular.json")
H = dict(C="2027-02-08", E="2027-02-15", D="2027-02-22", F="2027-03-01")  # tam sayılı-bileşik, denk, ondalık, yüzde
d = json.load(open(Y)); say = collections.Counter()
for x in d:
    q = x["soru"]; k = x["tip"][0]; t = (q["s"] + q["a"] + "".join(q["o"]) + "".join(x["hata"])).lower()
    if k != "F": assert "\\%" not in t and "yüzde" not in t, q["id"]
    if k in "CE": assert "{,}" not in t and "ondalık" not in t, q["id"]
    if k == "C": assert "denk" not in t and "sadeleş" not in t, q["id"]
    x["hafta"] = H[k]; x["ilk"] = (datetime.date.fromisoformat(H[k]) + datetime.timedelta(14)).isoformat(); say[x["ilk"]] += 1
json.dump(d, open(Y, "w"), ensure_ascii=False, indent=1); print(sorted(say.items()))

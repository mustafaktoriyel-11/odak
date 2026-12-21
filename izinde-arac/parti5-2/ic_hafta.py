# 5.1.3'ün iç haftaları (sıra tahmin, Mustafa onayladı: 22 Aralık 2026 02:22). ilk = hafta + 14 gün. Yeniden çalıştırılabilir.
import json, os, re, datetime, collections
Y = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sorular.json")
H = {1: "2027-02-08", 2: "2027-02-15", 3: "2027-02-22", 4: "2027-03-01"}  # tam sayılı-bileşik, denk, ondalık, yüzde
TIP = dict(A1=1, A2=1, A3=1, A4=2, A5=3, A6=3, A7=4, A8=4, A9=4, A10=4)
# Tipinden farklı haftaya giden sorular (çözümü denk kesir / ondalık isteyen ya da istemeyen)
OZEL = {"5-0273": 2, "5-0275": 2, "5-0279": 2, "5-0280": 2, "5-0319": 3, "5-0320": 1, "5-0321": 3}
d = json.load(open(Y)); say = collections.Counter()
for x in d:
    q = x["soru"]
    if q["konu"] != "5.1.3": continue
    k = OZEL.get(q["id"], TIP[x["tip"]]); t = q["s"] + q["a"] + "".join(q["o"])
    if k < 4: assert "\\%" not in t and "yüzde" not in t.lower(), q["id"]
    if k < 3: assert "{,}" not in t and "ondalık" not in t.lower(), q["id"]
    x["hafta"] = H[k]; x["ilk"] = (datetime.date.fromisoformat(H[k]) + datetime.timedelta(14)).isoformat(); say[x["ilk"]] += 1
json.dump(d, open(Y, "w"), ensure_ascii=False, indent=1); print(sorted(say.items()))

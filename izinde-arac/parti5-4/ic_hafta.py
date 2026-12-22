# parti5-4: açılış tarihleri (5.1.4 iç sırası: Mustafa, 22 Aralık 2026, "Sıra doğru"). hazirla.py'den SONRA çalıştırılır, yeniden çalıştırılabilir.
# K eşit payda (1 Mart haftası), Y 0-yarım-1'e yakınlık (15 Mart), D sayı doğrusu (22 Mart), R 5.1.3 tekrarı. ilk >= hafta + 14 gün; boş üç haftaya 28'er dağıtılır.
import json, os, collections, datetime as t
Y = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sorular.json")
H = dict(K=("2027-03-01", "2027-03-22"), Y=("2027-03-15", "2027-03-29"), D=("2027-03-22", "2027-04-05"))
R = ["2027-03-22", "2027-03-29", "2027-03-22", "2027-04-05"]
d = json.load(open(Y)); say = collections.Counter(); r = 0
for x in d:
    q = x["soru"]; k = x["tip"][0]; m = (q["s"] + q["a"] + "".join(q["o"]) + "".join(x["hata"])).lower()
    if k == "R": x["hafta"], x["ilk"] = "2027-03-01", R[r % 4] if r < 24 else ["2027-03-29", "2027-04-05"][r - 24]; r += 1
    else:
        assert "{,}" not in m and "\\%" not in m and "ondalık" not in m and "yüzde" not in m, q["id"]
        if k != "D": assert "sayı doğru" not in m, q["id"]
        x["hafta"], x["ilk"] = H[k]
    assert t.date.fromisoformat(x["ilk"]) - t.date.fromisoformat(x["hafta"]) >= t.timedelta(14); say[x["ilk"]] += 1
json.dump(d, open(Y, "w"), ensure_ascii=False, indent=1); print(sorted(say.items()))

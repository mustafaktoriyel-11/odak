#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Adim 0 verisi: partileri veri/izinde/sorular-*.json'a ekler, program disi eski sorulari kapatir, yeni kurali baslatir.
python3 izinde-arac/yayinla.py YYYY-AA-GG [--yaz] [--cikti KLASOR]
  YYYY-AA-GG: 4+1 kuralinin ve yeni sorularin ilk gunu (ana dala gonderimden en az 3 gun sonra).
  --yaz yoksa yalniz denetler. Yeniden calistirilabilir: yeni tarih verilince ilk/bitis yeniden hesaplanir.
Eski sorular SILINMEZ: bitis alani alir (kayitli setler ve gecmis gunler bozulmaz). min_surum 2: eski uygulama surumleri
ilk/bitis bilmedigi icin yeni dosyayi almaz, telefondaki kopyayla surer."""
import argparse
import datetime
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dogrula  # noqa: E402
import izinde_ortak as ort  # noqa: E402

ARAC = os.path.join(ort.KOK, "izinde-arac")
SOMESTR = ["2027-01-25", "2027-02-07"]


def ar(s, *p):
    """'9', (7, 7), (25, 29) -> {'9-0007', '9-0025', ...}"""
    return {"%s-%04d" % (s, i) for a, b in p for i in range(a, b + 1)}


# Mustafa'nin "Cikart" kararlari (SORU-DEVIR.md 4d): 14 + 7 + 24 + 1 = 46
KAPAT = (ar("9", (7, 7), (25, 29), (96, 103))
         | ar("10", (22, 22), (55, 55), (57, 57), (60, 60), (105, 105), (108, 108), (130, 130))
         | ar("11", (3, 7), (10, 10), (12, 12), (14, 14), (62, 62), (65, 71), (75, 75), (79, 80), (82, 82), (86, 86),
              (89, 89), (19, 19), (103, 103))
         | ar("12", (60, 60)))


def partiler(s):
    y = sorted(glob.glob(os.path.join(ARAC, "parti%s-*" % s, "sorular.json")))
    if s == "8":
        y.insert(0, os.path.join(ARAC, "pilot-8", "sorular.json"))
    return [x for f in y for x in ort.yukle(f)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("baslangic")
    ap.add_argument("--yaz", action="store_true")
    ap.add_argument("--cikti", default=ort.VERI)
    a = ap.parse_args()
    bas = datetime.date.fromisoformat(a.baslangic)
    if (bas - datetime.date.today()).days < 3:
        print("UYARI: baslangic bugunden en az 3 gun sonra olmali (telefon yeni dosyayi sonraki acilista kullanir)")
    assert len(KAPAT) == 46
    muf = ort.mufredat_yukle()
    muf["secim"] = {"baslangic": a.baslangic, "somestr": SOMESTR}
    for k in ort.konular(muf, "8"):
        if k["id"] == "8.11.1":
            k["ad"] = "Dönüşüm geometrisi (öteleme, yansıma)"
    kapali, hata, cikis = 0, 0, {}
    for s in muf["siniflar"]:
        d = ort.yukle(os.path.join(ort.VERI, "sorular-%s.json" % s))
        P = partiler(s)
        yeni = {x["soru"]["id"] for x in P}
        eski = [q for q in d["sorular"] if q["id"] not in yeni]
        for q in eski:
            q.pop("bitis", None)
            if q["id"] in KAPAT:
                q["bitis"] = a.baslangic
                kapali += 1
        for x in sorted(P, key=lambda x: x["soru"]["id"]):
            q = dict(x["soru"])
            if x.get("grup"):  # Mezun: her gun dort siniftan birer soru
                q["ilk"] = q["gun"] = (bas + datetime.timedelta(days=x["grup"] - 1)).isoformat()
            else:
                q["ilk"] = max(x["ilk"], a.baslangic)
            eski.append(q)
        d["sorular"], d["min_surum"] = eski, 2
        cikis["sorular-%s.json" % s] = d
        print("%-5s %4d soru (%d yeni)" % (s, len(eski), len(P)))
    assert kapali == len(KAPAT), "kapatilacak sorulardan bulunamayan var: %d/%d" % (kapali, len(KAPAT))
    cikis["mufredat.json"] = muf
    hedef = a.cikti
    if not a.yaz:
        print("yazilmadi (--yaz yok)")
        return
    os.makedirs(hedef, exist_ok=True)
    for ad, d in cikis.items():
        with open(os.path.join(hedef, ad), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")
    for ad in cikis:
        if ad != "mufredat.json":
            h, u, _ = dogrula.dosya_denetle(os.path.join(hedef, ad), muf)
            hata += len(h)
            for m in h + u:
                print(" ", ad, m)
    print("dogrula: %d HATA" % hata)
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()

import runpy
_=runpy.run_path('/home/claude/odak/izinde-arac/parti7-7/tip/liste.py'); SEC=_['SEC']; EK=_['EK']; SIN=_['SIN']
L={'A':(['7.4.1','7.4.2','7.5.1','7.5.2','harman'],r'''# Tip listesi A: 7. sınıf, 8 harman sorusu (dönem tekrarı). En az 5'inde şekil ya da tablo olsun.
SINIR: oran-orantı bölümü (7.6.*: orantı sabiti, doğru/ters orantı), cebirsel ifade ve denklem (7.7.*), olasılık (7.9.*), daire ve dairenin alanı, eşkenar dörtgen ve yamuk alanı HENÜZ İŞLENMEDİ: kullanma, çözümde de denklem kurma. Pisagor, karekök, benzerlik, açıortay teoremi, ağırlık merkezinin 2:1 oranı YOK. Bilinmeyen sayı gerekiyorsa tersten işlemle bulunsun.
'''+EK+r'''
## Harman: 8 soru | z 1,1,2,2,2,2,3,3 | tip "H1"-"H8"
Her soru aşağıdaki çifti birleştirir; ikinci bilgi birincisi olmadan kullanılamasın. `konu` = çiftin İLK kimliği, `konular` = iki kimliğin listesi. Tek, kısa ve doğal bir soru.
- H1 | zorluk 1 | 7.4.1 yansıma dönüşümü + 7.1.4 rasyonel sayılarla işlem (yansımada uzaklığın korunması)
- H2 | zorluk 1 | 7.5.1 kenarortay, açıortay, yükseklik + 7.1.3 (adını konu listesinden gör)
- H3 | zorluk 2 | 7.4.2 orta dikme ve açıortay inşası + 7.1.4 rasyonel sayılar
- H4 | zorluk 2 | 7.5.1 + 7.4.1
- H5 | zorluk 2 | 7.3.1 veri, ortalama, daire grafiği + 7.1.4 rasyonel sayılar
- H6 | zorluk 2 | 7.2.4 + 7.1.3
- H7 | zorluk 3 | 7.5.2 orta dikmeyi kenarortay inşasına uyarlama + 7.5.1 (alanların eşitliği)
- H8 | zorluk 3 | 7.4.2 + 7.5.1 (orta dikme üzerindeki noktanın uçlara eşit uzaklığı ve üçgenin çevresi ya da açılar)
KONULAR
'''),
'B':(['7.8.1','7.8.2','7.8.3'],'# Tip listesi B: 7. sınıf, 6 soru, hepsinde `konu` "7.8.4". En az 4\'ünde şekil ya da tablo olsun.\n'+SIN+'\n'+EK+r'''
## 7.8.4 Daire, daire dilimi, eşkenar dörtgen, yamuk alan problemleri
Kazanım: günlük hayat durumlarında bu şekillerin alanına ilişkin problem çözme: bileşenleri belirleme, temsili dönüştürme, sonucu tahmin etme, strateji seçme, sonucu denetleme. Formülde yerine koyma sorusu YAZMA; alan bulunduktan sonra bir KARAR ya da ikinci adım gelsin. Durum gerçekçi, sayılar gerçekçi olsun. Dairenin alanı $\pi r^2$, dilim $\dfrac{\alpha}{360}\pi r^2$, eşkenar dörtgen $\dfrac{e\cdot f}{2}$, yamuk $\dfrac{(a+c)h}{2}$.
- P1 | z 1 | Yamuk biçiminde bir yüzey: alan ve buna bağlı malzeme miktarı.
- P2 | z 1 | Eşkenar dörtgen: aynı parçalardan kaç tane gerektiği ya da artan malzeme.
- P3 | z 2 | Daire: iki seçeneği birim alan başına ya da toplam alanla karşılaştırıp karar verme (tablo).
- P4 | z 2 | Daire dilimi: sulanan, aydınlanan ya da taranan bölge; kalan ya da eksik bölge.
- P5 | z 2 | Tahmin/strateji denetimi: bir öğrencinin birleşik bir bölge (yamuk + yarım daire gibi) için kurduğu planda ya da tahminde neyin yanlış olduğu; yanlış tek ve kesin.
- P6 | z 3 | İki farklı şekli birleştiren çok adımlı problem; birinin alanı öbürünün eksik ölçüsünü verir.
''')}
import json
_m=json.load(open('/home/claude/odak/veri/izinde/mufredat.json'))
def _k(o):
    if isinstance(o,dict):
        if str(o.get('id','')) in('7.1.3','7.1.4','7.2.4','7.3.1','7.4.1','7.4.2','7.5.1','7.5.2'): yield '- '+o['id']+': '+o['ad']
        for v in o.values(): yield from _k(v)
    elif isinstance(o,list):
        for v in o: yield from _k(v)
L['A']=(L['A'][0],L['A'][1].replace('KONULAR','Konu adları:\n'+'\n'.join(_k(_m))))

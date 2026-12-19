# benzer.py SINIF KLASOR [esik] : yeni soruların köklerini eskilerle ve birbirleriyle karşılaştırır
import json,difflib,sys
S,P=sys.argv[1:3]; E=float(sys.argv[3]) if len(sys.argv)>3 else .78
A=json.load(open(f'{P}/cikti/sorular-{S}.json'))['sorular']; n=len(json.load(open(f'{P}/sorular.json'))); B=len(A)-n
for i in range(B,len(A)):
    r,j=max((difflib.SequenceMatcher(None,A[i]['s'],A[j]['s'],autojunk=False).ratio(),j) for j in range(i))
    if r>E: print(round(r,2),A[i]['id'],A[i]['s'][:150],'\n     ||',A[j]['id'],A[j]['s'][:150])

import json,sys
for i,q in enumerate(json.load(open(sys.argv[1]))):
    print(f"\n[{i}] {q['tip']} {q['konu']} z{q['zorluk']} {q['s']}")
    for o,h in zip(q['o'],['*']+q['hata']): print('   -',o,'|',h)
    print('   A:',q['a'])
    if q.get('grafik'): print('   G:',json.dumps(q['grafik'],ensure_ascii=False))

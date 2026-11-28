# "Seyyah" harita teması — insanlaştırılmış çalış (aynı melodi): cümle cümle nefes gibi açılıp kapanan şiddet (CC11),
# uzun notalarda gecikmeli vibrato (CC1), bağlı (legato) geçiş, cümle sonunda nefes boşluğu, küçük zaman/vuruş oynamaları, salon yankısı (CC91).
# Kullanım: python3 seyyah2.py  → seyyah_a (blok flüt) ve seyyah_b (flüt) .m4a/.ogg/.wav
import random,sys
from besteci import yap
AK={'Dm':[50,57,62,65],'C':[48,55,60,64],'Am':[45,52,57,60],'F':[41,53,57,60],'G':[43,50,55,59],'Em':[40,52,55,59]}
SIRA=['Dm','C','Dm','Am','F','C','G','Dm','Dm','C','F','G','Dm','Am','C','Dm']
MEL=[(8,69,1.5),(9.5,71,.5),(10,72,1),(11,71,1),(12,69,2),(14,67,1),(15,65,1),
     (16,64,1.5),(17.5,65,.5),(18,67,2),(20,69,3),
     (24,74,1.5),(25.5,72,.5),(26,71,1),(27,69,1),(28,67,2),(30,71,2),
     (32,69,4),
     (40,72,1),(41,74,1),(42,76,2),(44,74,1),(45,72,1),(46,71,2),
     (48,72,1.5),(49.5,71,.5),(50,69,1),(51,67,1),(52,65,2),(54,67,2),
     (56,69,1.5),(57.5,67,.5),(58,65,1),(59,64,1),(60,62,4)]
def cumleler(mel):
    c=[[mel[0]]]
    for n in mel[1:]:
        o=c[-1][-1]
        if n[0]-(o[0]+o[2])>0.01 or n[0] in (16,24,32,48,56):c.append([n])   # boşluk ya da cümle başı
        else:c[-1].append(n)
    return c
def kur_fn(program,ad):
    def kur(m):
        R=random.Random(7)
        m.addProgramChange(0,0,0,49);m.addProgramChange(1,1,0,46);m.addProgramChange(2,2,0,program);m.addProgramChange(3,3,0,32)
        for ch,rv in ((0,60),(1,45),(2,72),(3,30)):m.addControllerEvent(ch,ch,0,91,rv);m.addControllerEvent(ch,ch,0,93,18 if ch==2 else 8)
        for b,a in enumerate(SIRA):
            k=AK[a];t=b*4
            m.addNote(0,0,k[1],t,4,34);m.addNote(0,0,k[2],t,4,30);m.addNote(0,0,k[3],t,4,26)
            m.addNote(3,3,k[0]-12 if k[0]>45 else k[0],t,3.8,40)
            fig=[k[0]+12,k[1]+12,k[2]+12,k[3]+12,k[2]+12,k[1]+12]
            for i,x in enumerate([0,.75,1.5,2,2.75,3.5]):
                m.addNote(1,1,fig[i],t+x+R.uniform(-.012,.012),1.4,(40 if i==0 else 30)+R.randint(-4,3))
            m.addNote(5,9,64,t,0.5,18);m.addNote(5,9,64,t+2.5,0.5,12)
        for c in cumleler(MEL):
            bas=c[0][0];son=c[-1][0]+c[-1][2];L=son-bas
            # şiddet eğrisi: hafif başla, ortada en yüksek, sona doğru in (nefes)
            for j in range(0,int(L*8)+1):
                u=j/(L*8) if L else 0;v=int(62+48*(1-(2*u-1)**2)*.9+ (6 if u<.15 else 0))
                m.addControllerEvent(2,2,bas+j/8,11,max(40,min(120,v)))
            for i,(t,p,d) in enumerate(c):
                sonNota=i==len(c)-1
                st=t+(R.uniform(.01,.03) if i==0 else R.uniform(-.012,.012))
                dur=(d-0.22) if sonNota else (c[i+1][0]-t+0.04)          # bağlı geçiş; cümle sonunda nefes
                vel=int(62+(p-62)*1.1+R.randint(-4,4)+(6 if i==0 else 0))
                m.addNote(2,2,p,st,dur,max(45,min(100,vel)))
                # vibrato: 0,6 vuruştan uzun notalarda gecikmeli başla, sonda sön
                m.addControllerEvent(2,2,st,1,0)
                if d>=1:
                    for j in range(1,9):m.addControllerEvent(2,2,st+0.35+j*(d-0.5)/9,1,int(min(46,6*j)))
                    m.addControllerEvent(2,2,st+dur-0.02,1,0)
    return kur
yap('seyyah_a',66,16,kur_fn(74,'a'))
yap('seyyah_b',66,16,kur_fn(73,'b'))
print('tamam')

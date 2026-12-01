import sys, mhelp
from mhelp import *
# piano a battute: (accordo, melodia, batteria, clavicembalo, lira_g)
CH={'Dm':[50,57,62,65,69],'C':[48,55,60,64,67],'Bb':[46,53,58,62,65],'A':[45,52,57,61,64]}
MEL={'c1':[(0,72,1.5),(1.5,74,.5),(2,76,1),(3,72,1)],'b1':[(0,70,.5),(.5,72,.5),(1,74,1),(2,77,1),(3,76,1)],
     'a1':[(0,73,1.5),(1.5,74,.5),(2,76,2)],'d2':[(0,81,1),(1,79,.5),(1.5,77,.5),(2,76,1),(3,74,1)],
     'b2':[(0,82,1),(1,81,.5),(1.5,79,.5),(2,77,1),(3,76,1)],'a2':[(0,73,1),(1,74,.5),(1.5,76,.5),(2,76,2)]}
plan=[('Dm',None,0,0,.22),('C','c1',1,0,.22),('Bb','b1',1,0,.22),('A','a1',1,0,.22),('Dm','d2',1,0,.22),
      ('Bb',None,1,0,.18),('C',None,0,1,.12),('Bb','b2',1,1,.22),('A','a2',1,1,.22)]
trans=[2.4,4.8,14.4,16.8]
D=len(plan)*2.4; mhelp.n=int(sr*D); n=mhelp.n
o=np.zeros(n); t=np.arange(n)/sr; arp=[0,1,2,3,1,2,3,4]
for bar,(c,m,dr,hp,lg) in enumerate(plan):
    tb=bar*2.4; ch=CH[c]
    for k,ix in enumerate(arp): add(o,lyre(ch[ix],1.6,lg),tb+k*B/2)
    if hp:
        for k in range(16): add(o,harpsi(ch[[2,3,4,3][k%4]]+12,0.6,0.07),tb+k*B/4)
    if dr:
        for p,g in [(0,0.7),(2.5,0.5)]: add(o,doum(g),tb+p*B)
        for p in (1,1.5,3,3.5): add(o,tek(0.12),tb+p*B)
for tr in trans: add(o,doum(0.9),tr)
o+=0.05*(np.sin(2*np.pi*73.42*t)+0.6*np.sin(2*np.pi*110*t)+0.2*np.sin(2*np.pi*146.83*t))*(0.5+0.5*np.clip(t/2.4,0,1))
mo=np.zeros(n)
for bar,(c,m,*_) in enumerate(plan):
    if m:
        for b,mm,d in MEL[m]: add(mo,flute(mm,d*B,0.16),bar*2.4+b*B)
o+=echo(mo)
mix_out(o,sys.argv[1])

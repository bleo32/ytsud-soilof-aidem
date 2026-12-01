from mhelp import *
o=np.zeros(n); t=np.arange(n)/sr
pats=[[50,57,62,65,69,65,62,57],[48,55,60,62,67,62,60,55],[53,57,60,65,69,65,60,57],[55,57,62,67,69,67,62,57]]
def zheng(m,L=1.6,g=1): return g*ks(m,L,0.998,0.6,2)
for bar in range(8):
    tb=bar*2.4; p=pats[bar%4]
    for k,m in enumerate(p): add(o,zheng(m,1.6,0.2 if bar!=5 else 0.12),tb+k*B/2)
    if bar not in (0,5):
        add(o,doum(0.6),tb); add(o,doum(0.45),tb+2.5*B)
        for b in (1,3): add(o,block(0.3,750),tb+b*B)
penta=[50,53,55,57,60,62,65,67,69,72,74,77,79,81,84,86]
for tr in [2.4,4.8,12.0,14.4]:
    for k,m in enumerate(penta): add(o,zheng(m,1.0,0.09),tr-0.5+k*0.5/len(penta))
    add(o,gong(0.12),tr)
o+=0.035*(np.sin(2*np.pi*73.42*t)+0.5*np.sin(2*np.pi*110*t))*(0.5+0.5*np.clip(t/2.4,0,1))
mel={1:[(0,72,1),(1,74,.5),(1.5,77,.5),(2,74,1),(3,72,1)],2:[(0,69,1.5),(1.5,72,.5),(2,74,2)],
     3:[(0,77,1),(1,79,.5),(1.5,77,.5),(2,74,1),(3,72,1)],4:[(0,74,2),(2,69,1),(3,72,1)],
     6:[(0,81,1),(1,84,.5),(1.5,81,.5),(2,79,1),(3,77,1)],7:[(0,79,1),(1,77,.5),(1.5,74,.5),(2,74,2)]}
up={72:74,74:77,77:79,69:72,79:81,81:84,84:86}
mo=np.zeros(n)
for bar,ph in mel.items():
    for b,m,d in ph: add(mo,wind(m,d*B,0.14,breath=0.05,harm=(0.3,0.15,0.08),grace=up.get(m) if d>=1 else None,vibd=0.009),bar*2.4+b*B)
o+=echo(mo,0.3,0.2,0.07)
mix_out(o,'music_cn.wav')

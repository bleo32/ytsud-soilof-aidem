from mhelp import *
o=np.zeros(n); t=np.arange(n)/sr
pats=[[50,57,62,63,67,63,62,57],[50,55,58,62,63,62,58,55],[50,57,62,63,67,63,62,57],[50,57,58,62,67,62,58,57]]
def koto(m,L=1.6,g=1): return g*ks(m,L,0.9975,0.7,1)
for bar in range(8):
    tb=bar*2.4; p=pats[bar%4]
    for k,m in enumerate(p):
        if bar==0 and k%2: continue
        add(o,koto(m,1.5,0.2 if bar!=5 else 0.12),tb+k*B/2)
    if bar not in (0,5):
        add(o,doum(0.8),tb); add(o,doum(0.5),tb+3*B); add(o,block(0.25,1300),tb+2*B)
for tr in [2.4,4.8,12.0,14.4]: add(o,doum(1.0),tr)
o+=0.04*(np.sin(2*np.pi*73.42*t)+0.5*np.sin(2*np.pi*110*t))*(0.5+0.5*np.clip(t/2.4,0,1))
mel={1:[(0,74,1.5),(1.5,75,.5),(2,74,1),(3,69,1)],2:[(0,70,1),(1,69,.5),(1.5,67,.5),(2,69,2)],
     3:[(0,74,1),(1,75,1),(2,79,1.5),(3.5,75,.5)],4:[(0,74,2),(2,70,1),(3,69,1)],
     6:[(0,79,1),(1,81,1),(2,82,1.5),(3.5,81,.5)],7:[(0,79,1),(1,75,1),(2,74,2)]}
mo=np.zeros(n)
for bar,ph in mel.items():
    for b,m,d in ph: add(mo,wind(m,d*B,0.15,breath=0.16,harm=(0.08,0.03,0),slide=1 if d>=1 else 0,vibd=0.012),bar*2.4+b*B)
o+=echo(mo,0.35,0.28,0.12)
mix_out(o,'music_jp.wav')

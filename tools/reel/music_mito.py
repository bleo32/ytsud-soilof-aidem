import numpy as np, wave
sr=44100; D=19.2; n=int(sr*D); B=0.6
rng=np.random.default_rng(11)
def tt(L): return np.arange(int(L*sr))/sr
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nf(m): return 440*2**((m-69)/12)
def add(o,s,at,g=1.0):
    i=int(at*sr); j=min(n,i+len(s))
    if i<n: o[i:j]+=g*s[:j-i]
def ks(m,L,decay=0.996,bright=0.5,noise_lp=1):
    f=nf(m); N=int(round(sr/f)); tot=int(L*sr); y=np.zeros(tot+N+1)
    exc=rng.uniform(-1,1,N+1)
    if noise_lp>1: exc=lp(exc,noise_lp)
    y[:N+1]=exc; i=N+1
    while i<len(y):
        j=min(i+N,len(y)); a=y[i-N:j-N]; b=y[i-N-1:j-N-1]
        y[i:j]=decay*(bright*a+(1-bright)*b); i=j
    y=y[N+1:]; fl=min(len(y),int(0.05*sr)); y[-fl:]*=np.linspace(1,0,fl); return y
def lyre(m,L=1.8,g=1): return g*ks(m,L,0.9985,0.5,3)
def harpsi(m,L=1.0,g=1): return g*(ks(m,L,0.9975,0.75,1)+0.5*ks(m+12,L,0.997,0.8,1))
def flute(m,L,g=1):
    t=tt(L+0.12); f=nf(m); vib=1+0.007*np.sin(2*np.pi*5.2*t)*np.clip((t-0.2)/0.3,0,1)
    ph=2*np.pi*np.cumsum(f*vib)/sr
    a=np.minimum(1,t/0.06)*np.clip((L+0.12-t)/0.15,0,1)*(0.85+0.15*np.sin(2*np.pi*0.8*t))
    br=lp(rng.standard_normal(len(t)),4)*0.06*(0.5+np.exp(-t*8))
    return g*(np.sin(ph)+0.12*np.sin(2*ph)+0.04*np.sin(3*ph)+br)*a
def doum(g=1):
    t=tt(0.6); f=70+40*np.exp(-t*25); return g*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*6)
def tek(g=1):
    t=tt(0.12); x=rng.standard_normal(len(t)); x=x-lp(x,5); x=lp(x,2)
    return g*(x*np.exp(-t*45)+0.4*np.sin(2*np.pi*420*t)*np.exp(-t*50))
o=np.zeros(n); t=np.arange(n)/sr
chords=[[50,57,62,65,69],[48,55,60,64,67],[46,53,58,62,65],[45,52,57,61,64]]  # Dm C Bb A
arp=[0,1,2,3,1,2,3,4]
for bar in range(8):
    tb=bar*2.4; ch=chords[bar%4]
    for k,ix in enumerate(arp):
        add(o,lyre(ch[ix],1.6,0.22 if bar!=5 else 0.12),tb+k*B/2)
    if bar in (5,6,7):
        for k in range(16): add(o,harpsi(ch[[2,3,4,3][k%4]]+12,0.6,0.07),tb+k*B/4)
    if bar not in (0,5):
        for p,g in [(0,0.7),(2.5,0.5)]: add(o,doum(g),tb+p*B)
        for p in (1,1.5,3,3.5): add(o,tek(0.12),tb+p*B)
for tr in [2.4,4.8,12.0,14.4]: add(o,doum(0.9),tr)
# drone D/A
dr=0.05*(np.sin(2*np.pi*73.42*t)+0.6*np.sin(2*np.pi*110*t)+0.2*np.sin(2*np.pi*146.83*t))
o+=dr*(0.5+0.5*np.clip(t/2.4,0,1))
mel={1:[(0,72,1.5),(1.5,74,.5),(2,76,1),(3,72,1)],
     2:[(0,70,.5),(.5,72,.5),(1,74,1),(2,77,1),(3,76,1)],
     3:[(0,73,1.5),(1.5,74,.5),(2,76,2)],
     4:[(0,81,1),(1,79,.5),(1.5,77,.5),(2,76,1),(3,74,1)],
     6:[(0,82,1),(1,81,.5),(1.5,79,.5),(2,77,1),(3,76,1)],
     7:[(0,73,1),(1,74,.5),(1.5,76,.5),(2,76,2)]}
mo=np.zeros(n)
for bar,ph in mel.items():
    for b,m,d in ph: add(mo,flute(m,d*B,0.16),bar*2.4+b*B)
dl=int(0.3*sr); rv=np.zeros(n); rv[dl:]=mo[:-dl]*0.22; rv2=np.zeros(n); rv2[2*dl:]=mo[:-2*dl]*0.08
o+=mo+lp(rv+rv2,10)
o=lp(o,2); o=o/np.max(np.abs(o))*0.88
fl=int(0.04*sr); o[:fl]*=np.linspace(0,1,fl); o[-fl:]*=np.linspace(1,0,fl)
st=(np.stack([o,o],1)*32767).astype(np.int16)
w=wave.open('music_mito.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes()); w.close()

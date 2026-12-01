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

def mix_out(o,name):
    o=lp(o,2); o=o/np.max(np.abs(o))*0.88
    fl=int(0.04*sr); o[:fl]*=np.linspace(0,1,fl); o[-fl:]*=np.linspace(1,0,fl)
    st=(np.stack([o,o],1)*32767).astype(np.int16)
    w=wave.open(name,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes()); w.close()
def wind(m,L,g=1,breath=0.06,harm=(0.12,0.04,0),slide=0,grace=None,vibd=0.007):
    t=tt(L+0.12); f=np.full(len(t),nf(m))
    if slide: f=f*2**(-(slide/12)*np.exp(-t/0.07))
    if grace is not None:
        k=int(0.06*sr); f[:k]=nf(grace)
    vib=1+vibd*np.sin(2*np.pi*5.2*t)*np.clip((t-0.2)/0.3,0,1)
    ph=2*np.pi*np.cumsum(f*vib)/sr
    a=np.minimum(1,t/0.05)*np.clip((L+0.12-t)/0.15,0,1)
    br=lp(rng.standard_normal(len(t)),3)*breath*(0.6+np.exp(-t*6))
    x=np.sin(ph)+harm[0]*np.sin(2*ph)+harm[1]*np.sin(3*ph)+harm[2]*np.sin(4*ph)
    return g*(x+br)*a
def gong(g=1,f0=420,L=1.6):
    t=tt(L); x=sum(np.sin(2*np.pi*f0*r*t)*np.exp(-t*(1.5+k)) for k,r in enumerate([1,1.47,2.09,2.56,3.1]))
    return g*x*np.minimum(1,t/0.005)
def block(g=1,f=900):
    t=tt(0.1); return g*np.sin(2*np.pi*f*t)*np.exp(-t*60)
def echo(mo,d=0.3,a=0.22,b=0.08):
    dl=int(d*sr); r=np.zeros(n); r[dl:]=mo[:-dl]*a; r2=np.zeros(n); r2[2*dl:]=mo[:-2*dl]*b; return mo+lp(r+r2,10)

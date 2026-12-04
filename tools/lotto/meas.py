import sys, numpy as np
from PIL import Image
def load(p, rot=0):
    im=Image.open(p).convert('L')
    if rot: im=im.rotate(rot)
    return np.asarray(im,dtype=float)
def bands(a,x0,x1,y0,y1,thr=110,minrow=None):
    d=(a[y0:y1,x0:x1]<thr).sum(1); m=max(3,(x1-x0)//250) if minrow is None else minrow
    ink=d>m; out=[];s=None
    for i,v in enumerate(ink):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s>4: out.append((y0+s,y0+i))
            s=None
    if s is not None: out.append((y0+s,y1))
    return out
def runs(a,y0,y1,x0,x1,mingap=12,thr=110):
    ink=(a[y0:y1,x0:x1]<thr).sum(0)>0
    R=[];s=None;last=-999
    for x,v in enumerate(ink):
        if v:
            if s is None: s=x
            elif x-last>mingap: R.append((x0+s,x0+last)); s=x
            last=x
    if s is not None: R.append((x0+s,x0+last))
    return R
if __name__=='__main__':
    p=sys.argv[1]; x0,x1,y0,y1=map(int,sys.argv[2:6]); thr=int(sys.argv[6]) if len(sys.argv)>6 else 110; mg=int(sys.argv[7]) if len(sys.argv)>7 else 12
    rot=int(sys.argv[8]) if len(sys.argv)>8 else 0
    a=load(p,rot)
    for b in bands(a,x0,x1,y0,y1,thr):
        print(b, runs(a,b[0],b[1],x0,x1,mg,thr))
def valleys(a,x0,x1,y0,y1,thr=110,win=5):
    d=(a[y0:y1,x0:x1]<thr).sum(1).astype(float)
    k=np.ones(win)/win; s=np.convolve(d,k,'same')
    # line centres = local maxima above 40% of max; boundaries = minima between
    mx=s.max(); peaks=[i for i in range(1,len(s)-1) if s[i]>=s[i-1] and s[i]>s[i+1] and s[i]>0.45*mx]
    # merge close peaks
    P=[]
    for p in peaks:
        if P and p-P[-1]<15: 
            if s[p]>s[P[-1]]: P[-1]=p
        else: P.append(p)
    B=[]
    for a_,b_ in zip(P,P[1:]):
        m=a_+int(np.argmin(s[a_:b_])); B.append(m)
    return [y0+p for p in P],[y0+b for b in B]
def lines(a,x0,x1,y0,y1,thr=110,win=None):
    d=(a[y0:y1,x0:x1]<thr).sum(1).astype(float)
    # estimate pitch by autocorrelation
    dd=d-d.mean(); ac=np.correlate(dd,dd,'full')[len(dd)-1:]
    lo=25; pitch=lo+int(np.argmax(ac[lo:min(300,len(ac))]))
    w=win or max(5,int(pitch*0.6)|1); s=np.convolve(d,np.ones(w)/w,'same')
    P=[]
    for i in range(1,len(s)-1):
        if s[i]>=s[i-1] and s[i]>s[i+1] and s[i]>0.3*s.max():
            if P and i-P[-1]<pitch*0.6:
                if s[i]>s[P[-1]]: P[-1]=i
            else: P.append(i)
    return pitch,[y0+p for p in P]

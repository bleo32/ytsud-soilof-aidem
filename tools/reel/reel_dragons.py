import numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,DUR=1080,1920,30,21.6
F='/home/claude/fonts/EBG.ttf'
def font(sz,w=500):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
src=Image.open('/home/claude/ytsud-soilof-aidem/posts/2026-12-03-1200-007/source-scan.jpg').convert('RGB')
scan=Image.new('RGB',(1680,1075+700),(40,24,16)); scan.paste(src,(0,0)); SW,SH=scan.size
lines=[(470,382,800,422),(88,428,800,468),(225,557,800,597),(88,600,228,640),(178,726,800,766),(88,767,800,807),(88,810,510,850)]   # 3 righe del poema (da destra a sinistra)
sweeps=[(4.8,5.6),(5.6,6.6),(7.2,8.2),(8.2,8.6),(9.6,10.8),(10.8,11.8),(11.8,12.6)]
masks=[]
for r in lines:
    m=Image.new('L',scan.size,0); ImageDraw.Draw(m).rounded_rectangle(r,radius=18,fill=200)
    masks.append(np.asarray(m.filter(ImageFilter.GaussianBlur(6)),dtype=np.float32)/255)
def ss(a,b,t):
    t=min(1,max(0,(t-a)/(b-a))); return t*t*(3-2*t)
def lin(a,b,t): return min(1,max(0,(t-a)/(b-a)))
keys=[(0,450,538,1077),(2.4,450,520,1000),(4.8,620,542,900),(6.6,350,580,900),(7.2,500,722,900),(8.6,330,740,900),
      (9.6,500,912,900),(12.6,400,912,900),(13.2,450,700,1000),(16.8,480,680,1000),(21.6,450,538,1077)]
def cam(t):
    for (t0,*a),(t1,*b) in zip(keys,keys[1:]):
        if t<=t1:
            k=ss(t0,t1,t); return [x+(y-x)*k for x,y in zip(a,b)]
    return keys[-1][1:]
col=lambda f: np.repeat(np.array([f(y) for y in range(H)],np.float32)[:,None],W,1)[...,None]
grad=col(lambda y:min(1,max(0,(y-930)/400))**0.9*0.95)
top=col(lambda y:max(0,(320-y)/320)*0.55)
dof=col(lambda y:min(1,abs(y-720)/460))
yy,xx=np.mgrid[0:H,0:W]; vig=(1-0.35*np.clip(((xx-W/2)/(W*0.75))**2+((yy-H*0.45)/(H*0.7))**2,0,1))[...,None]
glow=np.clip(1-np.sqrt((xx-200)**2+(yy-300)**2)/1400,0,1)[...,None]*np.array([40,22,0],np.float32)
DARK=np.array([30,14,10],np.float32); CREAM=(247,240,230); GOLD=(214,178,110)
def layer(items):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for txt,y,sz,wt,c in items: d.text((80,y),txt,font=font(sz,wt),fill=c)
    return np.asarray(im,dtype=np.float32)/255
pill=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(pill); lf=font(34,600); lab='ANGLO-SAXON CHRONICLE · AD 793'
tw=d.textlength(lab,font=lf); d.rounded_rectangle([80,270,80+tw+52,334],radius=32,fill=(122,31,26,235)); d.text((106,279),lab,font=lf,fill=CREAM)
PILL=np.asarray(pill,dtype=np.float32)/255
L_title=layer([("First, fiery dragons",1130,94,500,CREAM),("in the sky.",1242,94,500,CREAM),("Then, the Vikings.",1354,94,500,CREAM)])
tr=[["[…] Dire portents came over","the land of Northumbria […]"],["and fiery dragons were seen","flying in the air […]"],["the raiding of heathen men […]","destroyed God’s church","on Lindisfarne […]"]]
y=1000; L_tr=[]
for grp in tr:
    it=[]
    for s in grp: it.append((s,y,56,400,CREAM)); y+=64
    L_tr.append(layer(it)); y+=40
L_ctx=layer([("Lindisfarne, England · AD 793",1150,54,500,GOLD),("The first recorded Viking raid",1222,54,400,CREAM),("on England.",1294,54,400,CREAM),("This printing: Oxford, 1692.",1366,54,400,CREAM)])
L_q=layer([("Have you ever felt",1080,90,500,CREAM),("a bad omen before",1186,90,500,CREAM),("something went wrong?",1292,90,500,CREAM),("Send this to someone who needs it.",1430,46,500,GOLD)])
def fade(t,a,b,fi=0.25,fo=0.3): return ss(a,a+fi,t)*(1-ss(b-fo,b,t))
segs=[(PILL,lambda t:1),(L_title,lambda t:(1 if t<0.01 else ss(0,0.3,t))*(1-ss(2.1,2.4,t)))]
segs+=[(L_tr[i],(lambda i:lambda t:fade(t,[6.0,7.8,10.2][i],14.4))(i)) for i in range(3)]
segs+=[(L_ctx,lambda t:fade(t,14.4,16.8)),(L_q,lambda t:fade(t,16.8,21.55))]
out='/home/claude/reel/dragons-video.mp4'
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for nfr in range(int(DUR*FPS)):
    t=nfr/FPS; cx,cy,h=cam(t); w=h*W/H
    x0=min(max(cx-w/2,0),SW-w); y0=min(max(cy-h/2,0),SH-h); box=(x0,y0,x0+w,y0+h)
    fr=scan.resize((W,H),Image.BICUBIC,box=box)
    xs=x0+(np.arange(W)+0.5)*w/W; hl=np.zeros((H,W),np.float32); fadeout=1-ss(20.7,21.5,t)
    for (xa,ya,xb,yb),(a,b),m in zip(lines,sweeps,masks):
        pr=lin(a,b,t)
        if pr<=0: continue
        edge=xa+(xb-xa)*pr
        mc=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W,H),Image.BILINEAR,box=box),dtype=np.float32)/255
        hl=np.maximum(hl,mc*(xs<edge)[None,:])
    hl=hl[...,None]*fadeout
    small=fr.resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(2.5)).resize((W,H),Image.BILINEAR)
    img=np.asarray(fr,dtype=np.float32)*(1-dof)+np.asarray(small,dtype=np.float32)*dof
    img=img*(1-hl*0.55)+np.array([232,180,60],np.float32)*hl*0.55
    img=img*vig+glow; img=img*(1-grad)+DARK*grad; img=img*(1-top)+DARK*top
    for L,fn in segs:
        al=fn(t)
        if al>0.001: A=L[...,3:4]*al; img=img*(1-A)+L[...,:3]*255*A
    p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()

import numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,DUR=1080,1920,30,21.6
F='/home/claude/fonts/EBG.ttf'
def font(sz,w=500):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
scan=Image.open('/home/claude/ytsud-soilof-aidem/posts/2026-12-01-1730-004/source-scan.jpg').convert('RGB')
SW,SH=scan.size
# highlight mask (scan coords), line 3 = stanza 77
hm=Image.new('L',scan.size,0); ImageDraw.Draw(hm).rounded_rectangle([140,584,1225,630],radius=20,fill=200)
hm=hm.filter(ImageFilter.GaussianBlur(5)); HM=np.asarray(hm,dtype=np.float32)/255
HX0,HX1=140,1225
def ss(a,b,t):
    t=min(1,max(0,(t-a)/(b-a))); return t*t*(3-2*t)
keys=[(0,760,538,1077),(2.4,760,560,1010),(4.8,420,688,600),(9.6,960,688,600),(12.0,900,690,620),(16.8,700,700,720),(21.6,760,538,1077)]
def cam(t):
    for (t0,*a),(t1,*b) in zip(keys,keys[1:]):
        if t<=t1:
            k=ss(t0,t1,t); return [x+(y-x)*k for x,y in zip(a,b)]
    return keys[-1][1:]
# static overlays
grad=np.zeros((H,1),np.float32)
for y in range(H): grad[y]=min(1,max(0,(y-930)/400))**0.9*0.94
grad=np.repeat(grad,W,1)[...,None]
top=np.zeros((H,1),np.float32)
for y in range(H): top[y]=max(0,(320-y)/320)*0.55
top=np.repeat(top,W,1)[...,None]
dof=np.zeros((H,W),np.float32)
for y in range(H): dof[y,:]=min(1,abs(y-720)/460)
dof=dof[...,None]
yy,xx=np.mgrid[0:H,0:W]; vig=1-0.35*np.clip(((xx-W/2)/(W*0.75))**2+((yy-H*0.45)/(H*0.7))**2,0,1); vig=vig[...,None]
glow=np.clip(1-np.sqrt((xx-200)**2+(yy-300)**2)/1400,0,1)[...,None]*np.array([40,22,0],np.float32)
DARK=np.array([30,14,10],np.float32)
def textlayer(lines,y0,gap,col=(247,240,230)):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); y=y0
    for txt,sz,wt,c in lines:
        d.text((80,y),txt,font=font(sz,wt),fill=c or col); y+=int(sz*1.18)+gap
    return np.asarray(im,dtype=np.float32)/255
GOLD=(214,178,110)
pill=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(pill); lf=font(34,600); lab='HÁVAMÁL · ICELAND · c. 1270'
tw=d.textlength(lab,font=lf); d.rounded_rectangle([80,270,80+tw+52,270+64],radius=32,fill=(122,31,26,235)); d.text((106,279),lab,font=lf,fill=(247,240,230))
PILL=np.asarray(pill,dtype=np.float32)/255
T_title=textlayer([("Everything dies.",104,500,None),("Except one thing.",104,500,None)],1190,0)
tr=["Cattle die, kinsmen die,","you yourself will die the same.","I know one thing that never dies:","the verdict on each one who is dead."]
T_tr=[textlayer([("",60,400,None)]*i+[(s,64,400,None)],1130,14) for i,s in enumerate(tr)]
T_ctx=textlayer([("Odin's advice · Hávamál, stanza 77",54,500,GOLD),("Iceland, c. 1270 · it survives",54,400,None),("in a single manuscript.",54,400,None)],1180,8)
T_q=textlayer([("Would you rather",92,500,None),("be rich, or",92,500,None),("well remembered?",92,500,None),("",30,400,None),("Send this to someone who needs it.",46,500,GOLD)],1100,0)
def fade(t,a,b,fi=0.35,fo=0.35):
    return ss(a,a+fi,t)*(1-ss(b-fo,b,t))
segs=[(T_title,lambda t:(1 if t<0.01 else ss(0,0.3,t))*(1-ss(2.1,2.4,t)))]
segs+=[(T_tr[i],(lambda i:lambda t:fade(t,6.0+1.8*i,14.4,0.25,0.3))(i)) for i in range(4)]
segs+=[(T_ctx,lambda t:fade(t,14.4,16.8,0.25,0.25)),(T_q,lambda t:fade(t,16.8,21.55,0.25,0.3))]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart','/home/claude/reel/havamal-v7-video.mp4'],stdin=subprocess.PIPE)
N=int(DUR*FPS)
for n in range(N):
    t=n/FPS; cx,cy,h=cam(t); w=h*W/H
    x0=min(max(cx-w/2,0),SW-w); y0=min(max(cy-h/2,0),SH-h); box=(x0,y0,x0+w,y0+h)
    fr=scan.resize((W,H),Image.BICUBIC,box=box)
    sw=ss(4.8,9.6,t)*(1-ss(20.7,21.5,t))
    edge=HX0+(HX1-HX0)*sw
    hmc=Image.fromarray((HM*255).astype(np.uint8)).resize((W,H),Image.BILINEAR,box=box)
    hma=np.asarray(hmc,dtype=np.float32)/255
    xs=x0+(np.arange(W)+0.5)*w/W; hma=hma*(xs<edge)[None,:]
    small=fr.resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(2.5)).resize((W,H),Image.BILINEAR)
    a=np.asarray(fr,dtype=np.float32); b=np.asarray(small,dtype=np.float32)
    img=a*(1-dof)+b*dof
    img=img*(1-hma[...,None]*0.55)+np.array([232,180,60],np.float32)*hma[...,None]*0.55
    img=img*vig+glow
    img=img*(1-grad)+DARK*grad; img=img*(1-top)+DARK*top
    for L,fn in [(PILL,lambda t:1)]+segs:
        al=fn(t)
        if al>0.001:
            A=L[...,3:4]*al; img=img*(1-A)+L[...,:3]*255*A
    p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()

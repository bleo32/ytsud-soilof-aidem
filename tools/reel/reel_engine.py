"""Generatore Reel Dusty Folios: durate calcolate dalle parole, a battute intere (100 BPM), musica costruita sulla stessa scaletta."""
import numpy as np, subprocess, math, sys, json, importlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
BAR=2.4; W,H,FPS=1080,1920,30
F='/home/claude/fonts/EBG.ttf'
def words(lines): return sum(len([w for w in l.replace('[…]','').split() if any(ch.isalnum() for ch in w)]) for l in lines)
def bars_for(lines,wps,extra): return max(1,math.ceil((words(lines)/wps+extra)/BAR))
def plan_timeline(cfg):
    T=[]; t=0
    def seg(kind,nb,**k):
        nonlocal t; T.append(dict(kind=kind,t0=t,t1=t+nb*BAR,bars=nb,**k)); t+=nb*BAR
    seg('title',bars_for(cfg['hook'],2.5,0.8))
    seg('zoom',1)
    for i,e in enumerate(cfg['translation']): seg('tr',bars_for(e['text'],2.5,0.8),i=i)
    seg('ctx',bars_for(cfg['context'],3.0,0.8))
    seg('q',max(2,bars_for(cfg['question'],3.0,1.0)))
    return T,t
def font(sz,w=500):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def ss(a,b,t):
    if b<=a: return 1.0 if t>=b else 0.0
    t=min(1,max(0,(t-a)/(b-a))); return t*t*(3-2*t)
def lin(a,b,t): return min(1,max(0,(t-a)/(b-a)))
# ---------------- musica
def music(T,dur,out,style='mito'):
    if style=='persia':
        import music_persia; return music_persia.music(T,dur,out)
    if style=='cina':
        import music_cina; return music_cina.music(T,dur,out)
    if style=='giappone':
        import music_giappone; return music_giappone.music(T,dur,out)
    if style=='europa':
        import music_europa; return music_europa.music(T,dur,out)
    if style=='sumer':
        import music_sumer; return music_sumer.music(T,dur,out)
    if style=='seikilos':
        import music_seikilos; return music_seikilos.music(T,dur,out)
    import mhelp; mhelp.n=int(mhelp.sr*dur); M=mhelp; n=M.n; B=M.B
    CH={'Dm':[50,57,62,65,69],'C':[48,55,60,64,67],'Bb':[46,53,58,62,65],'A':[45,52,57,61,64]}
    cyc=['Dm','C','Bb','A']
    MEL={'C':[(0,72,1.5),(1.5,74,.5),(2,76,1),(3,72,1)],'Bb':[(0,70,.5),(.5,72,.5),(1,74,1),(2,77,1),(3,76,1)],
         'A':[(0,73,1.5),(1.5,74,.5),(2,76,2)],'Dm':[(0,81,1),(1,79,.5),(1.5,77,.5),(2,76,1),(3,74,1)]}
    HI={'Bb':[(0,82,1),(1,81,.5),(1.5,79,.5),(2,77,1),(3,76,1)],'A':[(0,73,1),(1,74,.5),(1.5,76,.5),(2,76,2)],
        'C':[(0,84,1),(1,83,.5),(1.5,81,.5),(2,79,2)],'Dm':[(0,86,1),(1,84,.5),(1.5,81,.5),(2,77,1),(3,76,1)]}
    nb=int(round(dur/BAR)); o=np.zeros(n); t=np.arange(n)/M.sr; mo=np.zeros(n); arp=[0,1,2,3,1,2,3,4]
    def segof(b):
        for s in T:
            if s['t0']<=b*BAR+0.01<s['t1']: return s
    for b in range(nb):
        c=cyc[b%4] if b<nb-1 else 'A'; ch=CH[c]; s=segof(b); first=abs(s['t0']-b*BAR)<0.01; k=s['kind']
        lg=.12 if k=='ctx' else .22
        for j,ix in enumerate(arp): M.add(o,M.lyre(ch[ix],1.6,lg),b*BAR+j*B/2)
        if k in ('ctx','q'):
            for j in range(16): M.add(o,M.harpsi(ch[[2,3,4,3][j%4]]+12,0.6,0.07),b*BAR+j*B/4)
        if k in ('zoom','tr','q'):
            for p,g in [(0,0.7),(2.5,0.5)]: M.add(o,M.doum(g),b*BAR+p*B)
            for p in (1,1.5,3,3.5): M.add(o,M.tek(0.12),b*BAR+p*B)
        mel=None
        if k=='tr' and first: mel=MEL[c]
        if k=='zoom': mel=MEL[c]
        if k=='q' and b<nb-1: mel=HI[c]
        if k=='q' and b==nb-1: mel=HI['A']
        if mel:
            for bb,m,d in mel: M.add(mo,M.flute(m,d*B,0.16),b*BAR+bb*B)
    for s in T:
        if s['kind'] in ('zoom','ctx','q') or (s['kind']=='tr' and s['i']==0): M.add(o,M.doum(0.9),s['t0'])
    o+=0.05*(np.sin(2*np.pi*73.42*t)+0.6*np.sin(2*np.pi*110*t)+0.2*np.sin(2*np.pi*146.83*t))*(0.5+0.5*np.clip(t/BAR,0,1))
    o+=M.echo(mo); M.mix_out(o,out)
# ---------------- video
def render(cfg,T,dur,out):
    src=Image.open(cfg['scan']).convert('RGB'); sw0,sh0=src.size
    scan=Image.new('RGB',(sw0,sh0+700),(40,24,16)); scan.paste(src,(0,0)); SW,SH=scan.size
    groups=cfg['groups']; rtl=cfg.get('rtl',False)
    trs=[s for s in T if s['kind']=='tr']
    masks=[]
    for g in groups:
        ms=[]
        for r in g['lines']:
            m=Image.new('L',scan.size,0); ImageDraw.Draw(m).rounded_rectangle(r,radius=cfg.get('radius',18),fill=200)
            ms.append(np.asarray(m.filter(ImageFilter.GaussianBlur(6)),dtype=np.float32)/255)
        masks.append(ms)
    # tempi delle passate: ogni gruppo nella prima parte del suo blocco, riga dopo riga in proporzione alla lunghezza
    sweeps=[]
    for g,s in zip(groups,trs):
        L=[r[2]-r[0] for r in g['lines']]; tot=sum(L); a=s['t0']+0.2
        # 'line_cams' (facoltativo): una coppia di inquadrature [inizio, fine] per riga e una pausa di TRAVEL s tra le righe,
        # in cui la telecamera va a capo (per righe lontane, es. fine riga a destra -> inizio della riga dopo a sinistra)
        gap=g.get('travel',0.7) if 'line_cams' in g else 0.0
        span=min((s['t1']-s['t0'])*0.75-gap*(len(L)-1),max(2.4,tot/450)); acc=a; sw=[]
        for l in L: d=span*l/tot; sw.append((acc,acc+d)); acc+=d+gap
        sweeps.append(sw)
    # telecamera
    tt=T[0]; z=T[1]; c=next(s for s in T if s['kind']=='ctx'); q=T[-1]
    wide=cfg['wide']; keys=[(0,*wide),(tt['t1'],wide[0]+25,wide[1]-30,wide[2]*0.80)]
    for g,s,sw in zip(groups,trs,sweeps):
        if 'line_cams' in g:
            keys.append((s['t0'],*g['line_cams'][0][0]))
            for (st,en),(c0,c1) in zip(sw,g['line_cams']): keys.append((st,*c0)); keys.append((en,*c1))
        else: keys.append((s['t0'],*g['cam0'])); keys.append((sw[-1][1],*g['cam1']))
    keys.append((c['t0']+0.6,*cfg['mid'])); keys.append((q['t0'],cfg['mid'][0]+40,cfg['mid'][1]-10,cfg['mid'][2])); keys.append((dur,*wide))
    keys.sort(key=lambda k:k[0])
    def cam(t):
        for (t0,*a),(t1,*b) in zip(keys,keys[1:]):
            if t<=t1:
                k=ss(t0,t1,t) if t0>0 else 1-(1-lin(t0,t1,t))**2
                return [x+(y-x)*k for x,y in zip(a,b)]
        return keys[-1][1:]
    col=lambda f: np.repeat(np.array([f(y) for y in range(H)],np.float32)[:,None],W,1)[...,None]
    g0=930 if cfg.get('legacy_look',False) else 800
    grad=col(lambda y:min(1,max(0,(y-g0)/(1330-g0)))**0.9*0.95); top=col(lambda y:max(0,(320-y)/320)*0.55); dof=col(lambda y:min(1,abs(y-720)/460))
    yy,xx=np.mgrid[0:H,0:W]; vig=(1-0.35*np.clip(((xx-W/2)/(W*0.75))**2+((yy-H*0.45)/(H*0.7))**2,0,1))[...,None]
    glow=np.clip(1-np.sqrt((xx-200)**2+(yy-300)**2)/1400,0,1)[...,None]*np.array([40,22,0],np.float32)
    DARK=np.array([30,14,10],np.float32); CREAM=(247,240,230); GOLD=(214,178,110)
    LEGACY=cfg.get('legacy_look',False)  # True = aspetto dei Reel fino al 04/12/2026 (niente ombra, sfumatura da 930, gancio in dissolvenza)
    def layer(items):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        for txt,y,sz,wt,cl in items: d.text((80,y),txt,font=font(sz,wt),fill=cl)
        if not LEGACY:  # alone scuro morbido dietro il testo (leggibilità sulla pergamena)
            a=im.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(10))
            sh=Image.new('RGBA',(W,H),(30,14,10,0)); sh.putalpha(a.point(lambda v:int(v*0.62)))
            im=Image.alpha_composite(sh,im)
        return np.asarray(im,dtype=np.float32)/255
    pill=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(pill); lf=font(34,600); lab=cfg['label']
    tw=d.textlength(lab,font=lf); d.rounded_rectangle([80,270,80+tw+52,334],radius=32,fill=(122,31,26,235)); d.text((106,279),lab,font=lf,fill=CREAM)
    PILL=np.asarray(pill,dtype=np.float32)/255
    hs=cfg.get('hook_size',96); L_title=layer([(l,1130+i*int(hs*1.18),hs,500,CREAM) for i,l in enumerate(cfg['hook'])])
    y=1000; L_tr=[]
    for e in cfg['translation']:
        it=[]
        for l in e['text']: it.append((l,y,56,400,CREAM)); y+=64
        L_tr.append(layer(it)); y+=34
    L_ctx=layer([(l,1150+i*72,54,500 if i==0 else 400,GOLD if i==0 else CREAM) for i,l in enumerate(cfg['context'])])
    qs=cfg.get('q_size',90); ql=[(l,1080+i*int(qs*1.18),qs,500,CREAM) for i,l in enumerate(cfg['question'])]
    ql.append(("Send this to someone who needs it.",1080+len(cfg['question'])*int(qs*1.18)+40,46,500,GOLD)); L_q=layer(ql)
    def fade(t,a,b,fi=0.25,fo=0.3): return ss(a,a+fi,t)*(1-ss(b-fo,b,t))
    trend=c['t0']
    segs=[(PILL,lambda t:1),(L_title,(lambda t:(1 if t<0.01 else ss(0,0.3,t))*(1-ss(tt['t1']-0.3,tt['t1'],t))) if LEGACY else (lambda t:1-ss(tt['t1']-0.3,tt['t1'],t)))]
    segs+=[(L_tr[i],(lambda s:lambda t:fade(t,s['t0'],trend))(trs[i])) for i in range(len(trs))]
    segs+=[(L_ctx,lambda t:fade(t,c['t0'],c['t1'])),(L_q,lambda t:fade(t,q['t0'],dur-0.05))]
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
       '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for nf in range(int(round(dur*FPS))):
        t=nf/FPS; cx,cy,h=cam(t); w=h*W/H
        x0=min(max(cx-w/2,0),SW-w); y0=min(max(cy-h/2,0),SH-h); box=(x0,y0,x0+w,y0+h)
        fr=scan.resize((W,H),Image.BICUBIC,box=box); xs=x0+(np.arange(W)+0.5)*w/W
        hl=np.zeros((H,W),np.float32); fo=1-ss(dur-0.9,dur-0.1,t)
        for g,ms,sw in zip(groups,masks,sweeps):
            for r,m,(a,b) in zip(g['lines'],ms,sw):
                pr=lin(a,b,t)
                if pr<=0: continue
                mc=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W,H),Image.BILINEAR,box=box),dtype=np.float32)/255
                if rtl: hl=np.maximum(hl,mc*(xs>r[2]-(r[2]-r[0])*pr)[None,:])
                else: hl=np.maximum(hl,mc*(xs<r[0]+(r[2]-r[0])*pr)[None,:])
        tz=ss(0.15,0.55,t)*(1-ss(1.7,2.2,t))
        if tz>0:
            m0=masks[0][0]; mc=np.asarray(Image.fromarray((m0*255).astype(np.uint8)).resize((W,H),Image.BILINEAR,box=box),dtype=np.float32)/255
            hl=np.maximum(hl,mc*tz)
        hl=hl[...,None]*fo
        small=fr.resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(2.5)).resize((W,H),Image.BILINEAR)
        img=np.asarray(fr,dtype=np.float32)*(1-dof)+np.asarray(small,dtype=np.float32)*dof
        img=img*(1-hl*0.55)+np.array([232,180,60],np.float32)*hl*0.55
        img=img*vig+glow; img=img*(1-grad)+DARK*grad; img=img*(1-top)+DARK*top
        for Lr,fn in segs:
            al=fn(t)
            if al>0.001: A=Lr[...,3:4]*al; img=img*(1-A)+Lr[...,:3]*255*A
        p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1])); name=sys.argv[2]
    T,dur=plan_timeline(cfg)
    for s in T: print(f"{s['kind']:5} {s['t0']:5.1f}-{s['t1']:5.1f}s  {s['bars']} batt.")
    print('durata',dur)
    music(T,dur,name+'.wav',cfg.get('music','mito'))
    render(cfg,T,dur,name+'-video.mp4')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',name+'-video.mp4','-i',name+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',name+'.mp4'])

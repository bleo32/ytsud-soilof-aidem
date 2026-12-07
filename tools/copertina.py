"""Copertina Dusty Folios (slide 1): scansione a tutta pagina, riga tradotta evidenziata in oro, gancio su sfumatura scura.
Uso: from copertina import cover; cover(scan, box, hook, label, out, highlights=[...], gs=...)
- box: ritaglio (x0,y0,x1,y1) nelle coordinate della scansione, rapporto 4:5; puo' uscire in basso/a destra (riempito di marrone scuro)
- highlights: rettangoli (x0,y0,x1,y1) nelle coordinate della scansione; angoli arrotondati e bordi sfumati
- gs: y (sulla slide 1080x1350) da cui parte la sfumatura scura"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/fonts/EBG.ttf'
DARK=(30,14,10)
def font(sz,w=None):
    f=ImageFont.truetype(F,sz)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def cover(scan,box,hook,label,out,highlights=(),gs=560,hook_size=84,hl_color=(232,180,60)):
    src=Image.open(scan).convert('RGB')
    W0=max(src.width,box[2]); H0=max(src.height,box[3])
    big=Image.new('RGB',(W0,H0),DARK); big.paste(src,(0,0))
    if box[3]>src.height:  # la scansione finisce prima del ritaglio: bordo inferiore sfumato nel marrone scuro
        f=int(src.height*0.22); fm=Image.new('L',(1,H0),0)
        for y in range(src.height-f,H0): fm.putpixel((0,y),int(255*min(1,(y-(src.height-f))/f)))
        big=Image.composite(Image.new('RGB',big.size,DARK),big,fm.resize(big.size))
    im=big.crop(box).resize((1080,1350),Image.LANCZOS)
    sx=1080/(box[2]-box[0]); sy=1350/(box[3]-box[1])
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for (x0,y0,x1,y1) in highlights:
        r=[(x0-box[0])*sx,(y0-box[1])*sy,(x1-box[0])*sx,(y1-box[1])*sy]
        d.rounded_rectangle(r,radius=min(22,(r[3]-r[1])/2),fill=120)
    m=m.filter(ImageFilter.GaussianBlur(4))
    gold=Image.new('RGB',im.size,tuple(hl_color)); im=Image.composite(gold,im,m)  # hl_color: chiaro per pagine dorate (029)
    g=Image.new('L',(1,1350))
    for y in range(1350):
        t=max(0,(y-gs)/(1000-gs)); g.putpixel((0,y),int(255*min(1,t)**0.9*0.95))
    g=g.resize((1080,1350))
    im=Image.composite(Image.new('RGB',im.size,DARK),im,g)
    d=ImageDraw.Draw(im)
    lf=font(30,600); tw=d.textlength(label,font=lf)
    d.rounded_rectangle([64,64,64+tw+48,64+58],radius=29,fill=(122,31,26))
    d.text((88,72),label,font=lf,fill=(247,240,230))
    hf=font(hook_size,500); lh=int(hook_size*1.1); y=1350-110-len(hook)*lh
    for line in hook:
        d.text((72,y),line,font=hf,fill=(247,240,230)); y+=lh
    sf=font(30,500)
    d.text((74,1350-86),'@dusty.folios',font=sf,fill=(214,178,110))
    s='swipe →'; d.text((1080-74-d.textlength(s,font=sf),1350-86),s,font=sf,fill=(214,178,110))
    im.save(out,quality=88)

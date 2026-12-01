from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/fonts/EBG.ttf'
def font(sz,w=None):
    f=ImageFont.truetype(F,sz)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def cover(scan,box,hook,label,out,highlights=(),gs=560):
    im=Image.open(scan).convert('RGB').crop(box).resize((1080,1350),Image.LANCZOS)
    sx=1080/(box[2]-box[0]); sy=1350/(box[3]-box[1])
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for (x0,y0,x1,y1) in highlights:
        d.rectangle([(x0-box[0])*sx,(y0-box[1])*sy,(x1-box[0])*sx,(y1-box[1])*sy],fill=(232,180,60,110))
    im=Image.alpha_composite(im.convert('RGBA'),ov)
    g=Image.new('L',(1,1350))
    for y in range(1350):
        t=max(0,(y-gs)/(1000-gs)); g.putpixel((0,y),int(255*min(1,t)**0.9*0.95))
    g=g.resize((1080,1350))
    dark=Image.new('RGBA',im.size,(30,14,10,255)); im=Image.composite(dark,im,g)
    d=ImageDraw.Draw(im)
    # top label pill
    lf=font(30,600); tw=d.textlength(label,font=lf)
    d.rounded_rectangle([64,64,64+tw+48,64+58],radius=29,fill=(122,31,26,235))
    d.text((88,72),label,font=lf,fill=(247,240,230))
    hf=font(84,500); y=1350-110-len(hook)*92
    for line in hook:
        d.text((72,y),line,font=hf,fill=(247,240,230)); y+=92
    sf=font(30,500)
    d.text((74,1350-86),'@dusty.folios',font=sf,fill=(214,178,110))
    s='swipe →'; d.text((1080-74-d.textlength(s,font=sf),1350-86),s,font=sf,fill=(214,178,110))
    im.convert('RGB').save(out,quality=88)

R='/home/claude/ytsud-soilof-aidem/posts/'
cover(R+'2026-12-01-1200-003/source-scan.jpg',(0,0,862,1078),["Why should a man die,","if sage grows","in his garden?"],'SALERNO · MEDIEVAL HEALTH POEM',R+'2026-12-01-1200-003/slide-01-cover.jpg',
  highlights=[(10,240,862,302),(10,322,862,392)])
cover(R+'2026-12-01-1730-004/source-scan.jpg',(260,0,1122,1077),["A Viking-age poem","on the one thing","that never dies."],'HÁVAMÁL · ICELAND · c. 1270',R+'2026-12-01-1730-004/slide-01-cover.jpg',
  highlights=[(445,450,1122,500),(300,508,668,558)],gs=780)
from PIL import Image
a=Image.open(R+'2026-12-01-1200-003/slide-01-cover.jpg').resize((540,675)); b=Image.open(R+'2026-12-01-1730-004/slide-01-cover.jpg').resize((540,675))
W=Image.new('RGB',(1110,675),'white'); W.paste(a,(0,0)); W.paste(b,(570,0)); W.save('/home/claude/oggi.jpg')

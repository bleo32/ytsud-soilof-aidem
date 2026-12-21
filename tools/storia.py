"""Storia Instagram Dusty Folios (1080x1920, dal 17/12/2026): la pagina del post del giorno, riga evidenziata, gancio grande e rimando al post.
Uso: from storia import story; story(scan, box, hook, label, out, highlights=[...], hl_color=...)
- box: lo stesso ritaglio 4:5 della copertina; qui viene allargato in altezza fino al 9:16 (stesso centro e stessa larghezza)
- foot: nei giorni senza carosello (dal 26/12/2026) "Full story in tonight's Reel"
- testo solo nella fascia centrale: liberi i 250 px in alto e i 340 px in basso (zone coperte dall'interfaccia delle storie)"""
from PIL import Image, ImageDraw, ImageFilter
from copertina import font, DARK
CREAM=(247,240,230); GOLD=(214,178,110); RED=(122,31,26)
def story(scan,box,hook,label,out,highlights=(),hl_color=(232,180,60),hook_size=96,kicker="FROM TODAY'S PAGE",foot="Full story in today's post",below=False):
    src=Image.open(scan).convert('RGB')
    w=box[2]-box[0]; h=round(w*16/9); cy=(box[1]+box[3])/2
    y0=round(cy-h*0.42)
    if highlights: y0=min(y0,round(min(r[1] for r in highlights)-380*w/1080))  # la riga evidenziata resta sotto l'etichetta
    if below: y0=round(min(r[1] for r in highlights)-below*w/1080)  # passo in fondo alla pagina: sotto resta il marrone scuro; below = altezza (px) della riga sullo schermo
    else: y0=min(y0,max(0,src.height-h))  # sopra la pagina, se serve, resta il marrone scuro
    b=(box[0],y0,box[2],y0+h)
    big=Image.new('RGB',(max(src.width,b[2])+abs(min(0,b[0])),max(src.height,b[3])-min(0,b[1])),DARK)
    oy=-min(0,b[1]); big.paste(src,(0,oy)); b=(b[0],b[1]+oy,b[2],b[3]+oy)
    im=big.crop(b).resize((1080,1920),Image.LANCZOS)
    s=1080/w
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for (x0,ya,x1,yb) in highlights:
        r=[(x0-b[0])*s,(ya+oy-b[1])*s,(x1-b[0])*s,(yb+oy-b[1])*s]
        d.rounded_rectangle(r,radius=min(22,(r[3]-r[1])/2),fill=120)
    im=Image.composite(Image.new('RGB',im.size,tuple(hl_color)),im,m.filter(ImageFilter.GaussianBlur(4)))
    g=Image.new('L',(1,1920))
    for y in range(1920):
        t=max(0,(y-900)/(1300-900)); g.putpixel((0,y),int(255*min(1,t)**0.9*0.95))
    im=Image.composite(Image.new('RGB',im.size,DARK),im,g.resize((1080,1920)))
    d=ImageDraw.Draw(im)
    lf=font(30,600); tw=d.textlength(label,font=lf)
    d.rounded_rectangle([72,260,72+tw+48,260+58],radius=29,fill=RED); d.text((96,268),label,font=lf,fill=CREAM)
    hf=font(hook_size,500); lh=int(hook_size*1.12)
    kf=font(34,600); ff=font(40,500)
    y=1920-340-60-len(hook)*lh-70
    d.text((76,y),kicker,font=kf,fill=GOLD); y+=70
    for line in hook: d.text((72,y),line,font=hf,fill=CREAM); y+=lh
    d.text((76,y+30),foot+' · @dusty.folios',font=ff,fill=GOLD)
    im.save(out,quality=90)

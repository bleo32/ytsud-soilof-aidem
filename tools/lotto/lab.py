import sys
from PIL import Image, ImageDraw, ImageFont
src,out=sys.argv[1],sys.argv[2]; x0,y0,x1,y1=map(int,sys.argv[3:7]); ys=[int(v) for v in sys.argv[7].split(',')] if len(sys.argv)>7 and sys.argv[7] else []
xs=[int(v) for v in sys.argv[8].split(',')] if len(sys.argv)>8 else []
rot=int(sys.argv[9]) if len(sys.argv)>9 else 0
im=Image.open(src).convert('RGB')
if rot: im=im.rotate(rot)
im=im.crop((x0,y0,x1,y1)); sc=min(1.0,1600/im.width); im=im.resize((int(im.width*sc),int(im.height*sc)))
d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/claude/fonts/EBG.ttf',24)
for y in ys: Y=(y-y0)*sc; d.line([(0,Y),(im.width,Y)],fill=(255,0,0),width=1); d.text((2,Y-26),str(y),fill=(255,0,0),font=f)
for x in xs: X=(x-x0)*sc; d.line([(X,0),(X,im.height)],fill=(0,0,255),width=1); d.text((X+2,2),str(x),fill=(0,0,255),font=f)
im.save(out)

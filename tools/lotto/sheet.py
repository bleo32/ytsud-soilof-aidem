import sys, subprocess, os
from PIL import Image
v, out = sys.argv[1], sys.argv[2]; ts=[float(t) for t in sys.argv[3:]]
ims=[]
for t in ts:
    f=f'/tmp/fr_{t}.png'; subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',v,'-frames:v','1','-vf','scale=300:-1',f]); ims.append(Image.open(f))
cols=6; rows=(len(ims)+cols-1)//cols; h=ims[0].height
c=Image.new('RGB',(300*cols,h*rows))
for k,i in enumerate(ims): c.paste(i,((k%cols)*300,(k//cols)*h))
c.save(out)

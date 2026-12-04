import sys, json, shutil, os
sys.path.insert(0,'/home/claude/ytsud-soilof-aidem/tools'); sys.path.insert(0,'/home/claude/ytsud-soilof-aidem/tools/reel')
from copertina import cover
from reel_engine import words
from PIL import Image
from posts_data import P
R='/home/claude/ytsud-soilof-aidem/posts/'
for p in P:
    d=R+f"{p['date']}-1600-{p['num']}/"; os.makedirs(d,exist_ok=True); p['dir']=d
    im=Image.open(p['page']).convert('RGB'); im.save(d+'source-page.jpg',quality=92)
    c=im.crop(p['s2crop']);
    if c.width>1680: c=c.resize((1680,round(c.height*1680/c.width)),Image.LANCZOS)
    c.save(d+'slide2-scan.jpg',quality=90)
    cover(d+'source-page.jpg',p['box'],p['hook'],p['label'],d+'slide-01-cover.jpg',p['hl'],p['gs'])
    r=p['reel']; cfg=dict(scan=d+'source-page.jpg',label=p['label'],hook=r['hook'],hook_size=r.get('hook_size',100),
        wide=r['wide'],mid=r['mid'],groups=r['groups'],translation=[{'text':t} for t in r['translation']],context=r['context'],question=r['question'])
    for k in ('rtl','radius','q_size'):
        if k in r: cfg[k]=r[k]
    json.dump(cfg,open(f"/home/claude/ytsud-soilof-aidem/tools/reel/cfg_{p['num']}.json",'w'),ensure_ascii=False,indent=1)
    print(p['num'], d.split('/')[-2], 'ok', [words(t) for t in r['translation']], words(r['context']), words(r['question']))

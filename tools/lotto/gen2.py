import sys, json
sys.path.insert(0,'/home/claude/ytsud-soilof-aidem/tools'); sys.path.insert(0,'/home/claude/ytsud-soilof-aidem/tools/reel')
from copertina import cover
from posts_data import P
R='/home/claude/ytsud-soilof-aidem/posts/'
covers=sys.argv[1].split(','); cfgs=sys.argv[2].split(',')
for p in P:
    d=R+f"{p['date']}-1600-{p['num']}/"
    if p['num'] in covers:
        cover(d+'source-page.jpg',p['box'],p['hook'],p['label'],d+'slide-01-cover2.jpg',p['hl'],p['gs']); print('cover',p['num'])
    if p['num'] in cfgs:
        f=f"/home/claude/ytsud-soilof-aidem/tools/reel/cfg_{p['num']}.json"; cfg=json.load(open(f)); r=p['reel']
        cfg['groups']=r['groups']; cfg['translation']=[{'text':t} for t in r['translation']]
        json.dump(cfg,open(f,'w'),ensure_ascii=False,indent=1); print('cfg',p['num'])

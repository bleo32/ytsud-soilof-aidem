import json, math
BAR=2.4; BEAT=0.6
cfg=json.load(open('/home/user/ytsud-soilof-aidem/tools/reel/cfg_v2_024n.json'))
D=json.load(open('vo/dur.json'))
def seglen(lines, vd, pad=0.6):
    old=len(' '.join(lines))/15+1.0
    return math.ceil(max(vd+pad, 0.7*old)/BEAT-1e-9)*BEAT
texts=[cfg['hook']]+[b['text'] for b in cfg['blocks']]+[cfg['twist']]
L=[seglen(t,d) for t,d in zip(texts,D[:12])]
q=seglen(cfg['question']+[cfg['cta']],D[12],1.2)
tot=sum(L)+q; q+= (math.ceil(tot/BAR-1e-9)*BAR - tot)
cfg['hook_bars']=L[0]/BAR
for b,l in zip(cfg['blocks'],L[1:12]): b['bars']=l/BAR
cfg['twist_bars']=L[12]/BAR if len(L)>12 else L[-1]/BAR
cfg['twist_bars']=L[11]/BAR if False else cfg['twist_bars']
cfg['q_bars']=q/BAR
t=0; starts=[]
for l in L+[q]: starts.append(round(t,3)); t+=l
print('durate',L,q,'totale',round(t,2),'(prima 88.8)')
json.dump(starts,open('vo/starts.json','w'))
json.dump(cfg,open('/home/user/ytsud-soilof-aidem/tools/reel/cfg_v2_024v.json','w'),ensure_ascii=False,indent=1)

# Genera cartelle, copertine, ritagli della slide 2 e schede Reel v2 per i post di posts_data3.py
# Uso: python3 gen_v4.py [033]  (come gen_v3 + gancio a 104 px, storia e campo reveal)
import sys, json, os
sys.path.insert(0, '/home/claude/ytsud-soilof-aidem/tools'); sys.path.insert(0, '/home/claude/ytsud-soilof-aidem/tools/reel')
from copertina import cover
from reel_engine import words, font
from PIL import Image
from posts_data4 import P
R = '/home/claude/ytsud-soilof-aidem/posts/'
only = sys.argv[1].split(',') if len(sys.argv) > 1 else None
SZ = dict(hook=100, text=80, twist=72, question=84, cta=50)
def width(lines, sz): return max(font(sz, 500).getlength(l) for l in lines)
for p in P:
    if only and p['num'] not in only: continue
    d = R + f"{p['date']}-{p['hhmm']}-{p['num']}/"; os.makedirs(d, exist_ok=True)
    im = Image.open(p['page']).convert('RGB'); im.save(d + 'source-page.jpg', quality=92)
    c = im.crop(p['s2crop'])
    if c.width > 1680: c = c.resize((1680, round(c.height * 1680 / c.width)), Image.LANCZOS)
    c.save(d + 'slide2-scan.jpg', quality=90)
    cover(d + 'source-page.jpg', p['box'], p['hook'], p['label'], d + 'slide-01-cover.jpg', p['hl'], p['gs'], hook_size=p.get('hook_size', 84), hl_color=p.get('hl_color', (232, 180, 60)))
    r = p['reel']
    cfg = dict(scan=d + 'source-page.jpg', label=p['label'], wide=r['wide'], mid=r['mid'], groups=r['groups'],
               hook=r['hook'], hook_size=r.get('hook_size', 100), blocks=r['blocks'], twist=r['twist'],
               cta=r['cta'], question=r['question'], music=p['music'])
    for k in ('twist_group', 'twist_bars', 'rtl', 'radius', 'hl_color', 'hl_alpha', 'camera', 'pad_top', 'reveal'):
        if k in r: cfg[k] = r[k]
    json.dump(cfg, open(f"/home/claude/ytsud-soilof-aidem/tools/reel/cfg_v2_{p['num']}.json", 'w'), ensure_ascii=False, indent=1)
    wd = dict(hook=width(r['hook'], 100), text=max(width(b['text'], 80) for b in r['blocks']), twist=width(r['twist'], 72),
              question=width(r['question'], 84), cta=width([r['cta']], 50))
    print(p['num'], 'parole: gancio', words(r['hook']), 'frase', [words(b['text']) for b in r['blocks']], 'colpo', words(r['twist']),
          'domanda', words(r['question']), '| larghezze', {k: round(v) for k, v in wd.items()}, '| max 920')
    from storia import story
    story(d + 'source-page.jpg', p['box'], p['hook'], p['label'], d + 'story-01.jpg', p['hl'], hl_color=p.get('hl_color', (232, 180, 60)))
    print('copertina: larghezza gancio', round(max(font(104, 500).getlength(l) for l in p['hook'])), '| max 936')

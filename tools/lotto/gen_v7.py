# Genera cartelle, copertine (solo giorni con carosello), ritagli della slide 2, storie e schede Reel v2 per posts_data7.py
# Uso: python3 gen_v7.py [034,036]   Controlla anche le larghezze dei testi (Reel 920 px, copertina 936 px, etichetta del Reel).
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE); ROOT = os.path.dirname(TOOLS)
sys.path[:0] = [TOOLS, os.path.join(TOOLS, 'reel'), HERE]
from PIL import Image, ImageDraw, ImageFilter
from copertina import cover
from storia import story
from reel_engine import font, words
from posts_data7 import P

only = sys.argv[1].split(',') if len(sys.argv) > 1 else None
def width(lines, sz, w=500): return max(font(sz, w).getlength(l) for l in lines)

def soften(im, zones):
    """Righe da non mettere in evidenza (insulti volgari): fuori fuoco come nel resto del Reel, bordi sfumati."""
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    for z in zones: d.rectangle(z, fill=255)
    return Image.composite(im.filter(ImageFilter.GaussianBlur(11)), im, m.filter(ImageFilter.GaussianBlur(5)))

for p in P:
    if only and p['num'] not in only: continue
    d = f"{ROOT}/posts/{p['folder']}/"; os.makedirs(d, exist_ok=True)
    im = Image.open(p['page']).convert('RGB'); im.save(d + 'source-page.jpg', quality=92)
    scan = d + 'source-page.jpg'
    if p.get('soft'):
        scan = d + 'reel-page.jpg'; soften(im, p['soft']).save(scan, quality=92)
    if 't_post' in p:
        c = im.crop(p['s2crop'])
        if c.width > 1680: c = c.resize((1680, round(c.height * 1680 / c.width)), Image.LANCZOS)
        c.save(d + 'slide2-scan.jpg', quality=90)
        cover(scan, p['box'], p['hook'], p['label'], d + 'slide-01-cover.jpg', p['hl'], p['gs'], hook_size=104)
        assert width(p['hook'], 104) <= 936, (p['num'], 'copertina', width(p['hook'], 104))
    foot = "Full story in today's post" if 't_post' in p else "Full story in tonight's Reel"
    story(scan, p['box'], p['hook'], p['label'], d + 'story-01.jpg', p['hl'], foot=foot, below=p.get('story_below', False),
          hl_color=p.get('hl_color', (232, 180, 60)))
    r = p['reel']
    cfg = dict(scan=scan, label=p['label'], series=p['series'], hook_size=100, reveal='all', music=p['music'], **r)
    json.dump(cfg, open(f"{TOOLS}/reel/cfg_v2_{p['num']}.json", 'w'), ensure_ascii=False, indent=1)
    wd = dict(gancio=width(r['hook'], 100), frase=max(width(b['text'], 80) for b in r['blocks']), colpo=width(r['twist'], 72),
              domanda=width(r['question'], 84), invito=width([r['cta']], 50), storia=width(p['hook'], 96),
              etichetta=width([p['series'].upper() + '  ·  ' + p['label']], 34, 600) + 52)
    print(p['num'], {k: round(v) for k, v in wd.items()}, 'parole', words(r['hook']), [words(b['text']) for b in r['blocks']], words(r['twist']))
    bad = {k: round(v) for k, v in wd.items() if v > 940}
    if bad: print('  TROPPO LARGO', bad)

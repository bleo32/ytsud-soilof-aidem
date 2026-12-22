"""Reel v2 (prova del 04/12/2026): gancio 1 battuta, una frase grande che compare parola per parola
in sincronia con l'evidenziatore (2 battute per frase), colpo di scena 1 battuta, domanda + invito mirato 2 battute,
ritorno al primo fotogramma per ripartire senza stacco. Riusa musica e aspetto di reel_engine.py (che resta invariato).

Uso: python3 reel_v2.py scheda_v2.json /percorso/uscita_senza_estensione
Campi della scheda (oltre a scan, label, wide, mid, groups come nelle schede normali):
  hook: [righe]            gancio (max 8 parole)
  blocks: [{text:[righe], group: indice in groups oppure null}]   1 blocco = versione corta, 2 = media
  twist: [righe]           colpo di scena (max 10 parole)
  question: [righe], cta: "Send this to ..."
  reveal: "all"            facoltativo: frase intera subito invece che parola per parola (test dal 25/12/2026)
  vertical: true           facoltativo: scrittura in colonne (cinese, giapponese): l'evidenziatore scende dall'alto in basso
  hook_bars: n, blocks[].bars: n   facoltativi: battute del gancio e di ogni frase (Reel narrativo, prova del 19/12/2026)
  mid_cta: "Follow ..."    facoltativo: invito a seguire a metà Reel, in crema sotto il colpo di scena (dal 22/12/2026, 040 Rumi)
  q_bars: 1                facoltativo: domanda + invito in 1 battuta invece di 2 (Reel da 12 s, test dal 20/12/2026)
"""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, __import__('os').path.dirname(__file__))
import reel_engine as E
from reel_engine import BAR, W, H, FPS, font, ss, lin, words

CREAM = (247, 240, 230); GOLD = (214, 178, 110)
LINE_SZ, TWIST_SZ, Q_SZ, CTA_SZ = 80, 72, 84, 50


def plan(cfg):
    T = []; t = 0
    def seg(kind, nb, **k):
        nonlocal t; T.append(dict(kind=kind, t0=t, t1=t + nb * BAR, bars=nb, **k)); t += nb * BAR
    seg('title', cfg.get('hook_bars', 1))
    # 'bars' nel blocco (Reel narrativo, prova del 19/12/2026): battute della frase, di solito calcolate dalle parole
    for i, b in enumerate(cfg['blocks']): seg('tr', b.get('bars', 2), i=i)
    seg('ctx', cfg.get('twist_bars', 1))
    seg('q', cfg.get('q_bars', 2))  # 'q_bars': 1 = Reel da 12 s (test dal 20/12/2026)
    return T, t


def text_layer(items, x=80, k=None):
    """items: (testo, y, size, weight, colore). k = parole visibili (anche frazionario: l'ultima in dissolvenza);
    None = tutte. Restituisce RGBA float e il numero di parole."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); boxes = []; j = 0
    for txt, y, sz, wt, cl in items:
        f = font(sz, wt); d = ImageDraw.Draw(im); cx = x; sp = d.textlength(' ', font=f)
        for w in txt.split(' '):
            if not w: continue
            a = 1.0 if k is None else min(1.0, max(0.0, k - j)); wl = d.textlength(w, font=f)
            if a > 0:
                wi = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(wi).text((cx, y), w, font=f, fill=(*cl, int(255 * a)))
                im = Image.alpha_composite(im, wi)
            boxes.append((cx, y, cx + wl, y + int(sz * 1.25))); cx += wl + sp; j += 1
    a = im.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(10))
    sh = Image.new('RGBA', (W, H), (30, 14, 10, 0)); sh.putalpha(a.point(lambda v: int(v * 0.62)))
    im = Image.alpha_composite(sh, im)
    return np.asarray(im, dtype=np.float32) / 255, boxes


def stack(lines, y0, sz, wt=500, cl=CREAM, lh=1.2):
    return [(l, y0 + i * int(sz * lh), sz, wt, cl) for i, l in enumerate(lines)]


MAXV = 700      # velocità massima della pagina sullo schermo (px/s): oltre, l'occhio vede "salti"
MINLINE = 0.25  # durata minima della passata su una riga (s)


def movement(cfg, src, scan, groups, items, c, q, tg, dur):
    """Passate dell'evidenziatore e telecamera. Prima prova le inquadrature della scheda; se sono troppo veloci
    (o se le pause 'travel' mangiano tutto il tempo: causa dei salti del Reel 017, 09/12/2026) passa da sola
    all'inquadratura larga: tutte le righe della frase nel quadro, telecamera quasi ferma, si muove solo l'oro.
    Se anche così supera MAXV, ferma il rendering con un errore."""
    def build(auto, SW, SH):
        sweeps, shots = [], []
        for gi, s in items:
            if gi is None: sweeps.append(None); shots.append(None); continue
            g = groups[gi]; vert = cfg.get('vertical', False)
            L = [(r[3] - r[1]) if vert else (r[2] - r[0]) for r in g['lines']]; tot = sum(L)
            gap = 0.06 if auto else (g.get('travel', 0.7) if 'line_cams' in g else 0.0)
            span = min((s['t1'] - s['t0']) * 0.7 - gap * (len(L) - 1), max(2.2, tot / 450))
            acc = s['t0'] + 0.15; sw = []
            for l in L: d = span * l / tot; sw.append((acc, acc + d)); acc += d + gap
            sweeps.append(sw)
            X0 = min(r[0] for r in g['lines']); X1 = max(r[2] for r in g['lines'])
            Y0 = min(r[1] for r in g['lines']); Y1 = max(r[3] for r in g['lines'])
            h0 = g['line_cams'][0][0][2] if 'line_cams' in g else g['cam0'][2]
            h = min(max(h0, (X1 - X0) * 1.1 * H / W), SW * H / W, SH)
            shots.append(((X0 + X1) / 2, (Y0 + Y1) / 2 + 0.135 * h, h))
        wide = cfg['wide']; keys = [(0, *wide)]
        for (gi, s), sw, sh in zip(items, sweeps, shots):
            if gi is None: keys.append((s['t0'] + 0.8, *cfg['mid'])); continue
            g = groups[gi]
            if auto:
                keys.append((s['t0'], *sh)); keys.append((sw[-1][1], sh[0], sh[1], sh[2] * 0.97))
            elif 'line_cams' in g:
                keys.append((s['t0'], *g['line_cams'][0][0]))
                for (st, en), (c0, c1) in zip(sw, g['line_cams']): keys.append((st, *c0)); keys.append((en, *c1))
            else: keys.append((s['t0'], *g['cam0'])); keys.append((sw[-1][1], *g['cam1']))
        mid = list(cfg['mid'])
        if auto and shots and shots[-1]: mid[2] = max(mid[2], shots[-1][2] * 0.75)  # zoom di uscita più dolce
        if tg is None: keys.append((c['t0'] + (2.2 if auto else 0.6), *mid))
        keys.append((q['t0'] + 0.6 + (1.0 if auto else 0), cfg['mid'][0] + 40, cfg['mid'][1] - 10, mid[2]))
        keys.append((dur, *wide)); keys.sort(key=lambda k: k[0])
        def cam(t):
            for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
                if t <= t1: k = ss(t0, t1, t); return [x + (y - x) * k for x, y in zip(a, b)]
            return keys[-1][1:]
        def box(t):
            cx, cy, h = cam(t); w = h * W / H; return min(max(cx - w / 2, 0), SW - w), min(max(cy - h / 2, 0), SH - h), h
        # velocità vera sullo schermo, misurata in tre punti (contano anche gli zoom)
        vmax, tv = 0, 0
        for n in range(1, int(dur * FPS)):
            (xa, ya, ha), (xb, yb, hb) = box((n - 1) / FPS), box(n / FPS)
            for px, py in ((0, 300), (W, 300), (W / 2, 1000)):
                X, Y = xa + px * ha / H, ya + py * ha / H
                v = (((X - xb) * H / hb - px) ** 2 + ((Y - yb) * H / hb - py) ** 2) ** 0.5 * FPS
                if v > vmax: vmax, tv = v, n / FPS
        short = min(e - a for sw in sweeps if sw for a, e in sw) if any(sweeps) else 1
        return sweeps, cam, vmax, tv, short
    SW, SH = scan.size
    sweeps, cam, v, tv, short = build(False, SW, SH)
    if cfg.get('camera') != 'auto' and v <= MAXV and short >= MINLINE:
        print(f'telecamera: scheda, max {v:.0f} px/s'); return sweeps, cam, SH, scan
    scan = Image.new('RGB', (src.size[0], src.size[1] + 1500), (40, 24, 16)); scan.paste(src, (0, 0)); SW, SH = scan.size
    print(f'telecamera: scheda troppo veloce (max {v:.0f} px/s a {tv:.1f} s, riga più breve {short:.2f} s) -> inquadratura larga')
    sweeps, cam, v, tv, short = build(True, SW, SH)
    print(f'telecamera: larga, max {v:.0f} px/s a {tv:.1f} s, riga più breve {short:.2f} s')
    if v > MAXV or short < 0.1:  # a telecamera ferma una riga corta può passare in fretta
        raise SystemExit(f'ERRORE: movimento troppo veloce (limite {MAXV} px/s, riga {MINLINE} s): allargare wide/mid o accorciare la frase')
    return sweeps, cam, SH, scan


def pad_top(cfg, src):
    """Passo in cima alla pagina: aggiunge 'pad_top' pixel di carta vuota sopra, così la riga evidenziata
    può stare a 700 px dall'alto (a fuoco, sotto l'etichetta). Le coordinate della scheda restano quelle originali."""
    n = cfg['pad_top']; a = np.asarray(src, np.float32)
    edge = np.percentile(a[:40], 70, axis=0); k = 201
    edge = np.stack([np.convolve(np.pad(edge[:, i], k // 2, mode='edge'), np.ones(k) / k, 'valid') for i in range(3)], 1)
    top = np.repeat(edge[None], n, 0); m = 60  # sfumatura tra carta aggiunta e pagina
    al = np.linspace(0, 1, m)[:, None, None]; a = a.copy(); a[:m] = edge[None] * (1 - al) + a[:m] * al
    cfg = json.loads(json.dumps(cfg))
    for key in ('wide', 'mid'): cfg[key][1] += n
    for g in cfg['groups']:
        for r in g['lines']: r[1] += n; r[3] += n
        for c in [g[k2] for k2 in ('cam0', 'cam1') if k2 in g] + [x for pr in g.get('line_cams', []) for x in pr]: c[1] += n
    return cfg, Image.fromarray(np.concatenate([top, a]).astype(np.uint8))


def render(cfg, T, dur, out):
    # evidenziatore: oro al 55% (predefinito); 'hl_color'/'hl_alpha' nella scheda per pagine dorate (es. 029 Hafez)
    HLC = np.array(cfg.get('hl_color', [232, 180, 60]), np.float32); HLA = cfg.get('hl_alpha', 0.55)
    src = Image.open(cfg['scan']).convert('RGB')
    if cfg.get('pad_top'): cfg, src = pad_top(cfg, src)
    sw0, sh0 = src.size
    scan = Image.new('RGB', (sw0, sh0 + 700), (40, 24, 16)); scan.paste(src, (0, 0)); SW, SH = scan.size
    rtl = cfg.get('rtl', False); groups = list(cfg['groups'])
    tt = T[0]; trs = [s for s in T if s['kind'] == 'tr']; c = next(s for s in T if s['kind'] == 'ctx'); q = T[-1]
    def merge(gl):  # una frase su più gruppi della pagina: righe in fila, ognuna con la sua inquadratura
        if gl is None or isinstance(gl, int): return gl
        lines, cams = [], []
        for gi in gl:
            g = groups[gi]; lines += g['lines']
            if 'line_cams' in g: cams += g['line_cams']
            else:
                n = len(g['lines']); a, b = g['cam0'], g['cam1']
                for k in range(n): cams.append([[x + (y - x) * k / n for x, y in zip(a, b)], [x + (y - x) * (k + 1) / n for x, y in zip(a, b)]])
        groups.append(dict(lines=lines, line_cams=cams, travel=max(groups[gi].get('travel', 0.6) for gi in gl))); return len(groups) - 1
    blocks = [dict(b, group=merge(b.get('group'))) for b in cfg['blocks']]
    tg = merge(cfg.get('twist_group'))  # colpo di scena che è una frase tradotta: evidenziata anche lei
    items = [(b['group'], s) for b, s in zip(blocks, trs)] + ([(tg, c)] if tg is not None else [])
    sweeps, cam, SH, scan = movement(cfg, src, scan, groups, items, c, q, tg, dur)
    masks = {}
    def gmask(gi):
        if gi not in masks:
            ms = []
            for r in groups[gi]['lines']:
                m = Image.new('L', scan.size, 0); ImageDraw.Draw(m).rounded_rectangle(r, radius=cfg.get('radius', 18), fill=200)
                ms.append(np.asarray(m.filter(ImageFilter.GaussianBlur(6)), dtype=np.float32) / 255)
            masks[gi] = ms
        return masks[gi]
    
    col = lambda f: np.repeat(np.array([f(y) for y in range(H)], np.float32)[:, None], W, 1)[..., None]
    grad = col(lambda y: min(1, max(0, (y - 800) / 530)) ** 0.9 * 0.95); top = col(lambda y: max(0, (320 - y) / 320) * 0.55)
    dof = col(lambda y: min(1, abs(y - 720) / 460))
    yy, xx = np.mgrid[0:H, 0:W]; vig = (1 - 0.35 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.7)) ** 2, 0, 1))[..., None]
    glow = np.clip(1 - np.sqrt((xx - 200) ** 2 + (yy - 300) ** 2) / 1400, 0, 1)[..., None] * np.array([40, 22, 0], np.float32)
    DARK = np.array([30, 14, 10], np.float32)
    pill = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(pill); lab = cfg['label']
    ser = (cfg['series'].upper() + '  ·  ') if cfg.get('series') else ''  # serie in oro prima dell'etichetta (dal 21/12/2026)
    lsz = 34
    while lsz > 28 and font(lsz, 600).getlength(ser + lab) + 52 > 930: lsz -= 1  # etichetta lunga (serie + testo): un po' più piccola
    lf = font(lsz, 600); ly = 279 + (34 - lsz) * 0.65
    sw = d.textlength(ser, font=lf); tw = d.textlength(lab, font=lf) + sw
    d.rounded_rectangle([80, 270, 80 + tw + 52, 334], radius=32, fill=(122, 31, 26, 235))
    if ser: d.text((106, ly), ser, font=lf, fill=GOLD)
    d.text((106 + sw, ly), lab, font=lf, fill=CREAM)
    PILL = np.asarray(pill, dtype=np.float32) / 255
    hs = cfg.get('hook_size', 100)
    L_title, _ = text_layer(stack(cfg['hook'], 1100, hs, 500))
    L_blocks = [text_layer(stack(b['text'], 1080, LINE_SZ, 500)) for b in cfg['blocks']]
    tl = stack(cfg['twist'], 1100, TWIST_SZ, 500, GOLD)
    if cfg.get('mid_cta'): tl = tl + [(cfg['mid_cta'], 1100 + len(cfg['twist']) * int(TWIST_SZ * 1.2) + 36, CTA_SZ, 500, CREAM)]
    L_twist, _ = text_layer(tl)
    qi = stack(cfg['question'], 1060, Q_SZ, 500); yq = 1060 + len(cfg['question']) * int(Q_SZ * 1.2) + 36
    L_q, _ = text_layer(qi + [(cfg['cta'], yq, CTA_SZ, 500, GOLD)])
    # comparsa parola per parola: legata alla passata dell'evidenziatore (o, senza riga sulla pagina, a 3 parole al secondo)
    # scheda "reveal": "all" (test dal 25/12/2026) = la frase compare tutta insieme, l'evidenziatore scorre come sempre
    def reveal_k(i, t):
        s = trs[i]; n = len(L_blocks[i][1]); sw = sweeps[i]
        if cfg.get('reveal') == 'all': return n
        a, b = (sw[0][0], sw[-1][1]) if sw else (s['t0'] + 0.15, s['t0'] + 0.15 + n / 2.2)
        return n * lin(a - 0.1, b, t)
    cache = {}
    def block_layer(i, k):
        key = (i, min(len(L_blocks[i][1]) * 6, int(k * 6)))
        if cache.get(i, (None,))[0] != key:  # una sola voce per blocco: la comparsa va solo avanti
            cache[i] = (key, text_layer(stack(cfg['blocks'][i]['text'], 1080, LINE_SZ, 500), k=key[1] / 6)[0])
        return cache[i][1]
    def fade(t, a, b, fi=0.2, fo=0.25): return ss(a, a + fi, t) * (1 - ss(b - fo, b, t))
    LOOP = 0.45  # ultimi decimi: torna il gancio, così il Reel riparte senza stacco
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    first_g = next((b['group'] for b in blocks if b['group'] is not None), 0)
    for nf in range(int(round(dur * FPS))):
        t = nf / FPS; cx, cy, h = cam(t); w = h * W / H
        x0 = min(max(cx - w / 2, 0), SW - w); y0 = min(max(cy - h / 2, 0), SH - h); box = (x0, y0, x0 + w, y0 + h)
        fr = scan.resize((W, H), Image.BICUBIC, box=box); xs = x0 + (np.arange(W) + 0.5) * w / W; ys = y0 + (np.arange(H) + 0.5) * h / H
        hl = np.zeros((H, W), np.float32); fo = 1 - ss(dur - 0.9, dur - 0.2, t)
        for bi, ((gi, _s), sw) in enumerate(zip(items, sweeps)):
            if sw is None: continue
            g = groups[gi]
            nxt = trs[bi + 1] if bi + 1 < len(trs) and blocks[bi + 1]['group'] is None else None
            off = 1 - ss(nxt['t0'] - 0.1, nxt['t0'] + 0.3, t) if nxt else 1.0  # frase dopo senza riga sulla pagina: si spegne
            if off <= 0.001: continue
            for r, m, (a, bb) in zip(g['lines'], gmask(gi), sw):
                pr = lin(a, bb, t)
                if pr <= 0: continue
                mc = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR, box=box), dtype=np.float32) / 255
                if cfg.get('vertical'): hl = np.maximum(hl, off * mc * (ys < r[1] + (r[3] - r[1]) * pr)[:, None])
                elif rtl: hl = np.maximum(hl, off * mc * (xs > r[2] - (r[2] - r[0]) * pr)[None, :])
                else: hl = np.maximum(hl, off * mc * (xs < r[0] + (r[2] - r[0]) * pr)[None, :])
        tz = ss(0.1, 0.45, t) * (1 - ss(tt['t1'] - 0.5, tt['t1'], t))  # lampo d'oro sulla riga già durante il gancio
        if tz > 0:
            m0 = gmask(first_g)[0]; mc = np.asarray(Image.fromarray((m0 * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR, box=box), dtype=np.float32) / 255
            hl = np.maximum(hl, mc * tz)
        hl = hl[..., None] * fo
        small = fr.resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(2.5)).resize((W, H), Image.BILINEAR)
        img = np.asarray(fr, dtype=np.float32) * (1 - dof) + np.asarray(small, dtype=np.float32) * dof
        img = img * (1 - hl * HLA) + HLC * hl * HLA
        img = img * vig + glow; img = img * (1 - grad) + DARK * grad; img = img * (1 - top) + DARK * top
        layers = [(PILL, 1.0, None),
                  (L_title, max(1 - ss(tt['t1'] - 0.25, tt['t1'], t), ss(dur - LOOP, dur - 0.12, t)), None)]
        for i, s in enumerate(trs):
            al = fade(t, s['t0'], s['t1'])
            if al > 0.001: layers.append((block_layer(i, reveal_k(i, t)), al, None))
        layers.append((L_twist, fade(t, c['t0'], c['t1']), None))
        layers.append((L_q, ss(q['t0'], q['t0'] + 0.2, t) * (1 - ss(dur - LOOP - 0.35, dur - LOOP, t)), None))
        for Lr, al, rm in layers:
            if al > 0.001:
                A = Lr[..., 3:4] * al
                if rm is not None: A = A * rm
                img = img * (1 - A) + Lr[..., :3] * 255 * A
        p.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); name = sys.argv[2]
    T, dur = plan(cfg)
    for s in T: print(f"{s['kind']:5} {s['t0']:5.1f}-{s['t1']:5.1f}s  {s['bars']} batt.")
    print('durata', dur, '| parole: gancio', words(cfg['hook']), 'frasi', [words(b['text']) for b in cfg['blocks']], 'colpo', words(cfg['twist']))
    TM = [dict(s, kind='zoom') if s['kind'] == 'title' else s for s in T]  # musica: tamburo e flauto già dal gancio
    E.music(TM, dur, name + '.wav', cfg.get('music', 'mito'))
    render(cfg, T, dur, name + '-video.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', name + '-video.mp4', '-i', name + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-t', f'{dur:.3f}', '-movflags', '+faststart', name + '.mp4'])

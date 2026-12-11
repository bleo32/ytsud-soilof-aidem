"""Musica "Persia" per i Reel (stile 'persia' nella scheda: "music": "persia").
Stessa logica a battute della "mito" (100 BPM, 1 battuta = 2,4 s, ultima battuta di cadenza
così il Reel riparte senza stacco), con colori persiani:
  - modo Hijaz su Re (Re Mi♭ Fa♯ Sol La Si♭ Do): accordi Re – Sol m – Mi♭ – Do m a ciclo,
    l'ultima battuta è sempre Do m (Do m → Re alla ripartenza, cadenza tipica dell'Hijaz);
  - oud (corda pizzicata grave e morbida) con tremolo "riz" sul primo tempo;
  - ney (flauto di canna con molto soffio, note che scivolano, abbellimenti, eco ampia);
  - daf (tamburo a cornice con anelli): colpo grave al centro, colpo secco e sonagli sul bordo;
  - santur (salterio a martelletti, brillante) a sedicesimi su contesto e domanda;
  - bordone Re–La sotto tutto.
Musica generata, senza diritti di terzi.
"""
import numpy as np
import mhelp as M

BAR = 2.4

CH = {'D': [50, 57, 62, 66, 69], 'Gm': [43, 55, 58, 62, 67], 'Eb': [51, 58, 63, 67, 70], 'Cm': [48, 55, 60, 63, 67]}
CYC = ['D', 'Gm', 'Eb', 'Cm']
MEL = {'D': [(0, 81, 1.5), (1.5, 79, .5), (2, 78, 1), (3, 75, 1)],
       'Gm': [(0, 79, 1), (1, 78, .5), (1.5, 79, .5), (2, 82, 1.5), (3.5, 81, .5)],
       'Eb': [(0, 82, 1), (1, 81, .5), (1.5, 79, .5), (2, 75, 2)],
       'Cm': [(0, 75, 1), (1, 74, .5), (1.5, 75, .5), (2, 78, 1), (3, 74, 1)]}
HI = {'D': [(0, 86, 1), (1, 84, .5), (1.5, 82, .5), (2, 81, 1), (3, 79, 1)],
      'Gm': [(0, 82, 1), (1, 81, .5), (1.5, 79, .5), (2, 78, 1), (3, 79, 1)],
      'Eb': [(0, 84, 1), (1, 82, .5), (1.5, 81, .5), (2, 79, 2)],
      'Cm': [(0, 79, 1), (1, 78, .5), (1.5, 75, .5), (2, 74, 2)]}
ARP = [0, 2, 1, 3, 2, 4, 3, 2]


def oud(m, L=1.4, g=1):
    return g * (M.ks(m, L, 0.9978, 0.42, 3) + 0.25 * M.ks(m - 12, L, 0.997, 0.4, 4))


def santur(m, L=0.9, g=1):
    x = M.ks(m, L, 0.9982, 0.85, 1); h = M.ks(m + 12, L * 0.8, 0.998, 0.9, 1); x[:len(h)] += 0.6 * h
    return g * x


def ney(m, L, g=1, grace=None):
    return M.wind(m, L, g, breath=0.22, harm=(0.06, 0.05, 0.01), slide=1.5 if L >= 0.6 else 0, grace=grace, vibd=0.014)


def daf_bak(g=1):
    t = M.tt(0.35)
    x = M.rng.standard_normal(len(t)); x = x - M.lp(x, 4)
    hit = x * np.exp(-t * 60)
    jing = sum(np.sin(2 * np.pi * f * t + p) for f, p in [(5200, 0), (6900, 1), (8300, 2), (9700, 3)]) * np.exp(-t * 14)
    jing = jing * (1 + 0.5 * M.rng.standard_normal(len(t))) * 0.08
    return g * (0.8 * hit + jing + 0.3 * np.sin(2 * np.pi * 300 * t) * np.exp(-t * 40))


def daf_dum(g=1):
    x = M.doum(g); j = daf_bak(0.25 * g); x[:len(j)] += j
    return x


def music(T, dur, out):
    M.n = int(M.sr * dur); n = M.n; B = M.B
    nb = int(round(dur / BAR)); o = np.zeros(n); t = np.arange(n) / M.sr; mo = np.zeros(n)

    def segof(b):
        for s in T:
            if s['t0'] <= b * BAR + 0.01 < s['t1']:
                return s

    for b in range(nb):
        c = CYC[b % 4] if b < nb - 1 else 'Cm'; ch = CH[c]; s = segof(b)
        first = abs(s['t0'] - b * BAR) < 0.01; k = s['kind']
        lg = .13 if k == 'ctx' else .24
        # oud: tremolo (riz) sulla tonica del primo tempo, poi figura spezzata
        for j in range(4):
            M.add(o, oud(ch[0] + 12, 0.35, lg * 0.6), b * BAR + j * B / 8)
        for j, ix in enumerate(ARP[2:], start=2):
            M.add(o, oud(ch[ix], 1.3, lg), b * BAR + j * B / 2)
        if k in ('ctx', 'q'):
            for j in range(16):
                M.add(o, santur(ch[[2, 3, 4, 3][j % 4]] + 12, 0.7, 0.06), b * BAR + j * B / 4)
        if k in ('zoom', 'tr', 'q'):
            M.add(o, daf_dum(0.7), b * BAR); M.add(o, daf_dum(0.45), b * BAR + 2.5 * B)
            for p, g in [(1, 0.35), (1.5, 0.18), (3, 0.35), (3.5, 0.22)]:
                M.add(o, daf_bak(g), b * BAR + p * B)
        mel = None
        if k == 'tr' and first: mel = MEL[c]
        if k == 'zoom': mel = MEL[c]
        if k == 'q': mel = HI[c]
        if mel:
            for bb, m, d in mel:
                gr = m + 1 if d >= 1 else None
                M.add(mo, ney(m, d * B, 0.17, grace=gr), b * BAR + bb * B)
    for s in T:
        if s['kind'] in ('zoom', 'ctx', 'q') or (s['kind'] == 'tr' and s['i'] == 0):
            M.add(o, daf_dum(0.95), s['t0'])
    o += 0.05 * (np.sin(2 * np.pi * 73.42 * t) + 0.6 * np.sin(2 * np.pi * 110 * t) + 0.2 * np.sin(2 * np.pi * 146.83 * t)) * (0.5 + 0.5 * np.clip(t / BAR, 0, 1))
    o += M.echo(mo, 0.36, 0.3, 0.13)
    M.mix_out(o, out)

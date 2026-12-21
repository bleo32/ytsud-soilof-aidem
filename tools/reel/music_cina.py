"""Musica "Cina" per i Reel (scheda: "music": "cina"): versione a battute della traccia approvata in music_cn.py
(19,2 s fissi), così segue la durata di ogni Reel come "mito" e "persia".
  - guzheng (cetra pizzicata) in ottavi su quattro accordi, con glissando pentatonico a ogni cambio di scena;
  - dizi (flauto di bambù) con abbellimenti ed eco;
  - tamburo grave, blocchetto di legno e gong leggero; bordone Re-La.
Le ultime due battute sono sempre la frase finale della melodia, così il Reel riparte senza stacco.
Musica generata, senza diritti di terzi.
"""
import numpy as np
import mhelp as M

BAR = 2.4
PATS = [[50, 57, 62, 65, 69, 65, 62, 57], [48, 55, 60, 62, 67, 62, 60, 55],
        [53, 57, 60, 65, 69, 65, 60, 57], [55, 57, 62, 67, 69, 67, 62, 57]]
PENTA = [50, 53, 55, 57, 60, 62, 65, 67, 69, 72, 74, 77, 79, 81, 84, 86]
GRACE = {72: 74, 74: 77, 77: 79, 69: 72, 79: 81, 81: 84, 84: 86}
# (inizio in tempi, nota MIDI, durata in tempi): le stesse frasi di music_cn.py
BODY = [[(0, 72, 1), (1, 74, .5), (1.5, 77, .5), (2, 74, 1), (3, 72, 1)],
        [(0, 69, 1.5), (1.5, 72, .5), (2, 74, 2)],
        [(0, 77, 1), (1, 79, .5), (1.5, 77, .5), (2, 74, 1), (3, 72, 1)],
        [(0, 74, 2), (2, 69, 1), (3, 72, 1)]]
END = [[(0, 81, 1), (1, 84, .5), (1.5, 81, .5), (2, 79, 1), (3, 77, 1)],
       [(0, 79, 1), (1, 77, .5), (1.5, 74, .5), (2, 74, 2)]]


def zheng(m, L=1.6, g=1):
    return g * M.ks(m, L, 0.998, 0.6, 2)


def dizi(m, L, g=1, grace=None):
    return M.wind(m, L, g, breath=0.05, harm=(0.3, 0.15, 0.08), grace=grace, vibd=0.009)


def music(T, dur, out):
    M.n = int(M.sr * dur); n = M.n; B = M.B
    nb = int(round(dur / BAR)); o = np.zeros(n); t = np.arange(n) / M.sr; mo = np.zeros(n)

    def segof(b):
        for s in T:
            if s['t0'] <= b * BAR + 0.01 < s['t1']:
                return s

    for b in range(nb):
        tb = b * BAR; quiet = segof(b)['kind'] == 'ctx'
        for j, m in enumerate(PATS[b % 4]):
            M.add(o, zheng(m, 1.6, 0.12 if quiet else 0.2), tb + j * B / 2)
        if not quiet:
            M.add(o, M.doum(0.6), tb); M.add(o, M.doum(0.45), tb + 2.5 * B)
            for p in (1, 3):
                M.add(o, M.block(0.3, 750), tb + p * B)
        ph = END[b - (nb - 2)] if b >= nb - 2 else (None if quiet else BODY[b % 4])
        for bb, m, d in ph or []:
            M.add(mo, dizi(m, d * B, 0.14, GRACE.get(m) if d >= 1 else None), tb + bb * B)
    for s in T[1:]:
        for j, m in enumerate(PENTA):
            M.add(o, zheng(m, 1.0, 0.09), s['t0'] - 0.5 + j * 0.5 / len(PENTA))
        M.add(o, M.gong(0.12), s['t0'])
    o += 0.035 * (np.sin(2 * np.pi * 73.42 * t) + 0.5 * np.sin(2 * np.pi * 110 * t)) * (0.5 + 0.5 * np.clip(t / BAR, 0, 1))
    o += M.echo(mo, 0.3, 0.2, 0.07)
    M.mix_out(o, out)

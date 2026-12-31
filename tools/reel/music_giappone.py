"""Musica "Giappone" per i Reel (scheda: "music": "giappone"): versione a battute della traccia approvata in music_jp.py
(19,2 s fissi), così segue la durata di ogni Reel come "cina" e "persia".
  - koto in ottavi, scala "in" (Re Mi bemolle Sol La Si bemolle);
  - shakuhachi con note che scivolano dal basso ed eco ampia;
  - taiko radi, legnetti hyoshigi; bordone Re-La.
Le ultime due battute sono sempre la frase finale della melodia, così il Reel riparte senza stacco.
Musica generata, senza diritti di terzi.
"""
import numpy as np
import mhelp as M

BAR = 2.4
PATS = [[50, 57, 62, 63, 67, 63, 62, 57], [50, 55, 58, 62, 63, 62, 58, 55],
        [50, 57, 62, 63, 67, 63, 62, 57], [50, 57, 58, 62, 67, 62, 58, 57]]
# (inizio in tempi, nota MIDI, durata in tempi): le stesse frasi di music_jp.py
BODY = [[(0, 74, 1.5), (1.5, 75, .5), (2, 74, 1), (3, 69, 1)],
        [(0, 70, 1), (1, 69, .5), (1.5, 67, .5), (2, 69, 2)],
        [(0, 74, 1), (1, 75, 1), (2, 79, 1.5), (3.5, 75, .5)],
        [(0, 74, 2), (2, 70, 1), (3, 69, 1)]]
END = [[(0, 79, 1), (1, 81, 1), (2, 82, 1.5), (3.5, 81, .5)],
       [(0, 79, 1), (1, 75, 1), (2, 74, 2)]]


def koto(m, L=1.6, g=1):
    return g * M.ks(m, L, 0.9975, 0.7, 1)


def shaku(m, L, g=1, slide=0):
    return M.wind(m, L, g, breath=0.16, harm=(0.08, 0.03, 0), slide=slide, vibd=0.012)


def music(T, dur, out):
    M.n = int(M.sr * dur); n = M.n; B = M.B
    nb = int(round(dur / BAR)); o = np.zeros(n); t = np.arange(n) / M.sr; mo = np.zeros(n)

    def segof(b):
        for s in T:
            if s['t0'] <= b * BAR + 0.01 < s['t1']:
                return s

    k = 0
    for b in range(nb):
        tb = b * BAR; quiet = segof(b)['kind'] == 'ctx'
        for j, m in enumerate(PATS[b % 4]):
            if b == 0 and j % 2:
                continue
            M.add(o, koto(m, 1.5, 0.12 if quiet else 0.2), tb + j * B / 2)
        if not quiet and b:
            M.add(o, M.doum(0.8), tb); M.add(o, M.doum(0.5), tb + 3 * B); M.add(o, M.block(0.25, 1300), tb + 2 * B)
        if b >= nb - 2:
            ph = END[b - (nb - 2)]
        elif b == 0 or quiet:
            ph = []
        else:
            ph = BODY[k % 4]; k += 1
        for bb, m, d in ph:
            M.add(mo, shaku(m, d * B, 0.15, 1 if d >= 1 else 0), tb + bb * B)
    for s in T[1:]:
        M.add(o, M.doum(1.0), s['t0'])
    o += 0.04 * (np.sin(2 * np.pi * 73.42 * t) + 0.5 * np.sin(2 * np.pi * 110 * t)) * (0.5 + 0.5 * np.clip(t / BAR, 0, 1))
    o += M.echo(mo, 0.35, 0.28, 0.12)
    M.mix_out(o, out)

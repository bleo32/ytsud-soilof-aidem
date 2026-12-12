"""Musica "Europa" per i Reel (scheda: "music": "europa"): Europa medievale e rinascimentale.
Stessa logica a battute della "mito" (100 BPM, 1 battuta = 2,4 s, ultima battuta di cadenza):
  - modo dorico su Re (Re Mi Fa Sol La Si Do): accordi Re m – Sol – Do – La a ciclo
    (il Sol maggiore col si naturale dà il colore "antico"); l'ultima battuta è sempre La,
    così il Reel riparte senza stacco;
  - liuto (corda pizzicata chiara) a ottavi, con il basso sul primo e sul terzo tempo;
  - flauto dolce (suono puro, poco soffio, vibrato appena accennato);
  - tamburello da danza (tabor) leggero su zoom, frase e domanda;
  - organo positivo (accordi tenuti) su colpo di scena e domanda, al posto del clavicembalo;
  - campana a ogni cambio di scena, al posto del colpo grave;
  - bordone Re–La sotto tutto (come una ghironda).
Musica generata, senza diritti di terzi.
"""
import numpy as np
import mhelp as M

BAR = 2.4

CH = {'Dm': [50, 57, 62, 65, 69], 'G': [43, 55, 59, 62, 67], 'C': [48, 55, 60, 64, 67], 'A': [45, 52, 57, 61, 64]}
CYC = ['Dm', 'G', 'C', 'A']
MEL = {'Dm': [(0, 74, 1), (1, 76, .5), (1.5, 77, .5), (2, 81, 1.5), (3.5, 79, .5)],
       'G': [(0, 79, 1), (1, 81, .5), (1.5, 83, .5), (2, 86, 1), (3, 83, 1)],
       'C': [(0, 84, 1), (1, 83, .5), (1.5, 81, .5), (2, 79, 1), (3, 76, 1)],
       'A': [(0, 77, 1), (1, 76, 1), (2, 73, 2)]}
HI = {'Dm': [(0, 86, 1), (1, 84, .5), (1.5, 83, .5), (2, 81, 1), (3, 77, 1)],
      'G': [(0, 83, 1), (1, 86, 1), (2, 84, .5), (2.5, 83, .5), (3, 81, 1)],
      'C': [(0, 84, 1.5), (1.5, 83, .5), (2, 79, 2)],
      'A': [(0, 81, 1), (1, 79, .5), (1.5, 77, .5), (2, 76, 2)]}
ARP = [0, 2, 3, 4, 1, 3, 2, 4]


def lute(m, L=1.4, g=1):
    return g * M.ks(m, L, 0.9972, 0.62, 2)


def recorder(m, L, g=1):
    return M.wind(m, L, g, breath=0.035, harm=(0.05, 0.02, 0.0), vibd=0.003)


def organ(ms, L, g=1):
    t = M.tt(L)
    env = np.minimum(1, t / 0.12) * np.clip((L - t) / 0.25, 0, 1)
    x = sum(np.sin(2 * np.pi * M.nf(m) * t) + 0.5 * np.sin(4 * np.pi * M.nf(m) * t) + 0.25 * np.sin(6 * np.pi * M.nf(m) * t) for m in ms)
    return g * x * env / len(ms)


def bell(g=1, f0=587.3, L=2.2):
    t = M.tt(L)
    parts = [(0.5, 0.6, 1.2), (1.0, 1.0, 2.0), (1.2, 0.5, 2.6), (1.5, 0.35, 3.0), (2.0, 0.45, 3.5), (2.5, 0.2, 4.5), (3.0, 0.15, 5.5)]
    x = sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t * d) for r, a, d in parts)
    return g * x * np.minimum(1, t / 0.003)


def tabor(g=1):
    t = M.tt(0.25)
    x = M.rng.standard_normal(len(t)); x = M.lp(x, 3)
    return g * (0.6 * x * np.exp(-t * 30) + 0.8 * np.sin(2 * np.pi * (180 + 60 * np.exp(-t * 40)) * t) * np.exp(-t * 18))


def music(T, dur, out):
    M.n = int(M.sr * dur); n = M.n; B = M.B
    nb = int(round(dur / BAR)); o = np.zeros(n); t = np.arange(n) / M.sr; mo = np.zeros(n)

    def segof(b):
        for s in T:
            if s['t0'] <= b * BAR + 0.01 < s['t1']:
                return s

    for b in range(nb):
        c = CYC[b % 4] if b < nb - 1 else 'A'; ch = CH[c]; s = segof(b)
        first = abs(s['t0'] - b * BAR) < 0.01; k = s['kind']
        lg = .12 if k == 'ctx' else .22
        for j, ix in enumerate(ARP):
            gj = lg * (1.25 if j in (0, 4) else 1.0)
            M.add(o, lute(ch[ix] + (12 if ix > 0 else 0), 1.3, gj), b * BAR + j * B / 2)
        if k in ('ctx', 'q'):
            M.add(o, organ([ch[1] + 12, ch[2] + 12, ch[3] + 12], BAR + 0.1, 0.10), b * BAR)
        if k in ('zoom', 'tr', 'q'):
            for p, g in [(0, 0.55), (2, 0.4)]:
                M.add(o, tabor(g), b * BAR + p * B)
            for p in (1, 3, 3.5):
                M.add(o, M.tek(0.08), b * BAR + p * B)
        mel = None
        if k == 'tr' and first: mel = MEL[c]
        if k == 'zoom': mel = MEL[c]
        if k == 'q': mel = HI[c]
        if mel:
            for bb, m, d in mel:
                M.add(mo, recorder(m, d * B, 0.15), b * BAR + bb * B)
    for s in T:
        if s['kind'] in ('zoom', 'ctx', 'q') or (s['kind'] == 'tr' and s['i'] == 0):
            M.add(o, bell(0.16), s['t0']); M.add(o, M.doum(0.35), s['t0'])
    o += 0.04 * (np.sin(2 * np.pi * 73.42 * t) + 0.6 * np.sin(2 * np.pi * 110 * t) + 0.3 * np.sin(2 * np.pi * 146.83 * t)) * (0.5 + 0.5 * np.clip(t / BAR, 0, 1))
    o += M.echo(mo, 0.32, 0.25, 0.1)
    M.mix_out(o, out)

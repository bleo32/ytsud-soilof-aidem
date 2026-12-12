"""Melodia antica vera n. 1 (scheda: "music": "seikilos"): Epitaffio di Seicilo, I-II secolo d.C.
La più antica composizione completa giunta fino a noi con la sua notazione, incisa su una stele
funeraria trovata a Tralle (oggi Aydın, Turchia) nel 1883; oggi al Museo Nazionale di Danimarca, Copenaghen.

Melodia: trascrizione moderna standard della notazione greca della stele (6/8, una battuta di Seicilo =
una battuta del Reel, 2,4 s; semiminima puntata = 50). Note confrontate su tre trascrizioni indipendenti
in pubblico dominio o libere (Chinasaur 2005 su Wikimedia Commons, dichiarata public domain; hymnsinger;
Euterpes). La composizione è in pubblico dominio; l'esecuzione sintetizzata qui è nostra.

Strumenti (tutti greci antichi, niente armonia moderna: solo bordone, come nella prassi antica):
  - aulos (doppio flauto ad ancia): una canna suona la melodia, l'altra tiene il bordone su La;
  - lira (kithara) pizzicata in 6/8 su La e Mi; durante il contesto la lira prende la melodia, piano;
  - tympanon (tamburo a cornice) in 6/8 su zoom, frase e domanda; colpo grave a ogni cambio di scena.
Ordine delle battute: le prime nb-2 battute scorrono le battute 1-6 della melodia, le ultime due sono
sempre 7-8 (cadenza su Mi), così il Reel finisce sulla chiusa e riparte dal La iniziale senza stacco.
Breve (6 battute) = 1 2 3 4 7 8; media (8 battute) = melodia intera.
"""
import numpy as np
import mhelp as M

BAR = 2.4
E8 = BAR / 6  # durata di una croma

# (inizio in crome, nota MIDI, durata in crome); La4 = 69
SEIK = [
    [(0, 69, 1), (1, 76, 2), (3, 76, 3)],                               # Hó-son zēs
    [(0, 73, 1), (1, 74, 1), (2, 76, 1), (3, 74, 3)],                   # phai-nou
    [(0, 73, 2), (2, 74, 1), (3, 76, 1), (4, 74, 1), (5, 73, 1)],       # mē-dèn hó-lōs sù
    [(0, 71, 1), (1, 69, 2), (3, 71, 1), (4, 67, 2)],                   # ly-poû
    [(0, 69, 1), (1, 73, 1), (2, 76, 1), (3, 74, 1), (4, 73, 1), (5, 74, 1)],  # pròs o-lí-gon és-ti
    [(0, 73, 1), (1, 69, 2), (3, 71, 1), (4, 67, 2)],                   # tò zēn
    [(0, 69, 1), (1, 73, 1), (2, 71, 1), (3, 74, 1), (4, 76, 1), (5, 73, 1)],  # tò té-los ho khró-nos
    [(0, 69, 1), (1, 69, 2), (3, 69, 1), (4, 66, 1), (5, 64, 1)],       # a-pai-teî
]


def order(nb):
    head = [i % 6 for i in range(max(0, nb - 2))]
    return (head + [6, 7])[-nb:] if nb >= 2 else [7]


def aulos(m, L, g=1, drone=False):
    """Ancia doppia: armoniche ricche (suono nasale), attacco netto, vibrato leggero, un filo di soffio."""
    t = M.tt(L + 0.08); f = M.nf(m)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - 0.15) / 0.3, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / M.sr
    amps = [1, .62, .55, .32, .26, .15, .1, .06] if not drone else [1, .5, .3, .15, .08]
    x = sum(a * np.sin((k + 1) * ph) for k, a in enumerate(amps) if (k + 1) * f < 9000)
    a = np.minimum(1, t / (0.035 if not drone else 0.3)) * np.clip((L + 0.08 - t) / 0.1, 0, 1)
    br = M.lp(M.rng.standard_normal(len(t)), 3) * 0.03
    return g * (x / sum(amps) + br) * a


def music(T, dur, out):
    M.n = int(M.sr * dur); n = M.n
    nb = int(round(dur / BAR)); o = np.zeros(n); mo = np.zeros(n); t = np.arange(n) / M.sr
    seq = order(nb)

    def segof(b):
        for s in T:
            if s['t0'] <= b * BAR + 0.01 < s['t1']:
                return s

    for b in range(nb):
        s = segof(b); k = s['kind']; t0 = b * BAR; mel = SEIK[seq[b]]
        quiet = k == 'ctx'
        # lira: bassi La/Mi sui due tempi, pizzichi leggeri sulle crome intermedie
        lg = 0.13 if quiet else 0.22
        M.add(o, M.lyre(45, 1.6, lg * 1.2), t0); M.add(o, M.lyre(52, 1.4, lg * 0.8), t0 + 0.02)
        M.add(o, M.lyre(52, 1.4, lg), t0 + 3 * E8); M.add(o, M.lyre(57, 1.2, lg * 0.7), t0 + 3 * E8 + 0.02)
        for p, mm in [(1, 64), (2, 69), (4, 64), (5, 69)]:
            M.add(o, M.lyre(mm, 0.9, lg * 0.45), t0 + p * E8)
        # tympanon in 6/8
        if k in ('zoom', 'tr', 'q'):
            M.add(o, M.doum(0.6), t0); M.add(o, M.doum(0.35), t0 + 3 * E8)
            for p in (2, 5):
                M.add(o, M.tek(0.1), t0 + p * E8)
            M.add(o, M.tek(0.06), t0 + 4.5 * E8)
        # melodia
        for st, m, d in mel:
            if quiet:
                M.add(mo, M.lyre(m + 12, max(0.8, d * E8 + 0.4), 0.16), t0 + st * E8)
            else:
                M.add(mo, aulos(m, d * E8, 0.19 if k == 'q' else 0.17), t0 + st * E8)
        # seconda canna dell'aulos: bordone su La (non durante il contesto)
        if not quiet:
            M.add(o, aulos(57, BAR, 0.05, drone=True), t0)
    for s in T:
        if s['kind'] in ('zoom', 'ctx', 'q') or (s['kind'] == 'tr' and s['i'] == 0):
            M.add(o, M.doum(0.85), s['t0'])
    o += 0.035 * (np.sin(2 * np.pi * 110 * t) + 0.5 * np.sin(2 * np.pi * 164.81 * t)) * (0.5 + 0.5 * np.clip(t / BAR, 0, 1))
    o += M.echo(mo, 0.3, 0.22, 0.08)
    M.mix_out(o, out)

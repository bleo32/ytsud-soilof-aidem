"""Melodia antica vera n. 2 (scheda: "music": "sumer"): "Sumer is icumen in", rota inglese del XIII secolo
(British Library, MS Harley 978, f. 11v, copiato nel 1261-1264). Per l'Europa medievale e rinascimentale.

Melodia e "pes" (il basso ostinato a due voci della rota) dalla trascrizione moderna standard in 6/8
(Musica Viva, ABC di alijc su GitHub), confrontata con altre due trascrizioni (St. Cecilia Press, ABC "dtrad"):
le tre coincidono, salvo piccole varianti nell'ultima frase. Composizione in pubblico dominio; esecuzione nostra.
Trasposta da Do a Re, per stare con le altre tracce (campana su Re).

Tempo: due battute di "Sumer" per battuta del Reel (semiminima puntata = 100, una croma = 0,2 s), passo di danza.
La melodia ha 24 battute = 6 frasi di 4 battute = 12 battute del Reel. Le prime nb-2 battute del Reel scorrono
le frasi 1-5; le ultime due sono sempre la frase 6 (chiusa sulla tonica), così il Reel riparte senza stacco.
Breve (6 battute) = frasi 1, 2, 6; media (8) = frasi 1-3, 6.

Strumenti: flauto dolce sulla melodia; liuto sul pes I e viella (corda strofinata morbida) sul pes II, le due voci
del basso originale; tamburello (tabor) in 6/8 su zoom, frase e domanda; campana + colpo grave ai cambi di scena.
Durante il contesto: solo pes e flauto più piano.
"""
import numpy as np
import mhelp as M
from music_europa import recorder, bell, tabor, lute

BAR = 2.4
E8 = 0.2   # croma
TR = 2     # trasposizione Do -> Re

# melodia, 24 battute di 6/8 (ABC, L:1/8, Do = 60), dalla trascrizione Musica Viva
ABC = ("c2B A2B|c2c BAG|E2E F2D|E3 z3|C2E D2F|E2E D2C|E2G A2A|G3 z3|"
       "c3 A3|c3 z3|G2E F2D|E2G F2E|C2E D2B,|C3 z3|E2E D2F|G2G A2B|"
       "c2B A2B|c3 z3|G3 A3|G3 F2E|C2E F2D|E3 F2G|E2G D2B,|C3 z3")
PES1 = "C3D3|C3D2E"   # pes I (due battute, ripetuto)
PES2 = "G3F3|G3z3"    # pes II, insieme al pes I


def parse(s):
    base = {'C': 60, 'D': 62, 'E': 64, 'F': 65, 'G': 67, 'A': 69, 'B': 71}
    bars = []
    for b in s.split('|'):
        notes = []; pos = 0; i = 0; b = b.replace(' ', '')
        while i < len(b):
            ch = b[i]; i += 1
            if ch == 'z':
                m = None
            else:
                m = base[ch.upper()] + (12 if ch.islower() else 0)
                while i < len(b) and b[i] in ",'":
                    m += -12 if b[i] == ',' else 12; i += 1
            d = 1
            if i < len(b) and b[i].isdigit():
                d = int(b[i]); i += 1
            if m is not None:
                notes.append((pos, m + TR, d))
            pos += d
        assert pos == 6, (b, pos)
        bars.append(notes)
    return bars


MEL = parse(ABC); P1 = parse(PES1); P2 = parse(PES2)


def order(nb):
    """(frase, metà) per ogni battuta del Reel: frasi 1-5 a ciclo, ultime due battute = frase 6."""
    return [((p // 2) % 5, p % 2) for p in range(max(0, nb - 2))] + [(5, 0), (5, 1)][-nb:]


def fiddle(m, L, g=1):
    t = M.tt(L + 0.1); f = M.nf(m)
    vib = 1 + 0.003 * np.sin(2 * np.pi * 5 * t)
    ph = 2 * np.pi * np.cumsum(f * vib) / M.sr
    x = sum(a * np.sin(k * ph) for k, a in [(1, 1), (2, .5), (3, .33), (4, .2), (5, .12)])
    a = np.minimum(1, t / 0.08) * np.clip((L + 0.1 - t) / 0.12, 0, 1)
    return g * x * a / 2.2


def music(T, dur, out):
    M.n = int(M.sr * dur); n = M.n
    nb = int(round(dur / BAR)); o = np.zeros(n); mo = np.zeros(n)
    seq = order(nb)

    def segof(b):
        for s in T:
            if s['t0'] <= b * BAR + 0.01 < s['t1']:
                return s

    for b in range(nb):
        s = segof(b); k = s['kind']; t0 = b * BAR; ph, half = seq[b]; quiet = k == 'ctx'
        for j in range(2):                       # due battute di Sumer per battuta del Reel
            sb = ph * 4 + half * 2 + j; ts = t0 + j * 6 * E8
            for st, m, d in MEL[sb]:
                M.add(mo, recorder(m + 12, d * E8 + 0.02, 0.09 if quiet else 0.16), ts + st * E8)
            pb = (b * 2 + j) % 2
            for st, m, d in P1[pb]:
                M.add(o, lute(m - 12, max(0.6, d * E8 + 0.3), 0.30 if not quiet else 0.22), ts + st * E8)
            for st, m, d in P2[pb]:
                M.add(o, fiddle(m - 12, d * E8, 0.07), ts + st * E8)
            if k in ('zoom', 'tr', 'q'):
                M.add(o, tabor(0.5), ts); M.add(o, tabor(0.32), ts + 3 * E8)
                for p in (2, 5):
                    M.add(o, M.tek(0.07), ts + p * E8)
    for s in T:
        if s['kind'] in ('zoom', 'ctx', 'q') or (s['kind'] == 'tr' and s['i'] == 0):
            M.add(o, bell(0.14), s['t0']); M.add(o, M.doum(0.35), s['t0'])
    o += M.echo(mo, 0.3, 0.2, 0.07)
    M.mix_out(o, out)
    _gain(out, 0.89)   # -1 dB: stesso volume medio della musica "Europa"


def _gain(path, g):
    import wave
    w = wave.open(path); p = w.getparams(); x = np.frombuffer(w.readframes(p.nframes), np.int16); w.close()
    w = wave.open(path, 'wb'); w.setparams(p); w.writeframes((x * g).astype(np.int16).tobytes()); w.close()

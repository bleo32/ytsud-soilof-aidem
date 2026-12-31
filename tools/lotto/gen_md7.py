# post.md dei post di posts_data7.py (045-050) e controllo degli hashtag del lotto.
# Uso: python3 gen_md7.py   I testi pronti per Buffer si ottengono con caption(p), rcaption(p), comment(p).
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)) + '/posts'
sys.path.insert(0, HERE)
from posts_data7 import P
from check_hashtags import COMUNITA, VIETATI

CANVA = {'045': 'DAHfT6aBEVM', '047': 'DAHfT81QTcA', '050': 'DAHfTy75GbE'}
MUSIC = {'mito': 'Dusty Folios', 'europa': 'Dusty Folios', 'persia': 'Dusty Folios', 'cina': 'Dusty Folios', 'giappone': 'Dusty Folios',
         'sumer': 'Sumer is icumen in (13th c.), played by Dusty Folios',
         'seikilos': 'Seikilos epitaph (1st c. AD), played by Dusty Folios'}
COMMENTO = {'045': ('the gifts of the Magi', 'sui doni dei Re Magi'), '047': ('Catullus', 'su Catullo'), '050': ('the bored monk', 'sul monaco annoiato')}
SIGN = '✍️ Modern English: Dusty Folios'


def sources(p):
    return [p['src_lines'][0] + ' · ' + p['series'], *p['src_lines'][1:]]


def caption(p):
    return '\n'.join([p['cap_en'], p['q_en'], '—', p['cap_it'], p['q_it'], '', *sources(p), SIGN, '', p['tags']])


def rcaption(p):
    return '\n'.join([p['rcap_en'], p['q_en'], p['reel']['cta'], '—', p['rcap_it'], p['q_it'], '', *sources(p),
                      SIGN + ' · 🎵 Music: ' + MUSIC[p['music']], '', p['reel_tags']])


def comment(p):
    if 't_post' in p:
        en, it = COMMENTO[p['num']]
        return (f"📜 Full translation, context and sources: see the carousel about {en} on @dusty.folios\n—\n"
                f"📜 Traduzione completa, contesto e fonti nel carosello {it} in @dusty.folios")
    return f"📜 The full passage: “{p['full_en']}”\n—\n📜 Il passo completo: «{p['full_it']}»\n—\n" + re.sub(r' @[\w.]+', '', '\n'.join(p['src_lines']))  # nel commento niente menzioni (come nelle Idee Buffer)


def md(p, b):
    r = p['reel']; dd = '/'.join(reversed(p['date'].split('-'))); car = 't_post' in p
    cid = lambda k: b.get(k, '(da creare)')
    L = [f"# Post {p['num']} – {p['theme_en']}", '',
         '- Uscita prevista: ' + (f"carosello {dd} {p['t_post'][:5]}, " if car else 'niente carosello (3 a settimana dal 26/12), ')
         + f"storia {p['t_story'][:5]}, Reel {p['t_reel'][:5]} del {dd} (Europe/Rome)",
         '- Stato: bozze da approvare',
         f"- Serie: {p['series']}",
         '- Origine: richiesta dell\'utente del 31/12/2026 (coprire i giorni 6-11 gennaio); testi non ancora letti dall\'utente']
    if car: L.append(f"- Design Canva: {CANVA[p['num']]} (cartella dusty.folios)")
    L += ['', '## Fonti', f"- Immagine: {p['scan_url']} – **{p['lic']}**", *[f'- {s}' for s in p['src_lines']],
          *[f'- {x}' for x in p['facts']], '', '## Testo', f"- Originale: {p.get('s2text') or p['original']}",
          f"- Inglese: {p.get('s3') or p['full_en']}"]
    if not car: L.append(f"- Italiano: {p['full_it']}")
    L += ['', '## Note per il revisore', *[f'- {x}' for x in p['notes']], '']
    if car:
        L += ['## Carosello', '', f"1. Copertina `slide-01-cover.jpg`: {' '.join(p['hook'])}", '2. Originale (sopra)', '3. Modern English (sopra)',
              f"4. Contesto: {p['s4']}", f"5. {p['s5label']}: {p['s5']}", f"6. {p['s6']}", f"- Buffer: {cid('post')}", '',
              'Didascalia:', '', caption(p), '', 'Testi alternativi:', *[f'{i}. {a}' for i, a in enumerate(p['alt'], 1)], '']
    L += ['## Reel', '', f"- Video `reel-v2.mp4`, scheda `tools/reel/cfg_v2_{p['num']}.json`, musica \"{p['music']}\"",
          f"- Gancio: {' '.join(r['hook'])}", f"- Frase: {' '.join(r['blocks'][0]['text'])}",
          f"- Colpo di scena: {' '.join(r['twist'])}" + (' (frase del libro, evidenziata)' if 'twist_group' in r else ' (fatto verificato)'),
          f"- Domanda: {' '.join(r['question'])} / Invito: {r['cta']}", f"- Buffer: {cid('reel')}", '', 'Didascalia:', '', rcaption(p), '',
          f"Primo commento, da pubblicare a mano dopo il Reel (Idea Buffer {cid('idea')}):", '', *['> ' + x for x in comment(p).split('\n')], '',
          '## Storia', '', f"- `story-01.jpg`, Buffer: {cid('story')}", '']
    return '\n'.join(L)


def check():
    err = []; days = []
    for p in P:
        c, r = [re.findall(r'#\w+', p.get(k, '')) for k in ('tags', 'reel_tags')]
        for t in filter(None, (c, r)):
            if len(set(t)) != 5: err.append(f"{p['num']}: {len(set(t))} hashtag")
            err += [f"{p['num']}: {x} vietato" for x in t if x in VIETATI or x != x.lower()]
        if len(set(c) & set(r)) > 3: err.append(f"{p['num']}: troppi hashtag in comune")
        days.append(set(c) | set(r))
        for k in ('cap_en', 'rcap_en'):
            if k in p and len(p[k].split('\n')[0]) > 125: err.append(f"{p['num']}: prima riga lunga")
        for f in (caption, rcaption):
            if (f is rcaption or 't_post' in p) and len(f(p)) > 2200: err.append(f"{p['num']}: didascalia oltre 2200")
    err += [f'comunità due giorni di fila: {a & b & COMUNITA}' for a, b in zip(days, days[1:]) if a & b & COMUNITA]
    music = [p['music'] for p in P]
    err += [f'musica ripetuta: {a}' for a, b in zip(music, music[1:]) if a == b]
    return err


if __name__ == '__main__':
    f = HERE + '/buffer_ids7.json'; ids = json.load(open(f)) if os.path.exists(f) else {}
    for p in P: open(f"{ROOT}/{p['folder']}/post.md", 'w').write(md(p, ids.get(p['num'], {})))
    print(check() or 'controlli ok')

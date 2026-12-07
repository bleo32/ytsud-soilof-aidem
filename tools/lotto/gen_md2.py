# post.md e didascalie dei post di posts_data2.py (Reel v2 con invito mirato)
import json, os, sys
from posts_data2 import P
ROOT = '/home/claude/ytsud-soilof-aidem/posts'
CANVA = {'027': 'DAHc5TqhX-8', '028': 'DAHc5bGZicI', '029': 'DAHdE0PHHnQ'}
INST = {'027': ('Getty Research Institute', 'NOT_IN_COPYRIGHT (IA), nessuna licenza esplicita – eccezione del 30/11/2026 (opera del 1548)'),
        '028': ('PIMS – University of Toronto', 'Nessuna licenza indicata – eccezione del 30/11/2026 (stampa del 1868)'),
        '029': ('BULAC, Parigi', 'Public Domain Mark 1.0 (IA licenseurl)')}
BOOK = {'027': 'Giovenale, Satyrographi opus, Venezia (Bindoni & Pasini) 1548, p. con Sat. III 268–282',
        '028': 'Giraldi Cambrensis Opera, vol. VI (Itinerarium Kambriae), ed. Dimock, Londra 1868, p. 118',
        '029': 'Dīwān-i Hāfiz, ms. persiano non datato (decorazione stile Shiraz c. 1550), BULAC MS.PERS.25, f. 1v'}
TODAY = {'027': ('Nessun fatto: slide 5 "then & now" senza affermazioni da verificare', '–', None),
         '028': ('Il castoro è un roditore (mammifero); la coda piatta e squamosa serve da timone e da riserva di grasso', 'Britannica; NPS', 5),
         '029': ('Yalda 2026 è la sera di lunedì 21/12 (30 Azar 1405); fal-e Hafez; iscrizione UNESCO 2022', 'surfiran.com, remitly.com, Wikipedia "Yaldā Night", MFA Iran (da ricontrollare il giorno prima)', 4)}
NOTES = {'027': ['La stampa ha "quod illa" (edizioni moderne: "quot"): trascritto come nella pagina; la traduzione segue il senso.',
                 'Normalizzati solo s lunga, u/v e l\'abbreviazione -que (votumq; → votumque); mantenute le legature æ/œ.',
                 'Spunto dell\'utente (rifiuti dalle finestre nel Medioevo) corretto: nel Medioevo era vietato e multato; il passo giusto è romano.'],
         '028': ['Lo stesso passo, quasi uguale, è nella Topographia Hibernica (nota 1 della p. 118: ed. Dimock vol. V, p. 59).',
                 'Il colpo di scena del Reel riassume la frase successiva del libro ("Videtur tamen, quod juris in toto quoad totum, hoc in parte quoad partem…").',
                 '"religiosi" = religiosi (membri di ordini): mai "monks".',
                 'Spunto dell\'utente ("i castori erano pesci") corretto: si mangiava solo la coda, nei digiuni.'],
         '029': ['Richiesta dell\'utente (07/12): un post in persiano per verificare se il pubblico iraniano del Reel di Saadi si ripete; testi come sempre (originale persiano, resto in inglese, didascalia EN/IT).',
                 'Il primo mezzo verso del ghazal è in arabo; il resto in persiano.',
                 'Nel manoscritto il distico "شب تاریک…" è la 4ª riga; nell\'edizione Qazvini-Ghani è il 5° distico.',
                 'Evidenziatore chiaro (255, 244, 214) invece dell\'oro: sulla pagina dorata l\'oro non si vedeva.',
                 'Pubblicazione la sera stessa di Yalda: la slide 5 dice "tonight" (16:00 Roma = 18:30 Teheran).']}

def caption(p):
    return '\n'.join([p['cap_en'], '—', p['cap_it'], '', *p['src_lines'], p['sign'], '', p['tags']])
def rcaption(p):
    return '\n'.join([p['rcap_en'], p['reel']['cta'], '—', p['rcap_it'], '', *p['src_lines'], p['sign'] + ' · 🎵 Music: Dusty Folios', '', p['reel_tags']])
def folder(p): return f"{p['date']}-1600-{p['num']}"

def md(p, buf=None):
    n = p['num']; dd = '/'.join(reversed(p['date'].split('-'))); fact, src, rel = TODAY[n]; inst, lic = INST[n]; buf = buf or {}
    r = p['reel']
    L = [f"# Post {n} – {p['theme_en']}", '',
         f"- Uscita prevista: carosello {dd} 16:00, Reel {dd} 21:00 (Europe/Rome)",
         '- Stato: bozze Buffer da approvare (regola fino al 29/12/2026)',
         f"- Design Canva: {CANVA[n]} (cartella dusty.folios)",
         ('- Origine: richiesta dell\'utente del 07/12/2026 (post persiano per verificare il pubblico iraniano del Reel di Saadi); autore e passo scelti da Claude' if n == '029' else '- Origine: spunto dell\'utente nelle Ideas di Buffer, verificato il 05/12/2026 (vedi `claude/spunti-reel-historygram.md`)'), '',
         '## Fonti',
         f"- Immagine: {BOOK[n]} – {p['scan_url']} (immagine n{p['n']}) – {inst} – **{lic}**",
         *[f"- {s}" for s in p['src_lines']],
         f"- Slide 5: {fact}. Fonti: {src}." + (f" Affidabilità {rel}/5." if rel else ''),
         '- Traduzione: Dusty Folios.', '',
         '## Note per il revisore', *[f"- {x}" for x in NOTES[n]], '',
         '## Didascalia carosello', '', caption(p), '',
         '## Slide', '1. Copertina `slide-01-cover.jpg` · 2. Originale · 3. Traduzione · 4. Contesto · 5. ' + p['s5label'],
         '6. "' + p['s6'] + '"',
         f"- Buffer carosello: {buf.get('post', '(da creare)')}", '',
         '## Reel (v2 breve)', '',
         f"- Video: `reel-v2-breve.mp4`, scheda `tools/reel/cfg_v2_{n}.json`",
         f"- Gancio: {' '.join(r['hook'])}",
         f"- Frase: {' '.join(r['blocks'][0]['text'])}",
         f"- Colpo di scena: {' '.join(r['twist'])}" + (' (frase del libro, evidenziata)' if 'twist_group' in r else ''),
         f"- Domanda: {' '.join(r['question'])} / Invito: {r['cta']}",
         f"- Buffer Reel: {buf.get('reel', '(da creare)')}", '', 'Didascalia Reel:', '', rcaption(p), '',
         'Primo commento (da pubblicare a mano subito dopo l\'uscita del Reel):',
         f"> 📜 Full translation, context and sources: see the {p['theme_en']} carousel on @dusty.folios", '> —',
         f"> 📜 Traduzione completa, contesto e fonti nel carosello su {p['theme_it']} in @dusty.folios", '']
    if p.get('fixes'): L += ['## Correzioni dopo la verifica indipendente', *[f"- {x}" for x in p['fixes']], '']
    return '\n'.join(L)

if __name__ == '__main__':
    bf = '/home/claude/build/buffer_ids2.json'
    bufs = json.load(open(bf)) if os.path.exists(bf) else {}
    for p in P:
        open(f"{ROOT}/{folder(p)}/post.md", 'w').write(md(p, bufs.get(p['num'])))
    print('ok')

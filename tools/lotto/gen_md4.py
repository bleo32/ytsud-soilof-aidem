# post.md del post di posts_data4.py (033, 25/12/2026)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts_data4 import P
ROOT = '/home/claude/ytsud-soilof-aidem/posts'
CANVA = {'033': 'DAHeBJqEzK0'}
MUSIC = {'mito': 'Dusty Folios', 'europa': 'Dusty Folios', 'persia': 'Dusty Folios',
         'sumer': 'Sumer is icumen in (13th c.), played by Dusty Folios',
         'seikilos': 'Seikilos epitaph (1st c. AD), played by Dusty Folios'}
TODAY = {'033': ('Nello stesso libro i minced pies sono di manzo, montone, lingua di bue, ma anche pesce o uova, con grasso di rognone, ribes secco e spezie; la carne sparisce gradualmente e nel Novecento i mince pies sono quasi sempre senza carne',
                 'la ricetta di May (copia Wellcome 1678, OCR IA b30333581: "To make minced Pies of a Neats tongue", "…of Mutton", "…of Beef"); Country Life, "Curious Questions: Did mince pies really once contain meat?" ("By the 20th century… almost exclusively meat-free"); Wikipedia "Mincemeat"; The Paris Review, "The First Christmas Meal" (2020)', 4)}
FACTS = {'033': ['Robert May nato nel 1588, formato a Parigi (mandato da Lady Dormer), cuoco di famiglie nobili e cattoliche, The Accomplisht Cook 1ª ed. 1660: Wikipedia "Robert May (cook)" e "The Accomplisht Cook". Affidabilità 4/5.',
                 'Il menu di Natale è già nella 1ª ed. del 1660 ("A Bill of Fare for Christmas Day", OCR della copia 1660 su IA, solo per verifica: copia EEB non usabile come immagine); Mental Floss e The Paris Review lo datano al 1660. Affidabilità 4/5.',
                 'Primo servizio di 20 piatti (dopo le ostriche) e secondo di 19 (scansione, immagini 36-37; Mental Floss "39 dishes"). Affidabilità 5/5.',
                 'Natale abolito dal Parlamento nel giugno 1647 e ripristinato con la Restaurazione del 1660: National Army Museum ("War and Christmas"); The Paris Review. Affidabilità 5/5.']}
NOTES = {'033': ['Post di Natale richiesto dall\'utente il 17/12/2026 ("Ok, fai il 25 dicembre"). Testo già in inglese: "MODERN ENGLISH →" e firma "Modern English: Dusty Folios".',
                 'Primo test del Reel con la frase intera subito (scheda `"reveal": "all"`), invece della comparsa parola per parola; l\'evidenziatore scorre come sempre. Da confrontare col tempo medio di visione dei Reel precedenti.',
                 'Invito del Reel: "Send this to…" (alternanza del test: Follow 20, 22, 24; Send 21, 23, 25).',
                 'Musica "europa" secondo la rotazione (23/12 europa, 24/12 sumer: nel gruppo europeo la meno recente è europa).',
                 'Trascrizione fedele: tolta solo la s lunga (Chriſtmas, ſet, roaſt). La slide 2 mostra la colonna sinistra della pagina con tutto il passo; il tacchino (n. 16, colonna destra) è solo nella didascalia.',
                 'Storia: il cigno e i mince pies restano sotto la sfumatura (il gancio dice "swan"): non bloccante secondo il verificatore.', 'Copertina: le ostriche evidenziate restano in parte sotto l\'etichetta; il cigno (n. 11) è visibile sopra la sfumatura.']}

def caption(p):
    return '\n'.join([p['cap_en'], '—', p['cap_it'], '', *p['src_lines'], p['sign'], '', p['tags']])
def rcaption(p):
    return '\n'.join([p['rcap_en'], p['reel']['cta'], '—', p['rcap_it'], '', *p['src_lines'],
                      p['sign'] + ' · 🎵 Music: ' + MUSIC[p['music']], '', p['reel_tags']])
def folder(p): return f"{p['date']}-{p['hhmm']}-{p['num']}"

def md(p, buf=None):
    n = p['num']; dd = '/'.join(reversed(p['date'].split('-'))); fact, src, rel = TODAY[n]; buf = buf or {}
    r = p['reel']
    L = [f"# Post {n} – {p['theme_en']}", '',
         f"- Uscita prevista: carosello {dd} {p['t_post'][:5]}, storia {dd} {p['t_story'][:5]}, Reel {dd} {p['t_reel'][:5]} (Europe/Rome)",
         '- Stato: bozze da approvare (regola fino al 29/12/2026)',
         f"- Design Canva: {CANVA[n]} (cartella dusty.folios)",
         '- Origine: richiesta dell\'utente del 17/12/2026 ("Ok, fai il 25 dicembre"); tema scelto da Claude', '',
         '## Fonti',
         f"- Immagine: {p['book']} – {p['scan_url']} (immagine n{p['n']}) – {p['inst']} – **{p['lic']}**",
         *[f"- {s}" for s in p['src_lines']],
         *[f"- {x}" for x in FACTS[n]],
         f"- Slide 5: {fact}. Fonti: {src}." + (f" Affidabilità {rel}/5." if rel else ''),
         '- Modern English: Dusty Folios.', '',
         '## Note per il revisore', *[f"- {x}" for x in NOTES[n]], '',
         '## Didascalia carosello', '', caption(p), '',
         '## Slide', '1. Copertina `slide-01-cover.jpg` · 2. Originale · 3. Traduzione · 4. Contesto · 5. ' + p['s5label'] + ' (`slide-05-v2.jpg`)',
         '6. "' + p['s6'] + '"',
         f"- Buffer carosello: {buf.get('post', '(da creare dopo l approvazione)')} (bozza datata)", '',
         '## Reel (v2 breve)', '',
         f"- Video: `reel-v2-breve.mp4`, scheda `tools/reel/cfg_v2_{n}.json`, musica \"{p['music']}\"",
         f"- Gancio: {' '.join(r['hook'])}",
         f"- Frase: {' '.join(r['blocks'][0]['text'])}",
         f"- Colpo di scena: {' '.join(r['twist'])}" + (' (frase del libro, evidenziata)' if 'twist_group' in r else ' (riassunto)'),
         f"- Domanda: {' '.join(r['question'])} / Invito: {r['cta']}",
         f"- Buffer Reel: {buf.get('reel', '(da creare dopo l approvazione)')}", '', 'Didascalia Reel:', '', rcaption(p), '',
         'Primo commento (da pubblicare a mano subito dopo l\'uscita del Reel):',
         f"> 📜 Full translation, context and sources: see the {p['theme_en']} carousel on @dusty.folios", '> —',
         f"> 📜 Traduzione completa, contesto e fonti nel carosello su {p['theme_it']} in @dusty.folios", '']
    if p.get('fixes'): L += ['## Correzioni dopo la verifica indipendente', *[f"- {x}" for x in p['fixes']], '']
    return '\n'.join(L).replace('l approvazione', "l'approvazione")

if __name__ == '__main__':
    bf = '/home/claude/build/buffer_ids4.json'
    bufs = json.load(open(bf)) if os.path.exists(bf) else {}
    for p in P:
        open(f"{ROOT}/{folder(p)}/post.md", 'w').write(md(p, bufs.get(p['num'])))
    print('ok')

# post.md dei post di posts_data3.py (030-032, cartelle con orario reale)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts_data3 import P
ROOT = '/home/claude/ytsud-soilof-aidem/posts'
CANVA = {'030': 'DAHdt3ZyRJc', '031': 'DAHdt3ZIcZQ', '032': 'DAHdt7BMb7I'}
MUSIC = {'mito': 'Dusty Folios', 'europa': 'Dusty Folios', 'persia': 'Dusty Folios',
         'sumer': 'Sumer is icumen in (13th c.), played by Dusty Folios',
         'seikilos': 'Seikilos epitaph (1st c. AD), played by Dusty Folios'}
TODAY = {'030': ('La stessa pagina (libro 2, cap. 9) prescrive restituzione e trasferimento dei funzionari; la rotazione del personale nei ruoli a rischio è un controllo antifrode standard',
                 'la pagina stessa (righe successive del cap. 9); Serious Fraud Office della Nuova Zelanda (https://www.sfo.govt.nz/counter-fraud/guidance/fraud-controls/prevention-controls/employee-and-contractor-rotation); Wolters Kluwer (https://www.wolterskluwer.com/en-ph/expert-insights/strengthening-internal-controls-prevent-fraud)', 4),
         '031': ('Nessun fatto: slide 5 "then & now" senza affermazioni da verificare', '–', None),
         '032': ('Processo a Thiess di Kaltenbrun, Livonia, 1692: si dichiarò lupo mannaro che combatteva le streghe per riprendere il raccolto',
                 'Wikipedia "Thiess of Kaltenbrun" (1691/1692); blog Queen Mary University of London (1692)', 4)}
FACTS = {'030': ['Datazione del testo ai primi secoli d.C. (Olivelle, Trautmann) e tradizione che lo lega a Chandragupta Maurya: Wikipedia "Arthashastra" e letteratura citata. Affidabilità 4/5.'],
         '031': ['Arte della guerra pubblicata nel 1521, dialogo con Fabrizio Colonna come interlocutore principale: Wikipedia "The Art of War (Machiavelli)" e M. Colish, Renaissance Quarterly 51 (1998). Affidabilità 5/5.',
                 'Elogio della milizia cittadina e critica dei mercenari: Colish 1998 (deremilitari.org). Affidabilità 4/5.',
                 '"Nervi della guerra" = denaro già in Cicerone, Filippiche 5.5 ("the sinews of war, money in abundance", trad. Yonge, lexundria.com). Affidabilità 4/5.'],
         '032': ['Esilio a Roma dopo la Riforma e stampa romana del 1555: Wikipedia "Olaus Magnus" e "A Description of the Northern Peoples". Affidabilità 5/5.',
                 'Tipografo: "Romae, apud Ioannem Mariam de Viottis Parmensem, 1555" (colophon, scheda d\'asta Bukowskis). Affidabilità 4/5.']}
NOTES = {'030': ['Testo originale in sanscrito (devanagari): sulla slide 2 trascritto in caratteri normali, nel Reel evidenziate le righe della scansione.',
                 'Pagina dell\'edizione critica del 1924: si usa l\'eccezione del 30/11/2026 (nessuna licenza su IA; curatore morto nel 1926).',
                 'Traduzione di Dusty Folios dal sanscrito (il passo dei pesci è citato spesso nelle traduzioni inglesi, es. Shamasastry 1915).',
                 'Slide 5: "anti-fraud control" riscritto "control against fraud" per evitare un a capo brutto in Canva.'],
         '031': ['Tema "guerra" richiesto dall\'utente il 13/12/2026.',
                 'Stampa aldina del 1540 (eccezione del 30/11/2026). Trascrizione fedele alla pagina ("huomini", "&"); tolta la s lunga e normalizzate u/v ("truouano" → "truovano", "neruo" → "nervo").',
                 'Il colpo di scena del Reel ("The unarmed rich man is the poor soldier\'s prize") è la frase che segue sulla stessa pagina.',
                 'Reel: la camera a riga sarebbe stata troppo veloce, il programma ha usato l\'inquadratura larga (testo comunque leggibile).'],
         '032': ['Post per la Vigilia di Natale. Musica "sumer" secondo la regola di rotazione (21/12 persia, 22/12 mito, 23/12 europa).',
                 'Nel Reel il colpo di scena è un riassunto (non frase del libro), senza evidenziazione.', '**Da confermare dall\'utente:** la scansione è un oggetto `bub_gb_` di Internet Archive; la regola in fonti-historygram.md esclude i `bub_gb_` perché di solito vengono dalla BNC di Roma, ma questo è dell\'Università di Gand con Public Domain Mark (metadati IA verificati).',
                 'Trascrizione latina fedele alla pagina (æ, à); tolta la s lunga, u/v normalizzate e sciolta l\'abbreviazione "ipsaq;" → "ipsaque".']}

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
         f"- Uscita prevista: carosello {dd} {p['t_post'][:5]}, Reel {dd} {p['t_reel'][:5]} (Europe/Rome)",
         '- Stato: bozze da approvare (regola fino al 29/12/2026)',
         f"- Design Canva: {CANVA[n]} (cartella dusty.folios)",
         '- Origine: richiesta dell\'utente del 13/12/2026 ("prepara altre 3 idee… uno sulla guerra"); temi scelti da Claude', '',
         '## Fonti',
         f"- Immagine: {p['book']} – {p['scan_url']} (immagine n{p['n']}) – {p['inst']} – **{p['lic']}**",
         *[f"- {s}" for s in p['src_lines']],
         *[f"- {x}" for x in FACTS[n]],
         f"- Slide 5: {fact}. Fonti: {src}." + (f" Affidabilità {rel}/5." if rel else ''),
         '- Traduzione: Dusty Folios.', '',
         '## Note per il revisore', *[f"- {x}" for x in NOTES[n]], '',
         '## Didascalia carosello', '', caption(p), '',
         '## Slide', '1. Copertina `slide-01-cover.jpg` · 2. Originale (031: `slide-02-v2.jpg`) · 3. Traduzione · 4. Contesto · 5. ' + p['s5label'],
         '6. "' + p['s6'] + '"',
         f"- Buffer carosello: {buf.get('post', '(da creare dopo l approvazione)')} (bozza datata)", '',
         '## Reel (v2 breve)', '',
         f"- Video: `reel-v2-breve2.mp4`, scheda `tools/reel/cfg_v2_{n}.json`, musica \"{p['music']}\"",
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
    bf = '/home/claude/build/buffer_ids3.json'
    bufs = json.load(open(bf)) if os.path.exists(bf) else {}
    for p in P:
        open(f"{ROOT}/{folder(p)}/post.md", 'w').write(md(p, bufs.get(p['num'])))
    print('ok')

import json, os, posts_data as d
ROOT = '/home/claude/ytsud-soilof-aidem/posts'
CANVA = {'017':'DAHcvCicB_I','018':'DAHcvAO4xig','019':'DAHcvWUZ3n0','020':'DAHcvTEhhHc','021':'DAHcvXeFop4',
         '022':'DAHcvTs9fxI','023':'DAHcvXgg7zs','024':'DAHcvTXA6-U','025':'DAHcvQZm1VA','026':'DAHcvXn_QMQ'}
INST = {'017':('Wellcome Collection','Public Domain Mark 1.0'),
        '018':('University of Toronto','Nessuna licenza indicata – eccezione del 30/11/2026'),
        '019':('Smithsonian Libraries (Biodiversity Heritage Library)','Pubblico dominio dichiarato da BHL'),
        '020':('John Carter Brown Library','Nessuna licenza indicata – eccezione del 30/11/2026'),
        '021':('U.S. National Agricultural Library (USDA)','"Not in copyright" (NAL)'),
        '022':('Getty Research Institute','Nessuna licenza indicata – eccezione del 30/11/2026'),
        '023':('Biblioteca de la Universidad de Sevilla','Public Domain Mark 1.0'),
        '024':('University of Wisconsin-Madison (scansione Google)','NOT_IN_COPYRIGHT (IA); Google chiede per cortesia uso non commerciale, senza vincolo legale'),
        '025':('Biblioteca de la Universidad de Sevilla','Public Domain Mark 1.0'),
        '026':('University of Toronto','NOT_IN_COPYRIGHT (IA)')}
BOOK = {'017':'Ramazzini, De morbis artificum, Modena 1700','018':'Ibn Khaldun, Prolégomènes (testo arabo), ed. Quatremère, Parigi 1858, vol. 2',
        '019':'Agricola, De re metallica, Basilea 1556','020':'León Pinelo, Question moral si el chocolate…, Madrid 1636 (frontespizio)',
        '021':'Levett, The Ordering of Bees, Londra 1634','022':'Erone, Spiritali, tr. Aleotti, Bologna 1647',
        '023':'Plinio il Giovane, Epistolae, Lione 1542','024':'Íslendingabók, Reykjavík 1891',
        '025':'Seneca, Lucubrationes, Basilea 1515','026':'Tusser, Five Hundred Pointes, Londra 1878'}
# attualità: (fatto, fonti indicate dall'agente di verifica, affidabilità 1-5)
TODAY = {
 '017':('Stare seduti a lungo è legato a malattie cardiache e diabete di tipo 2; l\'OMS consiglia di ridurre la sedentarietà','Linee guida OMS 2020 su attività fisica e sedentarietà',5),
 '018':('Proposta USTR del 25/11/2026: nuovi dazi verso 14 partner, tra cui il 15% sulle merci UE (commenti fino al 5/1/2027); Laffer ha citato Ibn Khaldun','Euronews e ABC11 (25/11/2026); Heritage Foundation 2004 (Laffer)',5),
 '019':('Negli USA è in esame la prima richiesta di estrarre noduli metallici dai fondali del Pacifico in acque internazionali (certificazione NOAA attesa a metà dicembre)','NOAA (comunicato del 19/8/2026); Bloomberg Government. Da ricontrollare il 10/12: certificazione attesa a metà dicembre',4),
 '020':('Dal 30/12/2026 il regolamento UE sulla deforestazione (EUDR) si applica alle grandi aziende, cacao incluso','Commissione europea; Baker McKenzie (05/2026); Addleshaw Goddard (12/11/2026). Da ricontrollare l\'11/12',5),
 '021':('Fatti biologici sui fuchi (maschi, senza pungiglione, cacciati a fine estate); legame d\'attualità: conferenza FAO sugli impollinatori, quasi il 75% delle colture dipende dall\'impollinazione','FAO (discorso del Direttore Generale alla prima Global Pollinator Conference, 5–6/11/2026)',4),
 '022':('Circa 5 milioni di robot industriali in funzione nel mondo','IFR, comunicato del 24/9/2026',4),
 '023':('Terremoto di magnitudo 4,7 ai Campi Flegrei il 31/07/2026, il più forte ai Campi Flegrei da 40 anni; monitoraggio INGV','Euronews (31/7/2026); Wanted in Rome',5),
 '024':('Boschi su circa il 2% dell\'Islanda (forse fino al 40% prima dell\'insediamento); nel 2026 previste oltre un milione di piantine di betulla (550.000 piantate a settembre)',"Iceland Review; skogur.is; Land og skógur (3/9/2026)",4),
 '025':('Cyber Monday 2026 negli USA: record di 15,6 miliardi di dollari di spesa online','Adobe (1/12/2026); Fox Business',4),
 '026':('Diversi sondaggi 2026: molti britannici intendono ridurre la spesa di Natale (Hall & Partners 31%; RSM 19% + 34%). Il dato "più della metà" era del 2025 ed è stato tolto','Retail Tech Innovation Hub (10/11/2026); RSM UK (24/11/2026); IPA (07/2026)',4)}
NOTES = {
 '017':['La slide 3 (traduzione) comprende la fine di una frase tagliata nella scansione della slide 2.'],
 '018':['La pagina sorgente nella scansione è capovolta: ruotata di 180° prima del ritaglio.','Testo arabo allineato a destra (slide 2).'],
 '020':['La slide 2 mostra il frontespizio: il testo originale è il titolo del libro.'],
 '021':['Testo inglese del 1634: etichette "Modern English" al posto di "Translation".'],
 '025':['Unica copia libera trovata a bassa risoluzione (1094×1600); le copie migliori (KB/EEB) sono escluse per licenza.'],
 '026':['Testo inglese del 1580: etichette "Modern English" al posto di "Translation".']}

def caption(p):
    return '\n'.join([p['cap_en'],'—',p['cap_it'],'',*p['src_lines'],p['sign'],'',p['tags']])
def rcaption(p):
    return '\n'.join([p['rcap_en'],'Send this to someone who needs it.','—',p['rcap_it'],'',*p['src_lines'],p['sign']+' · 🎵 Music: Dusty Folios','',p.get('reel_tags',p['tags'])])
def folder(p): return [x for x in os.listdir(ROOT) if x.startswith(p['date']+'-1600-'+p['num'])][0]

FIXES = {
 '017':['Slide 3 → `slide-03-v2.jpg`: […] dopo "sitting life" e "over their books" (omissioni segnate).','Didascalia IT: "facesse ammalare".'],
 '018':['Didascalia: dazi corretti ("14 partner, tra cui il 15% sulle merci UE").'],
 '019':['Didascalia: "The same debate now concerns the deep sea" (non "this month").'],
 '020':['Copertina → `slide-01-cover2.jpg`: gancio "In 1636, a book asked:" (non "Spain").','Slide 4 → `slide-04-v2.jpg`: "c. 1590–1660" (anno di nascita incerto).','Didascalia IT: "coronata di piume".'],
 '021':['Slide 2 → `slide-02-v2.jpg`: "to great" come nella stampa e […] finale.','Slide 3 → `slide-03-v2.jpg`: "(like the lawyers of the Commonwealth) and finally ruin it".','Didascalia: "about 75% of the world\'s leading food crops" (FAO).'],
 '022':['**Bloccante corretto**: slide 2 e 3 (`-v2`) solo con l\'intestazione visibile a p. 29; tolta la frase di p. 30 tradotta male (era il coperchio, non la moneta).','Reel → `reel-v2.mp4`: evidenziatore del gruppo 2 allungato fino a "vaso."'],
 '023':['**Bloccante corretto**: slide 5 → `slide-05-v2.jpg`, "the strongest there in 40 years" (ai Campi Flegrei, non in Campania).','Copertina → `slide-01-cover2.jpg`: gancio di 7 parole.','Slide 4 → `slide-04-v2.jpg`: "Nearly 30 years later".','Didascalia IT: "La gente ci era abituata."'],
 '024':['Copertina → `slide-01-cover2.jpg`: "Iceland was once covered in forest. Written c. 1130."','Slide 5 → `slide-05-v2.jpg`: "expects to plant more than a million birch seedlings".','Didascalia: "They later left, not wanting to live among heathens".'],
 '025':['Slide 3 → `slide-03-v2.jpg` e Reel → `reel-v2.mp4`: "the city sweats more than ever" (maxime).','Didascalia Reel IT: "In questo giorno, nell\'antica Roma…".','Nota: slide 2 a bassa risoluzione, poco leggibile (unica copia libera).'],
 '026':['Slide 5 → `slide-05-v2.jpg`: "surveys show many UK shoppers planning to cut back" (il dato "più della metà" era del 2025).','Didascalia IT: "sia lui vivente sia dopo la sua morte".']}

def files(p):
    d=f"{ROOT}/{folder(p)}/"; out=[]
    for i in range(1,7):
        base='slide-01-cover' if i==1 else f'slide-0{i}'
        v=[x for x in (base+'2.jpg', base+'-v2.jpg', base+'.jpg') if os.path.exists(d+x)][0]
        out.append(v)
    reel='reel-v2.mp4' if os.path.exists(d+'reel-v2.mp4') else 'reel.mp4'
    return out, reel

def md(p, buf=None):
    n=p['num']; dd='/'.join(reversed(p['date'].split('-'))); fact,src,rel=TODAY[n]; inst,lic=INST[n]
    buf = buf or {}
    L=[f"# Post {n} – {p['theme_en']}",'',
       f"- Uscita prevista: carosello {dd} 16:00, Reel {dd} 21:00 (Europe/Rome)",
       f"- Stato: bozze Buffer da approvare (regola fino al 29/12/2026)",
       f"- Design Canva: {CANVA[n]} (cartella dusty.folios)",'',
       '## Fonti',
       f"- Immagine: {BOOK[n]} – {p['scan_url']} (immagine n{p['n']}) – {inst} – **{lic}**",
       *[f"- {s}" for s in p['src_lines']],
       f"- Attualità (slide 5): {fact}. Fonti: {src}. Affidabilità {rel}/5.",
       '- Traduzione: Dusty Folios.']
    if n in NOTES: L+=['','## Note per il revisore',*[f"- {x}" for x in NOTES[n]]]
    if n in FIXES: L+=['','## Correzioni del 04/12/2026 (verifica indipendente)',*[f"- {x}" for x in FIXES[n]]]
    L+=['','## Didascalia carosello','',caption(p),'',
        '## Slide','1. Copertina `slide-01-cover.jpg` · 2. Originale · 3. Traduzione · 4. Contesto · 5. '+p['s5label'],
        '6. "'+p['s6'].replace('\n',' ')+'"',
        'File pubblicati: '+', '.join(f'`{x}`' for x in files(p)[0]),
        f"- Buffer carosello: {buf.get('post','(da creare)')}",'',
        '## Reel','',f"- Video: `{files(p)[1]}`, scheda `tools/reel/cfg_{n}.json` (nuovo look: ombra sul testo, sfumatura da y 800, nessuno sfarfallio)",
        f"- Buffer Reel: {buf.get('reel','(da creare)')}",'','Didascalia Reel:','',rcaption(p),'',
        'Primo commento (da pubblicare a mano subito dopo l\'uscita del Reel):',
        f"> 📜 Full translation, context and sources: see the {p['theme_en']} carousel on @dusty.folios",'> —',
        f"> 📜 Traduzione completa, contesto e fonti nel carosello su {p['theme_it']} in @dusty.folios",'']
    return '\n'.join(L)

if __name__=='__main__':
    import sys
    bufs = json.load(open('/home/claude/build/buffer_ids.json')) if os.path.exists('/home/claude/build/buffer_ids.json') else {}
    for p in d.P:
        open(f"{ROOT}/{folder(p)}/post.md",'w').write(md(p, bufs.get(p['num'])))
    if 'lic' in sys.argv:
        rows=[f"| {p['num']} | {'/'.join(reversed(p['date'].split('-')))} 16:00 | {BOOK[p['num']]} – archive.org `{p['ia']}` n{p['n']} | {INST[p['num']][0]} | {INST[p['num']][1]} |" for p in d.P]
        f='/home/claude/ytsud-soilof-aidem/LICENZE.md'; t=open(f).read()
        t=t.replace('\n\n## Fonti scartate per licenza','\n'+'\n'.join(rows)+'\n\n## Fonti scartate per licenza',1)
        t+="- Charles Butler, The Feminine Monarchie (1609/1634): nessuna copia con licenza utilizzabile → sostituito da Levett 1634 (post 021).\n- Seneca, copie KB (`ned-kbn-all`) ed EEB ad alta risoluzione: escluse (ProQuest EEB) → usata la copia Sevilla a bassa risoluzione (post 025).\n"
        open(f,'w').write(t)
    print('ok')

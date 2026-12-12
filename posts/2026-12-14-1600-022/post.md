# Post 022 – Hero's coin machine

- Uscita prevista: carosello 14/12/2026 16:00, Reel 14/12/2026 21:00 (Europe/Rome)
- Stato: bozze Buffer da approvare (regola fino al 29/12/2026)
- Design Canva: DAHcvTs9fxI (cartella dusty.folios)

## Fonti
- Immagine: Erone, Spiritali, tr. Aleotti, Bologna 1647 – https://archive.org/details/gliartificiosiec00hero/page/n44/mode/1up (immagine n44) – Getty Research Institute – **Nessuna licenza indicata – eccezione del 30/11/2026**
- 📜 Hero of Alexandria, Pneumatica (1st century AD), theorem 21
- 🏛 Gli artificiosi e curiosi moti spiritali di Herone, tr. G. B. Aleotti, Bologna: Carlo Zenero 1647, p. 29 – Getty Research Institute (via Internet Archive)
- ⚖️ Public domain (1647 printing)
- Attualità (slide 5): Circa 5 milioni di robot industriali in funzione nel mondo. Fonti: IFR, comunicato del 24/9/2026. Affidabilità 4/5.
- Traduzione: Dusty Folios.

## Correzioni del 04/12/2026 (verifica indipendente)
- **Bloccante corretto**: slide 2 e 3 (`-v2`) solo con l'intestazione visibile a p. 29; tolta la frase di p. 30 tradotta male (era il coperchio, non la moneta).
- Reel → `reel-v2.mp4`: evidenziatore del gruppo 2 allungato fino a "vaso."

## Didascalia carosello

Insert a coin, get water: a machine designed in Alexandria 2,000 years ago.
The coin dropped onto a small plate, tipped a lever and opened a valve; when the coin slid off, the flow stopped. Hero meant it for temples, where people purified themselves with water before entering.
—
Inserisci una moneta, esce l'acqua: una macchina progettata ad Alessandria 2.000 anni fa.
La moneta cadeva su un piattello, inclinava una leva e apriva una valvola; quando la moneta scivolava via, il flusso si fermava. Erone la pensò per i templi, dove ci si purificava con l'acqua prima di entrare.

📜 Hero of Alexandria, Pneumatica (1st century AD), theorem 21
🏛 Gli artificiosi e curiosi moti spiritali di Herone, tr. G. B. Aleotti, Bologna: Carlo Zenero 1647, p. 29 – Getty Research Institute (via Internet Archive)
⚖️ Public domain (1647 printing)
✍️ Traduzione: Dusty Folios

#heroofalexandria #vendingmachine #ancienttech #automation #historyofscience

## Slide
1. Copertina `slide-01-cover.jpg` · 2. Originale · 3. Traduzione · 4. Contesto · 5. today
6. "Which job would you never hand over to a machine?"
File pubblicati: `slide-01-cover.jpg`, `slide-02-v2.jpg`, `slide-03-v2.jpg`, `slide-04.jpg`, `slide-05.jpg`, `slide-06.jpg`
- Buffer carosello: 6b1271accdf2d3a0413bf0c9

## Reel

- Video: `reel-v2.mp4`, scheda `tools/reel/cfg_022.json` (nuovo look: ombra sul testo, sfumatura da y 800, nessuno sfarfallio)
- Buffer Reel: 6b1271adbfab66921bd41678

Didascalia Reel:

Insert coin, get water. Two thousand years ago.
Hero of Alexandria designed a coin-operated water dispenser for temples, with a lever, a plate and a valve.
Send this to someone who needs it.
—
Inserisci una moneta, esce l'acqua. Duemila anni fa.
Erone di Alessandria progettò un distributore d'acqua a moneta per i templi, con una leva, un piattello e una valvola.

📜 Hero of Alexandria, Pneumatica (1st century AD), theorem 21
🏛 Gli artificiosi e curiosi moti spiritali di Herone, tr. G. B. Aleotti, Bologna: Carlo Zenero 1647, p. 29 – Getty Research Institute (via Internet Archive)
⚖️ Public domain (1647 printing)
✍️ Traduzione: Dusty Folios · 🎵 Music: Seikilos epitaph (1st c. AD), played by Dusty Folios

#heroofalexandria #vendingmachine #ancientinventions #engineering #robotics

Primo commento (da pubblicare a mano subito dopo l'uscita del Reel):
> 📜 Full translation, context and sources: see the Hero's coin machine carousel on @dusty.folios
> —
> 📜 Traduzione completa, contesto e fonti nel carosello su macchina a moneta di Erone in @dusty.folios

## Hashtag (aggiornati il 04/12/2026)
Regola nuova (guida di stile, sezione 3b): niente hashtag fissi, set diverso per carosello e Reel. Aggiornati anche in Buffer.
- Carosello: #heroofalexandria #vendingmachine #ancienttech #automation #historyofscience
- Reel: #heroofalexandria #vendingmachine #ancientinventions #engineering #robotics

## Reel v2 breve (05/12/2026)
- Decisione dell'utente del 05/12: tutti i Reel in coda passano al formato v2 breve (guida di stile, sezione 12).
- File: `reel-v2-breve.mp4` (14,4 s), scheda `tools/reel/cfg_v2_022.json`, generatore `tools/reel/reel_v2.py`.
- Gancio: "Insert coin, get water. 2,000 years ago."
- Frase (dalla traduzione verificata): "A vessel: drop in a five-drachma coin, out comes water […]."
- Colpo di scena: "Designed by Hero of Alexandria, 1st century AD."
- Domanda: "Which job would you never hand over to a machine?" · invito: "Send this to an engineer."
- Buffer 6b1271adbfab66921bd41678: sostituiti il video e la riga dell'invito della didascalia ("Send this to an engineer." al posto di "Send this to someone who needs it."); resta **bozza da approvare**, data, ora e hashtag invariati. Il vecchio `reel*.mp4` resta nella cartella.

## Reel rifatto (09/12/2026)
`reel-v2-breve2.mp4`: telecamera larga e quasi ferma al posto degli spostamenti troppo rapidi; testi, musica e durata invariati.

## Musica "Seicilo" (12/12/2026)
- Decisione dell'utente del 12/12: prima melodia antica vera, l'Epitaffio di Seicilo (I-II secolo d.C.), per i Reel su Grecia e Roma antiche.
- File: `reel-v2-breve3.mp4`: video identico al precedente, cambia solo la musica (`"music": "seikilos"` nella scheda, `tools/reel/music_seikilos.py`).
- Fonte della melodia: stele di Seicilo, Tralle (Aydın), oggi al Museo Nazionale di Danimarca, Copenaghen. Note dalla trascrizione di pubblico dominio su Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Seikilos_score.png), confrontata con hymnsinger e Euterpes su GitHub.
- Didascalia del Reel: "🎵 Music: Seikilos epitaph (1st c. AD), played by Dusty Folios" al posto di "🎵 Music: Dusty Folios", anche in Buffer.

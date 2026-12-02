# Historygram – manuale tecnico di copertine, Reel e musiche

Aggiornato il 02/12/2026 (dopo la verifica indipendente). Le regole editoriali (cosa scrivere, lunghezze, tono) sono nella guida di stile, sezioni 11 e 12. Qui c'è il **come si fa**, per ripartire da una sessione nuova senza rifare prove.

## 0. Preparazione in una sessione nuova
1. Aggiungere il repository: `add_repo` bleo32/ytsud-soilof-aidem (accesso "push"), poi `git clone --depth 1 https://github.com/bleo32/ytsud-soilof-aidem /home/claude/ytsud-soilof-aidem` (timeout lungo: il repository pesa).
2. Font EB Garamond (serif di copertine e Reel), da salvare in `/home/claude/fonts/EBG.ttf`:
   `curl -L -o /home/claude/fonts/EBG.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/ebgaramond/EBGaramond%5Bwght%5D.ttf"` (font variabile: il peso si imposta con `set_variation_by_axes([peso])`, 400–600).
3. Strumenti: Python con Pillow e NumPy, ffmpeg (già presenti nello spazio di lavoro).
4. Gli script usano percorsi assoluti `/home/claude/ytsud-soilof-aidem/...` (alcuni vecchi usano `/home/claude/repo/...`: correggere il percorso prima di lanciarli).

## 1. Copertina del carosello (slide 1)
- Script: `tools/copertina.py`, funzione `cover(scan, box, hook, label, out, highlights, gs, hook_size)`. Esempio d'uso completo, con le coordinate di 8 post: `tools/copertine_005_014.py`.
- Parametri:
  - `box`: ritaglio (x0, y0, x1, y1) nelle coordinate della scansione, rapporto **4:5**. Può uscire dalla scansione: la parte mancante diventa marrone scuro, con bordo sfumato.
  - `highlights`: rettangoli della riga da evidenziare (coordinate della scansione). Oro #E8B43C, angoli arrotondati (raggio ≤ 22 px), bordi sfumati (blur 4).
  - `gs`: y sulla slide (1080×1350) da cui parte la sfumatura scura #1E0E0A (680–760 di solito; il gancio sta sotto).
  - `hook`: 3 righe con a capo espliciti, `hook_size` 84 px (ridurre se una riga sborda).
  - `label`: etichetta bordeaux #7A1F1A in alto a sinistra, "AUTORE/OPERA · LUOGO · DATA" in maiuscolo.
  - In basso, in oro #D6B26E: "@dusty.folios" a sinistra e "swipe →" a destra.
- Altri esempi con coordinate: `tools/copertine_2026-12-02.py` (010, 008 e 016 v2; per 016 la pagina si taglia prima delle righe da escludere, così la parte mancante sfuma nel marrone scuro).
- **Righe vicine**: prima di salvare, leggere tutte le righe visibili sopra e sotto il passo. Se c'è un termine offensivo, ritagliare la pagina più in alto o tagliare la sorgente prima di quella riga (esempio 016).
- Uscita: `posts/<cartella>/slide-01-cover.jpg` (JPG qualità 88). Ogni rifacimento con un nome nuovo (`-cover2`), poi si aggiorna la slide 1 del post in Buffer (edit_post con tutte e 6 le immagini).
- **Come trovare le coordinate**: disegnare una griglia sulla scansione (righe ogni 25–100 px con le etichette), guardare un'anteprima ridotta, poi controllare il risultato a vista. Correggere sempre l'altezza: la prima stima tende a cadere mezza riga sopra o sotto.

## 2. Reel: il generatore
- Script: `tools/reel/reel_engine.py`. Uso, dalla cartella che contiene anche `mhelp.py` (gli strumenti musicali), cioè `tools/reel/` o una sua copia di lavoro:
  `cd /home/claude/ytsud-soilof-aidem/tools/reel && python3 reel_engine.py cfg_<nome>.json /home/claude/reel/<nome>`
  Produce `<nome>.wav` (musica), `<nome>-video.mp4` (video muto) e `<nome>.mp4` (finale). Stampa la scaletta con i tempi. Ci vogliono circa 4–5 minuti per un Reel da 30 s.
- Schede già pronte (esempi da copiare, tutte entro i limiti di parole dal 02/12): `cfg_dragons.json` (inglese antico, da sinistra a destra, 3 frasi), `cfg_saadi.json` (persiano, da destra a sinistra, 3 frasi), `cfg_hesiod.json` (greco, 3 frasi con evidenziatore diviso a metà riga), `cfg_hippocrates.json`.
- **Il generatore non controlla i limiti di parole**: li calcola solo per la durata. Controllarli con `words()` prima di lanciare il rendering (gancio ≤ 10, ogni frase ≤ 10, contesto ≤ 11, domanda ≤ 11). `words()` non conta "[…]" né i segni senza lettere o cifre (·, —, la virgola isolata dopo "[…],").
- **Una frase, un gruppo**: ogni frase della traduzione deve avere come gruppo esattamente le parole originali che traduce. Se una riga contiene due frasi, il gruppo si ferma a metà riga (misurare la x su un ritaglio con righello, es. Esiodo x 455–812 e 818–1300).

### 2.1 Scheda JSON del Reel
| Campo | Cosa contiene |
|---|---|
| `scan` | percorso della scansione (di solito `source-scan.jpg`; per pagine grandi un ritaglio dedicato, es. `reel-scan.jpg`) |
| `label` | etichetta in alto, come nella copertina |
| `hook`, `hook_size` | gancio su 3 righe (≤ 10 parole), 94–100 px |
| `rtl` | `true` per le scritture da destra a sinistra (persiano, arabo, ebraico): l'evidenziatore scorre da destra |
| `radius` | raggio degli angoli dell'evidenziatore (18 di solito, 26 per righe alte come il persiano) |
| `wide` | inquadratura larga iniziale e finale [cx, cy, h] |
| `mid` | inquadratura durante contesto e domanda [cx, cy, h] |
| `groups` | uno per frase della traduzione: `lines` = rettangoli delle righe [x0, y0, x1, y1]; `cam0` e `cam1` = inquadratura a inizio e fine passata |
| `translation` | una voce per frase: `text` = righe di testo (≤ 10 parole per frase, max 3 frasi, tagli con […]) |
| `context` | 2–3 righe (≤ 11 parole); la prima è in oro |
| `question` | domanda della slide 6 su 3 righe (≤ 11 parole) |

### 2.2 Inquadrature (regole pratiche)
- Coordinate sempre in pixel della scansione. Un'inquadratura [cx, cy, h] mostra un rettangolo alto `h` e largo `h × 9/16`, centrato in (cx, cy).
- La scansione viene allungata in basso di 700 px marrone scuro, così la telecamera può scendere sulle ultime righe (quella zona finisce sotto la sfumatura).
- **Mettere la riga evidenziata a circa 700 px dall'alto dello schermo**, sopra il testo: `cy = y_centro_riga + 0,135 × h`.
- `h` tipico: 900–1000 per la lettura (più largo vuol dire spostamenti più morbidi), 1077 (tutta l'altezza) per `wide`. Con `h = 640` gli spostamenti sono troppo veloci: l'utente li ha bocciati sul primo Reel di Saadi.
- `cam0` e `cam1`: la telecamera segue l'evidenziatore. Sinistra→destra: cam0 a sinistra, cam1 a destra; da destra a sinistra il contrario.
- Il passaggio da una frase all'altra avviene tra la fine della passata e l'inizio del blocco successivo (circa 2 s): niente scatti.

### 2.3 Tempi (calcolati dalle parole, a battute intere)
- 100 BPM, **1 battuta = 2,4 s**. Ogni parte dura il numero intero di battute necessario:
  - gancio e ogni frase della traduzione: parole / 2,5 + 0,8 s;
  - contesto: parole / 3 + 0,8 s; domanda: parole / 3 + 1,0 s, minimo 2 battute;
  - zoom: 1 battuta.
- Non contano come parole: […] e i segni senza lettere o cifre ("·", "—", "–", una virgola rimasta sola dopo "[…],"). Corretto il 02/12: prima la virgola dopo "[…]," contava e allungava il Reel di Ippocrate di una battuta.
- Passata dell'evidenziatore: parte 0,2 s dopo l'inizio del blocco e dura `min(75% del blocco, max(2,4 s, lunghezza riga / 450 px al s))`, divisa tra le righe del gruppo in proporzione alla lunghezza.
- Le frasi della traduzione restano tutte sullo schermo fino all'inizio del contesto.
- Risultati: Hávamál 21,6 s (vecchio metodo), Esiodo 28,8 s, Saadi, draghi e Ippocrate 31,2 s.

### 2.4 Aspetto (fissato nel generatore)
- 1080×1920, 30 fps, H.264 CRF 20 (preset veryfast), AAC 192k.
- Profondità di campo: nitido intorno a y = 720, sfocato sopra e sotto (sfocatura a 1/6 di risoluzione).
- Vignettatura, luce calda in alto a sinistra, sfumatura scura da y = 930 (testo sotto), velo scuro in alto (etichetta leggibile).
- Evidenziatore oro (232, 180, 60) al 55%, bordi sfumati (blur 6).
- **Apertura dinamica**: zoom che parte dal primo fotogramma (fino all'80% dell'altezza iniziale durante il gancio) e **lampo d'oro** sulla prima riga tra 0,15 e 2,2 s.
- Testi in EB Garamond, crema #F7F0E6 e oro #D6B26E, a x = 80. Gancio 94–100 px da y = 1130; traduzione 56 px da y = 1000; contesto 54 px da y = 1150; domanda 90 px da y = 1080, con "Send this to someone who needs it." 46 px in oro.
- Zone libere: i 250 px in alto e i 400 px in basso (interfaccia di Instagram). Niente @dusty.folios nel Reel: il nome compare già.
- Fine: l'evidenziatore svanisce e la telecamera torna all'inquadratura iniziale, così il Reel si ripete senza stacco.

## 3. Musiche (generate da Claude, senza diritti)
- Strumenti di sintesi in `tools/reel/mhelp.py`: corde pizzicate (Karplus-Strong: lira, koto, guzheng, clavicembalo), fiati (flauto, shakuhachi, dizi, con soffio e vibrato), percussioni (doum/tek del tamburo a cornice, taiko, blocchi di legno, gong), eco.
- **"mito"**, la base approvata, usata dal generatore:
  - re minore, accordi Re m – Do – Si♭ – La a ciclo, una battuta ciascuno (cadenza "andalusa"; il do diesis sul La dà il colore orientale); **l'ultima battuta è sempre La**, così il Reel si ripete senza stacco;
  - arpeggi di lira a ottavi in tutte le battute (più piano durante il contesto);
  - tamburo a cornice (doum su 1 e 3½, tek su 2, 2½, 4, 4½) durante zoom, traduzione e domanda; fermo su gancio e contesto;
  - flauto: frase sullo zoom e sulla **prima battuta di ogni frase della traduzione** (le battute in più sono pausa di lettura con sola lira); frase all'ottava alta sulla domanda;
  - clavicembalo a sedicesimi su contesto e domanda;
  - colpo grave (doum) a ogni cambio di scena: zoom, prima frase, contesto, domanda;
  - bordone Re–La sotto tutto.
- **Giappone** (`music_jp.py`, approvata): koto al posto della lira, shakuhachi con note che scivolano dal basso ed eco ampia, scala "in" (Re Mi♭ Sol La Si♭), taiko radi e legnetti hyoshigi. Per post giapponesi.
- **Cina** (`music_cn.py`, approvata): guzheng con **glissando** prima di ogni transizione, dizi brillante con abbellimento prima delle note lunghe, pentatonica (Re Fa Sol La Do), tamburo, muyu e piccolo gong alle transizioni. Per post cinesi.
- **Da fare**: Giappone e Cina esistono solo come tracce fisse da 19,2 s (vecchia scaletta). Prima del primo Reel giapponese o cinese vanno portate nel generatore, con la stessa logica a battute della "mito" (oggi il campo `music` della scheda è ignorato e il generatore usa sempre la "mito").
- Scartate dall'utente: lo-fi senza melodia, lo-fi con melodia, "epico nordico" (tamburi di guerra). Il fruscio da vinile del lo-fi era sgradevole ("graffiato").

## 4. Pubblicazione del Reel
1. Copiare il video in `posts/<cartella del post>/reel.mp4` (rifacimenti: `reel-v2.mp4`, …), commit e push, e controllare che il link raw risponda 200.
2. Buffer: `create_post` con `metadata.instagram.type = "reel"`, `shouldShareToFeed: true`, asset video con `thumbnailOffset` 1200–1500 ms (fotogramma con il gancio), `customScheduled` alle **21:00** Roma, **`saveToDraft: true`** (primi 30 giorni). Claude non può trasformare la bozza in programmato: lo fa l'utente.
3. Didascalia del Reel: come quella del carosello (EN poi IT), con "Send this to someone who needs it." e "🎵 Music: Dusty Folios" nel blocco fonti.
4. Nel `post.md`: didascalia del Reel, ID Buffer e **testo del primo commento**, che l'utente pubblica a mano subito dopo l'uscita (il piano gratuito non permette il commento automatico):
   > 📜 Full translation, context and sources: see the <tema> carousel on @dusty.folios
   > —
   > 📜 Traduzione completa, contesto e fonti nel carosello su <tema> in @dusty.folios
5. Per sostituire il video di un post esistente: `edit_post` con il nuovo asset video (link con nome nuovo).

## 5. Lezioni imparate (01–02/12/2026)
- **Controllare sempre che la riga evidenziata sia il passo tradotto.** Hávamál 76 e 77 iniziano con le stesse parole: la prima copertina evidenziava la 76.
- **Scritture da destra a sinistra**: la posizione delle parole letta a vista sull'immagine non è affidabile (rischio di vederla specchiata). Ricavare le righe dai segni sicuri, come le rubriche rosse e i separatori, e dal verso di lettura; poi controllare un fotogramma a piena risoluzione. Esempio Saadi: separatori rossi a x 1317–1349 e 763–794 → "نماند قرار" a destra (fine del distico precedente), poi i due mezzi versi della frase finale.
- **Greco nelle slide di Canva**: il vecchio font del modello non aveva π e μ. Dal 02/12 la pagina 2 del modello usa EB Garamond e il greco esce giusto da Canva. Solo per i design copiati prima di quella data: ricomporre il testo della slide 2 con EB Garamond (riquadro crema sopra il testo di Canva, stessa posizione e dimensione) → `slide-02-v2.jpg`.
- La verifica indipendente del 02/12 ha trovato 7 errori su 108 controlli, tutti dovuti a passaggi non ricontrollati: evidenziatore non allineato alla frase, limiti di parole superati, righe vicine offensive, font. Per questo il controllo finale si fa sempre con un verificatore separato.
- L'utente vuole **tempo per leggere**: meglio 30 s leggibili che 20 s di corsa. Testi brevi e di lunghezza costante tengono i Reel tra 25 e 32 s.
- I generatori di immagini e video (ChatGPT/Sora) ridisegnano le pagine antiche e inventano il testo: si usano solo come riferimento di stile, mai come materiale pubblicato.
- Buffer conserva i link: ogni rifacimento va caricato con un nome nuovo.

## 6. Esempi già fatti (per orientarsi)
| Post | Scheda | Scrittura | Note |
|---|---|---|---|
| 004 Hávamál | `reel_havamal2.py` (vecchio script a tempi fissi) | norreno, sinistra→destra | 21,6 s, unico Reel "corto" del test |
| 006 Saadi | `cfg_saadi.json` | persiano, destra→sinistra | v4: 3 frasi, gruppi ricavati dai separatori rossi |
| 007 Draghi | `cfg_dragons.json` | inglese antico, sinistra→destra | 3 gruppi di righe, scansione allungata in basso |
| 010 Esiodo | `cfg_hesiod.json` | greco, sinistra→destra | v2: 3 gruppi, uno spezzato a metà riga; 28,8 s |
| 013 Ippocrate | `cfg_hippocrates.json` | greco, sinistra→destra | v2: "[…]" nella frase 2; scansione dedicata `reel-scan.jpg` |

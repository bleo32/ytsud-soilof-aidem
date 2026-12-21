# Historygram – manuale tecnico di copertine, Reel e musiche

Aggiornato il 21/12/2026: campo **`series`** della scheda v2 (sezione 2bis). Il 12/12/2026: **regola di rotazione delle musiche**, **melodie antiche vere "Sumer" e "Seicilo"** e **nuova musica "Europa"** (sezione 3.1). L'11/12: regole di licenza delle musiche, musica "Persia" e piano delle nuove tracce (sezione 3). Il 05/12: **generatore dei Reel v2** (`reel_v2.py`, formato breve da 14,4 s, sezione 2bis), in uso per tutti i Reel dal 05/12. Prima (04/12): inquadrature per riga `line_cams`, coordinate dal profilo d'inchiostro, scansioni allungate, nuovo look. Le regole editoriali (cosa scrivere, lunghezze, tono) sono nella guida di stile, sezioni 11 e 12. Qui c'è il **come si fa**, per ripartire da una sessione nuova senza rifare prove.

## 0. Preparazione in una sessione nuova
1. Aggiungere il repository: `add_repo` bleo32/ytsud-soilof-aidem (accesso "push"), poi `git clone --depth 1 https://github.com/bleo32/ytsud-soilof-aidem /home/claude/ytsud-soilof-aidem` (timeout lungo: il repository pesa).
2. Font EB Garamond (serif di copertine e Reel), da salvare in `/home/claude/fonts/EBG.ttf`:
   `curl -L -o /home/claude/fonts/EBG.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/ebgaramond/EBGaramond%5Bwght%5D.ttf"` (font variabile: il peso si imposta con `set_variation_by_axes([peso])`, 400–600).
3. Strumenti: Python con Pillow, NumPy e OpenCV (`cv2`), ffmpeg (già presenti nello spazio di lavoro). Lo spazio di lavoro ha 2 processori: al massimo 2 rendering insieme.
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
- **Come trovare le coordinate**: vedi sezione 2.4 (profilo d'inchiostro). La lettura a occhio su un'immagine con griglia sbaglia anche di 70 px.

## 2bis. Reel v2 (formato in uso dal 05/12/2026)
- **Campo `series` (dal 21/12/2026):** nome della serie ("Ancient wisdom", "Then & now", "Strange but true"); il generatore lo scrive in maiuscolo e in oro dentro la pillola bordeaux, prima dell'etichetta, separato da "  ·  ". Controllare che serie + etichetta stiano entro la larghezza (accorciare l'etichetta se serve, come per l'Arthashastra).
- **Campo `vertical` (dal 21/12/2026):** `true` per le scritture in colonna (cinese, giapponese): l'evidenziatura scende dall'alto in basso. Primo uso: 038 Laozi. Un'etichetta troppo lunga ora si rimpicciolisce da sola fino a 930 px.
- Script: `tools/reel/reel_v2.py` (usa `reel_engine.py` per font, musica e funzioni di base, che resta invariato per i Reel vecchi).
  `cd /home/claude/ytsud-soilof-aidem/tools/reel && python3 reel_v2.py cfg_v2_<nome>.json /home/claude/out/<nome>` → `<nome>.mp4` (finale), `<nome>.wav`, `<nome>-video.mp4`. Circa 5–6 minuti per una coppia di Reel in parallelo (al massimo 2, in primo piano).
- **Scaletta** (100 BPM, 1 battuta = 2,4 s): gancio 1 battuta → un blocco di 2 battute per ogni frase (`blocks`) → colpo di scena 1 battuta (`twist_bars` per cambiarla) → domanda + invito 2 battute. Breve = 1 frase, **14,4 s**; media = 2 frasi, 19,2 s.
- **Scheda `cfg_v2_<nome>.json`**:

| Campo | Cosa contiene |
|---|---|
| `scan`, `label`, `wide`, `mid`, `groups`, `rtl`, `radius` | copiati dalla scheda vecchia (stesse coordinate, stessi gruppi di righe) |
| `hook`, `hook_size` | gancio su 2–3 righe, 100 px |
| `blocks` | lista di frasi: `text` = righe (80 px) e `group` = indice del gruppo da evidenziare, **una lista di gruppi** se la frase occupa più gruppi (es. `[1, 2]`, righe percorse in fila) oppure `null` (nessun evidenziatore, es. "On the twentieth day she died.") |
| `twist` | colpo di scena in oro, 72 px |
| `twist_group`, `twist_bars` | facoltativi: se il colpo di scena è una frase del libro, gruppo da evidenziare e 2 battute (Levett) |
| `question`, `cta` | domanda della slide 6 (84 px) e invito mirato in oro (50 px), es. "Send this to a book lover." |

- **Comportamento** (fissato nel codice): il testo della frase compare **parola per parola** mentre l'evidenziatore scorre (2,2 parole al secondo se non c'è evidenziatore); lampo d'oro sulla prima riga durante il gancio; l'evidenziatore si spegne quando arriva una frase con `group: null`; alla fine la domanda sfuma e il gancio ricompare (0,45 s), così il Reel riparte senza stacco; la telecamera torna su `wide`.
- **Controlli prima del rendering**: ogni riga ≤ 920 px (misurata con `font(size, 500)` e `textlength`); la frase deve essere presa parola per parola dalla traduzione verificata (tagli con […]).
- **Controlli dopo il rendering**: foglio di fotogrammi (`/home/claude/sheet.py video.mp4 out.png t1,t2,…`, script di lavoro da riscrivere in una sessione nuova) a 0,6 / 2,7–6,3 (ogni 0,6 s) / 7,6 / 10,2 / 12,4 / 14,2 s: l'evidenziatore deve restare dentro l'inquadratura fino all'ultima parola della riga. Con `h` 900–950 si vedono solo ~510–535 px di scansione in larghezza: sulle righe lunghe servono `line_cams` che scorrono fino alla fine della riga.
- Montaggio audio e video con `-t <durata>` e **senza `-shortest`** (perdeva 4 fotogrammi).
- Schede pronte: `cfg_v2_cicero.json` (breve), `cfg_v2_hippocrates.json` (media, frase senza evidenziatore), `cfg_v2_gerard.json` e `cfg_v2_leo.json` (gruppi `[1, 2]`), `cfg_v2_018.json` (arabo, `rtl`), `cfg_v2_021.json` (`twist_group`, 16,8 s), `cfg_v2_017.json` … `cfg_v2_026.json`.
- Errori risolti durante lo sviluppo: la riga successiva traspariva (ora si disegnano solo le parole visibili); memoria esaurita con due rendering (ora una sola immagine in memoria per blocco); domanda e gancio sovrapposti nel loop (ora dissolvenze in sequenza).

## 2. Reel: il generatore (formato vecchio, 01–04/12)
- Script: `tools/reel/reel_engine.py`. Uso, dalla cartella che contiene anche `mhelp.py` (gli strumenti musicali), cioè `tools/reel/` o una sua copia di lavoro:
  `cd /home/claude/ytsud-soilof-aidem/tools/reel && python3 reel_engine.py cfg_<nome>.json /home/claude/reel/<nome>`
  Produce `<nome>.wav` (musica), `<nome>-video.mp4` (video muto) e `<nome>.mp4` (finale). Stampa la scaletta con i tempi. Ci vogliono circa 4–5 minuti per un Reel da 30 s (8–9 minuti se ne girano due insieme).
- Schede già pronte (esempi da copiare): `cfg_dragons.json` (inglese antico, 3 frasi), `cfg_saadi.json` (persiano, da destra a sinistra), `cfg_hesiod.json` (greco, evidenziatore diviso a metà riga), `cfg_hippocrates.json`, `cfg_hitopadesha.json` (devanagari, 2 frasi, 26,4 s), `cfg_cicero.json` (gotico latino, `line_cams`), `cfg_gerard.json` (inglese 1597, testo piccolo, `h` 850, `line_cams`), `cfg_leo.json` (italiano 1554, scansione dedicata, `line_cams`).
- **Il generatore non controlla i limiti di parole**: li calcola solo per la durata. Controllarli con `words()` prima di lanciare il rendering (gancio ≤ 10, ogni frase ≤ 10, contesto ≤ 11, domanda ≤ 11). `words()` non conta "[…]" né i segni senza lettere o cifre (·, —, la virgola isolata dopo "[…],").
- **Una frase, un gruppo**: ogni frase della traduzione deve tradurre **tutte e sole** le parole originali del suo gruppo. Se una riga contiene due frasi, il gruppo si ferma a metà riga. Errore trovato il 04/12 (Cicerone v1): il gruppo comprendeva "in principibus et" ma la frase non lo traduceva → o si traduce, o si spezza il rettangolo e si segna […].

### 2.1 Scheda JSON del Reel
| Campo | Cosa contiene |
|---|---|
| `scan` | percorso della scansione (di solito `source-scan.jpg`; per pagine grandi o da allungare un ritaglio dedicato `reel-scan.jpg`, vedi 2.5) |
| `label` | etichetta in alto, come nella copertina |
| `hook`, `hook_size` | gancio su 3 righe (≤ 10 parole), 94–100 px |
| `rtl` | `true` per le scritture da destra a sinistra (persiano, arabo, ebraico): l'evidenziatore scorre da destra |
| `radius` | raggio degli angoli dell'evidenziatore (18 di solito, 14 per righe basse come Gerard, 26 per righe alte come il persiano) |
| `wide` | inquadratura larga iniziale e finale [cx, cy, h]: deve contenere la **prima riga del gruppo 1**, dove cade il lampo d'oro del gancio |
| `mid` | inquadratura durante contesto e domanda [cx, cy, h] |
| `groups` | uno per frase della traduzione: `lines` = rettangoli delle righe [x0, y0, x1, y1]; `cam0` e `cam1` = inquadratura a inizio e fine passata |
| `groups[].line_cams`, `travel` | **facoltativi (dal 04/12)**: una coppia di inquadrature [[inizio], [fine]] per ogni riga del gruppo, e una pausa di `travel` secondi (0,9–1,2; predefinito 0,7) tra una riga e l'altra in cui la telecamera "va a capo". Se c'è `line_cams`, `cam0`/`cam1` non servono |
| `translation` | una voce per frase: `text` = righe di testo (≤ 10 parole per frase, max 3 frasi, tagli con […]) |
| `context` | 2–3 righe (≤ 11 parole); la prima è in oro |
| `question` | domanda della slide 6 su 3 righe (≤ 11 parole) |
| `q_size` | facoltativo: corpo della domanda (predefinito come il gancio; 84 se una riga è lunga, es. 021, 026) |
| `legacy_look` | facoltativo: `true` = vecchio aspetto (senza ombra, sfumatura da y 930, gancio con sfarfallio). Solo per rifare Reel vecchi identici |

### 2.2 Inquadrature (regole pratiche)
- Coordinate sempre in pixel della scansione. Un'inquadratura [cx, cy, h] mostra un rettangolo alto `h` e largo `h × 9/16`, centrato in (cx, cy). La telecamera non esce mai dalla scansione (il centro viene spostato).
- La scansione viene allungata in basso di 700 px marrone scuro, così la telecamera può scendere sulle ultime righe. Se la pagina finisce subito sotto il passo, il bordo netto pagina/marrone si vede: usare una scansione allungata (2.5).
- **Mettere la riga evidenziata a circa 700 px dall'alto dello schermo**, sopra il testo: `cy = y_centro_riga + 0,135 × h`.
- `h` tipico: 900–1000 per la lettura, 850 per testo molto piccolo (Gerard, righe di 38 px), 1077 o l'altezza della scansione per `wide`. Con `h = 640` gli spostamenti sono troppo veloci: l'utente li ha bocciati sul primo Reel di Saadi.
- `cam0` e `cam1`: la telecamera segue l'evidenziatore. Sinistra→destra: cam0 a sinistra, cam1 a destra; da destra a sinistra il contrario.
- **Gruppi su più righe lontane** (fine riga a destra → inizio della riga dopo a sinistra): con solo `cam0`/`cam1` l'evidenziatore corre fuori quadro. Usare `line_cams`: per ogni riga la telecamera resta sulla riga mentre l'oro scorre, poi va a capo nella pausa `travel` (durante la pausa non si vede oro: è normale). Con salti di 1.000–1.600 px usare `travel` 0,9–1,2 s.
- La somma delle passate e delle pause deve stare nel 75% del blocco: con blocchi da 2 battute (4,8 s) e 2 righe, `travel` 1,2 lascia 2,4 s di passata.
- Il passaggio da una frase all'altra avviene tra la fine della passata e l'inizio del blocco successivo (circa 2 s): niente scatti.

### 2.3 Tempi (calcolati dalle parole, a battute intere)
- 100 BPM, **1 battuta = 2,4 s**. Ogni parte dura il numero intero di battute necessario:
  - gancio e ogni frase della traduzione: parole / 2,5 + 0,8 s;
  - contesto: parole / 3 + 0,8 s; domanda: parole / 3 + 1,0 s, minimo 2 battute;
  - zoom: 1 battuta.
- Non contano come parole: […] e i segni senza lettere o cifre ("·", "—", "–", una virgola rimasta sola dopo "[…],").
- Passata dell'evidenziatore: parte 0,2 s dopo l'inizio del blocco e dura `min(75% del blocco − pause, max(2,4 s, lunghezza riga / 450 px al s))`, divisa tra le righe del gruppo in proporzione alla lunghezza.
- Le frasi della traduzione restano tutte sullo schermo fino all'inizio del contesto.
- Risultati: Hávamál 21,6 s (vecchio metodo), Hitopadesha 26,4 s (2 frasi), Esiodo 28,8 s, Saadi, draghi, Ippocrate, Cicerone, Gerard, Leone Africano 31,2 s.

### 2.4 Coordinate: il profilo d'inchiostro (dal 04/12)
- **Non fidarsi della lettura a occhio**, nemmeno su un'immagine con griglia: il 04/12 su Cicerone la stima era 255 contro il valore vero 330 (75 px). Metodo affidabile:
  1. **Righe**: sommare i pixel scuri (es. < 80–110 di grigio) per ogni riga di pixel nella colonna del testo; i picchi sono il corpo delle lettere, i minimi gli spazi tra le righe → y0/y1 del rettangolo nei minimi.
  2. **Parole**: nella fascia di una riga, cercare le colonne senza inchiostro; le serie di colonne con inchiostro separate da più di 6–14 px sono le parole (o gruppi di parole stampate attaccate). Abbassare la soglia per separare parole vicine (es. "bernātibz·Ⲏabere").
  3. **Controllo**: ritagliare il confine trovato e ingrandirlo 2–3 volte per vedere che parola c'è a sinistra e a destra.
- Gli script di lavoro del 04/12 (`gaps.py`, `zoom.py`) non sono nel repository: si riscrivono in poche righe.

### 2.5 Scansioni dedicate al Reel (`reel-scan.jpg`)
- **Pagina da tagliare** (righe offensive vicine, es. 016): ritaglio di `source-page.jpg` che si ferma prima delle righe da escludere, ultimi ~70 px sfumati nel marrone (40, 24, 16). Le coordinate della scheda si riferiscono al ritaglio.
- **Pagina da allungare** (passo in fondo a `source-scan.jpg`, es. 015): ritrovare `source-scan.jpg` dentro `source-page.jpg` con `cv2.matchTemplate` a più scale (prima a 1/4 di risoluzione, poi raffinando: 015 → larghezza 2800 px, origine (150, 2131), differenza media 3,9/255), poi ritagliare la stessa zona allungata in basso e ridimensionarla alla larghezza della scansione. Così **le coordinate restano identiche** a quelle di `source-scan.jpg`.

### 2.6 Aspetto (fissato nel generatore)
- 1080×1920, 30 fps, H.264 CRF 20 (preset veryfast), AAC 192k.
- Profondità di campo: nitido intorno a y = 720, sfocato sopra e sotto (sfocatura a 1/6 di risoluzione).
- Vignettatura, luce calda in alto a sinistra, sfumatura scura da y = 800 (930 nel vecchio aspetto), ombra morbida dietro i testi, velo scuro in alto (etichetta leggibile). Vedi 2.7.
- Evidenziatore oro (232, 180, 60) al 55%, bordi sfumati (blur 6).
- **Apertura dinamica**: zoom che parte dal primo fotogramma (fino all'80% dell'altezza iniziale durante il gancio) e **lampo d'oro** sulla prima riga tra 0,15 e 2,2 s.
- Testi in EB Garamond, crema #F7F0E6 e oro #D6B26E, a x = 80. Gancio 94–100 px da y = 1130; traduzione 56 px da y = 1000; contesto 54 px da y = 1150; domanda 90 px da y = 1080, con "Send this to someone who needs it." 46 px in oro.
- Zone libere: i 250 px in alto e i 400 px in basso (interfaccia di Instagram). Niente @dusty.folios nel Reel: il nome compare già.
- Fine: l'evidenziatore svanisce e la telecamera torna all'inquadratura iniziale, così il Reel si ripete senza stacco.
- Punti segnalati dalla verifica del 04/12 (contrasto della traduzione, sfarfallio del gancio nel loop): **risolti** con il nuovo look (2.7), approvato dall'utente il 04/12.

### 2.7 Nuovo look (predefinito dal 04/12/2026)
Deciso dall'utente il 04/12 dopo la verifica (contrasto e sfarfallio). Il motore lo applica da solo, senza campi nella scheda:
- ombra morbida dietro tutti i testi (gancio, traduzioni, contesto, domanda);
- sfumatura scura che parte da y 800 (prima 930): le traduzioni non stanno più sulla pergamena chiara;
- il gancio non sparisce e non ritorna nel primo secondo: niente sfarfallio nel loop.
Provato su Leone Africano (`leo_newlook.mp4`) e usato per i Reel 017–026. Per un Reel vecchio da rifare identico: `"legacy_look": true`.

### 2.8 Rendering in lotti
- 2 CPU nello spazio di lavoro: al massimo **2 Reel in parallelo** (circa 5–6 minuti per coppia).
- I processi lasciati in background **si fermano quando finisce il turno di Claude**: lanciare i rendering in primo piano (coppie, timeout 10 minuti) e controllare che esista `rNNN.mp4` (non solo `rNNN-video.mp4`).
- Controllo visivo con `tools/lotto/sheets.sh NNN …`: un foglio di fotogrammi (inizio, metà, fine di ogni segmento) per Reel.
- **Lotti di più post** (dal 04/12): tutti i testi in `tools/lotto/posts_data.py`, poi `gen.py` (cartelle, copertine, schede), `queue.sh` (rendering), `gen2.py` per rifare solo copertine o schede corrette dopo la verifica. Istruzioni in `tools/lotto/LEGGIMI.md`.
- **Contesto**: il limite di 11 parole vale per tutto il blocco (riga con autore e data + frase), contato con `words()` (esclusi "[…]" e segni come "·"). 11 parole = 2 battute (11/3 + 0,8 = 4,5 s ≤ 4,8 s); oltre, il Reel si allunga di una battuta.

## 3. Musiche (generate da Claude, senza diritti)

### 3.0 Licenze (decisione dell'utente, 11/12/2026)
- **Ammesse solo due fonti**, perché la pagina sarà monetizzata:
  1. **musica generata da Claude** (come la "mito"): nessuna licenza, tutta nostra, valida anche fuori da Instagram, a tempo con le transizioni;
  2. **melodie antiche in pubblico dominio suonate dai nostri strumenti** (es. epitaffio di Seicilo, Ildegarda di Bingen, Cantigas de Santa Maria, danze rinascimentali): la composizione è libera e l'esecuzione sintetizzata è nostra.
- **Regole per le melodie antiche**: mai usare registrazioni altrui (ogni esecuzione ha un proprio diritto); trascrivere da fonti antiche, da facsimili o da edizioni già in pubblico dominio, perché arrangiamenti ed edizioni moderne possono essere protetti. Annotare nel `post.md` la fonte della melodia (manoscritto o edizione, con link). Didascalia: "🎵 Music: <titolo> (<epoca>), played by Dusty Folios".
- **Escluse**: libreria musicale di Instagram (licenza solo per uso personale non commerciale; non vale fuori da Instagram; lo strumento Buffer di Claude non la allega), librerie gratuite tipo Pixabay (rischio di reclami automatici), librerie a pagamento tipo Epidemic Sound (costo mensile, piano base solo non commerciale).

### 3.1 Strumenti e tracce approvate
- **Scelta della musica**: campo `"music"` della scheda. `"persia"` → `music_persia.py`; `"europa"` → `music_europa.py`; `"seikilos"` → `music_seikilos.py`; `"sumer"` → `music_sumer.py`; `"cina"` → `music_cina.py` (dal 21/12/2026, primo uso 038 Laozi; versione nel generatore ancora da ascoltare e confermare dall'utente); assente o qualsiasi altro valore → "mito" (il Giappone non è ancora nel generatore, vedi 3.2). Il selettore è all'inizio di `music()` in `reel_engine.py`; la "mito" è invariata.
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
- **Persia** (`music_persia.py`, `"music": "persia"`, **approvata l'11/12/2026**, primo uso: Hafez 029, `reel-v2-breve2.mp4`). Per post persiani e arabi.
  - modo Hijaz su Re (Re Mi♭ Fa♯ Sol La Si♭ Do), accordi Re – Sol m – Mi♭ – Do m a ciclo, una battuta ciascuno; **l'ultima battuta è sempre Do m** (Do m → Re alla ripartenza), così il Reel si ripete senza stacco;
  - oud (Karplus-Strong grave e morbido + ottava bassa) con tremolo sulla tonica nel primo tempo, poi figura spezzata;
  - ney (`wind` con molto soffio, scivolate sulle note lunghe, abbellimento di un semitono sopra, vibrato ampio) con eco 0,36 s; stesse regole di entrata del flauto della "mito" (zoom, prima battuta di ogni frase, ottava alta sulla domanda);
  - daf: colpo grave (doum + sonagli) su 1 e 3½, colpi sul bordo con sonagli su 2, 2½, 4, 4½; colpo grave a ogni cambio di scena;
  - santur (corda brillante + ottava) a sedicesimi su colpo di scena e domanda, al posto del clavicembalo;
  - bordone Re–La sotto tutto. Volume medio −21 dB, come la "mito".
- **Europa** (`music_europa.py`, `"music": "europa"`, **approvata il 12/12/2026**). Per l'Europa medievale e rinascimentale (dal Medioevo al 1700, Islanda compresa); Grecia e Roma antiche restano con la "mito". Primi usi: 020 León Pinelo, 021 Levett, 024 Íslendingabók, 026 Tusser, 028 Gerald of Wales (`reel-v2-breve3.mp4`).
  - modo dorico su Re (Re Mi Fa Sol La Si Do), accordi Re m – Sol – Do – La a ciclo, una battuta ciascuno (il Sol maggiore col si naturale dà il colore antico); **l'ultima battuta è sempre La**;
  - liuto (Karplus-Strong chiaro) a ottavi, basso marcato sul primo e sul terzo tempo;
  - flauto dolce (`wind` con poco soffio e vibrato appena accennato), eco 0,32 s; stesse regole di entrata del flauto della "mito";
  - tamburello da danza (tabor) su 1 e 3, legnetto su 2, 4, 4½, durante zoom, frase e domanda;
  - organo positivo (accordi tenuti, attacco lento) su colpo di scena e domanda, al posto del clavicembalo;
  - campana (parziali di campana da chiesa su Re) + colpo grave leggero a ogni cambio di scena;
  - bordone Re–La come una ghironda. Volume medio −20 dB.
- **Seicilo** (`music_seikilos.py`, `"music": "seikilos"`, **approvata il 12/12/2026**): prima **melodia antica vera** (3.0, punto 2). Per Grecia e Roma antiche, al posto della "mito". Primi usi: 022 Erone (`reel-v2-breve3.mp4`), 025 Seneca e 027 Giovenale (`reel-v2-breve2.mp4`).
  - melodia: Epitaffio di Seicilo (I-II secolo d.C., stele da Tralle, oggi al Museo Nazionale di Danimarca), trascrizione moderna standard in 6/8, nota per nota; fonte: trascrizione di pubblico dominio di Chinasaur (2005) su Wikimedia Commons, confrontata con hymnsinger ed Euterpes su GitHub (identiche salvo un abbellimento nell'ultima battuta);
  - una battuta di Seicilo = una battuta del Reel (2,4 s, semiminima puntata = 50); le prime nb−2 battute scorrono le battute 1–6 della melodia, le ultime due sono sempre 7–8 (chiusa su Mi), così il Reel riparte dal La iniziale senza stacco. Breve = 1 2 3 4 7 8; 7 battute = 1–5 7 8; media = intera;
  - aulos (ancia doppia, armoniche ricche) sulla melodia, la seconda canna tiene il bordone su La; durante il contesto la melodia passa alla lira, piano;
  - lira in 6/8 su La e Mi, niente accordi moderni; tamburo a cornice in 6/8 su zoom, frase e domanda; colpo grave a ogni cambio di scena;
  - didascalia: "🎵 Music: Seikilos epitaph (1st c. AD), played by Dusty Folios" al posto di "🎵 Music: Dusty Folios".
  - Per rifare solo la musica di un Reel già pronto: calcolare la scaletta con `reel_v2.plan(cfg)`, generare il wav con `reel_engine.music(...)` e rimontarlo sul video esistente con `ffmpeg -c:v copy` (immagini identiche, nessun nuovo rendering).
- **Sumer** (`music_sumer.py`, `"music": "sumer"`, **approvata il 12/12/2026** per il Reel di Gerald of Wales, 028 `reel-v2-breve4.mp4`; poi applicata secondo la regola di rotazione). Seconda melodia antica vera: "Sumer is icumen in", rota inglese della metà del XIII secolo (British Library, MS Harley 978, f. 11v, copiato nel 1261–1264).
  - melodia e pes dalla trascrizione Musica Viva (ABC di alijc su GitHub), confrontata con St. Cecilia Press e "dtrad" (concordi, piccole varianti nell'ultima frase); trasposta da Do a Re;
  - due battute di Sumer per battuta del Reel (semiminima puntata = 100); 24 battute = 6 frasi = 12 battute del Reel; le prime nb−2 battute scorrono le frasi 1–5, le ultime due sono sempre la frase 6 (chiusa sulla tonica). Breve = frasi 1, 2, 6;
  - flauto dolce sulla melodia (più piano nel contesto); liuto sul pes I e viella sul pes II (il basso originale a due voci); tamburello in 6/8 su zoom, frase e domanda; campana + colpo grave ai cambi di scena; volume −1 dB per stare alla pari della "Europa";
  - didascalia: "🎵 Music: Sumer is icumen in (13th c.), played by Dusty Folios".
- **Rotazione delle musiche (regola approvata il 12/12/2026):** (1) ogni area ha un gruppo di musiche adatte: Grecia e Roma antiche → Seicilo, mito; Europa dal Medioevo al 1700, nordici compresi → Sumer, Europa; mondo persiano e arabo → Persia (mito come riserva); India → mito finché non c'è la traccia indiana; Giappone e Cina → le loro tracce; (2) mai la stessa musica in due Reel di seguito, nell'ordine di uscita; (3) dentro il gruppo si sceglie la musica usata meno di recente; (4) una scelta esplicita dell'utente vale sempre e la rotazione si adatta intorno; (5) la riga 🎵 della didascalia segue la musica: "Music: Dusty Folios" per le tracce nostre, "Music: <titolo> (<epoca>), played by Dusty Folios" per le melodie antiche. Prima di scegliere, guardare la musica dei Reel già in coda (campo `"music"` delle schede, o il `post.md`).
  Applicazione del 12/12: 020 Pinelo Europa, 021 Levett Sumer, 022 Erone Seicilo, 023 Plinio mito, 024 Íslendingabók Sumer, 025 Seneca Seicilo, 026 Tusser Europa, 027 Giovenale mito, 028 Gerald Sumer, 029 Hafez Persia.
- Scartate dall'utente: lo-fi senza melodia, lo-fi con melodia, "epico nordico" (tamburi di guerra). Il fruscio da vinile del lo-fi era sgradevole ("graffiato").


### 3.2 Da fare (piano dell'11/12/2026, tracce da far approvare all'utente)
- **Giappone nel generatore** (Cina fatta il 21/12/2026): esiste solo come traccia fissa da 19,2 s (vecchia scaletta). Va portata nel generatore come `music_persia.py` (modulo a parte + voce nel selettore di `music()`).
- **Nuove tracce generate, per area** (Persia ed Europa fatte):
  1. **India**: corda pizzicata tipo sitar, bordone di tanpura, bansuri, tabla. Oggi l'Hitopadesha usa la "mito".
- **Varianti d'atmosfera** (su qualsiasi area): "cupa" (lenta, bordone grave, quasi senza percussioni: peste, morte, maledizioni) e "curiosa" (pizzicati brevi: rimedi bizzarri, credenze strane).
- **Melodie antiche in pubblico dominio** (3.0, punto 2): fatte Seicilo (Grecia e Roma) e Sumer (Europa medievale). Prossime candidate: una danza del Cinquecento per i post rinascimentali, Cantigas de Santa Maria, Ildegarda di Bingen.
- Non andare oltre: molti guardano i Reel senza audio, il testo deve reggersi da solo; meglio un suono riconoscibile della pagina che troppe tracce diverse.

## 4. Pubblicazione del Reel
1. Copiare il video in `posts/<cartella del post>/reel-v2-breve.mp4` (Reel v2; rifacimenti con un nome nuovo, es. `reel-v2-breve2.mp4`), commit e push, e controllare che il link raw risponda 200.
2. Buffer: `create_post` con `metadata.instagram.type = "reel"`, `shouldShareToFeed: true`, asset video con `thumbnailOffset` **1000 ms** per i Reel v2 (1200–1500 per i vecchi; fotogramma con il gancio) e un titolo breve, `customScheduled` a un **orario casuale tra le 20:30 e le 21:00** Roma dello **stesso giorno del carosello (orario casuale tra le 15:00 e le 16:00)**, **`saveToDraft: true`** (primi 30 giorni). Claude non può trasformare la bozza in programmato: lo fa l'utente.
3. Didascalia del Reel: come quella del carosello (EN poi IT), con **l'invito mirato dello stesso Reel** (campo `cta`) al posto di "Send this to someone who needs it." e "🎵 Music: Dusty Folios" nel blocco fonti (per una melodia antica: "🎵 Music: <titolo> (<epoca>), played by Dusty Folios", vedi 3.0).
4. Nel `post.md`: didascalia del Reel, ID Buffer e **testo del primo commento**, che l'utente pubblica a mano subito dopo l'uscita (il piano gratuito non permette il commento automatico):
   > 📜 Full translation, context and sources: see the <tema> carousel on @dusty.folios
   > —
   > 📜 Traduzione completa, contesto e fonti nel carosello su <tema> in @dusty.folios
5. Per sostituire il video di un post esistente: `edit_post` con il nuovo asset video (link con nome nuovo).

## 5. Lezioni imparate (01–05/12/2026)
- **05/12, Reel v2:** il colpo di scena non deve attribuire al caso singolo una causa solo probabile (Ippocrate/Semmelweis); non deve esagerare la fonte ("quoted them in full" → "laid out their case", Agricola); se è una frase del libro tagliata, il taglio va segnato con […] (Levett).
- **Controllare sempre che la riga evidenziata sia il passo tradotto.** Hávamál 76 e 77 iniziano con le stesse parole: la prima copertina evidenziava la 76.
- **Scritture da destra a sinistra**: la posizione delle parole letta a vista sull'immagine non è affidabile (rischio di vederla specchiata). Ricavare le righe dai segni sicuri, come le rubriche rosse e i separatori, e dal verso di lettura; poi controllare un fotogramma a piena risoluzione. Esempio Saadi: separatori rossi a x 1317–1349 e 763–794 → "نماند قرار" a destra (fine del distico precedente), poi i due mezzi versi della frase finale.
- **Coordinate a occhio sbagliate anche in sinistra→destra** (04/12, Cicerone: 75 px): usare il profilo d'inchiostro (2.4).
- **Greco nelle slide di Canva**: il vecchio font del modello non aveva π e μ. Dal 02/12 la pagina 2 del modello usa EB Garamond e il greco esce giusto da Canva. Solo per i design copiati prima di quella data: ricomporre il testo della slide 2 con EB Garamond (riquadro crema sopra il testo di Canva, stessa posizione e dimensione) → `slide-02-v2.jpg`.
- La verifica indipendente del 02/12 ha trovato 7 errori su 108 controlli; quella del 04/12 1 errore su 4 Reel (frase che non traduceva tutto il gruppo); quella del 04/12 pomeriggio sui post 017–026: 2 bloccanti (022 testo di una pagina non mostrata; 023 dato d'attualità esagerato) e un riquadro che tagliava l'ultima parola tradotta (022). Il controllo finale si fa sempre con un verificatore separato, che ritaglia i rettangoli della scheda e legge le parole.
- L'utente vuole **tempo per leggere**: meglio 30 s leggibili che 20 s di corsa. Testi brevi e di lunghezza costante tengono i Reel tra 25 e 32 s.
- I generatori di immagini e video (ChatGPT/Sora) ridisegnano le pagine antiche e inventano il testo: si usano solo come riferimento di stile, mai come materiale pubblicato.
- Buffer conserva i link: ogni rifacimento va caricato con un nome nuovo.
- **Slide 2 e Reel solo con testo visibile nella pagina mostrata** (022: una frase della pagina dopo era stata trascritta e tradotta male).
- **Il riquadro dell'evidenziatore arriva fino all'ultima parola tradotta**: controllare l'ultima parola sul fotogramma intero (022: tagliava "vaso."; corretto allargando il riquadro e la `line_cams`).
- **Scansioni capovolte**: girarle prima di misurare (018, rotazione 180°; `meas.py` e `lab.py` accettano la rotazione).
- **Rendering in background persi a fine turno** (04/12: 023–026 rifatti in primo piano).
- **Il verificatore conta le parole a modo suo**: per i limiti vale `words()` del generatore (il "·" non è una parola).
- Prima del rendering finale guardare i fotogrammi del gancio: il lampo d'oro deve cadere dentro l'inquadratura `wide` (Cicerone: rifatto due volte per mostrare "Nullum").

## 6. Esempi già fatti (per orientarsi)
| Post | Scheda | Scrittura | Note |
|---|---|---|---|
| 004 Hávamál | `reel_havamal2.py` (vecchio script a tempi fissi) | norreno, sinistra→destra | 21,6 s, unico Reel "corto" del test |
| 006 Saadi | `cfg_saadi.json` | persiano, destra→sinistra | v4: 3 frasi, gruppi ricavati dai separatori rossi |
| 007 Draghi | `cfg_dragons.json` | inglese antico, sinistra→destra | 3 gruppi di righe, scansione allungata in basso |
| 009 Hitopadesha | `cfg_hitopadesha.json` | sanscrito (devanagari), sinistra→destra | 2 frasi (una per mezzo verso), 26,4 s; esclude il numero ॥४०॥ |
| 010 Esiodo | `cfg_hesiod.json` | greco, sinistra→destra | v2: 3 gruppi, uno spezzato a metà riga; 28,8 s (Reel non pubblicato: cancellato il 04/12) |
| 013 Ippocrate | `cfg_hippocrates.json` | greco, sinistra→destra | v2: "[…]" nella frase 2; scansione dedicata `reel-scan.jpg` |
| 014 Cicerone | `cfg_cicero.json` | latino, gotico 1465 | `line_cams` con `travel` 0,9; v2 dopo la verifica (frase 2); `wide` spostato su "Nullum" |
| 015 Gerard | `cfg_gerard.json` | inglese 1597, testo piccolo | `h` 850, `radius` 14, `line_cams` 1,0; `reel-scan.jpg` allungata da `source-page.jpg` con le stesse coordinate |
| 016 Leone Africano | `cfg_leo.json` | italiano 1554 | `reel-scan.jpg` = ritaglio (170, 250, 2340, 1022) di `source-page.jpg`, fermo prima delle righe offensive, fondo sfumato; `line_cams` 1,2 |
| 017 Ramazzini | `cfg_017.json` | latino 1700 | prima riga con il profilo d'inchiostro per autocorrelazione (il metodo a picchi raddoppiava le righe) |
| 018 Ibn Khaldun | `cfg_018.json` | arabo 1858, destra→sinistra | pagina capovolta nella scansione (ruotata di 180°), `rtl` |
| 019 Agricola | `cfg_019.json` | latino 1556 | 3 frasi su righe lontane, `line_cams` |
| 020 León Pinelo | `cfg_020.json` | frontespizio spagnolo 1636 | righe alte del titolo: evidenziatore molto largo |
| 021 Levett | `cfg_021.json` | inglese 1634 | `q_size` 84 |
| 022 Erone | `cfg_022.json` | italiano 1647, corsivo | titolo del teorema + inizio del testo |
| 023 Plinio | `cfg_023.json` | latino corsivo 1542 | |
| 024 Íslendingabók | `cfg_024.json` | norreno, stampa 1891 | scansione molto bianca (molto contrasto) |
| 025 Seneca | `cfg_025.json` | latino 1515 | scansione a bassa risoluzione (1094×1600): `h` 760 |
| 026 Tusser | `cfg_026.json` | inglese 1580 (ed. 1878) | `q_size` 84 |

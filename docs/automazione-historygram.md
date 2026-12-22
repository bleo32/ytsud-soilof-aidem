# Historygram – impostazione della pubblicazione automatica

Aggiornato il **21/12/2026** (nuovo punto della situazione qui sotto: consigli di Muse, l'agente IA di Instagram, applicati ai Reel 21–25/12; dal 26/12 tre caroselli a settimana e tre serie). Prima: 10/12/2026 (**orari casuali**: carosello 15:00–16:00, Reel 20:30–21:00; vedi "Frequenza, orari e anticipo"). Il resto è al 05/12/2026 (punto della situazione chiesto dall'utente, sezione qui sotto; Reel v2 breve adottato). Consolidato il 04/12: calendario (un post alle 16:00 + il suo Reel alle 21:00), bozze 017–026 per il 09–18/12, flusso con agente dell'attualità e verificatore, riepilogo dei problemi risolti (sezione in fondo). Documenti collegati: `claude/guida-di-stile-historygram.md` (regole editoriali, copertina e Reel), `claude/reel-e-copertine-historygram.md` (manuale tecnico di copertine, Reel e musiche), `claude/fonti-historygram.md` (fonti e licenze).

## Punto della situazione (21/12/2026)

**Dove siamo**
- Pagina @dusty.folios attiva dal 30/11/2026. Insights 21/11–20/12 (letti da Muse, l'agente IA integrato in Instagram): 2.555 visualizzazioni, 6 follower, il 95 % delle views da non follower e dai Reel. Il Reel di Saadi (751) resta il più visto; mediana degli ultimi 10 Reel circa 106.
- **Coda Buffer controllata il 21/12 sera, tutto corretto:**

| Giorno | Carosello | Storia | Reel |
|---|---|---|---|
| 21/12 | 029 Hafez, uscito | – | Hafez `reel-v2-semplice3.mp4`, **uscito alle 20:35** |
| 22/12 | 030 Arthashastra, **bozza, non approvare** | 17:37 programmata | 20:47 programmato (`reel-v2-serie.mp4`) |
| 23/12 | 031 Machiavelli 15:56 programmato | 18:14 programmata | 20:30 programmato (`reel-v2-serie.mp4`) |
| 24/12 | 032 Olaus Magnus, **bozza, non approvare** | 17:46 programmata | 20:56 programmato (`reel-v2-serie.mp4`) |
| 25/12 | 033 Robert May 15:42 programmato | 17:13 programmata | 20:31 programmato (`reel-v2-serie.mp4`) |

- I caroselli 030 e 032 restano in bozza per anticipare la regola dei 3 caroselli a settimana. Il 22 e il 24/12 l'utente **non pubblica il primo commento** che rimanda al carosello.
- **Lotto 26–31/12 (034–039) prodotto il 21/12 sera, 14 bozze datate in Buffer, da approvare dall'utente:**

| Giorno | Post | Serie | Carosello | Storia | Reel |
|---|---|---|---|---|---|
| 26/12 | 034 Saadi, senza scarpe | Ancient wisdom | – | 18:01 | 20:33 (persia) |
| 27/12 | 035 Legge salica, insulti | Then & now | – | 17:13 | 20:47 (sumer) |
| 28/12 | 036 Marco Aurelio 5.1 | Ancient wisdom | 15:19 | 18:27 | 20:31 (seikilos) |
| 29/12 | 037 Erodoto, gatti | Strange but true | – | 18:11 | 20:53 (mito) |
| 30/12 | 038 Laozi 64 | Ancient wisdom | 15:17 | 17:09 | 20:39 (cina) |
| 31/12 | 039 Gerard, cavolo | Strange but true | – | 17:39 | 20:51 (europa) |

- Buffer è pieno (10 programmati su 10 al 21/12 sera): approvare un giorno alla volta, dopo il Reel della sera: 22→26, 23→27, 24→28, 25→29, 26→30, 27→31. Primi commenti nelle Idee di Buffer ("Commento – …").
- **Lotto 02–05/01/2027 (041–044) prodotto il 22/12 sera, 9 bozze datate in Buffer (4 Reel, 4 storie, 1 carosello), da leggere e approvare dall'utente** (testi non ancora letti da lui):

| Giorno | Post | Serie | Carosello | Storia | Reel |
|---|---|---|---|---|---|
| 01/01 | 030 Arthashastra (spostato dal 22/12, sostituito da Rumi 040) | Then & now | – | – | 20:41 (già in bozza) |
| 02/01 | 041 Natale di venerdì, Book of Knowledge 1668 | Strange but true | – | 17:41 | 20:43 (sumer) |
| 03/01 | 042 Su Shi, stessa luna | Ancient wisdom | – | 18:09 | 20:37 (cina) |
| 04/01 | 043 Gerard, borragine | Strange but true | 15:27 | 17:53 | 20:49 (europa) |
| 05/01 | 044 Khayyam, «Vieni, amico» | Ancient wisdom | – | 17:21 | 20:35 (persia) |

- Id Buffer: `tools/lotto/buffer_ids6.json`; testi e fonti: `tools/lotto/posts_data6.py`. Approvazione dopo il Reel della sera: 28→01/01, 29→02, 30→03, 31→04, 01/01→05.
- **La scorta finisce il 05/01.** Dal 06/01 non c'è niente di pronto.

**Cosa abbiamo deciso il 21/12** (dettagli: `analisi/valutazione-piano-agente-instagram.md` e `analisi/piano-adozione-dal-26-dicembre.md`)
- Reel con **inglese più semplice** ma non banale, **apertura che dice l'emozione o il messaggio** (una persona o un'emozione, non l'usanza o il contesto), meno parole per schermata, niente "[…]" iniziali, firma "Modern English: Dusty Folios". Niente voce per ora. Guida di stile 2.7, sez. 12.
- **Tre serie:** "Ancient wisdom", "Then & now", "Strange but true", in oro nell'etichetta del Reel (campo `series` della scheda) e nella riga 📜 della didascalia.
- **Domanda in didascalia** (EN/IT), parole chiave e posizione.
- **Caroselli 3 a settimana** dal 26/12 (proposta lun/mer/ven), Reel ogni giorno. Bio invariata (versione A).
- Post fissati ed evidenze (a mano, copertine in `profilo/evidenze/`), risposte ai commenti, lista di pagine affini per collaborazioni (attende l'elenco dell'utente).
- Non adottati o rimandati: formato lungo, chiusura fissa, test della lingua. Trial reel non disponibili (servono almeno 200 follower).

**Cosa c'è da fare**
1. **Utente:** guardare e approvare le bozze 26–31/12 e 01–05/01 in Buffer. Poi, con Claude, il lotto dal 06/01 (stesso metodo: prima i testi, poi la produzione dopo il via).
2. **Dopo il 25/12, utente:** chiedere a Muse i dati dei Reel 21–25/12 (quota oltre i 3 s, tempo medio, views, follow, salvataggi). Claude li confronta con la mediana 01–20/12: oltre 3 s 31,5 %, visione 4 s, circa 106 views.
3. Lettura del test Follow/Send (Reel 20–24/12) verso il 03/01.

## Punto della situazione (05/12/2026, superato)

**Dove siamo**
- Pagina @dusty.folios attiva dal 30/11/2026: **16 post pubblicati** in 6 giorni (12 caroselli 001–012 e 4 Reel: Hávamál, Saadi, Lindisfarne, Hitopadesha; dal 05/12 un carosello alle 16:00 e il suo Reel alle 21:00).
- **Scorta pronta fino al 24/12 sera** (20 caroselli + 20 Reel; 027 e 028 dagli spunti dell'utente del 05/12, 029 Hafez del 07/12, 030–032 del 14/12). Dal 25/12 non c'è niente.
- Buffer (letto il 05/12): **10 programmati su 10** (carosello + Reel dal 05 al 09/12) e **18 bozze** (dal 10 al 18/12). Il limite è pieno: le bozze si possono approvare solo man mano che i post escono (ogni giorno si liberano 2 posti). I post in errore li ha cancellati l'utente il 05/12.

**Cosa abbiamo imparato dai dati** (statistiche di Instagram lette da Buffer, aggiornate al 04/12 alle 20:55; affidabilità 4: dato ufficiale ma campione piccolo)
- **La copertura arriva dai Reel:** 109–623 persone per Reel contro 1–9 per carosello.
- **Il falso errore "potential spam" di Buffer** colpisce tutti i caroselli dal 02/12, ma i post escono e non perdono visibilità: si ignora, senza mai premere "Riprova". Gli hashtag non c'entrano.
- **I Reel vecchi tenevano solo il 17–23 %** (5–6 s guardati su 22–31 s): la gente usciva durante lo zoom muto dopo il gancio. Da qui il **Reel v2 breve** (14,4 s, gancio, una frase, colpo di scena, invito mirato), in uscita dal 05/12. Primo confronto il 06/12 mattina (statistiche del Reel di Cicerone).

**Cosa c'è da fare**
1. **Ogni giorno, utente:** approvare 2 bozze dopo le uscite (carosello + Reel del primo giorno ancora in bozza) e pubblicare a mano il primo commento sotto il Reel: testo pronto da copiare nell'**Idea** di Buffer "Commento – <Reel> <data>" (fonte: il `post.md`).
2. **Ogni mattina, Claude (su richiesta):** leggere le statistiche dei Reel v2 e calcolare la tenuta; dopo 6–8 Reel decidere se la durata resta 14,4 s.
3. **Prima delle uscite:** ricontrollo dei fatti d'attualità di 018 (dazi, 09/12), 019 (certificazione NOAA, il 10/12 su richiesta dell'utente) e 020 (EUDR, 11/12).
4. **Entro il 17/12 circa:** preparare i post dal 22/12 in poi (nuovo lotto con Reel v2 dall'inizio).
5. Decisioni aperte (sezione in fondo): Buffer Essentials, attività pianificate, musica giapponese e cinese nel generatore.

## Account
- Instagram: **@dusty.folios** (creato come @historygram2026, rinominato il 29/11/2026). Account professionale **Creator**.
- Nome visualizzato: "Dusty Folios · Ancient Books".
- Bio:
  📜 Wisdom from books written before 1700
  🌿 Herbals, myths, farming & daily life
  🔎 Then vs now · sources cited
  🤖 Curated with AI · fact-checked
- Immagine di profilo: il **logo semplificato** disegnato da Claude (vedi "Identità grafica"). La prima immagine (illustrazione ChatGPT) l'utente la conserva.
- **Monetizzazione (02/12/2026):** "Al momento non hai accesso alla monetizzazione"; 2 segnalazioni "Presenza consolidata" (Normative sulla monetizzazione per i partner): servono anzianità dell'account e follower sufficienti, soglie non pubblicate. Bloccati i **contenuti brandizzati** (etichetta partnership a pagamento). Standard della community: 0 violazioni. **Non c'entra con la pubblicazione** né con gli errori di Buffer; si sblocca col tempo e i follower.
- **Buffer**: piano **gratuito**, organizzazione "My organization" (ID 6b0c8dc9f219aa7300bc0da1), canale Instagram "dusty.folios" (ID **6b0c90fb8541f09ecbea1e58**, fuso Europe/Rome). Limite: **10 post programmati alla volta** (le bozze e i post in errore non contano). I post si programmano sempre con data e ora esatte (customScheduled).
- **GitHub**: account **bleo32**, repository pubblico **bleo32/ytsud-soilof-aidem** ("dusty folios media" al contrario), ramo main. In una sessione nuova va aggiunto con `add_repo` (accesso "push") e clonato prima di poter scrivere. Il MEGA dell'utente resta solo come backup personale.

## Archivio e registro
- Link diretti per Buffer: `https://raw.githubusercontent.com/bleo32/ytsud-soilof-aidem/main/<percorso>`. Mai link di esportazione di Canva (scadono).
- Cartella per post: `posts/AAAA-MM-GG-HHMM-NNN/` (data e ora di uscita **previste alla creazione** + numero) con:
  - `slide-01-cover.jpg` = **copertina con la scansione** (slide 1 pubblicata, dal 01/12/2026); `slide-01.jpg` = vecchia slide 1 di Canva, non più pubblicata;
  - `slide-02.jpg … slide-06.jpg` (da Canva); le slide rifatte si salvano come `slide-0N-v2.jpg` e le copertine rifatte come `slide-01-cover2.jpg` (nome nuovo, vedi sotto);
  - `slide2-scan.jpg` (ritaglio usato nella slide 2, caricato in Canva dal link raw);
  - `source-scan.jpg` (ritaglio della scansione), a volte `source-page.jpg` (pagina intera) e `reel-scan.jpg` (ritaglio per il Reel);
  - `reel.mp4` (Reel); le versioni successive hanno un nome nuovo (`reel-v2.mp4`, `reel-v3.mp4`);
  - `post.md` = **registro del post**: fonti, licenze, didascalie (carosello e Reel), testo del **primo commento** da pubblicare a mano, ID Canva e Buffer, modifiche, sezione "Pubblicazione" (come e quando è uscito davvero).
- **Regola dei nomi nuovi:** Buffer conserva il link, non una copia. Ogni file modificato si carica con un nome nuovo (es. `slide-01-cover2.jpg`, `reel-v3.mp4`) oppure con `?v=2` nel link (usato per le slide 6), e poi si aggiorna il post in Buffer.
- Non si rinominano le cartelle dopo la creazione in Buffer. Se serve: copiare, verificare i link, aggiornare Buffer, solo dopo cancellare la vecchia cartella (fatto per il 001).
- **Post pubblicati in anticipo, a mano o spostati** (011, 012, Reel di Saadi, 007, 008, e dal 04/12 013–016 con il nuovo calendario): la cartella tiene la data prevista alla creazione; la data reale è nel `post.md` e nel registro qui sotto.
- `LICENZE.md` nella radice: una riga per post, eccezioni accettate, fonti scartate.
- `tools/` nel repository: `copertina.py`, `copertine_005_014.py` e `copertine_2026-12-02.py` (copertine), `tools/reel/` (generatore dei Reel, schede JSON, musiche). Vedi `claude/reel-e-copertine-historygram.md`.
- `tools/lotto/` (dal 04/12): script per preparare un lotto di post in una volta (testi in `posts_data.py`, generazione di cartelle, copertine, schede Reel, `post.md`, download da Canva, fogli di fotogrammi). Istruzioni in `tools/lotto/LEGGIMI.md`.
- `docs/` nel repository: copie di sola lettura dei documenti del progetto (il master è il documento del progetto).

## Fonti delle scansioni – note pratiche
- Raggiungibili dallo spazio di lavoro di Claude: archive.org, iiif.wellcomecollection.org, e-rara.ch, loc.gov (API `?fo=json`, a volte "service unavailable": riprovare; immagini IIIF su tile.loc.gov), upload.wikimedia.org, raw.githubusercontent.com. NON raggiungibili: Gallica (403), nbn-resolving, Walters (403), handrit.is; l'API di Wikimedia Commons risponde spesso 429.
- **Internet Archive**: la ricerca restituisce la licenza (`licenseurl`). Solo Public Domain Mark / CC0, e NON da biblioteche statali italiane (molti "bub_gb_" sono della BNC di Roma: esclusi). Immagini: `https://archive.org/download/<id>/page/n<N>_w1600.jpg`. Per trovare un passo: "search inside" (`fulltext/inside.php`) sulle stampe in caratteri romani; OCR `_djvu.txt` per le edizioni interlineari; gotico e manoscritti → stimare la posizione e scorrere le miniature.
- Fonti con licenza chiara usate finora: Boston Public Library, Bibliothèque Sainte-Geneviève, Universidad de Sevilla (ARes…), Wellcome Collection (b…) su IA (PDM); BULAC (PDM); Library of Congress / WDL ("no known restrictions"); e-rara (PDM, diritti nel campo `dc:rights` dell'OAI; IIIF `https://www.e-rara.ch/i3f/v20/<id>/full/full/0/default.jpg`); Cleveland Museum of Art (CC0).
- **Eccezione accettata dall'utente (30/11/2026)**: scansioni senza licenza esplicita di opere in pubblico dominio (004 Codex Regius 1891, 007 Gibson 1692, 009 Müller 1864, 012 Erpenius 1656). Si scrive "Public domain" con la data dell'opera e si segnala in `post.md` e `LICENZE.md`.
- Canva rende cinese, persiano e devanagari (persiano centrato e non corsivo). **Greco: il font del modello (fontRef YAFdJhX-538) non ha π e μ** e li sostituisce con un carattere di riserva più piccolo; l'API di Canva non permette di cambiare font. **Risolto il 02/12/2026:** l'utente ha messo a mano **EB Garamond** (fontRef YAFdJtfMD6Y) sui testi della pagina 2 del modello DAHcVP0qyRo; prova di anteprima con greco politonico (Πληϊάδων… μῆνες, πῦρ, ψυχή) corretta. Le copie fatte dal modello da ora hanno il greco giusto in Canva; i post già fatti tengono il font vecchio (010 e 013 sono già stati ricomposti fuori da Canva → `slide-02-v2.jpg`). Cinese, giapponese, persiano e devanagari: EB Garamond non li ha, Canva usa un carattere di riserva; controllare l'esportazione al prossimo post con queste scritture.
- Wellcome: il manifest b13150637 (Catone 1543) contiene per errore le immagini di un libro di Erasmo.

## Identità grafica (approvata il 29/11/2026)
- **Logo**: icona a linea bordeaux (#7A1F1A) di quattro libri su un ripiano in un cerchio, tre puntini oro (#B8862B). Media Canva (trasparente): MAHcVBy1Xhk. Versione su fondo crema #F5EDE0 (PNG 1080×1080 e SVG) per il profilo; versione trasparente solo su fondi chiari.
- **Slide interne leggere**: fondo crema piatto, molto spazio, serif classico, etichette piccole bordeaux, una linea sottile oro.
- **Copertina (slide 1) e Reel**: scansione vera a tutta pagina, riga evidenziata in oro, gancio crema su sfumatura marrone scuro #1E0E0A (dal 01/12/2026; regole nella guida di stile, sezioni 11 e 12).

## Modello grafico Canva (slide 2–6)
- **Formato obbligatorio 4:5 (1080×1350)**: Buffer e l'API di Instagram non accettano il 3:4.
- **Versione 3, in uso**: design **DAHcVP0qyRo** (https://www.canva.com/d/1C48PQIYUuU207y). 6 pagine: gancio, testo originale, traduzione, contesto, "Then & now" / "Today we know", domanda. La pagina 1 resta nel modello ma **dal 01/12/2026 si pubblica la copertina con la scansione** generata da script.
- Sfondo crema #F7F0E6; etichetta a y=190 / x=128, linea oro, testo da y=340 / x=128; @dusty.folios e contatore a y≈1246. Logo solo nelle slide 1 e 6.
- Slide 2: riquadro scansione LBX7FSQLJ7Z1jXMt (840×538, ritaglio ~1,56:1); testo "manuscript scan" LBjmNbFsplJmylCv da cancellare; testo originale LBTSxVKZRZxqTyhz (42–58 px, top 748 se lungo); credito LBmQNQfJx6yw5lpw; "TRANSLATION →" in basso a destra ("MODERN ENGLISH →" se il testo è già inglese, es. 015).
- Slide 5: etichetta LBBPpTwWs1ykNF7W ("then & now", "today we know", "today"; allargarla a 400 px se più lunga di "today"), testo LBHwB4zg8HZ2sCFT.
- **ID uguali in tutte le copie del modello** (verificato su 10 copie il 03–04/12):
  | Pagina della copia | Slide | Elementi |
  |---|---|---|
  | 1 = PB1cYsLFPGcYtq0t | 2 (originale) | immagine LBX7FSQLJ7Z1jXMt; "manuscript scan" LBjmNbFsplJmylCv (cancellare); testo LBTSxVKZRZxqTyhz (38–46 px, top 745–760; arabo: non corsivo, allineato a destra); credito LBmQNQfJx6yw5lpw (24 px, larghezza 820, top 1110–1120); freccia LB5rvf44fynL2LzZ ("MODERN ENGLISH →": larghezza 330, allineata a destra, left 625, se no va a capo) |
  | 2 = PBvbYryt0Vk1nCMb | 3 (traduzione) | etichetta LBZ0mHdZ3xy57BNt ("Translation" / "Modern English"); testo LB6GRv8dFp8C1pW8 (50–58 px, larghezza 824) |
  | 3 = PB71VcHQMYf3YB1n | 4 (contesto) | testo LBqxSBJj6YjM9Hjp (50–52 px, larghezza 824) |
  | 4 = PB1cTYD7YsNbDmsn | 5 (oggi) | etichetta LBBPpTwWs1ykNF7W; testo LBHwB4zg8HZ2sCFT (54–58 px, larghezza 824) |
  | 5 = PBZNffHkJhJfMvc6 | 6 (domanda) | domanda LBGMvtLkkYqBHsGf (74–90 px; se lunga larghezza 840, left 120, top 400–440) |
- Procedura che funziona: `copy-design` del modello con pagine [2..6] → spostare la copia nella cartella FAHcXybC9rE → caricare `slide2-scan.jpg` dal link raw (`upload-asset-from-url`) → `read-design` con `open_transaction` e solo `page_metadata` → **una pagina per chiamata** di `edit-design` (con `update_title` nella pagina 1: "NNN Tema (GG/MM/AAAA)") → `commit` → `export-design` JPG qualità 92, larghezza 1080 (per rifare solo alcune slide: `pages`).
- Accorgimenti: domanda senza a capo forzati; date con spazio non separabile ("17\u00a0December") se vanno a capo male; dopo ogni modifica guardare l'anteprima restituita.
- **Download delle esportazioni**: i link firmati di Canva vanno copiati **esattamente** (un carattere sbagliato dà un file XML "SignatureDoesNotMatch" al posto del JPG, successo il 04/12 con 020); controllare sempre che i file siano JPEG 1080×1350 (`dl.sh` lo conta).
- Uso: copy-design → **spostare subito la copia nella cartella "dusty.folios"** (ID FAHcXybC9rE) → testi e immagine → export JPG larghezza 1080. In Canva solo progetti finiti; il materiale grezzo sta su GitHub.
- Versioni precedenti: DAHcVCKbZ68 (3:4, non pubblicabile via Buffer), DAHcVOehBwo (scartata).

## Strumento di pubblicazione
- **Buffer gratuito.** Situazione letta da Buffer il 05/12: **10 programmati su 10** (caroselli e Reel dal 05 al 09/12) e **18 bozze** (caroselli e Reel dal 10 al 18/12). Ogni giorno escono un carosello e un Reel → si liberano 2 posti. **Le bozze vanno approvate a blocchi** di 2–3 giorni (un carosello + un Reel al giorno = 2 posti), altrimenti l'approvazione oltre il decimo fallisce. Da valutare **Essentials** (da 6 $ al mese per canale, 5 $ con pagamento annuale, prezzi letti il 12/12/2026 su buffer.com/pricing): post illimitati e primo commento automatico.
- Cosa Claude può e non può fare in Buffer (verificato):
  - creare post e bozze, cambiare immagini, video e testi di un post esistente: sì;
  - **cambiare data e ora di un post programmato senza cambiarne lo stato: sì** (`edit_post` con `customScheduled` e `dueAt`, fatto il 04/12 per 013–016);
  - **spostare un post programmato in bozza: sì** (`saveToDraft`, fatto il 02/12 per 007 e 008);
  - **cancellare un post: sì** (fatto il 04/12 per il Reel di Esiodo, su richiesta dell'utente). Il 05/12 l'utente ha cancellato da sé i post in stato "error" (005, 006, 009, 010) per liberare la vista della coda; in Buffer restano le loro copie importate da Instagram ("via network", stato "sent"); l'utente ha confermato che **su Instagram sono ancora visibili**;
  - **approvare una bozza (da bozza a programmato): no**, il sistema lo blocca. Le bozze le approva l'utente dall'app (coerente con la regola dei primi 30 giorni);
  - **primo commento automatico: no** sul piano gratuito ("First comment requires a paid plan", 01/12; riconfermato il 12/12/2026: nella tabella dei piani "First comment scheduling" è "No" per Free, "Yes" per Essentials e Team) → lo pubblica l'utente a mano;
  - **Idee per il primo commento (dal 12/12/2026, approvato dall'utente):** per ogni Reel in coda con un primo commento Claude crea un'Idea Buffer (`create_idea`) con titolo `Commento – <tema in italiano> <gg/mm>` (es. "Commento – Hafez 21/12"), testo = il primo commento del `post.md` copiato tale e quale (righe EN, "—", IT), `services: ["instagram"]` e `date` = data e ora del Reel in Buffer. L'utente la apre dall'app di Buffer, copia il testo e lo incolla come commento sotto il Reel appena uscito. Le Idee non contano nel limite dei 10 programmati (limite Idee del piano gratuito: 100). Fatto il 12/12 per i Reel 020–029 (12–21/12) e il 14/12 per 030–032 (22–24/12). Le Idee usate si possono cancellare a mano dall'utente (lo strumento di Claude non le cancella);
  - Reel: tipo `reel`, `shouldShareToFeed: true`, `thumbnailOffset` 1500 ms (1000 ms per i Reel v2); i file mp4 su GitHub raw funzionano (verificato il 01/12/2026 con Hávamál);
  - **bozze già datate**: `create_post` con `mode: customScheduled`, `dueAt` (es. `2026-12-22T15:23:41+01:00`, orario casuale secondo la regola in "Frequenza, orari e anticipo") e `saveToDraft: true`: la bozza conserva data e ora e l'utente la approva con un tocco (usato per i 20 post del lotto 017–026);
  - carosello: 6 immagini con testo alternativo (campo `alt` dei post), tipo `post`.
- **Falsi errori anti-spam (dal 02/12/2026):** 005 (12:00) e 006 (17:30) segnati da Buffer come "Instagram flagged this post as potential spam. Please edit the content and try again." (stato "error", sentAt vuoto, email di Buffer "One of your updates failed to post"), ma **entrambi pubblicati regolarmente su Instagram** all'ora prevista. Il 005 era stato ripubblicato a mano dall'utente credendolo fallito: copia manuale rimossa, resta quella di Buffer.
  - Regole: (1) dopo ogni uscita **controllare il profilo Instagram**, non l'email di Buffer; (2) **mai "Riprova" / "Pubblica ora"** su un post in errore (doppione); (3) i post in errore si possono cancellare da Buffer quando ingombrano la coda (fatto dall'utente il 05/12: i post restano su Instagram). Non serve per liberare posti: i post in errore non contano nel limite.
  - Indicazione ufficiale di Buffer per questo errore (quando il post non esce davvero): non riprovare il post fallito, crearne uno nuovo cambiando didascalia, hashtag, link o immagine.
  - **04/12: terzo caso, 009 (Hitopadesha, 12:00):** Buffer "error" con lo stesso messaggio, ma il carosello è **uscito su Instagram alle 12** (controllato sul profilo, con didascalia e testi alternativi di Buffer). Finora il falso errore ha colpito solo caroselli; i Reel da Buffer sono usciti senza errori.
  - **04/12: nuovi hashtag** (richiesta dell'utente) per ridurre la ripetitività dei post via API: regole nella guida di stile, sezione 3b. Aggiornati in Buffer tutti i 30 post in coda (10 programmati e 20 bozze, dal 010 delle 17:30 del 04/12 al Reel di Tusser del 18/12) senza cambiarne stato, data, immagini o testi alternativi; aggiornati anche i `post.md` e `tools/lotto/posts_data.py` (nuovo campo `reel_tags`). **Esito, stesso giorno:** il 010 (Esiodo, 17:30), primo post con gli hashtag nuovi, è uscito su Instagram (confermato dall'utente) ma Buffer lo segna ancora "error" con lo stesso messaggio → **gli hashtag non sono la causa**. Gli hashtag nuovi restano (utili per la ricerca).
  - **Schema dei casi (al 04/12):** tutti i caroselli pubblicati da Buffer dal 02/12 (005, 006, 009, 010) danno il falso errore; i caroselli 001–004 (30/11–01/12) no; i Reel da Buffer mai (Hávamál, Lindisfarne). Ipotesi rimaste: controllo anti-spam di Instagram sui caroselli via API per un account nuovo, o un problema di Buffer nel leggere la risposta. Da fare: segnalazione a Buffer con gli ID dei post e confronto della visibilità (test 005/006 contro 007/008).
- **Test di visibilità (03/12/2026):** il 02/12 alle 18:16 Columella aveva 4 visualizzazioni dopo 6 ore e Saadi 0 dopo 45 minuti (Reel di Hávamál: 131). Per capire se i post "segnalati" via Buffer hanno distribuzione ridotta, **007 e 008 sono stati pubblicati a mano** (14:24 e 17:00 del 03/12; Buffer li mostra come "sent" con ID nuovi, via network; le bozze originali restano e non vanno approvate). Confronto: visualizzazioni a 24 ore di 005 e 006 (via Buffer) contro 007 e 008 (a mano), lette dagli Insights di Instagram. Il Reel di Lindisfarne (03/12 21:00) è uscito da Buffer alle 21:07 **senza errore** (stato "sent").
  - **Esito (letto il 04/12 alle 21 circa, statistiche di Instagram via Buffer, `list_posts` con `includeMetrics`, aggiornate alle 20:55):**

    | Post | Tipo | Pubblicazione | Falso errore | Visualizzazioni | Copertura |
    |---|---|---|---|---|---|
    | 005 Columella | carosello | Buffer | sì | 8 | 2 |
    | 006 Saadi | carosello | Buffer | sì | 18 | 9 |
    | 007 Cronaca anglosassone | carosello | a mano | no | 2 | 1 |
    | 008 Hyakunin isshu | carosello | a mano | no | 1 | 1 |
    | 009 Hitopadesha | carosello | Buffer | sì | 2 | 1 (parziale) |
    | 010 Esiodo | carosello | Buffer | sì | 1 | 1 (parziale) |
    | Reel Saadi | Reel | a mano | no | 694 | 623 (tempo medio di visione 5,4 s) |
    | Reel Lindisfarne | Reel | Buffer | no | 124 | 109 (tempo medio di visione 5,8 s) |

  - **Conclusioni:** (1) il falso errore "potential spam" **non riduce la visibilità** (i caroselli via Buffer vanno come o meglio di quelli a mano) → si continua con Buffer e si ignora l'errore; (2) **la copertura arriva dai Reel** (centinaia di persone contro 1–9 dei caroselli); (3) nei Reel il **tempo medio di visione è 5–6 s su ~31 s**: la gente esce dopo il gancio, da migliorare. Affidabilità 4 (dato ufficiale, una sola fonte, campione piccolo, aggiornamento fino a 24 h di ritardo).
  - Le statistiche di tutti i post (anche quelli pubblicati a mano, che Buffer importa come "via network") si leggono da Buffer: non serve collegare Instagram.
  - Il Reel di Hitopadesha (04/12 21:00) è uscito da Buffer alle 21:04 senza errore.
- **Pubblicazione a mano dall'app** (quando serve): Claude prepara i file (slide JPG o video mp4) e la didascalia; per i Reel l'audio è già nel video (non aggiungere musica di Instagram), lasciare "condividi nel feed", scegliere la copertina, pubblicare subito il primo commento. Prima si **toglie il post da Buffer** (bozza o cancellazione) per evitare doppioni. Distanziare i post di qualche ora. Per chi guarda il risultato è identico; differenze: testo alternativo da mettere a mano, **statistiche solo negli Insights di Instagram** (non in Buffer).
- Alternative valutate: Metricool, Make (scartato), Meta Business Suite e API diretta (sconsigliate). Fase 2 possibile: tool su Samsung S10 Lite con l'API ufficiale (mai automazione dell'app Instagram).

## Post: registro sintetico (dettagli nei `post.md`)
| N. | Uscita | Tema · cultura | Buffer ID | Stato al 05/12 |
|---|---|---|---|---|
| 001 | 30/11 12:07 | Catone, comprare un podere · Roma | 6b0c9b87ccd88670283146b1 | pubblicato |
| 002 | 30/11 13:23 | Confucio, "non lo so" · Cina | 6b0ca25829c771e720e04d81 | pubblicato (anticipato) |
| 011 | 30/11 13:25 | Erasmo, il naso · Rinascimento | 6b0d0d7129c771e7200f85f8 | pubblicato (anticipato) |
| 012 | 30/11 13:26 | Luqman, leone e tori · mondo arabo | 6b0d10d5f3fb620256a157f2 | pubblicato (anticipato) |
| 003 | 01/12 12:00 | Regimen Salernitanum, salvia · Salerno | 6b0ca25929c771e720e04e3a | pubblicato con copertina nuova |
| 004 | 01/12 17:30 | Hávamál 77 · norreno | 6b0ca2593e3c740122eee683 | pubblicato con copertina nuova (`-cover2`, strofa 77) |
| 005 | 02/12 12:00 | Columella, cane bianco e nero · Roma | 6b0ca25a7409e3e862b78998 | **pubblicato da Buffer**; in Buffer stato "error" (falso errore spam); copia manuale rimossa; post in errore cancellato da Buffer dall'utente il 05/12 |
| 006 | 02/12 17:30 | Saadi, Bani Adam · Persia | 6b0ca25a29c771e720e04e7d | **pubblicato da Buffer**; in Buffer stato "error" (falso errore spam); post in errore cancellato da Buffer dall'utente il 05/12 |
| 007 | 03/12 14:24 | Cronaca anglosassone 793 · Inghilterra | 6b0d0790f861a56d875be612 | **pubblicato a mano** (test); la vecchia bozza Buffer resta: non approvarla |
| 008 | 03/12 17:00 | Hyakunin isshu 1, Tenji · Giappone | 6b0d0790f3fb6202569e17c6 | **pubblicato a mano** (test); la vecchia bozza Buffer resta: non approvarla |
| 009 | 04/12 12:00 | Hitopadesha, lo sciocco · India | 6b0d0791fdca5b489436c68d | **pubblicato da Buffer**; in Buffer stato "error" (falso errore spam, 3° caso); post in errore cancellato da Buffer dall'utente il 05/12 |
| 010 | 04/12 17:30 | Esiodo, Pleiadi · Grecia | 6b0d07913e3c7401221bc8c5 | **pubblicato da Buffer**; in Buffer stato "error" (falso errore spam, 4° caso, con gli hashtag nuovi); copertina `-cover2`, slide 2 `-v2` (greco); post in errore cancellato da Buffer dall'utente il 05/12 |
| 014 | **05/12 16:00** | Cicerone, De officiis 2.77 · Roma | 6b0e82f2dc7b624937aee911 | programmato (spostato dal 05/12 12:00); da controllare l'uscita sul profilo |
| 013 | **06/12 16:00** | Ippocrate / Semmelweis · Grecia | 6b0e8086573fd523b5128cc9 | programmato (spostato dal 05/12 17:30) |
| 015 | **07/12 16:00** | Gerard, oche dalle conchiglie · Inghilterra | 6b0fd26b88d9be09f5d54548 | programmato (spostato dal 06/12 12:00) |
| 016 | **08/12 16:00** | Leone Africano, libri di Timbuctù · Mali | 6b0fd26c841a104dfb2d4eeb | programmato (spostato dal 06/12 17:30) |
| 017 | 09/12 16:00 | Ramazzini, stare seduti · Italia | 6b12715457351355013b0352 | programmato (approvato dall'utente il 05/12) |
| 018 | 10/12 15:19 | Ibn Khaldun, tasse e gettito · Nord Africa | 6b12717abfab66921bd408d2 | programmato (al 10/12) |
| 019 | 11/12 15:09 | Agricola, i critici delle miniere · Germania | 6b12717bbfab66921bd40913 | programmato (al 10/12) |
| 020 | 12/12 15:11 | León Pinelo, cioccolato e digiuno · Spagna/Americhe | 6b1271aacdf2d3a0413bf078 | programmato (al 10/12) |
| 021 | 13/12 15:50 | Levett, fuchi e avvocati · Inghilterra | 6b1271ab8bc82fb2c6169fb4 | programmato (al 10/12) |
| 022 | 14/12 15:48 | Erone, distributore a moneta · Alessandria | 6b1271accdf2d3a0413bf0c9 | programmato (al 10/12) |
| 023 | 15/12 15:05 | Plinio, scosse prima del Vesuvio · Roma | 6b1271eabfab66921bd42f25 | **bozza da approvare** |
| 024 | 16/12 15:32 | Íslendingabók, boschi perduti · Islanda | 6b1271eb57351355013b2d61 | **bozza da approvare** |
| 025 | 17/12 15:17 | Seneca, dicembre e Saturnali · Roma | 6b1271ecbfab66921bd42f6b | **bozza da approvare** |
| 026 | 18/12 15:37 | Tusser, Natale una volta l'anno · Inghilterra | 6b1271edbfab66921bd42f92 | **bozza da approvare** |
| 027 | 19/12 15:44 | Giovenale, vasi dalle finestre · Roma | 6b147f8bb4760ec00e18d6d6 | **bozza da approvare** (da spunto dell'utente, 05/12) |
| 028 | 20/12 15:14 | Gerald of Wales, coda di castoro nei digiuni · Galles | 6b147f8c8f3fff7d728d5ab9 | **bozza da approvare** (da spunto dell'utente, 05/12) |
| 029 | 21/12 15:52 | Hafez, ghazal 1 nella notte di Yalda · Persia | 6b170b71b26bdf8b62ec7f41 | pubblicato (test del pubblico iraniano, 07/12) |
| 030 | 22/12 15:13 | Arthashastra, il miele sulla lingua dei funzionari · India | 6b20169f8bd4105bbb37d965 | **bozza, da non approvare** (21/12: anticipo dei 3 caroselli a settimana; il Reel esce lo stesso) |
| 031 | 23/12 15:56 | Machiavelli, Arte della guerra: uomini e ferro, non denaro · Italia (tema guerra) | 6b2016c53cf0e436772f3258 | programmato (al 21/12) |
| 032 | 24/12 15:10 | Olaus Magnus, i lupi mannari della notte di Natale · Svezia/Baltico | 6b2016db3cf0e436772f34ca | **bozza, da non approvare** (21/12: anticipo dei 3 caroselli a settimana; il Reel esce lo stesso) |
| 033 | 25/12 15:42 | Robert May, il menu di Natale del 1660 · Inghilterra | 6b244b902b10a5b8cec23f63 | programmato (al 21/12; storia 6b244b91ff6fe2967a5b835a alle 17:13) |
| 036 | 28/12 15:19 | Marco Aurelio 5.1, alzarsi dal letto · Roma | 6b29a226de49ca2bc5fb3635 | bozza (21/12) |
| 038 | 30/12 15:17 | Laozi 64, mille miglia · Cina | 6b29a228715798936f7f2dd2 | bozza (21/12) |

### Reel (uno al giorno, alle 21:00 fino al 09/12 e a orario casuale tra le 20:30 e le 21:00 dal 10/12; dal 05/12 sempre sul post del giorno)
| Giorno | Reel | Durata | Buffer ID | Stato |
|---|---|---|---|---|
| 01/12 | Hávamál 77 (`reel-v2.mp4`) | 21,6 s | 6b0edd881724cfd3a9d66023 | pubblicato alle 21:02 |
| 02/12 | Saadi (`reel-v4.mp4`) | 31,2 s | (cancellato da Buffer) | **pubblicato a mano dall'utente alle 19:57** |
| 03/12 | Draghi su Lindisfarne (`reel-v4.mp4`) | 31,2 s | 6b0eecfedadbfb8ee9229b0d | pubblicato da Buffer alle 21:07, senza errore |
| 04/12 | **Hitopadesha** (`reel.mp4`) | 26,4 s | 6b1230e3a1170022f5b727e3 | pubblicato da Buffer alle 21:04, senza errore (sostituisce Esiodo, cancellato su richiesta dell'utente) |
| 05/12 | **Cicerone v2** (`reel-prova-v2.mp4`) | 14,4 s | 6b133d8f7dfe7571aa04aa9c | programmato (approvato dall'utente il 05/12); il Reel originale lungo non è più in Buffer |
| 06/12 | **Ippocrate v2** (`reel-prova-v2.mp4`) | 19,2 s | 6b133d8feaa13026b61610e8 | programmato (approvato dall'utente il 05/12); il Reel originale lungo non è più in Buffer |
| 07/12 | **Gerard v2** (`reel-v2-breve.mp4`) | 14,4 s | 6b1235dc2171fcbd6b0839a1 | programmato (approvato dall'utente il 05/12) |
| 08/12 | **Leone Africano v2** (`reel-v2-breve.mp4`) | 14,4 s | 6b1235ddbc85def9b1a499b4 | programmato (approvato dall'utente il 05/12) |

Reel 09–21/12 (il 09/12 alle 21:00, poi all'orario indicato; **formato v2 breve dal 05/12**: `reel-v2-breve.mp4`, 14,4 s; Levett 16,8 s):
| Giorno | Reel | Buffer ID | Stato |
|---|---|---|---|
| 09/12 | Ramazzini (`reel-v2-breve.mp4`) | 6b12715cd3e9383dde5b7a7d | programmato (approvato dall'utente il 05/12) |
| 10/12 20:55 | Ibn Khaldun (`reel-v2-breve.mp4`) | 6b12717bd3e9383dde5b844c | programmato (al 10/12) |
| 11/12 20:48 | Agricola (`reel-v2-breve.mp4`) | 6b12717ccdf2d3a0413be5d8 | programmato (al 10/12) |
| 12/12 20:39 | León Pinelo (`reel-v2-breve.mp4`) | 6b1271ab57351355013b162f | programmato (al 10/12) |
| 13/12 20:31 | Levett (`reel-v2-breve.mp4`) | 6b1271acd6295805229aff61 | programmato (al 10/12) |
| 14/12 20:40 | Erone (`reel-v2-breve.mp4`) | 6b1271adbfab66921bd41678 | programmato (al 10/12) |
| 15/12 20:47 | Plinio (`reel-v2-breve.mp4`) | 6b1271eb8bc82fb2c616bc85 | **bozza da approvare** |
| 16/12 20:49 | Íslendingabók (`reel-v2-breve.mp4`) | 6b1271ecd3e9383dde5bb019 | **bozza da approvare** |
| 17/12 20:54 | Seneca (`reel-v2-breve.mp4`) | 6b1271edd3e9383dde5bb048 | **bozza da approvare** |
| 18/12 20:36 | Tusser (`reel-v2-breve.mp4`) | 6b1271eecdf2d3a0413c12e9 | **bozza da approvare** |
| 19/12 20:53 | Giovenale (`reel-v2-breve.mp4`, 16,8 s: colpo di scena dal libro) | 6b147f8c1835e1e9e9e949eb | **bozza da approvare** |
| 20/12 20:50 | Gerald of Wales (`reel-v2-breve.mp4`, 14,4 s) | 6b147f8d1835e1e9e9e94a2c | **bozza da approvare** |
| 21/12 20:35 | Hafez (`reel-v2-semplice3.mp4`, 16,8 s, testi semplici, serie Ancient wisdom, apertura "Nobody on the shore understands the storm.") | 6b170b71bfc51c0582ee9d04 | pubblicato alle 20:35 |
| 22/12 20:47 | Arthashastra (`reel-v2-serie.mp4`, 16,8 s, musica mito, testi semplici, serie Then & now) | 6b2016a89a0d4f4cee29fc3c | programmato (al 21/12) |
| 23/12 20:30 | Machiavelli (`reel-v2-serie.mp4`, 16,8 s, musica europa, testi semplici, serie Ancient wisdom) | 6b2016c60a7a3b3299f4a787 | programmato (al 21/12) |
| 24/12 20:56 | Olaus Magnus (`reel-v2-serie.mp4`, 14,4 s, musica sumer, testi semplici, serie Strange but true) | 6b2016db3cf0e436772f34cb | programmato (al 21/12) |
| 25/12 20:31 | Robert May (`reel-v2-serie.mp4`, 14,4 s, musica europa, frase intera subito, invito Send, testi semplici, serie Then & now) | 6b244b91b4fc6995a7cbe026 | programmato (al 21/12) |
| 26/12 20:33 | Saadi (`reel-v2.mp4`, musica persia, post 034) | 6b29a1e9bbee64b456509d89 | bozza (21/12; storia 6b29a1e8bbee64b456509d88) |
| 27/12 20:47 | Legge salica (`reel-v2.mp4`, musica sumer, post 035) | 6b29a226365ff2272542ac8b | bozza (21/12; storia 6b29a226de49ca2bc5fb3633) |
| 28/12 20:31 | Marco Aurelio (`reel-v2.mp4`, musica seikilos, post 036) | 6b29a227715798936f7f2dd1 | bozza (21/12; storia 6b29a227715798936f7f2dce) |
| 29/12 20:53 | Erodoto (`reel-v2.mp4`, musica mito, post 037) | 6b29a228ea0c81de375a8913 | bozza (21/12; storia 6b29a227365ff2272542ac8f) |
| 30/12 20:39 | Laozi (`reel-v2.mp4`, musica cina, post 038) | 6b29a23edf84f6ddc5e6d865 | bozza (21/12; storia 6b29a228df84f6ddc5e6c6cc) |
| 31/12 20:51 | Gerard (`reel-v2.mp4`, musica europa, post 039) | 6b29a23f715798936f7f3cbc | bozza (21/12; storia 6b29a229365ff2272542ac92) |

- **05/12: Reel v2 adottato** (approvato dall'utente dopo le due prove): tutti i Reel in coda dal 07/12 al 18/12 convertiti alla versione breve (gancio, una frase evidenziata, colpo di scena, domanda + invito mirato). In Buffer cambiati solo video (`reel-v2-breve.mp4`, nome nuovo) e riga dell'invito della didascalia; stato (bozza), data, ora e hashtag invariati. I Reel lunghi originali di Cicerone e Ippocrate erano già stati cancellati dall'utente insieme ai post in errore. Dettagli: `claude/strategia-reel-historygram.md`, sezione 10.
- 04/12 sera: **Reel v2 di prova** (richiesta dell'utente, copie, non sostituzioni): Cicerone 6b133d8f7dfe7571aa04aa9c (05/12 21:00) e Ippocrate 6b133d8feaa13026b61610e8 (06/12 21:00), in **bozza** con l'etichetta "prova Reel v2". I Reel attuali degli stessi giorni restano programmati: **non approvare la prova senza aver prima spostato in bozza il Reel attuale**, altrimenti escono entrambi. Dettagli in `claude/strategia-reel-historygram.md`, sezione 9.
- 04/12: Reel di Esiodo (6b0fd26af9cba2d54a8a11f5) cancellato da Buffer su richiesta dell'utente; il video `reel-v2.mp4` resta nella cartella 010 (riutilizzabile).
- 01/12 sera: il Reel di Saadi v2 (6b0edff492546ad156a1723b) è uscito per errore alle 22:44; l'utente lo ha cancellato da Instagram e ha duplicato il post. Le due bozze duplicate senza data (6b0f483e9e0adb4dceb98bea, 6b0f46c1b6fe6d9f77ccf47a) erano da cancellare (le cancella l'utente; da verificare se fatto).
- **17/12/2026, spunti dal parere esterno di ChatGPT (approvati dall'utente: ganci corti, storie, invito Follow):** nuove copertine `slide-01-cover2.jpg` (ganci di max 7 parole, 104 px) per 028–032 nelle bozze Buffer; Reel con invito "Follow @dusty.folios for more forgotten pages." per 028 (`reel-v2-breve5.mp4`), 030 e 032 (`reel-v2-breve3.mp4`), stesso audio; storie del 20–24/12 in bozza (6b23a47155f1532d2309f6a7, 6b23a47c965f1ed12f216e20, 6b23a47d55f1532d2309f761, 6b23a47d965f1ed12f216e21, 6b23a47d965f1ed12f216e22).
- **Scorta (al 21/12):** Reel pronti e programmati fino al **25/12 sera**; caroselli 031 e 033 programmati, 030 e 032 in bozza da non approvare. 26–31/12: 6 Reel, 6 storie e 2 caroselli in bozza da approvare. 01–05/01: 5 Reel, 4 storie e 1 carosello in bozza (22/12). Dal 06/01 non c'è niente.
- **21/12/2026, Reel 029–033 rifatti con le regole decise dopo il parere di Muse** (testi semplici, apertura con emozione o messaggio, serie nell'etichetta, domanda in didascalia, firma "Modern English: Dusty Folios"): schede `cfg_v2_0XXs.json` (Hafez `cfg_v2_029s2.json`), video caricati in Buffer al posto dei precedenti senza cambiare data e ora; copie in `bozze/reel-semplice/`.
- **Da ricontrollare il giorno prima dell'uscita:** 018 (proposta di dazi USA), 019 (certificazione NOAA attesa a metà dicembre: se arriva, aggiornare slide 5 e didascalia), 020 (nessun nuovo rinvio dell'EUDR).
- Rotazione rispettata: nessuna cultura consecutiva nei caroselli (per questo il 05/12 esce Cicerone e il 06/12 Ippocrate, dopo Esiodo del 04/12).

### Lancio della pagina con 4 post (30/11/2026)
- L'utente ha pubblicato in anticipo 002, 011 e 012 oltre al 001, per non avere un profilo con un solo post. Erasmo e Luqman non vanno riproposti. I "primi 30 giorni" partono dal 30/11/2026.
- Regola: l'anticipo di un post è una scelta dell'utente; Claude non anticipa di sua iniziativa, ma aggiorna `post.md`, questo documento e la scorta.

## Flusso (consolidato il 04/12/2026)
1. **Scelta dei temi** (Claude): rotazione di culture e temi (guida, sezione 9); per il lotto 09–18/12 almeno metà con un legame forte con l'attualità.
2. **Agente dell'attualità** (prima di preparare il materiale): per ogni tema cerca un collegamento con fatti recenti e lo verifica con fonti e affidabilità 1–5. Si tengono solo i fatti a 4–5; quelli a 3 si riformulano in modo prudente o si tolgono.
3. **Fonte e licenza**: scansione su Internet Archive o simili con licenza libera (vedi `claude/fonti-historygram.md`); si registra item, pagina (n…) e licenza.
4. **Redattore** (Claude): testi del post in `posts_data.py` (slide 2–6, didascalie EN/IT, alt text, Reel, hashtag `tags` e `reel_tags` controllati con `check_hashtags.py`), coordinate col profilo d'inchiostro, copertina, schede Reel; slide 2–6 in Canva; Reel col generatore (in primo piano, 2 alla volta); controllo dei fogli di fotogrammi; `post.md`; push su GitHub e controllo che i link raw rispondano 200.
5. **Verificatore indipendente** (agente separato, vede solo il materiale finito): checklist sotto. Esito BLOCKING / FIX / NOTE con proposte e fonti.
6. **Correzioni**: tutti i BLOCKING e i FIX accettati, con **file nuovi** (`-v2`, `-cover2`, `reel-v2`); registrate nel `post.md` (sezione "Correzioni").
7. **Buffer**: carosello (orario casuale 15:00–16:00) e Reel (orario casuale 20:30–21:00) come **bozze già datate** (fino al 29/12), con i link raw di GitHub.
7b. **Buffer, Idee dei commenti** (Claude, insieme alle bozze): un'Idea "Commento – <Reel> <data>" per ogni Reel, col testo del primo commento pronto da copiare (dettagli nella sezione Buffer, "Idee per il primo commento").
7c. **Buffer, Storie** (dal 20/12/2026): per ogni post una storia `story-01.jpg` (`tools/storia.py`) in bozza datata, orario casuale 17:00–18:30, tipo `story`, senza testo (guida di stile, sezione 13). Le storie programmate contano nel limite dei 10 del piano gratuito.
8. **Utente**: approva le bozze dall'app a blocchi (limite di 10 programmati); pubblica a mano il **primo commento** sotto ogni Reel copiandolo dall'Idea di Buffer.
9. **Il giorno prima dell'uscita**: ricontrollo dei fatti d'attualità che possono cambiare (registro sotto). Per Agricola (019, 11/12) l'utente chiederà a Claude di verificare se è uscita la certificazione NOAA.
10. Instagram: pubblicazione all'orario previsto. Controllo sul profilo (non sull'email di Buffer).

### Fatti d'attualità da ricontrollare prima dell'uscita
| Post | Uscita | Fatto | Cosa controllare |
|---|---|---|---|
| 018 Ibn Khaldun | 10/12 | proposta USTR di nuovi dazi verso 14 partner (15% UE) | è ancora una proposta? (commenti fino al 5/1/2027) |
| 019 Agricola | 11/12 | NOAA esamina la prima richiesta di estrazione dai fondali | **su richiesta dell'utente**: certificazione uscita? se sì, nuova slide 5 e didascalia |
| 020 cioccolato | 12/12 | EUDR dal 30/12/2026 per le grandi aziende | nessun nuovo rinvio? |
| 029 Hafez | 21/12 | Yalda la sera di lunedì 21/12/2026 (30 Azar 1405) | data confermata (verifica del 07/12); nessun controllo ulteriore necessario |

## Frequenza, orari e anticipo
- **Dal 26/12/2026 (decisione dell'utente del 21/12): 3 caroselli a settimana** (proposta lunedì, mercoledì, venerdì) **e un Reel ogni giorno**, stessi intervalli di orario casuale. Nei giorni senza carosello il Reel non ha il primo commento che rimanda al carosello. Anticipato il 22 e il 24/12 (caroselli 030 e 032 lasciati in bozza).
- **Dal 10/12/2026 (decisione dell'utente): 1 carosello al giorno a un orario casuale tra le 15:00 e le 16:00 + il Reel dello stesso post a un orario casuale tra le 20:30 e le 21:00** (Roma), perché l'attività sembri più umana.
  - Per ogni post si estrae un orario nuovo, con minuti e secondi casuali (per esempio con `random.SystemRandom()` di Python), diverso ogni giorno; mai orari tondi. Vale anche per i lotti futuri.
  - Buffer pubblica con qualche minuto di ritardo (4–11 finora): un Reel può uscire poco dopo le 21:00.
  - I nomi delle cartelle `posts/AAAA-MM-GG-HHMM-NNN/` non cambiano: quelle già create restano con `1600`, quelle nuove usano l'orario estratto.
- Dal 05/12 al 09/12: carosello alle 16:00 e Reel alle 21:00. Fino al 04/12: 2 caroselli (12:00 e 17:30) + 1 Reel alle 21:00. Obiettivo di 3–4 caroselli al giorno rimandato.
- Scorta: **4–5 giorni di post pronti**; ogni giorno si prepara il post (con Reel) del giorno che chiude la finestra.

## Agenti di verifica
Quattro ruoli, in contesti separati; i verificatori vedono solo il materiale (non il ragionamento del redattore).
1. **Redattore** (Claude): stralcio, carosello, Reel, fonti.
2. **Agente dell'attualità** (dal 04/12): prima di preparare il materiale, trova e verifica il collegamento con l'attualità (fonti con link, data, affidabilità 1–5).
3. **Verificatore dei fatti**: ogni affermazione cercata nella fonte digitalizzata con link (verificata / non verificata / errata); controlla che la slide 2 corrisponda alla scansione e che **la riga evidenziata in copertina e nel Reel sia il passo tradotto** (ritagliando i rettangoli della scheda JSON e leggendo le parole).
4. **Revisore delle regole**: checklist (ok / dubbio / violazione).
Dal 04/12 i ruoli 3 e 4 sono svolti da **un unico agente indipendente** per lotto, con istruzioni scritte (le 8 voci sotto) e risposta in formato BLOCKING / FIX / NOTE con proposte di testo e fonti.

### Checklist del revisore
1. **Trascrizione**: la slide 2 coincide con la stampa (ingrandire la scansione) e **tutto il testo è nella pagina mostrata**.
2. **Traduzione** (slide 3, Reel, didascalie): fedele, nessuna aggiunta, ogni taglio segnato con […].
3. **Fatti** di contesto, didascalie ed etichette (date, luoghi, nomi), con fonti e affidabilità 1–5.
4. **Attualità** (slide 5): verificata oggi, dell'anno giusto, senza esagerazioni, previsioni scritte come previsioni.
5. **Reel**: evidenziatore = parole tradotte nella frase (fino all'ultima); limiti di parole (gancio ≤ 10, frasi ≤ 10, contesto ≤ 11 in tutto il blocco, domanda ≤ 11, conteggio come `words()`); testo leggibile, non tagliato.
6. **Contenuti visibili**: niente termini offensivi leggibili nelle righe vicine (copertina, slide 2, Reel); nudità sempre dubbio.
7. **Licenza**: libera e verificata; niente biblioteche statali italiane né copie ProQuest EEB; eccezioni segnate nel `post.md`.
8. **Italiano** delle didascalie corretto e con lo stesso significato dell'inglese.
Più le voci di sempre: slide di contesto e "Oggi" presenti; "Ieri e oggi" senza affermazioni di fatto nascoste; salute come storia, mai consigli; formato JPG 4:5 e Reel 9:16; link raw di GitHub; stile secondo la guida.

## Regola di validazione
- **Dal 30/11 al 29/12/2026: tutti i post e i Reel si creano in bozza** in Buffer, anche con verdetto positivo, e **li programma solo l'utente** (approvandoli dall'app). Claude può modificare un post già programmato (immagini, video, testo, data e ora) senza cambiarne lo stato, e spostarlo in bozza quando l'utente decide di pubblicarlo a mano. Gli scartati restano scartati.
- Dopo: in coda se tutto è verificato e ok; bozza se c'è un "non verificata" o un "dubbio"; scartato (cartella `scartati/`, con il motivo) se c'è un "errata" o una "violazione". Nel dubbio, sempre bozza.

## Meccanismo di apprendimento
Nessun apprendimento automatico: ogni esecuzione legge solo i documenti del progetto. Guida di stile letta a ogni esecuzione; `post.md` come registro; revisione settimanale (attività pianificata) che propone modifiche; le modifiche entrano solo con l'approvazione dell'utente.

## Da verificare
- Cosa succede approvando una bozza quando i programmati sono già 10 (atteso: errore).
- Se l'attività pianificata riesce a fare da sola tutto il flusso (Canva, copertina, Reel, GitHub, Buffer).
- Verificati: i processi lasciati in background nello spazio di lavoro **si fermano a fine turno** (04/12: 4 Reel da rifare); le bozze create con `customScheduled` + `saveToDraft` conservano data e ora (04/12); le bozze non contano nel limite (30/11); carosello 4:5 e Reel via Buffer su account Creator (30/11 e 01/12); primo commento solo a pagamento (01/12); Claude non può approvare le bozze (01/12); l'errore "potential spam" di Buffer non significa che il post non sia uscito (02/12, 005 e 006); i post in errore non contano tra i programmati (02/12); Claude può spostare un programmato in bozza (02/12); un Reel da Buffer (Lindisfarne, 03/12) è uscito senza falso errore; il falso errore non riduce la visibilità dei caroselli (test 005/006 contro 007/008, 04/12); Claude può cambiare data e ora di un programmato senza toccarne lo stato (04/12); **cancellare da Buffer un post in stato "error" non lo toglie da Instagram** (05/12: 005, 006, 009 e 010 cancellati da Buffer, ancora visibili sul profilo, controllato dall'utente).

## Decisioni prese
- 29/11: guida di stile v1, firma "Traduzione: Dusty Folios", profilo Creator, stile leggero, orari 12:00 e 17:30, scorta 4–5 giorni, Buffer gratuito, GitHub come archivio, modello Canva 4:5 v3.
- 30/11: scansioni senza licenza esplicita di opere in pubblico dominio accettate; lancio con 4 post; approvati 003–010; guida v1.2 (domande "viscerali").
- 01/12:
  - **copertina con la scansione** al posto della slide 1 di Canva (guida, sezione 11);
  - **un Reel al giorno alle 21:00** sul post più forte, in aggiunta ai caroselli (guida, sezione 12);
  - Reel in stile "fotogramma 1" scelto dall'utente tra 3 riferimenti fatti con ChatGPT (usati solo come riferimento, mai pubblicati);
  - **musiche approvate**: "mito" (base), Giappone, Cina;
  - **durata dei Reel calcolata dal testo**, a battute intere, obiettivo 25–32 s; apertura dinamica;
  - nel Reel resta "Send this to someone who needs it."; il rimando al carosello va nel **primo commento, pubblicato a mano dall'utente**;
  - guida di stile v1.3 e v1.4.
- 02/12 (dopo la verifica indipendente, decisioni dell'utente):
  - correzioni applicate: Reel di Saadi (evidenziatore e testi), copertina di Timbuctù senza righe offensive, Reel di Esiodo (evidenziatore e testi), greco delle slide 2 di 010 e 013;
  - 007: "first major Viking raid" al posto di "first recorded";
  - 008: nell'etichetta la data della poesia (VII secolo), non della stampa;
  - 010: gancio "Long before apps";
  - guida di stile v1.5 (pulizia delle regole contraddittorie);
  - proposte approvate: 013 didascalia del Reel riscritta, […] nella frase 2 del Reel (`reel-v2.mp4`), "about tenfold" nella slide 5; 015 slide 2 con "when it is perfectly formed", "a famous English herbal", "their nests were never seen in Britain", riga 🏛 con l'edizione; 008 gancio e didascalia senza superlativo (`-cover4`), "c. 1835–36" nel credito;
  - 016: etichetta "1526" (data del testo), gancio con "c. 1510" (anno della visita) → `-cover3`;
  - generatore dei Reel: `words()` non conta più la punteggiatura isolata (es. la virgola dopo "[…],"), che aggiungeva una battuta;
  - 005: falso errore spam in Buffer; l'utente ha tolto la copia manuale e tiene quella di Buffer;
  - Reel di Saadi: tolto da Buffer e pubblicato a mano dall'utente alle 19:57;
  - test di visibilità: 007 e 008 pubblicati a mano il 03/12 (Claude li ha spostati in bozza su Buffer).
- 03/12: l'utente ha approvato 015, 016 e i Reel del 4 e 5/12.
- 04/12 (richieste dell'utente):
  - il Reel di oggi è su **Hitopadesha** (009); il Reel di Esiodo delle 21:00 è stato **cancellato** da Buffer;
  - **da sabato 05/12: un post al giorno alle 16:00 e il suo Reel alle 21:00**. Calendario rifatto: 05/12 Cicerone, 06/12 Ippocrate, 07/12 Gerard, 08/12 Leone Africano (ordine scelto da Claude per la rotazione: niente due post greci di seguito);
  - creati i Reel mancanti (009, 014, 015, 016), tutti in bozza; verifica indipendente: 1 errore nel Reel di Cicerone (frase 2 senza "in principibus et"), corretto in `reel-v2.mp4` prima della bozza;
  - generatore: inquadrature per riga facoltative (`line_cams`, `travel`) per i gruppi che vanno a capo su righe lontane.

- 04/12 (pomeriggio), richiesta dell'utente "prepara 10 bozze di post e il relativo reel" (09–18/12, almeno metà con un legame forte con l'attualità, verifica dell'attualità con un agente prima di creare il materiale, Reel con contrasto e sfarfallio corretti):
  - 10 post 017–026 con Reel, tutti in **bozza** su Buffer (20 bozze); 7 su 10 hanno un legame forte con l'attualità (018 dazi, 019 fondali, 020 EUDR, 021 FAO impollinatori, 022 robot, 023 Campi Flegrei, 025 Cyber Monday);
  - **nuovo look dei Reel** (ombra sui testi, sfumatura da y 800, niente sfarfallio del gancio) predefinito nel generatore (`legacy_look` per i vecchi);
  - verifica indipendente: 2 errori bloccanti corretti prima delle bozze (022: frase di p. 30 non visibile e tradotta male → solo intestazione; 023: "il più forte in Campania" → "ai Campi Flegrei"), più correzioni minori (vedi i `post.md`, sezione "Correzioni del 04/12/2026");
  - **lezione:** controllare che il testo della slide 2 sia tutto **nella pagina mostrata** (022) e che un dato d'attualità sia dell'anno giusto (026: il "più della metà" era un sondaggio 2025).
  - decisioni dell'utente dopo il riepilogo: **slide 2 di Seneca (025) va bene così**; **prima dell'uscita di Agricola (019, 11/12) l'utente chiederà a Claude di verificare se è uscita la certificazione NOAA** sull'estrazione dai fondali (se sì, aggiornare slide 5 e didascalia con nomi di file nuovi);
  - limite del contesto nel Reel (≤ 11 parole): vale per **tutto il blocco** (riga con autore e data + frase), contato come `words()` del generatore, che non conta "·". Tutti i Reel 017–026 sono entro il limite (8–11). Il conteggio a 12–13 della verifica contava i "·" come parole. Il limite serve a far stare il contesto in 2 battute (11 / 3 parole al secondo + 0,8 s = 4,5 s ≤ 4,8 s).

- 05/12 (sera), decisioni dell'utente dopo il punto della situazione: (1) i post in errore li ha cancellati da Buffer perché ingombravano la vista della coda (nota: i post in errore non contano nel limite dei 10 programmati, verificato il 02/12); (2) la slide 6 dell'Íslendingabók (024) resta con "will see grown?", diversa dalla domanda del Reel ("will see fully grown?").
- 05/12 (notte), richiesta dell'utente "Si fai tutto" sugli spunti raccolti nelle Ideas di Buffer: verificati 9 spunti (`claude/spunti-reel-historygram.md`); preparati **027 Giovenale (19/12)** e **028 Gerald of Wales (20/12)** con Reel v2, in bozza su Buffer (4 bozze). Strumenti nuovi: `tools/lotto/posts_data2.py`, `gen_v2.py` (cartelle, copertine, schede v2 con controllo larghezze), `gen_md2.py` (post.md e didascalie con invito mirato). Verifica indipendente: nessun bloccante; corretti didascalia 027 (azione del Digesto 9.3: "anyone hit"), slide 3 027 ("careless"), slide 5 027 ("Almost two thousand years"), didascalia 028 ("around 1191"); righe aggiunte a `LICENZE.md`. Le Ideas di Buffer sono lo spazio dove l'utente raccoglie spunti; il connettore Buffer non può cancellare le idee (le cancella l'utente).
- 07/12, richiesta dell'utente "aggiungere un altro reel + carosello scritti in persiano" (per vedere se i like iraniani del Reel di Saadi si ripetono). Risposte dell'utente: testi **come sempre** (originale persiano, resto in inglese, didascalia EN/IT), **autore scelto da Claude**, uscita il **21/12**. Scelto Hafez, ghazal 1 (distici 1 e 5), manoscritto BULAC MS.PERS.25 (PDM), perché il 21/12/2026 è la sera di Yalda (fal-e Hafez). Post **029**, bozze Buffer 6b170b71b26bdf8b62ec7f41 (16:00) e 6b170b71bfc51c0582ee9d04 (21:00). Novità tecnica: **evidenziatore chiaro** opzionale per pagine dorate (`hl_color`/`hl_alpha` nella scheda del Reel, `hl_color` nella copertina; oro predefinito invariato). Verifica indipendente: nessun bloccante; corretti "Northern Hemisphere" (slide 5 → `slide-05-v2.jpg`, didascalia) e "copia non datata" (didascalia del Reel).
- 05/12 (richiesta dell'utente "Approvati i V2 […] aggiornandoli alla versione breve e cancella la versione lunga"): **Reel v2 breve adottato** per tutti i Reel dal 07/12 (14,4 s; Levett 16,8 s); guida di stile v1.8, sezione 12; dettagli in `claude/strategia-reel-historygram.md`, sezione 10. Le prove di Cicerone (breve) e Ippocrate (media) del 05 e 06/12 sono programmate; i loro Reel lunghi originali sono stati cancellati dall'utente.
- 10/12, richiesta dell'utente: **orari casuali** al posto di 16:00 e 21:00 (regola in "Frequenza, orari e anticipo"). Applicati in Buffer a tutti i 24 post in coda dal 10 al 21/12 senza cambiarne lo stato (10 programmati, 14 bozze).
- 14/12, richiesta dell'utente "prepara altre 3 idee (3 caroselli e 3 reels) scegli tu i temi. uno vorrei parlasse della guerra": **030 Arthashastra (22/12), 031 Machiavelli, Arte della guerra (23/12, tema guerra), 032 Olaus Magnus, lupi mannari di Natale (24/12)**. Strumenti: `tools/lotto/posts_data3.py`, `gen_v3.py` (cartelle con orario reale, campo `music`), `gen_md3.py`, `buffer_ids3.json`. Verifica indipendente: nessun bloccante; corretti etichetta 030 ("C. 1ST–3RD C. AD"), didascalia del Reel 030, evidenziatore 031 senza "ma", tipografo 031 ("figli di Aldo", `slide-02-v2.jpg`), gancio del Reel 032, "beer or mead", tolto "lonely houses". Reel finali `reel-v2-breve2.mp4`. L'utente ha approvato tutto e il `bub_gb_` di Gand con PDM (regola precisata in fonti-historygram.md). 6 bozze datate e 3 Idee "Commento – …" create il 14/12 (Buffer aveva dato errori 500/503 per ~20 minuti). Nuovo host consentito: export-download.canva.com (download degli export Canva).

- 17/12, spunti di ChatGPT come parere esterno: ganci di copertina corti, una storia al giorno, invito Follow/Send a giorni alterni (guida di stile 2.5; memoria `crescita-pagina`). 19/12: "frase intera subito" su tutti i Reel dal 20/12.
- 21/12, analisi della pagina fatta da **Muse** (agente IA integrato in Instagram) e valutata da Claude (`analisi/valutazione-piano-agente-instagram.md`, dati per Reel in `analisi/reel-insights-2026-12-01_20.csv`). Decisioni dell'utente: inglese più semplice ma non banale, apertura con una persona o un'emozione (deve dire il messaggio, non l'usanza), meno parole per schermata, niente voce; tre serie "Ancient wisdom", "Then & now", "Strange but true"; domanda, posizione e parole chiave in didascalia; 3 caroselli a settimana; bio invariata; post fissati, evidenze, risposte ai commenti, lista collaborazioni. No o rimandati: formato lungo, chiusura fissa, test della lingua. Regole anticipate ai Reel 21–25/12 per avere un riscontro presto (campo `series` aggiunto a `reel_v2.py`). Guida di stile 2.6 e 2.7.

## Decisioni aperte
- **Lotto 02–05/01/2027** in bozza dal 22/12, attende lettura e approvazione dell'utente (anteprime in `lotto-02-05-gennaio/`).
- **Lotto 26–31/12** in bozza, attende l'approvazione dell'utente (materiale in `lotto-26-31-dicembre/`).
- **Confronto dei Reel 21–25/12** con la mediana 01–20/12 (dati da chiedere a Muse dopo il 25/12).
- Lista di pagine affini per collaborazioni: attende l'elenco dell'utente; nessun messaggio senza il suo ok.
- Test di visibilità **chiuso il 04/12**: si continua con Buffer (vedi "Strumento di pubblicazione"). Tempo di visione dei Reel (5–6 s su ~31 s): in prova il Reel v2 breve dal 05/12.
- Proposte della verifica del 04/12: (1) contrasto e (2) sfarfallio del gancio **risolti** dal 04/12 con il nuovo look (Reel 017–026; i Reel già fatti restano come sono); (3) invito "Send this to…" ora mirato per ogni Reel (Reel v2, 05/12); ancora da decidere: (4) "Rome" nell'etichetta di Cicerone indica la civiltà, non il luogo di scrittura.
- Punti minori della verifica del 02/12 non ancora corretti: tagli segnati con "…" invece di […] (005, 007, 015, 016); etichetta di 007 senza luogo; credito della slide 2 di 014 senza licenza; gancio di 009 che dà già la risposta; affermazione su Obama nel 006 con una sola fonte.
- Passaggio a Buffer **Essentials** (darebbe post illimitati e primo commento automatico).
- Creazione delle attività pianificate (giornaliera e revisione settimanale).
- Durata dei Reel: dal 05/12 si confronta la tenuta dei Reel v2 (14,4 s) con quella dei Reel vecchi (17–23 %), leggendo le statistiche da Buffer il giorno dopo ogni uscita.
- Musica per l'India: per ora "mito" (il generatore usa sempre la "mito"); una variante indiana non è mai stata chiesta.
- **Catena di Reel** con "Link a reel" (a mano dall'app): da valutare quando ci saranno almeno una decina di Reel.
- **Test del pubblico iraniano (richiesta dell'utente, 07/12):** nel Reel di Saadi (il più visto) molti like da nomi che sembrano iraniani; 029 Hafez (21/12, sera di Yalda) serve a vedere se si ripete. Dopo l'uscita: confrontare copertura, like e invii di 029 con Saadi (dati da Buffer) e chiedere all'utente di guardare i nomi dei like su Instagram (Buffer non li mostra).

## Problemi risolti (riepilogo, 29/11–04/12/2026)
| Problema | Soluzione | Dove è scritto |
|---|---|---|
| Buffer e Instagram non accettano il 3:4 | modello Canva 4:5 (DAHcVP0qyRo) | Modello grafico Canva |
| Falsi errori "potential spam" in Buffer (005, 006, 009, 010) ma post usciti | controllare il profilo, mai "Riprova"; gli hashtag variati NON li hanno tolti (010); causa ancora aperta | Strumento di pubblicazione; guida, sezione 3b |
| Limite di 10 programmati | bozze datate, approvazione a blocchi | Strumento di pubblicazione |
| Primo commento automatico solo a pagamento | l'utente lo pubblica a mano, testo nel `post.md` | guida, sezione 12 |
| Greco sbagliato in Canva (mancavano π, μ) | EB Garamond nel modello (02/12); 010 e 013 ricomposti | Fonti delle scansioni – note pratiche |
| Riga evidenziata sbagliata (Hávamál 76/77, Saadi, Esiodo) | verificatore che ritaglia i rettangoli e legge le parole | Agenti di verifica |
| Righe offensive vicine al passo (Timbuctù) | ritaglio prima delle righe; controllo delle righe vicine | guida, sezione 11 |
| Coordinate lette a occhio sbagliate fino a 75 px | profilo d'inchiostro (`meas.py`, `lab.py`) | manuale Reel, 2.4 |
| Righe raddoppiate nel profilo (Ramazzini) | passo delle righe per autocorrelazione | manuale Reel, 2.4 |
| Ricerca della scansione dentro la pagina troppo lenta | OpenCV `matchTemplate` a più scale | manuale Reel, 2.5 |
| Bordo netto pagina/marrone nel Reel (Gerard) | `reel-scan.jpg` allungata con le stesse coordinate | manuale Reel, 2.5 |
| Lampo d'oro fuori quadro (Cicerone) | inquadratura `wide` sulla prima riga del gruppo 1 | manuale Reel, 5 |
| Evidenziatore fuori quadro su righe lontane | `line_cams` e `travel` | manuale Reel, 2.2 |
| Contrasto basso delle traduzioni e sfarfallio del gancio nel loop | nuovo look (ombra, sfumatura da y 800, gancio fermo) | manuale Reel, 2.7 |
| Rendering fermati a fine turno | rendering in primo piano, 2 alla volta | manuale Reel, 2.8 |
| Testo della slide 2 da una pagina non mostrata, tradotto male (022) | solo testo visibile; verificatore controlla la pagina | guida, sezione 2 |
| Evidenziatore che tagliava l'ultima parola (022) | riquadro allungato, controllo su fotogramma intero | guida, sezione 12 |
| Dato d'attualità esagerato o dell'anno sbagliato (023, 026) | regole sui fatti d'attualità + agente dedicato | guida, sezione 7 |
| Download Canva rotto da un carattere sbagliato nel link | copiare i link esattamente e controllare i JPEG | Modello grafico Canva |
| Domande e frecce che vanno a capo male in Canva | niente a capo forzati, larghezze indicate | Modello grafico Canva |
| Pagina capovolta nella scansione (Ibn Khaldun) | rotazione di 180° prima del ritaglio | `post.md` del 018 |
| Licenze: Butler senza copia usabile, Seneca solo in EEB ad alta risoluzione | Levett 1634; Seneca di Sevilla a bassa risoluzione (slide 2 accettata dall'utente) | `claude/fonti-historygram.md` |

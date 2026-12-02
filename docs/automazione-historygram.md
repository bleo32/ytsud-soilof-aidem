# Historygram – impostazione della pubblicazione automatica

Aggiornato il 02/12/2026 (dopo la verifica indipendente e le correzioni). Documenti collegati: `claude/guida-di-stile-historygram.md` (regole editoriali, copertina e Reel), `claude/reel-e-copertine-historygram.md` (manuale tecnico di copertine, Reel e musiche), `claude/fonti-historygram.md` (fonti e licenze).

## Account
- Instagram: **@dusty.folios** (creato come @historygram2026, rinominato il 29/11/2026). Account professionale **Creator**.
- Nome visualizzato: "Dusty Folios · Ancient Books".
- Bio:
  📜 Wisdom from books written before 1700
  🌿 Herbals, myths, farming & daily life
  🔎 Then vs now · sources cited
  🤖 Curated with AI · fact-checked
- Immagine di profilo: il **logo semplificato** disegnato da Claude (vedi "Identità grafica"). La prima immagine (illustrazione ChatGPT) l'utente la conserva.
- **Buffer**: piano **gratuito**, organizzazione "My organization" (ID 6b0c8dc9f219aa7300bc0da1), canale Instagram "dusty.folios" (ID **6b0c90fb8541f09ecbea1e58**, fuso Europe/Rome). Limite: **10 post programmati alla volta** (le bozze non contano). I post si programmano sempre con data e ora esatte (customScheduled).
- **GitHub**: account **bleo32**, repository pubblico **bleo32/ytsud-soilof-aidem** ("dusty folios media" al contrario), ramo main. In una sessione nuova va aggiunto con `add_repo` (accesso "push") e clonato prima di poter scrivere. Il MEGA dell'utente resta solo come backup personale.

## Archivio e registro
- Link diretti per Buffer: `https://raw.githubusercontent.com/bleo32/ytsud-soilof-aidem/main/<percorso>`. Mai link di esportazione di Canva (scadono).
- Cartella per post: `posts/AAAA-MM-GG-HHMM-NNN/` (data e ora di uscita + numero) con:
  - `slide-01-cover.jpg` = **copertina con la scansione** (slide 1 pubblicata, dal 01/12/2026); `slide-01.jpg` = vecchia slide 1 di Canva, non più pubblicata;
  - `slide-02.jpg … slide-06.jpg` (da Canva);
  - `source-scan.jpg` (ritaglio della scansione), a volte `source-page.jpg` (pagina intera) e `reel-scan.jpg` (ritaglio per il Reel);
  - `reel.mp4` (Reel); le versioni successive hanno un nome nuovo (`reel-v2.mp4`, `reel-v3.mp4`);
  - `post.md` = **registro del post**: fonti, licenze, didascalie (carosello e Reel), testo del **primo commento** da pubblicare a mano, ID Canva e Buffer, modifiche.
- **Regola dei nomi nuovi:** Buffer conserva il link, non una copia. Ogni file modificato si carica con un nome nuovo (es. `slide-01-cover2.jpg`, `reel-v3.mp4`) oppure con `?v=2` nel link (usato per le slide 6), e poi si aggiorna il post in Buffer.
- Non si rinominano le cartelle dopo la creazione in Buffer. Se serve: copiare, verificare i link, aggiornare Buffer, solo dopo cancellare la vecchia cartella (fatto per il 001).
- **Post pubblicati in anticipo** (011, 012): la cartella tiene la data prevista; la data reale è nel `post.md`.
- `LICENZE.md` nella radice: una riga per post, eccezioni accettate, fonti scartate.
- `tools/` nel repository: `copertina.py`, `copertine_005_014.py` e `copertine_2026-12-02.py` (copertine), `tools/reel/` (generatore dei Reel, schede JSON, musiche). Vedi `claude/reel-e-copertine-historygram.md`.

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
- Slide 5: etichetta LBBPpTwWs1ykNF7W ("then & now", "today we know", "today"), testo LBHwB4zg8HZ2sCFT.
- Uso: copy-design → **spostare subito la copia nella cartella "dusty.folios"** (ID FAHcXybC9rE) → testi e immagine → export JPG larghezza 1080. In Canva solo progetti finiti; il materiale grezzo sta su GitHub.
- Versioni precedenti: DAHcVCKbZ68 (3:4, non pubblicabile via Buffer), DAHcVOehBwo (scartata).

## Strumento di pubblicazione
- **Buffer gratuito.** Il limite di 10 post programmati è stato **raggiunto il 02/12/2026** (2 caroselli + 1 Reel al giorno con 4–5 giorni di scorta = 12–15 post). Da valutare **Essentials** (circa 5–6 $ al mese per canale): post illimitati e primo commento automatico.
- Cosa Claude può e non può fare in Buffer (verificato):
  - creare post e bozze, cambiare immagini, video e testi di un post esistente: sì;
  - **approvare una bozza (da bozza a programmato): no**, il sistema lo blocca. Le bozze le approva l'utente dall'app (coerente con la regola dei primi 30 giorni);
  - **primo commento automatico: no** sul piano gratuito ("First comment requires a paid plan") → lo pubblica l'utente a mano, testo nel `post.md`;
  - Reel: tipo `reel`, `shouldShareToFeed: true`, `thumbnailOffset` 1200–1500 ms; i file mp4 su GitHub raw funzionano (verificato il 01/12/2026 con Hávamál).
- Alternative valutate: Metricool, Make (scartato), Meta Business Suite e API diretta (sconsigliate). Fase 2 possibile: tool su Samsung S10 Lite con l'API ufficiale (mai automazione dell'app Instagram).

## Post: registro sintetico (dettagli nei `post.md`)
| N. | Uscita | Tema · cultura | Buffer ID | Stato al 02/12 (dopo le correzioni) |
|---|---|---|---|---|
| 001 | 30/11 12:07 | Catone, comprare un podere · Roma | 6b0c9b87ccd88670283146b1 | pubblicato |
| 002 | 30/11 13:23 | Confucio, "non lo so" · Cina | 6b0ca25829c771e720e04d81 | pubblicato (anticipato) |
| 011 | 30/11 13:25 | Erasmo, il naso · Rinascimento | 6b0d0d7129c771e7200f85f8 | pubblicato (anticipato) |
| 012 | 30/11 13:26 | Luqman, leone e tori · mondo arabo | 6b0d10d5f3fb620256a157f2 | pubblicato (anticipato) |
| 003 | 01/12 12:00 | Regimen Salernitanum, salvia · Salerno | 6b0ca25929c771e720e04e3a | pubblicato con copertina nuova |
| 004 | 01/12 17:30 | Hávamál 77 · norreno | 6b0ca2593e3c740122eee683 | pubblicato con copertina nuova (`-cover2`, strofa 77) |
| 005 | 02/12 12:00 | Columella, cane bianco e nero · Roma | 6b0ca25a7409e3e862b78998 | programmato, copertina nuova |
| 006 | 02/12 17:30 | Saadi, Bani Adam · Persia | 6b0ca25a29c771e720e04e7d | programmato, copertina nuova |
| 007 | 03/12 12:00 | Cronaca anglosassone 793 · Inghilterra | 6b0d0790f861a56d875be612 | programmato; slide 4 `-v2` e didascalia "first major" |
| 008 | 03/12 17:30 | Hyakunin isshu 1, Tenji · Giappone | 6b0d0790f3fb6202569e17c6 | programmato; copertina `-cover4` (gancio "A classic Japanese anthology"), slide 2 `-v2` ("c. 1835–36") |
| 009 | 04/12 12:00 | Hitopadesha, lo sciocco · India | 6b0d0791fdca5b489436c68d | programmato, copertina nuova |
| 010 | 04/12 17:30 | Esiodo, Pleiadi · Grecia | 6b0d07913e3c7401221bc8c5 | programmato; copertina `-cover2` "Long before apps", slide 2 `-v2` (greco), didascalia aggiornata |
| 014 | 05/12 12:00 | Cicerone, De officiis 2.77 · Roma | 6b0e82f2dc7b624937aee911 | programmato, copertina nuova |
| 013 | 05/12 17:30 | Ippocrate / Semmelweis · Grecia | 6b0e8086573fd523b5128cc9 | programmato; slide 2 `-v2` (greco), slide 5 `-v2` ("about tenfold") |
| 015 | 06/12 12:00 | Gerard, oche dalle conchiglie · Inghilterra | 6b0fd26b88d9be09f5d54548 | **bozza da approvare**; slide 2, 4, 5 `-v2` |
| 016 | 06/12 17:30 | Leone Africano, libri di Timbuctù · Mali | 6b0fd26c841a104dfb2d4eeb | **bozza da approvare**; copertina `-cover3` (senza righe offensive, etichetta 1526) (dubbio residuo: slide 2) |

### Reel (uno al giorno, 21:00)
| Giorno | Reel | Durata | Buffer ID | Stato |
|---|---|---|---|---|
| 01/12 | Hávamál 77 (`reel-v2.mp4`) | 21,6 s | 6b0edd881724cfd3a9d66023 | pubblicato alle 21:02 |
| 02/12 | Saadi (`reel-v4.mp4`) | 31,2 s | 6b0f3fddc2cc749a77a071ab | programmato |
| 03/12 | Draghi su Lindisfarne (`reel-v4.mp4`) | 31,2 s | 6b0eecfedadbfb8ee9229b0d | programmato |
| 04/12 | Esiodo, Pleiadi (`reel-v2.mp4`) | 28,8 s | 6b0fd26af9cba2d54a8a11f5 | **bozza da approvare** |
| 05/12 | Ippocrate / Semmelweis (`reel-v2.mp4`) | 31,2 s | 6b0fd26b137ce17cbbbf8b1e | **bozza da approvare** |

- 01/12 sera: il Reel di Saadi v2 (6b0edff492546ad156a1723b) è uscito per errore alle 22:44; l'utente lo ha cancellato da Instagram e ha duplicato il post. In Buffer restano **due bozze duplicate senza data** dello stesso Reel (6b0f483e9e0adb4dceb98bea, 6b0f46c1b6fe6d9f77ccf47a): da cancellare (le cancella l'utente).
- **Limite raggiunto:** con 10 post programmati, le bozze 015, 016 e i Reel del 4 e 5/12 si possono approvare solo quando escono i post del 2/12 (un posto libero per ogni post uscito).
- Rotazione rispettata: nessuna cultura o tema consecutivo nei caroselli.

### Lancio della pagina con 4 post (30/11/2026)
- L'utente ha pubblicato in anticipo 002, 011 e 012 oltre al 001, per non avere un profilo con un solo post. Erasmo e Luqman non vanno riproposti. I "primi 30 giorni" partono dal 30/11/2026.
- Regola: l'anticipo di un post è una scelta dell'utente; Claude non anticipa di sua iniziativa, ma aggiorna `post.md`, questo documento e la scorta.

## Flusso
1. **Redattore** (Claude): sceglie lo stralcio, scrive carosello e didascalie secondo la guida di stile, prepara le slide 2–6 in Canva, la copertina con `tools/copertina.py` e, per il post più forte del giorno, il **Reel** con `tools/reel/reel_engine.py`; carica tutto su GitHub.
2. **Verifica**: agenti di controllo (sotto), compreso il controllo che la riga evidenziata in copertina e nel Reel sia il passo tradotto.
3. **Buffer**: carosello e Reel come bozze già datate (primi 30 giorni), con i link raw di GitHub.
4. **Utente**: approva le bozze dall'app; pubblica a mano il **primo commento** sotto ogni Reel (testo nel `post.md`), e se vuole lo fissa in alto.
5. Instagram: pubblicazione all'orario previsto.

## Frequenza, orari e anticipo
- **2 caroselli al giorno alle 12:00 e alle 17:30 + 1 Reel alle 21:00** (Roma). Obiettivo di 3–4 caroselli al giorno rimandato.
- Scorta: **4–5 giorni di post pronti**; ogni giorno si preparano i post del giorno che chiude la finestra.

## Agenti di verifica
Tre ruoli, in contesti separati; i verificatori vedono solo il post finito.
1. **Redattore**: stralcio, carosello, fonti.
2. **Verificatore dei fatti**: ogni affermazione cercata nella fonte digitalizzata con link (verificata / non verificata / errata); controlla che la slide 2 corrisponda alla scansione e che **la riga evidenziata in copertina e nel Reel sia il passo tradotto**.
3. **Revisore delle regole**: checklist (ok / dubbio / violazione).

### Checklist del revisore
- Originalità: slide di contesto e slide "Oggi" presenti.
- "Ieri e oggi" senza affermazioni di fatto nascoste.
- Salute: rimedi come storia, mai consigli; sempre "Oggi sappiamo che".
- Immagine: licenza libera verificata e fonte citata; niente biblioteche statali italiane; la slide 2 contiene la scansione reale.
- Formato e link: JPG 4:5, Reel 9:16; link raw di GitHub.
- Nudità: sempre dubbio; mai nei post sponsorizzati.
- Contenuti sensibili nei testi antichi (anche nelle righe vicine visibili nella scansione): violazione, o dubbio se esclusi con il ritaglio (es. 016).
- Stile: rispetta la guida di stile.

## Regola di validazione
- **Dal 30/11 al 29/12/2026: tutti i post e i Reel si creano in bozza** in Buffer, anche con verdetto positivo, e **li programma solo l'utente** (approvandoli dall'app). Claude può modificare un post già programmato (immagini, video, testo) senza cambiarne lo stato. Gli scartati restano scartati.
- Dopo: in coda se tutto è verificato e ok; bozza se c'è un "non verificata" o un "dubbio"; scartato (cartella `scartati/`, con il motivo) se c'è un "errata" o una "violazione". Nel dubbio, sempre bozza.

## Meccanismo di apprendimento
Nessun apprendimento automatico: ogni esecuzione legge solo i documenti del progetto. Guida di stile letta a ogni esecuzione; `post.md` come registro; revisione settimanale (attività pianificata) che propone modifiche; le modifiche entrano solo con l'approvazione dell'utente.

## Da verificare
- Cosa fa Buffer con una bozza datata non approvata all'ora di uscita (atteso: resta ferma).
- Cosa succede approvando una bozza quando i programmati sono già 10 (atteso: errore).
- Se l'attività pianificata riesce a fare da sola tutto il flusso (Canva, copertina, Reel, GitHub, Buffer).
- Verificati: le bozze non contano nel limite (30/11); carosello 4:5 e Reel via Buffer su account Creator (30/11 e 01/12); primo commento solo a pagamento (01/12); Claude non può approvare le bozze (01/12).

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
  - generatore dei Reel: `words()` non conta più la punteggiatura isolata (es. la virgola dopo "[…],"), che aggiungeva una battuta.

## Decisioni aperte
- 016: la slide 2 lascia leggibile "molte schiave & schiavi" (tema sensibile, non termine offensivo): decisione dell'utente.
- Punti minori della verifica non ancora corretti: tagli segnati con "…" invece di […] (005, 007, 015, 016); etichetta di 007 senza luogo; credito della slide 2 di 014 senza licenza; gancio di 009 che dà già la risposta; affermazione su Obama nel 006 con una sola fonte.
- Passaggio a Buffer **Essentials** (limite di 10 raggiunto; darebbe anche il primo commento automatico).
- Creazione delle attività pianificate (giornaliera e revisione settimanale).
- Durata dei Reel: confronto tra Hávamál (21,6 s) e i Reel da 29–31 s dopo 5–6 Reel per tipo (tempo medio di visione e percentuale vista in Buffer).
- **Catena di Reel** con "Link a reel" (a mano dall'app): da valutare quando ci saranno almeno una decina di Reel.
- Cancellazione delle due bozze duplicate del Reel di Saadi (utente).
- Approvazione di 015, 016 e dei Reel del 4 e 5/12 (utente, quando si libera spazio).

# Historygram – guida di stile

Versione 2.7 · approvata dall'utente il 21/12/2026 · manuale tecnico di copertine, Reel e musiche: `claude/reel-e-copertine-historygram.md`
Questa guida viene letta dal redattore a ogni esecuzione e dal revisore delle regole (voce "Stile" della checklist). Si modifica solo con l'approvazione dell'utente (vedi "Registro delle modifiche" in fondo).

---

## 1. Identità e voce

- **Chi parla:** un curatore di biblioteca appassionato, che apre un libro antico e ti mostra la pagina più curiosa. Non un professore, non un influencer.
- **Tono:** curioso, preciso, caldo. Lo stupore viene dal contenuto, non dagli aggettivi.
- **Rispetto:** gli autori antichi non sono "ingenui" o "stupidi". Si racconta cosa pensavano e perché, senza deriderli e senza fare la morale.
- **Promessa al lettore:** ogni post è vero, verificabile e cita la fonte.

## 2. Struttura del carosello (6 slide)

Modello grafico Canva: "Dusty Folios Instagram carousel template" (design DAHcVP0qyRo), formato 1080×1350 (4:5). Vedi `claude/automazione-historygram.md`, sezione "Modello grafico Canva". Dal 01/12/2026 la slide 1 è la copertina con la scansione (sezione 11).

| # | Slide | Contenuto | Limite |
|---|---|---|---|
| 1 | Gancio | Una frase che crea curiosità, vera al 100% | max 12 parole |
| 2 | Testo originale | Lo stralcio nella lingua originale, sopra la scansione della pagina. In basso: riga di credito (opera, biblioteca, licenza) | max 40 parole |
| 3 | Traduzione | Traduzione inglese dello stralcio | max 50 parole |
| 4 | Contesto | Chi lo ha scritto, quando, perché, per chi | max 45 parole |
| 5 | Oggi | "Oggi sappiamo che…" (fatto verificato con fonte) oppure "Ieri e oggi" (collegamento alla vita moderna, senza affermazioni scientifiche) | max 45 parole |
| 6 | Domanda | Una domanda "viscerale" che spinge a commentare (regole al punto 5b) | max 15 parole |

Le slide sono in inglese (slide 2 in lingua originale). La didascalia è in inglese e italiano.

- **Slide 2 – il testo deve essere tutto nella pagina mostrata** (deciso il 04/12/2026, errore del post 022: una frase della pagina successiva, non visibile, era stata trascritta e tradotta male). Se il passo continua in un'altra pagina, si taglia con […] o si mostra anche l'altra pagina.
- **Slide 2 – trascrizione fedele alla stampa**, anche negli errori o nelle grafie antiche (es. 021 "to great" e non "too great"); la normalizzazione è ammessa solo per s lunga, u/v, i/j e abbreviazioni.
- **Slide 3 – nessuna aggiunta e nessun taglio nascosto**: ogni parola omessa si segna con […]; niente parole aggiunte per enfasi (es. 021 "whole").
- **Slide 6 – a capo**: in Canva la domanda va scritta senza a capo forzati, così il testo si distribuisce da solo su 2–3 righe equilibrate (gli a capo forzati davano righe di una parola).

## 3. Didascalia

Ordine (deciso il 29/11/2026): **prima inglese, poi italiano**, perché il pubblico è internazionale.

1. Prima riga: il gancio riformulato, entro 125 caratteri (è la parte visibile prima di "altro").
2. 2-3 frasi che aggiungono un dettaglio non presente nelle slide.
2b. **La domanda per i commenti** (dal 21/12/2026), la stessa del video o della slide 6, prima della parte italiana e tradotta dopo di essa.
3. Separatore `—` e la versione italiana degli stessi contenuti.
4. Blocco fonti (formato al punto 6).
5. 5 hashtag mirati, scelti con le regole della sezione 3b.

**Dal 21/12/2026 (decisioni dell'utente dopo il parere di Muse, l'agente IA di Instagram):** la riga 📜 finisce con "· <serie>" (sezione 9); le parole chiave del tema (autore, opera, argomento) stanno nelle prime righe in chiaro, perché la ricerca di Instagram legge il testo; quando il tema è legato a un luogo si aggiunge la posizione (da Buffer se trova il luogo, altrimenti a mano dall'app).

Emoji: nessuna nelle slide. Nella didascalia al massimo 2, **oltre ai simboli fissi del blocco fonti** (📜 🏛 ⚖️ ✍️ e, nei Reel, 🎵), che non contano.

## 3b. Hashtag (deciso il 04/12/2026)

L'utente ha chiesto di cambiare gli hashtag dopo i falsi errori "potential spam" di Buffer (005, 006, 009). Instagram dal dicembre 2025 accetta **al massimo 5 hashtag** per post e consiglia pochi hashtag mirati invece di tanti generici; gli hashtag servono soprattutto a classificare il post, la ricerca legge anche didascalia e bio.

- **Quanti:** 5 per carosello e 5 per Reel (mai più di 5, mai meno di 3), tutti in fondo alla didascalia.
- **Composizione del set**, nell'ordine:
  1. **2 specifici** del post: autore, opera o soggetto (#hesiod #pleiades, #ibnkhaldun #muqaddimah);
  2. **1 di cultura o epoca** (#ancientgreece, #tudorhistory, #islamichistory);
  3. **1 di tema o di attualità** (#nightsky, #deepseamining, #handwashing);
  4. **1 di comunità** dalla lista a rotazione: #rarebooks, #bookhistory, #manuscripts, #earlyprintedbooks, #historyofscience, #ancientwisdom, #medievalhistory, #weirdhistory, #historyhumor, #oldbooks, #historyfacts.
- **Niente hashtag fissi:** nessun hashtag in tutti i post; #oldbooks e #historyfacts (prima sempre presenti) sono solo nella lista a rotazione.
- **Carosello e Reel dello stesso giorno** condividono al massimo 3 hashtag (di solito i 2 specifici); gli altri cambiano.
- **Il tag di comunità non si ripete due giorni di fila** e lo stesso set non si ripete mai.
- **Vietati** i generici e da "spam": #explore, #explorepage, #reels, #viral, #fyp, #instagood, #trending, #history, #books, #follow, #likeforlike.
- Hashtag in inglese, minuscolo, senza accenti (#islendingabok); niente hashtag politici o religiosi di schieramento.
- **Controllo automatico:** `python3 tools/lotto/check_hashtags.py` (repository) verifica numero, vietati, tag fissi, sovrapposizione carosello/Reel e tag di comunità in giorni consecutivi. I testi del lotto hanno i campi `tags` (carosello) e `reel_tags` (Reel) in `posts_data.py`.
- Effetto sui falsi errori di Buffer: **nessuno**. Il 010 (Esiodo, 04/12 17:30), primo post con gli hashtag nuovi, ha avuto lo stesso falso errore. La regola resta per la ricerca e per evitare tag ripetitivi.

## 4. Regole di traduzione

- Fedele al senso, in lingua moderna e scorrevole. Niente arcaismi finti ("thou", "codesto").
- Le parti tagliate si segnano sempre con […], anche negli estratti dei Reel e nelle didascalie. I puntini "…" senza parentesi si usano solo come pausa nel gancio (es. "was… books."), mai per un taglio.
- Le parole senza un equivalente si lasciano in originale con una breve spiegazione (es. *praedium*, podere).
- Se la traduzione è nostra, nel blocco fonti si scrive "Traduzione: Dusty Folios". Se è storica, si indicano traduttore e anno (solo traduttori morti da oltre 70 anni, vedi `claude/fonti-historygram.md`).
- Mai tradurre da un'altra traduzione senza averla confrontata con l'originale.

## 5. Gancio: regole ed esempi

Deve essere vero, specifico e sorprendente. Il gancio deve essere vero esattamente come le slide che lo seguono.

| Sì | No |
|---|---|
| "A Roman senator's advice for buying property, 2,000 years old" | "This ancient secret will change your life" |
| "In 1491, this book said a plant could cure the plague" | "Doctors HATE this medieval remedy" |
| "A Viking saga that begins with a lawsuit" | "The most shocking book ever written" |

Vietati: superlativi non verificabili ("il più antico", "il primo"), salvo se il verificatore li conferma con una fonte.

## 5b. Domanda finale: "viscerale", non aggressiva (deciso il 30/11/2026)

L'utente vuole domande più provocatorie, che spingano a commentare. La domanda non chiede cosa sai, ma tocca qualcosa di personale.

- **Funzionano:** la confessione ("Ever spoken up and instantly wished you hadn't?"), il dilemma secco ("Would you rather be rich, or well remembered?"), il "sii sincero" ("Which grandma remedy do you still secretly trust?"), l'emozione ("How powerful does it feel to say 'I don't know'?").
- **Evitare:** domande da quiz o di conoscenza ("Can you find the Pleiades?"), domande che accusano chi legge ("Whose pain did you ignore?"), politica, religione, temi che dividono in modo aggressivo, consigli di salute.
- Al massimo una domanda "da dibattito" ogni tanto (es. "Can someone who never did the work truly write about it?"), sempre civile.
- Inglese corretto e naturale, max 15 parole; a capo espliciti in modo che le espressioni tra virgolette restino su una riga.

| Sì | No |
|---|---|
| "Ever fallen in love with a house you should have walked away from?" | "How many times did you see your home before saying yes?" |
| "Have you ever been the bull who walked away?" | "Who is the other bull you'd never leave?" |
| "What's one 'bad manner' you refuse to give up?" | "Which of today's manners would shock Erasmus?" |

## 6. Citazione delle fonti

Formato fisso nel blocco fonti:

```
📜 Autore, *Titolo* (data o "circa" + data), passo/foglio
🏛 Edizione o copia (luogo e anno di stampa) – Biblioteca o archivio (via piattaforma)
⚖️ Licenza dell'immagine (es. CC0, Public Domain Mark, CC BY + attribuzione)
✍️ Traduzione: Dusty Folios / Traduttore, anno
```

- Il **link** alla scansione va nel `post.md`, non nella didascalia (su Instagram i link nelle didascalie non sono cliccabili).
- Se il testo è già in inglese: "✍️ Modern English: Dusty Folios", nella slide 2 l'etichetta "MODERN ENGLISH →" al posto di "TRANSLATION →" e nella slide 3 l'etichetta "Modern English" al posto di "Translation" (021, 026).
- Nei Reel si aggiunge "🎵 Music: Dusty Folios" sulla riga ✍️.

Le date incerte si scrivono sempre con "circa" (c.). Le date a.C. si scrivono BC/a.C.

## 7. Slide "Oggi" (entrambe le varianti approvate il 29/11/2026)

- Etichette della slide 5: "today we know" (o la forma breve "today") per la variante "Oggi sappiamo che"; "then & now" per "Ieri e oggi".
- **"Oggi sappiamo che"**: solo per fatti scientifici o storici verificati, con una fonte affidabile nel registro. Il verificatore dei fatti la controlla come ogni altra affermazione.
- **"Ieri e oggi"**: per collegare il testo alla vita moderna, senza affermazioni da verificare. Il revisore controlla che non contenga di nascosto un'affermazione di fatto.
- **Salute:** per i rimedi si usa sempre "Oggi sappiamo che", mai "Ieri e oggi", e la slide dice chiaramente che il rimedio è storia, non un consiglio. Formula base: "This is history, not medical advice."
- **Fatti d'attualità** (etichetta "today" o "then & now" con un fatto recente, regole del 04/12/2026):
  - prima di preparare il materiale, un **agente dedicato** cerca e verifica il collegamento con l'attualità; ogni fatto ha fonti con link e un punteggio di affidabilità 1–5 nel `post.md`;
  - il fatto deve essere **dell'anno giusto** (errore del 04/12: un sondaggio del 2025 presentato come del 2026, post 026) e **senza esagerazioni geografiche** (errore del 04/12: "il più forte in Campania" invece di "ai Campi Flegrei", post 023);
  - numeri esatti come nella fonte (es. "15% sulle merci UE", non "15% e oltre su 14 partner"); per i sondaggi discordanti, una formula prudente ("surveys show many…");
  - le **previsioni** si scrivono come previsioni ("expects to plant", non "is planting");
  - i fatti che possono cambiare (proposte di legge, certificazioni attese, rinvii) si **ricontrollano il giorno prima dell'uscita**; il registro dei controlli da fare è nel documento di automazione.

## 8. Da evitare

- Deridere o giudicare le culture del passato.
- Anacronismi ("i Romani erano già dei manager").
- Citazioni famose non verificate o attribuite a caso.
- Mescolare culture o epoche in uno stesso post senza dirlo.
- Inventare dettagli per riempire una slide: se manca materiale, si cambia stralcio.
- Testi o immagini già elencati come violazione nella checklist del revisore.

## 9. Varietà e rotazione

- **Serie (dal 21/12/2026):** ogni post appartiene a una di tre serie, scelte larghe apposta per non limitare gli argomenti: **"Ancient wisdom"** (consigli, massime, riflessioni che valgono ancora), **"Then & now"** (abitudini, lavoro, cibo, leggi a confronto con oggi), **"Strange but true"** (credenze, usanze e fatti curiosi). La serie va in oro nell'etichetta del Reel (campo `series` della scheda, prima dell'etichetta) e in fondo alla riga 📜 della didascalia. Le tre serie si alternano nella settimana.
- **Frequenza (dal 26/12/2026):** un Reel al giorno e **3 caroselli a settimana** (proposta lunedì, mercoledì, venerdì). Nei giorni senza carosello il Reel non ha il primo commento che rimanda al carosello.

- Due post consecutivi non trattano la stessa cultura né lo stesso tema.
- In una settimana: almeno 4 culture diverse e almeno 4 dei temi del progetto (erboristeria, religione, storia, vita quotidiana, agricoltura, allevamento, credenze popolari).
- Alternanza tra stralci "divertenti" e stralci "che fanno pensare".
- **Attualità:** per il lotto del 09–18/12/2026 l'utente ha chiesto che **almeno metà dei post** abbia un legame forte con l'attualità, qualunque sia l'argomento (risultato: 7 su 10). Da confermare se vale come regola fissa.

## 10. Esempio completo (riferimento approvato per il tono)

**Fonte:** Catone il Censore, *De agri cultura*, 1.1 (c. 160 a.C.). Testo latino: LacusCurtius (testo Loeb 1934, pubblico dominio). Traduzione: Dusty Folios.
**Immagine:** da cercare tra le scansioni libere (vedi `claude/fonti-historygram.md`).
**Nota per il verificatore:** controllare sull'originale la seconda parte del passo latino ("et ne satis habeas… bonum erit").

- **Slide 1 – Gancio:** A Roman senator's advice on buying property. 2,000 years old.
- **Slide 2 – Originale:** *Praedium quom parare cogitabis, sic in animo habeto, uti ne cupide emas neve opera tua parcas visere et ne satis habeas semel circumire. Quotiens ibis, totiens magis placebit quod bonum erit.*
- **Slide 3 – Traduzione:** When you think of buying a farm, keep this in mind: don't buy in haste, don't spare the effort of inspecting it, and don't be content to walk around it just once. Every time you go back, a good farm will please you more.
- **Slide 4 – Contesto:** Cato the Elder (234–149 BC) was a Roman statesman famous for his severity. Around 160 BC he wrote *De agri cultura*, a practical manual for landowners and the oldest work of Latin prose that survives complete.
- **Slide 5 – Ieri e oggi:** More than 2,000 years later, it's still the first rule for anyone buying a home: visit it more than once before you sign.
- **Slide 6 – Domanda:** Ever fallen in love with a house you should have walked away from?

**Didascalia:**

> Don't fall in love with a property on the first visit. A Roman senator said it first.
> Cato wrote this at the very start of his manual, before any advice on vines, olives or oxen: for him, a bad purchase ruined everything that came after.
> —
> Non innamorarti di una casa alla prima visita. Lo diceva già un senatore romano.
> Catone mette questo consiglio all'inizio del suo manuale, prima di viti, olivi e buoi: per lui, un cattivo acquisto rovina tutto il resto.
>
> 📜 Cato the Elder, *De agri cultura* (c. 160 BC), 1.1
> 🏛 LacusCurtius – penelope.uchicago.edu
> ⚖️ [licenza dell'immagine scelta]
> ✍️ Traduzione: Dusty Folios
>
> #cato #deagricultura #ancientrome #realestate #rarebooks

## 11. Copertina del carosello (slide 1) – deciso il 01/12/2026

- La **scansione originale riempie tutta la slide**: ritaglio verticale della pagina, con la riga tradotta **evidenziata in oro** (#E8B43C semitrasparente, bordi arrotondati e sfumati).
- In basso, sopra una sfumatura marrone scuro (#1E0E0A), il **gancio** in serif crema (#F7F0E6). **Dal 17/12/2026: max 7 parole su 2 righe, corpo 104 px** (prima fino a 12 parole su 3 righe a 84 px), perché nella griglia del profilo il testo piccolo non si legge. Righe ≤ 936 px di larghezza (`font(104,500).getlength`). La data va solo nell'etichetta, non nel gancio. Niente maiuscole urlate né parole vaghe da clickbait ("secret", "THIS"): restano valide le regole della sezione 5.
- In alto a sinistra, un'**etichetta bordeaux** (#7A1F1A) con "AUTORE/OPERA · LUOGO · DATA". **La data è quella del testo** (o dell'autore), non della stampa o della copia (deciso il 02/12/2026, post 008: "EMPEROR TENJI · JAPAN · 7TH CENTURY", non "c. 1835"); la data della copia va nel credito della slide 2 e nella didascalia. L'etichetta del Reel è uguale a quella della copertina. In basso "@dusty.folios" e "swipe →" in oro (#D6B26E).
- Il gancio deve **aprire una curiosità senza risolverla** (es. "Rule #1 for buying a house was written in 160 BC.").
- **Controllo obbligatorio del verificatore:** la riga evidenziata deve essere esattamente il passo tradotto (errori trovati: Hávamál 76 al posto della 77, 01/12; nel Reel di Saadi un mezzo verso del distico precedente e nel Reel di Esiodo la frase 1 evidenziata sotto la frase 2, 02/12).
- **Righe vicine:** il revisore controlla anche le righe leggibili intorno al passo, in copertina, nella slide 2 e nel Reel: niente termini offensivi visibili (errore del 02/12: copertina di Timbuctù).
- Script: `tools/copertina.py` (repository GitHub). Nome file: `slide-01-cover.jpg`; ogni nuova versione con un nome nuovo (es. `-cover2`), perché Buffer conserva i link.

## 12. Reel – formato "v2 breve" (deciso il 05/12/2026)

- **Uno al giorno, sempre sul post del giorno** (dal 10/12/2026 a orario casuale: carosello tra le 15:00 e le 16:00, il suo Reel tra le 20:30 e le 21:00, Roma).
- **Formato:** 9:16, 1080×1920, a tempo di musica a **100 BPM** (1 battuta = 2,4 s); si ripete senza stacchi (il gancio ricompare alla fine).
- **Durata: 14,4 s** (6 battute). Motivo: i Reel lunghi (25–31 s) venivano guardati in media 5–6 s; un Reel corto viene visto più spesso fino alla fine. Analisi completa: `claude/strategia-reel-historygram.md`.
- **Scaletta:**

| Parte | Battute | Contenuto |
|---|---|---|
| Gancio | 1 | Una promessa o un contrasto in ≤ 10 parole, grande (100 px); lampo d'oro sulla riga che verrà tradotta |
| Frase | 2 | **Una sola frase** della traduzione verificata (≤ ~15 parole, tagli con […]), che compare parola per parola mentre l'evidenziatore scorre sulla pagina |
| Colpo di scena | 1 (2 se è una frase del libro) | Un fatto verificato che cambia il senso, in oro (≤ ~10 parole) |
| Domanda | 2 | Domanda della slide 6 + **invito mirato** ("Send this to a book lover.", "Send this to an engineer.": a chi lo manderesti?) |

- **Invito a giorni alterni (test dal 20/12/2026):** un giorno l'invito mirato "Send this to…", il giorno dopo **"Follow @dusty.folios for more forgotten pages."** (corpo 50 px, oro). Motivo: gli invii portano nuove persone, ma con pochi follower serve anche convertirle. Primo giro: Follow il 20, 22 e 24/12; Send il 21 e 23/12. Si confrontano follower guadagnati e invii per persona raggiunta dopo 2 settimane.

- **Frase intera subito (anticipata al 20/12/2026, richiesta dell'utente del 19/12):** nella scheda `"reveal": "all"` la frase compare tutta insieme invece che parola per parola (l'evidenziatore scorre come sempre). Motivo: con la comparsa parola per parola, a 2,4–3,5 s lo schermo mostrava quasi solo "[…]", proprio dove la gente esce (tempo medio 3–4 s). Applicata a **tutti** i Reel dal 20/12 (028–033), non a uno solo: con ~100 persone per Reel un singolo Reel non dà numeri leggibili; si confronta la tenuta (tempo medio / durata) dei Reel 20/12+ con quella dei Reel 05–19/12. La regola "un test per Reel" è superata: i test che agiscono su parti diverse del Reel si possono combinare. Opzione pronta nel generatore: `"q_bars": 1` (domanda + invito in 1 battuta, Reel da 12 s): non in uso, l'utente il 19/12 ha scelto di provare solo la frase intera subito. Con `reveal` e `camera: "auto"` le righe evidenziate devono essere vicine sulla pagina.

- **Testi semplici (dal 21/12/2026, richiesta dell'utente):** inglese più semplice ma non banale ("non becero"), pensato per chi non è madrelingua: parole comuni, frasi brevi, una sola idea per schermata, niente "[…]" all'inizio di una frase a schermo. **Apertura con una persona o un'emozione** che dica subito il messaggio o l'emozione del testo, non l'usanza o il contesto (Hafez: "Nobody on the shore understands the storm.", non "Tonight, Iranian families open this book at random."), in seconda persona quando si può ("Put honey on your tongue. Try not to taste it."), mai un'etichetta astratta ("Ancient India's rule about…"). Il senso del testo originale resta intatto (niente aggiunte né tagli che ne cambino il significato); quando la resa è libera la firma è "✍️ Modern English: Dusty Folios". Motivo: dati Instagram 01–20/12, visione mediana 4 s e solo il 31,5% supera i 3 s; i Reel con una scena concreta (febbre puerperale, Giovenale, fuchi) tengono di più. Niente voce per ora (resta un esperimento). Schede `cfg_v2_029s2`, `030s`–`033s`, video finali `reel-v2-serie.mp4` (Hafez `reel-v2-semplice3.mp4`), con la serie nell'etichetta.
- **Variante media** (19,2 s, due frasi): solo se la storia ha bisogno di due momenti (prova di Ippocrate, 06/12).
- **Righe:** ogni riga ≤ 920 px di larghezza; testo solo nella zona centrale (liberi i 250 px in alto e i 400 px in basso).
- **Evidenziatore:** copre tutte e sole le parole della frase che compare, fino all'ultima; con l'inquadratura stretta (~510–535 px di scansione visibili) la telecamera scorre fino alla fine della riga. Nel verso di lettura della lingua (da destra a sinistra per persiano, arabo, ebraico).
- **Colpo di scena:** non deve attribuire al caso singolo una causa solo probabile (lezione di Ippocrate/Semmelweis).
- **Stile:** pagina vera, mai ridisegnata; profondità di campo; luce calda; ombra morbida dietro i testi; sfumatura scura da y 800.
- **Generatore:** `tools/reel/reel_v2.py` + una scheda `cfg_v2_<nome>.json` (gancio, frase con il gruppo di righe, colpo di scena, domanda, invito). `reel_engine.py` resta per i Reel vecchi. Montaggio audio e video senza `-shortest`.
- **Musica** generata da Claude, senza diritti, a tempo con le transizioni. Approvate dall'utente: **"mito"** (lira, clavicembalo, flauto, tamburo a cornice) per Grecia, Roma e Mediterraneo antico; **Europa** (liuto, flauto dolce, organo, campane; scheda `"music": "europa"`, approvata il 12/12/2026) per l'Europa medievale e rinascimentale, nordico compreso; **Persia** (oud, ney, daf, santur; scheda `"music": "persia"`, approvata l'11/12/2026) per mondo persiano e arabo; **Seicilo** (prima melodia antica vera: l'Epitaffio di Seicilo, I-II secolo d.C., suonato da aulos, lira e tamburo a cornice; scheda `"music": "seikilos"`, approvata il 12/12/2026) per Grecia e Roma antiche, al posto della "mito" (che resta per il resto del Mediterraneo antico e come riserva), con "🎵 Music: Seikilos epitaph (1st c. AD), played by Dusty Folios" in didascalia; **Sumer** ("Sumer is icumen in", XIII secolo, flauto dolce, liuto, viella; scheda `"music": "sumer"`, approvata il 12/12/2026 per il Reel di Gerald of Wales; per l'Europa si alterna con la "Europa" secondo la regola di rotazione), con "🎵 Music: Sumer is icumen in (13th c.), played by Dusty Folios"; **Giappone** (koto, shakuhachi, taiko) e **Cina** (guzheng, dizi, gong), ancora da portare nel generatore prima del primo Reel giapponese o cinese. Scartate: lo-fi ed "epico nordico". **Licenze (11/12/2026):** solo musica generata da Claude o melodie antiche in pubblico dominio suonate dai nostri strumenti (mai registrazioni altrui); niente libreria di Instagram né librerie esterne. Dettagli nel manuale tecnico, sezione 3.
- **Rotazione delle musiche (regola approvata il 12/12/2026):** (1) ogni area ha un gruppo di musiche adatte: Grecia e Roma antiche → Seicilo, mito; Europa dal Medioevo al 1700, nordici compresi → Sumer, Europa; mondo persiano e arabo → Persia (mito come riserva); India → mito finché non c'è la traccia indiana; Giappone e Cina → le loro tracce; (2) mai la stessa musica in due Reel di seguito, nell'ordine di uscita; (3) dentro il gruppo si sceglie la musica usata meno di recente; (4) una scelta esplicita dell'utente vale sempre e la rotazione si adatta intorno; (5) la riga 🎵 della didascalia segue la musica: "Music: Dusty Folios" per le tracce nostre, "Music: <titolo> (<epoca>), played by Dusty Folios" per le melodie antiche. Prima di scegliere, guardare la musica dei Reel già in coda (campo `"music"` delle schede, o il `post.md`).
- **Primo commento:** il rimando al carosello va nel primo commento, che **l'utente pubblica a mano** dopo ogni Reel: "📜 Full translation, context and sources: see the <tema> carousel on @dusty.folios / — / 📜 Traduzione completa, contesto e fonti nel carosello su <tema> in @dusty.folios".
- **Didascalia del Reel:** come quella del carosello (EN poi IT, fonti, 5 hashtag diversi da quelli del carosello secondo la sezione 3b), con l'**invito mirato dello stesso Reel** al posto di "Send this to someone who needs it." e "🎵 Music: Dusty Folios" nel blocco fonti.
- File del post: `posts/<cartella del post>/reel-v2-breve.mp4` (ogni nuova versione con nome nuovo).
- Formato precedente (01–04/12, 21,6–31,2 s, una scena per frase della traduzione, contesto con autore e data): descritto nella versione 1.7 di questa guida.

---

## 13. Storie Instagram (dal 20/12/2026)

- **Una storia al giorno**, dopo il carosello: orario casuale tra le 17:00 e le 18:30 (Roma), mai orari tondi.
- **Contenuto:** la pagina antica del post del giorno a tutto schermo (1080×1920), riga tradotta evidenziata, etichetta bordeaux uguale alla copertina, "FROM TODAY'S PAGE" in oro, il gancio della copertina (96 px) e "Full story in today's post · @dusty.folios". Testo solo nella fascia centrale (liberi 250 px in alto e 340 px in basso).
- **Pubblicazione automatica con Buffer:** solo immagine, senza didascalia, musica, sticker o link (questi passano alla notifica e vanno completati a mano dall'utente). Tipo `story`, `shouldShareToFeed: false`.
- **Sondaggi, quiz e domande** (sticker) restano un'opzione manuale dell'utente dall'app, quando vuole.
- Generatore: `tools/storia.py` (stesso ritaglio e stesse righe evidenziate della copertina); file `story-01.jpg` nella cartella del post.

## Registro delle modifiche

| Versione | Data | Modifica | Approvata |
|---|---|---|---|
| 1 | 29/11/2026 | Prima stesura. Confermati: didascalia prima in inglese e poi in italiano; due varianti della slide "Oggi"; tono dell'esempio di Catone | sì, 29/11/2026 |
| 1.1 | 29/11/2026 | Firma delle traduzioni: "Traduzione: Dusty Folios" (al posto di "Historygram"); aggiunto il riferimento al modello Canva | sì, 29/11/2026 |
| 1.2 | 30/11/2026 | Nuova sezione 5b: domanda finale "viscerale" (confessione, dilemma, "sii sincero"), con esempi sì/no; aggiornata la domanda dell'esempio di Catone; corretto il riferimento al modello Canva in uso (DAHcVP0qyRo, 4:5) | sì, 30/11/2026 (l'utente ha approvato le nuove domande dei post 001–012) |
| 1.3 | 01/12/2026 | Nuove sezioni 11 (copertina con la scansione e la riga evidenziata) e 12 (Reel: uno al giorno, 100 BPM, 21,6 s, estratto di max ~25 parole, musiche "mito", Giappone e Cina) | sì, 01/12/2026 |
| 1.4 | 01/12/2026 (sera) | Sezione 12: durata dei Reel calcolata dal testo (a battute intere, 25–32 s, lunghezze massime dei testi), apertura dinamica (zoom immediato e lampo d'oro), test della durata, primo commento con il rimando al carosello pubblicato a mano dall'utente | sì, 01/12/2026 |
| 1.5 | 02/12/2026 | Pulizia dopo la verifica indipendente: emoji del blocco fonti escluse dal conteggio; link solo nel post.md; formato del blocco fonti con edizione e biblioteca; "Modern English" e "🎵 Music"; etichette della slide 5; regola dei tagli con […]; data del testo nell'etichetta di copertina e Reel; controllo delle righe vicine | sì, 02/12/2026 |
| 1.6 | 04/12/2026 | Consolidamento dopo il lotto 017–026: slide 2 solo con testo visibile nella pagina e trascrizione fedele; nessuna aggiunta né taglio nascosto nella traduzione; domanda senza a capo forzati; etichetta "Modern English" anche nella slide 3; regole per i fatti d'attualità (agente dedicato, anno giusto, niente esagerazioni, previsioni, ricontrollo il giorno prima); criterio "almeno metà con attualità" del lotto 09–18/12; Reel sul post del giorno (16:00 + 21:00); limite del contesto chiarito (tutto il blocco, conteggio come `words()`); nuovo look dei Reel; evidenziatore fino all'ultima parola tradotta | sì, 04/12/2026 (richiesta dell'utente di consolidare le scelte già prese) |
| 1.7 | 04/12/2026 | Nuova sezione 3b: hashtag (max 5, composizione 2 specifici + epoca + tema + comunità a rotazione, niente tag fissi, carosello e Reel con set diversi, vietati i generici, controllo con `check_hashtags.py`); aggiornati punto 5 della didascalia, esempio di Catone e didascalia del Reel | sì, 04/12/2026 (richiesta dell'utente: "cambiamo gli hashtag, scegli tu il modo migliore") |
| 1.8 | 05/12/2026 | Sezione 12 riscritta: Reel "v2 breve" (14,4 s: gancio, una frase evidenziata, colpo di scena, domanda + invito mirato), variante media 19,2 s, generatore `reel_v2.py`, invito mirato anche in didascalia | sì, 05/12/2026 ("Approvati i V2 […] aggiornandoli alla versione breve") |
| 1.9 | 10/12/2026 | Sezione 12: orari di uscita casuali (carosello 15:00–16:00, Reel 20:30–21:00) al posto di 16:00 e 21:00 | sì, 10/12/2026 |
| 2.0 | 11/12/2026 | Sezione 12, musica: nuova traccia **Persia** (oud, ney, daf, santur) per mondo persiano e arabo; regole di licenza (solo musica generata da Claude o melodie antiche in pubblico dominio suonate dai nostri strumenti) | sì, 11/12/2026 ("D'accordo 1 e 2"; Persia approvata dopo l'ascolto del Reel di Hafez) |
| 2.1 | 12/12/2026 | Sezione 12, musica: nuova traccia **Europa** (liuto, flauto dolce, organo, campane) per l'Europa medievale e rinascimentale; la "mito" resta per Grecia, Roma e Mediterraneo antico | sì, 12/12/2026 ("Confermato", dopo l'ascolto dei Reel di Gerald of Wales e Tusser) |
| 2.2 | 12/12/2026 | Sezione 12, musica: prima melodia antica vera, **Seicilo** (Epitaffio di Seicilo, aulos, lira, tamburo a cornice) per Grecia e Roma antiche, con la sua riga 🎵 in didascalia | sì, 12/12/2026 ("confermato", dopo l'ascolto del Reel di Erone) |
| 2.3 | 12/12/2026 | Sezione 12, musica: seconda melodia antica vera, **Sumer** ("Sumer is icumen in") per l'Europa medievale, scelta Reel per Reel con la "Europa" | sì, 12/12/2026 ("sono belle entrambe, ma per questo reel terrei Sumer", Reel di Gerald of Wales) |
| 2.4 | 12/12/2026 | Sezione 12, musica: **regola di rotazione** (gruppi per area, mai la stessa musica in due Reel di seguito, la meno usata di recente, scelte dell'utente prioritarie); applicata alla coda: Sumer per Levett e Íslendingabók, mito per Giovenale | sì, 12/12/2026 ("sì applica la regola") |
| 2.5 | 17/12/2026 | Spunti da un parere esterno (ChatGPT) valutati con Claude: sezione 11, gancio di copertina max 7 parole su 2 righe a 104 px; sezione 12, invito "Follow" a giorni alterni con "Send this to…"; nuova sezione 13, una storia automatica al giorno | sì, 17/12/2026 ("Iniziamo come suggerisci tu dai punti 1, 3 e 5") |
| 2.6 | 21/12/2026 | Sezione 12: testi semplici (inglese per non madrelingua, apertura con una persona o un'emozione, meno parole per schermata, niente "[…]" iniziali, firma "Modern English"); applicati ai Reel 029–033 | sì, 21/12/2026 ("suggerisco come rimedio inglese più semplice (non becero però) apertura con una persona o un'emozione, meno parole per schermata"; prova dell'Arthashastra "Mi piace, confermata") |
| 2.7 | 21/12/2026 | Sezione 3: domanda per i commenti in didascalia, serie nella riga 📜, parole chiave e posizione; sezione 9: tre serie (Ancient wisdom, Then & now, Strange but true) e 3 caroselli a settimana dal 26/12; sezione 12: l'apertura dice l'emozione o il messaggio, non l'usanza. Anticipato sui Reel 21–25/12 | sì, 21/12/2026 ("Confermo i titoli delle serie", "Confermato 3 caroselli a settimana", "Ti confermo di seguire il tuo consiglio", "Confermo hafez aggiorna il reel", "Possiamo aggiornare anche i contenuti pre 26 dicembre?") |

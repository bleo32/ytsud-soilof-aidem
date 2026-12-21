# Strumenti per preparare un lotto di post (usati per 017–026, 04/12/2026)

Copiare la cartella in `/home/claude/build/` (gli script usano quel percorso) oppure lanciarli da qui sistemando i percorsi.

| File | A cosa serve |
|---|---|
| `posts_data.py` | **tutti i testi del lotto** (slide 2–6, didascalie, alt text, Reel, coordinate di copertina e Reel), un dizionario per post |
| `gen.py` | crea le cartelle dei post: `source-page.jpg`, `slide2-scan.jpg`, `slide-01-cover.jpg`, `tools/reel/cfg_NNN.json` |
| `gen2.py` | rifà solo alcune copertine (`slide-01-cover2.jpg`) e aggiorna testi/gruppi di alcune schede Reel: `python3 gen2.py 020,023 022,025` |
| `queue.sh` | rendering dei Reel in 2 code parallele (lanciarlo **in primo piano**: i processi in background si fermano a fine turno) |
| `sheets.sh` + `sheet.py` | foglio di fotogrammi per Reel (inizio, metà, fine di ogni segmento) → `/home/claude/reel/sNNN.jpg` |
| `dl.sh` | scarica le 5 slide esportate da Canva in `slide-02…06.jpg` e conta quelle 1080×1350 |
| `gen_md.py` | scrive i `post.md` (fonti, didascalie, attualità con affidabilità, correzioni, ID Buffer) e, con `lic`, le righe di `LICENZE.md`; contiene `caption()` e `rcaption()` per le didascalie di Buffer |
| `meas.py`, `lab.py` | profilo d'inchiostro (righe e parole) e ritagli con righelli numerati per trovare le coordinate |
| `buffer_ids.json` | ID Buffer delle bozze del lotto |

## Lotto 26–31/12/2026 (post 034–039)
- `posts_data5.py` (testi), `gen_v5.py` (cartelle, copertine, storie, schede Reel), `gen_md5.py` (`post.md`, didascalie e primo commento, controllo hashtag e musiche), `buffer_ids5.json`. I percorsi sono relativi al repository.
- Dal 26/12 i caroselli sono 3 a settimana: un post senza `t_post` non ha copertina né slide, la storia dice "Full story in tonight's Reel" e il primo commento contiene il passo intero e le fonti.
- Campi nuovi: `soft` (righe vicine sfocate nel Reel e nella storia), `story_below` (passo in fondo o in cima alla pagina), `vertical` nella scheda del Reel (scrittura in colonne), musica `cina`.
- Un Reel richiede circa 4–5 minuti di rendering; 2 alla volta.

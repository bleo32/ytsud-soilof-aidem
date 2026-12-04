"""Controllo degli hashtag di un lotto (regole della guida di stile, sezione 3b).

Uso:  python3 tools/lotto/check_hashtags.py
Legge la lista P di posts_data.py (campi `tags` e `reel_tags`) e segnala:
  - piu' di 5 hashtag o meno di 3;
  - hashtag vietati (generici o da "spam");
  - set identici o carosello e Reel con piu' di 3 hashtag in comune;
  - un hashtag presente in tutti i post del lotto (tag fisso);
  - un hashtag "di comunita'" usato due giorni di fila.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from posts_data import P as POSTS  # noqa: E402

VIETATI = {"#explore", "#explorepage", "#reels", "#reel", "#viral", "#fyp", "#foryou",
           "#instagood", "#instagram", "#trending", "#history", "#books", "#follow",
           "#likeforlike", "#love"}
COMUNITA = {"#oldbooks", "#historyfacts", "#rarebooks", "#bookhistory", "#manuscripts",
            "#antiquarianbooks", "#earlyprintedbooks", "#historyofscience", "#ancientwisdom",
            "#medievalhistory", "#weirdhistory", "#historyhumor"}


def tags(s):
    return re.findall(r"#\w+", s or "")


def main():
    err = []
    giorni = []
    for i, p in enumerate(POSTS):
        nome = p.get("folder", p.get("num", str(i)))
        c, r = tags(p.get("tags")), tags(p.get("reel_tags"))
        for lab, t in (("carosello", c), ("Reel", r)):
            if not t:
                continue
            if not 3 <= len(t) <= 5:
                err.append(f"{nome} {lab}: {len(t)} hashtag (servono 3-5)")
            if len(set(t)) != len(t):
                err.append(f"{nome} {lab}: hashtag ripetuto")
            for x in t:
                if x.lower() in VIETATI:
                    err.append(f"{nome} {lab}: {x} e' vietato (generico)")
        if c and r:
            comuni = set(c) & set(r)
            if len(comuni) > 3:
                err.append(f"{nome}: carosello e Reel hanno {len(comuni)} hashtag in comune (max 3)")
        giorni.append(set(c) | set(r))
    if len(giorni) > 2:
        fissi = set.intersection(*giorni)
        if fissi:
            err.append(f"hashtag fissi in tutto il lotto: {' '.join(sorted(fissi))}")
    for a, b in zip(giorni, giorni[1:]):
        doppi = (a & b) & COMUNITA
        if doppi:
            err.append(f"tag di comunita' in due giorni di fila: {' '.join(sorted(doppi))}")
    print("\n".join(err) if err else "Hashtag OK")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())

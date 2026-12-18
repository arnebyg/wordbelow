#!/usr/bin/env python3
"""Makes the Danish word list for WordBelow from Retskrivningsordbogen, through Det Centrale Ordregister (COR).

Dansk Scrabbleforening plays DM on the words in Retskrivningsordbogen (RO), and COR₁ is RO with every inflected form,
published by Dansk Sprognævn. Sprognævnet calls the COR base resource freely available and lets RO be used inside
language-technology products such as spell checkers and games, but not published as a dictionary of its own
(https://ro.dsn.dk/ro-elektronisk-og-som-trykt-bog/).

1. Download the tab-separated list from https://ordregister.dk/ (cor1.5.1.0.tsv = RO 5.1, 16 December 2025).
2. Take the list the app had before 1.3.3, made by tools/stavekontrolden.py (Stavekontrolden 2.9.101, © Foreningen for frit
   tilgængelige sprogværktøjer, taken under MPL 1.1):  git show 8a80398:public/words/da.txt > /tmp/stavekontrolden.txt
   Run:  python3 tools/cor.py ~/Downloads/cor1.5.1.0.tsv /tmp/stavekontrolden.txt
3. The list lands in public/words/da.txt.

Each line is: COR id, lemma, gloss, grammatical code, form, normed (N normed, K not in RO but probably correct,
U not normed). Kept: N and K — K is mostly the genitive -s, which Dansk Scrabbleforening's own lists accept (40 of the
41 three-letter and 482 of the 488 four-letter genitives in RO stand on them). U (forms RO does not name, made
by rule) is left out, with one exception: the regular comparatives and superlatives (senere, højere, smukkeste), which RO
leaves unnamed because they are regular. Leaving them out was a fault in 1.3.3–1.3.5 (a Danish player, December 2026);
Dansk Scrabbleforening's lists have them (laveste, klarest, sandere). COR makes them for every adjective (pentagonalest), so
only those Stavekontrolden also has are kept.
Added from Stavekontrolden (the owner, 18 December 2026): the -hed nouns RO does not list because they are free derivations
(ærlighed, godhed), when the word before -hed is on the list itself; each with -heden and the genitives, and the plural
where Stavekontrolden has it.
Left out by word class: proper names (prop), abbreviations (fork), Roman numerals, prefixes and suffixes.
Kept forms: 2–15 letters written in lower case with a–z, æ, ø and å, without q and w (the bag has neither), as in the
other lists. A form RO writes only with capitals (BNP) counts through its lower-case twin when RO has one (bnp).
"""
import re
import sys
from pathlib import Path

OK = re.compile(r"^[a-pr-vx-zæøå]{2,15}$")
SKIP = {"prop", "fork", "romertal", "præfiks", "suffiks"}
KEEP = {"N", "K"}
HED = re.compile(r"^(.+?)hed(en|er|erne)?$")


def main(src, stk):
    words, graded = set(), set()
    old = {w.strip().lower() for w in open(stk, encoding="utf-8")}
    for line in open(src, encoding="utf-8"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 6 or f[3].split(".")[0] in SKIP or not OK.match(f[4]):
            continue
        if f[5] in KEEP:
            words.add(f[4])
        elif f[4] in old and ("kompar" in f[3] or "superl" in f[3]):
            graded.add(f[4])
    graded -= words
    words |= graded
    hed = set()
    for w in old:
        m = HED.match(w)
        if m and m[1] in words:
            for x in (m[1] + "hed", m[1] + "heden", w):
                hed |= {y for y in (x, x + "s") if OK.match(y)}
    hed -= words
    words |= hed
    out = Path(__file__).resolve().parent.parent / "public" / "words" / "da.txt"
    out.write_text("\n".join(sorted(words)) + "\n", encoding="utf-8")
    print(len(words), "words ->", out, f"({len(graded)} comparatives and superlatives, {len(hed)} forms in -hed)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

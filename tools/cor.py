#!/usr/bin/env python3
"""Makes the Danish word list for WordBelow from Retskrivningsordbogen, through Det Centrale Ordregister (COR).

Dansk Scrabbleforening plays DM on the words in Retskrivningsordbogen (RO), and COR₁ is RO with every inflected form,
published by Dansk Sprognævn. Sprognævnet calls the COR base resource freely available and lets RO be used inside
language-technology products such as spell checkers and games, but not published as a dictionary of its own
(https://ro.dsn.dk/ro-elektronisk-og-som-trykt-bog/).

1. Download the tab-separated list from https://ordregister.dk/ (cor1.5.1.0.tsv = RO 5.1, 16 December 2025).
2. Run:  python3 tools/cor.py ~/Downloads/cor1.5.1.0.tsv
3. The list lands in public/words/da.txt.

Each line is: COR id, lemma, gloss, grammatical code, form, normed (N normed, K not in RO but probably correct,
U not normed). Kept: N and K — K is mostly the genitive -s, which Dansk Scrabbleforening's own lists accept (40 of the
41 three-letter and 482 of the 488 four-letter genitives in RO stand on them). U is left out: forms RO does not give.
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


def main(src):
    words = set()
    for line in open(src, encoding="utf-8"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 6 or f[5] not in KEEP or f[3].split(".")[0] in SKIP:
            continue
        if OK.match(f[4]):
            words.add(f[4])
    out = Path(__file__).resolve().parent.parent / "public" / "words" / "da.txt"
    out.write_text("\n".join(sorted(words)) + "\n", encoding="utf-8")
    print(len(words), "words ->", out)


if __name__ == "__main__":
    main(sys.argv[1])

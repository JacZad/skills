#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Sprawdza spójność bazy aktu: python validate.py SLUG  (kod wyjścia 1 = błąd)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from get_article import DATA_DIR, load, load_opisy  # noqa: E402


def main(slug):
    dane, blocks = load(slug)
    folder = DATA_DIR / slug
    err, warn = [], []
    text = (folder / "tekst.md").read_text("utf-8")
    if hashlib.sha256(text.encode("utf-8")).hexdigest() != dane["meta"]["tekst_sha256"]:
        err.append("tekst.md zmieniony po imporcie (sha256 się nie zgadza)")
    ids = [a["id"] for a in dane["articles"]]
    if ids != list(blocks):
        err.append("lista artykułów w _dane.json różni się od tekst.md")
    if dane["meta"]["liczba_artykulow"] != len(blocks):
        err.append("liczba artykułów niezgodna z metadanymi")
    nums = {int(re.match(r"(?:art|par)-(\d+)", i).group(1)) for i in ids}
    for a in dane["articles"]:  # zwinięte zakresy uchylonych artykułów nie są lukami
        if a.get("zakres"):
            nums |= set(range(a["zakres"][0], a["zakres"][1] + 1))
    gaps = sorted(set(range(min(nums), max(nums) + 1)) - nums)
    if gaps:
        rng, start = [], gaps[0]
        for p, q in zip(gaps, gaps[1:] + [None]):
            if q != p + 1:
                rng.append(f"{start}" if start == p else f"{start}–{p}")
                start = q
        warn.append("luki w numeracji (przy akcie z uchylonymi działami to normalne, sprawdź ze źródłem): "
                    + ", ".join(rng))
    secs = {s["id"]: s for s in dane["meta"]["sekcje"]}
    for a in dane["articles"]:
        for s in a["sciezka"]:
            if s not in secs:
                err.append(f"{a['id']} wskazuje nieistniejącą sekcję {s}")
    for a in dane["articles"]:
        for r in a["refs"]:
            if r not in blocks:
                err.append(f"{a['id']} odwołuje się do nieistniejącego {r}")
        if a["missing"]:
            warn.append(f"{a['id']}: nierozwiązane odwołania {a['missing']}")
    opisy = load_opisy(slug)
    no_desc = sum(1 for a in dane["articles"] if not (opisy.get(a["id"]) and opisy[a["id"]]["hash"] == a["hash"]))
    if no_desc:
        warn.append(f"{no_desc} artykułów bez aktualnego opisu w spisie treści")
    idx = (folder / "index.md").read_text("utf-8")
    if "(brak opisu)" in idx or "(opis nieaktualny)" in idx:
        warn.append("w index.md są sekcje lub artykuły bez aktualnego opisu")
    for w in dane["meta"]["ostrzezenia"]:
        warn.append("z importu: " + w)
    print(f"{slug}: {len(blocks)} artykułów, {sum(len(a['refs']) for a in dane['articles'])} odwołań wewnętrznych")
    for e in err:
        print("BŁĄD: " + e)
    for w in warn:
        print("uwaga: " + w)
    print("WYNIK: " + ("BŁĘDY" if err else "OK"))
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main(sys.argv[1])

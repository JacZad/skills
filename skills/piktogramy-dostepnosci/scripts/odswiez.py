# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Pobiera aktualny zestaw piktogramów z GitHuba i odświeża kopię w skillu.

Użycie:
    uv run scripts/odswiez.py            # pobierz i zapisz zmiany
    uv run scripts/odswiez.py --sprawdz  # tylko pokaż, co by się zmieniło

Źródło: https://github.com/JacZad/piktogramy-dostepnosci (gałąź main, katalog svg/).
Wynik: assets/svg/*.svg, assets/LICENSE i assets/piktogramy.json (plik, nazwa, opis).
Tylko biblioteka standardowa.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

REPO = "JacZad/piktogramy-dostepnosci"
ZIP_URL = f"https://codeload.github.com/{REPO}/zip/refs/heads/main"
ASSETS = Path(__file__).resolve().parent.parent / "assets"

sys.stdout.reconfigure(encoding="utf-8")


def pobierz() -> zipfile.ZipFile:
    req = urllib.request.Request(ZIP_URL, headers={"User-Agent": "piktogramy-dostepnosci-skill"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return zipfile.ZipFile(io.BytesIO(r.read()))
    except urllib.error.URLError as e:
        sys.exit(f"BŁĄD: nie udało się pobrać {ZIP_URL}: {e}. Sprawdź dostęp do internetu.")


def tekst(svg: str, tag: str) -> str:
    m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", svg, re.S)
    return m.group(1).strip() if m else ""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sprawdz", action="store_true", help="nie zapisuj, tylko pokaż zmiany")
    args = ap.parse_args()

    zf = pobierz()
    nowe: dict[str, bytes] = {}
    licencja = None
    for n in zf.namelist():
        czesci = n.split("/", 1)
        if len(czesci) < 2:
            continue
        sciezka = czesci[1]
        if sciezka.startswith("svg/") and sciezka.endswith(".svg"):
            nowe[sciezka[4:]] = zf.read(n)
        elif sciezka == "LICENSE":
            licencja = zf.read(n)
    if not nowe:
        sys.exit("BŁĄD: w archiwum nie ma plików svg/*.svg. Czy zmieniła się struktura repozytorium?")

    katalog = ASSETS / "svg"
    stare = {p.name: p.read_bytes() for p in katalog.glob("*.svg")} if katalog.exists() else {}
    dodane = sorted(set(nowe) - set(stare))
    usuniete = sorted(set(stare) - set(nowe))
    zmienione = sorted(n for n in set(nowe) & set(stare) if nowe[n] != stare[n])

    for etykieta, lista in (("Nowe", dodane), ("Zmienione", zmienione), ("Usunięte", usuniete)):
        for n in lista:
            print(f"{etykieta}: {n}")
    if not (dodane or zmienione or usuniete):
        print("Bez zmian w plikach SVG.")
    if args.sprawdz:
        return

    katalog.mkdir(parents=True, exist_ok=True)
    for n in usuniete:
        (katalog / n).unlink()
    for n, dane in nowe.items():
        (katalog / n).write_bytes(dane)
    if licencja:
        (ASSETS / "LICENSE").write_bytes(licencja)

    spis = []
    for n in sorted(nowe):
        svg = nowe[n].decode("utf-8")
        spis.append({"plik": f"svg/{n}", "nazwa": tekst(svg, "title"), "opis": tekst(svg, "desc")})
        if not spis[-1]["nazwa"]:
            print(f"UWAGA: {n} nie ma elementu <title>.")
    (ASSETS / "piktogramy.json").write_text(
        json.dumps(spis, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Zapisano {len(spis)} piktogramów w {ASSETS}.")


if __name__ == "__main__":
    main()

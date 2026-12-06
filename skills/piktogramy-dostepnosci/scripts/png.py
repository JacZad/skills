# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Zamienia piktogramy SVG na PNG (dla Worda, PowerPointa, grafik i narzędzi bez obsługi SVG).

Użycie:
    uv run scripts/png.py KATALOG_WYJSCIA petla-indukcyjna audiodeskrypcja [--px 256] [--tlo #ffffff]
    uv run scripts/png.py KATALOG_WYJSCIA --wszystkie

Nazwy to nazwy plików z assets/svg bez rozszerzenia. Domyślnie 256 px, przezroczyste tło.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

SVG = Path(__file__).resolve().parent.parent / "assets" / "svg"

sys.stdout.reconfigure(encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("wyjscie", type=Path)
    ap.add_argument("nazwy", nargs="*")
    ap.add_argument("--wszystkie", action="store_true")
    ap.add_argument("--px", type=int, default=256, help="bok obrazka w pikselach")
    ap.add_argument("--tlo", help="kolor tła, np. #ffffff (domyślnie przezroczyste)")
    args = ap.parse_args()

    import pymupdf

    nazwy = [p.stem for p in sorted(SVG.glob("*.svg"))] if args.wszystkie else args.nazwy
    if not nazwy:
        sys.exit("BŁĄD: podaj nazwy piktogramów albo --wszystkie.")
    args.wyjscie.mkdir(parents=True, exist_ok=True)
    for n in nazwy:
        zrodlo = SVG / f"{Path(n).stem}.svg"
        if not zrodlo.exists():
            dostepne = ", ".join(p.stem for p in sorted(SVG.glob("*.svg")))
            sys.exit(f"BŁĄD: brak piktogramu {n}. Dostępne: {dostepne}")
        doc = pymupdf.open(zrodlo)
        strona = doc[0]
        skala = args.px / max(strona.rect.width, strona.rect.height)
        pix = strona.get_pixmap(matrix=pymupdf.Matrix(skala, skala), alpha=not args.tlo)
        if args.tlo:
            # Render z tłem: wklejamy na stronę PDF wypełnioną kolorem.
            kolor = tuple(int(args.tlo.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
            pdf = pymupdf.open("pdf", doc.convert_to_pdf())
            s = pdf[0]
            s.draw_rect(s.rect, color=None, fill=kolor, overlay=False)
            pix = s.get_pixmap(matrix=pymupdf.Matrix(skala, skala), alpha=False)
        cel = args.wyjscie / f"{zrodlo.stem}.png"
        pix.save(cel)
        print(cel)


if __name__ == "__main__":
    main()

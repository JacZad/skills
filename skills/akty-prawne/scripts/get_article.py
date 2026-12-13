#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Wczytuje artykuły z bazy aktów prawnych razem z przywoływanymi przepisami.

Użycie:
  python get_article.py --list
  python get_article.py SLUG art-3 art-5a            # artykuły + odwołania (głębokość 1)
  python get_article.py SLUG "Art. 12" --depth 2     # głębiej
  python get_article.py SLUG art-3 --no-refs         # sam artykuł
  python get_article.py SLUG --search "deklaracja"   # wyszukiwanie słów w treści (pomocnicze)

Dane: katalog akty-prawne/ w tym skillu (nadpisanie: AKTY_PRAWNE_DIR). Tylko biblioteka standardowa.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

DATA_DIR = Path(os.environ.get("AKTY_PRAWNE_DIR") or Path(__file__).resolve().parent.parent / "akty-prawne")


SUPCH = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def canon(num):
    """39¹ -> 39-1 (identyfikator artykułu z indeksem górnym)."""
    return re.sub(f"[{SUPCH}]+", lambda m: "-" + m.group(0).translate(str.maketrans(SUPCH, "0123456789")), num)


def norm_id(s):
    """Przyjmuje: art-5a, 'Art. 5a', 5a, 39¹, 39^1, art-39-1, '§ 12', par-12."""
    par = s.strip().lower().startswith(("§", "par"))
    s = canon(s.lower().replace("^", "-").replace("(", "-").replace(")", ""))
    m = re.search(r"(\d+[a-z]*(?:-\d+)?)", s)
    if not m:
        raise SystemExit(f"Nie rozumiem numeru artykułu: {s!r}")
    return f"{'par' if par else 'art'}-{m.group(1)}"


def load(slug):
    folder = DATA_DIR / slug
    if not (folder / "tekst.md").exists():
        raise SystemExit(f"Brak aktu {slug!r} w {DATA_DIR}. Dostępne: {', '.join(list_acts()) or '(brak)'}")
    dane = json.loads((folder / "_dane.json").read_text("utf-8"))
    text = (folder / "tekst.md").read_text("utf-8")
    blocks = {}
    for m in re.finditer(r"^## (Art\.|§) (\S+)\n(.*?)(?=^## (?:Art\.|§) |\Z)", text, re.S | re.M):
        first = re.match(rf"\d+[a-z]*[{SUPCH}]*", m.group(2))  # „164–179” (zwinięty zakres) -> art-164
        prefix = "par" if m.group(1) == "§" else "art"
        blocks[f"{prefix}-{canon(first.group(0))}"] = f"## {m.group(1)} {m.group(2)}\n{m.group(3).rstrip()}\n"
    return dane, blocks


def load_opisy(slug):
    p = DATA_DIR / slug / "opisy.json"
    return json.loads(p.read_text("utf-8")) if p.exists() else {}


def resolve_id(dane, blocks, i):
    """Numer z zwiniętego zakresu uchylonych artykułów (np. art-170 w „Art. 164–179”) -> id bloku."""
    if i in blocks:
        return i
    other = ("par-" + i[4:]) if i.startswith("art-") else ("art-" + i[4:])
    if other in blocks:  # „12” w rozporządzeniu to § 12
        return other
    m = re.fullmatch(r"art-(\d+)", i)
    if m:
        n = int(m.group(1))
        for a in dane["articles"]:
            if a.get("zakres") and a["zakres"][0] <= n <= a["zakres"][1]:
                return a["id"]
    return i


def art_line(a, opisy):
    o = opisy.get(a["id"])
    opis = o["opis"] if o and o["hash"] == a["hash"] else ("(opis nieaktualny)" if o else "(brak opisu)")
    line = f"- **{a['id']}** — {opis}"
    if a["refs"]:
        line += " · odwołania: " + ", ".join(a["refs"])
    if a["ranges"]:
        line += " · zakresy (nie wczytywane automatycznie): " + ", ".join(a["ranges"])
    if a["ext"]:
        line += " · zewnętrzne: " + "; ".join(a["ext"])
    return line


def spis(dane, slug, wanted):
    """Spis artykułów wskazanych sekcji (dział lub rozdział); wskazanie przez pełny id lub jego końcówkę."""
    secs = {s["id"]: s for s in dane["meta"]["sekcje"]}
    opisy = load_opisy(slug)
    for w in wanted:
        w = w.lower()
        hit = [i for i in secs if i == w] or [i for i in secs if i.endswith("-" + w)]
        if len(hit) != 1:
            raise SystemExit(f"Sekcja {w!r}: " + ("niejednoznaczna: " if hit else "nie istnieje; dostępne: ")
                             + ", ".join(hit or secs))
        sid = hit[0]
        arts = [a for a in dane["articles"] if sid in a["sciezka"]]
        s = secs[sid]
        print(f"\n### {s['label']} {s['tytul']} ({sid}), artykułów: {len(arts)}\n".replace("  ", " "))
        for a in arts:
            print(art_line(a, opisy))


def list_acts():
    if not DATA_DIR.exists():
        return []
    return sorted(p.name for p in DATA_DIR.iterdir() if (p / "tekst.md").exists())


def collect(dane, blocks, start, depth, limit):
    refs = {a["id"]: a for a in dane["articles"]}
    order, why, queue, seen = [], {}, [(i, 0, None) for i in start], set()
    cut = []
    while queue:
        i, d, src = queue.pop(0)
        if i in seen:
            continue
        if i not in blocks:
            why[i] = "NIE ISTNIEJE w tym akcie"
            seen.add(i)
            continue
        if len(order) >= limit:
            cut.append(i)
            continue
        seen.add(i)
        order.append(i)
        why[i] = "żądany" if d == 0 else f"odwołanie z {src}"
        if d < depth:
            queue += [(r, d + 1, i) for r in refs[i]["refs"]]
    return order, why, cut, refs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", nargs="?")
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--depth", type=int, default=1)
    ap.add_argument("--no-refs", action="store_true")
    ap.add_argument("--max", type=int, default=15, help="limit wczytanych artykułów")
    ap.add_argument("--search")
    ap.add_argument("--spis", nargs="+", metavar="SEKCJA", help="spis artykułów działu/rozdziału (id z index.md)")
    a = ap.parse_args()
    if a.list or not a.slug:
        for s in list_acts():
            d = json.loads((DATA_DIR / s / "_dane.json").read_text("utf-8"))["meta"]
            print(f"{s} | {d['tytul']} | {d['tekst']} | stan na {d['stan_na']}")
        return
    dane, blocks = load(a.slug)
    m = dane["meta"]
    if a.spis:
        spis(dane, a.slug, a.spis)
        return
    if a.search:
        q = a.search.lower()
        hits = [i for i, b in blocks.items() if q in b.lower()]
        by_id = {x["id"]: x for x in dane["articles"]}
        opisy = load_opisy(a.slug)
        print(f"Artykuły zawierające „{a.search}” ({len(hits)}):")
        for i in hits[:40]:
            print(art_line(by_id[i], opisy).split(" · ")[0])
        if len(hits) > 40:
            print(f"... i {len(hits) - 40} kolejnych (zawęź frazę)")
        return
    if not a.ids:
        raise SystemExit("Podaj numery artykułów (np. art-3 art-5a).")
    order, why, cut, refs = collect(dane, blocks, [resolve_id(dane, blocks, norm_id(i)) for i in a.ids],
                                    0 if a.no_refs else a.depth, a.max)
    print(f"# {m['tytul']}\n{m['tekst']}, stan na {m['stan_na']}, pobrano {m['pobrano']}\n")
    for w in m["ostrzezenia"]:
        print(f"UWAGA: {w}")
    for i in order:
        print(f"<!-- {i}: {why[i]} -->")
        print(blocks[i])
    for i, w in why.items():
        if i not in order and "NIE" in w:
            print(f"BŁĄD: {i} {w}")
    if cut:
        print(f"Nie wczytano (limit --max {a.max}): {', '.join(cut)}")
    ext = sorted({e for i in order for e in refs[i]["ext"]})
    if ext:
        print("Odwołania do innych aktów (NIE ma ich w tym tekście, nie uzupełniaj z pamięci):")
        print("\n".join(f"- {e}" for e in ext))
    rng = sorted({r for i in order for r in refs[i].get("ranges", [])})
    if rng:
        print(f"Długie zakresy odwołań (nie wczytane, w razie potrzeby poproś o nie wprost): {', '.join(rng)}")
    deeper = sorted({r for i in order for r in refs[i]["refs"]} - set(order) - set(cut))
    if deeper:
        print(f"Odwołania poza głębokością {a.depth}: {', '.join(deeper)}")


if __name__ == "__main__":
    main()

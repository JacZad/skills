#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["beautifulsoup4", "pymupdf"]
# ///
"""Import aktu prawnego z ISAP (API ELI Sejmu) do bazy referencyjnej.

Użycie:
  uv run import_isap.py --eli DU/2019/848 --slug ustawa-o-dostepnosci-cyfrowej
  uv run import_isap.py --eli DU/1960/168 --slug kpa --porownaj DU/2024/572   # PDF + kontrola z HTML
  uv run import_isap.py --todo SLUG                  # co wymaga opisu (artykuły i sekcje)
  uv run import_isap.py --set-opisy SLUG plik.json   # {"art-1": "...", "sekcja:dzial-i": "..."}
  uv run import_isap.py --rebuild SLUG               # przebuduj index.md

Wymaga: beautifulsoup4; dla tekstów dostępnych tylko jako PDF także pymupdf.
Dane trafiają do katalogu akty-prawne/ tego skilla (nadpisanie: AKTY_PRAWNE_DIR).

Źródło HTML: treść jest sprawdzana słowo w słowo względem źródła, importer przerywa przy różnicy.
Źródło PDF (gdy ISAP nie ma HTML): kontrola jest słabsza, dlatego użyj --porownaj z wcześniejszym
tekstem w HTML: niezmienione artykuły muszą być identyczne, a różnice trafiają do _porownanie.txt.
"""
import argparse
import datetime
import difflib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from model import (ImportError_, article_md, extract_refs, own_code_rest, sha, word_list)  # noqa: E402
from zrodlo_html import parse_html  # noqa: E402

API = "https://api.sejm.gov.pl/eli/acts/"
DATA_DIR = Path(os.environ.get("AKTY_PRAWNE_DIR") or Path(__file__).resolve().parent.parent / "akty-prawne")
LARGE = 60  # akty z większą liczbą artykułów (i strukturą) dostają indeks dwupoziomowy

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ---------- pobieranie ----------

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "akty-prawne-skill/0.1"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def get_json(eli):
    return json.loads(fetch(API + eli))


def resolve(eli):
    """Zwraca (meta_tekstu, meta_aktu_bazowego, ostrzeżenia)."""
    warns = []
    meta = get_json(eli)
    refs = meta.get("references", {})
    base = get_json(refs["Tekst jednolity dla aktu"][0]["id"]) if "Tekst jednolity dla aktu" in refs else meta
    cands = []
    for r in base.get("references", {}).get("Inf. o tekście jednolitym", []):
        m = get_json(r["id"])
        if m.get("inForce") == "IN_FORCE":
            cands.append(m)
    if cands:
        cands.sort(key=lambda m: (m.get("announcementDate", ""), m.get("pos", 0)))
        latest = cands[-1]
        if latest["ELI"] != meta["ELI"]:
            warns.append(f"Podano {meta['ELI']}, użyto najnowszego tekstu jednolitego {latest['ELI']}.")
        meta = latest
    amend = base.get("references", {}).get("Akty zmieniające", [])
    if meta is base:
        if amend:
            warns.append("UWAGA: akt był zmieniany, a w ISAP nie ma tekstu jednolitego. "
                         "Pobrany tekst to wersja pierwotna: " + ", ".join(a["id"] for a in amend))
    else:
        meta["_later"] = [a for a in amend if a.get("date", "") > meta.get("announcementDate", "")]
    return meta, base, warns


def dual_version_warning(tekst_md):
    """Artykuły z dwiema wersjami w jednym tekście (przypis „Obowiązuje do wejścia w życie zmiany”):
    w tekście stoją obok siebie wersja obecna i przyszła, a w PDF mogą się przeplatać."""
    ids = []
    for chunk in re.split(r"(?m)^(?=## (?:Art\.|§))", tekst_md):
        m = re.match(r"## ((?:Art\.|§)\s*\S+)", chunk)
        if m and re.search(r"(?m)^> \[przypis \d+\] Obowiązuje do wejścia w życie", chunk):
            ids.append(m.group(1))
    if not ids:
        return []
    return ["UWAGA: artykuły z dwiema wersjami w jednym tekście (obowiązującą do wejścia w życie zmiany i nową, "
            "patrz przypisy); wersje mogą być w treści przemieszane, sprawdź daty z przypisów: " + ", ".join(ids)]


def later_amendments_warning(meta, tekst_md):
    """Zmiany o dacie późniejszej niż tekst jednolity: te wymienione w przypisach są już w tekście (wejdą lub weszły w życie)."""
    notes = "\n".join(l for l in tekst_md.splitlines() if l.startswith("> [przypis"))
    pending, included = [], []
    for a in meta.get("_later", []):
        pos = a["id"].split("/")[-1]
        (included if re.search(rf"poz\.\s*{pos}\b", notes) else pending).append(a)
    out = []
    if pending:
        out.append("UWAGA: zmiany z datą późniejszą niż tekst jednolity (" + meta.get("announcementDate", "?") + ") "
                   "i niewidoczne w przypisach, więc prawdopodobnie nieuwzględnione: "
                   + ", ".join(f"{a['id']} ({a['date']})" for a in pending))
    if included:
        out.append("Zmiany o dacie późniejszej niż tekst jednolity są w nim już uwzględnione (przypisy): "
                   + ", ".join(f"{a['id']} (wejście w życie {a['date']})" for a in included))
    return out


def vocab_of(arts):
    v = set()
    for a in arts:
        body = a["body"].lower()
        v.update(re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", body))
        v.update(re.findall(r"\bnie [^\W\d_]+", body))  # frazy „nie X” dla split_nie w parserze PDF
    return v


def compare(arts, ref_arts):
    ref = {a["id"]: a for a in ref_arts}
    mine = {a["id"]: a for a in arts}
    same, diff = [], []
    for i, a in mine.items():
        if i not in ref:
            continue
        w1, w2 = word_list(a["body"]), word_list(ref[i]["body"])
        if w1 == w2:
            same.append(i)
            continue
        sm = difflib.SequenceMatcher(None, w2, w1, autojunk=False)
        ops = [f"„{' '.join(w2[i1:i2])[:140]}” → „{' '.join(w1[j1:j2])[:140]}”"
               for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
        diff.append((i, ops))
    return {"identyczne": same, "rozne": diff,
            "tylko_w_tekscie": [i for i in mine if i not in ref],
            "tylko_we_wzorcu": [i for i in ref if i not in mine]}


# ---------- import ----------

def do_import(eli, slug, zrodlo, porownaj):
    meta, base, warns = resolve(eli)
    base_title = base["title"] if base else meta["title"]
    fmt = zrodlo if zrodlo != "auto" else ("html" if meta.get("textHTML") else "pdf")
    ref_arts, vocab = None, None
    if porownaj:
        rm = get_json(porownaj)
        if not rm.get("textHTML"):
            raise ImportError_(f"{porownaj} nie ma wersji HTML, nie nadaje się na wzorzec.")
        ref_arts = parse_html(fetch(f"{API}{porownaj}/text.html").decode("utf-8"))["articles"]
        vocab = vocab_of(ref_arts)
    if fmt == "html":
        url = f"{API}{meta['ELI']}/text.html"
        res = parse_html(fetch(url).decode("utf-8"))
    else:
        from zrodlo_pdf import parse_pdf
        url = f"{API}{meta['ELI']}/text.pdf"
        warns.append("Tekst wyciągnięty z PDF (ISAP nie udostępnia HTML dla tego tekstu jednolitego); "
                     "kontrola wierności słabsza niż dla HTML.")
        res = parse_pdf(fetch(url), vocab)
    arts, sections = res["articles"], res["sections"]
    ids = [a["id"] for a in arts]
    if len(set(ids)) != len(ids):
        raise ImportError_("Powtórzone numery artykułów: " + ", ".join(sorted({i for i in ids if ids.count(i) > 1})))
    collapsed = [(a["zakres"][0], a["zakres"][1], a["id"]) for a in arts if a.get("zakres")]
    for a in arts:
        article_md(a, sections)
        a["refs"], a["ext"], a["missing"], a["ranges"] = extract_refs(
            a["body"], ids, own_code_rest(base_title), collapsed, a.get("jednostka", "art"))
        a["refs"] = [r for r in a["refs"] if r != a["id"]]
        a["hash"] = sha(a["md"])
    tekst_md = (f"# {base_title}\n\n> {meta['displayAddress']} · stan na {meta.get('announcementDate')}"
                f" · źródło: {url}\n> Treść wyciągnięta mechanicznie, bez zmian merytorycznych "
                "(twarde spacje zamienione na zwykłe).\n\n" + "\n".join(a["md"] for a in arts))
    warns += later_amendments_warning(meta, tekst_md)
    warns += dual_version_warning(tekst_md)
    cmp_res = compare(arts, ref_arts) if ref_arts is not None else None
    folder = DATA_DIR / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "tekst.md").write_text(tekst_md, "utf-8", newline="\n")
    data = {
        "meta": {
            "slug": slug, "tytul": base_title, "tekst": meta["displayAddress"], "eli": meta["ELI"],
            "akt_bazowy_eli": base["ELI"] if base else meta["ELI"],
            "stan_na": meta.get("announcementDate"), "pobrano": datetime.date.today().isoformat(),
            "zrodlo": url, "format_zrodla": fmt, "liczba_artykulow": len(arts),
            "jednostka": arts[0].get("jednostka", "art") if arts else "art",
            "tekst_sha256": sha(tekst_md), "ostrzezenia": warns, "pominiete": res["skipped"],
            "przypisy_tytulu": res["title_notes"], "uwagi_importu": res["uwagi"],
            "porownanie": None if cmp_res is None else {
                "wzorzec": porownaj, "identyczne": len(cmp_res["identyczne"]),
                "rozne": [i for i, _ in cmp_res["rozne"]],
                "tylko_w_tekscie": cmp_res["tylko_w_tekscie"], "tylko_we_wzorcu": cmp_res["tylko_we_wzorcu"]},
            "sekcje": list(sections.values()),
        },
        "articles": [{**{k: a[k] for k in ("id", "hash", "refs", "ext", "missing", "ranges")},
                      "sciezka": a["path"], **({"zakres": a["zakres"]} if a.get("zakres") else {})} for a in arts],
    }
    (folder / "_dane.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")
    (folder / "index.md").write_text(build_index(data, load_opisy(folder)), "utf-8", newline="\n")
    rep = folder / "_porownanie.txt"
    if cmp_res is not None:
        L = [f"Porównanie z {porownaj} (słowa, bez interpunkcji i przypisów)",
             f"identyczne: {len(cmp_res['identyczne'])}, różne: {len(cmp_res['rozne'])}, "
             f"tylko w nowym: {cmp_res['tylko_w_tekscie']}, tylko we wzorcu: {cmp_res['tylko_we_wzorcu']}", ""]
        for i, ops in cmp_res["rozne"]:
            L.append(f"{i}:")
            L += [f"   {o}" for o in ops[:8]]
        rep.write_text("\n".join(L) + "\n", "utf-8")
    elif rep.exists():
        rep.unlink()
    if res["uwagi"]:
        (folder / "_uwagi_importu.txt").write_text("\n".join(res["uwagi"]) + "\n", "utf-8")
    print(f"OK: {len(arts)} artykułów, {len(sections)} sekcji, źródło {fmt.upper()} -> {folder}")
    for w in warns:
        print("  " + w)
    for s in res["skipped"]:
        print("  pominięto: " + s)
    if res["uwagi"]:
        print(f"  uwagi parsera: {len(res['uwagi'])} (plik _uwagi_importu.txt)")
    if cmp_res is not None:
        print(f"  porównanie z {porownaj}: identyczne {len(cmp_res['identyczne'])}, różne {len(cmp_res['rozne'])}, "
              f"nowe {len(cmp_res['tylko_w_tekscie'])}, brakujące {len(cmp_res['tylko_we_wzorcu'])} (plik _porownanie.txt)")
    todo(slug)


# ---------- indeks i opisy ----------

def load_opisy(folder):
    p = folder / "opisy.json"
    return json.loads(p.read_text("utf-8")) if p.exists() else {}


def sec_hash(d, sid):
    return sha("".join(a["hash"] for a in d["articles"] if sid in a["sciezka"]))


def current(o, h):
    return o and o["hash"] == h


def art_line(a, opisy):
    o = opisy.get(a["id"])
    opis = o["opis"] if current(o, a["hash"]) else ("(opis nieaktualny)" if o else "(brak opisu)")
    line = f"- **{a['id']}** — {opis}"
    if a["refs"]:
        line += " · odwołania: " + ", ".join(a["refs"])
    if a["ranges"]:
        line += " · zakresy (nie wczytywane automatycznie): " + ", ".join(a["ranges"])
    if a["ext"]:
        line += " · zewnętrzne: " + "; ".join(a["ext"])
    if a["missing"]:
        line += " · NIEROZWIĄZANE: " + ", ".join(a["missing"])
    return line


def sec_title(secs, sid):
    s = secs[sid]
    return f"{s['label']} {s['tytul']}".strip()


def build_index(d, opisy):
    m = d["meta"]
    secs = {s["id"]: s for s in m["sekcje"]}
    big = bool(secs) and m["liczba_artykulow"] > LARGE
    L = ["---"]
    for k in ("slug", "tytul", "tekst", "eli", "akt_bazowy_eli", "stan_na", "pobrano", "zrodlo", "format_zrodla",
              "liczba_artykulow", "tekst_sha256"):
        L.append(f"{k}: {m[k]}")
    L.append("---\n")
    L.append(f"# {m['tytul']}\n")
    L.append(f"Tekst: {m['tekst']} (stan na {m['stan_na']}). Pobrano {m['pobrano']} z ISAP "
             f"(źródło: {m['format_zrodla'].upper()}).\n")
    if m["ostrzezenia"]:
        L.append("## Ostrzeżenia\n")
        L += [f"- {w}" for w in m["ostrzezenia"]] + [""]
    if m.get("porownanie"):
        p = m["porownanie"]
        L.append(f"Kontrola z tekstem {p['wzorzec']}: {p['identyczne']} artykułów identycznych, "
                 f"{len(p['rozne'])} różnych (zmiany ustawowe lub błędy odczytu, patrz _porownanie.txt).\n")
    if m["pominiete"]:
        L.append("## Nieuwzględnione w bazie\n")
        L += [f"- {w}" for w in m["pominiete"]] + [""]
    if m["przypisy_tytulu"]:
        L.append("## Przypisy do tytułu\n")
        L += [f"- [przypis {n}] {t}" for n, t in m["przypisy_tytulu"].items()] + [""]
    if not big:
        L.append("## Spis treści\n")
        L.append("Format: `id` — opis · odwołania (wczytywane razem) · zakresy · zewnętrzne (poza tym tekstem)\n")
        last = None
        for a in d["articles"]:
            if secs and a["sciezka"] != last:
                last = a["sciezka"]
                if last:
                    L.append(f"\n### {' › '.join(sec_title(secs, s) for s in last)}\n")
            L.append(art_line(a, opisy))
        return "\n".join(L) + "\n"
    L.append("## Struktura (duży akt: spis artykułów rozdziału pokaże `get_article.py SLUG --spis ID`)\n")
    L.append("Format: `id sekcji` — nazwa · zakres artykułów (liczba) · opis sekcji\n")
    direct = {s: [a["id"] for a in d["articles"] if a["sciezka"] and a["sciezka"][-1] == s] for s in secs}
    for sid, s in secs.items():
        arts = direct[sid]
        if s["poziom"] == 1 or not arts:
            o = opisy.get(f"sekcja:{sid}")
            opis = f" — {o['opis']}" if current(o, sec_hash(d, sid)) else ""
            L.append(f"\n{'#' * (s['poziom'] + 2)} {sec_title(secs, sid)} (`{sid}`){opis}\n")
        if arts:
            o = opisy.get(f"sekcja:{sid}")
            opis = o["opis"] if current(o, sec_hash(d, sid)) else ("(opis nieaktualny)" if o else "(brak opisu)")
            rng = arts[0] if len(arts) == 1 else f"{arts[0]}…{arts[-1]}"
            where = sec_title(secs, sid) if s["poziom"] == 1 else " › ".join(
                sec_title(secs, p) for p in [x for x in (s["rodzic"],) if x] + [sid])
            L.append(f"- **{sid}** — {where} · {rng} ({len(arts)}) · {opis}")
    return "\n".join(L) + "\n"


def todo(slug):
    folder = DATA_DIR / slug
    d = json.loads((folder / "_dane.json").read_text("utf-8"))
    opisy = load_opisy(folder)
    need = [a["id"] for a in d["articles"] if not current(opisy.get(a["id"]), a["hash"])]
    need_s = []
    if d["meta"]["sekcje"] and d["meta"]["liczba_artykulow"] > LARGE:
        need_s = [f"sekcja:{s['id']}" for s in d["meta"]["sekcje"]
                  if any(s["id"] in a["sciezka"] for a in d["articles"])
                  and not current(opisy.get(f"sekcja:{s['id']}"), sec_hash(d, s["id"]))]
    print(f"Do opisania: artykuły {len(need)}/{len(d['articles'])}"
          + (f", sekcje {len(need_s)}" if d["meta"]["sekcje"] and d["meta"]["liczba_artykulow"] > LARGE else ""))
    if need:
        print("  artykuły: " + ", ".join(need))
    if need_s:
        print("  sekcje: " + ", ".join(need_s))
    if need or need_s:
        print('Zapisz opisy jako {"art-1": "opis", "sekcja:dzial-i": "opis"} i uruchom: --set-opisy SLUG plik.json')


def set_opisy(slug, path):
    """Wczytuje {klucz: opis}; zapisuje z hashem treści (unieważnia się przy zmianie tekstu)."""
    folder = DATA_DIR / slug
    d = json.loads((folder / "_dane.json").read_text("utf-8"))
    hashes = {a["id"]: a["hash"] for a in d["articles"]}
    for s in d["meta"]["sekcje"]:
        hashes[f"sekcja:{s['id']}"] = sec_hash(d, s["id"])
    new = json.loads(Path(path).read_text("utf-8"))
    unknown = [i for i in new if i not in hashes]
    if unknown:
        raise ImportError_(f"Nieznane klucze w pliku opisów: {unknown}")
    opisy = load_opisy(folder)
    for i, opis in new.items():
        opisy[i] = {"hash": hashes[i], "opis": opis.strip()}
    (folder / "opisy.json").write_text(json.dumps(opisy, ensure_ascii=False, indent=1), "utf-8")
    rebuild(slug)
    todo(slug)


def rebuild(slug):
    folder = DATA_DIR / slug
    d = json.loads((folder / "_dane.json").read_text("utf-8"))
    (folder / "index.md").write_text(build_index(d, load_opisy(folder)), "utf-8", newline="\n")
    print("index.md przebudowany")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--eli", help="np. DU/2019/848")
    ap.add_argument("--slug")
    ap.add_argument("--zrodlo", choices=["auto", "html", "pdf"], default="auto")
    ap.add_argument("--porownaj", metavar="ELI", help="tekst HTML do kontroli porównawczej (np. DU/2024/572)")
    ap.add_argument("--rebuild", metavar="SLUG")
    ap.add_argument("--todo", metavar="SLUG")
    ap.add_argument("--set-opisy", nargs=2, metavar=("SLUG", "PLIK"))
    a = ap.parse_args()
    try:
        if a.set_opisy:
            set_opisy(*a.set_opisy)
        elif a.rebuild:
            rebuild(a.rebuild)
        elif a.todo:
            todo(a.todo)
        elif a.eli and a.slug:
            do_import(a.eli.strip("/"), a.slug, a.zrodlo, a.porownaj)
        else:
            ap.error("podaj --eli i --slug, albo --rebuild/--todo SLUG")
    except ImportError_ as e:
        print("BŁĄD IMPORTU: " + str(e), file=sys.stderr)
        sys.exit(1)

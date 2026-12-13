"""Parser tekstu HTML z ISAP (text.html) do wspólnego modelu."""
import re

from bs4 import BeautifulSoup, NavigableString, Tag

from model import (ImportError_, STRUCT_RE, SUPCH, article_md, canon, clean, make_section, to_sup, words)

KNOWN_UNITS = {"arti", "pass", "para", "pint", "lett", "none"}
STRUCT_UNITS = {"bran", "chpt", "schp"}


def classes(tag):
    return tag.get("class") or []


def unit_type(tag):
    for c in classes(tag):
        if c.startswith("unit_"):
            return c[5:]
    return None


def is_gloss(tag):
    return tag.name == "a" and "gloss-link" in classes(tag)


def inline(node, notes):
    out = []
    for ch in node.children:
        if isinstance(ch, NavigableString):
            out.append(str(ch))
        elif not isinstance(ch, Tag):
            continue
        elif is_gloss(ch):
            n = clean(ch.find("sup").get_text()).rstrip(")")
            notes[n] = clean(ch.find(class_="tooltip-text").get_text())
            out.append(f"[przypis {n}]")
        elif ch.name == "table":
            raise ImportError_("Tabela w treści artykułu: importer jej jeszcze nie obsługuje.")
        elif ch.name == "br":
            out.append(" ")
        elif ch.name == "sup":  # indeks górny w numeracji (Art. 39¹)
            out.append(to_sup(clean(ch.get_text())))
        else:
            out.append(inline(ch, notes))
    return "".join(out)


def is_text_div(tag):
    return tag.name == "div" and tag.get("data-template") == "xText"


def expand_quotes(el):
    """Spłaszcza ramkę cytatu (cite-box: nowy tekst wstawiany do innego aktu, w „…").
    Znaczniki cudzysłowu (qmark-*) są pomijane; treść zostaje w kolejności."""
    for ch in el.children:
        if not isinstance(ch, Tag):
            continue
        if "cite-box" in classes(ch):
            body = ch.find("div", class_="cite-body", recursive=False)
            if body is not None:
                yield from expand_quotes(body)
        elif any(c.startswith("qmark") for c in classes(ch)):
            continue
        else:
            yield ch


def enum_text(x, li, notes):
    """Tekst elementu wyliczenia z myślnikami. Punkty zagnieżdżone (unit_none, np. „a)”)
    mają etykietę w nagłówku h3 swojej jednostki; dołączamy ją, bo jest częścią tekstu."""
    label = ""
    p = x.parent
    while p is not None and p is not li:
        if unit_type(p) == "none":
            # etykieta należy tylko do pierwszego tekstu jednostki; dalsze teksty w niej
            # (np. wstawione „dla …” w innym wyliczeniu) są już bez etykiety
            h3 = p.find("h3", recursive=False)
            if h3 is not None and p.select_one("div[data-template=xText]") is x:
                label = clean(h3.get_text())
            break
        p = p.parent
    body = clean(inline(x, notes))
    return f"{label} {body}".strip() if label else body


def build_node(unit, notes, top=False):
    label = "" if top else clean(inline(unit.find("h3", recursive=False), notes))
    node = {"label": label, "items": []}
    inner = unit.find("div", class_="unit-inner", recursive=False)
    for ch in expand_quotes(inner):
        if is_text_div(ch):
            node["items"].append(("t", clean(inline(ch, notes))))
        elif ch.name == "ul" and "enum" in classes(ch):  # wyliczenie z myślnikami
            for li in ch.find_all("li", recursive=False):
                parts = [enum_text(x, li, notes) for x in li.select("div[data-template=xText]")]
                node["items"].append(("n", {"label": "-", "items": [("t", " ".join(p for p in parts if p))]}))
        elif ch.name == "div" and unit_type(ch) in KNOWN_UNITS:
            node["items"].append(("n", build_node(ch, notes)))
        elif ch.name == "div" and unit_type(ch):
            raise ImportError_(f"Nieznany typ jednostki: {unit_type(ch)} ({ch.get('id')})")
        else:
            raise ImportError_(f"Nieznany element w {unit.get('id')}: <{ch.name} class={classes(ch)}>")
    return node


def struct_heading(unit, notes):
    h3 = unit.find("h3", recursive=False)
    ps = h3.find_all("p")
    text = " ".join(clean(inline(p, notes)) for p in ps) if ps else clean(inline(h3, notes))
    text = clean(re.sub(r"\[przypis \d+\]", "", text))
    m = STRUCT_RE.match(text)
    if not m:
        raise ImportError_(f"Nie rozpoznano nagłówka sekcji: {text!r}")
    return m.group(1), m.group(2), m.group(3)


def parse_article(unit, path, sections):
    notes = {}
    label = re.sub(r"\[przypis \d+\]", "", clean(inline(unit.find("h3", recursive=False), notes)))
    m = re.match(rf"Art\.\s*(\d+[a-z]*[{SUPCH}]*)", label)
    if not m:
        raise ImportError_(f"Nie rozpoznano numeru artykułu: {label!r}")
    num = m.group(1)
    a = {"id": f"art-{canon(num)}", "num": num, "path": list(path), "notes": notes,
         "root": build_node(unit, notes, top=True)}
    md = article_md(a, sections)
    # kontrola wierności: słowa źródła == słowa wyniku
    src = BeautifulSoup(str(unit), "html.parser")
    for g in src.find_all(is_gloss):
        g.decompose()
    for s in src.find_all("sup"):  # indeks górny sklejamy z numerem: 39<sup>1</sup> -> 391
        s.unwrap()
    src.smooth()
    src_words = words(src.get_text(" "))
    out_words = words(label + " " + a["body"])
    if src_words != out_words:
        diff = (src_words - out_words) + (out_words - src_words)
        raise ImportError_(f"Art. {num}: treść różni się od źródła: {dict(diff)}")
    return a


def walk(el, path, sections, arts):
    for ch in el.find_all("div", recursive=False):
        t = unit_type(ch)
        if t == "arti":
            arts.append(parse_article(ch, path, sections))
        elif t in STRUCT_UNITS:
            notes = {}
            word, num, title = struct_heading(ch, notes)
            sid = make_section(word, num, title, path[-1] if path else None, sections)
            sections[sid]["przypisy"] = notes
            inner = ch.find("div", class_="unit-inner", recursive=False)
            walk(inner, path + [sid], sections, arts)
        elif t:
            raise ImportError_(f"Nieobsługiwany typ jednostki na poziomie struktury: {t} ({ch.get('id')})")
        else:
            walk(ch, path, sections, arts)


def parse_html(html):
    soup = BeautifulSoup(html, "html.parser")
    parts = soup.select("section[id^=part_]")
    counts = [(len(p.select("div.unit_arti")), p) for p in parts]
    n, part = max(counts, key=lambda x: x[0])
    if n == 0:
        raise ImportError_("Nie znaleziono artykułów w tekście.")
    skipped = []
    for c, p in counts:
        if p is not part:
            h = clean(p.find("h2").get_text()) if p.find("h2") else p.get("id")
            note = " (w ISAP tylko skan/PDF: „patrz oryginał”)" if "patrz oryginał" in clean(p.get_text()) else ""
            skipped.append(f"{h[:160]}{note}")
    sections, arts = {}, []
    walk(part, [], sections, arts)
    for a in arts:
        if a["path"]:
            sections[a["path"][-1]]["artykuly"].append(a["id"])
    title_notes = {}
    h2 = part.find("h2")
    if h2:
        inline(h2, title_notes)
    return {"articles": arts, "sections": sections, "skipped": skipped, "title_notes": title_notes, "uwagi": []}

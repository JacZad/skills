"""Parser PDF-a z ISAP (tekst jednolity bez wersji HTML) do wspólnego modelu.

Wymaga PyMuPDF (pip install pymupdf). Opiera się na układzie oficjalnych PDF-ów Dziennika Ustaw:
tekst 10 pt, przypisy 6 pt na dole strony, indeksy przypisów jako przypisy górne, nagłówki
artykułów pogrubione. Czego nie jest pewien, zapisuje w „uwagach” zamiast zgadywać po cichu.
"""
import re

from model import (FROM_SUP, ImportError_, STRUCT_RE, SUPCH, canon, clean, make_section, to_sup)

RANK = {"par": 1, "ust": 1, "pkt": 2, "lit": 3, "tir": 4, "tab": 5}
HEADER_RE = re.compile(r"^Dziennik Ustaw\s*–\s*\d+\s*–\s*Poz\.\s*\d+$")
MARK = r"(?P<mk>(?:\[przypis \d+\])*)"
N = rf"\d+[a-z]{{0,2}}[{SUPCH}]*"
ART_RANGE_RE = re.compile(r"^Art\.\s*(?P<lo>\d+)\s*[–\-]\s*(?P<hi>\d+)\.\s*(?P<rest>.*)$")
ART_RE_ = re.compile(rf"^Art\.\s*(?P<num>\d+[a-z]*[{SUPCH}]*)\.{MARK}\s*(?P<rest>.*)$")
PAR_RE = re.compile(rf"^§\s*(?P<num>{N})\.{MARK}\s*(?P<rest>.*)$")
PKT_RANGE_RE = re.compile(rf"^(?P<a>\d+)\s*[–\-]\s*(?P<b>\d+)\){MARK}\s*(?P<rest>.*)$")
PKT_RE = re.compile(rf"^(?P<num>{N})\){MARK}\s*(?P<rest>.*)$")
LIT_RE = re.compile(rf"^(?P<num>[a-z]{{1,2}})\){MARK}\s*(?P<rest>.*)$")
UST_RE = re.compile(rf"^(?P<num>{N})\.{MARK}\s+(?P<rest>.*)$")
TIR_RE = re.compile(r"^[–\-]\s+(?P<rest>.*)$")
HYPHENS = "-‐‑"


def split_num(num):
    """(liczba, litery, indeks górny jako liczba) do sprawdzania kolejności numeracji."""
    m = re.match(rf"(\d+)([a-z]*)([{SUPCH}]*)", num)
    return int(m.group(1)), m.group(2), int(m.group(3).translate(FROM_SUP) or 0)


# ---------- wiersze ----------

def page_rows(page):
    lines = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            parts, notes_idx = [], []
            first = None
            for sp in l["spans"]:
                t = sp["text"]
                if not t.strip():
                    parts.append(t)
                    continue
                if first is None:
                    first = sp
                if (sp["flags"] & 1) and sp["size"] < 8 and re.fullmatch(r"\d+\)", t.strip()):
                    parts.append(f"[przypis {t.strip()[:-1]}]")
                    notes_idx.append(t.strip()[:-1])
                elif (sp["flags"] & 1) and sp["size"] < 8 and re.fullmatch(r"\[?\d+[a-z]*\]?", t.strip()):
                    # indeks górny w numeracji (Art. 39¹); nowsze PDF-y zapisują go jako „[1]”
                    m_ = re.fullmatch(r"\[?(\d+)([a-z]*)\]?", t.strip())
                    parts.append(to_sup(m_.group(1)) + m_.group(2))  # litera nie ma indeksu górnego: 18³a
                else:
                    parts.append(t)
            text = clean("".join(parts))
            if not text or first is None:
                continue
            lines.append({"x0": l["bbox"][0], "y0": l["bbox"][1], "size": first["size"],
                          "bold": bool(first["flags"] & 16), "text": text, "marks": notes_idx})
    lines.sort(key=lambda x: x["y0"])
    rows, cur = [], None
    for ln in lines:
        if cur is not None and abs(ln["y0"] - cur["y0"]) <= 2.5:
            cur["items"].append(ln)
        else:
            cur = {"y0": ln["y0"], "items": [ln]}
            rows.append(cur)
    out = []
    for r in rows:
        its = sorted(r["items"], key=lambda x: x["x0"])
        out.append({"y0": r["y0"], "x0": its[0]["x0"], "size": its[0]["size"], "bold": its[0]["bold"],
                    "text": clean(" ".join(i["text"] for i in its)),
                    "marks": [m for i in its for m in i["marks"]]})
    return out


def join_rows(rows, vocab, uncertain, where):
    """Skleja wiersze; łączy wyrazy przeniesione dywizem (wg słownika z tekstu wzorcowego, jeśli jest)."""
    acc = ""
    for r in rows:
        if not acc:
            acc = r
            continue
        m = re.search(rf"([^\W\d_]+)[{HYPHENS}]$", acc)
        nxt = re.match(r"[^\W\d_]+", r)
        if m and nxt and r[0].islower():
            before, after = m.group(1), nxt.group(0)
            joined, hyph = (before + after).lower(), (before + "-" + after).lower()
            if vocab is not None and joined in vocab:
                keep = False
            elif vocab is not None and hyph in vocab:
                keep = True
            else:
                keep = len(before) < 2
                uncertain.append(f"{where}: „{before}-{after}” -> {'z dywizem' if keep else 'razem'} (brak potwierdzenia w słowniku)")
            acc = acc[:-1] + r if not keep else acc + r
        elif re.search(r"\d-$", acc) and r[:1].isdigit():  # zakres liczbowy przeniesiony dywizem
            acc = acc + r
        else:
            acc = acc + " " + r
    return split_nie(acc, vocab, uncertain, where)


def split_nie(text, vocab, uncertain, where):
    """PDF-y ISAP gubią spację po „nie” („niepóźniej” zamiast „nie później”) – w warstwie tekstu nie ma
    nawet odstępu między glifami. Rozdziela tylko, gdy wzorzec zawiera frazę „nie X”, a nie zna formy łącznej."""
    if vocab is None:
        return text

    def fix(m):
        w, rest = m.group(0), m.group(0)[3:]
        if w.lower() in vocab or f"nie {rest.lower()}" not in vocab:
            return w
        uncertain.append(f"{where}: „{w}” -> „{w[:3]} {rest}” (brak spacji w PDF)")
        return f"{w[:3]} {rest}"
    return re.sub(r"\b[Nn]ie[^\W\d_]{3,}", fix, text)


# ---------- stan parsowania ----------

def new_node(kind, label, row_text):
    return {"kind": kind, "label": label, "rows": [row_text] if row_text else [], "kids": [], "last": {}}


def table_md(tab, page):
    """Tabela z PDF jako tabela Markdown. Tekst komórki czytany z jej obszaru (zachowuje indeksy dolne
    we wzorach, np. „Af,C”); komórka scalona z sąsiednią jest oznaczona „(scalona)”."""
    import fitz
    rows = []
    for r in tab.rows:
        rows.append(["(scalona)" if c is None else
                     clean(page.get_text("text", clip=fitz.Rect(c))).replace("|", "\\|") for c in r.cells])
    if not rows:
        return ""
    n = max(len(r) for r in rows)
    rows = [r + [""] * (n - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * n]
    out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(out)


def finalize(node, vocab, unc, where):
    items = [("tab", node["table"])] if node.get("table") else []
    txt = join_rows(node["rows"], vocab, unc, where)
    if txt:
        items.append(("t", txt))
    for k in node["kids"]:
        items.append(("n", finalize(k, vocab, unc, where)))
    return {"label": node["label"], "items": items}


def plausible(kind, num, parent):
    last = parent["last"].get(kind)
    if kind == "lit":
        if last is None:
            return num == "a"
        return len(num) == len(last) and ord(num[-1]) == ord(last[-1]) + 1
    n, suf, sup = split_num(num)
    if last is None:
        return n == 1 and suf == "" and sup == 0
    ln, ls, lsup = last
    return (n == ln + 1 and suf == "" and sup == 0) or (n == ln and (suf, sup) > (ls, lsup))


def _mark_version(root, notes):
    """Oznacza wersję przypisem, jak w HTML: „[przypis N] treść”."""
    mark = " ".join(f"[przypis {n}]" for n in notes)
    if not mark:
        return
    items = root["items"]
    if items and items[0][0] == "t":
        items[0] = ("t", f"{mark} {items[0][1]}")
    else:
        items.insert(0, ("t", mark))


def merge_dual_versions(arts, sections, uwagi):
    """W PDF artykuł z dwiema wersjami (obecną „do wejścia w życie zmiany” i przyszłą) ma dwa nagłówki
    „Art. N.”. Scala je w jeden artykuł z obiema wersjami oznaczonymi przypisami, tak jak w HTML."""
    out = []
    for a in arts:
        prev = out[-1] if out else None
        if prev and prev["id"] == a["id"] and any(
                re.search(r"obowiązuje do wejścia w życie", t, re.I) for t in prev["notes"].values()):
            if not prev.get("_dual"):
                _mark_version(prev["root"], prev["notes"])
                prev["_dual"] = True
            _mark_version(a["root"], a["notes"])
            prev["root"]["items"].extend(a["root"]["items"])
            prev["notes"].update(a["notes"])
            if a["path"]:
                lst = sections[a["path"][-1]]["artykuly"]
                lst.reverse(); lst.remove(a["id"]); lst.reverse()
            uwagi.append(f"{a['id']}: dwie wersje (obecna i po zmianie) scalone w jeden artykuł")
            continue
        out.append(a)
    for a in out:
        a.pop("_dual", None)
    return out


def parse_pdf(data, vocab=None, own_title=None):
    try:
        import fitz
    except ImportError:
        raise ImportError_("Brak pakietu PyMuPDF: python -m pip install pymupdf")
    doc = fitz.open(stream=data, filetype="pdf")
    unc, uwagi = [], []
    all_rows, started = [], False
    foot_global = {}  # numeracja przypisów jest globalna: odwołanie może wracać do treści z wcześniejszej strony
    find_tables = hasattr(fitz.Page, "find_tables")
    unit = "art"
    pages = [[r for r in page_rows(page) if not HEADER_RE.match(r["text"])] for page in doc]
    if vocab is None:
        # bez tekstu wzorcowego: słownik z wyrazów, które w tym samym PDF stoją w całości wewnątrz wiersza
        vocab = set()
        for prow in pages:
            for r in prow:
                ws = re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", r["text"].lower())
                vocab.update(ws[1:-1])
        uwagi.append("dywizy: brak tekstu wzorcowego, słownik zbudowany z samego PDF")
    for pn, page in enumerate(doc):
        rows = pages[pn]
        # przypisy: od pierwszego wiersza 6 pt zaczynającego się od „N)” do końca strony
        # (przypisy pod tabelą też są drobne, ale po nich wraca zwykły tekst — te zostają w treści)
        # i numerowane od 1, a przypis strony ma numer przywołany na tej stronie)
        last_big = max((i for i, r in enumerate(rows) if r["size"] > 9.5), default=-1)
        page_marks = {m for r in rows for m in r["marks"]}
        cut = next((i for i, r in enumerate(rows) if i > last_big and r["size"] <= 6.1
                    and (m_ := re.match(r"^(\d+)\)", r["text"])) and m_.group(1) in page_marks), None)
        foot_rows = rows[cut:] if cut is not None else []
        rows = rows[:cut] if cut is not None else rows
        foot, cur = {}, None
        for r in foot_rows:
            m = re.match(r"^(\d+)\)\s*(.*)$", r["text"])
            if m and r["size"] <= 6.1:
                cur = m.group(1)
                foot[cur] = [m.group(2)]
            elif cur:
                foot[cur].append(r["text"])
        foot = {k: join_rows(v, vocab, unc, f"przypis {k} (s. {pn + 1})") for k, v in foot.items()}
        foot_global.update(foot)
        if find_tables:
            for tb in page.find_tables().tables:
                y0, y1 = tb.bbox[1] - 1, tb.bbox[3] + 1
                rows = [r for r in rows if not y0 <= r["y0"] <= y1]
                rows.append({"y0": tb.bbox[1], "x0": tb.bbox[0], "size": 10, "bold": False, "text": "",
                             "marks": [], "table": table_md(tb, doc[pn])})
            rows.sort(key=lambda r: r["y0"])
        for r in rows:
            r["page"] = pn + 1
            r["foot"] = {m: foot.get(m) or foot_global.get(m, "") for m in r["marks"]}
            if any(not r["foot"][m] for m in r["marks"]):
                uwagi.append(f"s. {pn + 1}: przypis {r['marks']} bez treści w całym dokumencie")
        for r in rows:
            if not started:
                if r["bold"] and r["text"].startswith(("USTAWA", "ROZPORZĄDZENIE")):
                    started = True
                    unit = "par" if r["text"].startswith("ROZPORZĄDZENIE") else "art"
                continue
            all_rows.append(r)
    if not started:
        raise ImportError_("Nie znaleziono początku tekstu aktu w PDF (wiersz „USTAWA” albo „ROZPORZĄDZENIE”).")
    skipped = []
    for i, r in enumerate(all_rows):  # załączniki (tabele, wzory, rysunki) nie trafiają do bazy
        if re.match(r"^Załączniki do (rozporządzenia|ustawy)", r["text"]):
            n = len({m for x in all_rows[i:] for m in re.findall(r"^Załącznik nr (\d+)", x["text"])})
            skipped.append(f"Załączniki ({n}) od s. {r['page']}: w ISAP tylko jako PDF, nie zaimportowano")
            all_rows = all_rows[:i]
            break
    top_re = PAR_RE if unit == "par" else ART_RE_

    sections, arts = {}, []
    path, cur_art, pending = [], None, None

    def close_article():
        nonlocal cur_art
        if cur_art:
            where = ("§ " if unit == "par" else "art. ") + cur_art["num"]
            cur_art["root"] = finalize(cur_art["stack"][0], vocab, unc, where)
            del cur_art["stack"]
            arts.append(cur_art)
            cur_art = None

    def start_unit(kind, label, rest, num_token=None):
        stack = cur_art["stack"]
        rank = RANK[kind]
        while len(stack) > 1 and RANK.get(stack[-1]["kind"], 0) >= rank:
            stack.pop()
        node = new_node(kind, label, rest)
        stack[-1]["kids"].append(node)
        stack.append(node)
        return node

    def try_marker(t):
        """Zwraca (kind, label, rest, num) lub None — z kontrolą kolejności numeracji."""
        stack = cur_art["stack"]
        m = PAR_RE.match(t) if unit == "art" else None
        if m:
            return "par", f"§ {m['num']}.{m['mk']}", m["rest"], m["num"]
        m = PKT_RANGE_RE.match(t)
        if m:
            return "pkt", f"{m['a']}-{m['b']}){m['mk']}", m["rest"], ("range", int(m["b"]))
        m = PKT_RE.match(t)
        if m:
            return "pkt", f"{m['num']}){m['mk']}", m["rest"], m["num"]
        m = LIT_RE.match(t)
        if m:
            return "lit", f"{m['num']}){m['mk']}", m["rest"], m["num"]
        m = UST_RE.match(t)
        if m:
            return "ust", f"{m['num']}.{m['mk']}", m["rest"], m["num"]
        m = TIR_RE.match(t)
        if m and any(RANK.get(n["kind"], 0) >= 2 for n in stack):
            return "tir", "–", m["rest"], None
        return None

    def consume(t, row):
        """Przetwarza tekst wiersza: znaczniki jednostek na początku albo kontynuacja."""
        while t:
            mk = try_marker(t)
            if mk:
                kind, label, rest, num = mk
                stack = cur_art["stack"]
                rank = RANK[kind]
                parent = stack[0]
                for nd in stack:
                    if RANK.get(nd["kind"], 0) < rank:
                        parent = nd
                ok = True
                if kind != "tir":
                    if isinstance(num, tuple):
                        ok = True
                    else:
                        ok = plausible(kind, num, parent)
                if ok:
                    node = start_unit(kind, label, "")
                    if kind == "lit":
                        parent["last"][kind] = num
                    elif isinstance(num, tuple):
                        parent["last"][kind] = (num[1], "", 0)
                    elif kind != "tir":
                        parent["last"][kind] = split_num(num)
                    t = rest
                    if t:
                        # po znaczniku może być kolejny (np. „Art. 2a. § 1. …”, „1) a) …” rzadko)
                        nxt = try_marker(t)
                        if nxt and RANK[nxt[0]] > RANK[kind]:
                            continue
                        node["rows"].append(t)
                        t = ""
                    continue
                uwagi.append(f"s. {row['page']}: odrzucono znacznik „{t[:25]}” (zła kolejność numeracji), potraktowano jako ciąg dalszy")
            cur_art["stack"][-1]["rows"].append(t)
            t = ""

    for row in all_rows:
        if row.get("table") is not None:
            if cur_art is None:
                uwagi.append(f"s. {row['page']}: tabela poza jednostką pominięta")
                continue
            stack = cur_art["stack"]
            while len(stack) > 1 and stack[-1]["kind"] == "tab":
                stack.pop()
            node = new_node("tab", "", "")
            node["table"] = row["table"]
            stack[-1]["kids"].append(node)
            stack.append(node)
            continue
        t = row["text"]
        ts = re.sub(r"(?:\[przypis \d+\])+$", "", t)  # „DZIAŁ XIA[przypis 73]”: dział dodany nowelizacją
        mstruct = STRUCT_RE.match(ts) if not row["bold"] and re.fullmatch(r"(Dział|DZIAŁ|Rozdział|Oddział)\s+\S+", ts) else None
        if mstruct:
            close_article()
            word, num = mstruct.group(1), mstruct.group(2)
            mnum = re.fullmatch(r"([IVXLC]+)([ABDEFGH])", num)
            if mnum:  # w PDF wersalikami: „XIA” to „XIa”
                num = mnum.group(1) + mnum.group(2).lower()
            level = {"dział": 1, "rozdział": 2, "oddział": 3}[word.lower()]
            path = [p for p in path if sections[p]["poziom"] < level]
            sid = make_section(word, num, "", path[-1] if path else None, sections)
            if row["foot"]:
                sections[sid]["przypisy"] = dict(row["foot"])
            path.append(sid)
            pending = sid
            continue
        if pending and row["x0"] > 60 and not top_re.match(t) and not ART_RANGE_RE.match(t) and (
                row["bold"] or t.startswith("(uchyl")):  # tytuł działu; „DZIAŁ V (uchylony)” nie jest pogrubiony
            s = sections[pending]
            s["tytul"] = (s["tytul"] + " " + re.sub(r"\[przypis \d+\]", "", t)).strip()
            s["przypisy"].update(row["foot"])
            continue
        pending = None
        mr = ART_RANGE_RE.match(t) if row["bold"] else None
        if mr:  # zwinięty zakres uchylonych artykułów, np. „Art. 164–179. (uchylone)”
            close_article()
            root = new_node("art", "", mr["rest"])
            cur_art = {"id": f"art-{mr['lo']}", "num": f"{mr['lo']}–{mr['hi']}", "path": list(path), "notes": {},
                       "stack": [root], "page": row["page"], "zakres": [int(mr["lo"]), int(mr["hi"])]}
            if path:
                sections[path[-1]]["artykuly"].append(cur_art["id"])
            close_article()
            continue
        ma = top_re.match(t) if row["bold"] else None
        if ma:
            close_article()
            root = new_node("art", "", "")
            cur_art = {"id": f"{unit}-{canon(ma['num'])}", "num": ma["num"], "path": list(path), "notes": {},
                       "stack": [root], "page": row["page"], "jednostka": unit}
            if path:
                sections[path[-1]]["artykuly"].append(cur_art["id"])
            cur_art["notes"].update(row["foot"])
            consume(ma["rest"], row)
            continue
        if cur_art is None:
            if sections:  # przed pierwszym działem są tylko tytuł i data ustawy
                uwagi.append(f"s. {row['page']}: wiersz poza artykułem pominięty: {t[:60]}")
            continue
        cur_art["notes"].update(row["foot"])
        if cur_art["stack"][-1]["kind"] == "tab" and row["size"] < 9.5:
            cur_art["stack"][-1]["rows"].append(t)  # legenda i przypisy tabeli: bez szukania znaczników
            continue
        consume(t, row)
    close_article()
    arts = merge_dual_versions(arts, sections, uwagi)
    uniq = sorted(set(unc))
    uwagi += [f"dywiz: {u}" for u in uniq]
    return {"articles": arts, "sections": sections, "skipped": skipped, "title_notes": {}, "uwagi": uwagi}

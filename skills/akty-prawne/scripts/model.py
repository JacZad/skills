"""Wspólny model aktu: drzewo jednostek, renderowanie do Markdown, odwołania."""
import hashlib
import re
from collections import Counter

INDENT = "  "
MAX_RANGE = 6  # zakresy odwołań dłuższe niż tyle artykułów nie są wczytywane automatycznie


class ImportError_(Exception):
    pass


def clean(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ").replace("\xad", "").replace("\ufeff", "")).strip()


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


SUPCH = "⁰¹²³⁴⁵⁶⁷⁸⁹"  # indeksy górne w numeracji (Art. 39¹)
TO_SUP = str.maketrans("0123456789", SUPCH)
FROM_SUP = str.maketrans(SUPCH, "0123456789")


def to_sup(s):
    return s.translate(TO_SUP)


def canon(num):
    """Numer jednostki do identyfikatora: 39¹ -> 39-1, 5a -> 5a."""
    return re.sub(f"[{SUPCH}]+", lambda m: "-" + m.group(0).translate(FROM_SUP), num)


def words(s):
    s = re.sub(r"\[przypis \d+\]", "", s.lower().translate(FROM_SUP))
    return Counter(re.findall(r"\w+", s))


def word_list(s):
    return re.findall(r"\w+", re.sub(r"\[przypis \d+\]", "", s.lower().translate(FROM_SUP)))


def slug_of(label):
    s = label.lower().translate(str.maketrans("ąćęłńóśźż", "acelnoszz"))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ---------- drzewo jednostek ----------
# węzeł: {"label": str, "items": [("t", tekst) | ("n", węzeł)]}

def render(node, depth, out, top=False):
    ind = INDENT * depth
    label = node["label"]
    first = not top
    for kind, val in node["items"]:
        if kind == "tab":
            out.extend([""] + val.splitlines() + [""])  # tabela Markdown bez wcięcia
            continue
        if kind == "t":
            if not val:
                continue
            if first:
                out.append(f"{ind}{label} {val}")
                first = False
            else:
                out.append(f"{ind}{INDENT if label else ''}{val}")
        else:
            if first:
                out.append(f"{ind}{label}")
                first = False
            render(val, depth + (0 if top else 1), out)
    if first and not top:
        out.append(f"{ind}{label}")


def article_md(a, sections):
    """Uzupełnia a['body'] i a['md'] na podstawie drzewa."""
    lines = []
    render(a["root"], 0, lines, top=True)
    a["body"] = "\n".join(lines)
    md = f"## {'§' if a.get('jednostka') == 'par' else 'Art.'} {a['num']}\n\n"
    if a["path"]:
        md += "Położenie: " + " › ".join(
            f"{sections[s]['label']}" + (f" {sections[s]['tytul']}" if sections[s]["tytul"] else "")
            for s in a["path"]) + "\n\n"
    md += a["body"] + "\n"
    if a["notes"]:
        md += "\n" + "\n".join(f"> [przypis {n}] {t}" for n, t in a["notes"].items()) + "\n"
    a["md"] = md
    return md


# ---------- sekcje (działy, rozdziały) ----------
STRUCT_RE = re.compile(r"^(Dział|DZIAŁ|Rozdział|ROZDZIAŁ|Oddział|ODDZIAŁ|Tytuł|TYTUŁ)\s+([IVXLC]+[A-Za-z]?|\d+[a-z]?)\b\s*(.*)$")
LEVEL = {"dział": 1, "tytuł": 1, "rozdział": 2, "oddział": 3}


def make_section(label_word, num, title, parent_id, registry):
    word = label_word.capitalize() if label_word.isupper() else label_word
    label = f"{word} {num}"
    sid = slug_of(label)
    if parent_id:
        sid = f"{parent_id}-{sid}"
    if sid in registry:
        raise ImportError_(f"Powtórzona sekcja {sid}")
    registry[sid] = {"id": sid, "label": label, "tytul": clean(title), "poziom": LEVEL[word.lower()],
                     "rodzic": parent_id, "artykuly": [], "przypisy": {}}
    return sid


# ---------- odwołania ----------
NUM = rf"\d+[a-z]{{0,3}}[{SUPCH}]*"
RNG = rf"{NUM}(?:\s*[–\-]\s*{NUM})?"
ART_RE = re.compile(rf"\b[Aa]rts?\.\s*(?P<l>{RNG}(?:\s*(?:,|i|oraz|lub|albo)\s*{RNG})*)")
SUB_RE = re.compile(
    r"^(?:\s*(?:,|i|oraz|lub|albo)?\s*(?:ust\.|ustęp\w*|pkt|lit\.|zdani\w+|§)\s*(?!arts?\b)[\w\-–]+"
    r"(?:\s*(?:,|i|oraz|lub|albo)\s*(?!arts?\b)[\w\-–]+)*)+")
CHAIN_RE = re.compile(rf"^\s*(?:,|i|oraz|lub|albo)\s*arts?\.\s*{RNG}(?:\s*(?:,|i|oraz|lub|albo)\s*{RNG})*")
EXT_RE = re.compile(
    r"^\s*,?\s*(?P<self>niniejszej\s+|niniejszego\s+|tej\s+)?(?P<k>ustawy|rozporządzenia|dyrektywy|kodeksu|konstytucji|decyzji|traktatu)\b(?P<rest>.{0,60})",
    re.I | re.S)
AMEND_RE = re.compile(r"^(?:\d+\.\s*)?(?:W|w|Do)\s+(?:ustawie|rozporządzeniu|[Kk]odeksie)")
OTHER_CODE = {"cywilnego", "pracy", "karnego", "rodzinnego", "postępowania", "spółek", "morskiego", "wykroczeń",
              "wyborczego", "drogowego", "skarbowego", "handlowego", "karnego"}


def key(tok):
    m = re.match(r"(\d+)([a-z]*)(?:-(\d+))?", canon(tok))
    return int(m.group(1)), m.group(2), int(m.group(3) or 0)


def own_code_rest(title):
    """Dla aktu o tytule „… Kodeks X” zwraca „X” (do rozpoznawania odwołań do samego siebie)."""
    m = re.search(r"Kodeks\s+(.+?)\.?$", title)
    return clean(m.group(1)).lower() if m else None


PAR_REF_RE = re.compile(rf"§§?\s*(?P<l>{RNG}(?:\s*(?:,|i|oraz|lub|albo)\s*{RNG})*)")
SUB_NOPAR_RE = re.compile(
    r"^(?:\s*(?:,|i|oraz|lub|albo)?\s*(?:ust\.|ustęp\w*|pkt|lit\.|zdani\w+)\s*(?!arts?\b)[\w\-–]+"
    r"(?:\s*(?:,|i|oraz|lub|albo)\s*(?!arts?\b)[\w\-–]+)*)+")
CHAIN_PAR_RE = re.compile(rf"^\s*(?:,|i|oraz|lub|albo)\s*§§?\s*{RNG}(?:\s*(?:,|i|oraz|lub|albo)\s*{RNG})*")


def extract_refs(body, ids, own_rest=None, collapsed=(), unit="art"):
    """Zwraca (wewnętrzne_id, zewnętrzne_opisy, nierozwiązane, długie_zakresy).
    collapsed: [(od, do, id)] — zwinięte zakresy uchylonych artykułów („Art. 164–179. (uchylone)”).
    unit: "art" (ustawa) albo "par" (rozporządzenie: wewnętrzne są „§ N”, a „art. N” wskazuje inny akt)."""
    amend = bool(AMEND_RE.match(body))
    internal, external, missing, ranges = [], [], [], []
    if unit == "par":
        specs = [(PAR_REF_RE, SUB_NOPAR_RE, CHAIN_PAR_RE, "par", False, "§"),
                 (ART_RE, SUB_RE, CHAIN_RE, "art", True, "art.")]
    else:
        specs = [(ART_RE, SUB_RE, CHAIN_RE, "art", False, "art.")]
    for rx, sub_re, chain_re, prefix, force_ext, word in specs:
        for m in rx.finditer(body):
            rest = body[m.end(): m.end() + 300]
            sm = sub_re.match(rest)
            tail = rest[sm.end():] if sm else rest
            while True:  # „art. 29 ust. 4a, art. 29a ust. 1 i art. 98 ust. 1 tej ustawy”: wspólne określenie aktu
                cm = chain_re.match(tail)
                if not cm:
                    break
                tail = tail[cm.end():]
                sm2 = sub_re.match(tail)
                if sm2:
                    tail = tail[sm2.end():]
            em = EXT_RE.match(tail)
            is_self = bool(em and em.group("self"))
            if is_self and em.group("self").strip().lower() == "tej":
                # „tej ustawy” po wcześniej wymienionej w tym samym ustępie ustawie z dnia … dotyczy tamtego aktu
                line = body[body.rfind("\n", 0, m.start()) + 1: m.start()]
                if re.search(r"ustawy z dnia|rozporządzenia", line):
                    is_self = False
            if em and own_rest and em.group("k").lower() == "kodeksu" and not is_self:
                nxt = clean(em.group("rest")).lower()
                if nxt.startswith(own_rest):
                    is_self = True
                else:
                    w = re.match(r"\w+", nxt)
                    if not (w and w.group(0) in OTHER_CODE):
                        is_self = True
            toks = re.split(r"\s*(?:,|\bi\b|\boraz\b|\blub\b|\balbo\b)\s*", m.group("l"))
            is_ext = force_ext or (bool(em) and not is_self) or (amend and not is_self)
            if is_ext:
                ref_text = clean(body[m.start(): m.end() + (sm.end() if sm else 0)])
                snip = re.match(r"\s*,?\s*ustawy z dnia [^,;()\n]{5,120}", tail)
                what = clean(snip.group(0)).lstrip(", ") if snip else re.split(r"[;\n]", tail.strip())[0][:70]
                if em and em.group("self") and em.group("self").strip().lower() == "tej":
                    line = body[body.rfind("\n", 0, m.start()) + 1: m.start()]
                    acts = re.findall(r"ustawy z dnia [^,;()\n]{5,120}", line)
                    if acts:
                        what = clean(acts[-1]) + " (dalej: „tej ustawy”)"
                external.append(f"{ref_text} {what}".strip())
                continue
            own = [i for i in ids if i.startswith(prefix + "-")]
            for t in toks:
                r = re.split(r"\s*[–\-]\s*", t)
                if len(r) == 2:
                    lo, hi = key(r[0]), key(r[1])
                    hit = [i for i in own if lo <= key(i[len(prefix) + 1:]) <= hi]
                    if len(hit) > MAX_RANGE:
                        ranges.append(f"{word} {t}")
                    else:
                        internal += hit
                    if not hit:
                        missing.append(t)
                else:
                    tid = f"{prefix}-{canon(r[0])}"
                    if tid not in ids:
                        n = key(r[0])
                        tid = next((cid for lo, hi, cid in collapsed if lo <= n[0] <= hi and n[1:] == ("", 0)), tid)
                    (internal if tid in ids else missing).append(tid if tid in ids else r[0])
    seen, uniq = set(), []
    for i in internal:
        if i not in seen:
            seen.add(i)
            uniq.append(i)
    return uniq, sorted(set(external)), sorted(set(missing)), sorted(set(ranges))

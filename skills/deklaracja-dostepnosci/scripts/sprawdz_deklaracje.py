# /// script
# requires-python = ">=3.10"
# ///
"""Sprawdza formę deklaracji dostępności w pliku HTML (Warunki techniczne 2.0).

Użycie:
    uv run scripts/sprawdz_deklaracje.py deklaracja.html

Kod wyjścia 1 oznacza błędy. Skrypt nie ocenia prawdziwości treści
ani dostępności całej strony.
"""

from __future__ import annotations

import datetime as dt
import difflib
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

PUSTE = set("area base br col embed hr img input link meta source track wbr".split())
MIESIACE = ("stycznia lutego marca kwietnia maja czerwca lipca sierpnia "
            "września października listopada grudnia").split()
WYMAGANE_ID = ("wstep podmiot zakres url data-publikacja data-aktualizacja status kontakt "
               "email telefon procedura data-sporzadzenie architektura komunikacja").split()
INNE_ID = ("ocena data-przeglad aplikacje architektura-url").split()
USTAWA = "o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych"
STATUS = re.compile(
    r"^Ta (strona internetowa|aplikacja mobilna) jest "
    r"(?:(?P<pelna>w pełni zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r\. "
    + USTAWA + r"\.)"
    r"|(?P<czesciowa>częściowo zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r\. "
    + USTAWA + r" z powodu (?:niezgodności i wyłączeń|niezgodności|wyłączeń) wymienionych poniżej\.)"
    r"|(?P<niezgodna>niezgodna z załącznikiem do ustawy z dnia 4 kwietnia 2019 r\. "
    + USTAWA + r" z powodu (?:niezgodności i wyłączeń|niezgodności|wyłączeń) wymienionych poniżej\.))$"
)
GRUPY = ("Niezgodność z załącznikiem", "Treści nieobjęte przepisami", "Nadmierne koszty")


def norm(tekst: str) -> str:
    return " ".join(tekst.split())


class Wezel:
    def __init__(self, tag: str, atrybuty: dict):
        self.tag, self.atr, self.dzieci = tag, atrybuty, []

    def tekst(self) -> str:
        return "".join(d if isinstance(d, str) else d.tekst() for d in self.dzieci)

    def wszystkie(self):
        yield self
        for d in self.dzieci:
            if isinstance(d, Wezel):
                yield from d.wszystkie()


class Drzewo(HTMLParser):
    def __init__(self):
        super().__init__()
        self.korzen = Wezel("", {})
        self.stos = [self.korzen]

    def handle_starttag(self, tag, attrs):
        w = Wezel(tag, {k: v or "" for k, v in attrs})
        self.stos[-1].dzieci.append(w)
        if tag not in PUSTE:
            self.stos.append(w)

    def handle_startendtag(self, tag, attrs):
        self.stos[-1].dzieci.append(Wezel(tag, {k: v or "" for k, v in attrs}))

    def handle_endtag(self, tag):
        for i in range(len(self.stos) - 1, 0, -1):
            if self.stos[i].tag == tag:
                del self.stos[i:]
                return

    def handle_data(self, data):
        if self.stos[-1].tag not in ("script", "style"):
            self.stos[-1].dzieci.append(data)


def ukryty(w: Wezel) -> bool:
    styl = w.atr.get("style", "").replace(" ", "").lower()
    return "hidden" in w.atr or w.atr.get("aria-hidden", "").lower() == "true" or "display:none" in styl


def usun_ukryte(w: Wezel) -> int:
    """Usuwa z drzewa ukryte elementy; zwraca ich liczbę."""
    ile = 0
    widoczne = []
    for d in w.dzieci:
        if isinstance(d, Wezel) and ukryty(d):
            ile += 1
            continue
        if isinstance(d, Wezel):
            ile += usun_ukryte(d)
        widoczne.append(d)
    w.dzieci = widoczne
    return ile


def roznica(jest: str, ma_byc: str) -> str:
    """Opisuje różnice słowo po słowie, najwyżej trzy."""
    a, b = jest.split(), ma_byc.split()
    opisy = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        x, y = " ".join(a[i1:i2]), " ".join(b[j1:j2])
        if op == "replace":
            opisy.append(f"'{x}' zamiast '{y}'")
        elif op == "delete":
            opisy.append(f"zbędne '{x}'")
        elif op == "insert":
            opisy.append(f"brak '{y}'")
    reszta = f" (i {len(opisy) - 3} więcej)" if len(opisy) > 3 else ""
    return "; ".join(opisy[:3]) + reszta


def oczekiwany_status(tekst: str, powod: str) -> str:
    zakres = "aplikacja mobilna" if "aplikacja mobilna" in tekst else "strona internetowa"
    if "w pełni" in tekst:
        return (f"Ta {zakres} jest w pełni zgodna z załącznikiem do ustawy o dostępności cyfrowej "
                f"z dnia 4 kwietnia 2019 r. {USTAWA}.")
    if "częściowo" in tekst:
        return (f"Ta {zakres} jest częściowo zgodna z załącznikiem do ustawy o dostępności cyfrowej "
                f"z dnia 4 kwietnia 2019 r. {USTAWA} z powodu {powod} wymienionych poniżej.")
    return (f"Ta {zakres} jest niezgodna z załącznikiem do ustawy z dnia 4 kwietnia 2019 r. "
            f"{USTAWA} z powodu {powod} wymienionych poniżej.")


def data_z_tekstu(tekst: str) -> dt.date | None:
    m = re.search(r"\b(\d{1,2}) (" + "|".join(MIESIACE) + r") (\d{4})\b", norm(tekst))
    if not m:
        return None
    try:
        return dt.date(int(m[3]), MIESIACE.index(m[2]) + 1, int(m[1]))
    except ValueError:
        return None


def sprawdz(html: str, dzis: dt.date) -> tuple[list[str], list[str]]:
    p = Drzewo()
    p.feed(html)
    p.close()
    ukryte = usun_ukryte(p.korzen)
    wezly = list(p.korzen.wszystkie())
    bledy: list[str] = []
    uwagi: list[str] = []
    if ukryte:
        uwagi.append(f"pominięto ukryte elementy (hidden, aria-hidden, display:none): {ukryte}")

    licznik = Counter(w.atr["id"] for w in wezly if w.atr.get("id", "").startswith("a11y-"))
    po_id: dict[str, Wezel] = {}
    for w in wezly:
        if w.atr.get("id", "").startswith("a11y-"):
            po_id.setdefault(w.atr["id"], w)  # przy duplikacie oceniamy pierwsze wystąpienie
    for nazwa in WYMAGANE_ID:
        if f"a11y-{nazwa}" not in po_id:
            bledy.append(f"brak identyfikatora a11y-{nazwa}")
    znane = {f"a11y-{n}" for n in WYMAGANE_ID + INNE_ID}
    for ident, ile in licznik.items():
        if ile > 1:
            bledy.append(f"identyfikator {ident} użyty {ile} razy")
        if ident not in znane:
            uwagi.append(f"identyfikator {ident} spoza tabeli (literówka?)")

    naglowki = [(int(w.tag[1]), norm(w.tekst())) for w in wezly if re.fullmatch(r"h[1-6]", w.tag)]
    start = next((i for i, (_, t) in enumerate(naglowki) if t == "Deklaracja dostępności"), None)
    if start is None:
        bledy.append("brak nagłówka o treści dokładnie 'Deklaracja dostępności'")
        poziom, dalsze = 1, naglowki
    else:
        poziom, dalsze = naglowki[start][0], naglowki[start + 1:]
        if poziom > 2:
            bledy.append(f"tytuł deklaracji to h{poziom}, dozwolone h1 lub h2")

    def znajdz(*warianty: str):
        for i, (lvl, t) in enumerate(dalsze):
            if re.sub(r"\s*-\s*", "-", t) in warianty:
                return i, lvl, t
        return None

    def wymagaj(przesuniecie: int, *warianty: str):
        trafienie = znajdz(*warianty)
        if not trafienie:
            bledy.append(f"brak nagłówka '{warianty[0]}'")
            return None
        i, lvl, t = trafienie
        if lvl != poziom + przesuniecie:
            bledy.append(f"nagłówek '{t}' to h{lvl}, powinien być h{poziom + przesuniecie}: tytuł deklaracji "
                         f"jest w h{poziom}, a to nagłówek {przesuniecie + 1}. poziomu struktury")
        if t not in warianty:
            uwagi.append(f"nagłówek '{t}': zalecana pisownia '{warianty[0]}'")
        return i

    status = po_id.get("a11y-status")
    stan = None
    if status:
        m = STATUS.match(norm(status.tekst()))
        if m:
            stan = m.lastgroup


    kolejnosc = [wymagaj(1, "Stan dostępności cyfrowej")]
    niedostepne = znajdz("Niedostępne treści")
    grupy = [(g, znajdz(g)) for g in GRUPY]
    if stan in ("czesciowa", "niezgodna"):
        kolejnosc.append(wymagaj(1, "Niedostępne treści"))
        if not any(t for _, t in grupy):
            bledy.append("sekcja 'Niedostępne treści' nie ma żadnej z grup: " + ", ".join(GRUPY))
    elif stan == "pelna":
        obecne_sekcje = ["Niedostępne treści"] if niedostepne else []
        obecne_sekcje += [g for g, t in grupy if t]
        if obecne_sekcje:
            bledy.append("stan 'w pełni zgodna', a są sekcje: " + ", ".join(obecne_sekcje))
    jest_niezgodnosc = bool(grupy[0][1])
    jest_wylaczenie = bool(grupy[1][1] or grupy[2][1])
    if stan in ("czesciowa", "niezgodna") and (jest_niezgodnosc or jest_wylaczenie):
        oczekiwany = " i ".join(x for x, jest in (("niezgodności", jest_niezgodnosc),
                                                  ("wyłączeń", jest_wylaczenie)) if jest)
        podany = re.search(r"z powodu (.+) wymienionych poniżej", norm(status.tekst()))[1]
        if podany != oczekiwany:
            bledy.append(f"a11y-status: powód '{podany}' nie odpowiada grupom niedostępnych treści, "
                         f"powinno być '{oczekiwany}'")
    if status and stan is None:
        powod = " i ".join(x for x, jest in (("niezgodności", jest_niezgodnosc),
                                             ("wyłączeń", jest_wylaczenie)) if jest) or "niezgodności"
        tekst = norm(status.tekst())
        bledy.append("a11y-status: treść nie odpowiada obowiązkowemu wzorcowi: "
                     + roznica(tekst, oczekiwany_status(tekst, powod)))
    pozycje = [wymagaj(2, g) for g, t in grupy if t]
    if pozycje != sorted(pozycje):
        uwagi.append("grupy niedostępnych treści są w innej kolejności niż w tabeli struktury")
    if znajdz("Nadmierne koszty") and "a11y-ocena" not in po_id:
        bledy.append("nadmierne koszty bez wyników oceny lub linku (a11y-ocena), art. 8 ust. 3-4")

    kolejnosc.append(wymagaj(1, "Przygotowanie deklaracji dostępności",
                             "Przygotowanie deklaracji dostępności i jej aktualizacja"))
    for tytul in ("Udogodnienia, ograniczenia i inne informacje", "Skróty klawiszowe"):
        if znajdz(tytul):
            kolejnosc.append(wymagaj(1, tytul))
    kolejnosc.append(wymagaj(1, "Informacje zwrotne i dane kontaktowe"))
    skargi = znajdz("Obsługa wniosków i skarg związanych z dostępnością")
    if skargi and skargi[1] == poziom + 2:
        uwagi.append("'Obsługa wniosków i skarg' jest podsekcją 'Informacji zwrotnych': to dozwolone, "
                     "tak układa ją wzorzec kodu w Warunkach technicznych; nic nie trzeba zmieniać")
        kolejnosc.append(skargi[0])
    else:
        kolejnosc.append(wymagaj(1, "Obsługa wniosków i skarg związanych z dostępnością"))
    kolejnosc.append(wymagaj(1, "Pozostałe informacje"))
    if znajdz("Aplikacje mobilne"):
        kolejnosc.append(wymagaj(2, "Aplikacje mobilne"))
        if "a11y-aplikacje" not in po_id:
            bledy.append("sekcja 'Aplikacje mobilne' bez identyfikatora a11y-aplikacje")
    kolejnosc.append(wymagaj(2, "Dostępność architektoniczna"))
    kolejnosc.append(wymagaj(2, "Dostępność komunikacyjno-informacyjna"))
    obecne = [i for i in kolejnosc if i is not None]
    if obecne != sorted(obecne):
        bledy.append("sekcje są w innej kolejności niż w tabeli struktury")

    wstep = po_id.get("a11y-wstep")
    if wstep and not re.search(r"zobowiązuje się zapewnić dostępność swojej (strony internetowej|aplikacji mobilnej) "
                               r"zgodnie z ustawą z dnia 4 kwietnia 2019 r\. " + USTAWA, norm(wstep.tekst())):
        tekst = norm(wstep.tekst())
        koniec = tekst.find("publicznych.")
        if koniec != -1:  # dalsze zdania oświadczenia są dozwolone
            tekst = tekst[:koniec + len("publicznych.")]
        podmiot = norm(po_id["a11y-podmiot"].tekst()) if "a11y-podmiot" in po_id else "[podmiot]"
        zakres = "aplikacji mobilnej" if "aplikacji mobilnej" in tekst else "strony internetowej"
        wzor = (f"{podmiot} zobowiązuje się zapewnić dostępność swojej {zakres} zgodnie z ustawą "
                f"z dnia 4 kwietnia 2019 r. {USTAWA}.")
        bledy.append("a11y-wstep: oświadczenie wstępne nie odpowiada obowiązkowemu wzorcowi: "
                     + roznica(tekst, wzor))

    daty = {}
    for nazwa in ("data-publikacja", "data-aktualizacja", "data-sporzadzenie", "data-przeglad"):
        w = po_id.get(f"a11y-{nazwa}")
        if not w:
            continue
        if w.tag != "time":
            bledy.append(f"a11y-{nazwa}: identyfikator musi być na znaczniku time, jest na {w.tag}")
        iso = w.atr.get("datetime", "")
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", iso):
                raise ValueError
            d = dt.date.fromisoformat(iso)
        except ValueError:
            bledy.append(f"a11y-{nazwa}: datetime='{iso}' nie jest datą RRRR-MM-DD")
            d = data_z_tekstu(w.tekst())  # CMS często gubi znacznik; termin i tak sprawdzamy
            if d:
                daty[nazwa] = d
            elif nazwa in ("data-sporzadzenie", "data-przeglad"):
                bledy.append(f"a11y-{nazwa}: nie można odczytać daty, sprawdź ręcznie termin 31 marca")
            continue
        daty[nazwa] = d
        widoczna = f"{d.day} {MIESIACE[d.month - 1]} {d.year}"
        if not re.fullmatch(re.escape(widoczna) + r"( r\.| roku\.?)?", norm(w.tekst())):
            tekst = norm(w.tekst())
            z_tekstu = data_z_tekstu(tekst)
            if z_tekstu is None:
                bledy.append(f"a11y-{nazwa}: widoczna data '{tekst}' jest niepełna lub w złym formacie, "
                             f"powinno być '{widoczna} r.' (zgodnie z datetime='{iso}')")
            else:
                bledy.append(f"a11y-{nazwa}: widoczna data '{tekst}' różni się od datetime='{iso}'; "
                             f"ustal, która jest prawdziwa, i popraw drugą")
        if d > dzis:
            bledy.append(f"a11y-{nazwa}: data z przyszłości")
    ostatni = daty.get("data-przeglad") or daty.get("data-sporzadzenie")
    termin = dzis.year if dzis > dt.date(dzis.year, 3, 31) else dzis.year - 1
    if ostatni and ostatni.year < termin:
        bledy.append(f"brak przeglądu przed terminem 31 marca {termin} r. (art. 11)")

    for ident, schemat in (("a11y-url", r"https?://"), ("a11y-email", r"mailto:.+@"),
                           ("a11y-architektura-url", r"https?://")):
        w = po_id.get(ident)
        if w and not re.match(schemat, w.atr.get("href", "")):
            bledy.append(f"{ident}: brak poprawnego atrybutu href")
    tel = po_id.get("a11y-telefon")
    if tel and len(re.sub(r"\D", "", tel.tekst())) < 9:
        bledy.append("a11y-telefon: brak numeru telefonu")

    if not any(re.match(r"https?://(www\.|bip\.)?(b)?rpo\.gov\.pl", w.atr.get("href", ""))
               for w in wezly if w.tag == "a"):
        bledy.append("brak linku do strony Rzecznika Praw Obywatelskich (art. 10 ust. 4 pkt 10)")
    calosc = norm(p.korzen.tekst())
    if not re.search(r"\b7 dni\b", calosc):
        bledy.append("brak terminu 7 dni na zapewnienie dostępności (art. 18 ust. 3)")
    if not re.search(r"\b(2|dwa|dwóch) miesi", calosc):
        bledy.append("brak maksymalnego terminu 2 miesięcy (art. 18 ust. 4)")
    for ident in ("a11y-architektura", "a11y-komunikacja"):
        w = po_id.get(ident)
        if w and not any(norm(d if isinstance(d, str) else d.tekst()) for d in w.dzieci
                         if not (isinstance(d, Wezel) and re.fullmatch(r"h[1-6]", d.tag))):
            bledy.append(f"{ident}: sekcja ma tylko nagłówek, bez treści (sprawdź, czy CMS nie zamknął "
                         f"sekcji przed tekstem)")
    rodzic = {id(d): w for w in wezly for d in w.dzieci if isinstance(d, Wezel)}
    architektura, komunikacja = po_id.get("a11y-architektura"), po_id.get("a11y-komunikacja")
    poza = ""
    if architektura and komunikacja and rodzic.get(id(architektura)) is rodzic.get(id(komunikacja)):
        dzieci = rodzic[id(architektura)].dzieci
        i, j = dzieci.index(architektura), dzieci.index(komunikacja)
        poza = norm("".join(d if isinstance(d, str) else d.tekst() for d in dzieci[i + 1:j]))
        if poza:
            uwagi.append(f"między sekcjami a11y-architektura i a11y-komunikacja jest tekst poza nimi: "
                         f"'{poza[:80]}…'; przenieś go do właściwej sekcji")
    if komunikacja and "migow" not in komunikacja.tekst():
        if "migow" in poza:
            bledy.append("a11y-komunikacja: informacja o tłumaczu języka migowego jest poza sekcją; przenieś ją do środka")
        else:
            uwagi.append("a11y-komunikacja: brak informacji o tłumaczu języka migowego "
                         "lub link wymaga ręcznego sprawdzenia")
    if "UZUPEŁNIJ" in calosc.upper():
        bledy.append("w treści zostały pola UZUPEŁNIJ")
    return bledy, uwagi


def main() -> int:
    for strumien in (sys.stdout, sys.stderr):
        strumien.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print("Użycie: uv run scripts/sprawdz_deklaracje.py deklaracja.html", file=sys.stderr)
        return 1
    try:
        html = Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"Nie można odczytać pliku (wymagane UTF-8): {exc}", file=sys.stderr)
        return 1
    bledy, uwagi = sprawdz(html, dt.date.today())
    for b in bledy:
        print(f"błąd: {b}")
    for u in uwagi:
        print(f"uwaga: {u}")
    print(f"\nBłędy: {len(bledy)}, uwagi: {len(uwagi)}")
    return 1 if bledy else 0


if __name__ == "__main__":
    sys.exit(main())

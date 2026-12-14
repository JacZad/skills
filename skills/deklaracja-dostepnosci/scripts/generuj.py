# /// script
# requires-python = ">=3.10"
# dependencies = ["jinja2>=3.1", "pyyaml>=6"]
# ///
"""Generuje deklarację dostępności (fragment HTML) z danych w YAML lub JSON.

Użycie:
    uv run scripts/generuj.py dane.yaml [-o deklaracja.html] [--pelna-strona]
    python scripts/generuj.py dane.json ...    (bez uv; wymaga Jinja2, a dla YAML także PyYAML)

Kod wyjścia 1 oznacza błędy w danych; nic nie jest wtedy zapisywane.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

try:
    from jinja2 import Environment, FileSystemLoader, StrictUndefined
    from markupsafe import escape
except ImportError:
    sys.exit("Brak pakietu Jinja2. Uruchom przez 'uv run' albo zainstaluj: pip install jinja2. "
             "Bez dostępu do pakietów zastosuj tryb bez generatora z SKILL.md.")

ASSETS = Path(__file__).resolve().parent.parent / "assets"
MIESIACE = ("stycznia lutego marca kwietnia maja czerwca lipca sierpnia "
            "września października listopada grudnia").split()

# Opis dozwolonych kluczy: str = tekst, date = data, [x] = lista, dict = mapa.
# Klucz zakończony "?" jest opcjonalny.
LINK = {"tytul": str, "url": str}
SCHEMAT = {
    "typ": str,
    "poziom_tytulu?": int,
    "podmiot": str,
    "adres": {"nazwa": str, "url": str},
    "daty": {"publikacja": dt.date, "aktualizacja": dt.date,
             "sporzadzenie": dt.date, "przeglad?": dt.date},
    "stan": str,
    "niedostepne?": {
        "niezgodnosci?": [{"opis": str, "adres?": str, "alternatywa?": str}],
        "wylaczenia?": [{"opis": str, "podstawa": str}],
        "nadmierne_koszty?": {"elementy": [str],
                              "ocena": {"tytul?": str, "url?": str, "tekst?": str}},
    },
    "ocena": {"opis": str, "raport?": LINK, "potwierdzona?": bool},
    "udogodnienia?": [{"tytul": str, "tekst": str}],
    "skroty?": [str],
    "kontakt": {"do_kogo": str, "email": str, "telefon": str},
    "skargi": {"adresat": str, "adres": str, "email": str},
    "aplikacje?": [{"nazwa": str, "url": str, "deklaracja_url": str}],
    "architektura": {"siedziba": str, "opis?": [str], "link?": LINK},
    "komunikacja": {"tlumacz": str, "inne?": [str], "link?": LINK},
}


def sprawdz(wartosc, wzor, sciezka: str, bledy: list[str]):
    """Sprawdza typy i klucze; zwraca dane z uzupełnionymi brakującymi opcjami."""
    if isinstance(wzor, dict):
        if not isinstance(wartosc, dict):
            bledy.append(f"{sciezka}: oczekiwana mapa klucz: wartość")
            return wartosc
        znane = {k.rstrip("?") for k in wzor}
        for k in wartosc:
            if k not in znane:
                bledy.append(f"{sciezka}.{k}: nieznane pole (literówka? w zapisie {{...}} "
                             "wartość z przecinkiem ujmij w cudzysłów)")
        wynik = {}
        for klucz, podwzor in wzor.items():
            k = klucz.rstrip("?")
            v = wartosc.get(k)
            if v is None or v == "" or v == [] or v == {}:
                if not klucz.endswith("?"):
                    bledy.append(f"{sciezka}.{k}: pole wymagane")
                wynik[k] = [] if isinstance(podwzor, list) else None
            else:
                wynik[k] = sprawdz(v, podwzor, f"{sciezka}.{k}", bledy)
        return wynik
    if isinstance(wzor, list):
        if not isinstance(wartosc, list):
            bledy.append(f"{sciezka}: oczekiwana lista")
            return []
        return [sprawdz(v, wzor[0], f"{sciezka}[{i}]", bledy) for i, v in enumerate(wartosc)]
    if isinstance(wartosc, str) and "UZUPEŁNIJ" in wartosc.upper():
        bledy.append(f"{sciezka}: {wartosc}")
        return wartosc
    if type(wartosc) is not wzor:
        nazwy = {str: "tekst", int: "liczba", bool: "true albo false", dt.date: "data RRRR-MM-DD bez cudzysłowu"}
        bledy.append(f"{sciezka}: oczekiwany typ: {nazwy[wzor]}")
        return wartosc
    klucz = sciezka.rsplit(".", 1)[-1]
    if klucz in ("url", "deklaracja_url") or (klucz == "adres" and ".niezgodnosci[" in sciezka):
        if not re.match(r"https?://\S+$", wartosc):
            bledy.append(f"{sciezka}: adres musi zaczynać się od http:// lub https://")
    if klucz == "email" and not re.match(r"[^@\s]+@[^@\s]+\.[^@\s]+$", wartosc):
        bledy.append(f"{sciezka}: niepoprawny adres e-mail")
    if klucz == "telefon" and len(re.sub(r"\D", "", wartosc)) < 9:
        bledy.append(f"{sciezka}: numer telefonu ma mniej niż 9 cyfr")
    return wartosc


def reguly(d: dict, dzis: dt.date) -> tuple[list[str], list[str]]:
    """Reguły merytoryczne. Wywoływać dopiero po poprawnym sprawdzeniu typów."""
    bledy: list[str] = []
    uwagi: list[str] = []
    if d["typ"] not in ("strona", "aplikacja"):
        bledy.append("typ: dozwolone 'strona' albo 'aplikacja'")
    if d["poziom_tytulu"] not in (None, 1, 2):
        bledy.append("poziom_tytulu: dozwolone 1 albo 2")
    if d["stan"] not in ("pelna", "czesciowa", "niezgodna"):
        bledy.append("stan: dozwolone 'pelna', 'czesciowa' albo 'niezgodna'")

    n = d["niedostepne"] or {}
    niezg, wyl, nk = n.get("niezgodnosci"), n.get("wylaczenia"), n.get("nadmierne_koszty")
    if d["stan"] == "pelna" and (niezg or wyl or nk):
        bledy.append("stan 'pelna' wyklucza sekcję niedostepne: są niedostępne treści, więc wybierz inny stan")
    if d["stan"] == "czesciowa" and not (niezg or wyl or nk):
        bledy.append("stan 'czesciowa' wymaga listy niedostępnych treści (niedostepne)")
    if d["stan"] == "niezgodna" and not niezg:
        bledy.append("stan 'niezgodna' wymaga niedostepne.niezgodnosci")
    if nk:
        o = nk["ocena"]
        if bool(o["url"]) == bool(o["tekst"]):
            bledy.append("niedostepne.nadmierne_koszty.ocena: podaj url z tytułem albo tekst z wynikami oceny")
        elif o["url"] and not o["tytul"]:
            bledy.append("niedostepne.nadmierne_koszty.ocena.tytul: pole wymagane razem z url")
    for i, e in enumerate(niezg or []):
        if not e["adres"]:
            uwagi.append(f"niedostepne.niezgodnosci[{i}]: brak adresu podstrony z błędem")
        if not e["alternatywa"]:
            uwagi.append(f"niedostepne.niezgodnosci[{i}]: brak obejścia lub alternatywnego dostępu; "
                         "sprawdź, czy istnieje, a jeśli nie, napisz w opisie, jak uzyskać tę treść inaczej")

    daty = d["daty"]
    for nazwa, data in daty.items():
        if data and data > dzis:
            bledy.append(f"daty.{nazwa}: data z przyszłości")
    if daty["aktualizacja"] < daty["publikacja"]:
        bledy.append("daty.aktualizacja: wcześniejsza niż publikacja (bez aktualizacji powtórz datę publikacji)")
    if daty["przeglad"] and daty["przeglad"] < daty["sporzadzenie"]:
        bledy.append("daty.przeglad: wcześniejsza niż sporządzenie deklaracji")
    ostatni_termin = dzis.year if dzis > dt.date(dzis.year, 3, 31) else dzis.year - 1
    if (daty["przeglad"] or daty["sporzadzenie"]).year < ostatni_termin:
        bledy.append(f"daty.przeglad: brak przeglądu deklaracji przed terminem 31 marca {ostatni_termin} r.; "
                     "wykonaj przegląd i wpisz jego datę")

    if d["typ"] == "aplikacja" and d["aplikacje"]:
        bledy.append("aplikacje: sekcja występuje tylko w deklaracji strony internetowej")
    if not (d["architektura"]["opis"] or d["architektura"]["link"]):
        bledy.append("architektura: podaj opis albo link")
    if d["stan"] == "pelna" and not (d["ocena"]["raport"] or d["ocena"]["potwierdzona"]):
        bledy.append("stan 'pelna' wymaga ocena.raport albo ocena.potwierdzona: true "
                     "(użytkownik potwierdził, że ocenę faktycznie wykonano)")
    if not d["ocena"]["raport"]:
        uwagi.append("ocena.raport: brak linku do raportu lub oświadczenia, będącego podstawą deklaracji")
    return bledy, uwagi


def wczytaj(plik: Path):
    tekst = plik.read_text(encoding="utf-8-sig")
    if plik.suffix.lower() != ".json":
        try:
            import yaml
        except ImportError:
            raise ValueError("brak pakietu PyYAML; zainstaluj go albo podaj dane w pliku .json")
        try:
            return yaml.safe_load(tekst)
        except yaml.YAMLError as exc:
            raise ValueError(f"niepoprawny YAML: {exc}")
    dane = json.loads(tekst)
    # JSON nie ma typu daty: zamień napisy RRRR-MM-DD w sekcji daty.
    if isinstance(dane, dict) and isinstance(dane.get("daty"), dict):
        for k, v in dane["daty"].items():
            if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
                dane["daty"][k] = dt.date.fromisoformat(v)
    return dane


def data_pl(d: dt.date) -> str:
    return f"{d.day} {MIESIACE[d.month - 1]} {d.year} r."


def tel(numer: str) -> str:
    cyfry = re.sub(r"\D", "", numer)
    if numer.strip().startswith("+"):
        return "+" + cyfry
    return "+48" + cyfry if len(cyfry) == 9 else cyfry


def renderuj(d: dict) -> str:
    env = Environment(loader=FileSystemLoader(ASSETS), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    env.filters.update(data_pl=data_pl, tel=tel)
    n = d["niedostepne"] or {"niezgodnosci": [], "wylaczenia": [], "nadmierne_koszty": None}
    powody = []
    if n["niezgodnosci"]:
        powody.append("niezgodności")
    if n["wylaczenia"] or n["nadmierne_koszty"]:
        powody.append("wyłączeń")
    kontekst = {**d, "niedostepne": n, "powod": " i ".join(powody),
                "poziom_tytulu": d["poziom_tytulu"] or 1}
    return env.get_template("deklaracja.html.j2").render(kontekst).strip() + "\n"


def main() -> int:
    for strumien in (sys.stdout, sys.stderr):
        strumien.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Generuje deklarację dostępności z pliku YAML lub JSON.")
    ap.add_argument("dane", type=Path)
    ap.add_argument("-o", "--wynik", type=Path, help="plik wynikowy (domyślnie standardowe wyjście)")
    ap.add_argument("--pelna-strona", action="store_true", help="cały dokument HTML zamiast fragmentu")
    args = ap.parse_args()

    try:
        surowe = wczytaj(args.dane)
    except (OSError, ValueError) as exc:
        print(f"Nie można odczytać {args.dane}: {exc}", file=sys.stderr)
        return 1

    bledy: list[str] = []
    uwagi: list[str] = []
    dane = sprawdz(surowe, SCHEMAT, "dane", bledy)
    if not bledy:
        bledy, uwagi = reguly(dane, dt.date.today())
    for u in uwagi:
        print(f"uwaga: {u}", file=sys.stderr)
    if bledy:
        for b in bledy:
            print(f"błąd: {b}", file=sys.stderr)
        return 1

    html = renderuj(dane)
    if args.pelna_strona:
        tytul = escape(f"Deklaracja dostępności - {dane['podmiot']}")
        html = ('<!DOCTYPE html>\n<html lang="pl">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f"<title>{tytul}</title>\n</head>\n<body>\n<main>\n{html}</main>\n</body>\n</html>\n")
    if args.wynik:
        args.wynik.write_text(html, encoding="utf-8", newline="\n")
        print(f"Zapisano {args.wynik}", file=sys.stderr)
    else:
        sys.stdout.write(html)
    return 0


if __name__ == "__main__":
    sys.exit(main())

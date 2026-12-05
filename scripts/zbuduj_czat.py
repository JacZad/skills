# /// script
# requires-python = ">=3.10"
# dependencies = ["jinja2>=3.1"]
# ///
"""Buduje wzorce bez składni szablonu i samodzielny plik dla czatu.

Użycie:
    uv run scripts/zbuduj_czat.py            # zapisuje pliki
    uv run scripts/zbuduj_czat.py --sprawdz  # kod 1, gdy pliki są nieaktualne

Źródła: szablon Jinja, references/warunki.md i references/architektura-komunikacja.md w skillu deklaracja-dostepnosci
oraz wszystkie pliki skilla nadmierne-koszty.
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills" / "deklaracja-dostepnosci"

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("generuj", SKILL / "scripts" / "generuj.py")
gen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gen)

DATY = {"publikacja": "PUBLIKACJI", "aktualizacja": "AKTUALIZACJI",
        "sporzadzenie": "SPORZĄDZENIA", "przeglad": "PRZEGLĄDU"}
TELEFON = "999999999"


def dane(typ: str, stan: str) -> dict:
    """Dane z polami [W NAWIASACH] zamiast wartości, ze wszystkimi sekcjami."""
    strona = typ == "strona"
    url = "https://[ADRES]"
    return {
        "typ": typ, "poziom_tytulu": 1, "stan": stan, "podmiot": "[NAZWA PODMIOTU]",
        "adres": {"url": url, "nazwa": "[ADRES STRONY]" if strona else "[NAZWA APLIKACJI] w wersji [NUMER]"},
        "daty": {k: dt.date(1901 + i, 1, 1) for i, k in enumerate(DATY)},
        "niedostepne": None if stan == "pelna" else {
            "niezgodnosci": [{"opis": "[ELEMENT I PROBLEM PROSTYM JĘZYKIEM]",
                              "adres": "https://[ADRES PODSTRONY Z BŁĘDEM]",
                              "alternatywa": "[ALTERNATYWNY SPOSÓB DOSTĘPU]"}],
            "wylaczenia": [{"opis": "[ELEMENT NIEOBJĘTY PRZEPISAMI]", "podstawa": "art. 3 ust. 2 pkt [NUMER]"}],
            "nadmierne_koszty": {"elementy": ["[ELEMENT WYŁĄCZONY Z POWODU NADMIERNYCH KOSZTÓW]"],
                                 "ocena": {"url": "https://[ADRES WYNIKÓW OCENY]", "tytul": "[TYTUŁ OCENY]", "tekst": None}},
        },
        "ocena": {"opis": "[JAK I PRZEZ KOGO OCENIONO DOSTĘPNOŚĆ]",
                  "raport": {"url": "https://[ADRES RAPORTU]", "tytul": "[TYTUŁ RAPORTU]"}},
        "udogodnienia": [{"tytul": "[TYTUŁ INFORMACJI]", "tekst": "[TREŚĆ]"}],
        "skroty": ["[SKRÓT I JEGO DZIAŁANIE]"],
        "kontakt": {"do_kogo": "[IMIĘ I NAZWISKO LUB KOMÓRKA, W DOPEŁNIACZU]",
                    "email": "[E-MAIL]", "telefon": TELEFON},
        "skargi": {"adresat": "[ADRESAT SKARG]", "adres": "[ADRES POCZTOWY]", "email": "[E-MAIL DO SKARG]"},
        "aplikacje": [{"nazwa": "[NAZWA APLIKACJI]", "url": "https://[ADRES POBRANIA]",
                       "deklaracja_url": "https://[ADRES DEKLARACJI APLIKACJI]"}] if strona else [],
        "architektura": {"siedziba": "[NAZWA I ADRES SIEDZIBY]", "opis": ["[OPIS DOSTĘPNOŚCI BUDYNKU]"],
                         "link": {"url": "https://[ADRES OPISU BUDYNKU]", "tytul": "[TYTUŁ LINKU]"}},
        "komunikacja": {"tlumacz": "[CZY JEST TŁUMACZ JĘZYKA MIGOWEGO ONLINE I JAK SKORZYSTAĆ]",
                        "inne": ["[INNE INFORMACJE]"], "link": None},
    }


def wzor(typ: str) -> str:
    d = dane(typ, "czesciowa")
    html = gen.renderuj(d)
    for klucz, nazwa in DATY.items():
        data = d["daty"][klucz]
        html = html.replace(data.isoformat(), f"[DATA {nazwa} RRRR-MM-DD]")
        html = html.replace(gen.data_pl(data), f"[DATA {nazwa}, NP. 5 lutego 2020 r.]")
    html = html.replace(f"tel:{gen.tel(TELEFON)}", "tel:+48[9 CYFR]").replace(TELEFON, "[TELEFON]")
    return re.sub(r"\n{3,}", "\n\n", html)


def zdania_o_stanie() -> str:
    wiersze = []
    for typ in ("strona", "aplikacja"):
        for stan in ("pelna", "czesciowa", "niezgodna"):
            d = dane(typ, stan)
            html = gen.renderuj(d)
            zdanie = re.search(r'<p id="a11y-status">.*?</p>', html).group(0)
            zdanie = zdanie.replace("z powodu niezgodności i wyłączeń", "z powodu [POWÓD]")
            wiersze.append(f"{typ}, stan „{stan}”:\n{zdanie}")
    return "\n\n".join(wiersze)


def plik_czatu() -> str:
    warunki = (SKILL / "references" / "warunki.md").read_text(encoding="utf-8")
    warunki = warunki[warunki.index("## Struktura"):].replace("\n## ", "\n### ").replace("## ", "### ", 1)
    pytania = (SKILL / "references" / "architektura-komunikacja.md").read_text(encoding="utf-8")
    pytania = re.sub(r"^(#+) ", r"#\1 ", pytania, flags=re.M)
    return f"""<!-- Plik tworzony przez scripts/zbuduj_czat.py. Nie edytuj ręcznie. -->
# Deklaracja dostępności: instrukcja dla czatu

Samodzielna instrukcja dla modelu AI. Pomaga napisać, przejrzeć i sprawdzić deklarację dostępności polskiego podmiotu publicznego (ustawa z 4 kwietnia 2019 r., Warunki techniczne 2.0).

Licencja: CC BY-SA 4.0. Opracowanie: Jacek Zadrożny, 2026, na podstawie materiałów Ministerstwa Cyfryzacji z gov.pl (https://www.gov.pl/web/cyfryzacja/warunki-techniczne-publikacji-oraz-struktura-dokumentu-elektronicznego-deklaracji-dostepnosci), przerobionych na wzorce i skrót. Autor nie wymaga podawania autorstwa w deklaracjach utworzonych z pomocą tego pliku (w zakresie własnego wkładu).

## Jak masz pracować

Jeśli użytkownik tylko przesłał ten plik, przywitaj się jednym zdaniem i zapytaj, czego potrzebuje: nowej deklaracji, przeglądu rocznego czy sprawdzenia istniejącej.

### Zasady bezwzględne

1. Nie wymyślaj żadnych faktów. Brakującą wartość zostaw jako `UZUPEŁNIJ: czego brakuje` i wypisz braki pod wynikiem.
2. Nie ustalaj stanu zgodności bez oceny strony (samoocena, audyt, oświadczenie wykonawcy), nawet na prośbę.
3. Stan dotyczy załącznika do ustawy (oparty na WCAG 2.1 AA), nie WCAG 2.2.
4. Teksty z wzorca poza polami w nawiasach kwadratowych przepisuj znak po znaku. Nie poprawiaj stylu, nie skracaj, nie usuwaj atrybutów `id`.

### Nowa deklaracja

Pytaj zwykłym językiem, w jednej wiadomości najwyżej o jedną grupę:

1. Strona czy aplikacja; nazwa podmiotu; adres (aplikacja: nazwa, wersja, adres pobrania).
2. Data publikacji, ostatniej istotnej aktualizacji i sporządzenia deklaracji.
3. Jak oceniono dostępność, link do raportu, wykryte problemy (co, gdzie, jak obejść), wyłączenia, nadmierne koszty z wynikami oceny.
4. Kontakt w sprawie dostępności (osoba lub komórka, e-mail, telefon) i adresat skarg (nazwa, adres, e-mail).
5. Budynek siedziby i tłumacz języka migowego online. Tu pytaj po jednym pytaniu, według części „Pytania do sekcji o dostępności architektonicznej i komunikacyjno-informacyjnej”, punkt „F. Wywiad”.
6. Niestandardowe skróty klawiszowe, aplikacje mobilne, inne informacje.

Potem zaproponuj stan zgodności z uzasadnieniem i oddaj cały HTML w jednym bloku kodu.

### Wypełnianie wzorca

- Użyj wzorca dla strony albo aplikacji. Każde pole `[...]` zastąp danymi; elementy list i akapity powielaj według potrzeb.
- Zdanie o stanie weź z listy zdań poniżej. `[POWÓD]` to: „niezgodności”, „wyłączeń” (także nadmierne koszty) albo „niezgodności i wyłączeń”.
- Stan „pelna”: usuń całą sekcję „Niedostępne treści”. W pozostałych stanach usuń grupy bez pozycji.
- Usuń, gdy nie dotyczy: „Udogodnienia, ograniczenia i inne informacje”, „Skróty klawiszowe”, „Aplikacje mobilne”, datę przeglądu (gdy nie było przeglądu), linki do raportu i opisu budynku.
- Jeśli tytuł ma być `h2`, obniż o jeden poziom wszystkie nagłówki.
- W danych od użytkownika zamień `&`, `<`, `>` i `"` na encje HTML. Linki zaczynaj od `https://` lub `http://`.

### Przegląd roczny

Poproś o obecny kod HTML. Zapytaj o zmiany. Dodaj lub zmień datę ostatniego przeglądu (także gdy nic się nie zmieniło), datę sporządzenia zostaw. Ponownie ustal stan.

### Sprawdzenie istniejącej deklaracji

Poproś o kod źródłowy HTML. Mając sam tekst, oceń treść i napisz, że kodu nie sprawdzono. Sekcje o architekturze i komunikacji oceń według części „Pytania do sekcji…”. Zgłoś każdy błąd z poprawką.

### Kontrola przed oddaniem

Przejdź listę i pokaż użytkownikowi wynik:

- zdanie o stanie i oświadczenie wstępne zgodne z wzorcem co do słowa;
- obecne wymagane nagłówki i identyfikatory, żaden identyfikator się nie powtarza;
- stan nie jest sprzeczny z listą niedostępnych treści;
- daty: `datetime` w formacie RRRR-MM-DD zgodny z datą słowną;
- nadmierne koszty mają wyniki oceny;
- w kodzie nie zostały pola `[...]`; wszystkie `UZUPEŁNIJ` są wypisane.

Na końcu napisz, że to kontrola przez model, a nie automatyczna, więc człowiek powinien sprawdzić wynik przed publikacją. Przypomnij: link do deklaracji w nawigacji, następny przegląd do 31 marca.

## Zdania o stanie dostępności

```html
{zdania_o_stanie()}
```

## Wzorzec: strona internetowa

```html
{wzor("strona")}```

## Wzorzec: aplikacja mobilna

```html
{wzor("aplikacja")}```

## Warunki i podstawy prawne

{warunki}

{pytania}"""


def czat_koszty() -> str:
    """Plik czatu składany z SKILL.md, wzorca i referencji, bez osobnych instrukcji."""
    skill = REPO / "skills" / "nadmierne-koszty"
    tresc = (skill / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    podstawy = (skill / "references" / "podstawy.md").read_text(encoding="utf-8")
    wzorzec = (skill / "assets" / "wzor-oceny.html").read_text(encoding="utf-8")
    tresc = (tresc.replace("[podstawy](references/podstawy.md)", "część „Podstawy” niżej")
             .replace("[wzorzec](assets/wzor-oceny.html)", "wzorzec niżej"))
    return f"""<!-- Plik tworzony przez scripts/zbuduj_czat.py. Nie edytuj ręcznie. -->
Samodzielna instrukcja dla czatu AI. Jeśli użytkownik tylko ją przesłał, zapytaj, czy chce przygotować nową ocenę, czy sprawdzić istniejącą.

Licencja: CC BY-SA 4.0. Opracowanie: Jacek Zadrożny, 2026, na podstawie materiałów z gov.pl i przepisów wymienionych w części „Podstawy”. Autor nie wymaga podawania autorstwa w ocenach utworzonych z pomocą tego pliku (w zakresie własnego wkładu).

{tresc}

## Wzorzec dokumentu

```html
{wzorzec}```

## {podstawy.removeprefix("# ").replace(chr(10) + "## ", chr(10) + "### ")}"""


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    pliki = {
        SKILL / "assets" / "wzor-strona.html": wzor("strona"),
        SKILL / "assets" / "wzor-aplikacja.html": wzor("aplikacja"),
        REPO / "chat" / "deklaracja-dostepnosci.md": plik_czatu(),
        REPO / "chat" / "nadmierne-koszty.md": czat_koszty(),
    }
    nieaktualne = [p for p, t in pliki.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
    if "--sprawdz" in sys.argv:
        for p in nieaktualne:
            print(f"nieaktualny: {p.relative_to(REPO)}")
        return 1 if nieaktualne else 0
    for p, t in pliki.items():
        p.parent.mkdir(exist_ok=True)
        p.write_text(t, encoding="utf-8", newline="\n")
        print(f"{p.relative_to(REPO)}: {len(t)} znaków")
    return 0


if __name__ == "__main__":
    sys.exit(main())

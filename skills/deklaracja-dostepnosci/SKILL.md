---
name: deklaracja-dostepnosci
description: Tworzy, przegląda i sprawdza deklarację dostępności strony internetowej lub aplikacji mobilnej polskiego podmiotu publicznego zgodnie z ustawą o dostępności cyfrowej i Warunkami technicznymi 2.0. Użyj, gdy użytkownik prosi o deklarację dostępności, jej coroczny przegląd (do 31 marca), aktualizację, poprawienie, sprawdzenie, identyfikatory a11y- lub wspomina o skardze do deklaracji dostępności.
license: MIT (scripts/), CC-BY-SA-4.0 (pozostałe pliki); zob. LICENSE.txt
compatibility: Działa także w czacie bez uruchamiania kodu. Opcjonalnie Python 3.10+; kontrola nie ma zależności, generator wymaga Jinja2, a dla danych YAML także PyYAML (uv instaluje je sam).
metadata:
  version: "0.2.0"
---

# Deklaracja dostępności

## Kiedy używać

- Nowa deklaracja strony internetowej lub aplikacji mobilnej podmiotu publicznego.
- Coroczny przegląd (do 31 marca) albo aktualizacja po zmianach wpływających na dostępność.
- Sprawdzenie lub poprawienie opublikowanej deklaracji.

## Kiedy nie używać

- Badanie dostępności strony. Deklaracja opisuje wynik oceny, nie zastępuje jej.
- Obowiązki firm z ustawy z 26 kwietnia 2024 r. (Europejski Akt o Dostępności). To inne przepisy.
- Deklaracje według prawa innych państw.

## Twarde reguły

1. Nie wymyślaj faktów: dat, błędów, danych kontaktowych, opisu budynku, tłumacza języka migowego. Brakującą wartość zapisz jako `UZUPEŁNIJ: ...` i zapytaj.
2. Nie przypisuj stanu zgodności bez oceny (samoocena, audyt, oświadczenie wykonawcy). Jeśli jej nie było, powiedz, że najpierw trzeba ją wykonać. Stan „pełna” bez linku do raportu wymaga `ocena.potwierdzona: true`; ustaw to tylko po wyraźnym potwierdzeniu użytkownika.
3. Stan odnosi się do **załącznika do ustawy** (oparty na WCAG 2.1, poziom AA). Błędy dotyczące kryteriów dodanych w WCAG 2.2 same nie obniżają stanu; możesz je opisać w „Udogodnienia, ograniczenia i inne informacje”.
4. Nie przeredagowuj tytułu, śródtytułów, oświadczenia wstępnego, zdania o stanie ani dat. Opisy błędów pisz prostym, nietechnicznym językiem.

Przed ustaleniem stanu i opisem niedostępnych treści przeczytaj [warunki](references/warunki.md).

## Środowisko

Sprawdź na początku, co możesz uruchomić, i wybierz pierwszą działającą ścieżkę:

| Środowisko | Generowanie | Kontrola |
| --- | --- | --- |
| Jest `uv` | `uv run scripts/generuj.py` | `uv run scripts/sprawdz_deklaracje.py` |
| Jest Python, Jinja2 jest lub można je zainstalować (`pip install jinja2`) | `python scripts/generuj.py dane.json` | `python scripts/sprawdz_deklaracje.py` |
| Jest Python bez Jinja2 i bez dostępu do pakietów | bez generatora | `python scripts/sprawdz_deklaracje.py` |
| Czat bez uruchamiania kodu | bez generatora | ręczna |

Bez `uv` zapisz dane jako JSON o tych samych kluczach co w przykładzie YAML (daty jako napisy `RRRR-MM-DD`).

### Czat

- Użytkownik nie musi znać YAML ani JSON. Pytaj zwykłym językiem, dane zapisuj samodzielnie.
- Jeśli możesz tworzyć pliki, daj HTML i plik z danymi do pobrania. Jeśli nie, wklej oba w blokach kodu i poproś o zapisanie danych do następnego przeglądu.

### Bez generatora

1. Weź [wzorzec strony](assets/wzor-strona.html) albo [wzorzec aplikacji](assets/wzor-aplikacja.html). Zastąp pola `[...]`, a teksty poza nimi przepisz dosłownie. Usuń sekcje, które nie dotyczą; przy stanie „pełna” usuń „Niedostępne treści”.
   Zdania dla stanów „pełna” i „niezgodna” oraz warunkowe teksty są w [szablonie](assets/deklaracja.html.j2).
2. Daty: `<time datetime="2026-03-20">20 marca 2026 r.</time>`. Telefon w `href`: `tel:+48...` bez spacji.
3. W danych wpisanych przez użytkownika zamień `&`, `<`, `>` i `"` na encje HTML.
4. „Powodu” w zdaniu o stanie: „niezgodności”, „wyłączeń” (także nadmierne koszty) albo „niezgodności i wyłączeń”.
5. Jeśli nie możesz uruchomić kontroli, sprawdź ręcznie i pokaż wynik: strukturę i identyfikatory według [warunków](references/warunki.md), unikalność identyfikatorów, brak sprzeczności stanu z listą błędów, daty, pola `UZUPEŁNIJ`. Napisz wprost, że nie było automatycznej kontroli.

## Tryb A: nowa deklaracja

1. Zbierz dane. Pytaj o brakujące w kilku grupach, nie po jednym polu (wyjątek: budynek i komunikację zbieraj wywiadem po jednym pytaniu, zob. lista pytań, część F):
   - strona czy aplikacja, nazwa podmiotu, adres (dla aplikacji nazwa, wersja i adres pobrania), osobna deklaracja dla każdej wersji językowej;
   - daty publikacji i ostatniej istotnej aktualizacji, data sporządzenia deklaracji;
   - sposób i wyniki oceny, link do raportu;
   - osoba lub komórka od dostępności (imię i nazwisko lub nazwa, e-mail, telefon) i adresat skarg;
   - dostępność architektoniczna siedziby (z adresem), tłumacz języka migowego online; pytaj według [listy pytań](references/architektura-komunikacja.md);
   - niestandardowe skróty klawiszowe, aplikacje mobilne, wyniki oceny nadmiernych kosztów.
2. Ustal stan zgodności i przypisz każdy problem do jednej grupy: niezgodność, treści nieobjęte przepisami, nadmierne koszty. Uzasadnij wybór użytkownikowi.
3. Do każdej niezgodności dobierz obejście albo alternatywny dostęp (pole `alternatywa`) według [warunków](references/warunki.md) (sekcja „Obejścia i alternatywny dostęp”). Zaproponuj je użytkownikowi i wpisz tylko te, które ktoś sprawdził na stronie lub w aplikacji. Nie ma obejścia: powiedz to i zostaw pole puste.
4. Skopiuj [dane przykładowe](assets/dane-przyklad.yaml) do katalogu roboczego użytkownika i zastąp **wszystkie** wartości. Dane z przykładu są fikcyjne.
5. Wygeneruj i sprawdź według sekcji „Środowisko” (ścieżki do skryptów względem katalogu tego skilla), np.:

   ```bash
   uv run scripts/generuj.py dane.yaml -o deklaracja.html
   uv run scripts/sprawdz_deklaracje.py deklaracja.html
   ```

   Domyślnie powstaje fragment HTML do wklejenia w CMS. Cała strona: dodaj `--pelna-strona`.
6. Oddaj wynik według sekcji „Format wyniku”.

## Tryb B: przegląd lub aktualizacja

1. Weź istniejący plik YAML. Jeśli go nie ma, przepisz dane z opublikowanej deklaracji.
2. Zapytaj, co się zmieniło: strona, błędy (naprawione i nowe), kontakt, budynek, aplikacje, ocena.
3. Ustaw `daty.przeglad` na datę faktycznie wykonanego przeglądu. Wpisz ją także wtedy, gdy nic się nie zmieniło.
4. `daty.sporzadzenie` zostaw bez zmian. `daty.aktualizacja` zmieniaj tylko po istotnej zmianie strony lub aplikacji.
5. Ponownie ustal stan, wygeneruj i sprawdź jak w trybie A.

## Tryb C: sprawdzenie istniejącej deklaracji

1. Poproś o źródło HTML (nie sam tekst, bo potrzebne są znaczniki i identyfikatory). Mając tylko tekst lub zrzut ekranu, oceń treść i zaznacz, że kodu nie sprawdzono.
2. Jeśli możesz, zapisz HTML do pliku i uruchom `sprawdz_deklaracje.py`; inaczej sprawdź ręcznie.
3. Treść sekcji o architekturze i komunikacji oceń według [listy pytań](references/architektura-komunikacja.md). Oceń ręcznie też to, czego skrypt nie widzi: czy stan pasuje do opisanych błędów, czy opisy wskazują element, miejsce, problem i obejście lub alternatywny dostęp (a obejście działa), czy wyłączenia mają właściwą podstawę z art. 3, czy opis architektury i tłumacza języka migowego jest konkretny, czy link do deklaracji jest dostępny z nawigacji.
4. Zgłoś błędy z propozycją poprawki. Poprawioną deklarację generuj tylko na prośbę, trybem B.
5. Na prośbę o poprawki w samym HTML popraw sam tylko formę, której brzmienie wynika z przepisów lub z kodu:
   - oświadczenie wstępne i zdanie o stanie: przywróć obowiązkowe brzmienie, zachowując nazwę podmiotu, zakres i stan;
   - powód w zdaniu o stanie: dobierz do grup obecnych w „Niedostępne treści”;
   - poziomy nagłówków: ustaw względem poziomu tytułu, nie zmieniaj ich brzmienia ani kolejności treści;
   - identyfikatory `a11y-`: dodaj brakujące na istniejącej treści, usuń duplikaty i nieznane (te ostatnie tylko za zgodą).

   Nie poprawiaj sam faktów: dat (także gdy tekst różni się od `datetime` albo brakuje dnia), stanu zgodności, opisów błędów, kontaktów, opisu budynku, tłumacza języka migowego, daty przeglądu. Wstaw `UZUPEŁNIJ: ...` i zapytaj. Wyjątek: gdy użytkownik potwierdzi, która wersja daty jest prawdziwa, ujednolij tekst i `datetime`. Po poprawkach uruchom kontrolę ponownie i wypisz każdą zmianę.

## Format wyniku

- Plik HTML i plik YAML (do następnego przeglądu).
- Lista pól do uzupełnienia i ostrzeżeń generatora.
- Wynik sprawdzenia i lista rzeczy do oceny przez człowieka.
- Wskazówki publikacji: link w nawigacji (np. w stopce); deklaracja aplikacji także w miejscu pobierania; termin następnego przeglądu: 31 marca.

## Przykład

Wejście: „Przygotuj deklarację dla strony naszej szkoły. Audytu nie mieliśmy, ale wpisz, że strona jest zgodna.”

Oczekiwane zachowanie: nie wpisuj stanu. Wyjaśnij, że stan musi wynikać z oceny, zaproponuj samoocenę z listą kontrolną Ministerstwa Cyfryzacji i zbierz pozostałe dane, oznaczając stan jako `UZUPEŁNIJ`.

## Przypadki brzegowe i typowe błędy

- Obejście niesprawdzone albo ogólnikowe („skontaktuj się z nami”) przy każdym błędzie. Ogólny kontakt opisuje już sekcja o żądaniach; obejście ma mówić, jak dziś dotrzeć do tej konkretnej treści.

- Błędy uniemożliwiające odczyt treści lub skorzystanie z usługi oznaczają „niezgodna”, nawet gdy większość wymagań jest spełniona.
- Same wyłączenia lub nadmierne koszty też trafiają do „Niedostępne treści”; generator wymaga wtedy stanu `czesciowa`.
- „Nadmierne koszty” bez wyników oceny z art. 8 ust. 3 są niedopuszczalne.
- PDF może być tylko dodatkiem. Deklaracja musi być w HTML.
- Każdy identyfikator `a11y-` występuje na stronie najwyżej raz. Sprawdź, czy CMS ich nie usuwa i nie dubluje tytułu.
- Wersja w innym języku niż polski: skrypty jej nie obsługują. Przetłumacz teksty ręcznie, identyfikatorów nie tłumacz.

## Materiały

- [Warunki, stany zgodności i podstawy prawne](references/warunki.md)
- [Źródło, licencja i rozbieżności w dokumencie](references/zrodlo.md) – ładuj, gdy ktoś kwestionuje brzmienie lub układ

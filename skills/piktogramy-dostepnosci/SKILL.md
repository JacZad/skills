---
name: piktogramy-dostepnosci
description: Dodaje piktogramy dostępności Fundacji Kultury Bez Barier (audiodeskrypcja, napisy, PJM, pętla indukcyjna, ETR, miejsce wyciszenia i inne) do materiałów - stron HTML, Markdown, dokumentów Word, prezentacji, plakatów i PDF - z poprawnym tekstem alternatywnym i oznaczeniem licencji CC BY-SA 4.0. Użyj tylko wtedy, gdy użytkownik wprost prosi o piktogramy, ikony lub oznaczenia udogodnień dostępnościowych, albo chce odświeżyć zestaw piktogramów.
license: MIT (scripts/), CC-BY-SA-4.0 (pozostałe pliki, w tym piktogramy); zob. LICENSE.txt
metadata:
  version: "0.1.0"
  zrodlo: https://github.com/JacZad/piktogramy-dostepnosci
---

# Piktogramy dostępności

Kopia zestawu leży w `assets/svg/` (SVG 48×48, jednokolorowe, kolor `#1d1d1b`). Nazwy i opisy wszystkich plików są w `assets/piktogramy.json`.

**Działaj tylko na prośbę.** Nie proponuj piktogramów, jeśli użytkownik o nie nie prosi.

## Dostępne piktogramy

| Plik (`assets/svg/…`) | Nazwa |
|---|---|
| `audiodeskrypcja.svg` | Audiodeskrypcja |
| `audioprzewodnik.svg` | Audioprzewodnik |
| `ciche-godziny.svg` | Ciche godziny |
| `dostepnosc-dla-osob-w-spektrum-autyzmu.svg` | Dostępność dla osób w spektrum autyzmu |
| `dostepnosc-dla-osob-z-niepelnosprawnoscia-intelektualna.svg` | Dostępność dla osób z niepełnosprawnością intelektualną |
| `dostepnosc-dla-osob-z-niepelnosprawnoscia-ruchowa.svg` | Dostępność dla osób z niepełnosprawnością ruchową |
| `dostepnosc.svg` | Dostępność |
| `etr.svg` | ETR (tekst łatwy do czytania i rozumienia) |
| `lektor-polski.svg` | Lektor polski |
| `materialy-dotykowe.svg` | Materiały dotykowe |
| `miejsce-wyciszenia.svg` | Miejsce wyciszenia |
| `napisy-angielskie.svg` | Napisy angielskie |
| `napisy-dla-nieslyszacych.svg` | Napisy dla niesłyszących |
| `napisy-na-zywo.svg` | Napisy na żywo |
| `napisy-polskie.svg` | Napisy polskie |
| `petla-indukcyjna.svg` | Pętla indukcyjna |
| `prowadzenie-w-pjm.svg` | Prowadzenie w PJM |
| `przedprzewodnik.svg` | Przedprzewodnik |
| `sluchawki-wyciszajace.svg` | Słuchawki wyciszające |
| `system-fm.svg` | System FM |
| `tlumaczenie-na-jezyk-obcy.svg` | Tłumaczenie na język obcy |
| `tlumaczenie-na-pjm.svg` | Tłumaczenie na PJM |

Jeśli tabela różni się od `assets/piktogramy.json`, rozstrzyga plik JSON.

## Procedura

1. **Znajdź udogodnienia w materiale.** Przypisz piktogram tylko udogodnieniu, które materiał faktycznie zapowiada. Nie dodawaj piktogramu „na zapas”, bo obiecuje usługę, której może nie być.
2. **Dopasuj piktogramy.** Typowe pułapki:
   - „napisy” bez dookreślenia: zapytaj, czy to napisy dla niesłyszących (z opisem dźwięków), napisy polskie czy angielskie;
   - „tłumacz migowy” na wydarzeniu → `tlumaczenie-na-pjm`; oprowadzanie prowadzone w PJM przez osobę głuchą → `prowadzenie-w-pjm`;
   - `dostepnosc` to znak ogólny; nie zastępuj nim konkretnego udogodnienia;
   - udogodnienie bez piktogramu w zestawie (np. toaleta, parking): powiedz to, nie podstawiaj innego znaku.
3. **Pokaż listę dopasowań** (udogodnienie → piktogram), gdy coś było niejednoznaczne. W prostych przypadkach od razu wstaw.
4. **Wstaw piktogramy** według formatu (niżej). Zawsze z widocznym podpisem tekstowym: piktogram nie może być jedynym nośnikiem informacji, bo nie każdy zna jego znaczenie.
5. **Dodaj oznaczenie autorstwa** (sekcja „Licencja”) i powiedz użytkownikowi, gdzie je umieściłeś.

## Tekst alternatywny

- Piktogram obok podpisu z tą samą treścią jest dekoracyjny: pusty alt (`alt=""`, `aria-hidden="true"`, w Wordzie „Oznacz jako dekoracyjny”). Inaczej czytnik ekranu przeczyta nazwę dwa razy.
- Piktogram bez podpisu (wyjątkowo, np. legenda wyjaśniona obok): alt = nazwa z tabeli, np. `alt="Pętla indukcyjna"`. Nie opisuj wyglądu („ucho z literą T”), tylko znaczenie.
- Pliki SVG mają wbudowane `<title>` i `role="img"`. Przy wstawianiu inline jako dekoracji usuń `role`, `aria-labelledby` i `aria-describedby`, dodaj `aria-hidden="true"` i `focusable="false"`.

## Formaty

**HTML.** Najprościej skopiuj plik SVG obok strony i użyj `<img>`:

```html
<ul class="udogodnienia">
  <li><img src="piktogramy/petla-indukcyjna.svg" alt="" width="48" height="48"> Pętla indukcyjna</li>
  <li><img src="piktogramy/tlumaczenie-na-pjm.svg" alt="" width="48" height="48"> Tłumaczenie na PJM</li>
</ul>
```

Inline SVG wybierz, gdy kolor ma dziedziczyć się z tekstu (zamień `fill: #1d1d1b` na `currentColor`). Ten sam piktogram wstawiony inline dwa razy powieli `id`, więc przy powtórzeniach użyj `<img>` albo nadaj nowe `id`.

**Markdown.** `![](piktogramy/audiodeskrypcja.svg) Audiodeskrypcja` (pusty alt, bo podpis stoi obok). Na GitHubie i w większości generatorów SVG działa; gdzie nie działa, użyj PNG.

**Word, PowerPoint, grafika, plakat.** Word 2016+ i PowerPoint przyjmują SVG. Gdy narzędzie lub biblioteka (np. python-docx) nie obsługuje SVG, przygotuj PNG:

```
uv run scripts/png.py KATALOG_WYJSCIA petla-indukcyjna audiodeskrypcja --px 256
```

`--tlo "#ffffff"` daje białe tło (domyślnie przezroczyste). W Wordzie oznacz obrazek jako dekoracyjny, jeśli obok jest podpis. Na wydruku nie zmniejszaj piktogramu poniżej wysokości tekstu podpisu.

**PDF.** Wstaw piktogram do dokumentu źródłowego i eksportuj z tagami; dekoracyjne piktogramy mają być artefaktami.

## Kolor i zmiany

- Na ciemnym tle zmień kolor na jasny. Kontrast piktogramu z tłem co najmniej 3:1 (WCAG 2.2, 1.4.11).
- Zmiana koloru lub kształtu to adaptacja: dopisz w oznaczeniu autorstwa, co zmieniono (np. „zmieniono kolor”). Kształtów nie przerabiaj, chyba że użytkownik wyraźnie o to prosi.

## Licencja

Piktogramy są na licencji CC BY-SA 4.0. W materiale (stopka, strona redakcyjna, opis pod listą) umieść:

> Piktogramy: Tomasz Grabowski, prawa autorskie: Fundacja Kultury Bez Barier (https://kulturabezbarier.org/), licencja CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/legalcode.pl).

W HTML i Markdown zrób z nazw linki. Logotyp Fundacji nie jest objęty licencją: nie dodawaj go do materiałów.

## Odświeżanie zestawu

```
uv run scripts/odswiez.py --sprawdz   # co się zmieniło w repozytorium
uv run scripts/odswiez.py             # pobierz i zapisz
```

Skrypt pobiera zestaw z GitHuba, wypisuje nowe, zmienione i usunięte pliki i przebudowuje `assets/piktogramy.json`. Po dodaniu nowych piktogramów zaktualizuj tabelę „Dostępne piktogramy” w tym pliku.

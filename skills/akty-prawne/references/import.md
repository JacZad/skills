
# Import aktu prawnego z ISAP

Importer pobiera tekst z API ELI Sejmu (`api.sejm.gov.pl`), dzieli go na artykuły (z działami i rozdziałami), wyciąga odwołania i zapisuje akt w katalogu `akty-prawne/<slug>/` tego skilla (zmienna `AKTY_PRAWNE_DIR` pozwala wskazać inny). Uruchamiaj przez `uv run`: zależności (`beautifulsoup4`, `pymupdf`) są w nagłówku skryptu. Skrypt: `scripts/import_isap.py` (obok `model.py`, `zrodlo_html.py`, `zrodlo_pdf.py`). Polecenia uruchamiaj z katalogu skilla.

**Treść artykułów wyciąga skrypt, nie model.** Model pisze wyłącznie krótkie opisy do spisu treści.

## Procedura

1. **Ustal identyfikator ELI** (np. `DU/2019/848` = Dz.U. 2019 poz. 848). Jeśli użytkownik poda tylko tytuł, znajdź adres publikacji w ISAP lub zapytaj. Dla aktu, który ma tekst jednolity, wystarczy podać akt pierwotny: importer sam wybierze najnowszy obowiązujący tekst jednolity i powie o tym.
2. **Zaimportuj:**
   `uv run scripts/import_isap.py --eli DU/2019/848 --slug ustawa-o-dostepnosci-cyfrowej`
   `slug` to krótka nazwa katalogu (małe litery, myślniki).
   **Gdy ISAP nie ma HTML dla najnowszego tekstu jednolitego** (zdarza się, np. KPA, Dz.U. 2025 poz. 1691), importer sam sięgnie po PDF. Ponieważ kontrola wierności jest wtedy słabsza, **zawsze podaj wcześniejszy tekst jednolity w HTML jako wzorzec**: `--porownaj DU/2024/572`. Niezmienione artykuły muszą być identyczne słowo w słowo; różnice trafiają do `_porownanie.txt`. Zanim uznasz import za gotowy, przejrzyj ten plik i `_uwagi_importu.txt`: różnice mają wynikać z nowelizacji (nowe Dz.U. w odnośnikach, nowe artykuły), a nie z błędów odczytu. Zanim pobierzesz PDF, powiedz użytkownikowi, że ISAP ma tylko PDF, i zapytaj o zgodę.
3. **Przeczytaj wynik.** Importer przerywa błędem, gdy treść po konwersji różni się od źródła albo gdy trafi na nieobsługiwaną strukturę (np. tabele). Nie obchodź tego: rozbuduj importer. Zwróć uwagę na ostrzeżenia (zmiany późniejsze niż tekst jednolity, brak tekstu jednolitego) i na części pominięte (załączniki dostępne tylko jako PDF). Przekaż je użytkownikowi.
4. **Napisz opisy.** `uv run scripts/import_isap.py --todo SLUG` pokazuje, czego brakuje: artykułów i (dla dużych aktów) sekcji. Przeczytaj `tekst.md` w kawałkach i zapisz pliki JSON `{"art-1": "opis", "sekcja:dzial-i": "opis", ...}` (poza katalogiem skilla, np. w katalogu tymczasowym). Dobry opis ma 1–2 zdania, nazywa temat i słowa, po których użytkownik będzie szukał (terminy, kary, pojęcia), i zawiera tylko to, co naprawdę jest w artykule. Przepisy uchylone i pominięte opisuj jako takie. Opisy zapisuj partiami zaraz po przeczytaniu każdego kawałka.
   Potem dla każdego pliku: `uv run scripts/import_isap.py --set-opisy SLUG plik.json`. Opis jest związany z hashem treści, więc po zmianie artykułu zostanie oznaczony jako nieaktualny.
5. **Zwaliduj:** `uv run scripts/validate.py SLUG`. Błędy napraw. Uwagi (luki w numeracji, nierozwiązane odwołania) sprawdź ze źródłem.

## Odświeżanie po nowelizacji

Uruchom import ponownie z tym samym `--slug`. Teksty i odwołania zostaną nadpisane, `opisy.json` zostaje, a opisy zmienionych artykułów trzeba napisać na nowo (`--todo`).

## Pliki w katalogu aktu

- `index.md`: metadane, ostrzeżenia, a dla małego aktu spis treści z opisami i odwołaniami, dla dużego (powyżej 60 artykułów) strukturę działów i rozdziałów (czytany przy odpowiadaniu na pytania),
- `tekst.md`: dosłowna treść, jeden fragment `## Art. N` na artykuł (z linią „Położenie: Dział › Rozdział”),
- `_dane.json`: odwołania, hashe, sekcje, metadane (czytany przez skrypty),
- `opisy.json`: opisy artykułów i sekcji wraz z hashami,
- `_porownanie.txt`, `_uwagi_importu.txt`: raport kontroli i uwagi parsera (tylko gdy są).

## Numeracja

Identyfikator artykułu to `art-` i numer: `art-5a`; w rozporządzeniach z paragrafami jako jednostką główną `par-` i numer (`par-12`, nagłówek `## § 12`), a `get_article.py` przyjmuje też „§ 12”; indeks górny (Art. 39¹) zapisuje się jako `art-39-1`. Zwinięty zakres uchylonych artykułów („Art. 164–179. (uchylone)”) jest jednym blokiem pod pierwszym numerem; `get_article.py` znajduje go także po numerach z wnętrza zakresu.

## Znane ograniczenia

- Tabele są zapisywane jako tabele Markdown w miejscu, w którym stoją w tekście. Komórka scalona z sąsiednią ma treść „(scalona)”. Tabela przechodząca na następną stronę daje dwie tabele, a wzory z indeksami dolnymi tracą formatowanie (np. „Af,C”). Przy pytaniach o wartości z tabel porównaj je z PDF-em w ISAP.
- Parser PDF opiera się na układzie oficjalnych PDF-ów Dz.U. (tekst 10 pt, przypisy 6 pt, pogrubione nagłówki artykułów). Przy innym układzie sprawdź uwagi parsera i raport porównania. Wyrazy przeniesione dywizem są łączone według słownika z tekstu wzorcowego (a bez niego według wyrazów z tego samego PDF-u); przypadki bez potwierdzenia są wypisane w uwagach.
- Załączniki, które w ISAP są tylko PDF-em lub skanem, nie trafiają do bazy.
- Odwołania wykrywa heurystyka (wyrażenia regularne). Odwołania względne („poprzedni artykuł”) nie są rozpoznawane. Nierozwiązane odwołania są oznaczane w spisie jako `NIEROZWIĄZANE`. W aktach o tytule „Kodeks …” wzmianka o „kodeksie” oznacza ten sam akt.

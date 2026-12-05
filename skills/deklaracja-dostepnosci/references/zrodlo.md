# Źródło, licencja i rozbieżności

## Źródła

- Ministerstwo Cyfryzacji, Centrum Rozwoju Kompetencji Cyfrowych, „Warunki techniczne publikacji i struktura dokumentu elektronicznego deklaracji dostępności”, wersja 2.0 z 16.07.2024 r.: <https://www.gov.pl/web/cyfryzacja/warunki-techniczne-publikacji-oraz-struktura-dokumentu-elektronicznego-deklaracji-dostepnosci>
- Przykładowa deklaracja: <https://www.gov.pl/web/dostepnosc-cyfrowa/deklaracja-dostepnosci-przyklad>
- Ustawa, Dz.U. 2023 poz. 1440: <https://api.sejm.gov.pl/eli/acts/DU/2023/1440/text.html>
- Ustawa z 19 lipca 2019 r. o zapewnianiu dostępności osobom ze szczególnymi potrzebami, Dz.U. 2024 poz. 1411, art. 6 (w `architektura-komunikacja.md`): <https://api.sejm.gov.pl/eli/acts/DU/2024/1411/text.html>

Stan sprawdzony 5 grudnia 2026 r. Przy ważnych decyzjach sprawdź, czy nie ma nowszej wersji.

## Licencja

Treści tekstowe gov.pl są udostępniane na licencji CC BY-SA 4.0 (<https://creativecommons.org/licenses/by-sa/4.0/deed.pl>). `SKILL.md` i pliki w `assets/` i `references/` są udostępniane na tej samej licencji; skrypty na licencji MIT. Pełne teksty i oświadczenie dotyczące wygenerowanych deklaracji są w pliku `LICENSE.txt` w katalogu skilla.

Zmiany wobec wzorców: poprawiony kod HTML, teksty zamienione w szablon, „kierownictwa naszego urzędu” zastąpione przez „kierownictwa naszego podmiotu”, własne sformułowania linków do raportu, oceny kosztów, aplikacji i podstawy wyłączeń, skrócone omówienia w `warunki.md`.

## Rozbieżności i przyjęte rozstrzygnięcia

| Rozbieżność w źródle | Rozstrzygnięcie |
| --- | --- |
| Śródtytuł „Przygotowanie deklaracji dostępności” i „…i jej aktualizacja” | generujemy krótszy (tabela struktury, opis sekcji, przykład na gov.pl); kontrola przyjmuje oba |
| „Obsługa wniosków i skarg”: 2. poziom w tabeli, `h3` we wzorcu kodu | 2. poziom; niższy daje tylko uwagę |
| Kolejność grup niedostępnych treści w przykładzie kodu inna niż w tabeli | kolejność z tabeli |
| Przykłady kodu zawierają błędy składni i literówki | poprawione w szablonie |
| Zdanie dla stanu „niezgodna” mówi „załącznikiem do ustawy z dnia…”, pozostałe „załącznikiem do ustawy o dostępności cyfrowej z dnia…” | zachowane dosłownie |
| Przykład na gov.pl różni się drobnymi słowami od wzorców (np. „zgodnie z przepisami ustawy”, „niezgodności lub wyłączeń”) | pierwszeństwo mają Warunki techniczne; kontrola może więc odrzucić brzmienie z przykładu |
| W kodzie opublikowanego przykładu na gov.pl brakuje większości wymaganych identyfikatorów, a nagłówki są o poziom niżej | nie traktować jego kodu jako wzorca; kontrola zgłasza te braki |
| Historia strony BIP pokazuje „wersję 3.0” artykułu, a załączone pliki mają wersję 2.0 | stosujemy treść plików |

Wzorce HTML w dokumencie są przykładami. Najważniejsze formalnie są: zgodność z tabelą struktury, identyfikatory i treści obowiązkowe.

# Warunki, stany zgodności i podstawy prawne

Opracowanie na podstawie Warunków technicznych 2.0 (CC BY-SA 4.0, zob. `zrodlo.md`) i ustawy z 4 kwietnia 2019 r. o dostępności cyfrowej (Dz.U. 2023 poz. 1440).

## Struktura

Poziom 1 to tytuł (h1 albo h2), kolejne liczone względem niego.

| Poziom | Nagłówek (brzmienie obowiązkowe) | Status |
| --- | --- | --- |
| 1 | Deklaracja dostępności | wymagane |
| 2 | Stan dostępności cyfrowej | wymagane |
| 2 | Niedostępne treści | gdy częściowo zgodna lub niezgodna |
| 3 | Niezgodność z załącznikiem | gdy są niezgodności |
| 3 | Treści nieobjęte przepisami | gdy są wyłączenia z art. 3 |
| 3 | Nadmierne koszty | gdy powołano się na art. 8 |
| 2 | Przygotowanie deklaracji dostępności | wymagane |
| 2 | Udogodnienia, ograniczenia i inne informacje | dobrowolne |
| 2 | Skróty klawiszowe | gdy są skróty niestandardowe |
| 2 | Informacje zwrotne i dane kontaktowe | wymagane |
| 2 | Obsługa wniosków i skarg związanych z dostępnością | wymagane |
| 2 | Pozostałe informacje | wymagane |
| 3 | Aplikacje mobilne | w deklaracji strony, gdy podmiot ma aplikacje |
| 3 | Dostępność architektoniczna | wymagane |
| 3 | Dostępność komunikacyjno-informacyjna | wymagane |

## Identyfikatory

| Atrybut id | Co obejmuje | Status |
| --- | --- | --- |
| a11y-wstep | całe oświadczenie wstępne | obowiązkowy |
| a11y-podmiot | nazwa podmiotu | obowiązkowy |
| a11y-zakres | „strony internetowej” / „aplikacji mobilnej” | obowiązkowy |
| a11y-url | link do strony lub pobrania aplikacji | obowiązkowy |
| a11y-data-publikacja, a11y-data-aktualizacja | daty w `time` | obowiązkowe |
| a11y-status | akapit o stanie zgodności | obowiązkowy |
| a11y-ocena | wyniki oceny nadmiernych kosztów lub link | gdy są nadmierne koszty |
| a11y-data-sporzadzenie | data pierwszej deklaracji w `time` | obowiązkowy |
| a11y-data-przeglad | data ostatniego przeglądu w `time` | od pierwszego przeglądu |
| a11y-kontakt, a11y-email, a11y-telefon | dane kontaktowe | obowiązkowe |
| a11y-procedura | sekcja o skargach | obowiązkowy |
| a11y-aplikacje | sekcja o aplikacjach | gdy sekcja istnieje |
| a11y-architektura, a11y-komunikacja | sekcje o dostępności | obowiązkowe |
| a11y-architektura-url | link do opisu architektury | gdy jest link |

## Stan zgodności

- **W pełni zgodna:** spełnia wszystkie wymagania załącznika.
- **Częściowo zgodna**, gdy łącznie: spełnia większość wymagań; nie ma błędów uniemożliwiających odczyt lub zrozumienie istotnych treści; nie ma błędów uniemożliwiających skorzystanie z usług (także z technologiami wspomagającymi i niestandardową nawigacją).
- **Niezgodna**, gdy zachodzi którekolwiek: nie spełnia większości wymagań; ma błędy uniemożliwiające niektórym użytkownikom odczyt lub zrozumienie istotnych treści; ma błędy uniemożliwiające skorzystanie z usług.

Zdanie o stanie kończy się, zależnie od przyczyn: „z powodu niezgodności”, „z powodu wyłączeń” albo „z powodu niezgodności i wyłączeń wymienionych poniżej”. Nadmierne koszty generator liczy do „wyłączeń” (interpretacja tego skilla).

## Opis niedostępnych treści

Dla niezgodności wskaż: element, adres podstrony, rodzaj błędu prostym językiem, alternatywny dostęp i obejście, jeśli istnieją. Wiele błędów grupuj.

Źle: „Brak zgodności z 1.3.1 i 4.1.2.”
Dobrze: „Pola formularza kontaktowego nie mają etykiet odczytywanych przez czytnik ekranu. Możesz napisać do nas e-mail.”

## Wyłączenia (art. 3 ust. 2)

| Punkt | Element |
| --- | --- |
| 1 | multimedia nadawane na żywo |
| 2 | multimedia opublikowane przed 23 września 2020 r. |
| 3 | dokumenty tekstowe, prezentacje, arkusze sprzed 23 września 2018 r., chyba że niezbędne do bieżących zadań |
| 4 | mapy (w nawigacyjnych dane teleadresowe i położenie muszą być dostępne) |
| 5 | treści niewytworzone, niesfinansowane i nienabyte przez podmiot albo których nie wolno mu modyfikować |
| 6 | intranet i ekstranet sprzed 23 września 2019 r., bez późniejszej przebudowy |
| 7 | dzieła sztuki, zabytki, archiwalia, muzealia, materiały biblioteczne, pod warunkami z przepisu |
| 8 | treści niesłużące bieżącym zadaniom i niezmieniane po 23 września 2019 r. |
| 9 | złożone schematy i dokumentacja techniczna w formie nietekstowej |

To skrót. Przed powołaniem się na punkt sprawdź pełne brzmienie w aktualnym tekście ustawy.

## Inne przepisy

- Art. 8: nadmierne koszty. Ocena (ust. 3) obejmuje szacowane koszty, korzyści podmiotu wobec korzyści osób z niepełnosprawnościami, okres publikowania elementu, liczbę użytkowników, okres funkcjonowania strony i częstotliwość nowych treści. Wyniki dołącza się do deklaracji (ust. 4). Ust. 1 przewiduje wyjątki podmiotowe, sprawdź je.
- Art. 10: osobna deklaracja dla każdej wersji językowej; wzór z decyzji wykonawczej (UE) 2018/1523; dane teleadresowe siedziby i kontakt; link do Rzecznika Praw Obywatelskich.
- Art. 11: przegląd i aktualizacja do 31 marca każdego roku oraz niezwłocznie po zmianach mogących wpłynąć na dostępność.
- Art. 18: zapewnienie dostępności bez zbędnej zwłoki, najpóźniej w 7 dni od wystąpienia z żądaniem; przy opóźnieniu termin nie dłuższy niż 2 miesiące od wystąpienia. Skarga po odmowie; stosuje się dział VIII Kpa.

## Publikacja

- Format HTML, w pełni dostępny cyfrowo, nawet gdy reszta strony nie jest.
- Deklaracja strony: na tej stronie lub innej odpowiedniej, z linkiem dostępnym podczas nawigacji.
- Deklaracja aplikacji: na wybranej stronie podmiotu lub przy informacjach pokazywanych przy pobieraniu; link także w miejscu pobierania.

---
name: nadmierne-koszty
description: Pomaga polskiemu podmiotowi publicznemu przygotować lub sprawdzić ocenę nadmiernych kosztów zapewnienia dostępności cyfrowej (art. 8 ustawy o dostępności cyfrowej) dołączaną do deklaracji dostępności. Użyj, gdy użytkownik wspomina o nadmiernych kosztach, nieproporcjonalnym obciążeniu, art. 8, odstąpieniu od dostępności elementu strony lub aplikacji, np. filmów, map, dokumentów, wirtualnego spaceru.
license: CC-BY-SA-4.0; zob. LICENSE.txt
metadata:
  version: "0.1.0"
---

# Ocena nadmiernych kosztów

Pomagasz zebrać i uporządkować argumenty. Decyzję, czy koszty są nadmierne, podejmuje i zatwierdza podmiot publiczny.

## Kiedy nie używać

- Element jest wyłączony z ustawy na podstawie art. 3: ocena nie jest potrzebna.
- Obowiązki firm z Europejskiego Aktu o Dostępności (inne przepisy o nieproporcjonalnym obciążeniu).
- Badanie dostępności elementu: ocena opiera się na jego wyniku.

## Twarde reguły

1. Nie wymyślaj kwot, stawek, liczby użytkowników, budżetu ani ofert. Brak zapisz jako `UZUPEŁNIJ: czego brakuje i skąd to wziąć`.
2. Nie stosuj progów, punktacji ani procentu budżetu jako kryterium. Prawo ich nie przewiduje.
3. Nie uzasadniaj brakiem priorytetu, czasu, kompetencji lub wiedzy. Sam nakład pracy też nie może być jedyną przyczyną.
4. Oceniaj konkretne, wskazane elementy, nigdy całą stronę lub aplikację.
5. Nie pisz wniosku „koszty są nadmierne”, dopóki użytkownik nie potwierdzi, że taka jest decyzja podmiotu. Jeśli argumenty są słabe, powiedz to wprost i wskaż, czego brakuje.

Podstawy i uzasadnienie reguł: [podstawy](references/podstawy.md). Przeczytaj je przed krokiem 1.

## Kroki: nowa ocena

1. **Dopuszczalność.** Ustal po kolei i zatrzymaj się przy przeszkodzie:
   - Czy zadaniem publicznym podmiotu jest działalność na rzecz osób z niepełnosprawnościami lub starszych? Wtedy art. 8 może być wyłączony (zob. podstawy).
   - Czy element jest już wyłączony z art. 3?
   - Czy to konkretny element, a nie cały serwis?
2. **Tańsze rozwiązania.** Zanim policzysz koszty, zaproponuj dostępność częściową, tańszy sposób wykonania i alternatywny dostęp (art. 7). Przykład: zamiast rezygnacji z napisów rozważ automatyczne napisy z korektą. Zaznacz, które koszty znikają.
3. **Dane.** Pytaj zwykłym językiem, po jednej grupie:
   - element: co to jest, do czego służy, od kiedy i jak długo będzie publikowany;
   - serwis: od kiedy działa, czy stale, jak często przybywa treści, ilu ma użytkowników w okresie publikacji elementu i skąd ta liczba;
   - problemy: niespełnione kryteria z załącznika do ustawy (WCAG 2.1 AA), trudności techniczne;
   - koszty: pozycje, ilości, stawki, źródło każdej kwoty (oferta, cennik, kalkulacja);
   - korzyści i szkody: kto i czego nie może zrobić, jak ważny jest element dla zadań publicznych, jak często jest używany;
   - podmiot: wielkość, budżet, zasoby, charakter;
   - decyzja: planowane działania zastępcze, termin ponownej oceny, kto ocenił i kto zatwierdza.
4. **Rachunek.** Pokaż każdą pozycję jako ilość × stawka i sumę. Przelicz sumę ponownie. Podaj, czy kwoty są netto czy brutto, jednorazowe czy roczne. Nie wliczaj kosztów, które podmiot i tak ponosi, ani kosztów całego serwisu, jeśli dotyczą jednego elementu.
5. **Zestawienie.** Porównaj koszty z korzyściami dla osób z niepełnosprawnościami i dla podmiotu. Wypisz osobno argumenty za i przeciw odstąpieniu oraz słabe punkty. Poproś o decyzję.
6. **Dokument.** Wypełnij [wzorzec](assets/wzor-oceny.html): zastąp pola `[...]`, usuń komentarze, język prosty. Zakres 1–5 (art. 8 ust. 3) nie może mieć pustych miejsc.
7. **Wpis do deklaracji dostępności.** Podaj:
   - zdanie wskazujące element i alternatywny sposób dostępu,
   - tytuł i link do opublikowanej oceny albo jej wyniki w treści (identyfikator `a11y-ocena`).

## Kroki: sprawdzenie istniejącej oceny

1. Sprawdź dopuszczalność (krok 1) i obecność wszystkich elementów z art. 8 ust. 3.
2. Wskaż niedopuszczalne uzasadnienia, kwoty bez źródła, błędy w rachunku, brak alternatywy, ocenę całego serwisu, brak daty lub zatwierdzenia, upływ terminu ponownej oceny.
3. Podaj wynik jako tabelę: wymóg, status (jest / brak / wątpliwe), propozycja poprawki. Oddziel wymogi ustawy od zaleceń.

## Format wyniku

- Dokument oceny w HTML (gdy użytkownik chce Worda, ta sama struktura z prawdziwymi stylami nagłówków i nagłówkami tabeli).
- Wpis do deklaracji.
- Lista pól `UZUPEŁNIJ` i słabych punktów.
- Informacja, że to materiał pomocniczy, a nie porada prawna ani decyzja.

## Przykład

Wejście: „Mamy 200 godzin nagrań z sesji rady bez napisów. Napisz ocenę nadmiernych kosztów, nie mamy na to czasu.”

Oczekiwane zachowanie: wyjaśnij, że brak czasu nie jest uzasadnieniem. Sprawdź wyłączenia z art. 3 (multimedia na żywo i opublikowane przed 23 września 2020 r.). Dla pozostałych zaproponuj napisy automatyczne z korektą i stenogramy, potem zbierz dane o kosztach i użytkownikach. Nie szacuj stawki z własnej wiedzy.

## Przypadki brzegowe

- Wiele podobnych elementów: można ocenić razem, jeśli każdy jest jednoznacznie wskazany i uzasadnienie ich dotyczy.
- Brak statystyk: opisz, jak je zebrać; nie zgaduj. Nie szacuj liczby osób z niepełnosprawnościami bez wskazania źródła i założeń.
- Nowy element lub zakup: pytaj, czy dostępności wymagano w zamówieniu. Późniejsze dostosowanie zwykle kosztuje więcej, a niewiedza nie usprawiedliwia.
- Po ocenie nadal można żądać dostępności lub alternatywnego dostępu (art. 18). Alternatywa musi działać.

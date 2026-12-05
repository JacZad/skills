# Pytania do sekcji o dostępności architektonicznej i komunikacyjno-informacyjnej

Używaj przy pisaniu, przeglądzie i sprawdzaniu sekcji `a11y-architektura` i `a11y-komunikacja`. Automatyczna kontrola (jeśli jest dostępna) sprawdza tylko ich obecność i identyfikatory. Treść oceniaj według tego pliku.

## Źródła i siła wymagań

Każde pytanie ma oznaczenie źródła. Od niego zależy, jak nazwiesz brak.

| Znak | Źródło | Brak w deklaracji to |
| --- | --- | --- |
| **WT-obowiązek** | Warunki techniczne 2.0 (16.07.2024), rozdz. „Stan dostępności architektonicznej” i „Stan dostępności komunikacyjno-informacyjnej” („podsekcja jest wymagana”, „konieczne jest podanie”) | błąd |
| **WT-pytanie** | Warunki techniczne 2.0, lista „Wyczerpujący opis dostępności architektonicznej powinien odpowiadać na pytania” | uwaga: opis niepełny |
| **WT-praktyka** | Warunki techniczne 2.0, „dobrą praktyką jest”, „można podać” | sugestia |
| **Art. 6** | ustawa z 19 lipca 2019 r. o zapewnianiu dostępności osobom ze szczególnymi potrzebami (Dz.U. 2024 poz. 1411), art. 6 pkt 1 i 3 (minimalne wymagania) | sugestia |
| **Jakość** | interpretacja tego skilla | uwaga |

Art. 6 określa, co podmiot ma zapewnić, a nie, co ma się znaleźć w deklaracji. Brak informacji o pętli indukcyjnej nie jest więc błędem deklaracji. Napisz, że czytelnik nie dowie się, czy ten wymóg jest spełniony. Nie oceniaj na podstawie deklaracji, czy podmiot narusza art. 6.

## Kolejność pracy

1. Wyodrębnij tekst obu sekcji. Jeśli jest w nich tylko link (`a11y-architektura-url` albo link w sekcji komunikacyjnej), oceniaj treść strony docelowej i zaznacz to w wyniku. Gdy nie możesz jej otworzyć, napisz, że jej nie oceniono.
2. Rozbij tekst na pojedyncze fakty: jedno zdanie, jeden fakt.
3. Przypisz fakty do pytań z części A i B. Każdemu pytaniu nadaj jeden stan:
   - **jest**: konkretna odpowiedź, także przecząca („W budynku nie ma windy.”);
   - **ogólnik**: temat poruszony bez konkretu („Budynek jest częściowo dostosowany.”);
   - **brak**: tematu nie ma;
   - **sprzeczność**: dwa fakty się wykluczają albo przeczą innej części deklaracji.
4. Sprawdź jakość (część C) i znaczniki (część D).
5. Oddaj wynik według części E. Nie dopisuj odpowiedzi, których nie podał użytkownik ani źródło. Zamiast tego zadaj pytanie.

## A. Dostępność architektoniczna

### A1. Zakres i adres

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A1.1 | Czy sekcja podaje adres siedziby głównej? | WT-obowiązek |
| A1.2 | Czy jest opis dostępności siedziby albo link do niego? | WT-obowiązek |
| A1.3 | Jeśli klienci przychodzą do innych budynków (filie, oddziały, szkoły w zespole): czy wiadomo, których budynków dotyczy opis? Czy każdy ma osobny opis z adresem? | WT-praktyka |
| A1.4 | Czy jest kontakt do koordynatora dostępności podmiotu? | WT-praktyka |
| A1.5 | Czy jest opis dojazdu komunikacją miejską albo zdjęcie budynku? | WT-praktyka |

### A2. Dotarcie i wejście

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A2.1 | Czy osoba na wózku może wjechać do budynku? | WT-pytanie |
| A2.2 | W jaki sposób: którym wejściem, czy prowadzi do niego podjazd, czy pokona próg i drzwi, czy potrzebuje pomocy (dzwonek, domofon, obsługa)? | WT-pytanie |
| A2.3 | Czy przy budynku jest parking dla osób z niepełnosprawnościami? Ile miejsc i gdzie? | WT-pytanie |
| A2.4 | Czy wejście dla gości jest wskazane, gdy wejść jest kilka? | Jakość |

### A3. Poruszanie się w budynku

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A3.1 | Czy osoba na wózku dostanie się na wszystkie kondygnacje? Jeśli nie, na które tak? | WT-pytanie |
| A3.2 | Czy jest winda? Czy jej przyciski są oznaczone alfabetem Braille'a? Czy ma komunikaty głosowe? | WT-pytanie |
| A3.3 | Czy schody mają poręcze? Czy stopnie są oznaczone kontrastowymi pasami? | WT-pytanie |
| A3.4 | Czy szklane drzwi i ściany są oznaczone kontrastową taśmą? | WT-pytanie |
| A3.5 | Czy ciągi komunikacyjne poziome (korytarze, przejścia, hole) i pionowe (schody, windy, podnośniki, pochylnie) są wolne od barier? Czy pozwalają dotrzeć do wszystkich pomieszczeń poza technicznymi? Gdy nie, czy opis mówi, gdzie i jak obsłużono klienta (np. w sali na parterze)? | Art. 6 pkt 1 lit. a–b |
| A3.6 | Czy jest toaleta dla osób z niepełnosprawnościami? Gdzie? | WT-pytanie |
| A3.7 | Gdzie jest obsługa klientów (recepcja, kancelaria, biuro obsługi) względem wejścia? | Jakość |

### A4. Orientacja i informacja o rozkładzie

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A4.1 | Czy są tyflomapy? Gdzie? | WT-pytanie |
| A4.2 | Czy pomieszczenia mają tabliczki z wypukłymi cyframi i alfabetem Braille'a? | WT-pytanie |
| A4.3 | Czy w budynku działa dźwiękowy system nawigacji dla osób niewidomych? | WT-pytanie |
| A4.4 | Czy informacja o rozkładzie pomieszczeń jest dostępna wizualnie oraz dotykowo lub głosowo? | Art. 6 pkt 1 lit. c |

### A5. Pies asystujący i ewakuacja

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A5.1 | Czy można wejść z psem asystującym? Czy podano uzasadnione ograniczenia (np. pomieszczenia sterylne)? | WT-pytanie, art. 6 pkt 1 lit. d |
| A5.2 | Czy opisano, jak przebiega ewakuacja osób, które nie mogą same zejść po schodach (np. krzesło ewakuacyjne, procedura, miejsce oczekiwania)? | Art. 6 pkt 1 lit. e |

## B. Dostępność komunikacyjno-informacyjna

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| B1 | Czy jest informacja, że można skorzystać z tłumacza języka migowego online (np. przez komunikator), albo że takiej możliwości nie ma? | WT-obowiązek |
| B2 | Jeśli tłumacz jest: jak się z nim połączyć (link, aplikacja, miejsce w budynku), w jakich godzinach, czy usługa jest bezpłatna, czy trzeba ją wcześniej zgłosić? | Jakość |
| B3 | Czy można umówić tłumacza PJM, SJM lub SKOGN na miejscu? Z jakim wyprzedzeniem i jak to zgłosić? | Art. 6 pkt 3 lit. a |
| B4 | Czy są pętle indukcyjne, systemy FM lub inne urządzenia wspomagające słyszenie? Gdzie? | WT-praktyka, art. 6 pkt 3 lit. b |
| B5 | Czy są linki do informacji o podmiocie w tekście łatwym do czytania i zrozumienia (ETR) i w polskim języku migowym? | WT-praktyka, art. 6 pkt 3 lit. c |
| B6 | Czy podano, jak skontaktować się bez telefonu (e-mail, SMS, formularz, wideorozmowa)? | Art. 6 pkt 3 lit. a, d |
| B7 | Czy wspomniano, że można złożyć wniosek o komunikację w wybranej formie, i jak to zrobić? | Art. 6 pkt 3 lit. d |

## C. Jakość tekstu

| Nr | Pytanie | Typowy błąd i poprawka |
| --- | --- | --- |
| C1 | Czy każde zdanie mówi coś sprawdzalnego? | „Budynek jest przystosowany dla osób z niepełnosprawnościami.” → co konkretnie: podjazd, winda, toaleta. |
| C2 | Czy położenie opisano względem punktów, które gość zna? | „Toaleta jest w budynku.” → „Toaleta dla osób z niepełnosprawnościami jest na parterze, na wprost wejścia A.” |
| C3 | Czy braki są powiedziane wprost? | Pominięcie windy sugeruje, że jest. Pisz: „W budynku nie ma windy.” |
| C4 | Czy tekst jest napisany prostym językiem, bez kopiowania przepisów i bez żargonu budowlanego? | „Zapewniono wolne od barier przestrzenie komunikacyjne” → „Na korytarzach parteru nie ma progów ani stopni.” |
| C5 | Czy słownictwo jest właściwe? | „inwalida”, „niepełnosprawni”, „głuchoniemy”, „wózek inwalidzki” → „osoba z niepełnosprawnością”, „osoba na wózku”, „osoba Głucha”, „wózek”. Pisz tak także wtedy, gdy WT 2.0 używa starszej formy („wózek inwalidzki”). |
| C6 | Czy dane zgadzają się z resztą deklaracji i strony? | Inne godziny pracy, inny koordynator, inny adres niż w kontakcie lub stopce. |
| C7 | Czy treść jest aktualna? | Opis sprzed remontu albo przeprowadzki, link do usługi tłumacza, która już nie działa. Zapytaj, kiedy opis sprawdzono w budynku. |
| C8 | Czy treść dotyczy tej sekcji? | Procedura skargowa, kontakt w sprawie strony albo prawa z ustawy wklejone do sekcji architektury lub komunikacji. Przenieś je do właściwej sekcji albo usuń duplikat. |
| C9 | Czy link ma opisową nazwę i działa? | „kliknij tutaj”, „więcej”, sam adres URL → „Szczegółowy opis dostępności budynku przy ul. …”. |

## D. Znaczniki

Warunki techniczne każą prezentować treść nagłówkami, akapitami i listami (`h1`–`h6`, `p`, `ul`/`li`).

| Nr | Pytanie | Poprawka |
| --- | --- | --- |
| D1 | Czy każdy budynek ma własny nagłówek o jeden poziom niższy niż „Dostępność architektoniczna”, z nazwą i adresem? | `<h4>Siedziba – ul. Przykładowa 10, Przykład</h4>` przy `h3` sekcji |
| D2 | Czy wyliczenia (wejścia, udogodnienia, braki) są listą `ul`/`li`, a nie akapitami z myślnikami lub `<br>`? | zamień na listę |
| D3 | Czy tekst nie jest jednym blokiem z `<br>`, pustymi akapitami (`<p>&nbsp;</p>`) lub pogrubieniem zamiast nagłówków? | jeden fakt lub temat na akapit, nagłówki zamiast `<strong>` |
| D4 | Czy `a11y-architektura-url` jest na linku do opisu architektury, a nie na innym linku? | przenieś identyfikator |
| D5 | Czy treść nie jest obrazem tekstu, tabelą układu ani wyłącznie plikiem PDF? | przepisz do HTML |
| D6 | Czy zdjęcie budynku lub tyflomapa mają tekst alternatywny? | `alt` z tym, co z obrazu wynika dla dotarcia |
| D7 | Czy nie ma ukrytych lub zdublowanych sekcji (stara wersja w kodzie, druga sekcja z tym samym `id`)? | usuń starą wersję |
| D8 | Czy treść jest wewnątrz `section` lub `div` z identyfikatorem? CMS często zamyka sekcję zaraz po nagłówku, a tekst wklejony pod blokiem stoi poza nią. Wtedy sekcja jest formalnie pusta. | przenieś treść do środka sekcji |

## E. Wynik

Podaj wynik w tej kolejności:

1. **Błędy** (WT-obowiązek), np. „Brak informacji o tłumaczu języka migowego online (B1).”
2. **Braki i ogólniki** (WT-pytanie, jakość) z pytaniem do użytkownika, np. „A3.2: czy w windzie są przyciski z alfabetem Braille'a i komunikaty głosowe?”
3. **Sugestie** (WT-praktyka, art. 6), oznaczone jako dobrowolne dla deklaracji.
4. **Znaczniki** z proponowanym fragmentem HTML.
5. Na prośbę: **poprawiony tekst** sekcji. Fakty bierz tylko z obecnego tekstu i odpowiedzi użytkownika. Każdy brak oznacz `UZUPEŁNIJ: …`.

## F. Wywiad

Zbierając dane o budynku i komunikacji, pytaj po jednym pytaniu w wiadomości. Każda odpowiedź może zmienić kolejne pytania:

- Pomijaj pytania, na które odpowiedź już padła lub które straciły sens. Przykład: gdy w budynku nie ma windy, nie pytaj o alfabet Braille'a w windzie.
- Dopytuj o skutki odpowiedzi przeczącej. Przykład: „osoba na wózku nie wejdzie do budynku” → „Jak szkoła może obsłużyć taką osobę: przed wejściem, e-mailem, telefonicznie?”
- Gdy odpowiedź jest częściowa, dopytaj o brakującą część, zanim przejdziesz dalej.
- Zaczynaj od pytań, które rozgałęziają wywiad: wejście, kondygnacje i winda, tłumacz PJM.
- Pytaj zwykłym językiem, bez numerów pytań i źródeł. Co kilka odpowiedzi pokaż krótko, co już zapisałeś.

## Przykład

Wejście (fragment sekcji):

```html
<div id="a11y-architektura"><h3>Dostępność architektoniczna</h3>
<p>Budynek szkoły jest dostosowany dla osób niepełnosprawnych.<br>- podjazd<br>- toaleta</p></div>
```

Oczekiwany wynik (skrót):

- Błąd: brak adresu siedziby (A1.1).
- Ogólnik: „dostosowany” bez konkretu (C1). Pytania: którym wejściem prowadzi podjazd (A2.2)? Czy osoba na wózku dostanie się na piętra (A3.1)? Gdzie jest toaleta (A3.6)?
- Słownictwo: „osób niepełnosprawnych” → „osób z niepełnosprawnościami” (C5).
- Znaczniki: lista zrobiona z `<br>` i myślników → `ul` (D2). Brak nagłówka `h4` z adresem (D1).
- Brak: pies asystujący (A5.1), schody, winda, oznaczenia (A3.2–A3.4).

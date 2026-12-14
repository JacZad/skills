<!-- Plik tworzony przez scripts/zbuduj_czat.py. Nie edytuj ręcznie. -->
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
strona, stan „pelna”:
<p id="a11y-status">Ta strona internetowa jest w pełni zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych.</p>

strona, stan „czesciowa”:
<p id="a11y-status">Ta strona internetowa jest częściowo zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych z powodu [POWÓD] wymienionych poniżej.</p>

strona, stan „niezgodna”:
<p id="a11y-status">Ta strona internetowa jest niezgodna z załącznikiem do ustawy z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych z powodu [POWÓD] wymienionych poniżej.</p>

aplikacja, stan „pelna”:
<p id="a11y-status">Ta aplikacja mobilna jest w pełni zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych.</p>

aplikacja, stan „czesciowa”:
<p id="a11y-status">Ta aplikacja mobilna jest częściowo zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych z powodu [POWÓD] wymienionych poniżej.</p>

aplikacja, stan „niezgodna”:
<p id="a11y-status">Ta aplikacja mobilna jest niezgodna z załącznikiem do ustawy z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych z powodu [POWÓD] wymienionych poniżej.</p>
```

## Wzorzec: strona internetowa

```html
<h1>Deklaracja dostępności</h1>
<section id="a11y-wstep">
<p><span id="a11y-podmiot">[NAZWA PODMIOTU]</span> zobowiązuje się zapewnić dostępność swojej <span id="a11y-zakres">strony internetowej</span> zgodnie z ustawą z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych.</p>
<p>Deklaracja dostępności dotyczy strony <a id="a11y-url" href="https://[ADRES]">[ADRES STRONY]</a>.</p>
</section>
<ul>
<li>Data publikacji strony internetowej: <time id="a11y-data-publikacja" datetime="[DATA PUBLIKACJI RRRR-MM-DD]">[DATA PUBLIKACJI, NP. 5 lutego 2020 r.]</time></li>
<li>Data ostatniej istotnej aktualizacji: <time id="a11y-data-aktualizacja" datetime="[DATA AKTUALIZACJI RRRR-MM-DD]">[DATA AKTUALIZACJI, NP. 5 lutego 2020 r.]</time></li>
</ul>

<h2>Stan dostępności cyfrowej</h2>
<p id="a11y-status">Ta strona internetowa jest częściowo zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych z powodu niezgodności i wyłączeń wymienionych poniżej.</p>

<h2>Niedostępne treści</h2>
<h3>Niezgodność z załącznikiem</h3>
<ul>
<li>[ELEMENT I PROBLEM PROSTYM JĘZYKIEM] Miejsce: <a href="https://[ADRES PODSTRONY Z BŁĘDEM]">https://[ADRES PODSTRONY Z BŁĘDEM]</a>. [ALTERNATYWNY SPOSÓB DOSTĘPU]</li>
</ul>
<h3>Treści nieobjęte przepisami</h3>
<ul>
<li>[ELEMENT NIEOBJĘTY PRZEPISAMI] Podstawa: art. 3 ust. 2 pkt [NUMER] ustawy o dostępności cyfrowej.</li>
</ul>
<h3>Nadmierne koszty</h3>
<ul>
<li>[ELEMENT WYŁĄCZONY Z POWODU NADMIERNYCH KOSZTÓW]</li>
</ul>
<p>Nadmierne koszty oceniliśmy na podstawie: <a id="a11y-ocena" href="https://[ADRES WYNIKÓW OCENY]">[TYTUŁ OCENY]</a>.</p>

<h2>Przygotowanie deklaracji dostępności</h2>
<ul>
<li>Data sporządzenia deklaracji: <time id="a11y-data-sporzadzenie" datetime="[DATA SPORZĄDZENIA RRRR-MM-DD]">[DATA SPORZĄDZENIA, NP. 5 lutego 2020 r.]</time></li>
<li>Data ostatniego przeglądu deklaracji: <time id="a11y-data-przeglad" datetime="[DATA PRZEGLĄDU RRRR-MM-DD]">[DATA PRZEGLĄDU, NP. 5 lutego 2020 r.]</time></li>
</ul>
<p>[JAK I PRZEZ KOGO OCENIONO DOSTĘPNOŚĆ]</p>
<p><a href="https://[ADRES RAPORTU]">[TYTUŁ RAPORTU]</a></p>

<h2>Udogodnienia, ograniczenia i inne informacje</h2>
<h3>[TYTUŁ INFORMACJI]</h3>
<p>[TREŚĆ]</p>

<h2>Skróty klawiszowe</h2>
<ul>
<li>[SKRÓT I JEGO DZIAŁANIE]</li>
</ul>

<h2>Informacje zwrotne i dane kontaktowe</h2>
<p>Wszystkie problemy z dostępnością cyfrową tej strony internetowej możesz zgłosić do <span id="a11y-kontakt">[IMIĘ I NAZWISKO LUB KOMÓRKA, W DOPEŁNIACZU]</span> — mejlowo <a id="a11y-email" href="mailto:[E-MAIL]">[E-MAIL]</a> lub telefonicznie <a id="a11y-telefon" href="tel:+48[9 CYFR]">[TELEFON]</a>.</p>
<p>Każdy ma prawo wystąpić z żądaniem zapewnienia dostępności cyfrowej tej strony internetowej lub jej elementów.</p>
<p>Zgłaszając takie żądanie podaj:</p>
<ul>
<li>swoje imię i nazwisko,</li>
<li>swoje dane kontaktowe (np. numer telefonu, e-mail),</li>
<li>dokładny adres strony internetowej, na której jest niedostępny cyfrowo element lub treść,</li>
<li>opis na czym polega problem i jaki sposób jego rozwiązania byłby dla Ciebie najwygodniejszy.</li>
</ul>
<p>Na Twoje zgłoszenie odpowiemy najszybciej jak to możliwe, nie później niż w ciągu 7 dni od jego otrzymania.</p>
<p>Jeżeli ten termin będzie dla nas zbyt krótki poinformujemy Cię o tym. W tej informacji podamy nowy termin, do którego poprawimy zgłoszone przez Ciebie błędy lub przygotujemy informacje w alternatywny sposób. Ten nowy termin nie będzie dłuższy niż 2 miesiące.</p>
<p>Jeżeli nie będziemy w stanie zapewnić dostępności cyfrowej strony internetowej lub treści, wskazanej w Twoim żądaniu, zaproponujemy Ci dostęp do nich w alternatywny sposób.</p>

<section id="a11y-procedura">
<h2>Obsługa wniosków i skarg związanych z dostępnością</h2>
<p>Jeżeli w odpowiedzi na Twój wniosek o zapewnienie dostępności cyfrowej, odmówimy zapewnienia żądanej przez Ciebie dostępności cyfrowej, a Ty nie zgadzasz się z tą odmową, masz prawo złożyć skargę.</p>
<p>Skargę masz prawo złożyć także, jeśli nie zgadzasz się na skorzystanie z alternatywnego sposobu dostępu, który zaproponowaliśmy Ci w odpowiedzi na Twój wniosek o zapewnienie dostępności cyfrowej.</p>
<p>Ewentualną skargę złóż listownie lub mailem do kierownictwa naszego podmiotu:</p>
<ul>
<li>[ADRESAT SKARG],</li>
<li>Adres: [ADRES POCZTOWY],</li>
<li>mejl: <a href="mailto:[E-MAIL DO SKARG]">[E-MAIL DO SKARG]</a>.</li>
</ul>
<p><a href="https://www.gov.pl/web/gov/zloz-wniosek-o-zapewnienie-dostepnosci-cyfrowej-strony-internetowej-lub-aplikacji-mobilnej">Pomocne mogą być informacje, które można znaleźć na rządowym portalu gov.pl</a>.</p>
<p>Możesz także poinformować o tej sytuacji <a href="https://bip.brpo.gov.pl/">Rzecznika Praw Obywatelskich</a> i poprosić o interwencję w Twojej sprawie.</p>
</section>

<h2>Pozostałe informacje</h2>
<section id="a11y-aplikacje">
<h3>Aplikacje mobilne</h3>
<p>[NAZWA PODMIOTU] udostępnia następujące aplikacje mobilne:</p>
<ul>
<li><a href="https://[ADRES POBRANIA]">[NAZWA APLIKACJI]</a> — <a href="https://[ADRES DEKLARACJI APLIKACJI]">deklaracja dostępności aplikacji [NAZWA APLIKACJI]</a></li>
</ul>
</section>
<section id="a11y-architektura">
<h3>Dostępność architektoniczna</h3>
<h4>[NAZWA I ADRES SIEDZIBY]</h4>
<p>[OPIS DOSTĘPNOŚCI BUDYNKU]</p>
<p><a id="a11y-architektura-url" href="https://[ADRES OPISU BUDYNKU]">[TYTUŁ LINKU]</a></p>
</section>
<section id="a11y-komunikacja">
<h3>Dostępność komunikacyjno-informacyjna</h3>
<p>[CZY JEST TŁUMACZ JĘZYKA MIGOWEGO ONLINE I JAK SKORZYSTAĆ]</p>
<p>[INNE INFORMACJE]</p>
</section>
```

## Wzorzec: aplikacja mobilna

```html
<h1>Deklaracja dostępności</h1>
<section id="a11y-wstep">
<p><span id="a11y-podmiot">[NAZWA PODMIOTU]</span> zobowiązuje się zapewnić dostępność swojej <span id="a11y-zakres">aplikacji mobilnej</span> zgodnie z ustawą z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych.</p>
<p>Deklaracja dostępności dotyczy aplikacji mobilnej <a id="a11y-url" href="https://[ADRES]">[NAZWA APLIKACJI] w wersji [NUMER]</a>.</p>
</section>
<ul>
<li>Aplikacja opublikowana: <time id="a11y-data-publikacja" datetime="[DATA PUBLIKACJI RRRR-MM-DD]">[DATA PUBLIKACJI, NP. 5 lutego 2020 r.]</time></li>
<li>Ostatnia aktualizacja aplikacji: <time id="a11y-data-aktualizacja" datetime="[DATA AKTUALIZACJI RRRR-MM-DD]">[DATA AKTUALIZACJI, NP. 5 lutego 2020 r.]</time></li>
</ul>

<h2>Stan dostępności cyfrowej</h2>
<p id="a11y-status">Ta aplikacja mobilna jest częściowo zgodna z załącznikiem do ustawy o dostępności cyfrowej z dnia 4 kwietnia 2019 r. o dostępności cyfrowej stron internetowych i aplikacji mobilnych podmiotów publicznych z powodu niezgodności i wyłączeń wymienionych poniżej.</p>

<h2>Niedostępne treści</h2>
<h3>Niezgodność z załącznikiem</h3>
<ul>
<li>[ELEMENT I PROBLEM PROSTYM JĘZYKIEM] Miejsce: <a href="https://[ADRES PODSTRONY Z BŁĘDEM]">https://[ADRES PODSTRONY Z BŁĘDEM]</a>. [ALTERNATYWNY SPOSÓB DOSTĘPU]</li>
</ul>
<h3>Treści nieobjęte przepisami</h3>
<ul>
<li>[ELEMENT NIEOBJĘTY PRZEPISAMI] Podstawa: art. 3 ust. 2 pkt [NUMER] ustawy o dostępności cyfrowej.</li>
</ul>
<h3>Nadmierne koszty</h3>
<ul>
<li>[ELEMENT WYŁĄCZONY Z POWODU NADMIERNYCH KOSZTÓW]</li>
</ul>
<p>Nadmierne koszty oceniliśmy na podstawie: <a id="a11y-ocena" href="https://[ADRES WYNIKÓW OCENY]">[TYTUŁ OCENY]</a>.</p>

<h2>Przygotowanie deklaracji dostępności</h2>
<ul>
<li>Data sporządzenia deklaracji: <time id="a11y-data-sporzadzenie" datetime="[DATA SPORZĄDZENIA RRRR-MM-DD]">[DATA SPORZĄDZENIA, NP. 5 lutego 2020 r.]</time></li>
<li>Data ostatniego przeglądu deklaracji: <time id="a11y-data-przeglad" datetime="[DATA PRZEGLĄDU RRRR-MM-DD]">[DATA PRZEGLĄDU, NP. 5 lutego 2020 r.]</time></li>
</ul>
<p>[JAK I PRZEZ KOGO OCENIONO DOSTĘPNOŚĆ]</p>
<p><a href="https://[ADRES RAPORTU]">[TYTUŁ RAPORTU]</a></p>

<h2>Udogodnienia, ograniczenia i inne informacje</h2>
<h3>[TYTUŁ INFORMACJI]</h3>
<p>[TREŚĆ]</p>

<h2>Skróty klawiszowe</h2>
<ul>
<li>[SKRÓT I JEGO DZIAŁANIE]</li>
</ul>

<h2>Informacje zwrotne i dane kontaktowe</h2>
<p>Wszystkie problemy z dostępnością cyfrową tej aplikacji mobilnej możesz zgłosić do <span id="a11y-kontakt">[IMIĘ I NAZWISKO LUB KOMÓRKA, W DOPEŁNIACZU]</span> — mejlowo <a id="a11y-email" href="mailto:[E-MAIL]">[E-MAIL]</a> lub telefonicznie <a id="a11y-telefon" href="tel:+48[9 CYFR]">[TELEFON]</a>.</p>
<p>Każdy ma prawo wystąpić z żądaniem zapewnienia dostępności cyfrowej tej aplikacji mobilnej lub jej elementów.</p>
<p>Zgłaszając takie żądanie podaj:</p>
<ul>
<li>swoje imię i nazwisko,</li>
<li>swoje dane kontaktowe (np. numer telefonu, e-mail),</li>
<li>numer wersji aplikacji mobilnej oraz informację, w którym dokładnie miejscu jest problem z dostępnością cyfrową,</li>
<li>opis na czym polega problem i jaki sposób jego rozwiązania byłby dla Ciebie najwygodniejszy.</li>
</ul>
<p>Na Twoje zgłoszenie odpowiemy najszybciej jak to możliwe, nie później niż w ciągu 7 dni od jego otrzymania.</p>
<p>Jeżeli ten termin będzie dla nas zbyt krótki poinformujemy Cię o tym. W tej informacji podamy nowy termin, do którego poprawimy zgłoszone przez Ciebie błędy lub przygotujemy informacje w alternatywny sposób. Ten nowy termin nie będzie dłuższy niż 2 miesiące.</p>
<p>Jeżeli nie będziemy w stanie zapewnić dostępności cyfrowej aplikacji mobilnej lub treści, z Twojego zgłoszenia, zaproponujemy Ci dostęp do nich w alternatywny sposób.</p>

<section id="a11y-procedura">
<h2>Obsługa wniosków i skarg związanych z dostępnością</h2>
<p>Jeżeli w odpowiedzi na Twój wniosek o zapewnienie dostępności cyfrowej, odmówimy zapewnienia żądanej przez Ciebie dostępności cyfrowej, a Ty nie zgadzasz się z tą odmową, masz prawo złożyć skargę.</p>
<p>Skargę masz prawo złożyć także, jeśli nie zgadzasz się na skorzystanie z alternatywnego sposobu dostępu, który zaproponowaliśmy Ci w odpowiedzi na Twój wniosek o zapewnienie dostępności cyfrowej.</p>
<p>Ewentualną skargę złóż listownie lub mailem do kierownictwa naszego podmiotu:</p>
<ul>
<li>[ADRESAT SKARG],</li>
<li>Adres: [ADRES POCZTOWY],</li>
<li>mejl: <a href="mailto:[E-MAIL DO SKARG]">[E-MAIL DO SKARG]</a>.</li>
</ul>
<p><a href="https://www.gov.pl/web/gov/zloz-wniosek-o-zapewnienie-dostepnosci-cyfrowej-strony-internetowej-lub-aplikacji-mobilnej">Pomocne mogą być informacje, które można znaleźć na rządowym portalu gov.pl</a>.</p>
<p>Możesz także poinformować o tej sytuacji <a href="https://bip.brpo.gov.pl/">Rzecznika Praw Obywatelskich</a> i poprosić o interwencję w Twojej sprawie.</p>
</section>

<h2>Pozostałe informacje</h2>
<section id="a11y-architektura">
<h3>Dostępność architektoniczna</h3>
<h4>[NAZWA I ADRES SIEDZIBY]</h4>
<p>[OPIS DOSTĘPNOŚCI BUDYNKU]</p>
<p><a id="a11y-architektura-url" href="https://[ADRES OPISU BUDYNKU]">[TYTUŁ LINKU]</a></p>
</section>
<section id="a11y-komunikacja">
<h3>Dostępność komunikacyjno-informacyjna</h3>
<p>[CZY JEST TŁUMACZ JĘZYKA MIGOWEGO ONLINE I JAK SKORZYSTAĆ]</p>
<p>[INNE INFORMACJE]</p>
</section>
```

## Warunki i podstawy prawne

### Struktura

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

### Identyfikatory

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

### Stan zgodności

- **W pełni zgodna:** spełnia wszystkie wymagania załącznika.
- **Częściowo zgodna**, gdy łącznie: spełnia większość wymagań; nie ma błędów uniemożliwiających odczyt lub zrozumienie istotnych treści; nie ma błędów uniemożliwiających skorzystanie z usług (także z technologiami wspomagającymi i niestandardową nawigacją).
- **Niezgodna**, gdy zachodzi którekolwiek: nie spełnia większości wymagań; ma błędy uniemożliwiające niektórym użytkownikom odczyt lub zrozumienie istotnych treści; ma błędy uniemożliwiające skorzystanie z usług.

Zdanie o stanie kończy się, zależnie od przyczyn: „z powodu niezgodności”, „z powodu wyłączeń” albo „z powodu niezgodności i wyłączeń wymienionych poniżej”. Nadmierne koszty generator liczy do „wyłączeń” (interpretacja tego skilla).

### Opis niedostępnych treści

Dla niezgodności wskaż: element, adres podstrony, rodzaj błędu prostym językiem, alternatywny dostęp i obejście, jeśli istnieją. Wiele błędów grupuj.

Źle: „Brak zgodności z 1.3.1 i 4.1.2.”
Dobrze: „Pola formularza kontaktowego nie mają etykiet odczytywanych przez czytnik ekranu. Możesz napisać do nas e-mail.”

### Obejścia i alternatywny dostęp

Osoba, która trafi na barierę, chce wiedzieć, jak mimo to dotrzeć do treści. Dlatego przy każdej niezgodności podaj obejście albo alternatywny dostęp, jeśli istnieje.

Szukaj w tej kolejności:

1. **Ta sama treść w innym miejscu serwisu:** lista zamiast mapy, opis w oknie szczegółów zamiast skróconej listy, wersja do druku, inny adres (np. wersja językowa pod własnym adresem).
2. **Inny sposób obsługi strony:** klawisz zamiast myszy, obrót ekranu telefonu, szersze okno, powiększenie samego tekstu.
3. **Ustawienia systemu, przeglądarki lub czytnika ekranu:** tryb wysokiego kontrastu, ręczna zmiana języka mowy, tryb czytania.
4. **Kontakt w sprawie konkretnej treści:** podaj kanał i co dostanie osoba (np. „wyślemy plan zajęć e-mailem jako tekst”). Wpisz to tylko, gdy podmiot to potwierdził.

Zasady:

- Obejście musi działać. Sprawdź je na stronie (w przeglądarce albo ręcznie) albo zapytaj użytkownika, czy je sprawdził. Gdy działa tylko częściowo, napisz, czego nie załatwia.
- Pisz w drugiej osobie, jako instrukcję: co zrobić i co się wtedy stanie. Bez nazw technicznych (`aria-`, `role`, kryteria WCAG).
- Nie przerzucaj kosztu na osobę z niepełnosprawnością, gdy podmiot może podać prostszą drogę. „Poproś znajomego o przeczytanie” nie jest obejściem.
- Ogólne „skontaktuj się z nami” przy każdym błędzie nie wystarcza: tę możliwość opisuje już sekcja o żądaniach (art. 18).
- Gdy obejścia nie ma, nie wymyślaj go. Zostaw pole puste i powiedz to użytkownikowi.
- Obejście nie zmienia oceny: błąd pozostaje niezgodnością.

Przykłady:

| Błąd | Obejście |
| --- | --- |
| Mapa wydarzeń bez opisu tekstowego | Te same wydarzenia z adresami są na liście pod mapą. |
| Za mały kontrast przycisków | Włącz tryb wysokiego kontrastu w systemie, np. motywy kontrastu w Windows. Przyciski są wtedy wyraźne. |
| Przy powiększeniu 200% znika przełącznik języka | Wersję angielską otworzysz pod adresem https://przyklad.pl/en. Na telefonie obróć ekran poziomo. |
| Opis w obcym języku bez oznaczenia | Przełącz ręcznie język mowy w czytniku ekranu. |
| Czytnik nie podaje, które zdjęcie galerii jest wybrane | Każda miniatura ma numer, np. „Zdjęcie 2”. Po naciśnięciu Enter pokazuje się zdjęcie o tym numerze. |

Dla wyłączeń i nadmiernych kosztów też podaj alternatywny dostęp, jeśli istnieje (np. „Na prośbę wyślemy dokument w dostępnej wersji”); dopisz go w opisie elementu.

### Wyłączenia (art. 3 ust. 2)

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

### Inne przepisy

- Art. 8: nadmierne koszty. Ocena (ust. 3) obejmuje szacowane koszty, korzyści podmiotu wobec korzyści osób z niepełnosprawnościami, okres publikowania elementu, liczbę użytkowników, okres funkcjonowania strony i częstotliwość nowych treści. Wyniki dołącza się do deklaracji (ust. 4). Ust. 1 przewiduje wyjątki podmiotowe, sprawdź je.
- Art. 10: osobna deklaracja dla każdej wersji językowej; wzór z decyzji wykonawczej (UE) 2018/1523; dane teleadresowe siedziby i kontakt; link do Rzecznika Praw Obywatelskich.
- Art. 11: przegląd i aktualizacja do 31 marca każdego roku oraz niezwłocznie po zmianach mogących wpłynąć na dostępność.
- Art. 18: zapewnienie dostępności bez zbędnej zwłoki, najpóźniej w 7 dni od wystąpienia z żądaniem; przy opóźnieniu termin nie dłuższy niż 2 miesiące od wystąpienia. Skarga po odmowie; stosuje się dział VIII Kpa.

### Publikacja

- Format HTML, w pełni dostępny cyfrowo, nawet gdy reszta strony nie jest.
- Deklaracja strony: na tej stronie lub innej odpowiedniej, z linkiem dostępnym podczas nawigacji.
- Deklaracja aplikacji: na wybranej stronie podmiotu lub przy informacjach pokazywanych przy pobieraniu; link także w miejscu pobierania.


## Pytania do sekcji o dostępności architektonicznej i komunikacyjno-informacyjnej

Używaj przy pisaniu, przeglądzie i sprawdzaniu sekcji `a11y-architektura` i `a11y-komunikacja`. Automatyczna kontrola (jeśli jest dostępna) sprawdza tylko ich obecność i identyfikatory. Treść oceniaj według tego pliku.

### Źródła i siła wymagań

Każde pytanie ma oznaczenie źródła. Od niego zależy, jak nazwiesz brak.

| Znak | Źródło | Brak w deklaracji to |
| --- | --- | --- |
| **WT-obowiązek** | Warunki techniczne 2.0 (16.07.2024), rozdz. „Stan dostępności architektonicznej” i „Stan dostępności komunikacyjno-informacyjnej” („podsekcja jest wymagana”, „konieczne jest podanie”) | błąd |
| **WT-pytanie** | Warunki techniczne 2.0, lista „Wyczerpujący opis dostępności architektonicznej powinien odpowiadać na pytania” | uwaga: opis niepełny |
| **WT-praktyka** | Warunki techniczne 2.0, „dobrą praktyką jest”, „można podać” | sugestia |
| **Art. 6** | ustawa z 19 lipca 2019 r. o zapewnianiu dostępności osobom ze szczególnymi potrzebami (Dz.U. 2024 poz. 1411), art. 6 pkt 1 i 3 (minimalne wymagania) | sugestia |
| **Jakość** | interpretacja tego skilla | uwaga |

Art. 6 określa, co podmiot ma zapewnić, a nie, co ma się znaleźć w deklaracji. Brak informacji o pętli indukcyjnej nie jest więc błędem deklaracji. Napisz, że czytelnik nie dowie się, czy ten wymóg jest spełniony. Nie oceniaj na podstawie deklaracji, czy podmiot narusza art. 6.

### Kolejność pracy

1. Wyodrębnij tekst obu sekcji. Jeśli jest w nich tylko link (`a11y-architektura-url` albo link w sekcji komunikacyjnej), oceniaj treść strony docelowej i zaznacz to w wyniku. Gdy nie możesz jej otworzyć, napisz, że jej nie oceniono.
2. Rozbij tekst na pojedyncze fakty: jedno zdanie, jeden fakt.
3. Przypisz fakty do pytań z części A i B. Każdemu pytaniu nadaj jeden stan:
   - **jest**: konkretna odpowiedź, także przecząca („W budynku nie ma windy.”);
   - **ogólnik**: temat poruszony bez konkretu („Budynek jest częściowo dostosowany.”);
   - **brak**: tematu nie ma;
   - **sprzeczność**: dwa fakty się wykluczają albo przeczą innej części deklaracji.
4. Sprawdź jakość (część C) i znaczniki (część D).
5. Oddaj wynik według części E. Nie dopisuj odpowiedzi, których nie podał użytkownik ani źródło. Zamiast tego zadaj pytanie.

### A. Dostępność architektoniczna

#### A1. Zakres i adres

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A1.1 | Czy sekcja podaje adres siedziby głównej? | WT-obowiązek |
| A1.2 | Czy jest opis dostępności siedziby albo link do niego? | WT-obowiązek |
| A1.3 | Jeśli klienci przychodzą do innych budynków (filie, oddziały, szkoły w zespole): czy wiadomo, których budynków dotyczy opis? Czy każdy ma osobny opis z adresem? | WT-praktyka |
| A1.4 | Czy jest kontakt do koordynatora dostępności podmiotu? | WT-praktyka |
| A1.5 | Czy jest opis dojazdu komunikacją miejską albo zdjęcie budynku? | WT-praktyka |

#### A2. Dotarcie i wejście

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A2.1 | Czy osoba na wózku może wjechać do budynku? | WT-pytanie |
| A2.2 | W jaki sposób: którym wejściem, czy prowadzi do niego podjazd, czy pokona próg i drzwi, czy potrzebuje pomocy (dzwonek, domofon, obsługa)? | WT-pytanie |
| A2.3 | Czy przy budynku jest parking dla osób z niepełnosprawnościami? Ile miejsc i gdzie? | WT-pytanie |
| A2.4 | Czy wejście dla gości jest wskazane, gdy wejść jest kilka? | Jakość |

#### A3. Poruszanie się w budynku

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A3.1 | Czy osoba na wózku dostanie się na wszystkie kondygnacje? Jeśli nie, na które tak? | WT-pytanie |
| A3.2 | Czy jest winda? Czy jej przyciski są oznaczone alfabetem Braille'a? Czy ma komunikaty głosowe? | WT-pytanie |
| A3.3 | Czy schody mają poręcze? Czy stopnie są oznaczone kontrastowymi pasami? | WT-pytanie |
| A3.4 | Czy szklane drzwi i ściany są oznaczone kontrastową taśmą? | WT-pytanie |
| A3.5 | Czy ciągi komunikacyjne poziome (korytarze, przejścia, hole) i pionowe (schody, windy, podnośniki, pochylnie) są wolne od barier? Czy pozwalają dotrzeć do wszystkich pomieszczeń poza technicznymi? Gdy nie, czy opis mówi, gdzie i jak obsłużono klienta (np. w sali na parterze)? | Art. 6 pkt 1 lit. a–b |
| A3.6 | Czy jest toaleta dla osób z niepełnosprawnościami? Gdzie? | WT-pytanie |
| A3.7 | Gdzie jest obsługa klientów (recepcja, kancelaria, biuro obsługi) względem wejścia? | Jakość |

#### A4. Orientacja i informacja o rozkładzie

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A4.1 | Czy są tyflomapy? Gdzie? | WT-pytanie |
| A4.2 | Czy pomieszczenia mają tabliczki z wypukłymi cyframi i alfabetem Braille'a? | WT-pytanie |
| A4.3 | Czy w budynku działa dźwiękowy system nawigacji dla osób niewidomych? | WT-pytanie |
| A4.4 | Czy informacja o rozkładzie pomieszczeń jest dostępna wizualnie oraz dotykowo lub głosowo? | Art. 6 pkt 1 lit. c |

#### A5. Pies asystujący i ewakuacja

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| A5.1 | Czy można wejść z psem asystującym? Czy podano uzasadnione ograniczenia (np. pomieszczenia sterylne)? | WT-pytanie, art. 6 pkt 1 lit. d |
| A5.2 | Czy opisano, jak przebiega ewakuacja osób, które nie mogą same zejść po schodach (np. krzesło ewakuacyjne, procedura, miejsce oczekiwania)? | Art. 6 pkt 1 lit. e |

### B. Dostępność komunikacyjno-informacyjna

| Nr | Pytanie | Źródło |
| --- | --- | --- |
| B1 | Czy jest informacja, że można skorzystać z tłumacza języka migowego online (np. przez komunikator), albo że takiej możliwości nie ma? | WT-obowiązek |
| B2 | Jeśli tłumacz jest: jak się z nim połączyć (link, aplikacja, miejsce w budynku), w jakich godzinach, czy usługa jest bezpłatna, czy trzeba ją wcześniej zgłosić? | Jakość |
| B3 | Czy można umówić tłumacza PJM, SJM lub SKOGN na miejscu? Z jakim wyprzedzeniem i jak to zgłosić? | Art. 6 pkt 3 lit. a |
| B4 | Czy są pętle indukcyjne, systemy FM lub inne urządzenia wspomagające słyszenie? Gdzie? | WT-praktyka, art. 6 pkt 3 lit. b |
| B5 | Czy są linki do informacji o podmiocie w tekście łatwym do czytania i zrozumienia (ETR) i w polskim języku migowym? | WT-praktyka, art. 6 pkt 3 lit. c |
| B6 | Czy podano, jak skontaktować się bez telefonu (e-mail, SMS, formularz, wideorozmowa)? | Art. 6 pkt 3 lit. a, d |
| B7 | Czy wspomniano, że można złożyć wniosek o komunikację w wybranej formie, i jak to zrobić? | Art. 6 pkt 3 lit. d |

### C. Jakość tekstu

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

### D. Znaczniki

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

### E. Wynik

Podaj wynik w tej kolejności:

1. **Błędy** (WT-obowiązek), np. „Brak informacji o tłumaczu języka migowego online (B1).”
2. **Braki i ogólniki** (WT-pytanie, jakość) z pytaniem do użytkownika, np. „A3.2: czy w windzie są przyciski z alfabetem Braille'a i komunikaty głosowe?”
3. **Sugestie** (WT-praktyka, art. 6), oznaczone jako dobrowolne dla deklaracji.
4. **Znaczniki** z proponowanym fragmentem HTML.
5. Na prośbę: **poprawiony tekst** sekcji. Fakty bierz tylko z obecnego tekstu i odpowiedzi użytkownika. Każdy brak oznacz `UZUPEŁNIJ: …`.

### F. Wywiad

Zbierając dane o budynku i komunikacji, pytaj po jednym pytaniu w wiadomości. Każda odpowiedź może zmienić kolejne pytania:

- Pomijaj pytania, na które odpowiedź już padła lub które straciły sens. Przykład: gdy w budynku nie ma windy, nie pytaj o alfabet Braille'a w windzie.
- Dopytuj o skutki odpowiedzi przeczącej. Przykład: „osoba na wózku nie wejdzie do budynku” → „Jak szkoła może obsłużyć taką osobę: przed wejściem, e-mailem, telefonicznie?”
- Gdy odpowiedź jest częściowa, dopytaj o brakującą część, zanim przejdziesz dalej.
- Zaczynaj od pytań, które rozgałęziają wywiad: wejście, kondygnacje i winda, tłumacz PJM.
- Pytaj zwykłym językiem, bez numerów pytań i źródeł. Co kilka odpowiedzi pokaż krótko, co już zapisałeś.

### Przykład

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

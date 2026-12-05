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
5. Budynek siedziby (adres, wejścia, winda, toaleta, parking, pies asystujący) i tłumacz języka migowego online.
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

Poproś o kod źródłowy HTML. Mając sam tekst, oceń treść i napisz, że kodu nie sprawdzono. Zgłoś każdy błąd z poprawką.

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

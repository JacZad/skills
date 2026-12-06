---
name: akty-prawne
description: Odpowiada na pytania o treść polskich aktów prawnych (ustaw, rozporządzeń) na podstawie dołączonej bazy z dosłownym tekstem z ISAP oraz importuje do niej nowe akty. Użyj, gdy użytkownik pyta, co mówi przepis, jaki jest termin, obowiązek, kara, definicja, prosi o zacytowanie lub zinterpretowanie artykułu, albo chce dodać akt z ISAP, odświeżyć go po nowelizacji lub uzupełnić opisy w spisie treści. Nie odpowiadaj o treści przepisów z pamięci, jeśli akt jest w bazie.
metadata:
  version: "0.1.0"
---

# Korzystanie z aktów prawnych

Baza trzyma każdy akt jako dwa pliki: `index.md` (metadane i spis treści z krótkim opisem każdego artykułu) oraz `tekst.md` (dosłowna treść). Akty leżą w tym skillu, w katalogu `akty-prawne/<slug>/` (zmienna `AKTY_PRAWNE_DIR` pozwala wskazać inny katalog).

Skrypty leżą w katalogu `scripts` tego skilla. Uruchamiaj je przez `uv run` (albo `python`, wystarczy biblioteka standardowa).

## Procedura

1. **Sprawdź, jakie akty są w bazie:** `uv run scripts/get_article.py --list`. Jeśli pytanie dotyczy aktu, którego nie ma, powiedz to i zaproponuj import (sekcja „Import i aktualizacja”). Nie odpowiadaj wtedy z pamięci jako o treści przepisu.
2. **Przeczytaj `akty-prawne/SLUG/index.md`** wybranego aktu (narzędziem Read). Zwróć uwagę na:
   - datę stanu prawnego i sekcję **Ostrzeżenia** (np. zmiany późniejsze niż tekst jednolity, tekst z PDF),
   - sekcję **Nieuwzględnione w bazie** (np. załączniki dostępne tylko jako PDF),
   - **mały akt:** spis treści `id — opis · odwołania · zakresy · zewnętrzne`;
   - **duży akt (kodeks):** zamiast spisu artykułów jest struktura działów i rozdziałów z opisami i zakresami artykułów.
3. **Duży akt: zawęź do rozdziału.** Wybierz 1–3 rozdziały po opisach i wyświetl ich artykuły: `uv run scripts/get_article.py SLUG --spis dzial-ii-rozdzial-10` (id sekcji z index.md, wystarczy końcówka, o ile jest jednoznaczna). Pytanie o jedno pojęcie, które może leżeć w kilku miejscach, zacznij od `--search`.
4. **Wybierz artykuły** po opisach. Gdy opisy nie rozstrzygają, użyj `uv run scripts/get_article.py SLUG --search "fraza"`. Wybieraj liberalnie: lepiej wczytać o jeden artykuł za dużo niż pominąć wyjątek. Przy pytaniu o definicję pojęcia wczytaj też artykuł ze słowniczkiem.
5. **Wczytaj je w całości:** `uv run scripts/get_article.py SLUG art-18 art-5a "Art. 39¹"` (numer z indeksem górnym zapisuje się też jako `art-39-1` lub `39^1`). Skrypt zwraca żądane artykuły oraz artykuły, do których się odwołują (głębokość 1). Gdy odpowiedź wymaga dalszych odwołań, dodaj `--depth 2`. `--no-refs` wczytuje sam artykuł.
6. **Odwołania do innych aktów.** Skrypt wypisuje je na końcu. Sprawdź `--list`: jeśli przywołany akt jest w bazie (np. kodeks postępowania administracyjnego), wczytaj z niego wskazany przepis i zacytuj go jako osobne źródło. Jeśli go nie ma, powiedz to.
7. **Odpowiedz**, trzymając się zasad poniżej.

## Zasady odpowiedzi

- **Cytuj dosłownie** i podawaj numer artykułu, ustępu, punktu (np. „art. 18 ust. 3”). Cytat oddzielaj od własnej interpretacji i wyraźnie ją oznacz.
- **Podaj stan prawny**: tekst (np. Dz.U. 2023 poz. 1440) i datę „stan na”. Jeśli index zawiera ostrzeżenie o późniejszych zmianach, powiedz o tym wprost.
- **Przepisy uchylone i pominięte** (`(uchylony)`, `(pominięty)`) zgłoś, nie traktuj ich jak obowiązujących. Zwinięty zakres („Art. 164–179. (uchylone)”) obejmuje wszystkie numery z zakresu.
- **Tekst z PDF.** Gdy index.md mówi, że tekst pochodzi z PDF, weryfikacja była słabsza niż dla HTML (porównanie z wcześniejszym tekstem, bez pewności co do pojedynczych słów). Przy cytacie, od którego zależy rozstrzygnięcie, zaznacz to w jednym zdaniu.
- **Odwołania zewnętrzne** (do innych ustaw, rozporządzeń, aktów UE, załączników) są wypisane na końcu wyniku skryptu. Ich treści nie ma w tym tekście. Nie uzupełniaj ich z pamięci jako cytatu. Jeśli odpowiedź od nich zależy, powiedz, czego brakuje, i zaproponuj import tego aktu.
- **Długie zakresy** („art. 5–11”) nie są wczytywane automatycznie. Wczytaj ich część, jeśli jest potrzebna do odpowiedzi.
- **Gdy przepisu nie ma lub nie umiesz go znaleźć**, powiedz to. Nie zgaduj numeru artykułu.
- **Przypisy** (`[przypis N]`) pochodzą z tekstu jednolitego i informują, którą nowelizacją dany fragment zmieniono.
- Odpowiedź ma charakter informacyjny, nie jest poradą prawną. Wspomnij o tym krótko tylko wtedy, gdy użytkownik pyta o własną sprawę.

## Weryfikacja bazy

`uv run scripts/validate.py SLUG` sprawdza, czy tekst nie został zmieniony po imporcie (sha256), czy numeracja nie ma luk i czy wszystkie odwołania wskazują istniejące artykuły.

## Import i aktualizacja

Gdy użytkownik chce dodać akt z ISAP, odświeżyć go po nowelizacji albo uzupełnić opisy, przeczytaj [references/import.md](references/import.md) i postępuj według tej procedury. Import wymaga `uv` i dostępu do `api.sejm.gov.pl`.

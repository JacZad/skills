# Zasady pracy w repozytorium a11y-skills

Ten plik czytają ludzie i agenci AI pracujący nad repozytorium.

## Cel

Repozytorium zawiera skille dla agentów AI wspierające dostępność cyfrową. Każdy skill ma działać w różnych agentach (Claude, Copilot, Codex, Hermes i innych), więc trzymamy się wyłącznie specyfikacji Agent Skills: https://agentskills.io/specification

## Wymagania dla skilla

- Katalog: `skills/<nazwa>/`, plik `SKILL.md` w środku.
- `name`: 1–64 znaki, tylko `a-z`, `0-9` i `-`, bez myślnika na początku/końcu i bez `--`. Identyczny z nazwą katalogu.
- `description`: 1–1024 znaki. Mówi, co skill robi i kiedy go użyć. Zawiera słowa kluczowe, po których agent rozpozna zadanie (np. „WCAG”, „audyt”, „kontrast”, „ARIA”, „deklaracja dostępności”).
- Wersja: `metadata.version` w formacie `X.Y.Z` w cudzysłowie (np. `"0.1.0"`), wymagana przez walidator. Przy zmianie skilla podnieś ją: poprawka → Z, nowa funkcja lub zmiana zachowania → Y, zmiana niezgodna wstecz (np. inny format danych wejściowych) → X.
- Opcjonalnie: `license`, `compatibility` (tylko gdy skill ma realne wymagania środowiskowe), `metadata` (mapa string → string, np. `version`, `author`).
- Nie używamy pól specyficznych dla jednego agenta. `allowed-tools` jest eksperymentalne, dodajemy je tylko z uzasadnieniem.
- Skill jest samowystarczalny: dane, których potrzebuje (akty, grafiki, wzorce), leżą w skillu (`assets/` lub własny katalog danych). Dane z zewnętrznego źródła mają skrypt odświeżania w `scripts/`. Nie dzielimy funkcji na skille zależne od siebie, bo specyfikacja nie przewiduje zależności.
- Licencja: `license: MIT (scripts/), CC-BY-SA-4.0 (pozostałe pliki); zob. LICENSE.txt` i plik `LICENSE.txt` w skillu. Materiały cudzego autorstwa opisujemy w nim osobno (autor, licencja, źródło).
- Skill, który ma działać tylko na wyraźną prośbę, mówi to w `description` (np. „Użyj tylko wtedy, gdy użytkownik wprost prosi o …”).

## Pisanie treści

- `SKILL.md` poniżej 500 linii (zalecane < 5000 tokenów). Szczegóły przenosimy do `references/`.
- Odwołania do plików względne i najwyżej jeden poziom w głąb (`references/wcag-2.2.md`, nie łańcuchy odwołań).
- Instrukcje imperatywne, krok po kroku, z przykładami wejścia i wyjścia oraz przypadkami brzegowymi.
- Nie tłumaczymy agentowi podstaw, które zna. Dodajemy to, czego nie wie lub w czym się myli: konkretne kryteria sukcesu, typowe błędy, polskie wymagania prawne, kolejność kroków audytu.
- Powołania na normy podajemy z numerem kryterium (np. WCAG 2.2, 1.4.3) i wersją dokumentu.
- Skrypty w `scripts/` są samodzielne, z jasnymi komunikatami błędów. Python: zależności w nagłówku PEP 723, uruchamiane przez `uv run`.

## Przed commitem

```bash
uv run scripts/validate_skills.py
```

Po dodaniu skilla zaktualizuj tabelę w README.md i listy skilli w `.github/ISSUE_TEMPLATE/*.yml`. Plugin `a11y` (`.claude-plugin/`) i paczki .zip znajdują nowe skille same.

## Wydanie

1. Sprawdź, czy zmienione skille mają podniesione `metadata.version`. Podnieś wersję w `.claude-plugin/plugin.json` (wersja całego zestawu) i zrób commit.
2. `git tag vX.Y.Z && git push origin vX.Y.Z`.
3. GitHub Actions (`.github/workflows/wydanie.yml`) buduje paczki i tworzy wydanie. Lokalnie paczki zbudujesz przez `uv run scripts/zbuduj_paczki.py`.

## Konwencje

- Gałąź domyślna: `main`.
- Wiadomości commitów w trybie rozkazującym, np. `Dodaj skill audit-wcag`.
- Końce linii: LF (wymuszone w `.gitattributes`).

# Zasady pracy w repozytorium a11y-skills

Ten plik czytają ludzie i agenci AI pracujący nad repozytorium.

## Cel

Repozytorium zawiera skille dla agentów AI wspierające dostępność cyfrową. Każdy skill ma działać w różnych agentach (Claude, Copilot, Codex, Hermes i innych), więc trzymamy się wyłącznie specyfikacji Agent Skills: https://agentskills.io/specification

## Wymagania dla skilla

- Katalog: `skills/<nazwa>/`, plik `SKILL.md` w środku.
- `name`: 1–64 znaki, tylko `a-z`, `0-9` i `-`, bez myślnika na początku/końcu i bez `--`. Identyczny z nazwą katalogu.
- `description`: 1–1024 znaki. Mówi, co skill robi i kiedy go użyć. Zawiera słowa kluczowe, po których agent rozpozna zadanie (np. „WCAG”, „audyt”, „kontrast”, „ARIA”, „deklaracja dostępności”).
- Opcjonalnie: `license`, `compatibility` (tylko gdy skill ma realne wymagania środowiskowe), `metadata` (mapa string → string, np. `version`, `author`).
- Nie używamy pól specyficznych dla jednego agenta. `allowed-tools` jest eksperymentalne, dodajemy je tylko z uzasadnieniem.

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

Po dodaniu skilla zaktualizuj tabelę w README.md i listy skilli w `.github/ISSUE_TEMPLATE/*.yml`.

## Konwencje

- Gałąź domyślna: `main`.
- Wiadomości commitów w trybie rozkazującym, np. `Dodaj skill audit-wcag`.
- Końce linii: LF (wymuszone w `.gitattributes`).

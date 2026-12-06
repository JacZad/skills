# a11y-skills

Zestaw skilli dla agentów AI, które pomagają projektować, tworzyć i audytować dostępne produkty cyfrowe (WCAG 2.2, EN 301 549, polska ustawa o dostępności cyfrowej).

Skille są zgodne z otwartą specyfikacją [Agent Skills](https://agentskills.io/specification), więc działają w agentach, które ją obsługują: Claude (Claude Code, aplikacja Claude), GitHub Copilot, OpenAI Codex, Hermes i innych.

> Status: wersja robocza, repozytorium prywatne.

## Struktura

```
a11y-skills/
├── skills/                 # gotowe skille, każdy w osobnym katalogu
│   └── <nazwa-skilla>/
│       ├── SKILL.md        # wymagany: frontmatter + instrukcje
│       ├── references/     # opcjonalnie: wiedza ładowana na żądanie
│       ├── scripts/        # opcjonalnie: skrypty wykonywalne
│       └── assets/         # opcjonalnie: szablony, dane
├── templates/SKILL.md      # szablon nowego skilla
├── LICENSE                 # MIT (kod)
├── LICENSE-CONTENT         # CC BY-SA 4.0 (treści)
├── scripts/validate_skills.py
├── AGENTS.md               # zasady pracy w repo (dla ludzi i agentów)
└── .github/workflows/      # walidacja w CI
```

## Lista skilli

| Skill | Opis |
| --- | --- |
| [deklaracja-dostepnosci](skills/deklaracja-dostepnosci/SKILL.md) | Tworzenie, przegląd i sprawdzanie deklaracji dostępności (Warunki techniczne 2.0). Działa w terminalu i w czacie; Python opcjonalny. |
| [nadmierne-koszty](skills/nadmierne-koszty/SKILL.md) | Ocena nadmiernych kosztów z art. 8: przygotowanie i sprawdzenie. Bez skryptów. |
| [akty-prawne](skills/akty-prawne/SKILL.md) | Odpowiedzi o treść polskich ustaw na podstawie dosłownego tekstu z ISAP dołączonego do skilla (8 aktów, m.in. ustawa o dostępności cyfrowej, KPA) oraz import nowych aktów. Wyszukiwanie: Python, sama biblioteka standardowa; import: `uv` i dostęp do api.sejm.gov.pl. |
| [piktogramy-dostepnosci](skills/piktogramy-dostepnosci/SKILL.md) | Dodawanie piktogramów dostępności (CC BY-SA 4.0, Fundacja Kultury Bez Barier) do HTML, Markdown, Worda i plakatów, z tekstem alternatywnym i oznaczeniem licencji. Odświeżanie zestawu z GitHuba. |

## Czat bez instalacji

Dla ChatGPT, Gemini, Copilota, Claude i innych czatów: pobierz plik [deklaracja-dostepnosci](chat/deklaracja-dostepnosci.md) albo [nadmierne-koszty](chat/nadmierne-koszty.md), załącz go do rozmowy (albo wklej całą treść) i napisz np. „Przygotuj deklarację dostępności dla strony mojej biblioteki”.

Wynik przed publikacją musi sprawdzić człowiek. W bezpłatnych czatach nie wpisuj danych, których nie chcesz przekazywać dostawcy; pola można uzupełnić samodzielnie po otrzymaniu HTML.

Pliki czatu i wzorce HTML deklaracji są budowane ze źródeł skilli. Po zmianie skilla uruchom `uv run scripts/zbuduj_czat.py`.

## Instalacja

Skopiuj (lub podlinkuj) wybrany katalog z `skills/` do miejsca, w którym Twój agent szuka skilli:

| Agent | Skille projektu | Skille użytkownika |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
| Aplikacja Claude | Ustawienia → Skills → wgraj spakowany katalog (.zip) | |

Ścieżki dla poszczególnych agentów warto sprawdzić w ich aktualnej dokumentacji, bo się zmieniają.

## Licencje

- Kod (pliki w `scripts/`, także w skillach): [MIT](LICENSE).
- Treści (pozostałe pliki, m.in. `SKILL.md`, `references/`, `assets/`, szablony i dokumentacja): [CC BY-SA 4.0](LICENSE-CONTENT).

Autor: Jacek Zadrożny, 2026. Skill może zawierać materiały osób trzecich; źródła i szczegóły są w jego katalogu (`LICENSE.txt`, `references/`). Każdy skill ma własny `LICENSE.txt`, bo bywa kopiowany bez reszty repozytorium.

## Walidacja

```bash
uv run scripts/validate_skills.py
```

Skrypt sprawdza frontmatter każdego `SKILL.md` według specyfikacji (nazwa, opis, długości, zgodność nazwy z katalogiem) oraz zalecany limit 500 linii.

Testy skryptów: `uv run tests/test_deklaracja.py`.

## Tworzenie nowego skilla

1. Skopiuj `templates/SKILL.md` do `skills/<nazwa-skilla>/SKILL.md`.
2. Uzupełnij `name` (taki sam jak nazwa katalogu) i `description` (co robi i kiedy go użyć).
3. Uruchom walidację.
4. Dopisz skill do tabeli powyżej.

Szczegółowe zasady: [AGENTS.md](AGENTS.md).

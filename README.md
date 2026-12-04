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
├── scripts/validate_skills.py
├── AGENTS.md               # zasady pracy w repo (dla ludzi i agentów)
└── .github/workflows/      # walidacja w CI
```

## Lista skilli

| Skill | Opis |
| --- | --- |
| _(jeszcze brak)_ | |

## Instalacja

Skopiuj (lub podlinkuj) wybrany katalog z `skills/` do miejsca, w którym Twój agent szuka skilli:

| Agent | Skille projektu | Skille użytkownika |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
| Aplikacja Claude | Ustawienia → Skills → wgraj spakowany katalog (.zip) | |

Ścieżki dla poszczególnych agentów warto sprawdzić w ich aktualnej dokumentacji, bo się zmieniają.

## Walidacja

```bash
uv run scripts/validate_skills.py
```

Skrypt sprawdza frontmatter każdego `SKILL.md` według specyfikacji (nazwa, opis, długości, zgodność nazwy z katalogiem) oraz zalecany limit 500 linii.

## Tworzenie nowego skilla

1. Skopiuj `templates/SKILL.md` do `skills/<nazwa-skilla>/SKILL.md`.
2. Uzupełnij `name` (taki sam jak nazwa katalogu) i `description` (co robi i kiedy go użyć).
3. Uruchom walidację.
4. Dopisz skill do tabeli powyżej.

Szczegółowe zasady: [AGENTS.md](AGENTS.md).

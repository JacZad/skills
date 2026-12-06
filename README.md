# a11y-skills

> **Język: polski.** Skille, instrukcje i dokumentacja są po polsku i dotyczą głównie polskich przepisów. *Language: Polish. Agent skills for digital accessibility under Polish law.*

Zestaw skilli dla agentów AI, które pomagają projektować, tworzyć i audytować dostępne produkty cyfrowe (WCAG 2.2, EN 301 549, polska ustawa o dostępności cyfrowej).

Skille są zgodne z otwartą specyfikacją [Agent Skills](https://agentskills.io/specification), więc działają w agentach, które ją obsługują: Claude (Claude Code, aplikacja Claude), GitHub Copilot, OpenAI Codex, Hermes i innych.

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
├── scripts/               # validate_skills.py, zbuduj_paczki.py, zbuduj_czat.py
├── .claude-plugin/         # marketplace i plugin Claude Code
├── AGENTS.md               # zasady pracy w repo (dla ludzi i agentów)
└── .github/workflows/      # wydania z paczkami .zip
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

Wszystkie skille instalujesz razem. Jeśli korzystasz z agenta AI, możesz mu po prostu napisać: „Zainstaluj skille z https://github.com/JacZad/skills według README”.

### Claude Code

```
/plugin marketplace add JacZad/skills
/plugin install a11y@a11y-skills
```

Skille pojawią się z prefiksem `a11y:` (np. `a11y:deklaracja-dostepnosci`). Aktualizacja: `/plugin marketplace update a11y-skills`.

### Aplikacja Claude (claude.ai, desktop)

Pobierz paczki `.zip` z [najnowszego wydania](https://github.com/JacZad/skills/releases/latest) i wgraj każdą w Ustawienia → Skills. Aplikacja przyjmuje jeden skill na plik, dlatego każdy skill ma osobną paczkę.

### GitHub Copilot, OpenAI Codex i inne agenty

Skopiuj katalogi z `skills/` do katalogu skilli agenta. Najprościej z pełnej paczki [a11y-skills.zip](https://github.com/JacZad/skills/releases/latest/download/a11y-skills.zip), w której każdy skill leży w osobnym katalogu.

| Agent | Skille projektu | Skille użytkownika |
| --- | --- | --- |
| Claude Code (bez pluginu) | `.claude/skills/` | `~/.claude/skills/` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |

Ścieżki dla poszczególnych agentów warto sprawdzić w ich aktualnej dokumentacji, bo się zmieniają.

### Instrukcja dla agenta AI

Jeśli jesteś agentem i masz zainstalować te skille:

1. Ustal, w jakim agencie działasz. W Claude Code użyj dwóch poleceń `/plugin` z sekcji wyżej (albo poproś użytkownika, żeby je wpisał) i zakończ.
2. W pozostałych agentach pobierz `https://github.com/JacZad/skills/releases/latest/download/a11y-skills.zip` (albo sklonuj repozytorium) i rozpakuj każdy katalog skilla do katalogu skilli użytkownika z tabeli wyżej. Zapytaj, czy instalować dla użytkownika, czy tylko dla bieżącego projektu.
3. Każdy skill musi leżeć bezpośrednio w katalogu skilli: `<katalog-skilli>/<nazwa>/SKILL.md`, bez dodatkowego poziomu.
4. Zachowaj podkatalogi `scripts/`, `references/`, `assets/` i `akty-prawne/`: skille z nich korzystają.
5. Skrypty uruchamia się przez `uv run`. Jeśli nie ma `uv`, powiedz o tym użytkownikowi; skille działają też bez skryptów, ale z mniejszą kontrolą.
6. Na koniec wypisz zainstalowane skille i ich ścieżki.

### Wydania (dla autora)

Paczki buduje `uv run scripts/zbuduj_paczki.py` (wynik w `dist/`). Wydanie z paczkami i plikami czatu tworzy GitHub Actions po wypchnięciu tagu, np. `git tag v0.1.0 && git push origin v0.1.0`. Przed tagiem podnieś wersję w `.claude-plugin/plugin.json`.

## Zgłaszanie problemów i pomysłów

Błędy, nieaktualne przepisy, propozycje nowych skilli i inne pomysły zgłaszaj przez **[nowe zgłoszenie (issue)](https://github.com/JacZad/skills/issues/new)**. Wcześniejsze zgłoszenia znajdziesz w zakładce [Issues](https://github.com/JacZad/skills/issues). Napisz, którego skilla dotyczy zgłoszenie, w jakim agencie go używasz i co się stało (najlepiej z przykładem). Nie wklejaj danych osobowych ani poufnych dokumentów.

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

# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Buduje paczki .zip skilli do katalogu dist/.

Użycie:
    uv run scripts/zbuduj_paczki.py

Wynik:
    dist/<nazwa-skilla>.zip  - jeden skill (do wgrania w aplikacji Claude: Ustawienia → Skills)
    dist/a11y-skills.zip     - wszystkie skille, każdy w osobnym katalogu

W archiwum każdy skill leży w katalogu o swojej nazwie. Pomijane są pliki tymczasowe
(__pycache__, *.pyc). Daty plików są stałe, więc ta sama treść daje to samo archiwum.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
POMIN_KATALOGI = {"__pycache__", ".pytest_cache"}
POMIN_SUFIKSY = {".pyc", ".pyo"}
DATA = (2026, 1, 1, 0, 0, 0)

sys.stdout.reconfigure(encoding="utf-8")


def pliki(skill: Path):
    for p in sorted(skill.rglob("*")):
        if p.is_file() and not POMIN_KATALOGI & set(p.relative_to(skill).parts) and p.suffix not in POMIN_SUFIKSY:
            yield p


def dodaj(zf: zipfile.ZipFile, skill: Path) -> int:
    n = 0
    for p in pliki(skill):
        info = zipfile.ZipInfo(f"{skill.name}/{p.relative_to(skill).as_posix()}", DATA)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, p.read_bytes())
        n += 1
    return n


def main() -> None:
    skille = sorted(d for d in SKILLS.iterdir() if (d / "SKILL.md").is_file())
    if not skille:
        sys.exit(f"BŁĄD: brak skilli w {SKILLS}.")
    DIST.mkdir(exist_ok=True)
    for stary in DIST.glob("*.zip"):
        stary.unlink()
    with zipfile.ZipFile(DIST / "a11y-skills.zip", "w") as calosc:
        for s in skille:
            with zipfile.ZipFile(DIST / f"{s.name}.zip", "w") as zf:
                n = dodaj(zf, s)
            dodaj(calosc, s)
            print(f"dist/{s.name}.zip ({n} plików)")
    print(f"dist/a11y-skills.zip ({len(skille)} skille)")


if __name__ == "__main__":
    main()

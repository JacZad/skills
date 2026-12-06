# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Walidacja skilli według specyfikacji Agent Skills (https://agentskills.io/specification).

Użycie:
    uv run scripts/validate_skills.py [katalog_skilli]

Domyślnie sprawdza katalog skills/ w korzeniu repozytorium.
Kod wyjścia 1 oznacza błędy, ostrzeżenia nie przerywają walidacji.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_LINES = 500


def parse_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    if not text.startswith("---"):
        return None, text, "brak frontmattera YAML na początku pliku"
    parts = text.split("\n---", 1)
    if len(parts) < 2:
        return None, text, "niezamknięty frontmatter (brak drugiego '---')"
    raw = parts[0][3:]
    body = parts[1].split("\n", 1)[1] if "\n" in parts[1] else ""
    try:
        data = yaml.safe_load(raw) or {}
    except yaml.YAMLError as exc:
        return None, body, f"niepoprawny YAML: {exc}"
    if not isinstance(data, dict):
        return None, body, "frontmatter musi być mapą klucz: wartość"
    return data, body, None


def validate_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"brak pliku SKILL.md"], warnings

    text = skill_md.read_text(encoding="utf-8")
    data, _body, err = parse_frontmatter(text)
    if err:
        return [err], warnings

    name = data.get("name")
    if not isinstance(name, str) or not name:
        errors.append("pole 'name' jest wymagane")
    else:
        if len(name) > 64:
            errors.append(f"'name' ma {len(name)} znaków (maks. 64)")
        if not NAME_RE.match(name):
            errors.append(f"'name' = {name!r}: dozwolone a-z, 0-9 i pojedyncze myślniki")
        if name != skill_dir.name:
            errors.append(f"'name' = {name!r} nie zgadza się z nazwą katalogu {skill_dir.name!r}")

    desc = data.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("pole 'description' jest wymagane")
    elif len(desc) > 1024:
        errors.append(f"'description' ma {len(desc)} znaków (maks. 1024)")

    compat = data.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or not 1 <= len(compat) <= 500):
        errors.append("'compatibility' musi mieć 1–500 znaków")

    meta = data.get("metadata")
    if meta is not None:
        if not isinstance(meta, dict) or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in meta.items()
        ):
            errors.append("'metadata' musi być mapą string → string (wersje w cudzysłowie, np. \"1.0\")")
    version = meta.get("version") if isinstance(meta, dict) else None
    if version is None:
        errors.append("brak 'metadata.version' (np. version: \"0.1.0\")")
    elif not isinstance(version, str) or not VERSION_RE.match(version):
        errors.append(f"'metadata.version' = {version!r}: oczekiwano X.Y.Z w cudzysłowie, np. \"0.1.0\"")

    tools = data.get("allowed-tools")
    if tools is not None and not isinstance(tools, str):
        errors.append("'allowed-tools' musi być napisem z narzędziami rozdzielonymi spacjami")

    extra = set(data) - ALLOWED_FIELDS
    if extra:
        warnings.append(f"pola spoza specyfikacji: {', '.join(sorted(extra))}")

    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        warnings.append(f"SKILL.md ma {lines} linii (zalecane < {MAX_LINES}), przenieś szczegóły do references/")

    return errors, warnings


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    skills_root = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "skills"
    if not skills_root.is_dir():
        print(f"Nie znaleziono katalogu {skills_root}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        print("Brak skilli do sprawdzenia.")
        return 0

    failed = 0
    for skill_dir in skill_dirs:
        errors, warnings = validate_skill(skill_dir)
        status = "BŁĄD" if errors else "OK"
        print(f"[{status}] {skill_dir.name}")
        for e in errors:
            print(f"    błąd: {e}")
        for w in warnings:
            print(f"    uwaga: {w}")
        failed += bool(errors)

    print(f"\nSprawdzono: {len(skill_dirs)}, z błędami: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

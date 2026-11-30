#!/usr/bin/env python3
"""Auditoria leve de frontmatter e links locais da Knowledge Base.

Uso: python3 scripts/audit-kb.py [--stale-days N]

Com --stale-days, avisa (sem falhar) sobre notas cujo `timestamp` ou `last_reviewed` tem
mais de N dias: é a defesa barata contra apodrecimento de contexto.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
TYPE_RE = re.compile(r"^type:\s*\S+", re.MULTILINE)
DATE_RE = re.compile(r"^(?:last_reviewed|timestamp):\s*\"?(\d{4}-\d{2}-\d{2})\"?", re.MULTILINE)


def markdown_files() -> list[Path]:
    return sorted(path for path in ROOT.rglob("*.md") if ".git" not in path.parts)


def requires_frontmatter(path: Path) -> bool:
    relative = path.relative_to(ROOT)
    return relative == Path("STATE.md") or relative.parts[0] in {"docs", "views"}


def frontmatter_error(path: Path, text: str) -> str | None:
    if not requires_frontmatter(path):
        return None
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return "frontmatter ausente"
    try:
        end = lines.index("---", 1)
    except ValueError:
        return "frontmatter sem fechamento"
    if not TYPE_RE.search("\n".join(lines[1:end])):
        return "frontmatter sem type"
    return None


def stale_warning(path: Path, text: str, max_age: timedelta) -> str | None:
    if not requires_frontmatter(path):
        return None
    dates = []
    for raw in DATE_RE.findall(text):
        try:
            dates.append(date.fromisoformat(raw))
        except ValueError:
            continue
    if not dates:
        return None
    newest = max(dates)
    age = date.today() - newest
    if age > max_age:
        return f"sem revisão há {age.days} dias (última data: {newest.isoformat()})"
    return None


def local_link_target(path: Path, raw_target: str) -> Path | None:
    target = raw_target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    if not target or target.startswith(("#", "http://", "https://", "mailto:")):
        return None
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target or any(marker in target for marker in ("<", ">", "AAAA-MM-DD")):
        return None
    return (path.parent / unquote(target)).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--stale-days",
        type=int,
        default=None,
        metavar="N",
        help="avisa sobre notas sem revisão há mais de N dias (não falha a auditoria)",
    )
    args = parser.parse_args()
    max_age = timedelta(days=args.stale_days) if args.stale_days is not None else None

    errors: list[str] = []
    warnings: list[str] = []
    files = markdown_files()

    for path in files:
        relative = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{relative}: não está em UTF-8")
            continue

        error = frontmatter_error(path, text)
        if error:
            errors.append(f"{relative}: {error}")

        if max_age is not None:
            warning = stale_warning(path, text, max_age)
            if warning:
                warnings.append(f"{relative}: {warning}")

        for raw_target in LINK_RE.findall(text):
            target = local_link_target(path, raw_target)
            if target is not None and not target.exists():
                errors.append(f"{relative}: link local quebrado -> {raw_target}")

    if warnings:
        print(f"Avisos ({len(warnings)} notas possivelmente desatualizadas):")
        for warning in warnings:
            print(f"- {warning}")
        print()

    if errors:
        print("Auditoria falhou:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Auditoria OK: {len(files)} arquivos Markdown verificados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

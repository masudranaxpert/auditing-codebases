#!/usr/bin/env python3
"""Idempotently scaffold project guardrails, rules, and spec docs.

Creates missing directories and starter files (`AGENTS.md`, `CLAUDE.md`,
`.agents/rules/`, `docs/TASKS.md`, `docs/prd/`, `docs/specs/`, `docs/adr/`,
`docs/spikes/`) from bundled templates without overwriting existing files.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

RESOURCES_DIR = Path(__file__).resolve().parent.parent / "resources"

# Maps template path relative to resources/ -> destination path relative to target root.
TEMPLATE_MAP: tuple[tuple[str, str], ...] = (
    ("AGENTS.md.tpl", "AGENTS.md"),
    ("CLAUDE.md.tpl", "CLAUDE.md"),
    ("rule-review-gate.md.tpl", ".agents/rules/review-gate.md"),
    ("rule-structure.md.tpl", ".agents/rules/structure-and-research.md"),
    ("docs/tasks.md.tpl", "docs/TASKS.md"),
    ("docs/prd-lite.md.tpl", "docs/prd/PRD.md"),
    ("docs/tech-spec.md.tpl", "docs/specs/TECH_SPEC.md"),
    ("docs/adr-000-template.md.tpl", "docs/adr/000-template.md"),
    ("docs/spike-template.md.tpl", "docs/spikes/000-template.md"),
)


def scaffold_workspace(target_root: Path, dry_run: bool = False) -> tuple[list[str], list[str]]:
    """Copy missing template files into target_root; return (created, skipped) relative paths."""
    if not RESOURCES_DIR.is_dir():
        raise FileNotFoundError(f"Resources directory not found: {RESOURCES_DIR}")

    created: list[str] = []
    skipped: list[str] = []

    for src_rel, dst_rel in TEMPLATE_MAP:
        src = RESOURCES_DIR / src_rel
        dst = target_root / dst_rel
        if not src.is_file():
            raise FileNotFoundError(f"Missing template file: {src}")

        if dst.exists():
            skipped.append(dst_rel)
            continue

        created.append(dst_rel)
        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)

    return created, skipped


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scaffold AGENTS.md, .agents/rules, and docs/ templates idempotently."
    )
    parser.add_argument(
        "--target",
        type=Path,
        default=Path.cwd(),
        help="Project root directory (defaults to current working directory).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview files that would be created without writing anything.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    target = args.target.resolve()

    if not target.exists() or not target.is_dir():
        print(f"Error: target directory does not exist: {target}", file=sys.stderr)
        return 2

    created, skipped = scaffold_workspace(target, dry_run=args.dry_run)
    prefix = "[DRY RUN] Would create" if args.dry_run else "Created"

    for item in created:
        print(f"{prefix}: {item}")
    for item in skipped:
        print(f"Skipped (exists): {item}")

    print(f"Summary: {len(created)} created, {len(skipped)} skipped in {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

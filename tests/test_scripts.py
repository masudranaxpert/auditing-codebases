#!/usr/bin/env python3
"""Minimal zero-dependency self-check for init_review_workspace.py and pre_ship_scan.py."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

import init_review_workspace as init_ws
import pre_ship_scan as scan


def test_scaffold_idempotent() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        created, skipped = init_ws.scaffold_workspace(root, dry_run=True)
        assert "AGENTS.md" in created and "CLAUDE.md" in created and "docs/TASKS.md" in created
        assert not (root / "AGENTS.md").exists()

        created, skipped = init_ws.scaffold_workspace(root, dry_run=False)
        assert len(created) == len(init_ws.TEMPLATE_MAP) and not skipped
        assert (root / "CLAUDE.md").read_text(encoding="utf-8").strip() == "@AGENTS.md"

        # Existing files must never be overwritten on a second run.
        (root / "AGENTS.md").write_text("custom", encoding="utf-8")
        created2, skipped2 = init_ws.scaffold_workspace(root, dry_run=False)
        assert not created2 and len(skipped2) == len(init_ws.TEMPLATE_MAP)
        assert (root / "AGENTS.md").read_text(encoding="utf-8") == "custom"


def test_scanner_catches_fixes_without_false_positives() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)

        # 1) Nested monorepo .env tracked vs allowed .env.example
        (root / "backend").mkdir()
        (root / "frontend").mkdir()
        (root / ".env").write_text("A=1\n", encoding="utf-8")
        (root / "backend" / ".env").write_text("B=2\n", encoding="utf-8")
        (root / "frontend" / ".env.local").write_text("C=3\n", encoding="utf-8")
        (root / "backend" / ".env.example").write_text("B=placeholder\n", encoding="utf-8")
        subprocess.run(
            ["git", "add", "-f", ".env", "backend/.env", "frontend/.env.local", "backend/.env.example"],
            cwd=root, check=True,
        )

        # 2) Modern AI keys + DB URL with password vs placeholder DB URL
        fake_gemini = "AIza" + "AbCdEf0123456789_-AbCdEf0123456789x"
        fake_anthropic = "sk-" + "ant-api03-abcdefghijklmnopqrstuvwx"
        fake_openai = "sk-" + "proj-abcdefghijklmnopqrstuvwx1234"
        fake_db = "postgres://" + "admin:R3alP4ssw0rd!@db.prod.acme.io/shop"
        placeholder_db = "postgres://" + "user:password@localhost/shop"
        (root / "backend" / "cfg.py").write_text(
            f'G = "{fake_gemini}"\n'
            f'A = "{fake_anthropic}"\n'
            f'O = "{fake_openai}"\n'
            f'D = "{fake_db}"\n'
            f'OK_DB = "{placeholder_db}"\n',
            encoding="utf-8",
        )

        # 3) Swallowed Python errors (bare, typed, ellipsis, comment before pass) vs real handler
        (root / "backend" / "errs.py").write_text(
            "def f1():\n    try:\n        x()\n    except Exception as e:\n        pass\n\n"
            "def f2():\n    try:\n        x()\n    except ValueError:\n        # ignore\n        ...\n\n"
            "def f3():\n    try:\n        x()\n    except KeyError:\n        return None\n",
            encoding="utf-8",
        )

        # 4) UI file god-file threshold (>200 lines)
        (root / "frontend" / "BigPage.tsx").write_text("export const x = 1;\n" * 205, encoding="utf-8")

        findings = scan.scan_repository(root)

        tracked = set(findings["tracked_env"])
        assert any(s.startswith(".env:") for s in tracked), tracked
        assert any(s.startswith("backend/.env:") for s in tracked), tracked
        assert any(s.startswith("frontend/.env.local:") for s in tracked), tracked
        assert not any(".env.example" in s for s in tracked), tracked

        secrets = findings["secret"]
        assert len(secrets) == 4, f"Expected 4 real secrets (placeholder excluded), got: {secrets}"

        swallowed = findings["swallowed_error"]
        assert len(swallowed) == 2, f"Expected 2 swallowed Python handlers, got: {swallowed}"

        assert any("frontend/BigPage.tsx" in s for s in findings["god_file"]), findings["god_file"]


def test_skill_spec_integrity() -> None:
    skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    parts = skill_md.split("---")
    assert len(parts) >= 3, "SKILL.md must contain YAML frontmatter"
    fm = parts[1]
    assert "name: auditing-codebases" in fm
    assert "license: MIT" in fm
    assert "compatibility:" in fm
    assert len(fm) < 1024, f"Frontmatter too long: {len(fm)} chars"
    assert len(skill_md.splitlines()) <= 250, "Keep SKILL.md concise for progressive disclosure"

    ui_ref = SKILL_ROOT / "references" / "ui-import.md"
    design_tpl = SKILL_ROOT / "assets" / "docs" / "design-system.md.tpl"
    assert ui_ref.is_file() and len(ui_ref.read_text(encoding="utf-8").splitlines()) <= 200
    assert design_tpl.is_file() and design_tpl.read_text(encoding="utf-8").startswith("---\n")

    for path in SKILL_ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix in {".md", ".tpl"}:
            assert "\u2014" not in path.read_text(encoding="utf-8"), f"Em dash found in {path}"


if __name__ == "__main__":
    test_scaffold_idempotent()
    test_scanner_catches_fixes_without_false_positives()
    test_skill_spec_integrity()
    print("OK: all auditing-codebases self-checks passed.")

#!/usr/bin/env python3
"""Deterministic pre-ship static scanner for local traps, secrets, god files, naming smells, and root clutter.

Scans source files in a repository (zero third-party dependencies) to surface:
- Tracked .env files in git
- High-confidence secret patterns
- Localhost / machine-specific path leaks outside dev configs and tests
- Single- and multi-line empty catch / bare except-pass blocks
- Unresolved TODO / FIXME markers
- Oversized source files (god-file smoke detector)
- Junk or space-containing filenames
- Leftover root tool caches / *.egg-info clutter (optional --clean-caches)
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "env", "__pycache__",
    ".pytest_cache", ".mypy_cache", ".ruff_cache", "dist", "build",
    "out", ".next", ".nuxt", "coverage", "target", "vendor",
}
LOCK_FILES = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "poetry.lock", "uv.lock", "Cargo.lock"}
ROOT_CACHE_NAMES = {".pytest_cache", ".ruff_cache", ".mypy_cache"}

SCAN_EXTS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs",
    ".go", ".rs", ".java", ".kt", ".rb", ".php", ".cs",
    ".yml", ".yaml", ".json", ".toml", ".ini", ".cfg", ".sh", ".ps1",
}
CODE_EXTS = {".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".go", ".rs", ".java", ".kt", ".rb", ".php", ".cs"}
UI_EXTS = {".tsx", ".jsx"}

TEST_DIR_NAMES = {"test", "tests", "__tests__", "spec", "specs", "fixtures", "__mocks__"}
TEST_STEM_TOKENS = {"test", "tests", "spec", "specs", "mock", "mocks", "fixture", "fixtures"}
DEV_CONFIG_RE = re.compile(r"^(vite\.config|vitest\.config|jest\.config|next\.config|docker-compose|playwright\.config).*$", re.IGNORECASE)
PLACEHOLDER_HINTS = (
    "example", "sample", "dummy", "placeholder", "changeme",
    "your_", "your-", "xxxx", "<", ":password@", ":pass@", ":secret@",
)
JUNK_STEM_RE = re.compile(r"^(misc|stuff|temp|tmp|final\d*|copy.*|new_file|untitled)$", re.IGNORECASE)
MAX_FILE_BYTES = 512 * 1024
MAX_FINDINGS_PER_CAT = 25


@dataclass(frozen=True)
class Rule:
    category: str
    severity: str
    pattern: re.Pattern[str]
    skip_tests: bool = False
    skip_dev_configs: bool = False


LINE_RULES: tuple[Rule, ...] = (
    Rule(
        "secret",
        "BLOCKER",
        re.compile(
            r"(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{20,}|"
            r"sk_live_[A-Za-z0-9]{16,}|AIza[0-9A-Za-z\-_]{35}|"
            r"sk-ant-[A-Za-z0-9\-_]{20,}|sk-(?:proj|svcacct)-[A-Za-z0-9\-_]{20,}|"
            r"sk-[A-Za-z0-9]{48}|"
            r"(?:postgres(?:ql)?|mongodb(?:\+srv)?|mysql|redis)://[^:\s/\"'@]+:[^@\s/\"']{6,}@[^\s/\"']+|"
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----)"
        ),
    ),
    Rule(
        "secret_literal",
        "BLOCKER",
        re.compile(r"""(?i)\b(api_key|secret_key|private_key|db_password|access_token)\b\s*[:=]\s*["'][^"'\s]{12,}["']"""),
        skip_tests=True,
    ),
    Rule(
        "local_trap",
        "WARN",
        re.compile(r"(https?://(localhost|127\.0\.0\.1)(:\d+)?|[A-Za-z]:\\Users\\|/Users/[^\s/]+/|/home/[^\s/]+/)"),
        skip_tests=True,
        skip_dev_configs=True,
    ),
    Rule("todo_marker", "WARN", re.compile(r"\b(TODO|FIXME|XXX|HACK)\b")),
)

MULTILINE_SWALLOW_RE = re.compile(
    r"(?:catch\s*(?:\([^)]*\))?\s*\{\s*(?://[^\n]*)?\s*\}|"
    r"^[ \t]*except(?:\s+[^:\n]+)?\s*:[ \t]*(?:#[^\n]*)?"
    r"(?:(?:\n[ \t]*(?:#[^\n]*)?)*\n[ \t]+(?:pass|\.\.\.)[ \t]*(?:#[^\n]*)?|"
    r"[ \t]*(?:pass|\.\.\.)[ \t]*(?:#[^\n]*)?)(?=\n|$))",
    re.MULTILINE,
)


def is_test_path(rel_path: Path) -> bool:
    """Return True only when a directory segment or filename token explicitly denotes tests."""
    parts = [p.lower() for p in rel_path.parts]
    if any(part in TEST_DIR_NAMES for part in parts[:-1]):
        return True
    stem = rel_path.stem.lower()
    if stem.startswith(("test_", "spec_")) or stem.endswith(("_test", "_spec", ".test", ".spec")):
        return True
    tokens = re.split(r"[_.\-]+", stem)
    return any(tok in TEST_STEM_TOKENS for tok in tokens)


def find_root_clutter(target: Path) -> list[Path]:
    """Return root-level tool cache or *.egg-info directories cluttering the workspace."""
    clutter: list[Path] = []
    try:
        entries = sorted(target.iterdir(), key=lambda p: p.name)
    except OSError:
        return clutter
    for entry in entries:
        if entry.is_dir() and (entry.name in ROOT_CACHE_NAMES or entry.name.endswith(".egg-info")):
            clutter.append(entry)
    return clutter


def check_tracked_env(target: Path) -> list[str]:
    """Return any git-tracked .env files anywhere in the repo excluding example/template files."""
    if not (target / ".git").exists():
        return []
    try:
        proc = subprocess.run(
            ["git", "-C", str(target), "ls-files", ":(glob)**/.env*"],
            capture_output=True, text=True, timeout=5, check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if proc.returncode != 0:
        return []

    flagged = []
    for line in proc.stdout.splitlines():
        name = line.strip()
        if not name:
            continue
        base = Path(name).name.lower()
        if any(s in base for s in (".example", ".sample", ".template")):
            continue
        flagged.append(name)
    return flagged


def iter_source_files(root: Path):
    """Yield candidate text files under root while pruning vendor/build/lockfiles."""
    stack = [root]
    while stack:
        current = stack.pop()
        try:
            entries = sorted(current.iterdir(), key=lambda p: p.name)
        except OSError:
            continue
        for entry in entries:
            if entry.is_dir():
                if entry.name not in SKIP_DIRS:
                    stack.append(entry)
            elif entry.is_file() and entry.suffix.lower() in SCAN_EXTS and entry.name not in LOCK_FILES:
                yield entry


def scan_repository(target: Path, max_lines: int = 500, max_ui_lines: int = 200) -> dict[str, list[str]]:
    findings: dict[str, list[str]] = {
        "tracked_env": [], "secret": [], "secret_literal": [],
        "local_trap": [], "swallowed_error": [], "todo_marker": [],
        "god_file": [], "naming_smell": [], "root_clutter": [],
    }

    for env_file in check_tracked_env(target):
        findings["tracked_env"].append(f"{env_file}: tracked .env file in git")
    for clutter_dir in find_root_clutter(target):
        findings["root_clutter"].append(f"{clutter_dir.name}/: leftover tool cache or egg-info in project root")

    for file_path in iter_source_files(target):
        rel = file_path.relative_to(target)
        test_file = is_test_path(rel)
        dev_config = bool(DEV_CONFIG_RE.match(file_path.name))

        if (
            file_path.suffix.lower() in CODE_EXTS
            and len(findings["naming_smell"]) < MAX_FINDINGS_PER_CAT
            and (" " in rel.as_posix() or JUNK_STEM_RE.match(file_path.stem))
        ):
            findings["naming_smell"].append(f"{rel.as_posix()}: junk or space-containing filename")

        try:
            if file_path.stat().st_size > MAX_FILE_BYTES:
                continue
            text = file_path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        lines = text.splitlines()
        line_limit = max_ui_lines if file_path.suffix.lower() in UI_EXTS else max_lines
        if (
            file_path.suffix.lower() in CODE_EXTS
            and not test_file
            and len(lines) > line_limit
            and len(findings["god_file"]) < MAX_FINDINGS_PER_CAT
        ):
            findings["god_file"].append(f"{rel.as_posix()}: {len(lines)} lines (threshold > {line_limit})")

        for m in MULTILINE_SWALLOW_RE.finditer(text):
            if len(findings["swallowed_error"]) >= MAX_FINDINGS_PER_CAT:
                break
            lineno = text.count("\n", 0, m.start()) + 1
            snippet = " ".join(m.group(0).split())[:100]
            findings["swallowed_error"].append(f"{rel.as_posix()}:{lineno}: {snippet}")

        for lineno, line in enumerate(lines, start=1):
            stripped = line.lstrip()
            lower_line = line.lower()
            for rule in LINE_RULES:
                if (rule.skip_tests and test_file) or (rule.skip_dev_configs and (dev_config or stripped.startswith(("#", "//")))):
                    continue
                if len(findings[rule.category]) >= MAX_FINDINGS_PER_CAT or not rule.pattern.search(line):
                    continue
                if rule.category.startswith("secret") and any(p in lower_line for p in PLACEHOLDER_HINTS):
                    continue
                findings[rule.category].append(f"{rel.as_posix()}:{lineno}: {stripped[:120]}")

    return findings


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Deterministic pre-ship static check.")
    parser.add_argument("--target", type=Path, default=Path.cwd(), help="Repository root.")
    parser.add_argument("--max-lines", type=int, default=500, help="Warn when code file exceeds N lines (default: 500).")
    parser.add_argument("--max-ui-lines", type=int, default=200, help="Warn when .tsx/.jsx UI file exceeds N lines (default: 200).")
    parser.add_argument("--clean-caches", action="store_true", help="Remove root .pytest_cache/.ruff_cache/.mypy_cache/*.egg-info before scanning.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings too.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    target = args.target.resolve()
    if not target.is_dir():
        print(f"Error: target is not a directory: {target}", file=sys.stderr)
        return 2

    if args.clean_caches:
        for clutter_dir in find_root_clutter(target):
            shutil.rmtree(clutter_dir, ignore_errors=True)
            print(f"Cleaned root clutter: {clutter_dir.name}/")

    findings = scan_repository(target, max_lines=args.max_lines, max_ui_lines=args.max_ui_lines)
    blocker_count = len(findings["tracked_env"]) + len(findings["secret"]) + len(findings["secret_literal"])
    warn_count = sum(len(findings[k]) for k in ("local_trap", "swallowed_error", "todo_marker", "god_file", "naming_smell", "root_clutter"))

    print(f"Pre-Ship Scan: {target}")
    print(f"Blockers: {blocker_count} | Warnings: {warn_count}")
    for category, items in findings.items():
        if items:
            print(f"\n[{category}] ({len(items)})")
            for item in items:
                print(f"  - {item}")

    return 1 if blocker_count > 0 or (args.strict and warn_count > 0) else 0


if __name__ == "__main__":
    raise SystemExit(main())

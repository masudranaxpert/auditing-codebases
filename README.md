# auditing-codebases

An agent skill for **Antigravity**, **Claude Code**, **Codex**, and **Cursor** covering codebase audits, pre-ship scanning, guided spec scaffolding, and API research spikes.

## Install

```bash
npx skills add masudranaxpert/auditing-codebases
```

<details>
<summary>Manual install</summary>

```bash
# Project-level (Antigravity, Cursor, Codex)
git clone https://github.com/masudranaxpert/auditing-codebases.git .agents/skills/auditing-codebases

# Global: Google Antigravity
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.gemini/config/skills/auditing-codebases

# Global: Cursor / Codex
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.agents/skills/auditing-codebases

# Global: Claude Code
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.claude/skills/auditing-codebases
```

</details>

## Usage

Just run `/auditing-codebases` (or `$auditing-codebases` in Codex) with no arguments: it inspects your repo first, then guides you interactively one question at a time with the best `(Recommended)` option pre-selected.

Or jump directly into a mode:

| Mode | When to use | Example prompt |
| :--- | :--- | :--- |
| **1. Diff / PR Audit** | After a feature or before merge | `/auditing-codebases audit my diff for bugs and spec drift` |
| **2. Repo Audit & Ship Gate** | Pre-release check or docs sync | `/auditing-codebases run pre-ship audit and sync docs` |
| **3. Bootstrap Guardrails** | New or undocumented repo | `/auditing-codebases set up AGENTS.md, PRD, ADR, TASKS` |
| **4. Deep Research / Spike** | Before an unfamiliar API or SDK | `/auditing-codebases research Stripe webhooks, no code yet` |

## What's Inside

- **Interactive Routing & Spec Interview:** Auto-detects repo state on bare `/auditing-codebases`, interviews you 1 question at a time (4 to 6 questions) to fill `PRD`, `ADR`, and `TASKS`, and offers 1-click next steps after audits or spikes.
- **Bootstrap Guardrails:** Idempotently generates `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), `.agents/rules/`, and `docs/` templates without overwriting existing files.
- **Senior Code Review & Pre-Ship Scan:** Checks spec alignment, OWASP security, concurrency, fake AI tests, tracked `.env*` files across monorepo subfolders, leaked secrets, swallowed errors, and oversized files.
- **Deep Research Mode:** Verifies live official docs, GitHub issues, and community gotchas before writing any code.

<details>
<summary>Run bundled Python scripts directly (stdlib only)</summary>

```bash
# Preview or scaffold workspace guardrails
python scripts/init_review_workspace.py --target /path/to/repo --dry-run
python scripts/init_review_workspace.py --target /path/to/repo

# Run deterministic pre-ship static scan
python scripts/pre_ship_scan.py --target /path/to/repo --strict

# Run self-checks
python tests/test_scripts.py
```

</details>

## License

MIT

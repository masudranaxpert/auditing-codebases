# auditing-codebases

An agent skill for **Antigravity**, **Claude Code**, **Codex**, and **Cursor** covering codebase audits, pre-ship scanning, spec scaffolding, and API research spikes.

## Install

```bash
npx skills add masudranaxpert/auditing-codebases
```

<details>
<summary>Manual install</summary>

```bash
# Antigravity / shared ~/.agents
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.agents/skills/auditing-codebases

# Claude Code
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.claude/skills/auditing-codebases
```

</details>

## Usage

Invoke `/auditing-codebases` with a short intent:

```text
# 1. Start a project (scaffolds AGENTS.md, CLAUDE.md, PRD, ADR, TASKS)
/auditing-codebases set up project rules, PRD, ADR, and TASKS

# 2. Review changes after finishing a feature
/auditing-codebases audit my diff for bugs, security issues, and spec drift

# 3. Full pre-ship check + sync docs
/auditing-codebases run a pre-ship audit and update PRD, ADR, and TASKS

# 4. Research an unfamiliar API before writing code
/auditing-codebases research the Stripe webhook API first, do not write code yet
```

## What's Inside

- **Bootstrap Guardrails:** Idempotently generates `AGENTS.md`, `CLAUDE.md`, `.agents/rules/`, and `docs/` templates without overwriting existing files.
- **Senior Code Review:** Checks spec alignment, modularity, OWASP security, concurrency, and fake AI tests.
- **Pre-Ship Static Scanner:** Zero-dependency Python check for tracked `.env*` files (including monorepo subfolders), leaked secrets, `localhost` traps, swallowed errors, and oversized files.
- **Deep Research Mode:** Verifies live official docs, GitHub issues, and community gotchas before any implementation starts.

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

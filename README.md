# auditing-codebases

An AI coding agent skill for **Google Antigravity**, **Claude Code**, **Codex**, and **Cursor** that enforces spec-driven guardrails, senior code reviews, pre-ship checks, and live API research spikes. Includes two zero-dependency Python scripts for deterministic scanning and idempotent project scaffolding.

## Install

Using the skills CLI:

```bash
npx skills add masudranaxpert/auditing-codebases
```

Or clone directly into your skills folder:

```bash
# Google Antigravity / shared ~/.agents
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.agents/skills/auditing-codebases

# Claude Code
git clone https://github.com/masudranaxpert/auditing-codebases.git ~/.claude/skills/auditing-codebases
```

## 4 Modes

| Mode | When to use | Example prompt |
| :--- | :--- | :--- |
| **1. Diff / PR Audit** | After finishing a feature or before merging | `/auditing-codebases audit my diff for bugs, security, and spec drift` |
| **2. Repo Audit & Ship Gate** | Pre-release check, structural cleanup, docs sync | `/auditing-codebases run a pre-ship audit and sync PRD, ADR, and TASKS` |
| **3. Bootstrap Guardrails** | Starting a new project or adding rules/specs | `/auditing-codebases scaffold AGENTS.md, CLAUDE.md, PRD, ADR, and TASKS` |
| **4. Deep Research / Spike** | Before integrating an unfamiliar API or SDK | `/auditing-codebases research the bKash API first, do not write code yet` |

## Bundled Scripts (Python 3 stdlib only)

### 1. Project Scaffolder (`scripts/init_review_workspace.py`)
Idempotently scaffolds missing guardrails without overwriting existing files:
- `AGENTS.md` + `CLAUDE.md` (`@AGENTS.md` single source of truth)
- `.agents/rules/review-gate.md` & `.agents/rules/structure-and-research.md`
- `docs/TASKS.md`, `docs/prd/PRD.md`, `docs/specs/TECH_SPEC.md`, `docs/adr/000-template.md`, `docs/spikes/000-template.md`

```bash
python scripts/init_review_workspace.py --target /path/to/repo --dry-run
python scripts/init_review_workspace.py --target /path/to/repo
```

### 2. Pre-Ship Static Scanner (`scripts/pre_ship_scan.py`)
Deterministic check for common AI coding traps:
- Git-tracked `.env*` files across root and monorepo subfolders (ignores `.example`/`.sample`/`.template`)
- Hardcoded secrets (AWS, GitHub, Stripe, Google/Gemini, Anthropic, OpenAI, private keys, DB URLs with passwords)
- Hardcoded `localhost`, `127.0.0.1`, and machine paths outside dev configs/tests
- Swallowed errors (empty JS/TS `catch {}`, Python `except:` / `except Exception:` with `pass` or `...`)
- Oversized files (`>200` lines `.tsx`/`.jsx`, `>500` lines backend), junk filenames, `TODO`/`FIXME` markers, and root cache clutter

```bash
python scripts/pre_ship_scan.py --target /path/to/repo --strict
```

## Verify

```bash
python tests/test_scripts.py
```

## License

MIT

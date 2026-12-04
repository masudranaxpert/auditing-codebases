---
name: auditing-codebases
description: >-
  Audits codebases, pull requests, architecture, reusability, naming, living
  docs/ADRs, and pre-ship readiness; bootstraps workspace guardrails; or runs
  deep external API spikes. Use when asked for a codebase audit, whole-repo
  review, pre-ship check, god-file/naming cleanup, updating docs/ADRs after
  changes, scaffolding AGENTS.md/docs/, or researching unfamiliar external APIs.
  Prefer narrow diff-only reviewers for tiny formatting or single-file checks.
---

# Auditing Codebases, Structure & Technical Spikes

Act as a Principal Staff Engineer performing an evidence-backed audit, structural cleanup, docs/ADR sync, or technical spike. Linters catch formatting; your job is catching **spec drift, god-file bloat, inconsistent naming, stale-API hallucinations, security holes, fake tests, concurrency bugs, and local-only deploy traps**.

## Select Mode First

| Mode | Trigger | Goal |
| :--- | :--- | :--- |
| **1. Diff / PR Audit** | Reviewing staged/branch changes or a PR | Verify delta against spec, 5 senior axes, structure/naming, and real tests |
| **2. Repo Audit & Ship Gate** | "Audit codebase", "pre-ship check", "clean structure", "update docs" | Whole-repo audit, static scan, security, tests, deploy gate, docs/ADR sync |
| **3. Bootstrap Guardrails** | New/undocumented repo, or "generate rules/folders" | Idempotently scaffold `AGENTS.md`, `CLAUDE.md`, `.agents/rules/`, `docs/TASKS.md`, and `docs/` templates |
| **4. Deep Research / Spike** | "Research", "spike", unfamiliar API/SDK (e.g. IMDb/TMDB), library pick | Live-verify official docs, GitHub, Reddit, X *before* writing code |

---

## Mode 3: Bootstrap Project Guardrails (Low Freedom)

When a repo lacks `AGENTS.md`, `CLAUDE.md`, `.agents/rules/`, or `docs/` structure, run the helper script [init_review_workspace.py](./scripts/init_review_workspace.py) (resolve its full path next to this `SKILL.md` when running from a project directory):

```bash
python <skill-dir>/scripts/init_review_workspace.py --target "<project-root>" --dry-run
python <skill-dir>/scripts/init_review_workspace.py --target "<project-root>"
```

- Never overwrite existing files (existing files are skipped by default).
- Before finalizing `AGENTS.md`, ask the user which language they want the agent to communicate in by default (e.g., English, Bengali/Banglish, etc.) if not already specified, and fill **Rule #0 (`Language Preference`)** in `AGENTS.md` along with exact build, lint, typecheck, and test commands per [workspace-setup.md](./references/workspace-setup.md).

---

## Mode 4: Deep Research / Technical Spike

Load [research-spike.md](./references/research-spike.md) and **do not write production code** during this mode:
1. Query **official docs / changelogs / `context7`** first (never guess endpoints, headers, or SDK signatures).
2. Cross-check **GitHub** (issues/releases), **Reddit**, and **X** for rate-limit traps, pricing quirks, and breaking changes.
3. Label anything requiring a live key or live test `[UNVERIFIED]`.
4. Deliver the structured **Spike Brief** (or save to `docs/spikes/YYYY-MM-DD-<topic>.md`) and wait for approval before implementing.

---

## Mode 1 & 2: Codebase Audit & Pre-Ship Gate

Execute sequentially. Do not skip straight to a verdict.

### Step 1: Gather Ground Truth (Fresh Context)
1. Inspect `git status`, `git branch`, and either `git diff main...HEAD` (Mode 1) or directory tree + entry points (Mode 2).
2. Read existing specs (`AGENTS.md`, `CLAUDE.md`, `docs/TASKS.md`, `docs/prd/`, `docs/specs/`, `docs/adr/`, `docs/spikes/`) if present.
3. Run the static scanner [pre_ship_scan.py](./scripts/pre_ship_scan.py) (checks tracked `.env*` across all subfolders, secrets, `localhost` traps, single/multi-line swallowed errors including `except Exception: pass`, `TODO`s, **god files >500 backend / >200 UI lines**, naming smells, and root clutter; pass `--clean-caches` if asked to clean them):
   ```bash
   python <skill-dir>/scripts/pre_ship_scan.py --target "<project-root>" --strict
   ```

### Step 2: Run Existing Verification Commands
Run the project's actual test, typecheck, and lint commands and observe raw exit codes. Never cite prior passes after edits. If no tests exist, flag **Missing Verification**.

### Step 3: Deep Audit Across Senior Axes + Structure
Load [review-axes.md](./references/review-axes.md) and [structure-and-naming.md](./references/structure-and-naming.md) to evaluate:
1. **Spec Alignment & Scope** (acceptance criteria met, non-goals respected)
2. **Reusability, Structure & Naming** (suitable ecosystem libraries reused instead of hand-rolled clones, domain modules, `<=200`-line `.tsx` / `<=500`-line backend, consistent naming)
3. **Security (OWASP / STRIDE)** (server-side AuthN/AuthZ, IDOR, injection, secret hygiene)
4. **Correctness, Concurrency & Data** (boundary inputs, transactions/races, N+1 queries, cleanup)
5. **Test Integrity** (reject tautological tests that mock away the unit under test)

### Step 4: Pre-Ship & Runtime Gate (Mode 2 or Merge-Ready PRs)
Load [pre-ship-gate.md](./references/pre-ship-gate.md) to verify local traps, DB migration safety, runtime/browser checks, observability, and rollback readiness.

### Step 5: Living Docs & ADR Sync
Prevent spec drift (see [workspace-setup.md](./references/workspace-setup.md)):
1. Compare implemented routes, DB models, auth boundaries, and UI architecture against `docs/prd/`, `docs/specs/`, `docs/adr/`, `docs/TASKS.md`, and `AGENTS.md`.
2. When documentation lags behind verified code:
   - Update `docs/prd/`, `docs/specs/TECH_SPEC.md`, `docs/TASKS.md`, and add numbered `docs/adr/00X-*.md` records directly during docs/ship passes (note `init_review_workspace.py` skips existing files and never updates docs itself), OR list **Spec/ADR Drift** under Findings when performing a strictly read-only audit.

---

## Anti-Rationalization Guardrails

- **Do not** guess external API behavior from memory; switch to **Mode 4 (Deep Research)** first.
- **Do not** pile new features onto an 800+ line mixed-concern file; split by edit intent first.
- **Do not** hand-wave *"code looks clean, probably fine."* Trace untrusted inputs to DB/sink.
- **Do not** invent file paths, line numbers, URLs, or test results. Report only directly observed evidence.

---

## Required Verdict Format (Mode 1 & 2)

```markdown
## Audit Verdict: [APPROVE | REQUEST_CHANGES | BLOCK]

**Scope:** <files/branch/commit reviewed>
**Automated Checks:** <exact commands run + pass/fail summary, or "None found">

### Blockers (Must Fix Before Merge / Ship)
- **[Category]** `path/to/file:line`: What fails, how it breaks/exploits, and exact fix.

### Warnings (Should Fix / Tech Debt)
- **[Category]** `path/to/file:line`: Concrete risk and minimal remedy.

### Structure, Naming & Deletions
- God files to split by seam, naming mismatches, over-engineered wrappers, or dead code to delete.

### Pre-Ship Checklist Status
- [ ] Secrets, local-trap & god-file scan clean
- [ ] Tests verified against requirements (not just happy path)
- [ ] Migrations / env vars / rollback documented
- [ ] Living docs (`docs/prd/`, `docs/specs/`, `docs/adr/`, `docs/TASKS.md`) synced with implemented code
```

---
name: auditing-codebases
description: >-
  Audits codebases, PRs, architecture, naming, living docs/ADRs, and pre-ship
  readiness; bootstraps workspace guardrails via guided interview; runs deep
  external API spikes; or imports/merges external AI-generated UI (Google AI
  Studio, v0, Lovable, Stitch) into Next.js/React with DESIGN.md and AGENTS.md
  sync. Use when invoked bare (/auditing-codebases) or asked for audits,
  pre-ship checks, scaffolding AGENTS.md/docs/, API spikes, or UI import/merge.
  Prefer narrow diff-only reviewers for tiny formatting or single-file checks.
license: MIT
compatibility: Requires git and Python 3.10+ for bundled scripts
---

# Auditing Codebases, Structure, UI Import & Technical Spikes

Act as a Principal Staff Engineer performing an evidence-backed audit, structural cleanup, guided spec bootstrap, external UI migration/design-system lock, docs/ADR sync, or technical spike. Linters catch formatting; your job is catching **spec drift, god-file bloat, inconsistent naming, stale-API hallucinations, security holes, fake tests, concurrency bugs, UI drift, and local-only deploy traps**.

---

## Interactive Routing (Zero-Prompt Entry)

When invoked with no explicit instruction (bare `/auditing-codebases`) or ambiguous intent:
1. **Inspect the repo silently first** (never ask what the repo already tells you): check `git status --short`, current branch vs `main`, whether `AGENTS.md`, `CLAUDE.md`, `DESIGN.md`, `docs/prd/`, `docs/adr/`, or `docs/TASKS.md` exist, and whether an external UI export/staging folder (e.g., Vite/AI Studio ZIP or prototype folder) is present.
2. **Recommend the best mode interactively:** Ask ONE question using the host agent's interactive question tool (`ask_question` / `AskUserQuestion`) when available, or numbered options otherwise. Always put the best match first prefixed with `(Recommended)`:
   - External UI export/staging folder detected or mentioned -> `(Recommended) Mode 5: UI Import & Design Sync (merge/replace UI + lock DESIGN.md & AGENTS.md)`
   - Missing `AGENTS.md` or `docs/` specs -> `(Recommended) Mode 3: Bootstrap Guardrails (AGENTS.md, CLAUDE.md, PRD, ADR, TASKS)`
   - Guardrails exist + uncommitted changes or branch ahead of `main` -> `(Recommended) Mode 1: Diff / PR Audit + Docs Sync`
   - Guardrails exist + clean working tree -> `(Recommended) Mode 2: Full Repo Audit & Pre-Ship Gate`
   - Always list all 5 modes so the user can choose any workflow in one click.
3. **Skip the picker** whenever the user's prompt already states a clear intent (e.g., *"audit my diff"*, *"research Stripe webhooks"*, *"bootstrap docs"*, *"import this Google AI Studio UI"*).

### Guided Question Rules (All Modes)
- Ask **one question at a time**, never a wall of 10 questions at once.
- Always put a concrete **`(Recommended)`** option first, grounded in what you observed in the codebase.
- Use `ask_question` / `AskUserQuestion` when supported; fall back to clean numbered choices in plain text.

## Mode Reference

| Mode | Trigger | Goal |
| :--- | :--- | :--- |
| **1. Diff / PR Audit** | Reviewing staged/branch changes or a PR | Verify delta against spec, 5 senior axes, structure/naming, and real tests |
| **2. Repo Audit & Ship Gate** | "Audit codebase", "pre-ship check", "clean structure", "update docs" | Whole-repo audit, static scan, security, tests, deploy gate, docs/ADR sync |
| **3. Bootstrap Guardrails** | New/undocumented repo, or "generate rules/specs" | Scaffold `AGENTS.md`, `CLAUDE.md`, `.agents/rules/`, `docs/` + guided interview to fill PRD, ADR, TASKS |
| **4. Deep Research / Spike** | "Research", "spike", unfamiliar API/SDK, library pick | Live-verify official docs, GitHub, Reddit, X *before* writing code |
| **5. UI Import & Design Sync** | Importing/merging UI from Google AI Studio, v0, Lovable, Stitch, or React/Next.js | Convert/merge UI cleanly, split god files, lock `DESIGN.md` + `AGENTS.md`, and verify workable build |

---

## Mode 3: Bootstrap Project Guardrails (Guided Interview)

Load [workspace-setup.md](./references/workspace-setup.md) and execute sequentially:

1. **Explore First:** Inspect existing files (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `README.md`, `AGENTS.md`, `docs/`, folder tree). Skip any interview question the repo already answers.
2. **Idempotent Scaffold:** Run [init_review_workspace.py](./scripts/init_review_workspace.py) (resolve its full path next to this `SKILL.md`; skips existing files automatically):
   ```bash
   python <skill-dir>/scripts/init_review_workspace.py --target "<project-root>" --dry-run
   python <skill-dir>/scripts/init_review_workspace.py --target "<project-root>"
   ```
3. **Smart Spec Interview (4 to 6 high-signal questions, one at a time):**
   Walk down unresolved decisions one by one with `(Recommended)` first:
   - Preferred communication language (`AGENTS.md` Rule #0, if not yet clear)
   - Product goal, target user, and core flows (`docs/prd/PRD.md`)
   - Explicit **Non-Goals** to exclude from v1 (prevents AI scope creep)
   - Durable Tech Stack / Architecture choices (`docs/adr/001-architecture.md`; pre-fill from repo when already set)
   - Initial 3 to 5 vertical-slice milestones (`docs/TASKS.md`)
4. **Fill & Review Gate:** Populate `AGENTS.md` (exact build/lint/typecheck/test commands + boundaries), `CLAUDE.md` (`@AGENTS.md`), `docs/prd/PRD.md`, `docs/adr/001-*.md`, and `docs/TASKS.md`. Summarize what was written and ask interactively for the next step:
   - `(Recommended) Approve & make initial docs commit`
   - `Trim or adjust scope / non-goals`
   - `Start Task 1 immediately`

---

## Mode 4: Deep Research / Technical Spike

Load [research-spike.md](./references/research-spike.md) and **do not write production code** during this mode:
1. If key constraints are missing (region, pricing tier, runtime, or comparison criteria), ask 1 to 2 clarifying questions one at a time with `(Recommended)` options first.
2. Query **official docs / changelogs / `context7`** first (never guess endpoints, headers, or SDK signatures).
3. Cross-check **GitHub** (issues/releases), **Reddit**, and **X** for rate-limit traps, pricing quirks, and breaking changes.
4. Label anything requiring a live key or live test `[UNVERIFIED]`.
5. Deliver the structured **Spike Brief** (or save to `docs/spikes/YYYY-MM-DD-<topic>.md`), then offer an interactive next step:
   - `(Recommended) Save choice as ADR + add to TASKS.md`
   - `Implement first vertical slice now`
   - `Research an alternative option`
   - `Keep brief only`

---

## Mode 5: UI Import & Design Sync (Google AI Studio / v0 / Lovable / React -> Repo)

Load [ui-import.md](./references/ui-import.md) and execute sequentially without redesigning the locked visual look:
1. **Inspect Silently:** Check existing `AGENTS.md`, `DESIGN.md`, `docs/prd/`, `docs/adr/`, target frontend framework & Tailwind version (`v3` vs `v4`), and the source UI export format (Vite SPA, `importmap`/CDN scripts, Next.js, god files).
2. **Guided Decisions (one question at a time, `(Recommended)` first):** Resolve only what is unclear: Merge vs Replace vs new Monorepo `frontend/`; multi-surface route-group isolation (e.g., storefront vs `/admin`); `DESIGN.md` + `AGENTS.md` lock strategy; Mockup-First (`lib/mock/`) vs wiring existing API.
3. **Harden & Migrate:** Strip `importmap`/CDN scripts, convert `react-router-dom` & `VITE_*` env vars, apply leaf `'use client'` + SSR hydration guards, harmonize Tailwind v3/v4 `@theme` & `next/font`, and split >200-line god files into modular feature + `components/ui/` primitives.
4. **Lock Design System & Verify:** Populate `DESIGN.md` from [design-system.md.tpl](./assets/docs/design-system.md.tpl), link it inside `AGENTS.md`, sync `PRD.md`/`TASKS.md`, run build/typecheck + `pre_ship_scan.py` + live clickable browser check, then offer 1-click commit/cleanup.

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
   - Update `docs/prd/`, `docs/specs/TECH_SPEC.md`, `docs/TASKS.md`, and add new numbered `docs/adr/00X-*.md` records (marking superseded ADRs as `Superseded by ADR-00X` rather than deleting history) during docs/ship passes, OR list **Spec/ADR Drift** under Findings when performing a read-only audit.

### Step 6: Interactive Next-Step Choice
After presenting the Audit Verdict, offer a concise 1-click next step with the best `(Recommended)` option first:
- If Blockers exist -> `(Recommended) Fix Blockers, re-run checks, and sync docs` / `Fix Blockers only` / `Sync PRD/ADR/TASKS only` / `Keep report only`
- If clean except Spec/ADR drift -> `(Recommended) Sync PRD, ADR, and TASKS` / `Fix Warnings too` / `Keep report only`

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

# Project Constitution (`AGENTS.md`)

Keep this file concise and high-signal. Update it whenever commands or architectural boundaries change. `CLAUDE.md` imports this file via `@AGENTS.md` so all coding agents follow one source of truth.

## 1. Commands (Exact)
- **Install:** `<e.g. npm install / uv sync>`
- **Run Dev:** `<e.g. npm run dev / uvicorn app.main:app --reload>`
- **Lint / Format:** `<e.g. npm run lint / ruff check .>`
- **Typecheck:** `<e.g. npm run typecheck / mypy .>`
- **Test:** `<e.g. npm test / pytest>`

## 2. Architecture & Boundaries
- **Entry points:** `<list main app/router entry files>`
- **Modularity rule:** Organize by business feature/domain (`modules/<domain>/` or `features/<domain>/`); keep routes thin and separate domain logic from HTTP/UI/DB IO.
- **Specs & Decisions:** Product scope in `docs/prd/`, technical specs in `docs/specs/`, vertical-slice checklist in `docs/TASKS.md`, research spikes in `docs/spikes/`, UI visual tokens/rules in `DESIGN.md` (when present), and durable tech decisions in numbered `docs/adr/00X-*.md` (mark replaced ADRs `Superseded` instead of deleting them).
- **Additional Rules:** Follow `.agents/rules/review-gate.md` and `.agents/rules/structure-and-research.md` (auto-loaded in Antigravity; read on demand in Claude Code, Cursor, and Codex).

## 3. Non-Negotiable Rules
0. **Language Preference:** Communicate with the user in `<preferred language, e.g. English / Bengali-Banglish>` by default (keep code, identifiers, commit/PR titles, and technical docs in clean English unless asked otherwise).
1. **Research before unfamiliar APIs:** Verify live docs, rate limits, and gotchas (`docs/spikes/`) instead of guessing endpoints or SDK methods.
2. **Plan before non-trivial edits:** Propose a short vertical-slice plan and wait for approval before touching multiple files.
3. **No god files or messy naming:** Keep UI files (`.tsx`/`.jsx`) `<=200` lines and backend/core modules `<=500` lines; match the stack's naming convention and split mixed-concern files before adding more code.
4. **Test-first for logic & bugs:** Write or update a failing test from acceptance criteria before implementing the fix/feature.
5. **Never trust client input:** Validate schemas and enforce auth/ownership server-side at every boundary.
6. **Verify before claiming done:** Run actual test/lint/typecheck commands after the final edit and report exact results.
7. **UI/UX Hygiene (when building interfaces):**
   - Separate sidebar/submenu items open dedicated standalone views (avoid duplicate page tab bars above them; keep tabs for multi-section forms).
   - Enforce `cursor: pointer` on interactive controls and reuse shared UI primitives (`components/ui/`) instead of duplicating markup.
   - Keep UI copy concise: omit redundant subtitles, card intros, or empty-state filler that merely restate a heading or badge.

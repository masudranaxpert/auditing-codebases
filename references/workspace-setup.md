# Workspace Rules & Docs Hygiene

Load this reference when running **Mode 3 (Bootstrap)** or auditing project rules/documentation.

---

## 1. Keep Rules Lean (Avoid Context Bloat)
Agents enforce rule file size limits and shared context budgets. Bloated `AGENTS.md` / `CLAUDE.md` files degrade adherence.

**Include only non-obvious project facts:**
- Preferred user communication language (`Rule #0`, ask during setup if not yet known)
- Exact commands to install, build, lint, typecheck, and test
- Architecture boundaries (folder ownership, dependency direction)
- Non-negotiable security/data invariants and concise UI/UX hygiene rules
- Where specs, tasks, and ADRs live (`docs/prd/`, `docs/specs/`, `docs/adr/`, `docs/TASKS.md`)
- Single source of truth for multi-agent setups (`CLAUDE.md` containing `@AGENTS.md`)

**Do NOT include:**
- Generic coding tutorials ("write clean code", "use meaningful variable names")
- Long API dumps that belong in on-demand docs or `skills/`

---

## 2. Scaling Specs to Risk (No Waterfall Trap)
| Change Size | Required Docs |
| :--- | :--- |
| Small bugfix / copy tweak / UI move | `docs/TASKS.md` item (plus 1-line `PRD.md` tweak only if explicitly contradicted) |
| Medium / major feature | 1-page `PRD-lite` + short `Tech Spec` + `docs/TASKS.md` slices |
| Greenfield app / core architecture shift | `AGENTS.md` + `CLAUDE.md` + `PRD-lite` + `Tech Spec (ARD)` + numbered `ADRs` + `docs/TASKS.md` |

---

## 3. PRD vs ADR vs TASKS Update Rules
- **Product scope / feature added, changed, or removed:** Update `docs/prd/PRD.md` (including explicit Non-Goals).
- **Durable technical / architectural choice (stack, DB, auth, storage, hosting):** Add a new numbered `docs/adr/00X-<slug>.md`. Never overwrite or delete historical ADRs; mark replaced decisions `Status: Superseded by ADR-00X`.
- **Day-to-day vertical slices and small moves:** Track in `docs/TASKS.md` (`[ ]` -> `[x]`) and commit after each completed slice.

---

## 4. Keeping Specs Alive (Preventing Spec Drift)
- Update the spec when behavior changes, or explicitly archive completed feature specs so future agents do not read outdated rules as current truth.
- After any painful bug or missed review edge case, add **one concise line** to `.agents/rules/review-gate.md` (or `AGENTS.md`) so the mistake never repeats.

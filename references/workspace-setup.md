# Workspace Rules & Docs Hygiene

Load this reference when running **Mode 3 (Bootstrap)** or auditing project rules/documentation.

---

## 1. Keep Rules Lean (Avoid Context Bloat)
Antigravity enforces per-file limits (24 KB per rule file) and a shared rules token budget. Bloated `AGENTS.md` / `CLAUDE.md` files degrade agent adherence.

**Include only non-obvious project facts:**
- Preferred user communication language (`Rule #0`, ask the user during setup if not yet known)
- Exact commands to install, build, lint, typecheck, and test
- Architecture boundaries (folder ownership, dependency direction)
- Non-negotiable security/data invariants and concise UI/UX layout rules
- Where specs, tasks, and ADRs live (`docs/prd/`, `docs/specs/`, `docs/adr/`, `docs/TASKS.md`)
- Single source of truth for multi-agent setups (`CLAUDE.md` containing `@AGENTS.md`)

**Do NOT include:**
- Generic coding tutorials ("write clean code", "use meaningful variable names")
- Long API dumps that belong in on-demand docs or `skills/`

---

## 2. Scaling Specs to Risk (No Waterfall Trap)
| Change Size | Required Docs |
| :--- | :--- |
| Small bugfix / copy tweak | Ticket or 2-line problem statement + regression test |
| Medium / major feature | 1-page `PRD-lite` + short `Tech Spec` |
| Greenfield app / core architecture shift | `AGENTS.md` + `PRD-lite` + `Tech Spec (ARD)` + `ADRs` for durable choices |

## 3. Keeping Specs Alive (Preventing Spec Drift)
- Update the spec when behavior changes, or explicitly archive completed feature specs so future agents do not read outdated rules as current truth.
- After any painful bug or missed review edge case, add **one concise line** to `.agents/rules/review-gate.md` (or `AGENTS.md`) so the mistake never repeats.

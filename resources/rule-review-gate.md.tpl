# Review & Quality Gate Rules

Apply these checks before finishing any feature, refactor, or PR:

1. **Diff & Scope Check:** Inspect `git status` and `git diff` to confirm only intended files changed and non-goals were not added.
2. **Fresh-Context Review:** Audit changes as an independent reviewer (or invoke the `auditing-codebases` skill) for:
   - AuthN/AuthZ & IDOR on every modified endpoint or action
   - Input validation, parameterized queries, and safe error responses (no stack traces/PII to clients)
   - Race conditions, N+1 queries, and closed resources on error paths
   - Over-engineering (delete pass-through wrappers, dead code, and speculative flags)
3. **Test Integrity:** Reject tests that mock away the unit under test or only assert happy paths. Include failure/auth/boundary cases.
4. **Pre-Ship Hygiene & Docs Sync:** Verify `.env.example` reflects any new env vars, migrations are reversible, no `localhost` or debug prints leaked into production paths, and `docs/prd/`, `docs/specs/`, `docs/adr/`, and `docs/TASKS.md` stay synced when behavior or architecture changes.
5. **Prevent Repeats:** When a subtle bug or missed edge case is caught, add one concise rule here so it never recurs.

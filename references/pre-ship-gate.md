# Pre-Ship & Production Readiness Gate

Load this reference for Mode 2 (Full Repo / Pre-Ship Audit) or before merging a release PR.

---

## 1. Local-Trap Audit
Run `python scripts/pre_ship_scan.py --target "<project-root>"` first, then inspect manually for:
- Hardcoded `localhost`, `127.0.0.1`, or machine-specific paths (`C:\Users\...`, `/Users/...`, `/home/...`) outside dev configs/tests.
- Required environment variables missing from `.env.example` or startup config validation (fail-fast at boot if missing).
- `.env` or credential files accidentally tracked by git (`git ls-files .env*`).
- Assumptions that only hold locally (e.g., local SQLite file in a stateless container, missing CORS origin config for prod domain).

## 2. Database & Migration Safety
- Are schema changes captured in reversible migrations rather than manual DB edits?
- Are destructive changes (dropping columns/tables, tightening `NOT NULL` without default) split safely for zero-downtime deploy?
- Is there a clear **rollback** path if the release fails right after deploy?

## 3. Runtime & End-to-End Verification
Unit tests alone are not enough for ship readiness:
- **APIs:** Start the server locally (or in test client) and verify real HTTP status codes, auth rejection (`401`/`403`), validation (`400`/`422`), and DB persistence.
- **Web UIs:** Verify real rendered flows in a browser (console errors = 0, failed network requests checked, mobile + desktop viewport sanity).
- **External Integrations:** Confirm timeouts, retries with backoff (only on idempotent operations), and circuit/fallback behavior when third-party APIs fail.

## 4. CI/CD, Observability & Release Gate
- **CI Green:** Lint, typecheck, and full test suite pass on a clean runner (not only a dirty local cache).
- **Living Docs & ADRs Synced:** Confirm `docs/prd/`, `docs/specs/`, and `docs/adr/` reflect current routes, data models, auth patterns, and vertical-slice status without unimplemented claims.
- **Structured Logging & Healthcheck:** App exposes a lightweight health endpoint (`/health` or `/ready`) and logs errors with request/correlation IDs without PII/secrets.
- **Human Sign-Off:** Agents prepare PRs and run checks; **humans** approve production deploys and verify post-deploy smoke tests.

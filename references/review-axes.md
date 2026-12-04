# Senior Review Axes (Deep Checklist)

Load this reference during Step 3 of `auditing-codebases`. Focus on high-impact defects; ignore formatting rules that linters already enforce.

---

## 1. Spec Alignment & Scope
- Does every acceptance criterion in the PRD/ticket map to real code and a real test?
- Were explicit **non-goals** respected, or did the implementation silently add unrequested features/flags?
- If no spec existed, state the inferred behavioral contract and highlight ambiguous edge cases that need owner confirmation.

## 2. Architecture, Reusability & Ecosystem Best Practices
- **Reuse Over Reinvention:** Did the author pull/use suitable installed libraries, UI registries (e.g., Base UI, Radix, React Aria, shadcn/Kobra/EvilCharts/AffectUI/Transitions.dev, Hugeicons), or stdlib helpers — instead of hand-coding custom modals, charts, inputs, or animations from scratch?
- **Component & Helper Reuse (DRY):** Flag duplicated styled `<button>`, `<input>`, alert, or table markup across React pages (promote to `components/ui/`), and duplicated domain rules across backend routes.
- **Ecosystem Idioms:**
  - *React:* Composition over 20-prop monoliths, logic extracted to custom hooks (`use*.ts`), `.tsx` files kept lean (<= ~150–200 lines).
  - *FastAPI / Python:* Thin routers, `Annotated[..., Depends(...)]`, Pydantic schemas, domain logic in `service.py`/`repository.py`.
  - *Go:* Stdlib first, small interfaces, clean `internal/` boundaries.
- **Boundary Integrity:** Domain/business logic isolated from HTTP controllers, CLI parsers, or UI views.
- **Abstraction Tax:** Flag pass-through interfaces or speculative wrappers that add indirection without removing complexity.
- **File & Diff Health:** Flag `.tsx`/`.jsx` files past ~200 lines and backend files past ~500 lines when multiple edit intents are mixed.
- **Remedy Rule:** Every structural finding must name the concrete move (e.g., *"Pull Chart from EvilCharts/Kobra instead of hand-rolling SVG"*, *"Extract `CreateClientModal.tsx` and compose from `components/ui/` primitives"*).

## 3. Security (OWASP / STRIDE Trace)
Trace every external input (HTTP body, query params, headers, webhooks, uploaded files, env/CLI args):
- **AuthN & AuthZ (Server-Side):** Every protected route/action verifies identity AND ownership (`user_id` / `org_id` check). Watch for **IDOR** where user-supplied IDs are trusted directly.
- **Injection:** SQL/NoSQL queries use parameterized bindings; shell commands avoid string interpolation (`shell=False` / argv list); HTML/templates escape untrusted output.
- **Secrets & PII:** Zero API keys, tokens, passwords, or private keys in source, tests, fixtures, or logs. Error responses must not leak stack traces, SQL strings, or internal paths.
- **Rate Limits & Abuse:** Auth, OTP, password reset, upload, and expensive AI/search endpoints enforce size limits, timeouts, and rate/concurrency bounds.

## 4. Correctness, Concurrency & Performance
- **Boundary Inputs:** Check `null`/`None`, empty arrays/strings, `0`, negative numbers, Unicode/long strings, and timezone/UTC handling.
- **Error Handling:** Reject bare `except:` / empty `catch {}` blocks that swallow failures and pretend an operation succeeded. Errors must either recover cleanly or propagate with context.
- **Race Conditions & TOCTOU:** Multi-step read-then-write flows (balance checks, inventory, quota, uniqueness) must use DB transactions, atomic updates, or unique constraints.
- **Database Queries:** Hunt for **N+1 queries** inside loops, missing pagination on list endpoints (`LIMIT`), and unindexed `WHERE`/`ORDER BY` columns on growing tables.
- **Resource Cleanup:** Streams, DB connections, file handles, and background timers close cleanly on error paths.

## 5. Test Integrity (Catching "Fake" AI Tests)
LLMs frequently write tests that pass while proving nothing. Reject tests that exhibit:
- **Mock-Everything Syndrome:** Mocking the exact service/function under test so only mock return values are asserted.
- **Implementation Mirroring:** Tests copied from buggy code rather than spec requirements (e.g., asserting wrong status codes or loosened tolerances).
- **Happy-Path Only:** Missing tests for `401`/`403`/`404`/`422`, invalid payloads, duplicate writes, or external timeout failures.
- **Silent Skips:** `@pytest.mark.skip`, `it.skip`, or relaxed assertions added just to turn CI green.

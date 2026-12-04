# Tech Spec (ARD): <Feature or System Name>

> 1–5 pages max. Bridges `docs/prd/PRD.md` to concrete vertical slices.

## 1. Context & Linked Docs
- PRD: `docs/prd/PRD.md`
- Related ADRs: `docs/adr/`

## 2. Proposed Structure
- Modules / folders / routes to add or modify:
  - `src/...`

## 3. Data Model & State Boundaries
- Tables / collections / schemas / migrations
- Client state vs. URL state vs. persistent DB state

## 4. Interfaces & Contracts
- API endpoints (method, path, request/response schemas, status codes)
- Events / background jobs / external integrations

## 5. Constraints & Non-Functional Requirements
- AuthN/AuthZ rules, rate limits, timeouts, idempotency, performance targets

## 6. Vertical Slices (Implementation Plan)
1. **Slice 1:** Schema + migration + unit tests
2. **Slice 2:** Core service + endpoint + integration tests
3. **Slice 3:** UI / client wiring + end-to-end verification

## 7. Test & Rollout Plan
- What automated checks prove each acceptance criterion
- Env vars needed, migration order, and rollback plan

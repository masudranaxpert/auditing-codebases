# Deep Research & Technical Spike Mode

Load this reference for **Mode 4 (Deep Research / Spike)** whenever integrating an unfamiliar API/SDK (e.g., IMDb/TMDB, Stripe, OAuth), picking a library/architecture, or debugging an undocumented external behavior.

**Core Rule:** **Do NOT write production implementation code during Research Mode.** Research first, verify live sources, deliver an evidence-backed brief, and wait for sign-off.

---

## 1. Multi-Source Lookup Protocol

Never rely on stale model training weights for endpoints, SDK methods, pricing, or breaking changes. Query live sources in this order:

1. **Official Docs & Changelogs (Primary Truth):**
   - If `context7` MCP (`resolve-library-id` -> `query-docs`) is available, pull current library/framework docs.
   - Run targeted web searches for official API docs, OpenAPI/Swagger specs, `llms.txt`, rate limits, auth schemes, and recent deprecation/changelog notices.
2. **GitHub (Code & Issues Reality Check):**
   - Search GitHub repos, release notes, and open/closed issues for real-world bugs, version incompatibilities, and working examples.
3. **Reddit, X & Engineering Blogs (Gotchas & Trade-offs):**
   - Search Reddit (`r/ExperiencedDevs`, language/framework subreddits), X, and dev blogs for production pain points (hidden quota limits, billing traps, latency spikes, unsupported edge cases).

---

## 2. Verification Rules (Anti-Hallucination)

- **Read actual snippets/pages**, not just search titles, before citing an endpoint, field name, header, or SDK signature.
- **Label gaps explicitly:** If an endpoint requires a paid tier, API key, or live test you cannot run right now, mark it `[UNVERIFIED - requires live test/key]` instead of guessing.
- **Optional Sanity Script:** For tricky integrations when credentials exist, write a minimal throwaway probe script (never inside `src/`) to confirm the real response shape before coding.

---

## 3. Research Brief Output Format

Deliver inline or save to `docs/spikes/YYYY-MM-DD-<topic>.md` when the decision should persist:

```markdown
# Technical Spike: <Topic / API / Decision>

## Goal
What question or integration this spike answers.

## Verified Facts (with Sources)
- **Auth & Base URL:** ...
- **Key Endpoints / SDK Signatures:** ...
- **Rate Limits, Quotas & Pricing:** ...
- **Constraints / Deprecations:** ...

## Community Gotchas (GitHub / Reddit / X)
- Real pitfalls, edge cases, or version traps found in the wild.

## Options & Recommendation
| Option | Pros | Cons | Verdict |
| :--- | :--- | :--- | :--- |
| Option A | ... | ... | Recommended / Rejected |

## Unverified / Next Steps
- [ ] Items requiring API key, sandbox test, or owner decision before implementation.
```

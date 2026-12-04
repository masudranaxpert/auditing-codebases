# Structure, Naming & Research Rules

Apply these guardrails whenever researching integrations or creating/editing files:

1. **Research Before Guessing (Spike First):** Before integrating an unfamiliar API, SDK, or external service, verify live official docs, rate limits, auth, and GitHub/community gotchas first. Never invent endpoints or SDK methods from memory; record findings in `docs/spikes/` for non-trivial choices.
2. **Modular by Feature, Not Giant Monolith Files:** Group new features into domain modules (`features/<domain>/` or `modules/<domain>/`) with clear public boundaries rather than dumping unrelated code into root `app`, `utils`, or `helpers`.
3. **Reuse Over Reinvention & No God Files:** Always follow each stack's idiomatic best practices and reuse suitable installed libraries/registries instead of hand-rolling raw primitives (for React UIs, pick fitting registries/libraries such as Base UI, Radix, React Aria, shadcn/Kobra/EvilCharts/AffectUI/Transitions.dev, Hugeicons, compose from `src/components/ui/`, and keep `.tsx`/`.jsx` files <= ~150–200 lines; keep backend files <= ~300–500 lines). Split mixed-concern files by edit intent before adding code.
4. **Consistent Naming:** Match the stack's standard (`snake_case` for Python, `kebab-case` + role suffixes or repo-matched `PascalCase.tsx` for JS/TS, short lowercase packages + `snake_case.go` for Go). Never create `misc`, `temp`, `final2`, or space-separated code files.
5. **Clean Up as You Go:** When splitting or moving files, update imports and delete obsolete files in the same change.

# UI Import, Merge & Design System Sync (Mode 5)

Load this reference when importing or merging UI generated in external builders (**Google AI Studio, Stitch, v0, Lovable, Bolt, Figma Make**) or standalone React/Next.js prototypes into a production codebase.

**Core Rule:** Preserve the user's locked visual look (zero unsolicited redesign) while hardening architecture, modularity, framework compatibility, and `DESIGN.md` / `AGENTS.md` consistency.

---

## 1. Silent Inspection First (Never Ask What Files Already Show)

Before asking any question, inspect BOTH the target repository and the source UI export:
1. **Target Repo:** Read `AGENTS.md`, `DESIGN.md` (or `docs/DESIGN.md`), `docs/prd/`, `docs/adr/`, `docs/TASKS.md`, folder layout (monorepo `frontend/` + `backend/` vs single app), target framework (`next`, `vite`, React version), Tailwind version (`v3` config vs `v4` `@import "tailwindcss"` + `@tailwindcss/postcss`), and existing UI primitives (`components/ui/`).
2. **Source UI Export:** Detect export shape:
   - Vite/React SPA (`index.html`, `vite.config.*`, `src/App.tsx`, `src/main.tsx`, `react-router-dom`, `VITE_*` env vars)
   - Next.js App/Pages export (`app/` or `pages/`)
   - Playground artifacts (`<script type="importmap">`, CDN script/ESM URLs like `esm.sh` or `cdn.tailwindcss.com`, inline Google Font `<link>` tags)
   - God files (`App.tsx` > 200 lines), inline mock arrays, and hardcoded API keys.

---

## 2. Guided Decision Interview (One Question at a Time, `(Recommended)` First)

Skip any question already answered by the user's prompt or repo ADR. Ask only what is unresolved, one at a time via `ask_question` / `AskUserQuestion` (or numbered options):

1. **Integration Strategy** (only if a frontend already exists; otherwise confirm monorepo `frontend/` vs root):
   - `(Recommended) Merge into existing frontend` (keep existing routes/API, add new screens in clean route groups, harmonize shared primitives)
   - `Replace existing frontend completely` (archive/replace old UI, keep backend & docs intact)
   - `Create fresh frontend/ inside monorepo` (keep `backend/` and `docs/` untouched)
2. **Surface & Layout Isolation** (when adding a second surface like an Admin Panel or Customer Portal):
   - `(Recommended) Isolate shells with route groups` (single Root `app/layout.tsx`, separate nested layouts for storefront vs `/admin`)
   - `Share the existing navigation shell`
3. **Design System Lock (`DESIGN.md` + `AGENTS.md`):**
   - `(Recommended) Extract exact colors, fonts, spacing, radii & component patterns into DESIGN.md and link it in AGENTS.md`
   - `Keep existing DESIGN.md and adapt imported UI tokens to match it`
   - `Skip DESIGN.md update`
4. **Data Layer Strategy:**
   - `(Recommended) Mockup-First` (extract inline mock arrays into typed `lib/mock/` services so all screens are 100% clickable now and backend swaps cleanly later without touching JSX)
   - `Wire directly to existing backend API endpoints now`

---

## 3. Framework Hardening & Migration Checklist

Apply every relevant transformation cleanly during import:

### A. Strip Playground / SPA Artifacts
- Remove `<script type="importmap">`, CDN Tailwind scripts, and `https://esm.sh/...` URL imports; install required packages via the project's real package manager (`npm`/`pnpm`/`bun`).
- Remove unused `index.html`, `vite.config.*`, and `src/main.tsx` when migrating into Next.js.
- Replace `import.meta.env.VITE_*` with `process.env.NEXT_PUBLIC_*`, and **never** expose private API keys (e.g., `GEMINI_API_KEY`, DB credentials) in client code.

### B. Next.js App Router Adaptation (when target is Next.js)
- **Routing:** Convert `react-router-dom` (`<BrowserRouter>`, `<Routes>`, `<Link to=...>`, `useNavigate`, `useParams`) to file-system routes (`app/.../page.tsx`), `next/link` (`href`), and `next/navigation` (`useRouter`, `useParams`, `useSearchParams`).
- **Route Groups for Multi-Surface Merges:** Keep ONE root `app/layout.tsx` (`<html>`, `<body>`, global fonts/providers) to avoid full-page reloads. Separate public vs admin shells cleanly (e.g., `app/(storefront)/layout.tsx` and `app/admin/layout.tsx`). Note that route groups organize UI only; real auth guards belong in middleware + server checks.
- **Client/Server Boundaries & Hydration:** Add `'use client'` ONLY to interactive leaf components. Guard direct `window`, `document`, `localStorage`, or non-deterministic `Date.now()` reads inside `useEffect` (with mounted fallback) to prevent SSR hydration mismatches.
- **Tailwind v3 vs v4 Hygiene:** Match the target project's Tailwind version. For Tailwind v4, never paste legacy `@tailwind base/components/utilities` directives or conflicting `tailwind.config.js`; map custom tokens into `@theme` inside `app/globals.css`.
- **Fonts & Images:** Migrate `<link>` Google Fonts to `next/font/google`, and configure external image hostnames in `next.config.*` if using `next/image`.

### C. Modularity & Anti-God-File Split
- Split monolithic `App.tsx` (>200 lines) into focused pages (`<=200` lines per `.tsx`), feature folders (`components/<surface>/`), and shared primitives (`components/ui/`).
- Extract hardcoded mock data into typed `lib/mock/` modules with clean interfaces matching future backend DTOs.

---

## 4. Sync `DESIGN.md`, `AGENTS.md` & Living Docs

1. **Create or Update `DESIGN.md`** (at repo root, or `docs/DESIGN.md` if the repo already keeps it there) using [design-system.md.tpl](../assets/docs/design-system.md.tpl):
   - Populate machine-readable YAML tokens (exact hex colors, font families/sizes, radii, spacing, component token references like `{colors.primary}`).
   - Write concrete, actionable Markdown rules (no vague poetic adjectives; state exact borders, contrast, density, and Do/Don't rules).
   - If available, suggest or run `npx @google/design.md lint DESIGN.md`.
2. **Update `AGENTS.md`:** Add or update the Design System reference pointing to `DESIGN.md` and note key UI boundaries (`components/ui/`, route layout structure) so every future agent session matches the locked visual look automatically.
3. **Sync Specs:** If the imported UI introduced new screens or user flows, update `docs/prd/PRD.md` and `docs/TASKS.md` to stay in sync.

---

## 5. Mandatory Verification Loop (Never Leave a Half-Broken Import)

1. Run the target frontend's real checks (`npm run typecheck` / `tsc --noEmit`, `npm run lint`, `npm run build`) and fix every error until green.
2. Run `python <skill-dir>/scripts/pre_ship_scan.py --target "<project-root>"` to catch leftover `VITE_` / `localhost` traps, leaked keys, or >200-line UI god files.
3. Verify the running app (`npm run dev`) in a browser (or browser agent): confirm key pages render cleanly, interactive flows (navigation, modals, forms, cart/tabs) work without console errors, and mobile + desktop layouts hold up.
4. Offer a 1-click next step:
   - `(Recommended) Approve, remove temporary UI staging folder (if any), and commit`
   - `Tweak visual details or component split first`
   - `Run Mode 1 Diff Audit before committing`

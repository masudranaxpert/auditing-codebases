# Project Structure, Reusability & Naming Conventions

Load this reference during **Mode 1/2 (Review & Cleanup)** or before adding new features/modules so code stays modular, idiomatic, and reusable across the whole stack.

---

## 1. Reuse & Ecosystem Best Practices (Before Writing New Code)

Never reinvent UI primitives, state plumbing, or boilerplate that an ecosystem library or standard library already solves cleanly.

### React / TypeScript / Next.js
- **Pick the right component ecosystem for the product** (do not force one library blindly, and never hand-roll accessible primitives from scratch):
  - **Headless / Registry UI:** Base UI, Radix UI, React Aria Components, shadcn/ui + custom registries (`@kobra/*`, `@affectui/*` in `components.json`), Mantine, or Ark UI.
  - **Data Viz & Tables:** EvilCharts (`evilcharts.com` / Recharts / ECharts), `@kobra/chart`, TanStack Table.
  - **Motion & Micro-interactions:** `transitions-dev` CLI (`npx transitions-dev add ...`), View Transitions API, Motion.
  - **Icons:** Pick one clean set per project (e.g., Hugeicons `@hugeicons/react`, Heroicons, Material Symbols).
- **100% Component Reuse & Composition:** Build features by composing shared primitives (`src/components/ui/`) and domain subcomponents (`*Table.tsx`, `*Modal.tsx`, `*Card.tsx`). Never copy-paste styled `<button>`, `<input>`, `<select>`, or alert markup across pages.
- **Separate Logic from JSX:** Move API calls, polling, and multi-field state into custom hooks (`use*.ts`) or `lib/` helpers so view files remain declarative and short.
- **Composition over Prop-Explosion:** Prefer compound components and `children` slots over 20-prop monolithic components.

### Python (FastAPI / Backend)
- Use `Annotated[..., Depends(...)]`, Pydantic v2 schemas, `pydantic-settings`, `pwdlib[argon2]`, `PyJWT`, and thin routers calling domain services (`service.py` / `repository.py`). Never duplicate auth, rate-limit, or DB logic across routes.

### Go
- Prefer standard library (`net/http`, `slog`, `errors.Is/As`), small consumer-defined interfaces, and `internal/<domain>/` packages over unnecessary frameworks.

---

## 2. Core Architectural Rules

1. **Package-by-Feature (Screaming Architecture):** Group code by business domain (`features/clients/`, `modules/movies/`) rather than giant global `controllers/`, `utils/`, or `helpers/`.
2. **One-Way Dependency Direction:**
   `entry/routes -> feature/module -> shared/ui`
   - Features/modules must **not** deep-import internal files of sibling features or join across another module's private tables. Expose a narrow public facade (`index.ts`, `__init__.py`, or Go package API).
3. **Co-locate What Changes Together:** Keep a feature's components, hooks, schemas/types, and tests near each other unless reused across 3+ domains (Rule of Three) or shared UI primitives.
4. **Match Existing Repo Conventions:** Never invent a second parallel folder scheme when the repo already has a coherent one.

---

## 3. Anti-God-File & Split-by-Edit-Intent Policy

Treat file size as a **smoke detector**, not a religion:

| File Type & Size | Signal | Action |
| :--- | :--- | :--- |
| React / UI (`.tsx`, `.jsx`) <= ~150 lines | Healthy | Focused component, modal, table, or primitive |
| React / UI (`.tsx`, `.jsx`) > ~200 lines | Split signal | Extract subcomponents, custom hooks (`use*.ts`), or shared UI primitives |
| Backend / Core (`.py`, `.ts`, `.go`) <= ~300 lines | Healthy | Normal cohesive module |
| Backend / Core (`.py`, `.ts`, `.go`) ~500+ lines | Plan split | Separate routing, service logic, repository/IO, and schemas |
| Any code file ~800–1000+ lines | Smell / Blocker on growth | **Split first** before piling on new features |

---

## 4. Ecosystem File & Folder Naming Conventions

Use **one** consistent casing style per ecosystem. Ban vague/junk names: `misc`, `stuff`, `temp`, `final2`, `new_file`, `helpers2`, or spaces in code paths.

- **React / TS / Next.js:** `kebab-case` folders & non-component modules (`movie.service.ts`, `use-movies.ts`); `PascalCase.tsx` for React components (or `kebab-case` matching repo/registry convention).
- **Python (FastAPI / Django):** `snake_case` everywhere (`modules/<domain>/` with `__init__.py`, `router.py`, `schemas.py`, `service.py`, `repository.py`, `models.py`).
- **Go:** Short lowercase packages (`internal/movie`, `internal/auth`), `snake_case.go` by role (`handler.go`, `service.go`, `repository.go`, `model.go`).

---

## 5. Root Hygiene (Keep Project Root Clean)

- **Python:** Route tool caches inside `.venv/.cache/` in `pyproject.toml` (`pytest`, `ruff`, `mypy`) and set `pythonpath = ["."]`. Avoid `pip install -e .` dropping `*.egg-info/` into app repo roots.
- **JS/TS & General:** Keep `.gitignore` covering `node_modules/`, `.venv/`, `dist/`, `build/`, `.next/`, `coverage/`, and `.env*` (except `.env.example`).

---

## 6. Structure Cleanup Workflow

1. Identify duplicated primitives, mixed-concern files, and oversized files (>200 lines UI / >500 lines backend).
2. Pull or install missing UI/library primitives first instead of extracting bespoke clones.
3. Split one cohesive seam at a time, update imports, delete dead code in the same pass, and re-run build/typecheck/tests immediately.

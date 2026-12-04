---
version: "1.0"
name: "<Project Name> Design System"
description: "<One-sentence summary of visual direction and product surface>"

colors:
  primary: "#0F172A"
  accent: "#EA580C"
  surface: "#FFFFFF"
  surface-muted: "#F8FAFC"
  border: "#E2E8F0"
  text-primary: "#0F172A"
  text-muted: "#475569"
  success: "#16A34A"
  error: "#DC2626"

typography:
  heading:
    fontFamily: "<Heading Font, sans-serif>"
    weights: [600, 700]
  body:
    fontFamily: "<Body Font, sans-serif>"
    baseSize: "1rem"
    lineHeight: 1.5
  mono:
    fontFamily: "<Mono Font, monospace>"

rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
  full: "9999px"

spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "48px"

components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.surface}"
    rounded: "{rounded.md}"
  card:
    backgroundColor: "{colors.surface}"
    borderColor: "{colors.border}"
    rounded: "{rounded.lg}"
---

# Design System (`DESIGN.md`)

> Single source of truth for UI look and feel. Linked from `AGENTS.md` so every coding agent preserves consistent colors, typography, spacing, and component patterns across sessions.

## Visual Direction
- Describe the exact visual style, density, and contrast rules in concrete terms (avoid vague adjectives).

## Colors & Contrast
- **Primary (`{colors.primary}`):** Main text, headings, primary navigation.
- **Accent (`{colors.accent}`):** Primary CTA buttons, active focus states (use sparingly: one main focal accent per view).
- **Surfaces (`{colors.surface}`, `{colors.surface-muted}`):** Page backdrop vs card/table separation with `1px solid {colors.border}`.

## Typography & Layout
- Use only the fonts declared above via `next/font` (or local CSS `@font-face`).
- Follow the spacing scale (`4px / 8px / 16px / 24px / 48px`); avoid arbitrary pixel offsets.

## Surface & Component Boundaries
- Shared primitives live in `components/ui/` (buttons, inputs, badges, modals, tables).
- Keep public storefront/customer components separate from admin dashboard components.

## Do's and Don'ts
- **Do** reuse existing tokens and `components/ui/` primitives on every new screen or modal.
- **Do** keep clickable controls styled with `cursor: pointer` and accessible focus states.
- **Don't** invent new brand colors, gradients, or font families outside this file.
- **Don't** paste inline mock arrays inside JSX components; keep typed mocks in `lib/mock/`.

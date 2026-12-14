---
name: "Persian & RTL UI"
description: "Design and debug right-to-left interfaces, with a focus on Persian: document-level RTL, logical CSS properties, bidi and mixed text, Persian digits and currency formatting, typography, icon mirroring, forms, carousels, and RTL testing. Use when building or fixing any fa-IR/RTL site or component."
license: MIT
compatibility: OpenCode, Claude Code, Codex, Cursor
metadata:
  version: "1.0.0"
  skill: "persian-rtl-ui"
  part: "03/13 — Website Builder Skills"
  tags: "rtl, persian, farsi, css-logical-properties, bidi, typography, i18n, ui"
---

# Persian & RTL UI

RTL is a structural layout, not a CSS patch. This skill covers the full job: document direction, logical CSS, Persian typography and digits, mixed-direction text, mirrored icons, and the bugs that only appear in RTL.

## When to use this skill

- Building a Persian (`fa-IR`) or Arabic RTL site, store, dashboard, or component.
- Fixing alignment, spacing, overflow, number, or icon problems in RTL.
- Reviewing a theme before an RTL marketplace submission.
- Adding a second language to an existing LTR site.

## Core rules

1. **Set direction at the document level:** `<html lang="fa-IR" dir="rtl">`. Do not sprinkle `direction: rtl` on random wrappers.
2. **Use logical properties** (`margin-inline`, `padding-inline`, `inset-inline`, `text-align: start`, `border-inline-start`). Physical `left/right/margin-left/...` are the main source of RTL bugs.
3. **Do not mirror everything.** Mirror directional icons (arrows, chevrons, send/back) and layout. Never mirror logos, checkmarks, clocks, media controls, or brand marks.
4. **Isolate LTR values.** Emails, phone numbers, URLs, SKUs, coupon codes, and code use `dir="ltr"` + `unicode-bidi: isolate` so punctuation stays correct.
5. **Persian digits belong to presentation.** Convert at render time; keep stored numbers machine-readable (Latin digits). Test prices, dates, order numbers, quantities, and pagination.
6. **Persian typography needs air.** Line height ~1.8–2.0 for body, no negative letter-spacing, 16px+ inputs.
7. **Test in RTL with real content** — long titles, mixed Persian/English, and large prices.

## Workflow

### 1. Set up the document and font

Set `lang`, `dir`, `charset`, and `color-scheme`. Self-host a Persian font (e.g. Vazirmatn) with `font-display: swap` and preload only the main weight. Define `--font-sans` with Persian + Latin fallbacks.

### 2. Audit CSS for physical properties

Run `scripts/scan_rtl_css.py` on your stylesheets to list physical direction properties and their logical replacements. Fix layout first; then check visual edge cases.

### 3. Fix components

- **Header/nav:** logo and actions swap sides automatically in flex/grid; verify icon + label order.
- **Mega menu/drawer:** `inset-inline-start`, transforms that use logical direction, focus return.
- **Forms:** labels/errors align start; inputs have `text-align: start`; LTR values isolated; number inputs use `inputmode`.
- **Selects:** restyle the native arrow for RTL or use appearance + background positioned with `inset-inline-end`.
- **Tables:** align start; numeric columns readable; avoid fixed left/right widths where possible.
- **Carousels/sliders:** arrows reversed; translate math accounts for direction; test first/last slide.
- **Breadcrumbs:** separator direction and order; use `<ol>` and CSS.
- **Badges/prices:** currency label and number order; use `Intl.NumberFormat("fa-IR")`.

### 4. Handle bidi text

Use `<bdi>` or `unicode-bidi: isolate` for dynamic user content, product names with Latin tokens, and values inserted into RTL sentences. When a phone number must stay LTR, wrap it: `<span dir="ltr" class="ltr-value">0912…</span>`.

### 5. Test

- Browser at 390, 768, 1440 in both themes.
- `dir="rtl"` and `dir="ltr"` variants if the theme is bilingual.
- Long Persian titles, mixed English/Persian, and 9-digit prices.
- Keyboard navigation and focus order.
- No horizontal overflow (`scrollWidth <= innerWidth`).
- Screenshot comparison for icon mirroring and spacing.

## References and scripts

| File | Use |
|---|---|
| `references/rtl-and-persian.md` | Full property table, code snippets, typography, digits/currency, bidi, component fixes, test matrix |
| `scripts/scan_rtl_css.py` | Static scan of CSS files for physical direction properties with logical suggestions |

## Output contract

Report: document setup, physical properties replaced, components fixed, bidi cases handled, digits/currency formatting, and the viewport/theme matrix tested. Do not claim RTL support from `direction: rtl` alone.

---
name: helium-dashboard-ui
description: Design system rules for the Helium-style dashboard in dashboard/index.html. Use when adding or changing any UI in this repo, such as a card, dropdown, toast, dialog, list row, empty state, color, or theme value.
license: MIT
metadata:
  author: zaqiikhwan
  version: "1.0"
---

# Helium dashboard UI

The dashboard is one file, `dashboard/index.html`: CSS in `<style>`, markup, then one IIFE in
`<script>`. No framework and no build step. Keep it that way. Write new UI in the same file and
the same idiom.

## Before you change anything

1. Read the token block at the top of `<style>` (`:root` and `:root[data-theme="dark"]`).
2. Find the closest existing component below and copy its pattern.
3. After the change, run the checks in **Verify** below.

## Tokens

Two tiers. Components use **semantic tokens only**. Primitives (`--neutral-*`, `--accent-*`,
`--amber-*`, `--green-*`, `--red-*`) feed the light theme and are never used in a component rule.

| Role | Token |
| --- | --- |
| Page behind cards | `--color-bg-app` |
| Card, menu, dialog | `--color-bg-surface` |
| Inset / quiet fill | `--color-bg-subtle` |
| Hover fill | `--color-bg-hover` |
| Selected nav item | `--color-bg-selected` |
| Divider, input edge | `--color-border` |
| Body text | `--color-text-primary` |
| Meta, labels, counts | `--color-text-secondary` |
| Decorative only (never text you must read) | `--color-text-tertiary` |
| The one primary action, top chart bar | `--color-accent-solid` (+ `-hover`) |
| Secondary bars, cover stripes | `--color-accent-muted` |
| Stat cards, recap card, sprint card | `--color-accent-faint` |
| Accent text, links | `--color-accent-text` |
| Text on accent-solid | `--color-on-accent` |
| Toast, skip link | `--color-bg-inverse` / `--color-text-inverse` |
| Focus ring | `--color-focus` |
| Status pills | `--color-{warning,success,danger}-{bg,text}`, `--color-success-solid` |

Adding a role: add the semantic token to **both** theme blocks, then measure it (see Verify).
Never borrow a token for a role it does not name, such as a border token as text color.

Dark theme is its own set of values, not the light ramp reversed. Accent chroma is lower.
The theme lives on `<html data-theme>`; that is the only switching mechanism. Do not add
`@media (prefers-color-scheme)` color blocks.

### Type scale

| Role | Token | Line-height | Weight |
| --- | --- | --- | --- |
| Big numbers (`.stat-value`, `.big`) | `--text-display` 40px | 1.1 | 500, `-0.02em`, `tabular-nums` |
| Page title `h1` | `--text-title` 22px | 1.25 | 600, `-0.01em` |
| Card heading `h2` | `--text-heading` 16px | 1.3 | 600 |
| UI text | `--text-body` 14px | 1.5 | 400–500 |
| Meta | `--text-caption` 13px | 1.5 | 400 |
| Floor | `--text-micro` 12px | 1.5 | 400–500 |

Nothing below 12px except decorative avatar initials (`aria-hidden`). Every changing number
gets `font-variant-numeric: tabular-nums` (`.num` class). Inputs are 16px at ≤560px.

### Space, radius, elevation

- Spacing: `--space-1…8` (4, 8, 12, 16, 20, 24, 32). Gap between groups ≥ 2× gap inside.
  Sections use 12px inside, 24px between.
- Radius: `--radius-sm` 6 (controls), `--radius-md` 10 (cards, menus), `--radius-lg` 14
  (dialog), `--radius-shell` 24. Nested surfaces: outer = inner + padding.
- Elevation is shadow, never a border: `--shadow-card`, `--shadow-popover`, `--shadow-shell`.
  Every shadowed surface also has `border: 1px solid transparent` so forced-colors mode
  draws an edge.

## Components

| Need | Use | Notes |
| --- | --- | --- |
| Pick one of N | `dropdown(root, options, selected, onChange, { label })` | Listbox with `aria-activedescendant`, arrows/Home/End/Enter/Escape. Always pass `label`. |
| Row actions | `dropdown(..., { btnClass: "icon-btn", iconOnly: true, label: "More actions for X" })` | Action menu: no checkmark. |
| Feedback | `toast(msg)` | Auto-hides after 3s. |
| Reversible action | `toast(msg, { action: "Undo", onAction })` | Stays until dismissed. Prefer this to a confirm dialog. |
| Details | `openSheet(title, html, bind)` / `openItem(id)` / `openPerson(key)` | Native `<dialog>` with `showModal()`. Focus returns to the trigger. |
| Empty list | `.empty` with `<strong>` title, `<p>` explanation, one `.link-btn` | Filtered empty states offer "Clear filter". |
| Status | `.pill.pill-{neutral,accent,success,danger,warning}` | Always with a text label, never color alone. |
| Strings with counts | `t("key", n)` with an entry in `MSG` | Uses `Intl.PluralRules`. Never `"item" + "s"`. |
| Icons | `icon("i-name", size?)` and a `<symbol>` in the sprite | `currentColor`, stroke 1.5, 16px. |
| Something not built | `data-demo="Name"` | Shows "Name isn’t part of this demo". Never fake a success message. |

## Rules that are easy to break

- **One filled accent button per view.** Other buttons are `.btn` (surface + border).
- **Hover only inside `@media (hover: hover)`.**
- **Motion:** never `transition: all`. Movement (`translate`, `scale`, `clip-path`) only inside
  `@media (prefers-reduced-motion: no-preference)`; opacity may stay outside. Press scale is
  `0.96` over 150ms. Menus open instantly.
- **Truncation needs a way back:** `title` with the full text, or line-clamp instead of ellipsis.
- **`[hidden]` always wins** (global rule). Do not toggle visibility with a class.
- **Focus:** never remove an outline without a replacement. The global `:focus-visible` ring
  covers almost everything; composite widgets add their own (see `.search:focus-within`).
- **Tabs change views client-side:** `setTab` moves focus to the new heading and sets
  `document.title`. Keep that when adding a view.
- **Data graphics in forced colors:** add the element to the `@media (forced-colors: active)`
  block, or the chart disappears.
- **Copy:** verb-first buttons, sentence case, curly quotes and `…` in rendered strings, errors
  that say how to fix, no "Oops", no "successfully".

## Example: adding a "Blocked" status

```js
// 1. data
const STATUS_PILL = { ..., "Blocked": "pill-danger" };
const STATUS_OPTS = [..., "Blocked"];
// 2. nothing else: dropdown, list, dialog and empty state already read these
```

```html
<!-- in a row: text plus color, never color alone -->
<span class="pill pill-danger">Blocked</span>
```

## Verify

Run from the repo root (see `tools/README.md` for how the runners are executed):

1. `python3 tools/make_runner.py <out.js>` then run it: contrast for every rendered text pair
   at 1280/640/320px and dark, accessible names, target sizes, focus ring on 40 tab stops.
   Every pair must meet 4.5:1 (3:1 for ≥24px or ≥18.67px bold).
2. `python3 tools/make_interactions.py <out.js>`: 23 interaction checks must all `PASS`.
3. `python3 tools/make_scenarios.py <out.js>`: long, German, huge and empty data at 390 and
   1280px. No horizontal scroll, no overlapping text.

Update this file when you add a token, a component or a rule.

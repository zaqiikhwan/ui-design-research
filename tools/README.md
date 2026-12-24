# tools/

Scripts used to audit and test `dashboard/index.html`. They generate Playwright snippets
(an `async (page) => {…}` function) that were run through the Playwright MCP server's
"run code" tool in Chromium headless. You can also paste them into any Playwright script:
`await (eval(fs.readFileSync('out.js','utf8')))(page)`.

| File | What it does |
| --- | --- |
| `audit.js` | In-page audit. For every element with its own text: rendered foreground vs. the composited background under the text (via `elementsFromPoint`), WCAG 2 ratio and threshold. Also accessible names, targets under 24px, `outline: none` rules, ungated `:hover`, `transition: all`, reduced-motion presence, landmarks, skip link, truncation without `title`. |
| `make_runner.py <out> [html]` | Runs `audit.js` at 1280, 640 (≈200% zoom), 320px and dark, plus a 40-stop keyboard walk. |
| `make_interactions.py <out>` | 23 interaction checks: skip link, dropdown keyboard + `aria-activedescendant`, filters, mute + Undo, dialog focus restore, deep link, empty states, search combobox, CSV export, theme persistence, reduced motion, forced colors. |
| `make_scenarios.py <out>` | Screenshots `?__data=long|de|huge|empty` at 390 and 1280px and reports text that overflows its box. Same scenarios as `dashboard/harness.html`. |
| `summarize.py <tool-output> <json>` | Extracts the JSON result from a saved tool output. |
| `audit-before.json` / `audit-after.json` | Raw audit results for `index.before.html` and the current dashboard. |
| `interactions-result.json` | Raw interaction test results. |
| `index.before.html` | The dashboard as it was before the audit (commit `1f704a0`), kept so the "before" numbers can be reproduced. |

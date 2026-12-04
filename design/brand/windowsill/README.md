# PeakRoutine brand kit: Windowsill (approved 4 Dec 2026)

Company brand only. Cadence and Peak Nutrition keep their own app identity.

| Folder / file | What |
|---|---|
| `tokens.css`, `tokens.json` | Colour, type scale, spacing, radius, shadow, logo rules (`--pr-*`) |
| `contrast.md`, `contrast.json` | WCAG AA ratio for every pair, plus which tokens equal Cadence's |
| `logo/svg/` | `mark-*`, `mark-small-*`, `wordmark-*`, `lockup-*` in light, dark, mono-leaf, mono-white, mono-black |
| `logo/png/` | Mark at 16, 32, 180, 512, 1024 px; wordmark and lockup at 180, 512, 1024 px wide |
| `icons/` | `favicon.ico` (16/32/48), `favicon.svg`, `apple-touch-icon.png` (180), app icons 192/512/1024, maskable 512 |
| `social/og-1200x630.png` | Link-preview image |
| `m365/` | Sizes for Microsoft Entra sign-in branding (not applied) |
| `legibility/` | 16 px test picture, metrics, verdict (`verdict.md`) |
| `usage/` | `usage-sheet.png` + `.md`, `email-signature.html` |
| `HANDOFF.md` | What each place needs, with open questions |
| `src/` | Build scripts (Python, Chrome, fontTools, uharfbuzz) and `usage-sheet.html` |

Wordmark note: the name is outlined from Fraunces 600 (opsz 9, SOFT 0) so it never depends on an installed font. Do not set it as live text.

Rebuild: `python -m venv --system-site-packages .venv && .venv/bin/pip install uharfbuzz`, then run `build_logos.py`, `build_m365.py`, `build_sheet.py`, `write_docs.py` from `src/` (they write into `kit/`; fonts Fraunces, Source Sans 3 and Geist Mono must be installed).

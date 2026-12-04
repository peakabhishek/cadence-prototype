# Windowsill contrast check (WCAG 2.1 AA)

Text needs 4.5:1. Graphics (the mark, icons) need 3:1. Computed from the hex values with the WCAG relative-luminance formula (`src/tokens.py`).

| Pair | Foreground | Background | Ratio | Needs | Result |
|---|---|---|---|---|---|
| Body text on page | `#2A2118` (text) | `#F7F0E6` (bg) | 13.96:1 | 4.5:1 | Pass |
| Body text on surface | `#2A2118` (text) | `#FFFBF6` (surface) | 15.33:1 | 4.5:1 | Pass |
| Body text on leaf-wash | `#2A2118` (text) | `#E6EEE3` (leaf-wash) | 13.32:1 | 4.5:1 | Pass |
| Body text on track | `#2A2118` (text) | `#EFE4D5` (track) | 12.59:1 | 4.5:1 | Pass |
| Muted text on page | `#5C5146` (text-muted) | `#F7F0E6` (bg) | 6.82:1 | 4.5:1 | Pass |
| Muted text on surface | `#5C5146` (text-muted) | `#FFFBF6` (surface) | 7.49:1 | 4.5:1 | Pass |
| Muted text on leaf-wash | `#5C5146` (text-muted) | `#E6EEE3` (leaf-wash) | 6.51:1 | 4.5:1 | Pass |
| Muted text on track | `#5C5146` (text-muted) | `#EFE4D5` (track) | 6.15:1 | 4.5:1 | Pass |
| Leaf (links, primary text) on page | `#1B5E3B` (leaf) | `#F7F0E6` (bg) | 6.85:1 | 4.5:1 | Pass |
| Leaf on surface | `#1B5E3B` (leaf) | `#FFFBF6` (surface) | 7.52:1 | 4.5:1 | Pass |
| Leaf on leaf-wash | `#1B5E3B` (leaf) | `#E6EEE3` (leaf-wash) | 6.53:1 | 4.5:1 | Pass |
| Leaf-deep (wordmark, headlines) on page | `#0F3D27` (leaf-deep) | `#F7F0E6` (bg) | 10.81:1 | 4.5:1 | Pass |
| Leaf-deep on surface | `#0F3D27` (leaf-deep) | `#FFFBF6` (surface) | 11.87:1 | 4.5:1 | Pass |
| Leaf-deep on leaf-wash | `#0F3D27` (leaf-deep) | `#E6EEE3` (leaf-wash) | 10.31:1 | 4.5:1 | Pass |
| Leaf-deep on sun (wordmark on sun) | `#0F3D27` (leaf-deep) | `#F6D9A8` (sun) | 8.97:1 | 4.5:1 | Pass |
| On-leaf on leaf (button text) | `#F7F0E6` (on-leaf) | `#1B5E3B` (leaf) | 6.85:1 | 4.5:1 | Pass |
| On-leaf on leaf-deep (reversed wordmark) | `#F7F0E6` (on-leaf) | `#0F3D27` (leaf-deep) | 10.81:1 | 4.5:1 | Pass |
| Warning ink on warning bg | `#74492B` (warning-ink) | `#F3E6D6` (warning-bg) | 6.26:1 | 4.5:1 | Pass |
| Warning ink on page | `#74492B` (warning-ink) | `#F7F0E6` (bg) | 6.8:1 | 4.5:1 | Pass |
| Warning ink on surface | `#74492B` (warning-ink) | `#FFFBF6` (surface) | 7.46:1 | 4.5:1 | Pass |
| Sun on leaf-deep (mark sun) | `#F6D9A8` (sun) | `#0F3D27` (leaf-deep) | 8.97:1 | 3.0:1 | Pass |
| Sun on leaf (mark sun) | `#F6D9A8` (sun) | `#1B5E3B` (leaf) | 5.68:1 | 3.0:1 | Pass |
| Terracotta on page (mark sun) | `#C45C2A` (terracotta) | `#F7F0E6` (bg) | 3.78:1 | 3.0:1 | Pass |
| Terracotta on surface (mark sun) | `#C45C2A` (terracotta) | `#FFFBF6` (surface) | 4.15:1 | 3.0:1 | Pass |
| Terracotta on sun (mark sun) | `#C45C2A` (terracotta) | `#F6D9A8` (sun) | 3.14:1 | 3.0:1 | Pass |
| On-leaf on leaf (mark) | `#F7F0E6` (on-leaf) | `#1B5E3B` (leaf) | 6.85:1 | 3.0:1 | Pass |
| Leaf-deep on page (mark) | `#0F3D27` (leaf-deep) | `#F7F0E6` (bg) | 10.81:1 | 3.0:1 | Pass |
| Leaf-deep on sun (mark) | `#0F3D27` (leaf-deep) | `#F6D9A8` (sun) | 8.97:1 | 3.0:1 | Pass |
| Terracotta as TEXT on page | `#C45C2A` (terracotta) | `#F7F0E6` (bg) | 3.78:1 | 4.5:1 | **Fails as text, so never used for text** |
| Sun as TEXT on page | `#F6D9A8` (sun) | `#F7F0E6` (bg) | 1.2:1 | 4.5:1 | **Fails as text, so never used for text** |

**28 of 28 approved pairs pass AA.** The 2 rows marked as text-use fail on purpose: they document why sun and terracotta are decorative only.

## Tokens that match Cadence

All 15 colour tokens, both font families, spacing, radius and the card shadow are copies of Cadence `web/tokens.css` values:

| Brand token | Value | Cadence token |
|---|---|---|
| `--pr-leaf` | `#1B5E3B` | `--leaf` |
| `--pr-leaf-deep` | `#0F3D27` | `--leaf-deep` |
| `--pr-leaf-wash` | `#E6EEE3` | `--leaf-wash` |
| `--pr-on-leaf` | `#F7F0E6` | `--on-leaf` |
| `--pr-sun` | `#F6D9A8` | `--sun` |
| `--pr-terracotta` | `#C45C2A` | `--terracotta` |
| `--pr-bg` | `#F7F0E6` | `--bg` |
| `--pr-surface` | `#FFFBF6` | `--surface` |
| `--pr-text` | `#2A2118` | `--text` |
| `--pr-text-muted` | `#5C5146` | `--text-muted` |
| `--pr-line` | `#E6D7C4` | `--line` |
| `--pr-track` | `#EFE4D5` | `--track` |
| `--pr-success` | `#1B5E3B` | `--success` |
| `--pr-warning-ink` | `#74492B` | `--wither-ink` |
| `--pr-warning-bg` | `#F3E6D6` | `--wither-bg` |

Brand-only tokens (not in Cadence): `--pr-font-mono`, `--pr-fs-display`, `--pr-fs-h3`, `--pr-fs-body-lg`, `--pr-fs-label`, `--pr-label-tracking`, `--pr-r-panel` (18px), and the logo rules. Type sizes that equal Cadence: h1 44 (`--fs-title-laptop`), h2 32 (`--fs-title`), body 17 (`--fs-body`), caption 13 (`--fs-caption`).

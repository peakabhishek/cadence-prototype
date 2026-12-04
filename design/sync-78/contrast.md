# Contrast: Cadence sync states (#78)

Computed with the WCAG 2.x relative-luminance formula from `tokens.css` values. No new colour values; `sync-tokens.css` only aliases existing tokens.

| Pair | Foreground | Background | Ratio | Needs | Result |
|---|---|---|---|---|---|
| Indicator label “Syncing…”, “Offline” | `--text-muted` #5C5146 | `--bg` #F7F0E6 | 6.82:1 | 4.5:1 (text) | pass |
| Same, on card surface | `--text-muted` #5C5146 | `--surface` #FFFBF6 | 7.49:1 | 4.5:1 (text) | pass |
| Held-edits line on phone (footnote) | `--text-muted` #5C5146 | `--bg` #F7F0E6 | 6.82:1 | 4.5:1 (text) | pass |
| Held-edits note on Mac | `--leaf-deep` #0F3D27 | `--leaf-wash` #E6EEE3 | 10.31:1 | 4.5:1 (text) | pass |
| 24 h line, Mac and phone | `--wither-ink` #74492B | `--wither-bg` #F3E6D6 | 6.26:1 | 4.5:1 (text) | pass |
| “Try now” link on the 24 h line | `--leaf-deep` #0F3D27 | `--wither-bg` #F3E6D6 | 9.96:1 | 4.5:1 (text) | pass |
| Merge toast text | `--text` #2A2118 | `--surface` #FFFBF6 | 15.33:1 | 4.5:1 (text) | pass |
| Hover tip text | `--surface` #FFFBF6 | `--text` #2A2118 | 15.33:1 | 4.5:1 (text) | pass |
| Primary button text | `--on-leaf` #F7F0E6 | `--leaf` #1B5E3B | 6.85:1 | 4.5:1 (text) | pass |
| Synced dot / syncing arc on page | `--leaf` #1B5E3B | `--bg` #F7F0E6 | 6.85:1 | 3:1 (non-text) | pass |
| Synced dot on card surface | `--leaf` #1B5E3B | `--surface` #FFFBF6 | 7.52:1 | 3:1 (non-text) | pass |
| Slashed-cloud icon on page | `--text-muted` #5C5146 | `--bg` #F7F0E6 | 6.82:1 | 3:1 (non-text) | pass |
| Slashed-cloud icon on leaf-wash | `--text-muted` #5C5146 | `--leaf-wash` #E6EEE3 | 6.51:1 | 3:1 (non-text) | pass |
| Slashed-cloud icon on card row | `--text-muted` #5C5146 | `--surface` #FFFBF6 | 7.49:1 | 3:1 (non-text) | pass |
| Stale icon on 24 h line | `--wither-ink` #74492B | `--wither-bg` #F3E6D6 | 6.26:1 | 3:1 (non-text) | pass |
| Revoke button text | `--wither-bg` #F3E6D6 | `--wither-ink` #74492B | 6.26:1 | 4.5:1 (text) | pass |
| “Revoke” link on a card | `--wither-ink` #74492B | `--surface` #FFFBF6 | 7.46:1 | 4.5:1 (text) | pass |
| Undo and Restore button text | `--leaf-deep` #0F3D27 | `--surface` #FFFBF6 | 11.87:1 | 4.5:1 (text) | pass |
| Version chip text | `--text` #2A2118 | `--track` #EFE4D5 | 12.59:1 | 4.5:1 (text) | pass |
| “Now / Restored” chip | `--leaf-deep` #0F3D27 | `--leaf-wash` #E6EEE3 | 10.31:1 | 4.5:1 (text) | pass |
| Back link “Today” | `--leaf` #1B5E3B | `--surface` #FFFBF6 | 7.52:1 | 4.5:1 (text) | pass |
| Cutover progress bar on its banner | `--leaf` #1B5E3B | `--surface` #FFFBF6 | 7.52:1 | 3:1 (non-text) | pass |
| Row text on flash tint | `--text` #2A2118 | `--leaf-wash` #E6EEE3 | 13.32:1 | 4.5:1 (text) | pass |

Sun (`--sun`) and terracotta are never used for text or status. Colour is never the only signal: the dot, turning arc and slashed cloud differ in shape and each state has a text alternative.

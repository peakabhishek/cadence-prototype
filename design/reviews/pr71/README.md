# Design review screenshots — cadence PR #71

Compared `peakabhishek/cadence` main `f39b6a4` (before) with PR head `9525f52` (after).

The PR removes the never-approved #61 review sheet and keeps held changes held. Screenshots were taken from the real web app in headless Chromium at 2×, with synthetic data only, clocks pinned to IST.

| Folder | What |
| --- | --- |
| `before/` | main `f39b6a4` |
| `after/` | PR #71 `9525f52` |
| `sides/` | labeled before / after pairs |

`mac-*` is the Mac Today page (`index.html`) at 1280×800 or 390×844. `phone-*` is the iPhone UI (`phone.html`) at 390×844. Names:

- `today-held` — Today with three held phone changes (the Review entry used to sit in the Mac note)
- `header-status` — header plus the held / sync status area
- `review-source` — the screen the review sheet opened from (before: sheet open; after: same Today, no sheet)
- `empty` — first-run / empty Today, nothing held
- `held-reload` — held changes still present after a reload
- `phone-held-offline` / `phone-held-syncing` — a change made offline, then syncing after a reload once the phone is back online

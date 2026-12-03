# Design review of cadence PR #61 at 404f6ea

Re-review of the test-only head `404f6ea` (one commit on `ac4e8d6`: the two-days write-count test in `tests/test_browser_smoke.py` now counts only `POST /api/held/resolve` and ignores `POST /api/held/ack`). The app was run locally from `404f6ea085cf94fa64707e258ea869781dc1e7af` on synthetic data only (real server in-process, system Chrome via Playwright, 1440×900 at 2×, IST). Nothing was pushed to cadence.

**Anything visible changed vs `ac4e8d6`: No.** `web/`, `server/` and the fixtures have identical git tree hashes at both SHAs, and all 25 recaptured screens are pixel-identical to a fresh ac4e8d6 run. See `notes/findings.md`.

- `after/` the 25 recaptured screens (same names as `../ac4e8d6/after/`).
- `notes/` findings, the one-file patch, the per-frame pixel diff, the capture script and measured values.

This review is for `404f6ea` only.

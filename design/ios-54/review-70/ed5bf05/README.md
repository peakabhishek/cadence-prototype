# Design review of cadence PR #70 at ed5bf05

On-screen Design review of the `#view` focus ring (issue #68), stacked on #67. The app was run locally from `ed5bf05ed92ef9c9a5ec255648bd47c97f7d4719` and from the #67 head `788774c8116553ef31ae9aa73b12b655cd5bdac3` on synthetic data only (real server in-process, system Chrome via Playwright, 1440×900 at 2×, IST). Nothing was pushed to cadence.

Verdict: **Design: pass** on `ed5bf05`, with nits and no blockers. Steve has not reviewed this SHA.

- `before/` #67 head, `after/` ed5bf05, same 13 frames.
- `side-by-side/` before and after for the keyboard Undo, mouse Undo and IST-midnight frames, plus nit 1 (ring washed out over the right panel) and the probe-only alternative.
- `notes/findings.md` the checks, nits and numbers; the capture script, raw results, per-frame pixel diff, edge contrast table and the web/CHANGELOG patch are next to it.

This review is for `ed5bf05` only.

# PR #61 at 404f6ea: Design re-review (test-only head)

Head: `404f6ea085cf94fa64707e258ea869781dc1e7af` (branch `ios/58-review-sheet`). Previous Design pass: review 6085281745 at `ac4e8d6bd496f1d8e93b1cefa89a40653de15727`.

## Did anything visible change vs ac4e8d6? **No.**

1. `git diff --name-status ac4e8d6 404f6ea` lists one file: `M tests/test_browser_smoke.py` (one commit, +25 −2). The patch is in `diff-ac4e8d6-404f6ea.patch`. It adds `post_path`, `split_posts`, `wait_resolves` and changes the two-days write-count test to count only `POST /api/held/resolve`, allowing `POST /api/held/ack` once or not at all.
2. Git tree hashes are equal for `web/` (`3059ed5acb18…`), `server/` (`4788ca955c68…`) and `tests/review_fixtures.py` (`11961c1fb3ec…`) at both SHAs. So no HTML, CSS, JS, copy or token byte changed.
3. Recaptured all 25 review-sheet screens (frames 01–16 plus 03b, 07b, 13b, 15b, bulk-error, focus-after-keep, helper-hidden) at 1440×900 @2×, IST, synthetic data, with the same capture script as ac4e8d6 (`TREE` env var is the only edit).
   - Against a **fresh re-run of ac4e8d6 on this box**: 0 differing pixels in all 25 (`pixel-diff-vs-ac4e8d6.json`).
   - Against the screens I pushed at `design/ios-54/review-61/ac4e8d6/after/`: 24 of 25 are 0 px. `07-loading.png` differs by 388 px, all inside the 28×34 px (device px) sync spinner glyph (a rotation-phase capture timing difference). That frame is identical to the fresh ac4e8d6 re-run, so the spinner phase is a capture artefact and not a change in the build.
4. Measured values (`build-404f6ea-metrics.json`, computed tokens, sheet geometry, focus-ring metrics) are identical to `build-ac4e8d6-metrics.json`.

So Abhishek's pending visual OK on `ac4e8d6` applies unchanged to `404f6ea`.

## Blockers
None.

## Nits
None new. The two nits from the 10a5f90 recheck are tracked in cadence#62.

# PR #61 at bd38491: Design re-review (rebase onto main)

Head: `bd38491bb6f74108a1001d9de686874d3415ab90` (branch `ios/58-review-sheet`, forced update from `404f6ea`). Previous Design pass: review 6167583066 at `404f6ea`.

## Did anything visible change vs ac4e8d6 / 404f6ea? **No.**

1. `git diff --name-status 404f6ea bd38491` is nine files, none of them UI: `CHANGELOG.md`, `README.md`, `ci/Dockerfile.local-ci`, `docs/runbook.md`, `scripts/actions_minutes.py` (added), `scripts/local_ci.sh`, `scripts/merge_pr.sh`, `tests/test_actions_minutes.py` (added), `tests/test_ci_gate.py`. Those are #51 and #53 from main (the local-GO override removal and the local-CI / Actions-minutes check). The patch is in `diff-404f6ea-bd38491.patch`.
2. Git tree hashes of `web/` (`3059ed5…`), `server/` (`4788ca9…`) and `tests/review_fixtures.py` (`11961c1…`) are identical at `404f6ea` and `bd38491`. So no HTML, CSS, JS, copy or token byte changed.
3. Web or CSS differences the rebase picked up from main: **none.** #55 and #60 were already in `404f6ea` (this branch was stacked on #60, which had already merged #55). After #60 (`906572c`) through current `main` (`57cfcda`), no commit touches `web/`, CSS, HTML or UI JS. The `web/` delta of this PR versus `main` is the same file list at `404f6ea` and at `bd38491`.
4. Recaptured all 25 review-sheet screens (frames 01–16 plus 03b, 07b, 13b, 15b, bulk-error, focus-after-keep, helper-hidden) at 1440×900 @2×, IST, synthetic data, with the same capture script as `404f6ea`.
   - Against the screens I pushed at `design/ios-54/review-61/404f6ea/after/` and against the local `404f6ea` build: 24 of 25 are 0 px. `07-loading.png` differs by 388 px, all inside the 28×34 px (device px) sync spinner glyph (x 794–821, y 563–596), the same rotation-phase capture artefact as the `404f6ea` review.
   - Against the screens I pushed at `ac4e8d6`: **0 differing pixels in all 25**, including `07-loading` (this run landed on the same spinner phase as the original `ac4e8d6` screens).
   - Against the fresh `ac4e8d6` re-run I made for the `404f6ea` review: 24 of 25 are 0 px; `07-loading` is the same 388 px spinner-phase difference.
5. Measured values (`build-bd38491-metrics.json`) are identical to `build-404f6ea-metrics.json`.

So Abhishek's pending visual OK on `ac4e8d6` (and the pass at `404f6ea`) applies unchanged to `bd38491`.

## Blockers
None.

## Nits
None new. The two nits from the 10a5f90 recheck are tracked in cadence#62.

# PR #56 at 0641590: Design recheck after merging main (43a01b0, #61)

Head checked just now: `0641590ded4cc9b79565f9d489476e34e27b92fa` (branch `ios/54-ui`, merge of `c95b300` and main `43a01b0`). Previous Design pass on this PR: review 6167845582 at `c95b300`. #61's screens were confirmed at `bd38491`.

## Did anything visible change? **No.**

Phone screens vs `c95b300`: no. Review-sheet screens vs `bd38491`: no.

1. Linus's account of the merge is correct, checked against the trees, not taken on trust. The only files that differ from both parents (`c95b300` and `43a01b0`) are the three test-wiring files he named (`package.json`, `tests/test_phone_js.py`, `tests/test_browser_smoke.py`) plus the two `web/` files he said merged automatically (`web/cadence-config.js`, `web/cadence-store.js`). A reconstructed `git merge-file` 3-way merge of those two `web/` files is byte-identical to the head: #56's empty-store / graph config plus main's "product owner" comment wording. No extra conflict-resolution edits in UI files.
2. Every other `web/` file at the head equals exactly one parent. Phone UI files (`phone.html`, `phone-app.js`, `phone-view.js`, `phone-ui.css`, `phone-sync.js`, `phone-haptics.js`, `phone-boot.js`) are byte-identical to `c95b300`. #61 files (`review-sheet.js`, `review-sheet.css`, `index.html`, `app.js`, `week.js`, `sync-copy.js`, `phone-merge.js`) are byte-identical to main `43a01b0`. `web/ios-tokens.css` took main's copy; the only difference from `c95b300` is a comment (`Abhishek` → `Sample User`). Token values are unchanged. `web/tokens.css` is identical on all three SHAs.
3. `PhoneUiE2ETest` itself is unchanged (the capture method is the same). The merge in `tests/test_browser_smoke.py` keeps both browser test classes, as the commit message says.
4. Recaptured the same 31 phone screens at 390×844 @2×, IST, synthetic data, `CADENCE_PHONE_SHOT_DIR`. `PhoneUiE2ETest` was 40 tests, all OK, in 48.030 s. All 31 are byte-identical to the `c95b300` recaptures (0 differing pixels), including empty, loading, error, day-boundary and the both-devices sheet.
5. Recaptured the same 25 review-sheet screens at 1440×900 @2×, IST, with the #61 script (`TREE=/workspace/cadence-56`, the `bd38491` capture script). All 25 are byte-identical to the `bd38491` recaptures, including `07-loading.png` (the spinner glyph did not differ this run).

So Abhishek's visual OK on look B (phone) and the pending visual OK that carried on #61 at `bd38491` still hold for this SHA.

## Blockers
None.

## Nits (carried from the c95b300 / fff9d3d phone pass, none new)
1. The large title does not collapse on scroll (spec §1). Already accepted as a follow-up on `b4f6726`.
2. `test_U1b`: a missing data file still shows the mock store's demo goals and demo strip. U1 itself has the empty-store fixture (B-05).
3. Fixture minutes stay 25 where the frames show 30, because a 25-minute session is what the Mac accepts (departure 5).

Steve has not posted a Product review on this SHA. He posted [Product: Approved at c95b300](https://github.com/peakabhishek/cadence/pull/56#issuecomment-7375205756) (3:55 PM IST) on the previous head. There is still no formal PR review from him.

This review is for `0641590` only.

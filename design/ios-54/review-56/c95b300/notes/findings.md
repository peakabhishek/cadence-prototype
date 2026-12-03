# PR #56 at c95b300: Design recheck vs fff9d3d

Head checked just now: `c95b30081c4006302fac4b4c6fa23763ae114422` (branch `ios/54-ui`). Previous Design pass: review 6166071187 at `fff9d3de316fc3be9eed56e2464b6e124e3568be`. The brief named `3792788`; the head moved to `c95b300` while this recheck was running, so this review is of the live head.

## Did anything visible change vs fff9d3d? **No.**

1. Since `fff9d3d`, the branch merged main (`57cfcda`) at `9436ee2`, Linus pushed the lost-edit fix at `3792788`, then added Steve's requested fallback test at `c95b300`. `git diff --stat fff9d3d..c95b300` is 60 files, almost all server, merge-cases, tests, CI and docs from main.
2. In `web/`, only two files changed, and both landed by `3792788` (`c95b300` does not touch `web/`):
   - `web/phone-merge.js` came in with the main merge (`fff9d3d..9436ee2`): #58 Mac merge rules. No CSS, HTML, tokens or visible copy.
   - `web/phone-sync.js` gained #58 `base_edit_seq` / `base_edit_epoch` fields in the merge, then the fix (`9436ee2..3792788`) stores `_mac` (the Mac file values the phone had read) and compares conflicts against that, so a phone's own unmerged first edit is no longer treated as a Mac edit. The "Edited on both devices" string, sheet layout and cards are unchanged; only when the prompt appears changed. Older queued entries still fall back to `_base`.
3. `c95b300` vs `3792788` is one file: `tests/js/phone_sync_test.js` (+39), the test Steve asked for — a queued edit from an older build with no `_mac` still shows the both-devices prompt and is never dropped or written without a choice.
4. `web/phone.html`, `web/phone-app.js`, `web/phone-view.js`, `web/phone-ui.css`, `web/phone-haptics.js`, `web/ios-tokens.css`, `web/tokens.css`, `web/phone.css` and everything under `ios/` and `docs/ios-54-screens/` have identical git tree hashes at `fff9d3d`, `3792788` and `c95b300`.
5. Recaptured the same 30 `PhoneUiE2ETest` screens, plus `X-focus-visible-today.png`, at 390×844 @2×, IST, synthetic data, `CADENCE_PHONE_SHOT_DIR`, system Chrome via Playwright, real server in-process, from `c95b300`. `PhoneUiE2ETest` was 40 tests, all OK, in 50.158 s. All 31 files are byte-identical to the `fff9d3d` recaptures (0 differing pixels), including empty (B-05, proto-s01), loading (B-06), error (B-08), day-boundary (B-09 / B-09a) and the both-devices prompt (B-12, B-12b). The 30 e2e recaptures are also byte-identical to a recapture run on `3792788`.
6. Focus ring on the Today tab after keyboard Tab is unchanged: `2px solid rgb(27, 94, 59)` (`--ios-tint` / `--leaf` `#1B5E3B`), offset 2 px.

So Abhishek's visual OK on look B still holds for `c95b300`.

## Blockers
None.

## Nits (carried from fff9d3d, none new)
1. The large title does not collapse on scroll (spec §1). Already accepted as a follow-up on `b4f6726`.
2. `test_U1b`: a missing data file still shows the mock store's demo goals and demo strip. U1 itself has the empty-store fixture (B-05).
3. Fixture minutes stay 25 where the frames show 30, because a 25-minute session is what the Mac accepts (departure 5).

Steve posted a Product comment on the previous head, not this SHA: [Changes requested at 3792788](https://github.com/peakabhishek/cadence/pull/56#issuecomment-7375004313) (3:46 PM IST). It asked for the fallback test that `c95b300` adds, and was not about visuals. He has not posted a Product review on `c95b300`. There is still no formal PR review from him (the only PR review on #56 is the Design pass on `fff9d3d`). His Option B UI approval on `fff9d3d` is unchanged as a description of the screens.

This review is for `c95b300` only.

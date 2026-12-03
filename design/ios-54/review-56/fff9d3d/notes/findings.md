# Findings for fff9d3d (PR #56, formal Design review)

Head checked just now: `fff9d3de316fc3be9eed56e2464b6e124e3568be`. The PR is open, out of draft, base `main` (retargeted 3 Dec 2026, 1:46–1:47 PM IST). Linked issue: [#54](https://github.com/peakabhishek/cadence/issues/54). This is the v1 UI for Option B “Windowsill, native iOS”.

Steve has not reviewed this SHA. Checked just now: 0 PR reviews, 0 review comments, and no issue comment on #56 or #54 that covers `fff9d3d`. Earlier informal Design comments were on `3c1ea2a` and `b4f6726` only.

Ran `PhoneUiE2ETest` locally from this head (40 tests, all OK, 45.9 s) at 390×844 @2×, IST, synthetic data only, real server in-process, system Chrome via Playwright. The 30 recaptured screens are pixel-identical to `docs/ios-54-screens/` in the PR. Compared on screen to Iris’s approved Option B frames at cadence-prototype `904c11c675d256942afe6d512158b8bd3fc7cc85`. `web/ios-tokens.css` is byte-identical to that commit. `--ios-tint` resolves to `var(--leaf)` `#1B5E3B`. 175 computed custom properties; no hard-coded colours in the phone UI files (the only `overflow` hits are CSS `overflow`, not colour).

Verdict: **Design: pass.**

## Blocking
None.

## What I checked (confirmed on screen)

- **Today (B-01) and Focus (B-02).** Layout, type, plant card, ticks, Add goal and Start focusing match the frames. The demo strip no longer doubles the top safe area (banner 54–78, nav starts at 78). Focus running is a close match (31:14 remaining of 50:00, ends 10:12 PM).
- **Hit mark (Q6 / tick-q6.md).** Filled `--ios-tint` check when Hit, empty ring otherwise. `--accent` is not used. The wrapper is `aria-hidden`, `data-act="tick-noop"`, not focusable (`tabindex=-1`); a tap does nothing and does not open Focus. Trailing cloud-slash (queued) and laptop (waiting) sit after the time, never on the tick.
- **B-07 offline (nit from b4f6726, now fixed).** The Hit row (“Read one paper”) and “Call the bank” both carry the cloud-slash. Banner title “You’re offline.” sits on its own line, body below. Curly apostrophe.
- **Empty, loading, error, day-boundary.** B-05 is the signed-in empty store (U1 fixture): 0 of 6, no demo strip, no Reset, “No plants yet · 0m”. Frame 05 itself remains the Graph sign-in (departure 1). B-06 loading skeleton and B-08 “We couldn’t load today.” match the frames. B-09 Grew after midnight: “It’s Friday now.” / “Today starts with a fresh list.”, and the session counts for the day it started.
- **Waiting for your Mac (B-20).** Status line is laptop + “Waiting for your Mac”; the plant card is hidden; the Hit row’s trailing slot shows the laptop.
- **Conflict (B-12).** Sheet copy matches. Neither card shows a time (Steve c). The “2 versions” chip is fully visible; the title ellipsises. Keep / Keep iPhone / Decide later are in place.
- **Six-goal limit and Parked.** At 6, the Add goal row is gone and “Six goals — plenty for one day.” is shown; the nav “+” still opens the refusal sheet (“Today already has 6 goals. Remove one to add this.”). B-15 is scrolled so PARKED, disabled Move in, and “Remove one of today’s goals first.” are in view.
- **Focus ring.** `:focus-visible { outline: 2px solid var(--ios-tint); outline-offset: 2px; }` with `--ios-tint: var(--leaf)` (`#1B5E3B` / `rgb(27, 94, 59)`). Confirmed on the Today tab after keyboard Tab. The tick has no focus style. `#view` fallback is a Mac review-sheet rule and does not apply to `phone.html`.
- **Copy and tokens.** Visible strings use curly apostrophes. No token drift versus `904c11c`. Recaptures match the PR’s `docs/ios-54-screens/` with 0 pixel difference.

## Nits (carried, none new)

1. **Large title does not collapse** on scroll (spec §1). The header stays a fixed “Today” and the list meets it with a hard edge. Already accepted as a follow-up on `b4f6726`.
2. **`test_U1b`:** a missing data file still shows the mock store’s 2 demo goals and the demo strip, not the empty first run. U1 itself now has a synthetic empty-store fixture (B-05). Fine to leave for the Graph build.
3. **Fixture minutes** stay 25 / 25 and 25 / 45 where the frames show 30 / 30 and 30 / 45, because a 25-minute session is what the Mac accepts (departure 5). Same for the Grew times on B-09 (25-minute session, ended 12:15 AM).

## Known departures (already agreed, not nits)

No iOS status bar or keyboard in the Chromium shots (departure 10). Frame 05 is Graph sign-in (departure 1); B-05 is the signed-in empty store. Add sheet uses chips, not a time-box chevron (departure 9). Conflict cards omit Mac edit times (Steve c). Haptics and the real-iPhone check (status bar, Dynamic Island, keyboard, swipe, Dynamic Type, VoiceOver on a device) are still not done here.

This review is for `fff9d3d` only.

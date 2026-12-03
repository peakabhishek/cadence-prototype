# PR #70 at ed5bf05: Design review (#68, `#view` focus ring)

Head `ed5bf05ed92ef9c9a5ec255648bd47c97f7d4719` (branch `ios/68-view-ring`), stacked on #67 (`ios/58-probe-g-top-edge`, `788774c8116553ef31ae9aa73b12b655cd5bdac3`). `before/` is #67 head, `after/` is ed5bf05. Same harness for both: real server in-process, system Chrome via Playwright, 1440×900 @2×, IST, synthetic data, `fx.one_entry()`. I did not re-run Linus's unit and browser suites.

## Verdict: Design: pass, with nits. No blockers.

## What the diff touches (web/ and CHANGELOG only; the rest is tests)
- `web/app.css` +2: a comment and `#view:focus-visible,#view.kb-ring{outline:2px solid var(--leaf);outline-offset:-2px}`.
- `web/review-sheet.js` +11 −1: `focusOpener` adds `kb-ring` after focusing `#view`; `clearViewKbRing()`; a capture-phase `pointerdown` listener on `document` and a `blur` listener on `#view`, both removing the class.
- Nothing else in `web/`. All 108 computed custom properties are identical to the base. Today note text and sheet text are identical to the base.

## Spec checks, on screen
| Check | Result | Evidence |
|---|---|---|
| Rule uses `var(--leaf)`, no hard-coded colour | pass | stylesheet rule text is `outline: 2px solid var(--leaf); outline-offset: -2px;`; `--leaf` = `#1B5E3B` |
| Computed ring on `#view` | pass | `solid 2px rgb(27, 94, 59)`, offset `-2px` (base: `none`) |
| Ring after a keyboard Undo, focus falls back to `#view` | pass | `after/03-…`: `kb-ring` on, `:focus-visible` true |
| Ring after a mouse-clicked Undo, focus falls back to `#view` | pass | `after/04-…`: `kb-ring` on, `:focus-visible` false, ring still drawn |
| Plain mouse click on `#view` shows no ring | pass | `after/05-…`: focus is `#view`, `kb-ring` off, outline `none` |
| `kb-ring` clears on blur | pass | `after/06-…`: Tab from `#view` clears the class and the outline |
| `kb-ring` clears on the next pointerdown | pass | `after/07-…`: click on `#view` itself (no blur fires) clears it; a click on the header also clears it |
| Review button ring unchanged | pass | `2px solid rgb(27, 94, 59)`, offset `2px`; `after/08-…` is 0 px different from base |
| Row choice buttons unchanged | pass | Use and Close: `2px solid rgb(27, 94, 59)`, offset `2px`; `after/09-…` is 0 px different from base |
| No drift beyond the ring | pass | `01-today-note` and `02-sheet-open-one-entry` are 0 px different from base. In every ring frame the differing pixels sit exactly on the `#view` perimeter (bbox = `#view` rect 64,84 1312×816) |
| Day boundary (IST 23:58 → 00:04, header Thursday 26 Nov → Friday 27 Nov, then Undo with fallback) | pass | `after/11-…`: ring present |

## Blockers
None.

## Nits (none blocks this PR)
1. **The ring is washed out where it crosses the right-hand scene panel.** `.today .right` is `position:relative` with a translucent wash, and it paints above `#view`'s outline. Measured on `after/03-…`: top edge over the left card 6.9:1 (`rgb(27,94,59)`), but over the scene panel it is `rgb(152,180,161)`, 2.07:1; right edge 2.38:1 at y=400, 3.48:1 at y=900, 5.12:1 at y=1400 (`notes/ring-edge-contrast.json`). The left, bottom and top-left edges are full strength, so the ring stays findable, but it is not a uniform 2px leaf ring and parts sit under the 3:1 that app.css cites for rings. A probe I injected only in my own browser (not pushed anywhere) gets full strength on all four sides with `#view{position:relative}` plus `#view:focus-visible::after,#view.kb-ring::after{content:"";position:absolute;inset:0;border:2px solid var(--leaf);pointer-events:none;z-index:2}` and the `outline` set to `none` (`side-by-side/nit-1-…` and `probe-only-ring-above-scene.png`; the `::after` box is the same size, layout unchanged). Fold it in here or take it as a follow-up; Linus's call.
2. **The ring also shows when Undo is not what moved focus.** `kb-ring` is added inside `focusOpener`, so every fall-back to `#view` gets it: resolving the last held row with the mouse (`after/10-…`, the note is gone, toast up, whole frame ringed until the next click or Tab) and closing the sheet when the Review button is hidden. I think that is consistent (script-moved focus is never invisible) and I accept it, but the PR description, the CHANGELOG line and #68 say "after Undo". Say so in the CHANGELOG, or limit the class to the Undo path.
3. **Bottom edge sits below the fold when Today is taller than the window.** `#view` is the ring's box. With the "Yesterday you missed" card (`after/11-…`: `#view` 817.7 px tall in a 900 px window) or a short window (`after/12-…`: 649 px tall in 520), the bottom 2px edge is off-screen until the page is scrolled. Three sides remain visible. Information only.
4. **Steve's ring-width-source nit.** There is no ring-width token in `tokens.css` or `ios-tokens.css`; the `2px` / `2px` offset is a literal in about eight focus rules (`.btn`, `.ltabs a`, `.gcard`, `.dur`, `.dismiss`, `.addtb`, `.undo`, `.row-x::before`, `.gmore`, review-sheet buttons and `.sn-link`). #70's rule uses the same literal and the same colour token, so it is consistent and no new source is needed. Probe g now requires `ringSrc == "stylesheet"` (reads the `.sn-link:focus-visible` rule), and on screen the Review button's computed ring is the same `2px` + `2px` the rule declares. `RING = 4` in `focusOpener` is still a literal with a comment; it equals 2 + 2 and the probe fails if the ring grows past it. Fine to leave.

## FYI, unchanged from base
After a mouse-clicked Undo with the Review button visible, the Review button gets focus but no ring (computed outline `none` in both builds). That is the browser's `:focus-visible` rule for script focus after a mouse click and is outside #68.

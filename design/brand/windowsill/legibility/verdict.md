# 16 px legibility test: verdict

![16px test](legibility-16px.png)

**Verdict: the full mark FAILS at 16 and 32 px. A simplified small-size mark is provided and PASSES.**

How it was tested: each mark was rendered by Chrome at exactly 16 px and 32 px on light (`#FFFBF6`) and dark (`#0F3D27`) backgrounds (picture above, real size and 8x zoom). For a repeatable check, each mark was also rendered in one colour (black on white) and the shapes were counted at a 50% ink threshold. The mark is two shapes, the peak and the sun, so the test passes only when it finds 2.

| Mark | 16 px shapes | 32 px shapes | Result |
|---|---|---|---|
| Full mark (sun gap 1.5 units of 100) | 1 | 1 | Fail: the sun melts into the peak (gap is 0.24 px at 16 px, 0.48 px at 32 px). In two colours it is still recognisable at 32 px, but the one-colour version is not. |
| Small-size mark (sun gap 5 units, bigger sun, bolder peak) | 2 | 2 | Pass: peak and sun stay separate (areas [85, 21] px at 16 px, [348, 89] px at 32 px). |

What changed in the small mark: the sun is larger (r 21 instead of 17), the gap between sun and peak is wider (5 instead of 1.5 units), the peak is bolder, and the base sits on a pixel boundary at 16 and 32 px so it does not blur. The idea is the same: a peak with a sun rising behind its right shoulder.

Where each is used: **small mark** at 16 to 39 px (favicon, tab icons, `mark-*-16.png`, `mark-*-32.png`). **Full mark** from 40 px up and in the wordmark lockup. Files: `logo/svg/mark-small-*.svg`.

Not tested: real browser tab chrome on Windows, macOS and Android, and Windows high-contrast mode.

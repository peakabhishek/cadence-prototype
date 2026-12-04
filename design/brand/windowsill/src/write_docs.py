import json, os
from lib import *; import tokens as T
K="kit"; REPO="peakabhishek/cadence-prototype"
GF="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..900&family=Source+Sans+3:wght@400;600&family=Geist+Mono:wght@500&display=swap"
open(f"{K}/tokens.css","w").write(T.css()); open(f"{K}/tokens.json","w").write(T.js())
open(f"{K}/contrast.md","w").write(T.contrast_md()); json.dump(T.contrast_rows(),open(f"{K}/contrast.json","w"),indent=1)
m=json.load(open(f"{K}/legibility/metrics.json"))
open(f"{K}/legibility/verdict.md","w").write(f"""# 16 px legibility test: verdict

![16px test](legibility-16px.png)

**Verdict: the full mark FAILS at 16 and 32 px. A simplified small-size mark is provided and PASSES.**

How it was tested: each mark was rendered by Chrome at exactly 16 px and 32 px on light (`#FFFBF6`) and dark (`#0F3D27`) backgrounds (picture above, real size and 8x zoom). For a repeatable check, each mark was also rendered in one colour (black on white) and the shapes were counted at a 50% ink threshold. The mark is two shapes, the peak and the sun, so the test passes only when it finds 2.

| Mark | 16 px shapes | 32 px shapes | Result |
|---|---|---|---|
| Full mark (sun gap 1.5 units of 100) | {m['full']['16px']['shapes']} | {m['full']['32px']['shapes']} | Fail: the sun melts into the peak (gap is 0.24 px at 16 px, 0.48 px at 32 px). In two colours it is still recognisable at 32 px, but the one-colour version is not. |
| Small-size mark (sun gap 5 units, bigger sun, bolder peak) | {m['small']['16px']['shapes']} | {m['small']['32px']['shapes']} | Pass: peak and sun stay separate (areas {m['small']['16px']['areas_px']} px at 16 px, {m['small']['32px']['areas_px']} px at 32 px). |

What changed in the small mark: the sun is larger (r 21 instead of 17), the gap between sun and peak is wider (5 instead of 1.5 units), the peak is bolder, and the base sits on a pixel boundary at 16 and 32 px so it does not blur. The idea is the same: a peak with a sun rising behind its right shoulder.

Where each is used: **small mark** at 16 to 39 px (favicon, tab icons, `mark-*-16.png`, `mark-*-32.png`). **Full mark** from 40 px up and in the wordmark lockup. Files: `logo/svg/mark-small-*.svg`.

Not tested: real browser tab chrome on Windows, macOS and Android, and Windows high-contrast mode.
""")
open(f"{K}/usage/email-signature.html","w").write(f"""<!-- PeakRoutine email signature (Windowsill). Table layout and inline styles only, so it survives Outlook.
     Replace the placeholders. The image URL must be a public HTTPS URL: swap it for the hosted one once it is decided where logos live.
     The PNG is 512 px wide shown at 170 px, so it stays sharp on high-density screens. -->
<table cellpadding="0" cellspacing="0" border="0" style="font-family:'Source Sans 3',Segoe UI,Arial,sans-serif;font-size:14px;line-height:20px;color:{TEXT}">
 <tr><td style="font-weight:600;font-size:16px;color:{TEXT}">Name Surname</td></tr>
 <tr><td style="color:{MUTED};padding-bottom:10px">Role, PeakRoutine</td></tr>
 <tr><td style="border-top:2px solid {LEAF};font-size:0;line-height:0;height:10px;width:170px">&nbsp;</td></tr>
 <tr><td style="padding-bottom:8px"><img src="https://raw.githubusercontent.com/{REPO}/main/design/brand/windowsill/logo/png/lockup-light-512w.png" width="170" alt="PeakRoutine" style="display:block;border:0"></td></tr>
 <tr><td style="color:{MUTED}">name@peakroutinehealth.in<br><a href="https://peakroutinehealth.in" style="color:{LEAF};text-decoration:none">peakroutinehealth.in</a></td></tr>
</table>
""")
open(f"{K}/usage/usage-sheet.md","w").write(f"""# PeakRoutine brand usage sheet (Windowsill v1, 4 Dec 2026)

![Usage sheet](usage-sheet.png)

Company brand only. Cadence and Peak Nutrition keep their own app identity. Approved 4 Dec 2026, Abhishek, via Friday.

## 1. Clear space
Keep a margin of one sun-width on all four sides of the logo (x = 34% of the mark's height, about one third). No text, edges or other logos inside it.

## 2. Minimum size
| Item | Minimum on screen | Minimum in print | Note |
|---|---|---|---|
| Mark alone | 16 px | 5 mm | Below 40 px use the small-size mark (`mark-small-*.svg`) |
| Name alone (wordmark) | 96 px wide | 25 mm | |
| Mark + name (lockup) | 120 px wide | 30 mm | |

## 3. What not to do
- Don't recolour the logo. Use only the light, dark and one-colour files.
- Don't stretch, squash or rotate it.
- Don't add shadows, outlines or other effects.
- Don't put the dark logo on a dark colour, or the light logo on a mid-tone with under 3:1 contrast.
- Don't retype the name in another font or live text. Always use the SVG.
- Don't use sun `#F6D9A8` or terracotta `#C45C2A` for text (1.2:1 and 3.78:1 on plaster).

## 4. Colour pairings (all pass AA; full list in `../contrast.md`)
| Use | Foreground | Background | Ratio |
|---|---|---|---|
| Light logo, headlines | leaf-deep `#0F3D27` | plaster `#F7F0E6` | {T.cr(LEAF_DEEP,BG):.2f}:1 |
| Light logo on cards | leaf-deep `#0F3D27` | surface `#FFFBF6` | {T.cr(LEAF_DEEP,SURFACE):.2f}:1 |
| Reversed logo | on-leaf `#F7F0E6` | leaf-deep `#0F3D27` | {T.cr(ON_LEAF,LEAF_DEEP):.2f}:1 |
| Buttons, reversed on green | on-leaf `#F7F0E6` | leaf `#1B5E3B` | {T.cr(ON_LEAF,LEAF):.2f}:1 |
| Logo on sun | leaf-deep `#0F3D27` | sun `#F6D9A8` | {T.cr(LEAF_DEEP,SUN):.2f}:1 |
| Body text | text `#2A2118` | plaster `#F7F0E6` | {T.cr(TEXT,BG):.2f}:1 |
| Links | leaf `#1B5E3B` | surface `#FFFBF6` | {T.cr(LEAF,SURFACE):.2f}:1 |

## 5. Type pairing
- **Fraunces 600**: headlines and the name (logo is outlined; never set it live).
- **Source Sans 3 400 / 600**: body, UI, forms (the same UI font as Cadence).
- **Geist Mono 500**: small uppercase labels, as on the brand cards.
- Google Fonts link: `{GF}`
- Licence: all three are SIL Open Font License 1.1 (free for commercial use, embedding and self-hosting; the fonts can't be sold on their own). Licence texts: https://github.com/google/fonts/tree/main/ofl/fraunces , `/sourcesans3` , `/geistmono`.
- Note: the approved wordmark is Fraunces 600 at its default optical size (opsz 9, SOFT 0). Live Fraunces headings on a page with `font-optical-sizing: auto` look slightly finer than the logo; that is expected.

## 6. Email signature
See `email-signature.html` (placeholders for name and role; swap the image URL for the hosted one).

## 7. Letterhead
Lockup top-left (150 px at screen size, about 40 mm on A4), 1.5 px leaf rule under it, body in Source Sans 3, footer in Geist Mono caps with the address line and `PEAKROUTINEHEALTH.IN`. The address line is a placeholder: no address is decided.
""")

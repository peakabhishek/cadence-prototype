# PeakRoutine brand kit (Windowsill): hand-off note

Approved 4 Dec 2026 by Abhishek (decision on a call, relayed by Friday). Company brand only: Cadence and Peak Nutrition keep their own app identity. Name: **PeakRoutine**. Domain: **peakroutinehealth.in**.

Everything below is a list of parts and open questions. Nothing has been applied anywhere, and no decision is made for anyone.

## 1. peakroutinehealth.in website or landing page
Who builds it is not decided. Whoever does needs:
- `tokens.css` or `tokens.json` (colour, type scale, spacing, radius) and `contrast.md`
- Fonts: Google Fonts link in `usage/usage-sheet.md` (Fraunces, Source Sans 3, Geist Mono; all OFL)
- `logo/svg/lockup-light.svg` (header on light), `lockup-dark.svg` (on green), `wordmark-*.svg`
- `icons/favicon.ico`, `icons/favicon.svg`, `icons/apple-touch-icon.png`, `icons/app-icon-192.png`, `app-icon-512.png`, `icon-maskable-512.png`
- `social/og-1200x630.png` for link previews
- `usage/usage-sheet.png` for the rules

Open questions:
1. Who builds the site, and is a public site wanted now?
2. Is peakroutinehealth.in the public-facing domain, or only the mail domain for now? (Abhishek said it stands as the default; the site decision is separate.)
3. The brand has no error or danger colour. Cadence has none either (warning only). Should the site get one? It would be a new colour.
4. A tagline for the OG image. None exists, so the image has only the logo and the domain.

## 2. Microsoft 365 tenant branding and email signatures (Max - IT Manager's area)
Parts, pre-sized to Microsoft's published Entra sign-in branding sizes (https://learn.microsoft.com/en-us/entra/fundamentals/how-to-customize-branding, checked 4 Dec 2026):
- `m365/banner-logo-245x36.png` (245x36, 5 KB; the same file also fits the header logo, limit 10 KB)
- `m365/square-logo-240.png` (240x240, 3 KB; green tile that works on light and dark themes)
- `m365/favicon-32.png` (32x32, 1 KB; limit 5 KB)
- Page background colour: leaf-deep `#0F3D27` or plaster `#F7F0E6` (see below)
- Not made: the 1920x1080 sign-in background image. Not needed unless wanted.
- Email signature: `usage/email-signature.html` (table layout, placeholders for name and role) plus `logo/png/lockup-light-512w.png`

Open questions:
1. Does the tenant's licence allow custom sign-in branding? Microsoft lists Entra ID P1/P2, Microsoft 365 Business Standard or SharePoint Plan 1 as the requirement. I haven't checked the tenant.
2. Should the sign-in page use plaster or leaf-deep as the background colour?
3. Who sets up and rolls out the signature (Outlook signature, a tenant-wide tool, or by hand), and where is the logo PNG hosted? The sample points at the GitHub raw URL, which is a placeholder.
4. Which role titles and contact lines go in the signature? Name, role and address lines are placeholders.

## 3. Social and GitHub org avatars
Parts:
- `icons/app-icon-512.png` and `app-icon-1024.png`: green square tile with the cream mark. The mark sits well inside a circle crop, so it works for round avatars.
- `logo/png/mark-light-*.png` / `mark-dark-*.png`: transparent marks if a platform wants no tile.
- `logo/png/lockup-*-1024w.png` for any wide placement.
- Not made: profile banners or cover images for X, LinkedIn or GitHub, because the sizes differ by platform.

Open questions:
1. Which accounts exist or are wanted (X, LinkedIn, Instagram, YouTube)? Which handles?
2. Is there a GitHub organisation, or is the account still the personal `peakabhishek` one? Avatar change on a personal account would show on all of Abhishek's repos.
3. Do any of these need banner images? If so, tell me the platforms and I'll size them.

## Also open
- The approved card showed the wordmark in Fraunces 600 at its default optical size (opsz 9, SOFT 0); the Notion page said "SOFT 100, opsz 144" by mistake because Chrome ignored those settings when I made the card. The kit matches what Abhishek approved. Cadence's in-app wordmark uses SOFT 100 and opsz 40 in the prototype, which looks slightly rounder. If Abhishek wants the logo to match that instead, it's a small change.

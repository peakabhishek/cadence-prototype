# Cadence sync states: first-draft mockups (issue #78)

Colour hi-fi frames for the new sync model: **one shared server, phone and Mac both sync to it, nobody ever picks a version** (Abhishek, 4 Dec 2026; #61's chooser sheet is rejected). Direction: **sync stays quiet.** A small status dot in the header, a calm line only when something needs saying, no dialogs, no choices.

Status: **first draft, Fri 4 Dec 2026, Iris (UI/UX).** Look and flows only; approval of the look does not approve scope, hosting or build. Needs Abhishek's OK before any UI build. Synthetic data only. Written against spec [Cadence shared server sync V1 (#78)](https://app.notion.com/p/42c0cf07a801814dac8fc828d51e29d1) (Steve, latest version 4 Dec, 6:13 PM IST).

- Board: `index.html` (static HTML/CSS, no scripts). Full-board picture: `png/board-full.png`.
- Every frame as PNG (2x): `png/<id>-phone.png` (390 px wide) and `png/<id>-mac.png` (1280 px window).
- Tokens: `tokens.css` and `ios-tokens.css` are copies of Cadence `web/tokens.css` and `web/ios-tokens.css` from `main`, unchanged. `sync-tokens.css` adds aliases of existing tokens, no new colour values. `contrast.md`: WCAG table, all pass.

## Frames

| Id | Frame | Phone | Mac |
|---|---|---|---|
| 0 | The status indicator, five states | (spec strip on the board) | |
| 1 | Synced (steady state: green dot only) | `png/1-phone.png` | `png/1-mac.png` |
| 2 | Syncing (arc; label only after 1 s) | `png/2-phone.png` | `png/2-mac.png` |
| 3a | Offline, no unsynced edits: icon only, nothing else | `png/3a-phone.png` | `png/3a-mac.png` |
| 3b | Offline, edits held under 24 h: row markers only (offline never makes the app read-only) | `png/3b-phone.png` | `png/3b-mac.png` |
| 4a | Merged, screen changed: “Updated from your phone / Mac”, about 3 s, tap opens History | `png/4a-phone.png` | `png/4a-mac.png` |
| 4b | Merged, nothing on screen changed: nothing appears | `png/4b-phone.png` | `png/4b-mac.png` |
| 4c | A goal removed on one device comes back because the other device’s edit was made last; same note, links to History | `png/4c-phone.png` | `png/4c-mac.png` |
| 5a | Edits held 24 h: “Not synced since Fri 4 Dec, your edits are saved on this device” + Try again | `png/5a-phone.png` | `png/5a-mac.png` |
| 5b | Try again in progress | `png/5b-phone.png` | `png/5b-mac.png` |
| 5c | Error: server answered with an error (spec section 7) | `png/5c-phone.png` | `png/5c-mac.png` |
| 5d | Signed out, empty (not read-only): revoked device wipes its local cache (L3). Title “This phone was signed out” (Mac: “This Mac was signed out”), body “Edits that hadn’t synced from it were not kept. Sign in to see your goals again.”, one primary “Sign in” button, no goals | `png/5d-phone.png` | `png/5d-mac.png` |
| 5e | Read-only state 1 of 2: migration cutover, progress, “You can keep viewing; editing returns in a moment” | `png/5e-phone.png` | `png/5e-mac.png` |
| 5f | Read-only state 2 of 2: new or reset device, no data, server down (R5): “Server unavailable, try again later”, read-only and empty (no OneDrive copy) | `png/5f-phone.png` | `png/5f-mac.png` |
| 6a | New device pulling data down (skeleton rows) | `png/6a-phone.png` | `png/6a-mac.png` |
| 6b | New device, server has nothing yet (empty) | `png/6b-phone.png` | `png/6b-mac.png` |
| 7a | First launch of the new build: “Updating Cadence” (progress, no new edits) | `png/7a-phone.png` | `png/7a-mac.png` |
| 7b | Migration done | `png/7b-phone.png` | `png/7b-mac.png` |
| 8a | Session running past midnight; header keeps Fri 4 Dec (DEV-31; Mac focus fix #80) | `png/8a-phone.png` | `png/8a-mac.png` |
| 8b | Session ended after midnight: toast “Saved to Sat 5 Dec” (#79) | `png/8b-phone.png` | `png/8b-mac.png` |
| 8c | Same-day save: no toast | `png/8c-phone.png` | `png/8c-mac.png` |
| 8d | Tab left open overnight, waking up (syncing) | `png/8d-phone.png` | `png/8d-mac.png` |
| 8e | Woken: header Sat 5 Dec, synced, no note | `png/8e-phone.png` | `png/8e-mac.png` |
| 8f | Screen left open past midnight: inline note “It’s a new day, so yesterday’s goals can’t be changed.” (spec 4.2 rule 9 / T1); header shows the new day | `png/8f-phone.png` | `png/8f-mac.png` |
| 9a | The History link on a goal (phone edit sheet, Mac goal editing) | `png/9a-phone.png` | `png/9a-mac.png` |
| 9b | History with versions: what changed, which device, when (IST), one Restore each | `png/9b-phone.png` | `png/9b-mac.png` |
| 9c | Restored: 5-second Undo toast, no confirm dialog | `png/9c-phone.png` | `png/9c-mac.png` |
| 9d | Restored while offline: queued, same Undo | `png/9d-phone.png` | `png/9d-mac.png` |
| 9e | History empty: “No changes in the last 30 days” | `png/9e-phone.png` | `png/9e-mac.png` |
| 9f | History loading | `png/9f-phone.png` | `png/9f-mac.png` |
| 9g | History error (Try again) | `png/9g-phone.png` | `png/9g-mac.png` |
| 9h | A late edit to a closed past day shows in History as a row marked “Not applied, day closed” (no Restore on that row) | `png/9h-phone.png` | `png/9h-mac.png` |
| 9i | The day screen when that edit is refused: no merge note | `png/9i-phone.png` | `png/9i-mac.png` |
| 10a | Devices list (Mac only) with “Edits on this phone that haven’t synced will be lost.” under Revoke | (none: Mac only) | `png/10a-mac.png` |
| 10b | Revoke tapped: 5 s “Revoking iPhone… Undo” toast, revoke sent only when it expires | (none: Mac only) | `png/10b-mac.png` |
| 10c | Revoked (after the Undo window) | (none: Mac only) | `png/10c-mac.png` |
| 10d | Update Cadence: old build meets the new server | `png/10d-phone.png` | `png/10d-mac.png` |
| 10e | Devices list after reopening when a revoke was interrupted (closed or crashed in the 5 s Undo window): iPhone row normal again (“Last synced …”), line “Revoke didn’t finish. This phone still has access.” under it (same style as the warning), Revoke still there, no toast (Mac only) | (none: Mac only) | `png/10e-mac.png` |

## What the spec decided, and where it shows

- **Merge note** (4a) and **goal came back** note (4c): one line, “Updated from your phone / Mac”, about 3 s. Both are links: tapping opens that goal's History (9b). They still fade by themselves. Nothing appears if the open screen did not change (4b).
- **Offline never makes the app read-only.** No unsynced edits: nothing (3a). Under 24 h: the small row marker only (3b). From 24 h: “Not synced since Fri 4 Dec, your edits are saved on this device”, persistent, no dialog (5a). I drew a reassurance-line variant earlier; it is dropped, since Steve's rule is row markers only.
- **Signed-out vs read-only.** A revoked device is signed out and empty (5d): its local cache is wiped (L3), so no goals are shown. Read-only states are only the migration cutover (5e) and a new or reset device during an outage (5f). None says “earlier edits waiting”.
- **History and restore** (section 9): a late edit to a closed day sits in History (9h) as “Not applied, day closed”, with no Restore, and shows no merge note on the day screen (9i). Link on a goal, versions replaced in the last 30 days, one Restore per version, no compare, no per-field restore; empty, loading, error, 5 s Undo, offline restore.
- **Devices** (10a-10c, 10e): Mac only, name, last sync in IST, Revoke with the loss warning always visible under it and a 5 s Undo instead of a confirm. If the app closes or crashes inside that window, reopening shows the iPhone row back to normal with “Revoke didn’t finish. This phone still has access.” (10e), no toast. **Update Cadence** (10d).
- “Updating Cadence”, “Saved to Sat 5 Dec” (#79), quiet “Synced”, and the day-boundary refusal “It’s a new day, so yesterday’s goals can’t be changed.” (8f, rule 9 / T1): as the spec has them. Copy marked “Iris” in the spec (error line, signed-out and read-only wording, History copy, Devices copy) is mine and flagged in the notes under each frame.

## Resolved since the first draft

- Merge note tappable? **Yes, a link to History** (spec 4.4).
- Read-only fallback trigger and “queues edits”? **Resolved:** offline is never read-only; a revoked device is signed out and empty (5d), and read-only is exactly the two states above (5e, 5f), with no waiting-edits line.
- Offline under 24 h: row markers only; reassurance variant 3c **dropped**.
- Revoked device and its unsynced edits: **not kept**, and the device wipes its local cache (Linus’s record, spec 4.5 L3). The signed-out empty screen (5d) and the Devices list (10a) both say so in plain words; Revoke has a 5 s Undo, no confirm dialog (10b).
- Read-only for a new or reset device in an outage: “Server unavailable, try again later”, empty, no OneDrive copy (5f).
- Editing during migration: no new edits, read-only cutover (5e, 7a).
- History and restore: designed (section 9).

## Open questions for Steve's spec

1. **Phone edit sheet** (9a): is a row tap how a goal is edited on the iPhone today? The History row's place on the phone depends on it. I assumed a sheet.
2. **Devices on the phone:** spec 4.5 puts Devices on the Mac only. Keep it that way?
3. **Where Devices lives** (10a): drawn behind the status dot, since Cadence has no settings screen.
4. **Sign-in method** (spec question 6): “Sign in” in 5d and pairing in frame 6 are placeholders until Linus’s record.
5. **Update Cadence button** (10d): what it does on iPhone (Apple enrolment is on hold) and on the Mac web app.
6. After days offline with held edits, is a backup or export escape hatch wanted? Not designed.
7. Restoring a “Goal removed” version removes the goal again (9b). Fine, or hide that Restore?

## Steve's assumptions, pending Abhishek (not design decisions)

Only Abhishek uses it. Friday has read-only access. India-hosted server with a nightly OneDrive backup. Edit made last wins per field, with History kept 30 days.

## Linked issues

#78 (sync re-plan) · #79 (“Saved to Sat 5 Dec” only when the save day differs from the header day, frame 8b) · #80 (Mac window `focus` runs the day roll; frames 8a, 8d) · #61 rejected, no chooser anywhere.

## Notes for the build

- Rendered with Chrome on a Linux box. The phone uses the iOS system font stack with Inter as the stand-in; Mac uses the self-hosted Fraunces and Source Sans 3 from `fonts/`.
- Header date is drawn in frame 8a (phone and Mac) to make the DEV-31 held-day rule visible; Cadence hides it during a session today. Frame 8f shows the new day’s header with the local day-boundary refusal note.
- Illustration assets in `plants/` are copied unchanged from Cadence `web/plants/`.
- Motion: arc turns 1.1 s per turn; merge note and row tint fade after `--sync-fade-ms` (3000 ms) over 300 ms; Undo toast stays 5 s. Under reduced motion the arc is static and fades are instant.
- A clickable prototype of History is not built yet: this folder is still-frame mockups only.

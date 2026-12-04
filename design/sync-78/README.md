# Cadence sync states: first-draft mockups (issue #78)

Colour hi-fi frames for the new sync model: **one shared server, phone and Mac both sync to it, nobody ever picks a version** (Abhishek, 4 Dec 2026; #61's chooser sheet is rejected). Design direction: **sync stays quiet**. A small status dot in the header, one calm line only when edits are held, no dialogs, no choices.

Status: **first draft, Fri 4 Dec 2026, Iris (UI/UX).** Look and flows only. Approval of the look does not approve scope, hosting or build. Needs Abhishek's OK before any UI build. Synthetic data only.

- Board: open `index.html` (static HTML/CSS, no scripts). Full-board picture: `png/board-full.png`.
- Every frame as PNG (2x): `png/<id>-phone.png` (390 px wide) and `png/<id>-mac.png` (1280 px window).
- Tokens: `tokens.css` and `ios-tokens.css` are copies of Cadence `web/tokens.css` and `web/ios-tokens.css` from `main`, unchanged. `sync-tokens.css` adds six **aliases** of existing tokens, no new colour values. `contrast.md` has the WCAG table (all pass).

## Frames

| Id | Frame | Phone | Mac |
|---|---|---|---|
| 0 | The status indicator, all five states | (spec strip on the board) | |
| 1 | Synced (steady state: green dot only) | `png/1-phone.png` | `png/1-mac.png` |
| 2 | Syncing (arc; label only after 1 s) | `png/2-phone.png` | `png/2-mac.png` |
| 3a | Offline, no unsynced edits: icon only, nothing else | `png/3a-phone.png` | `png/3a-mac.png` |
| 3b | Offline with 3 held edits and a reassuring line | `png/3b-phone.png` | `png/3b-mac.png` |
| 4a | Merged, screen changed: “Updated from your phone / Mac”, about 3 s | `png/4a-phone.png` | `png/4a-mac.png` |
| 4b | Merged, nothing on screen changed: nothing appears | `png/4b-phone.png` | `png/4b-mac.png` |
| 5a | Edits held 24 h: “Not synced since Fri 4 Dec, your edits are saved on this device” + Try now | `png/5a-phone.png` | `png/5a-mac.png` |
| 5b | Try now in progress | `png/5b-phone.png` | `png/5b-mac.png` |
| 5c | Try now failed again (calm, last-tried time) | `png/5c-phone.png` | `png/5c-mac.png` |
| 6a | New device pulling data down (skeleton rows) | `png/6a-phone.png` | `png/6a-mac.png` |
| 6b | New device, server has nothing yet (empty) | `png/6b-phone.png` | `png/6b-mac.png` |
| 7a | First launch after update: moving OneDrive data and held changes (progress) | `png/7a-phone.png` | `png/7a-mac.png` |
| 7b | Migration done | `png/7b-phone.png` | `png/7b-mac.png` |
| 8a | Session running past midnight; header keeps Fri 4 Dec (DEV-31; Mac focus fix **#80**) | `png/8a-phone.png` | `png/8a-mac.png` |
| 8b | Session ended after midnight: toast “Saved to Sat 5 Dec” (**#79**) | `png/8b-phone.png` | `png/8b-mac.png` |
| 8c | Same-day save: no toast | `png/8c-phone.png` | `png/8c-mac.png` |
| 8d | Tab left open overnight, waking up (syncing) | `png/8d-phone.png` | `png/8d-mac.png` |
| 8e | Woken: header Sat 5 Dec, synced, no note | `png/8e-phone.png` | `png/8e-mac.png` |

## Decided by Steve, 4 Dec (treated as spec)

1. **Merge note.** Show “Updated from your phone” (or “from your Mac”) only when something on the open screen changes because of the other device. One line, fades after about 3 s, no tap. If the merge does not change what is on screen, show nothing (frame 4b).
2. **Offline warning.** Nothing while there are no unsynced edits, however long offline (3a). Once unsynced edits have been held for 24 h, a quiet persistent line until sync: “Not synced since Fri 4 Dec, your edits are saved on this device”. No dialog (5a).

## Steve's working assumptions, pending Abhishek (not design decisions)

- Only Abhishek uses it.
- Friday has read-only access.
- India-hosted server with a nightly OneDrive backup.
- Latest edit wins, with history kept.

## Open questions for Steve's spec

1. Hover and VoiceOver text for the synced dot: “Synced · just now”, or just “Synced”?
2. **Pairing a new device** (frame 6): how does a new phone or Mac prove it is Abhishek's? Frames assume it is already paired. Auth is a spec question, not a design one.
3. **Editing during migration** (frame 7): drawn as read-only because it should take seconds. If it can take long, Today must stay usable.
4. **“History kept”:** is there any way to see or restore an edit that lost? Not designed.
5. After days offline with held edits: is a backup or export escape hatch wanted? Not designed.
6. “Nothing is deleted” on the migration screen assumes OneDrive stays as the nightly backup (assumption above).
7. The old Mac footer “Saved · OneDrive folder” is removed in these frames; the header dot replaces it.

## Linked issues

#78 (sync re-plan) · #79 (“Saved to Sat 5 Dec” only when the save day differs from the header day, frame 8b) · #80 (Mac window `focus` runs the day roll; frames 8a, 8d) · #61 rejected, no chooser anywhere.

## Notes for the build

- Rendered with Chrome on a Linux box. The phone uses the iOS system font stack with Inter as the stand-in; Mac uses the self-hosted Fraunces and Source Sans 3 from `fonts/`.
- Header date is drawn in the session frames (8a) only to make the day rule visible; Cadence hides it during a session today.
- Illustration assets in `plants/` are copied unchanged from Cadence `web/plants/`.
- Motion: arc turns 1.1 s per turn, merge note and row tint fade after `--sync-fade-ms` (3000 ms) over 300 ms. Under reduced motion the arc is static and fades become instant.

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
| 3b | Offline, edits held under 24 h: row markers only, as the spec says | `png/3b-phone.png` | `png/3b-mac.png` |
| 3c | Variant of 3b with one reassurance line (needs Steve’s call) | `png/3c-phone.png` | `png/3c-mac.png` |
| 4a | Merged, screen changed: “Updated from your phone / Mac”, about 3 s | `png/4a-phone.png` | `png/4a-mac.png` |
| 4b | Merged, nothing on screen changed: nothing appears | `png/4b-phone.png` | `png/4b-mac.png` |
| 4c | A goal removed on one device comes back because the other device’s later edit won (spec 4.2 rule 5, check O5) | `png/4c-phone.png` | `png/4c-mac.png` |
| 5a | Edits held 24 h: “Not synced since Fri 4 Dec, your edits are saved on this device” + Try again | `png/5a-phone.png` | `png/5a-mac.png` |
| 5b | Try again in progress | `png/5b-phone.png` | `png/5b-mac.png` |
| 5c | Error: server answered with an error (spec section 7 “Error”) | `png/5c-phone.png` | `png/5c-mac.png` |
| 5d | Read-only fallback: server unreachable over 24 h, OneDrive copy shown read-only | `png/5d-phone.png` | `png/5d-mac.png` |
| 6a | New device pulling data down (skeleton rows) | `png/6a-phone.png` | `png/6a-mac.png` |
| 6b | New device, server has nothing yet (empty) | `png/6b-phone.png` | `png/6b-mac.png` |
| 7a | First launch after update: “Updating Cadence” (progress, no new edits) | `png/7a-phone.png` | `png/7a-mac.png` |
| 7b | Migration done | `png/7b-phone.png` | `png/7b-mac.png` |
| 8a | Session running past midnight; header keeps Fri 4 Dec (DEV-31; Mac focus fix **#80**) | `png/8a-phone.png` | `png/8a-mac.png` |
| 8b | Session ended after midnight: toast “Saved to Sat 5 Dec” (**#79**) | `png/8b-phone.png` | `png/8b-mac.png` |
| 8c | Same-day save: no toast | `png/8c-phone.png` | `png/8c-mac.png` |
| 8d | Tab left open overnight, waking up (syncing) | `png/8d-phone.png` | `png/8d-mac.png` |
| 8e | Woken: header Sat 5 Dec, synced, no note | `png/8e-phone.png` | `png/8e-mac.png` |

## Source of the wording

Spec: [Cadence shared server sync V1 (#78)](https://app.notion.com/p/42c0cf07a801814dac8fc828d51e29d1), Steve, 4 Dec 2026 (draft). Wording used exactly as given:

- “Updated from your phone” (Mac) and “Updated from your Mac” (phone), one line, fades after about 3 s, only when something on the open screen changed because of the other device (frames 4a, 4c); nothing when nothing changed (4b).
- “Not synced since <day>, your edits are saved on this device”, persistent and quiet, no dialog, after 24 h of unsynced edits (5a). Nothing while offline with no unsynced edits (3a); only the existing row marker under 24 h (3b).
- “Updating Cadence” during migration, no new edits (7a).
- “Saved to Sat 5 Dec” only when the save day differs from the header day, #79 (8b).
- Quiet “Synced” detail (1).
- Spec says “copy: Iris” for the error line, the read-only banner and the held-edits line; those are my wording, marked in the notes under each frame.

## Open questions for Steve's spec

1. **History and restore: not designed.** Spec 4.4 says the merge note opens history, and Steve's open question 7 asks where history lives. Scope is open with Steve, so no history screen is in this draft.
2. **Is the merge note tappable?** Spec 4.4 / section 7 say it opens history; Steve's earlier call was “no tap”. Drawn as plain text until answered.
3. **Offline under 24 h:** section 7 says “Nothing beyond the existing row marker”, drawn in 3b. My original reassurance line (“Offline. 3 changes are saved on this phone and will sync when you’re back.”) is kept as variant 3c. Does Steve want it, or does 3b stand?
4. **Read-only fallback (5d):** the spec says read-only and also “queues edits”. Drawn as: list read-only, Add goal and Start focusing dimmed, earlier edits waiting. Can a new edit be made in that state?
5. **Pairing a new device** (spec open question 6): frame 6 assumes the device is already paired.
6. After days offline with held edits: is a backup or export escape hatch wanted? Not designed.
7. Not drawn yet, listed in spec section 6: Devices list and revoke, signed out after revoke, “update Cadence” for old builds, history list and restore.
8. The old Mac footer “Saved · OneDrive folder” is removed in these frames; the header dot replaces it.

## Steve's assumptions, pending Abhishek (not design decisions)

Only Abhishek uses it. Friday has read-only access. India-hosted server with a nightly OneDrive backup. Latest edit wins per field, with history kept (restorable). “Latest” means latest to reach the server.

## Linked issues

#78 (sync re-plan) · #79 (“Saved to Sat 5 Dec” only when the save day differs from the header day, frame 8b) · #80 (Mac window `focus` runs the day roll; frames 8a, 8d) · #61 rejected, no chooser anywhere.

## Notes for the build

- Rendered with Chrome on a Linux box. The phone uses the iOS system font stack with Inter as the stand-in; Mac uses the self-hosted Fraunces and Source Sans 3 from `fonts/`.
- Header date is drawn in the session frames (8a) only to make the day rule visible; Cadence hides it during a session today.
- Illustration assets in `plants/` are copied unchanged from Cadence `web/plants/`.
- Motion: arc turns 1.1 s per turn, merge note and row tint fade after `--sync-fade-ms` (3000 ms) over 300 ms. Under reduced motion the arc is static and fades become instant.

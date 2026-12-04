# Status

**Phase 2 closed 2026-11-10. Phase 3 (search) and the design overhaul (O.4, O.6) are open.** Updated 2026-11-21 by Code. How we work: `WORKFLOW.md`. Build order: `BATCH-PLAN.md`. Design: `BLUEPRINT.md`. My commands: `COMMANDS.md`.
**In progress:** none (Opus autoplay / Previous / fresh-eyes / kit goal 4 / mockups step: all 5 goals built, published, server restarted).
**Next up:** me: commit, new Code session, `/next` (Suggested versions in Sort). The Nov 21 step's phone walk is still pending and goes with this one's.
**Current task:** NEXT.md "Suggested versions in Sort (ROADMAP 4.2, 4.3, 4.5)", written 2026-12-04.

## Feed (standing rule, 2026-12-02)
- In: Alignment writes "Feed: TheVault from Alignment". On "feed me", chat reads it and turns fitting items into the next NEXT.md milestone. Last applied: none yet.
- Out: when a ship line lands or something changes Alignment should know, chat writes or updates private "Feed: Alignment from TheVault" (same format, bump the number).
- Code never reads feeds, only repo files. Release dates live only in the "mojo: context for Claude" doc: never copy them here. The timeline app is its own project later, not part of the Vault.

## Done
- Version finder test 2026-12-04 (Alignment feed #13, test step only): ffmpeg's built-in Chromaprint, read-only db copy, `spike/version_finder_*.py`. 233 of 238 family songs fingerprinted; 349 of 357 known pairs found at cut-off 0.70 (269 strong, 80 maybe); 18 false of 26,671 (10 from one odd file, NUN2SAY MASTER-006). MASTER-006 is a muted render (Mojo marked it not mine; finder skips it). Favorites run same day (`version_finder_favorites.py`, 662 kept songs, 2 min): 15 of 48 Favorites have 22 new likely versions (15 strong, 7 maybe); list in the Alignment return feed #4. Suggestions only. Mojo's check: 18 of 22 right and grouped by him in the app (15 of 15 strong, 3 of 7 maybe). Wrong: FORREAL / mink 2 (0.729) and the 3 iserveswag maybes (0.700-0.715); right maybes scored 0.895-0.944. Before the full run: maybe needs 0.80+, strong stays at 0.70 (Maserati 0.701 was right). Full library run same day (`version_finder_all.py` + `version_finder_titles.py`, 3 min): 66 groups across 176 songs, 142 pairs (118 strong, 24 maybe at 0.80). Titles agree on 76; sound alone found 66; 12 title-only pairs all sounded like different songs, so title is a second opinion only. Group 38 (13 songs) is a weak chain, maybe a shared beat. List in the Alignment return feed #6. Next: the "Suggested versions" Sort row (NEXT.md, 2026-12-04).
- Autoplay fix, Previous restarts, fresh-eyes, kit goal 4, mockups at `/mockups/` built 2026-11-20/21 (Opus): `/verify` 35/35, published. Phone walk pending.
- World map goals 1-3 reviewed 2026-11-20: 4 of 4 pass. Owner found the car / Bluetooth autoplay bug and wants Previous to restart first (both in NEXT).
- World map goals 1-3 built 2026-11-19 (Opus): song sheet, calm player with eye + Shuffle + Repeat, holds and `...` menus, Home rows, Has tags chip, your lines. `/verify` 35/35.
- Fable kit built 2026-11-12, reviewed 2026-11-13 (5 of 5). Calm part 1 built 2026-11-12. Render step 2026-11-11/12.
- Waves 1-4 built and reviewed 2026-11-10/11 (`PHASE-2-RESULTS.md`). Phase 2 closed 2026-11-10; Phase 1 closed 2026-11-07 (1,395 songs sorted).

## Queue
1. My phone walk of the autoplay / Previous / kit goal 4 / mockups step + the 4 render checks + the heat listen.
2. 3.7: my 20 searches at ~50 tags (33 today), then E (3.4, 3.5).
3. iCloud: my picks from `ICLOUD-ORGANIZE.md`: audio second copy (5.0c) before any moving.
4. Maybe: expo-audio patch + full rebuild for the two native gaps (REPORT "Not done"), owner's call after the walk.
5. Parked: line card swipes sideways to the next line (Code's pitch), A-Z strip, split the 638 set, waveform spike, offload songs, MP3 phone copies, "My projects" row (6.1), Library row swipes, Compare by swiping the art, "tag while it plays" Home row.

## Open questions
- Harness score: fails per review. World map 1-3 0 of 4 (+1 bug found outside the checks: car autoplay), Fable kit 0 of 5 (+1 note), fix-up 1 of 6, polish 0 of 4 (+2), code-complete 0 of 4 (+1), session polish 0 of 3 (+2), fast Next 0 of 4 (+1), play first 0 of 4 (+5), rated 0 of 6 (+2), steady screen 0 of 3, wave 1 0 of 7 (+1), wave 2 0 of 8 (+3), wave 3 0 of 3, wave 4 0 of 6.
- Shuffle "Unsorted": every song not Mine (Library and the player today) or only songs not yet sorted (Home's hold)? (fresh-eyes 3, 2026-11-20)
- SideStore re-sign every 7 days by hand: weekly auto-refresh? (asked 2026-11-20)
- Does BandLab export keep the title, and what formats? (ROADMAP 5.1)
- `SAVE ME` (mine?), 26 date-only names, `Untitled...` files: display names wait for the release system (ROADMAP 6.1).
- Board, for the redesign: a hidden song tapped while another plays replaces it (as now) or asks first?

## Checks pending
- SideStore cert re-signed 2026-11-18; runs out about 2026-11-25.
- Heat: 15-min steady open listen from a cool phone (battery % before and after).
- Render folder step: 4 checks (new renders in, Sort cards, play from Recently added, "Nothing new"); needs new mixdowns. Also closes wave 3's Sort cards check.
- My picks from `ICLOUD-ORGANIZE.md` (second audio copy; how to organize) and `ICLOUD-OPTIONS.md` (1 phone only, recommended).

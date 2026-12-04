# NEXT: Suggested versions in Sort (ROADMAP 4.2, 4.3, 4.5)
Format: goal
Written by chat, 2026-12-04.
Model: opus
Clear between goals: yes. After each goal: checkpoint (tick STATUS plan, 2 lines), stop; I type `/clear` then `/next`.
Effort: high
Log: Version finder tested 2026-12-04 (spike): 349 of 357 known pairs, then 18 of 22 Favorites suggestions right (owner grouped them), then the full library gave 66 groups. Cut-offs: strong = sound >= 0.70 and lengths within 10 s; maybe = sound >= 0.80 (owner's check). Titles are a second opinion only, never a suggestion alone; `Project_N` names never matched by title (owner's ask + test result). Suggestions live in a Sort home row that shows only when there are some, using the existing link action (board batch 4, rule 10). Ship by over-the-air update: JS only (owner) (logged by chat)
Size: 3 goals, the whole feature from laptop to phone. Each ships on its own: the laptop part works without the phone part.
Queue after this: my phone walk of this + the Nov 21 step's checks + the 4 render checks + the heat listen. Then 3.7 (my 20 searches).
Read: DECISIONS last 4 rows; `docs/LESSONS.md`; `docs/board/batch-4-versions.md` rules 6-11; `spike/version_finder_test.py`, `version_finder_all.py`, `version_finder_titles.py`; `app/Cards.tsx`, `app/Versions.tsx` (`startLink`), `app/versionStore.ts`; files you edit. Nothing else.

## Goal
1. **Laptop finds suggestions.** Move the spike finder into the server as a laptop command (and run it after each import of new songs): fingerprints cached in the Vault library, never in the repo; Mine songs only; skips pairs already in one family and pairs I said "Not a version" to. Output: groups of likely versions, each pair marked strong or maybe, with whether the titles agree too.
2. **"Not a version" is remembered.** A no goes through the phone outbox to the journal (the permanent record) like every other change, so it survives a rebuild and the pair never comes back. "Same song" uses the existing link action, so it lands in `song_family` exactly as a hand link does, Undo included.
3. **Sort row "Suggested versions · N".** Shown only when N > 0. One card per group: each song with title, date, length and its own play button (one sound at a time, the shared player), strong or maybe shown in words. Buttons: **Same song** (links them; picks the newest as Main unless a hand-picked Main exists) and **Not a version**. A group of 3+ can be split: untick a song before Same song. Next card comes up at once.

## The bar
- Board first if the `BOARD.md` "When it meets" test says yes (new Sort row + card).
- List how it could break (LESSONS included) and turn each into a test before building: a no never returns after a re-run, a family made by hand isn't suggested again, a song marked Not mine drops out, the muted render (NUN2SAY MASTER-006) stays out because it is Not mine.
- JS only: no new native module, so it ships by over-the-air update. If something needs a full rebuild, stop and say so in REPORT.
- Controls: instant press, 44 pt, no swallowed tap, nothing shifts. Shots of the new row and card only, checked by a subagent. One fresh-eyes review (the `fresh-eyes` agent, Sonnet) on the diff; catches written down before any fix.
- Change files with the Edit tool; helper scripts go in a file. Run only the tests for files you touched; `/verify` once at the end. Publish the update and restart the server yourself in `/wrap`.
- Never write lyrics, song lists, Tailscale names or IPs into the repo. Music folders stay read-only: the finder reads the library's own audio copies.
- Two failed fixes on a goal: write it up, move on. Short `/wrap`; REPORT under 40 lines with "Odd in how we work:".

## Done when
Code proves:
- Goal 1: the laptop command runs on the real library in under 5 minutes and prints group, strong and maybe counts; a test on made-up fingerprints shows the cut-offs and the family / Not mine / "Not a version" skips.
- Goal 2: a test shows a "Not a version" written to the journal, rebuilt into the database, and skipped by the next run.
- Goal 3: shots of the Sort row and a 2-song and 3-song card; `/verify` all PASS; update published.
I prove:
- Sort shows "Suggested versions · N". I open it, play two songs on a card, tap Same song, and they show as versions in Library.
- On another card I tap Not a version; after the next laptop run that group doesn't come back.
- On a 3-song card I untick one and tap Same song: only two get linked.
- With the laptop off, the row still opens and my taps go through when it's back on.

## Limits
- Suggestions only: nothing grouped without my tap. No auto-merge, no fingerprints on the phone.
- Out of scope: merge and split of existing families (4.6), the group view (4.7), BandLab.
- If it runs long, goal 3's split (untick) waits; goals 1-2 and the plain 2-button card ship first.

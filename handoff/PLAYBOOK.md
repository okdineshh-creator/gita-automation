# PLAYBOOK - BhagavadGita Chronicles Shorts (read first)

> **Newer rules:** `handoff/GROWTH_PLAN.md` (25 Dec 2026) replaces the style, slots and batch size below.

## Style rule (Dinesh, 22 Dec 2026)
Only the story style of s903 / s905 (Ashwatthama, Abhimanyu). Never the old cut-out style: it is archived on branch `archive/old-style`,
and s047-s051 are on hold.

## 3D Shorts (new, 22 Dec 2026)
Same look in real 3D, made by hand one at a time with `s3d/`. Everything is in `handoff/FABLE_5_2.md`. The daily 2D batch does not change.

## Who makes the Shorts
The daily Claude task "Gita daily: build 4 Shorts" (07:12 IST), branch `story-kit`, method `ga/docs/DAILY_BATCH.md`. Do not start a second
batch by hand for a day it covers. `sync-main` copies its work to `main`.
One extra Short from the cloud: Actions > produce > id s9NN, mode `test` (free) or `full` (voice credits, then queued by itself).

## Posting
- Slots 07:30, 13:00, 17:30, 20:00 IST. Videos are uploaded PRIVATE with publishAt, so YouTube publishes them itself.
- The daily task uploads with GitaFolder/tools/yt_up.py. `poster/yt_own.py` (Mac, every 5 min) is the safety net: it schedules approved +
  checked items from `queue/queue.json`, skips titles already on the channel, and moves to the next free slot if one is taken.
- Both use Dinesh's own Google sign-in (~/.gita_yt/token.json on the Mac, never printed). Do not upload through Composio: its shared quota
  runs out, and YouTube has deleted uploads made that way.
- Before giving slot times, look at `queue/posted.json` AND the channel's scheduled videos.

## Voice
Narrator dinesh2007 = XDHME09fRHRrwyhbMON6, model eleven_v4, one take per Short. 401 = bad key. 404 voice_not_found = key from another account.

## Save tokens
Read this file and DAILY_BATCH.md only. Print ids, status and times, never whole API responses. Never read build_s903.py whole. Edit several
files in one commit. Sonnet for watching and routine work, Opus for scripts, hooks and diagnosis.

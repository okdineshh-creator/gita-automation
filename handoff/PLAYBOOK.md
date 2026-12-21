# STYLE RULE (Dinesh, 22 Dec 2026) - READ FIRST
Every Short must be in the s903 / s905 style (Ashwatthama, Abhimanyu "He knew how to get in"): big outlined story characters, glowing eyes,
painted sky, epic story hook. NEVER make or post the old silhouette cut-out style.
s047-s051 are old style: on hold, do not render, queue or post them.
The GitHub produce.yml line below (build_sNNN.py + ga engine) makes the OLD style. Do not use it for new Shorts unless it has been moved to the new engine.
How new Shorts are made: the daily Claude task "Gita daily: build 4 Shorts" (07:12 IST) on branch story-kit, method ga/docs/DAILY_BATCH.md, model Short ga/tools/build_s905.py. Do not start a second batch by hand for a day it covers.
New-style finished Shorts that could not be uploaded: put the mp4 on branch media and add a queue item (approved + checked); poster/yt_own.py schedules it.

# PLAYBOOK - Gita Shorts production (read this first, skip rediscovery)

## Make Shorts
1. Episode needs script.json + tools/build_sNNN.py + tools/cues_sNNN.py. pick_next.py takes the next one by itself.
2. Dispatch produce.yml on main. One run = one Short, about 30-40 min. Next free slot is assigned automatically.
3. One run can wait behind the running one (a third dispatch replaces the waiting one). So: dispatch, dispatch again, then top up.
4. GitHub's cron is unreliable (3 runs on 21 Dec instead of 48). Do not count on it.

## Posting (fixed 22 Dec 2026)
- poster/yt_own.py on the Mac (launchd, every 5 min) uploads each checked queue item PRIVATE + publishAt with Dinesh's own Google sign-in. YouTube publishes it. The Mac only needs to be awake for a few minutes some time before the slot.
- It skips titles already on the channel and moves to the next free slot if one is taken. Log: ~/.gita-poster/poster.log
- Do not upload through Composio: shared daily quota runs out, and the Mac's old key was the wrong type.
- ALWAYS look at posted.json AND the channel's scheduled videos before giving slot times; other chats schedule there too (s906-s909).

## Pipeline behaviour (fixed 22 Dec 2026)
- A finished run starts the next one by itself until no built script is left. Pushing a new cues_sNNN.py also starts it, so push that file last.
- Failed voice stops the run at once. A Short is held only if a spoken line is really wrong or missing (score under 0.6).

## Voices (the ElevenLabs key must be from the account that has them)
- Narrator N: dinesh2007 = XDHME09fRHRrwyhbMON6 (since 22 Dec 2026). Old PiugkJEYUcLFTilZkV22 is not in this account.
- Krishna: m5qndnI7u4OAdXhH0Mr5 (library voice).
- Arjuna: 3Wxdd5OOkNks1q9m8yFK - NOT tested with this key; check before using it in a script.

## Check a run in one look (steps API, no log needed)
- "Voice and word check" about 4-6 s = voice FAILED even though it is green. Cancel, or 30 min of render is wasted. Real: about 90 s.
- Log is only downloadable after the job ends. grep "HTTP |TTS failed".
- 401 = bad key. 404 voice_not_found = key fine, wrong voice id or wrong account.

## Save tokens
- Read this file + the newest handoff only. Print only id/status/step times, never whole API responses.
- Put edits to several files in one commit from a script.
- Sonnet for watching and routine builds, Opus for scripts, hooks and diagnosis.

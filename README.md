# gita-automation

The engine behind the YouTube channel BhagavadGita Chronicles: animated Mahabharata and Gita story Shorts.

**Start here:** `handoff/GROWTH_PLAN.md` (goal, posting times, do and do not). **Current engine:** `tholu/` (leather shadow puppets).

**Earlier style:** big outlined characters with glowing eyes, painted skies, a story hook in line 1, one Gita verse at the end.
Model Shorts: `s903` (Ashwatthama) and `s905` (Abhimanyu).

| Where | What |
|---|---|
| `ga/docs/DAILY_BATCH.md` | How a Short is made. Read this first |
| `ga/docs/STORIES_DONE.md` | Stories already used. Never repeat one |
| `ga/tools/p25*.py`, `well25.py` | The drawing engine: characters, sets, light, camera |
| `ga/tools/build_s903.py` ... | One file per Short; new ones reuse the older ones' characters and sets |
| `ga/episodes/s9NN/` | Script, word timing and sound cues of each Short |
| `s3d/` | The new 3D engine and its first Short, `moon`. How to use it: `handoff/FABLE_5_2.md` |
| `queue/` | What is waiting (`queue.json`) and what is on YouTube (`posted.json`) |
| `poster/yt_own.py` | Runs on the Mac and schedules finished Shorts on YouTube |
| `handoff/PLAYBOOK.md` | Rules and known problems |

**Slots (IST):** 8:30 AM and 8:00 PM, two Shorts a day (since 25 Dec 2026).

**GitHub jobs:** `produce` builds one Short by hand (`test` is free, `full` uses voice credits). `sync-main` copies the daily batch from `story-kit` to `main`. `render3d` renders a 3D Short in slices (started by `s3d/render.sh`).

**Branches:** `main` (current), `story-kit` (daily batch works here), `media` (finished videos), `archive/old-style` (the retired first style).

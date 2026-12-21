# DAILY STATE (newest entry on top; every chat appends)

## 13 Dec 2026, 03:35 IST: system started
- Last video built: s903 "Krishna Didn't Kill Ashwatthama. He Did Something Worse." (62 s, cloned voice from VoiceStudio). Sent to Dinesh 12 Dec, NOT posted. His verdict on the picture and the cloned voice is still missing. Its media was not in git and the Drive search for it found nothing, so the final mp4 must be on the Mac (`~/GitaChannel/...`) or has to be rebuilt from `ga/episodes/s903` + `voice/s903` takes.
- Nothing has been posted on YouTube today (13 Dec). Dinesh posted manually in the pause.
- Next episode id: s904. Part A not started.
- Posting route (unverified today): `poster/yt_api.py` (token folder `~/.gita_yt` exists on the Mac, validity not tested), else YouTube Studio in Claude's built-in browser (worked 9 Dec).
- Slot: not fixed. Pick the best viewing slot in IST; Dinesh said one post a day.

## Open decisions (ask Dinesh once, in one batch)
1. Gate for Day 1: post s903 after his OK, or build s904 first? After Day 1, Claude posts without waiting if every automated check and Fable's review pass.
2. Old queue: `queue/queue.json` still holds old-format Shorts s034..s045 with slots through 15 Dec and `.github/workflows/post.yml` exists. He removed the old Shorts from YouTube himself. Stop the slot poster (so only the one new Short a day goes out), or leave Instagram running?
3. Instagram: "YouTube only" per today's message; the 11 Dec 16:01 rule kept scheduled Instagram posts going. Confirm YouTube only.

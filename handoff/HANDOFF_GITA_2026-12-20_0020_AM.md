# HANDOFF 2026-12-20 00:20 IST (new account, Opus advisor / Sonnet+Haiku workers)

## Done
- s046 (Gita 3.39, "One episode, but you're already on six?") built, voiced, approved. Dinesh posted it himself to Instagram. YouTube: NOT live (see below). posted.json says status posted, youtube manual. Never auto-post it again.
- Cloud engine works on GitHub Actions (render.yml, voice.yml, produce.yml). produce.yml runs every 30 min, zero tokens, but SKIPS until repo secret ELEVENLABS_API_KEY exists.
- Mac poster (poster/post.py, poster/mac/install.sh, mac_run.sh): built and mock-tested. Installs to ~/.gita-poster, key in Keychain, launchd every 5 min, no videos stored.
- variety_check.py, pick_next.py, align_takes.py, queue_add.py (skips posted, adds sha256).

## Open problems (in order)
1. YouTube via Composio: uploads are accepted, then YouTube deletes them seconds after processing (3 tests, also with byte-different file; same on 14/15 Dec). Fix = switch YouTube posting to Dinesh's OWN Google Cloud OAuth (as in yt_autopilot.py). Need: his Google Cloud project/OAuth client. Instagram via Composio not tested yet (account instagram_kruman-lane not connected).
2. Mac check fails: SSL CERTIFICATE_VERIFY_FAILED. Fix is pushed (certifi in post.py, cache-busted installer), but his Mac still ran the old post.py (no update log line either). Next: have him re-run the installer and read ~/.gita-poster/update.err and `grep -c certifi ~/.gita-poster/post.py`.
3. Add repo secret ELEVENLABS_API_KEY (same ElevenLabs account the Ultra Claude used). Then s047-s051 get voiced/rendered/queued by produce.yml.
4. Old Ultra nightly producer and its render workers still push to this repo (RUNLOG lines 2026-12-19 23:00). Dinesh must switch the old routine off.
5. Rotate the Composio key he pasted in chat (never reuse it).
6. Auto shot-planner not started (hand-written build_sNNN.py is ~300k Opus tokens per Short). Only s047-s051 built; scripts planned to s062.

## Rules
- Never ask for or type keys/passwords. Post only items with approved+checked and with his go-ahead. Max ~8 Shorts per UTC day.
- Slots IST: 07:30, 10:30, 13:00, 17:30, 20:00, 22:00.
- Style: short, simple words, end every reply with "N/M health".

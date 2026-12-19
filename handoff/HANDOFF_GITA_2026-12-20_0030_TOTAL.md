# TOTAL HANDOFF - BhagavadGita Chronicles automation
Written 2026-12-20 00:30 IST. For a NEW chat to continue. Read this whole file first, then act.

## 0. Who and how to talk
- User: Dinesh (also "Umar"). GitHub `okdineshh-creator`. Mac "Dineshs-MacBook-Air", user `dineshsalunke`. Timezone IST.
- Style: SHORT, simple words, no long paragraphs. He gets angry at excuses and long text. Do the work, then report in few lines.
- End EVERY reply with a health line like `73/27 health` (approx context used / left).
- He said: "Anything you need, I can give it." Ask him for connections/accounts, never for secrets in chat.
- Model roles he wants: Opus 5.5 = advisor/hard work; Sonnet 5.5 + Haiku 5.5 = workers; spend few tokens per 5-hour limit.

## 1. Goal
YouTube + Instagram channel **BhagavadGita Chronicles** (YouTube id `UCs1Nq_I62sP3B7MsMzjUE7A`, @bhagavadgitachronicles, ~408 subs). 2.5D animated Gita Shorts.
- Fully cloud-made. NOTHING stored on his Mac except briefly while posting. He has little disk space.
- 6 Shorts/day on fixed IST slots: 07:30, 10:30, 13:00, 17:30, 20:00, 22:00. Max ~8 per UTC day.
- Posting from his Mac automatically, ZERO AI tokens at post time.
- Variety: different scenes, actions, objects, characters so videos are not repetitive (needed for monetization).
- Approval model: he reviewed the first Short; after that automatic after QC.

## 2. Repo and engine
- Public repo `okdineshh-creator/gita-automation`. Local clone with push access in the old sandbox: `/home/claude/gita-automation` (may be gone in a new chat; re-clone with the GitHub connector via add_repo). Push: `git -c push.negotiate=true push origin HEAD:main`, usually after `git pull --rebase origin main`.
- Engine = "main v2". p25 (smoother, branch `preview-s900-s901`) is for LATER.
- Per Short: `script.json` -> `voice_first.py` (ElevenLabs eleven_v4, word timestamps) -> `verify_voice.py` -> hand-written `ga/tools/build_sNNN.py` -> `card_fix.py`, `short_shots.py` -> `cues_sNNN.py` -> `render2.py` (Skia, 1080x1920, 60fps) -> `finish_ep.sh` -> `qc_gate.py` -> `next_slot.py` -> `queue_add.py` (pushes mp4 to branch `media`, adds entry to `queue/queue.json`).
- Needs Python 3.12 (compiled pyc), skia-python, ffmpeg. `ga/tools/setup_session.sh` builds `.venv` with uv.
- Episodes live in `ga/episodes/sNNN/`. Built episodes: s001..s051 (s046 done+posted; s047-s051 built, voice pending). Scripts planned to s062 (SERIES_PLAN).
- GitHub Actions: `.github/workflows/voice.yml`, `render.yml` (mode "test" works), `produce.yml` (cron 17,47 * * * *, zero-token: pick_next -> voice -> build -> render -> QC -> variety_check -> queue; skips quietly if secret `ELEVENLABS_API_KEY` missing; held items are not posted), `post.yml` (dormant; Mac is the poster).
- Helper scripts: `ga/tools/pick_next.py`, `variety_check.py` (`--suggest` shows what to change; fails on repeated opening set/idea object/guest cast), `align_takes.py` (Whisper alignment for takes made via connector), `queue_add.py` (skips posted ids, adds sha256).
- Variety audit (50 eps): sets: cosmic in all 50, dwaraka 23, forest_ashram 21, forest_clearing 20, palace_night 20, battlefield 19, gold_army 18, seaside_army 18, bedchamber 13, split 11. Characters by shots: arjuna 983, krishna 331, dhrishtadyumna 83, bhishma 29, sanjaya 23, duryodhana 21, drona 21, dog 5. New scenes/props need new art.
- Biggest token sink: hand-written build_sNNN.py (~300k Opus tokens per Short). PROMISED, NOT STARTED: automatic shot-planner (script/storyboard -> shots).

## 3. Today's Short s046 (Gita 3.39, desire like fire)
- Title: `One episode, but you're already on six?`
- Files in `ga/episodes/s046/`: `out/s046.mp4` (540x960 preview, 56 s, voice inside), `out/s046_voice.mp4` (re-encoded audio), `meta.json` (title, description, tags, ig_caption), `stills.jpg`, `voice.wav`.
- Dinesh posted it to Instagram himself. YouTube: it is NOT live. He was told to upload by hand with `s046_voice.mp4` + meta.json text. Ask him if it is up now.
- `queue/posted.json` has s046 as posted/manual. NEVER auto-post s046 again.
- He once complained "where is the voiceover": the file does have audio (mean -16 dB). Likely his preview played muted. Unresolved; asked which player he used.

## 4. Accounts and connections
- Composio (in the old chat): YouTube connected account `youtube_buriti-kayo` ACTIVE (channel verified). Instagram `instagram_kruman-lane` NOT connected yet (he will connect later; IG user id `28691924473843088`).
- **YouTube via Composio is BROKEN**: uploads succeed, then YouTube deletes the video seconds after processing. Tested 3 times (public, private, byte-different copy). Same "Deleted video" entries on 14 and 15 Dec. File itself intact (hashes match). Conclusion: Composio's shared Google app is rejected. Fix = YouTube posting through Dinesh's OWN Google Cloud OAuth client (like his old `yt_autopilot.py`). Needs: his Google Cloud project + OAuth client (Desktop), YouTube Data API v3 enabled, consent screen set to production or himself as test user. Not done yet.
- Instagram via Composio: untested. Tools: INSTAGRAM_POST_IG_USER_MEDIA (video_url), INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH.
- ElevenLabs: plan has 40,000 credits. ~760 credits per Short at API price (~380 via connector). He says 40,000 lasted 2 weeks for his Ultra routine, so no upgrade for now. The API key MUST come from the SAME ElevenLabs account the Ultra Claude used (has "Best Dinesh" narrator). Script voice IDs: narrator `PiugkJEYUcLFTilZkV22`, krishna `m5qndnI7u4OAdXhH0Mr5`, arjuna `3Wxdd5OOkNks1q9m8yFK`. The connector account in the old chat is a different one.
- GitHub repo secret `ELEVENLABS_API_KEY`: NOT added yet. Add at github.com/okdineshh-creator/gita-automation/settings/secrets/actions. Until then produce.yml does nothing.
- Security: he pasted a Composio key (starts "ck_") in chat. It was NOT used. It must be rotated. Never accept or type keys/passwords. He enters keys only in his own Terminal / GitHub settings. Never commit key files.

## 5. Mac poster (no tokens, nothing stored)
- Files: `poster/post.py`, `poster/mac/install.sh`, `poster/mac/mac_run.sh`, `poster/mac/README.txt`.
- Installs to `~/.gita-poster` (venv, state, config.env), Composio key in macOS Keychain (service `gita-composio`), launchd agent `com.gita.poster` every 300 s, log `~/.gita-poster/poster.log`. Streams video in memory, no local file. Only posts queue items with `approved: true` AND `checked: true`. YouTube: private + publishAt before slot, public at slot. IG container up to 3 h before slot. Catches up to 6 h late. Mac must be awake.
- Install command (he runs it in Terminal):
  `bash -c "$(curl -fsSL "https://raw.githubusercontent.com/okdineshh-creator/gita-automation/main/poster/mac/install.sh?t=$(date +%s)")"`
- Check without posting: `~/.gita-poster/mac_run.sh --dry-run`. Good = a YouTube channel line "BhagavadGita Chronicles" and `done, failures: 0`.
- **Current problem**: dry-run fails with `ssl.SSLCertVerificationError` (python.org Python 3.14 on his Mac has no CA certs). Fix pushed in `post.py` (certifi context, commit 277618e) and installer made cache-proof (5f15ce8). But his last run STILL showed the OLD post.py (traceback shows `urlopen(req, timeout=60)` without context, and no "post.py updated" line from mac_run.sh). So the Mac has stale `post.py`/`mac_run.sh`. Next steps: have him run
  `grep -c certifi ~/.gita-poster/post.py; cat ~/.gita-poster/update.err; head -12 ~/.gita-poster/mac_run.sh`
  and send the output. Possible causes: installer curl got a cached/old copy, `set -e` stopped, or an old mac_run.sh ran. If needed: `curl -fsSL "https://raw.githubusercontent.com/okdineshh-creator/gita-automation/main/poster/post.py?t=$RANDOM" -o ~/.gita-poster/post.py` and same for `mac/mac_run.sh`. Also consider making mac_run.sh force `SSL_CERT_FILE` from certifi before python starts.
- Composio SDK 0.35.1 needs Python >= 3.11; installer uses uv to get 3.12 if needed.
- Even once the check passes, YouTube posting will hit the deletion problem above until the own-OAuth fix is done.

## 6. Conflict to remove
- The OLD "nightly producer" and render workers from his Ultra account still push to this repo (author `gita-engine`; RUNLOG lines at 2026-12-19 23:00-23:01 IST). They built s046-s051 with a different s046 script and added `ga/jobs/voice.txt`. I kept MY s046 and left s047-s051 as they are. Dinesh must turn the old routine off or they will clash.

## 7. TODO, in order
1. Fix Mac check (see section 5) so `--dry-run` passes.
2. YouTube posting with his own Google OAuth (replace Composio YouTube step; keep Composio for Instagram). Test with a PRIVATE upload and check it survives 60 s.
3. He adds `ELEVENLABS_API_KEY` repo secret -> produce.yml voices/renders/queues s047-s051 (~1 day of content). Watch `handoff/RUNLOG.md`.
4. He connects Instagram in Composio; re-run installer with `INSTAGRAM=1` (set `CA_INSTAGRAM` if the account id differs).
5. He switches off the old Ultra routine; rotate the exposed Composio key.
6. Build the automatic shot-planner so new Shorts need no hand-written build files; plan scripts beyond s062; use `variety_check.py --suggest` to brief new episodes (dog/sanjaya guests, new sets, new objects).
7. Later: p25 smoother animation, new characters/scenes art.
8. Confirm the 22:00 IST etc. slots with `next_slot.py` once the first queue exists; first automated post needs his go-ahead.

## 8. Rules for the next chat
- Posting/uploading needs his explicit go-ahead each time; he said "you upload it" for s046 so that one was allowed. Do not repost anything with status posted.
- Never enter passwords/keys. Never print or store keys. Never commit `*.key` or `elevenlabs*`.
- Use Composio tools only through the connector; verify uploads by listing the channel afterwards (do not trust "uploaded").
- Keep replies short. Health line at the end of every reply.

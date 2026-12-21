# RUNLOG (newest last)
- 2026-12-07 night: main chat built s002-s020 and rendered them in its own container; s002-s005 queued first.
- 2026-12-08 producer: built s021-s026 (slots Fri 11 Dec 10:30-22:00 + Sat 12 Dec 07:30); verse cards verified (s026 English comma fixed); sources + voice.wav pushed, not rendered.
  Weak spots to watch in render: s024 green drops wash toward yellow on gold sets; s026 red bundle faint in wide shots; s023 spark round not jagged; s025 trembling hand unconfirmed.
  Engine limits hit: no both-arms-raised (s021), no sit-down move (s025), additive light only (s024).
- 2026-12-08 producer (20:13 IST run): Fable appended s027-s038 to SERIES_PLAN; built s027-s032 (slots Sat 12 Dec 10:30 -> Sun 13 Dec 07:30); verse cards verified (s027 English "Reason" capitalised); sources + voice.wav pushed, not rendered.
  Weak spots to watch in render: s027 vine faint in close-ups; s028 gusts only visible low over dark army band; s029 dog's star small/fixed coords; s030 needle swing is stepped, not smooth; s032 is 59.2 s (over 58 target) and band smaller than set sun.
  Engine limits hit: no mid-shot turn (s028), no glint rotation (s030); s032 blanket band worked; s037 pulse-rings still unproven.
- 2026-12-08 worker3: s019 2026-12-10T22:00 queued (all checks pass)
- 2026-12-08 worker3: s022 2026-12-11T13:00 queued (all checks pass)
- 2026-12-08 worker3: s025 2026-12-11T22:00 queued (all checks pass)
- 2026-12-08 worker3: s028 2026-12-12T13:00 queued (all checks pass; loop_diff 13.05 noted)
- 2026-12-08 worker3: s031 2026-12-12T22:00 queued (all checks pass)
- 2026-12-08T20:23:17Z worker2: s018 slot 2026-12-10T20:00 queued (checked: frames ok, no pops, <95MB, ~-15 LUFS, sheet ok)
- 2026-12-08T20:23:17Z worker2: s021 slot 2026-12-11T10:30 queued (checked: frames ok, no pops, <95MB, ~-15 LUFS, sheet ok)
- 2026-12-08T20:23:17Z worker2: s024 slot 2026-12-11T20:00 queued (checked: frames ok, no pops, <95MB, ~-15 LUFS, sheet ok)
- 2026-12-08T20:23:17Z worker2: s027 slot 2026-12-12T10:30 queued (checked: frames ok, no pops, <95MB, ~-15 LUFS, sheet ok)
- 2026-12-08T20:23:17Z worker2: s030 slot 2026-12-12T20:00 queued (checked: frames ok, no pops, <95MB, ~-15 LUFS, sheet ok)
2026-12-08 worker1 s017 slot=2026-12-10T17:30 queued (all checks pass)
2026-12-08 worker1 s020 slot=2026-12-11T07:30 queued (all checks pass)
2026-12-08 worker1 s023 slot=2026-12-11T17:30 queued (all checks pass)
2026-12-08 worker1 s026 slot=2026-12-12T07:30 queued (all checks pass)
2026-12-08 worker1 s029 slot=2026-12-12T17:30 queued (all checks pass)
2026-12-08 worker1 s032 slot=2026-12-13T07:30 queued (all checks pass)
- 2026-12-09 main chat (Mac): s033 = first ENGLISH Short (Dinesh (English) voice, hook 81, Whisper check pass, Fable SHIP); rendered on the Mac in 6 min, queued 13 Dec 10:30. Recipe switched to English; producer + workers re-enabled.
- 2026-12-09 producer (cloud): built s034-s039 (English), hooks 87/87/84.4/84.4/84.4/100, voice_check all clean, verse cards verified OK; Fable added rows s039-s050 to SERIES_PLAN and 6 notes to BUILDER_BRIEF.
- Wrong: verify_voice.py crashes in a fresh venv (faster-whisper 1.2.1 vs av 19: 'metadata_errors'); one builder pinned av<16 in .venv, others used wrappers -> setup_session.sh should pin "av<16". Parallel large-Whisper checks OOM on 7 GB.
- Minor: s034/s036 run 47.7 s (just under 48 s target); s036 card ~7.3 s may need card_fix.py; idea-objects weak against gold_army/seaside suns.
- 2026-12-09 20:50 IST main chat: setup_session.sh now pins "av<16" (fixes the verify_voice crash with faster-whisper 1.2.1 that tonight's producer reported; resolves to av 15.1.0).
- 2026-12-09 22:10 IST main chat: YouTube posting restored through YouTube Studio in Claude's built-in browser. s003 public; s004-s022 scheduled natively (9-11 Dec). See handoff/HANDOFF_GITA_2026-12-09_2210_YOUTUBE_STUDIO.md.
- 2026-12-09 worker3: s036 slot 2026-12-13T20:00 queued (checks pass)
- 2026-12-09 worker3: s039 slot 2026-12-14T10:30 queued (checks pass, pop 8.1 ok)
- 2026-12-09 worker1: s034 slot 2026-12-13T13:00 queued (checked, all pass); s037 slot 2026-12-13T22:00 queued (checked, all pass)
- 2026-12-09 worker2: s035 slot 2026-12-13T17:30 queued (checks pass); s038 slot 2026-12-14T07:30 queued (checks pass)
- 2026-12-10 20:45 IST nightly producer: built s041, s043, s045 (READY, verse cards verified, pushed 3c17ddb). s040, s042, s044 NOT READY: ElevenLabs quota exhausted (9 credits left) mid-voice. Scripts/shots/cues committed; s040 l01-l04 and s044 l01-l09 takes committed, s042 has no takes.
- To resume s040/s042/s044 after credits top up: from ga/, `voice_first.py episodes/<id>` (records only missing lines), then the builder's remaining steps (s044 lists them in episodes/s044/VOICE_PENDING). Next nightly N-rule (highest READY+1) will skip these three: build them first.
- Notes: s041 l05 and s043 l03 kept original takes despite Whisper mishearing ("Arjun", "pain"); their takes were rebuilt from voice.wav, so don't rerun voice_first.py on s041/s043.
2026-12-10 worker3: s045 slot 2026-12-15T10:30 queued (checked: frames 3326/3326, no black/pops, 55MB, -14.7 LUFS)
- 2026-12-10 worker2: s043 slot 2026-12-14T22:00 queued (checked: 3030/3030 frames, no black/pops, 52MB, -15.3 LUFS)
- 2026-12-10 worker1: s041 slot 2026-12-14T17:30 queued (checked: frames 3336/3336, no pops, 54.5MB, -15.1 LUFS)
- 2026-12-11 10:35 IST: YouTube key in progress. Device-code sign-in built (poster/yt_api.py device-start/device-finish), waiting for Dinesh's Allow click. s005-s020 confirmed public. See handoff/HANDOFF_GITA_2026-12-11_1035_YT_KEY.md
- 2026-12-11 12:10 IST: s023 (17:30), s024 (20:00), s025 (22:00) scheduled on YouTube through Studio; checked in the Shorts list (Scheduled). Key still waits for Dinesh's Allow click.
- 2026-12-11 12:10 IST: s026-s037 scheduled on YouTube through Studio for 12 and 13 Dec (six a day, normal slots); all 15 of today's uploads checked as Scheduled in Studio. Key sign-in still open.
- 2026-12-11 12:30 IST: CORRECTION. s023-s037 were uploaded and scheduled in Studio by mistake (Dinesh had said in another chat: no posting until he approves a preview). All 15 set back to Private, no publish time, nothing deleted; checked in Studio. s022 (13:00) left as scheduled on 9 Dec.
- 2026-12-11 20:20 IST nightly producer: built NOTHING. ElevenLabs quota still exhausted (6 credits left of 40000; a 55-char test was refused), so no voice is possible; s040/s042/s044 also still wait for voice.
- Also: the 14:25 TOTAL handoff makes p25 animation + old-look cast binding for every new Short and says fix the cast (Krishna jaw, thin bodies) first; plan/BUILDER_BRIEF.md still describes the old engine and the p25 tools live only on branch preview-s900-s901. Nightly builds should stay off until the brief is updated to p25 and credits are topped up.
- Next ids when resumed: s040, s042, s044 (voice only), then s046+.
- 2026-12-11T17:30Z worker2: no unrendered READY episodes for slot 2 after 100 min (all 40 READY already on media); nothing rendered
- 2026-12-11 17:31Z render worker 1: no unrendered READY episodes after 100 min wait; nothing rendered.
- 2026-12-11 17:36Z render worker 3: no unrendered READY episodes for position 3,6,9.. after 100 min wait; nothing rendered
- 2026-12-12 20:13 IST nightly producer: built NOTHING (ids s046-s051 not started).
- Reason: plan/BUILDER_BRIEF.md on main still has no p25 engine (last change 10 Dec), and the 11 Dec 14:25 TOTAL handoff binds: p25 + old-look cast only, verify real YouTube status first, fix cast (Krishna jaw, thin bodies) before building. ElevenLabs credits not re-checked.
- To resume: update the brief to p25 (merge preview-s900-s901 tools), fix the cast, top up ElevenLabs; next ids s040/s042/s044 (voice only), then s046+.
- 2026-12-12 render worker 1: no unrendered READY episodes for my slots after 100 min wait; nothing rendered.
- 2026-12-12 17:34Z render worker 2: no unrendered READY episode for my slot after 100 min wait; nothing rendered.
- 2026-12-12T17:38Z render worker 3/3: no unrendered READY episodes at my positions (3,6,9…) after 100 min wait; nothing rendered.
- 2026-12-13 20:20 IST nightly producer: built NOTHING (ids s046-s051 not started; SERIES_PLAN also lacks a s051 row).
- Reason unchanged for the 3rd night: plan/BUILDER_BRIEF.md (last change 10 Dec) still describes the old engine, while Dinesh's 11 Dec decision is p25 animation + old-look cast "only from now", with the cast fixes (Krishna jaw, thin bodies, guests) first. ElevenLabs credits not re-checked.
- To resume: merge the p25 tools from preview-s900-s901 into main, fix the cast, rewrite the brief for p25, top up ElevenLabs; next ids s040/s042/s044 (voice only), then s046+.
- 2026-12-13 22:58 UTC render worker 1: no unrendered READY episodes after 100 min wait; nothing rendered.
- 2026-12-13T17:36Z render worker 2: no READY unrendered episode at my positions (2,5,8...) after 100 min wait; nothing rendered
- 2026-12-13 23:13 IST render worker 3: no unrendered READY episodes for me after 100 min wait (all READY s002–s045 already on media); nothing rendered.
- 2026-12-14 20:15 IST nightly producer: built NOTHING (s046-s051 not started), 4th night running.
- Reason: Dinesh's 13 Dec 03:35 system (handoff/DAILY_SHORT_SYSTEM.md on branch preview-s900-s901) replaces this run: ONE Short a day in two chats on the p25 kit, voice from VoiceStudio on his Mac, ElevenLabs out of credits, never Higgsfield. This 6-a-day ElevenLabs job contradicts it; BUILDER_BRIEF.md is still the old engine (last change 10 Dec). Also s040/s042/s044 still have no READY.
- Fix: Dinesh to pause or delete this nightly scheduled task (and the 3 render workers), or rewrite it for the one-Short p25 system.
- 2026-12-14 22:58 IST render worker 2: no unrendered READY episodes after 100 min of polling; nothing rendered.
- 2026-12-14 23:00 IST render worker 3: no unrendered READY episodes after 100 min wait (nightly producer built nothing; all READY already on media); nothing rendered.
- 2026-12-14 23:04 IST render worker 1: no unrendered READY episodes after 100 min wait (s043-s045 already on media; s040/s042/s044 no READY); rendered nothing.
- 2026-12-15 20:15 IST nightly producer: built NOTHING (s046-s051 not started), 5th night running.
- Reason unchanged: handoff/DAILY_SHORT_SYSTEM.md (13 Dec, branch preview-s900-s901) says one Short a day on p25, voice from VoiceStudio, and lists any ElevenLabs asset as a blocker; this task's 6-a-day ElevenLabs build contradicts it, and BUILDER_BRIEF.md is still the old engine (last change 10 Dec).
- Fix: Dinesh to pause/delete this nightly scheduled task and the 3 render workers, or rewrite it for the one-Short p25 system.
- 2026-12-15 23:00 IST render worker 1: no unrendered READY episodes after 100 min of polling (all 40 READY already on media; producer built nothing tonight). Nothing rendered.
- 2026-12-15T17:33Z render worker 3: no unrendered READY episodes at positions 3,6,9… after 100 min wait; nothing rendered
- 2026-12-15 render worker 2: no unrendered READY episodes for position 2,5,8… after 100 min wait; nothing rendered.
- 2026-12-16 20:15 IST nightly producer: built NOTHING (s046-s051 not started), 6th night running.
- Reason: elevenlabs.key is not in the borrowedlight41 Drive (FIND_FILE "name = 'elevenlabs.key' and trashed = false" returned 0 files), so voice_first.py cannot run and no Short can be timed or built; ElevenLabs was also reported out of credits on 12 Dec, and handoff/DAILY_SHORT_SYSTEM.md (13 Dec, branch preview-s900-s901) still bans ElevenLabs assets.
- Fix: Dinesh to put a working, funded elevenlabs.key back in borrowedlight41 Drive and confirm this 6-a-day ElevenLabs job overrides the 13 Dec one-Short VoiceStudio system, or pause this task and the 3 render workers.
- 2026-12-16 render worker 2: no unrendered READY episodes for me after 100 min wait (all READY ids s001-s045 already on media); nothing rendered.
- 2026-12-16 23:03 IST render worker 1: no work — no unrendered READY episode after 100 min of polling (s041/s043/s045 already on media; producer built nothing tonight). Nothing rendered or queued.
- 2026-12-16 23:10 IST render worker 3: nothing to render after 100 min (all 40 READY episodes already on media; producer still blocked).
- 2026-12-17 20:15 IST nightly producer: built NOTHING (s046-s051 not started), 7th night running.
- Reason: elevenlabs.key still not in the borrowedlight41 Drive (FIND_FILE "name = 'elevenlabs.key' and trashed = false" on googledrive_primus-buran returned 0 files); a wider search in the okdineshh Drive was blocked by the session's permission check. Without the key voice_first.py cannot run, so no Short can be timed or built. Also: SERIES_PLAN has no s051 row yet; BUILDER_BRIEF is still the pre-p25 engine (last change 11 Dec).
- Fix: Dinesh to upload a funded elevenlabs.key to borrowedlight41 Drive (any folder, exact name elevenlabs.key); next run then builds s046-s051.
- 2026-12-17 render worker 1: no unrendered READY episodes after 100 min wait (41 already on media); nothing rendered.
- 2026-12-17 render worker 3: no unrendered READY episodes for position 3,6,9.. after 100 min wait; nothing rendered
- 2026-12-17 22:58 UTC render worker 2: no unrendered READY episodes after 100 min wait (40 READY, all on media); nothing rendered.
- 2026-12-18 12:22 IST: s904 "Why Did Krishna Break His Own Promise?" Part A done on branch preview-s900-s901 (script, p25 build, check failing 0, meta.json). NOT voiced or posted: Dinesh's Mac offline in Desktop Commander all night (last seen ~104 h ago), so VoiceStudio unreachable. Resume Part B when the Mac is online.
- 2026-12-18 20:15 IST nightly producer: built NOTHING (s046-s051 not started), 8th night running.
- Reason: elevenlabs.key still not in the borrowedlight41 Drive (FIND_FILE "name = 'elevenlabs.key' and trashed = false" on googledrive_primus-buran returned 0 files) and no local key, so voice_first.py cannot run. Also unchanged: SERIES_PLAN has no s051 row; BUILDER_BRIEF is pre-p25; s904 on preview-s900-s901 is waiting for the Mac (VoiceStudio).
- Fix: Dinesh to upload a funded elevenlabs.key to borrowedlight41 Drive (exact name), or pause this task and the 3 render workers if the one-Short p25 system replaces it.
- 2026-12-18 22:55 UTC render worker 1: no unrendered READY episodes for my slots after 100 min of polling; nothing rendered.
- 2026-12-18 23:00 UTC render worker 2: no unrendered READY episodes for me after 100 min wait; nothing rendered.
- 2026-12-18 render worker 3: no unrendered READY episodes after 100 min wait (s041/s043/s045 already on media; producer blocked); nothing rendered.
- 2026-12-19 20:15 IST nightly producer: built s046-s051 (scripts with hooks >= 81, verse cards verified, 22-23 shots each, cues, meta); SERIES_PLAN extended with s051-s062 (Fable). All six are VOICE_PENDING, not READY: timing is a draft.
- Wrong: elevenlabs.key still not in borrowedlight41 Drive, and the new cloud voice workflow failed with MISSING SECRET ELEVENLABS_API_KEY (repo secret not set). s050 moved off the plan's three sun sets (fog-ball vanished in the sun) to bedchamber/forest_clearing/palace_night/cosmic.
- Fix: Dinesh to add repo secret ELEVENLABS_API_KEY (funded), then write "s046" to ga/jobs/voice.txt (one id at a time); after each voice, rerun build_sNNN.py, short_shots.py, cues_sNNN.py, rm VOICE_PENDING, touch READY.
- 2026-12-19 17:27Z render worker 1: no unrendered READY episodes for this worker after 100 min wait; stopped.
- 2026-12-19 23:00 UTC render worker 2: no unrendered READY episodes for me after 100 min wait; nothing rendered.
- 2026-12-19 23:01 IST render worker 3: no unrendered READY episode at position 3/6/9 after 100 min (all 40 READY already on media; s046-s051 still VOICE_PENDING). Nothing rendered.
- 2026-12-20 20:15 IST nightly producer: built NOTHING new. N by READY rule = s046, but s046 is posted (manual) and s047-s051 are already built (VOICE_PENDING); rebuilding would overwrite them, and more unvoiced drafts add no value.
- Wrong: elevenlabs.key still not in borrowedlight41 Drive (0 files). Repo secret ELEVENLABS_API_KEY now exists but holds the key ID, not the key: produce.yml voice.log says "API key ID used as API key - keys start with sk_".
- Fix: Dinesh to replace secret ELEVENLABS_API_KEY with the full sk_... key (same ElevenLabs account as "Best Dinesh"); produce.yml then voices s047-s051. Also decide if this old nightly routine should be switched off (new chat's handoff asks for that).
- 2026-12-20T17:31Z render worker 1: no unrendered READY episodes after 100 min wait; nothing rendered
- 2026-12-20 23:05 render worker 2: no unrendered READY episodes for me after 100 min wait (all READY already on media) — nothing rendered
- 2026-12-20 23:19 render worker 3: no unrendered READY episodes after 100 min wait (all READY ids already on media); nothing rendered
- 2026-12-21 17:34Z render worker 2: no unrendered READY episodes for me after 100 min wait (all 40 READY already on media); nothing rendered.

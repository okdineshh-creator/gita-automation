# active-memory handoff: BhagavadGita Chronicles (Dinesh's Gita channel)

**Handoff #1** · 2026-12-09 · Lineage: #1 (2026-12-09): 2.5D Shorts s002-s020 rendered and queued; Instagram auto-posting works; YouTube via Composio found broken (uploads hidden); moving YouTube to Dinesh's own Google project like Umar's, blocked on 2-Step Verification.

## ENGLISH RECIPE OVERRIDE (Dinesh approved 9 Dec 2026, 15:10 IST) — read this first, it beats anything below
- From s033 every Short is in ENGLISH: narrator = "Dinesh (English)" `PiugkJEYUcLFTilZkV22`, Krishna/Arjuna speak English in their usual voices. Ignore "Hindi voice" in your own task prompt.
- PRODUCER: follow plan/PRODUCER_PROMPT.md (steps 1-9). It replaces your built-in steps; in particular do step 5 (voice_check gate) and step 7 (Fable reviewer appends notes to plan/BUILDER_BRIEF.md) every night.
- BUILDERS: plan/BUILDER_BRIEF.md steps 1-2 are the English rules (hook >= 80 with tools/hookscore.py, at most 8 spoken words; tools/verify_voice.py must pass; never re-record lines that passed: ElevenLabs credits are limited, ~350 per Short).
- Reference Short: s033 (script, build_s033.py, cues_s033.py), Fable verdict SHIP. Queued for 13 Dec 10:30 IST.

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: None active. If the user types /amcodeword, start every reply with the phrase they choose (default "Yes Boss!")
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** Run Dinesh's YouTube + Instagram channel "BhagavadGita Chronicles" fully automated: 6 new 2.5D Shorts a day (recipe v2), posted to YouTube and Instagram in parallel at fixed IST slots.
- **Done looks like:** Every Short appears publicly on BOTH YouTube and Instagram at its slot, with no manual work from Dinesh.
- **Why it matters / context:** Dinesh wants 1,000 subscribers before February 2027; views had dropped (~200 → 25).

## 2. About the user (as relevant to this work)
- Dinesh, using his friend Umar's Claude account. Address him as **Dinesh**, in **English** only.
- Owns the channel; MacBook Air M4 (device "dineshs-macbook-air-local"), linked to this chat through the Claude desktop app. On 9 Dec he said he will keep the laptop on the whole day from now on.
- Not technical; needs click-by-click steps with exact on-screen locations.
- Umar runs a similar channel, Sunset Surahs (Quran Shorts). Dinesh compares results with it.

## 3. Style & communication
- **Language:** English replies only (no Hindi/Hinglish), even if Dinesh writes that way.
- **Tone:** direct, plain, no fluff, honest about failures.
- **Reply length:** short; status updates 1-4 lines (what's done / what's running / what's next / what he must do).
- **Formatting:** short bullets; numbered click-by-click steps for anything he must do; end every reply with "Health: N%".
- **Working style:** do the work, don't ask permission for routine steps ("I approve everything"); ask only for things only he can do (logins, passkeys, 2SV).
- **Avoid:** stating unverified things as fact; repeating long recaps; per-video approval asks.

## 4. Hard rules (word for word)
1. "I don't want the old style animation, not the 3D, not the 2D. I want the 2.5D" — never post old-style videos anywhere.
2. "ok just post all these videos dont wait for my approval acording to time"
3. Posting slots IST, 6/day: 07:30, 10:30, 13:00, 17:30, 20:00, 22:00; YouTube + Instagram in parallel.
4. Titles/descriptions carry no verse numbers.
5. Never invent dialogue for Krishna or Arjuna.
6. Never commit or print the ElevenLabs key (`*.key` stays out of git).
7. Never delete anything Dinesh hasn't asked to delete.
8. Never use Composio accounts `github_fated-unfact` or `googledrive_claval-rectus` (Umar's).
9. Use ElevenLabs audio tags (e.g. [sighs], [laughs], [warmly]) in scripts so voices sound human.
10. Optimise every Short for lowest credits/tokens.
11. "Do not start from scratch. Just add a single file or single engine into that" (9 Dec, about the YouTube poster).

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Reported s002/s003 as posted on YouTube (API returned video ids) | They never appeared on the channel; verify visibility, not just the upload response |
| 2 | Marked s004-s007 as "Dinesh uploads YouTube by hand" (a note from another session) | "nah i didnt upload them only 1 short that was about watching phone that one was posted maually" |
| 3 | Planned a cloud-only poster without the laptop | He will keep the laptop on all day; copy Umar's method, add one file, don't rebuild |

## 6. Decisions
| Decision | Why |
|---|---|
| Only 2.5D recipe-v2 Shorts from 8 Dec 07:30 | user's call |
| YouTube to be uploaded through Dinesh's OWN Google Cloud project + OAuth (like Umar's "Sunset Surahs Poster") | Composio's shared YouTube app produces hidden uploads |
| Plan: one new file in repo (poster/yt_upload.py + workflow step, refresh token as GitHub secret); Mac as fallback runner | "add a single file"; laptop on all day |
| Instagram stays on Composio slot-poster tasks | works |
| Composio YouTube uploads held for s004+ (posted.json markers) | stop creating hidden uploads |

## 7. Changed / rejected
- Composio YOUTUBE_UPLOAD_VIDEO for YouTube → own Google project (uploads hidden by YouTube)
- Uploading via YouTube Studio in the built-in browser → own-project API poster (Dinesh's choice changed 9 Dec)
- ❌ Public GitHub repo render farm (blocked: would expose engine code)
- ❌ A new "YouTube catch-up" scheduled task (creation was refused by the safety check)
- ❌ Google Drive for posting (Composio Drive upload limit 5 MB)

## 8. Data & facts (exact)
- Channel: BhagavadGita Chronicles, channel id `UCs1Nq_I62sP3B7MsMzjUE7A`, owner Google account `studio.dineshsalunke@gmail.com`.
- Instagram: @bhagavadgitachronicles, ig_user_id `28691924473843088`.
- Composio accounts: GitHub `github_betta-jog` (okdineshh-creator); YouTube `youtube_agname-didna`.
- Repo: private `okdineshh-creator/gita-automation`; videos on branch `media` at `posts/sNNN_post.mp4`; queue `queue/queue.json`, log `queue/posted.json` on `main`.
- Slot posters (Claude scheduled tasks, prompt = plan/POST_TASK_PROMPT.md): `trig_01G3n4J3whapPfjtcuQdLG9q` (07:31, 10:31, 17:31 IST) and `trig_011ConwuqEPpR3y9yyvcTWDS` (13:01, 20:01, 22:01 IST).
- Voices (ElevenLabs eleven_v4, Hindi): narrator `16djhwzCdIfFg98S0yiK`, Arjuna `3Wxdd5OOkNks1q9m8yFK`, Krishna `m5qndnI7u4OAdXhH0Mr5`. Key: `[secret removed: re-enter it]` (stored as elevenlabs.key in Drive borrowedlight41 → GitaChannel/reports).

| Short | Slot IST | YouTube | Instagram |
|---|---|---|---|
| s001 (2 AM mind) | 7 Dec | oThX5IbXtZU (public, manual) | — |
| s002 phone/studying | 8 Dec 07:30 | A5tn3SqRfGU public (Dinesh manual); API upload Kq8OG0ZpSjc hidden | reel/Dgq5f2CxwVl |
| s003 friend's salary | 8 Dec 10:30 | API upload 7ivylRBhkXA hidden; file sent to Dinesh | reel/DgrNThEB931 |
| s004 got everything, still empty | 8 Dec 13:00 | not on YouTube; file sent to Dinesh | reel/Dgre1ytMkgV |
| s005 one angry sentence | 8 Dec 17:30 | not on YouTube; file sent to Dinesh | reel/Dgr9ZpghjCs |
| s006-s020 | 8 Dec 20:00 → 6/day | held (marker YT_PENDING_OWN_PROJECT / MANUAL_BY_DINESH) | posts at slot |

- Composio YouTube errors seen: 429 quotaExceeded "Video Uploads per day"; list/proxy calls 403 quotaExceeded earlier; on 9 Dec `/videos` list returned no items for both API uploads while `/search?forMine` still listed them.

## 9. People, terms & names
- **People:** Dinesh: channel owner, gives orders. Umar: account owner; his Sunset Surahs channel posts via a local poster.py on his Windows laptop using his own Google project "Sunset Surahs Poster" (Desktop OAuth client, published).
- **Terms:** "recipe v2" = 2.5D puppet-engine Short recipe; "slot poster" = scheduled task that posts the queue item due now; "council" = multi-view review skill; "Fable 5.2 is the boss" = Fable as advisor/decider.
- **Names in use:** sNNN episode ids; tools in ga/tools: build_sNNN.py, render2.py, fx.py, voice_first.py, card_fix.py, finish_ep.sh, render_queue2.sh, ship_loop.py, queue_add.py, slot_of.py, resume.sh.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| Shorts s002-s016 | rendered, checked, queued | repo media branch | |
| s017-s020 | rendering (cloud container, render_queue2 + ship_loop) | /home/claude/gita/src/ga | auto-queued by ship_loop when DONE; container restarts kill jobs → run tools/resume.sh |
| Instagram posting | working | slot-poster tasks | |
| YouTube posting | BROKEN via Composio, held | posted.json markers | needs own-project poster |
| Own-project YouTube poster | not started | to add: poster/yt_upload.py | blocked on Google Cloud 2SV |
| Handoff in repo | updated | handoff/HANDOFF_GITA_2026-12-07_2200.md ("Added 9 Dec 13:45") | |
| Mac access | ~/GitaChannel and ~/GitaFolder granted | both nearly empty, no old client_secret | built-in browser signed in as studio.dineshsalunke |

## 11. Next steps
1. **Next action:** get Google Cloud unblocked: either Dinesh turns on 2-Step Verification for studio.dineshsalunke@gmail.com in his normal Chrome (myaccount.google.com/signinoptions/twosv; the passkey check failed in the Claude browser panel), or he names another Gmail with 2SV to host the project.
2. In Google Cloud (built-in browser): create/find project (old one was "gita-chronicles"), enable YouTube Data API v3, OAuth consent screen External + **Publish app** (avoid the 7-day token expiry), create a Desktop OAuth client.
3. Run the consent once with studio.dineshsalunke (choose channel BhagavadGita Chronicles, click Allow); capture the refresh token; store client id/secret/refresh token as GitHub secrets in gita-automation (never in chat or git).
4. Add ONE file `poster/yt_upload.py` (+ a workflow step or Mac launchd fallback) that uploads queue items whose posted.json youtube is pending, at their slots; categoryId 27, public, selfDeclaredMadeForKids false.
5. Upload backlog s003, s004, s005 (and s006+ that passed their slots) through it; verify each with videos.list that it is visible/processed before recording in posted.json.
6. Remove the YT_PENDING_OWN_PROJECT markers' blocking once the poster runs; keep Instagram on the slot posters.

## 12. Open questions ⚠️
- Can Dinesh pass the passkey/2SV step in normal Chrome, or which other Gmail should own the Google project?
- Did Dinesh manually upload s003-s005 from the files sent on 8 Dec? (If yes, skip them to avoid duplicates.)

## 13. Re-attach checklist
- Nothing to attach. State lives in repo okdineshh-creator/gita-automation (handoff/, plan/, queue/).

---
<sub>Audit: 13/13 sections · 11 rules · 3 corrections · 30 data points · secrets removed: yes · generated by active-memory</sub>

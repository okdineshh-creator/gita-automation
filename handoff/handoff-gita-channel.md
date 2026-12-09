# active-memory handoff: BhagavadGita Chronicles (Dinesh's Gita channel)

**Handoff #2** · 2026-12-09 · Lineage: #1 (2026-12-09): 2.5D Shorts s002-s020 rendered and queued; Instagram auto-posting works; YouTube via Composio found broken (uploads hidden); moving YouTube to Dinesh's own Google project like Umar's, blocked on 2-Step Verification. #2 (2026-12-09, ~18:45 IST): switched the channel to English from s033; re-voiced s003-s032 in English on the same shots (all passed the word check); Mac runner rendering and shipping them; YouTube upload still blocked: no route signed in to his channel can take a file.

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
- **Goal:** Run "BhagavadGita Chronicles" (YouTube + Instagram) fully automated: 6 new 2.5D Shorts a day, English narration, posted to YouTube and Instagram at fixed IST slots.
- **Right now:** get the English re-edits s003-s010 (on Instagram but never on YouTube) posted publicly on YouTube Shorts in order, then s011-s032 to YouTube too.
- **Done looks like:** every Short publicly visible on BOTH YouTube and Instagram at its slot, no manual work from Dinesh. He judges by seeing videos on his YouTube channel.
- **Why it matters:** 1,000 subscribers before February 2027. Channel on 9 Dec: 126-127 subscribers (+124 in 28 days), 42.9K views in 28 days. He is angry that nothing new reached YouTube.

## 2. About the user (as relevant to this work)
- Dinesh, using his friend Umar's Claude account. Address him as **Dinesh**, in **English** only.
- MacBook Air M4, keeps it on all day. Not technical: give click-by-click steps.
- Umar runs Sunset Surahs (Quran Shorts) and posts to YouTube with his own Google project "Sunset Surahs Poster" (Desktop OAuth client).

## 3. Style & communication
- **Language:** English replies only.
- **Tone:** direct, plain, honest about failures; say "not done" when it isn't.
- **Reply length:** short; status 1-4 lines. He wants a tabular, simple-words summary when asking for scores.
- **Formatting:** short bullets, tables for lists of Shorts; end every reply with "Health: N%".
- **Working style:** act, don't keep asking; give him only things only he can do (logins, OAuth clicks). Use the cheapest route (scripts over agents).
- **Avoid:** routes that depend on other people when a local one exists; long recaps; claiming something is posted without seeing it public on the channel.

## 4. Hard rules (word for word)
1. "everyhting in english narration , dialogues by any character"
2. About the re-edits: "do not start from scratch… work on what you have. If you cannot completely, or you have to start from scratch on some parts, then just leave it as it is and just post them. The main thing to be noted is keep the voiceover on English, and then after each video, optimize yourself… Use the most least token as possible, but do not compromise on the quality and the quantity. And any glitches, I don't want any room for that."
3. Post the re-edits "on YouTube Shorts in order".
4. Posting slots IST, 6/day: 07:30, 10:30, 13:00, 17:30, 20:00, 22:00; YouTube + Instagram in parallel.
5. Titles/descriptions carry no verse numbers.
6. Never invent dialogue for Krishna or Arjuna (and keep every item a verse lists).
7. Never commit or print the ElevenLabs key (`*.key` stays out of git).
8. Never delete anything Dinesh hasn't asked to delete.
9. Never use Composio accounts `github_fated-unfact` or `googledrive_claval-rectus` (Umar's).
10. Never use Zapier.
11. Never post Gita content to Umar's Sunset Surahs channel (it is the only channel in vidIQ and in the Chrome extension's browser).
12. Connecting accounts / OAuth / passwords are Dinesh's action; only give him links.
13. Only 2.5D Shorts; never old-style videos.
14. End every reply with "Health: N%".

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Reported uploads as posted from API ids | Verify the video is public on the channel |
| 2 | Kept offering routes needing others (vidIQ step 1, Umar's key) while nothing reached YouTube | "I did not even see a Single fucking video posted on my YouTube channel" — use the local access he gave and actually post |
| 3 | Sent vidIQ connect links repeatedly | "nigga just use what umar is using" |
| 4 | Planned cloud-only poster | Laptop stays on; copy Umar's method, add one file, don't rebuild |

## 6. Decisions
| Decision | Why |
|---|---|
| English from s033; narrator "Dinesh (English)" | Dinesh: "Approve, switch" |
| s033 v2 approved, queued 13 Dec 10:30 IST | "Approve, roll out" |
| s003 English style approved; roll out s004-s032 | "Approve, roll out" |
| Re-edits keep the same shots; only voice, hook, captions and cut timings change | his "do not start from scratch" |
| Re-edits already on Instagram go to YouTube only (`posts_en/`); unposted ones replace the Hindi file in the Instagram queue | runner design |
| YouTube route chosen: Umar's key (Python uploader on the Mac), then "Yes, use my Chrome" | user's call |
| Space YouTube uploads ~3 h apart | Claude's advice, not yet confirmed |

## 7. Changed / rejected
- Hindi narration → English ("Dinesh (English)")
- vidIQ YouTube connection → dropped: step 1 needs the Google login that owns Sunset Surahs (Umar's)
- Upload from Dinesh's Chrome → that Chrome holds only Umar's accounts (Sunset Surahs, "Built This Way", Umar); BhagavadGita Chronicles is not in it
- Upload from the in-app browser → it IS signed in to his channel, but it has no file-upload tool, blocks a public page from reading localhost, and opens pop-ups in the same tab (all three tried 9 Dec)
- ❌ Composio YouTube upload (uploads hidden)
- ❌ Own Google Cloud project (blocked on 2-Step Verification for studio.dineshsalunke)

## 8. Data & facts (exact)
- Channel: BhagavadGita Chronicles `UCs1Nq_I62sP3B7MsMzjUE7A`, Google account `studio.dineshsalunke@gmail.com`. In the in-app browser open it with `https://studio.youtube.com/?authuser=1` (authuser=0 is "Silk & Syllable").
- Instagram @bhagavadgitachronicles, ig_user_id `28691924473843088`.
- Repo: private `okdineshh-creator/gita-automation`. Media branch: `posts/sNNN_post.mp4` (Instagram queue), `posts_en/sNNN_post.mp4` (English YouTube backlog).
- ElevenLabs eleven_v4 voices: narrator `PiugkJEYUcLFTilZkV22` (Dinesh (English)), Krishna `m5qndnI7u4OAdXhH0Mr5`, Arjuna `3Wxdd5OOkNks1q9m8yFK`. ~25 credits per line, ~300 per Short. Key `[secret removed: re-enter it]` (file ga/tools/elevenlabs.key). Balance cannot be read (key is scoped).
- Cloud triggers: producer `trig_01AxGB3B6eLoNXA5zJdqyZUj` (20:13 IST); workers `trig_011EoCNnXoGuQrkfDDVMpV6h`, `trig_01HNnDHwYREWFFLXPBzLJvWA`, `trig_01UwksiXro3iK5FNuptHSoh6`; posters `trig_011ConwuqEPpR3y9yyvcTWDS`, `trig_01G3n4J3whapPfjtcuQdLG9q`.
- YouTube already: s001 oThX5IbXtZU, s002 A5tn3SqRfGU (public, manual). s008 BEGjVcAnwuw is a broken 1-second video (only Dinesh deletes it).
- Hook gate: tools/hookscore.py ≥ 80. Render gate: frames = expected, no black, pops < 15, no frozen, loudness −16 to −13 LUFS.

English re-edits (hook score from hookscore.py, 9 Dec ~18:40 IST):
| Short | Hook | Score | Length s | Picture | Where |
|---|---|---|---|---|---|
| s003 | Still earning only half your friend's salary? | 100 | 52.4 | approved preview | YouTube folder |
| s004 | New phone, but you're still empty two days later? | 87 | 58.1 | clean | YouTube folder |
| s005 | Three seconds of anger, but you're still not talking? | 87 | 59.6 | clean | YouTube folder |
| s006 | Two years' overtime, but he still got your promotion? | 87 | 51.0 | clean | YouTube folder |
| s007 | Three bad months, and you still see no end? | 87 | 51.1 | clean | YouTube folder |
| s008 | Interview in five minutes, but your hands still shake? | 87 | 54.4 | clean (frames 986-989 = intended blur) | YouTube folder |
| s009 | Planning for three years, but you still haven't started? | 87 | 55.3 | rendering | — |
| s010 | Swore "not today", but at eleven you still caved? | 87 | 54.5 | waiting | — |
| s011 | A hundred compliments, but one insult ruins your day? | 81 | 54.7 | clean | IG 9 Dec 17:30 |
| s012 | Who's still holding you back after five lost years? | 87 | 56.3 | clean | IG 9 Dec 20:00 |
| s013 | Sleep four hours, work fourteen, but you're still behind? | 87 | 54.0 | clean | IG 9 Dec 22:00 |
| s014 | Job, business, or study? You wasted twelve months deciding? | 81 | 52.7 | waiting | — |
| s015 | Demanding team punctuality, but you're still ten minutes late? | 86 | 51.9 | waiting | — |
| s016 | After lunch, you still can't stay awake at two? | 87 | 60.2 | waiting | — |
| s017 | Three years later, he forgot, but you still can't? | 87 | 55.2 | waiting | — |
| s018 | Ten years helping everyone, but your turn? Nobody came. | 100 | 51.8 | waiting | — |
| s019 | Still can't forgive your mistake from ten years ago? | 87 | 55.5 | waiting | — |
| s020 | Can't sit still five minutes without your mind wandering? | 87 | 55.5 | clean | IG 11 Dec 07:30 |
| s021 | Can't take one Monday off without your office collapsing? | 87 | 45.8 | waiting | — |
| s022 | Can't post without checking your likes twenty times? | 87 | 54.8 | waiting | — |
| s023 | 'Just being honest' already lost you two friends? | 84 | 49.3 | waiting | — |
| s024 | Regret your Friday night every Saturday morning? | 84 | 56.9 | waiting | — |
| s025 | Can't stop thinking about your Dad's shaking hands? | 87 | 48.2 | waiting | — |
| s026 | EMI, rent, Mom's medicines… you wake, and can't breathe? | 84 | 58.5 | waiting | — |
| s027 | Five things started, but you still haven't finished one? | 87 | 49.5 | waiting | — |
| s028 | Only one notification, and you already spent five thousand? | 100 | 53.1 | waiting | — |
| s029 | 'Sir' to your boss, but only 'Hey!' to waiters? | 84 | 50.7 | waiting | — |
| s030 | Five years you've tried, and they still won't change? | 87 | 54.0 | waiting | — |
| s031 | Five hundred contacts, but nobody you can call tonight? | 100 | 48.2 | waiting | — |
| s032 | Five snoozes, and you already hate yourself before eight? | 100 | 58.2 | waiting | — |
| s033 | Only five hundred rupees? So you skipped the wedding? | 84 | 49.0 | v2 approved | IG 13 Dec 10:30 |

## 9. People, terms & names
- **People:** Dinesh: owner, gives orders. Umar: Claude-account owner; his channel Sunset Surahs.
- **Terms:** "re-edit" = same shots, new English voice/hook/captions; "runner" = tools/en_rollout.py; "the first skill" = ig-reel (hookscore.py, beats.py); Fable 5.2 = advisor/reviewer.
- **Names in use:** tools/en_convert.py, tools/en_rollout.py, tools/verify_voice.py, tools/hookscore.py, tools/beats.py, tools/queue_add.py, tools/finish_ep.sh, poster/yt_upload.py, plan/EN_CONVERT_BRIEF.md, plan/BUILDER_BRIEF.md, plan/PRODUCER_PROMPT.md; markers EN_VOICED, EN_VOICED_HOLD, EN_RENDERED, EN_SHIPPED, EN_FAIL.

## 10. Work state
| Item | Status | Location | Notes |
|---|---|---|---|
| English conversion s003-s032 | done, all {"bad": []} | episodes/sNNN | backup ~/GitaFolder/en_backup_2026-12-09 |
| Render + ship runner | DONE 00:41 IST 10 Dec | ga/en_rollout.log | all 30 English re-edits shipped: s003-s010 in media posts_en/ (YouTube backlog), s011-s032 at their Instagram slots (English file replaced the Hindi one). Pass 1 failed s023 (cue script used Hindi word numbers) and s027 (cut order); fixed in pass 2 |
| Flash-shot fix | DONE 10 Dec | tools/short_shots.py (runner gate: fails any shot < 0.5 s) | English lines are shorter, so cuts on Hindi word numbers left 0.02-0.48 s shots (s032 'warm face' was 1 frame). Re-anchored cuts in build_s007/s014/s017/s022/s023/s027/s029/s032; shortest shot in all 30 is now 0.52 s (deliberate quick cuts in s020/s025). s032 frames 880-884 'pops' = fast arm gesture with motion blur, not a glitch |
| Hold watcher | running (nohup) | — | renames EN_VOICED_HOLD → EN_VOICED for s014-s032 once s004-s010 shipped/failed |
| Instagram | working, English versions replace Hindi at slots | queue/queue.json | |
| YouTube | NOTHING uploaded yet | — | blocked, see section 12 |
| poster/yt_upload.py | written, untested, not committed | repo working dir | needs ~/.gita_yt/client_secret.json; uploads public, stops if not public; quota ~6 uploads/day per Google app |
| s003 small copy | s003_yt.mp4 (HEVC, under 10 MB) | session folder youtube_upload/ | for the Chrome 10 MB upload limit |
| YouTube watcher | running (nohup + caffeinate), started ~18:50 IST 9 Dec | ~/GitaFolder/yt_watch.sh, log ~/GitaFolder/yt_watch.log | Dinesh chose Umar's key. Waits for ~/Downloads/client_secret*.json, copies it to ~/.gita_yt/, opens Google sign-in, then uploads s003→s010 public, 3 h apart; stops if one isn't public |
| Local file server | running, port 8799 | scratchpad/srv | serves youtube_upload/ |
| Working copy | TEMPORARY folder | /private/tmp/claude-501/s/380313010667/scratchpad/ga/gita-automation | wiped on reboot; shipped Shorts are committed, unshipped ones only in the backup |

## 11. Next steps
1. **Next action:** unblock one YouTube upload route (section 12), upload s003 publicly, and check it shows as public on the channel before anything else.
2. Upload s004 → s010 in order (~3 h apart), each verified public.
3. Done 10 Dec: all 30 English re-edits shipped and checked (frames, black, pops, loudness, shots >= 0.5 s).
4. Then YouTube for s011-s032 at their slots; build poster/yt_upload.py into the slot posting once a key works.
5. Check tonight's 20:13 IST producer run followed the English override (handoff/RUNLOG.md).

## 12. Open questions ⚠️
- DECIDED 9 Dec: route (a). Was: (a) Umar sends the "Sunset Surahs Poster" client_secret JSON to Dinesh's Downloads → Python uploader, full quality, automatic; (b) Dinesh signs studio.dineshsalunke into the Chrome that has the Claude extension → Chrome uploads under-10 MB copies; (c) OK to install Cloudflare's `cloudflared` (Homebrew) so the in-app browser can take the full file.
- YouTube "altered or synthetic content" answer for these Shorts: not decided by Dinesh.

## 13. Re-attach checklist
- Nothing to attach. State is in repo okdineshh-creator/gita-automation (handoff/, plan/, queue/) and ~/GitaFolder/en_backup_2026-12-09.

---
<sub>Audit: 13/13 sections · 14 rules · 4 corrections · 60 data points · secrets removed: yes · generated by active-memory</sub>

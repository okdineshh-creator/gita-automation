# TOTAL HANDOFF: BhagavadGita Chronicles, 11 Dec 2026 14:25 IST (newest; read this one first, it replaces the 13:40 handoff)

For the next chat Dinesh opens. Address him as **Dinesh**, in English only. End replies with "Health: N%". Nothing was posted or uploaded in this chat. **Previews are never posted before his "approve".**

## 1. The one-paragraph state
Dinesh watched the s032 "Five snoozes" p25 re-edit and loved it: "fast paced, the animation was smoother... a payoff and a gift and a reward every 5 seconds... implement this only from now." His one objection: Arjuna and Krishna looked different from the old Shorts. He chose **old look, new animation**. Opus (from a Fable spec) put the old cast into the kit and re-made **s033 "Only ₹500 for the envelope"** as the test. Dinesh watched that preview and reported two glitches (section 3) and said s033 was the wrong video to pick: he believes it is already on YouTube, and he only wants re-makes for videos **not yet posted**. He has not said "approve" for any video. He then asked for this handoff.

## 2. Decisions Dinesh made in this chat (binding)
1. Every new Short and every not-yet-posted Short is made in the p25 animation.
2. Cast: **old look, new animation.** Arjuna and Krishna must look the same in every Short.
3. Re-makes keep script, voice and captions; only the picture and sound cues are new.
4. Re-make **only videos that have not been posted.** Do not re-make something already on YouTube.
5. Fable writes the spec and reviews; **Opus builds.** Fable does not build.
6. **Use as few credits as possible on every video**: the account is needed for other purposes long term.

## 3. Open problems, in the order to deal with them
1. **Which Shorts are really unposted is NOT verified.** `queue/posted.json` lists s002-s032 only: s002-s013, s017-s020 "posted"; s014-s016, s021-s032 "partial". s033 and later are not in that file at all. The 12:30 YouTube handoff says s023-s037 are on YouTube as PRIVATE, not scheduled. Dinesh believes s033 is already posted. **First job of the next chat: look at the channel (YouTube Studio or `poster/yt_api.py`) and list, per Short, public / private / not uploaded. Show him the list and let him say which count as "posted".** Do not build anything before this.
2. **s033 p25 preview glitches (his words):** "krishna mouth was opening in a different way" and "at the end when the verse was shown, the person was moving his legs a lil bit too fastly". Causes to check: the jaw of `kind="krishna"` in `tools/p25_cast.py` (old head shape + p25 jaw hinge do not line up); walk-cycle speed in the card shot of `tools/build_s033_p25.py`. Rules: a ported head needs its own jaw pivot checked in a close-up strip while speaking; a walk under the source card is slow (about 1 step per second) and its stride matches the ground speed.
3. **Fable's review of the s033 sheets (not yet raised by Dinesh):** new bodies are too thin (stick arms and legs; the old ones were fuller); wedding guests still use the blocky p25 body with big rainbow dots; glow on "I accept" and "Only devotion" whites out a large patch; Arjuna under 40% of frame at "I carry it"; "Walk in" caption over his legs; master is -15.1 LUFS (target -14).
4. **s032 re-edit and s901 v4 still show the blocky cast.** Both need a re-render with the corrected cast before posting. s901's "man in the well" is a story person, so only s032's Krishna and Arjuna on the terrace are affected for certain.
5. Whether to finish s033 at all depends on item 1. If it is already public, park it: the cast and set work is reusable, the film is not needed.

## 4. Where everything is
- Repo **okdineshh-creator/gita-automation**, branch **`preview-s900-s901`** (code; NOT merged to main). Last code commit 686b800, then the critique-log and handoff commits.
- New this chat (all in `ga/`):
  - `docs/SPEC_s033_p25.md`: the spec Opus built from. **Template for every later spec**: Dinesh's decisions, cast job, shot table (words, subject, action on the cue word, camera, reward), checks in order, deliverables, 15-line report.
  - `tools/p25_cast.py`: old-look `kind="arjuna"` and `kind="krishna"` for `p25.human` (shapes from `engine/engine3/puppets3.py`, which is readable source).
  - `tools/p25_sets.py`: wedding hall, gift, leaf, grove, glow void. Add each new film's sets here.
  - `tools/build_s033_p25.py`; cue sheet `episodes/s033/sfx_cues_p25.json` (the old `sfx_cues.json` was restored; `--cues` overwrites it, so copy it first).
  - `docs/critique_log_add.md`: his words from 13:42 and 14:21 are logged.
- Uncommitted on purpose in the container: `episodes/s033/out/captions_final.ass` (rewritten by finish25) and `episodes/s033/shots_v4.json`.
- Finished previews exist **only in the chat** and the temporary container: `s033_envelope_p25_PREVIEW.mp4` (49.0 s), plus the earlier `s901_well_v4_FABLE_PREVIEW.mp4` and `s032_snooze_p25_REEDIT_PREVIEW.mp4`. **None is on his Google Drive (okdinesh@gmail.com).** Re-render from the branch if needed (commands in the 13:40 handoff, section 4; s033 uses `build_s033_p25.py`, D = 49.03).
- Image sheets sent to him in chat: characters before vs now, all 18 shots of s032, all 25 shots of s901, `cast_check.jpg`, `s033_final_shots.jpg`.

## 5. How to make the next one cheaply (his credit rule)
Measured this chat: the Opus builder used about 295k tokens for the cast port + set library + s033. The cast and sets are now reusable, so a normal Short should cost well under that, but no Short has been built on the finished library yet, so there is no measured number.
- One fresh chat per Short. Fable: read this handoff, write one spec from the template, review ONE final sheet. Nothing else.
- One Opus builder per Short, told to look at no more than about 6 sheets.
- Do not re-voice re-makes (no Higgsfield credits). New Shorts: whole script to Higgsfield once ("Dinesh-english", id fc84f22a-2378-4385-8592-23ee2e777ac1).
- Fix the cast ONCE (problems 2 and 3 above: jaw, body thickness, guests) before building more films on it, or every film inherits the faults.
- Switch off unused connectors in Gita chats: the fixed setup re-read on every step is the largest cost.

## 6. Posting status (unchanged by this chat)
- Uploader `poster/yt_api.py`; OAuth sign-in still needs Dinesh's Allow click. `queue/queue.json` still points at the OLD s032 (`posts/s032_post.mp4`, slot 13 Dec 07:30 IST). Swap only if he says so.
- Never more than about 8 Shorts per UTC day. Ask before uploading anything.

## 7. Next steps, in order
1. Verify the real YouTube status of every Short (problem 1) and show Dinesh the list.
2. With his answer, pick the first truly unposted Short. Ask him nothing else.
3. One Opus pass on the cast: Krishna's jaw, fuller bodies, guests in the same style; check with `cast_check.jpg` and a speaking close-up strip.
4. Build that Short from a new spec; Fable reviews one sheet; preview to Dinesh.
5. After his "approve": copy the mp4 to his Google Drive, then title and description (no verse numbers), then upload.
6. Still open from before: re-render s032 with the corrected cast; s901 v4 verdict; which three council agents he installed in Claude Code; connect the channel to vidIQ; merge `preview-s900-s901` into main once he approves.

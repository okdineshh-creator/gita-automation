# DAILY SHORT SYSTEM (set by Dinesh, 13 Dec 2026, 03:35 IST)
Read this first in every Gita chat. Then read `handoff/DAILY_STATE.md` (what happened, what is next) and `handoff/HANDOFF_GITA_2026-12-12_0800_STORY_SHORTS.md` (kit, VoiceStudio route). Code lives on branch `preview-s900-s901`.

## The rules (Dinesh's words, condensed)
- ONE Short a day, YouTube only. Claude posts it (this replaces "he posts manually"). Long-form only when Dinesh says so.
- Extremely high effort per Short. No token or usage cap. Use anything needed: agents, skills, council, Blender, local tools.
- Voice: his clone "Dinesh" in the local VoiceStudio on his Mac (profile id bac72220). ElevenLabs is out of credits.
- NEVER use Higgsfield, for anything. (Old docs, e.g. SHORT_RECIPE_V3_P25.md step 2, mention it for the voice: ignore that step, use VoiceStudio.)
- Every Short is built in TWO PARTS in TWO SEPARATE CHATS, linked only by files in this repo, so nothing is lost and the whole video comes out right.
- Every idea, title and hook is new: check `ga/episodes/*/script.json` and `queue/` titles before choosing. Never repeat a hook pattern.

## Skills to load (by name, in this order)
Part A: `anthropic-skills:gita-channel`, `anthropic-skills:open-loop-script` (script is an open-loop chain, hook checked by a 3-agent council), `anthropic-skills:true-hook-writing` (3-step true hook, 20 re-hooks), `anthropic-skills:shorts-script-blocks` (script, on-screen title, call to action), `anthropic-skills:fable-playbook`, `anthropic-skills:council`.
Part B: `anthropic-skills:gita-channel`, `copy-that-sells:copy-that-sells` (title, description, pinned comment), `anthropic-skills:close-browser-tabs-after-use`.
Also use the marketing lens on title and thumbnail text: one strange concrete thing, a promise the video keeps.

## PART A (chat 1): idea, script, picture
1. Read this file, DAILY_STATE.md, the recipe `ga/docs/SHORT_RECIPE_V3_P25.md` and the s903 build (`ga/tools/build_s903.py`, `ga/docs/SPEC_s903.md`) as the template.
2. Idea: a story with a paradox hook about a mighty figure (council advice of 12 Dec). Fable decides; check the idea is new.
3. Hook council (3 seats: Architect, Advocate, Skeptic with fact-check against the text). Hook score at least 8 or rewrite.
4. Script as open-loop chain, every line sourced, Krishna/Arjuna only speak text-faithful lines, later tradition flagged as belief.
5. Draft timeline, spec `ga/docs/SPEC_sNNN.md`, build the picture on the p25 kit, `--check` must print `failing: 0`, render at 60 fps.
6. Push everything except big media to branch `preview-s900-s901`; put the media somewhere Part B can reach (Drive okdineshh account or the Mac folder `~/GitaChannel/sNNN/`) and write the path.
7. Write `handoff/PARTB_sNNN.md` using the template below, update DAILY_STATE.md, tell Dinesh "Part A done, open a new chat for Part B" with the exact first message to paste.

## PART B (chat 2): voice, finish, post
1. Read DAILY_SHORT_SYSTEM.md, DAILY_STATE.md and `PARTB_sNNN.md` only. Ask the questions already settled there never again.
2. Mac must be on and awake with the GitaChannel folder connected and VoiceStudio open. Generate the voice one line per call (route in the 12 Dec 08:00 handoff), fit with `tools/voice_lines.py`, read what whisper heard per line, redo any bad line once, flag the rest for Dinesh's ear.
3. `--check`, `--cues`, `tools/sfx.py`, `tools/finish25.py`. Master about -14 LUFS, true peak at most -1 dBTP.
4. Quality gate: Fable reviews the contact sheet and the picture-vs-words match once (the quality bar is s901 v4 and s903). Fix list at most twice.
5. Title, description (3 to 5 hashtags, no verse number in the title), pinned comment via copy-that-sells.
6. Send the preview in chat and a push notification. Post to YouTube (route in DAILY_STATE.md) at the slot in DAILY_STATE.md. Write the posted id into `queue/posted.json` and DAILY_STATE.md.
7. 48 hours later: record views and viewed-vs-swiped in DAILY_STATE.md.

## PARTB_sNNN.md template (Part A fills every line, nothing left to guess)
- Episode id, working title, hook line, final script path
- Where the silent picture and timeline.json are, and its length in seconds
- Line count and per-line pause overrides
- Idea-object and the shots that must sync to words
- Known issues and what was already fixed
- Exact commands left to run
- Voice notes: lines the cloned voice may mispronounce (daya, ahimsa, names), expected whisper misreads
- Title, description and slot draft

## Standing checks that fail a Short on sight
Picture not matching words, glitch or pop, floating or teleporting figures, thin strand behind Krishna, hook not moving in frame 1, any invented dialogue for Krishna or Arjuna, any Higgsfield or ElevenLabs asset, a repeated hook or scene from an earlier Short.

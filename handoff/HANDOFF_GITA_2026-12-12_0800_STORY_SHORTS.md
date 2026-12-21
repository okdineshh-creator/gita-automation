# Handoff 12 Dec 2026, about 8 AM IST: story Shorts, VoiceStudio voice, 1 Short a day
Read with `handoff/HANDOFF_GITA_2026-12-11_1425_TOTAL.md` (channel rules, p25 kit). Code is on branch `preview-s900-s901`.

## What Dinesh decided this morning (06:05 IST)
- 1 Short a day. He posts it himself. Long-form only when he says.
- High effort, no token limit for now. A new chat for each Short, built in parts.
- When a Short is built: send it in chat and push a notification "video built, waiting for post". Never post it.
- Voice: his own clone in VoiceStudio (open source, local on his Mac, engine OmniVoice). ElevenLabs is out of credits; do not use it.
- He wants more expression, movement and body language, scene shifts through a relevant object, and a title/idea never used before.
- If the voice cannot be made, skip it and send the picture with the script and timings so he records it himself.

## Why the format changed (council on @AlmostRelevant7, 12 Dec)
Almost Relevant (joined 24 Nov, 17 Shorts, 31.8K subs, about 9.6M views; worst Short 10.5K) tells one mythology STORY per Short, about 3 minutes, Hindi voice.
BhagavadGita Chronicles (58 videos, 324 subs, 67K views; best Short 6.8K) was giving daily-life advice in about 1 minute. Latest Short: 56.7% stayed, 43.3% swiped.
Council advice: change ONE thing first, the premise (story with a paradox hook about a mighty figure), keep voice, look and length; judge by "viewed vs swiped away" and views at 48 hours.
Hook formula that won there: a mighty figure does something against their nature, the outcome is stated, the HOW is held back. Titles name one strange concrete thing.
Rules kept: Krishna and Arjuna only speak lines faithful to the text; later tradition is flagged as belief ("believers say"); no invented facts.

## s903 "Krishna Didn't Kill Ashwatthama. He Did Something Worse." (first story Short)
- Script: `ga/episodes/s903/script.json` (15 lines, each with its source; facts checked against Ganguli, Sauptika Parva 11, 13, 15, 16). Gita 16.21 on the card is a plain paraphrase (Besant's exact wording was not retrieved).
- Spec: `ga/docs/SPEC_s903.md`. Film: `ga/tools/build_s903.py` (29 shots, 62 s, idea-object = the forehead jewel, then the ember wound; six match cuts on a round glow; Krishna's mouth stays closed because the narrator speaks the curse).
- Voice: 15 line takes from VoiceStudio profile "Dinesh" (id `bac72220`, seed 1203, speed 1.0), on his Mac in `~/GitaChannel/voice/s903/A_lNN.wav`; fitted with the new `ga/tools/voice_lines.py`.
- Output: `ga/episodes/s903/out/` (not in git). Sent to Dinesh in chat; NOT posted.

## How to reach VoiceStudio from a cloud chat (works with Dinesh asleep)
VoiceStudio listens only on the Mac at `http://127.0.0.1:3900` (API docs at `/docs`, profiles at `/profiles`, takes at `/history`, audio at `/audio/<id>.wav`).
1. The MCP config he pasted is NOT connected in cloud chats, and `device_bash` (a Linux VM) cannot reach the Mac's localhost.
2. Generate: open `http://127.0.0.1:3900/` in Claude's built-in browser and POST multipart to `/generate` from page JavaScript (`text`, `profile_id=bac72220`, `language=English`, `seed`, `speed`). Run it without awaiting (store results on `window`) because one line takes 45-65 s and tool calls time out at 45 s.
3. ONE LINE PER CALL. A whole-script clone take is abandoned after 305 s of compute on his M4 / 16 GB, and the abandoned job keeps the device busy.
4. Fetch the audio: page downloads raise a Save box nobody can click. Use the `browser-use` plugin tool `browser_exec` (it runs Python on the Mac): read `/history`, GET `/audio/<id>.wav`, write into `~/GitaChannel/voice/<episode>/`, then `device_stage_files` (the chat needs the GitaChannel folder connected).
5. `python tools/voice_lines.py episodes/sNNN episodes/sNNN/voice_lines --prefix A --gap 0.42 --pauses l09=0.95,...` makes `voice.wav` + `timeline.json` and prints what whisper heard for each line (the only pronunciation check available without ears: Dinesh is the final listener).
Mac must be on, awake, with Claude and VoiceStudio open.

## Order that worked tonight (about 2 hours end to end, most of it waiting)
1. Idea + script by Fable; 3-seat hook council on Sonnet (Architect, Advocate, Skeptic with a fact-check against the text).
2. Draft timeline (`tools/timeline_draft.py`) so ONE Opus builder can start on `SPEC_sNNN.md` while the voice is generated.
3. Voice line by line (about 1 minute a line), `voice_lines.py`, then `--check`, stills of the hook, 60 fps render (about 7 min), `--cues`, `sfx.py`, `finish25.py`.
4. Fable reviews the contact sheet once and sends at most two short fix lists (the hook shot got its own pass: the eye must open and the frame must move inside the first second).

## Open items
- Dinesh has not yet watched s903 or heard the cloned voice in it. Ask for his verdict and his critique before building s904.
- At 48 hours after he posts: record stayed-to-watch % and views for s903 next to the old format (last old-format Short: 56.7% stayed).
- The rat video (s902, v5 mix) was rebuilt and sent on 12 Dec 06:30 IST with a title and description; not posted by Claude.
- vidIQ and Firecrawl connectors were out of credits on 12 Dec; channel pages were read through the built-in browser instead.
- A 15 s reference clip of his real voice is on his Mac at `~/GitaChannel/voice/dinesh_ref_rat11.wav` (wav files are git-ignored; never publish it). His VoiceStudio profile "Dinesh" was made by him from his own 3-minute sample.

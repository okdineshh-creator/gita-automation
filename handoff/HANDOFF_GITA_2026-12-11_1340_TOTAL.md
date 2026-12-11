# TOTAL HANDOFF: BhagavadGita Chronicles, 11 Dec 2026 13:40 IST (newest; read this one first, it replaces the 11:45 and 13:00 handoffs)

For the next chat Dinesh opens. Address him as **Dinesh**, in English only. End replies with "Health: N%". Nothing was posted in this chat. **Previews are never posted before his "approve".**

## 1. The one-paragraph state
Dinesh finally has the animation he wanted. Fable reviewed the s901 v3 video Opus made, rebuilt it as **s901 v4** on a new kit (`ga/tools/p25.py`) with his own Higgsfield voice, and he called it "the video I always wanted... make reels like this, make shorts like this". He then asked for one queued Short re-edited the same way "just to watch": **s032 "Five snoozes"** was re-made (same script, voice, captions; new picture) and sent. He has not yet reacted to the s032 re-edit and has not said "approve" for posting either video. From now on every new Short is made on the p25 kit.

## 2. Where everything is
- Repo **okdineshh-creator/gita-automation**, branch **`preview-s900-s901`** (code; NOT merged to main). This handoff is on main and on the branch.
- Read next: `ga/docs/SHORT_RECIPE_V3_P25.md` (what was wrong with v3, the rules, the order of work), `ga/docs/critique_log_add.md`.
- Kit and tools (all in `ga/tools/`):
  - `p25.py`: parallax layers `V(p)`, keyed camera (eases, whips, shake, roll, motion + zoom blur), `human` puppet (hands, jaw, blinking eye, brow, cloth; pose keys `crown="prince"|"peacock"`, `beard=False`, `shawl=False`), `Rig` with lit edge, ribbons, smear, cached art, 2-process render, `--stills`, `--strip`, `--check`, `--cues`.
  - `build_s901_v4.py`: the well parable (well, jungle, hall of lamps, cobra, six-headed elephant, mice, wheel of time). Pattern to copy.
  - `build_s032_p25.py`: bedchamber, bell, sleeper, shadow hand ("the grip"), Krishna on a terrace with Arjuna in the foreground.
  - `voice_fit.py`: one whole-script voice take -> `voice.wav` + `timeline.json` (word times, pauses widened between lines only).
  - `finish25.py`: house captions (.ass), source card (with Sanskrit if the script has it), mix, master. Needs nothing from the old compiled engine.
  - `well25.py`: Opus's v3 renderer; p25 imports its small drawing helpers. Do not build new films on it.
- Finished previews exist **only in the chat** and the temporary cloud container: `s901_well_v4_FABLE_PREVIEW.mp4` (52.0 s) and `s032_snooze_p25_REEDIT_PREVIEW.mp4` (58.2 s), both 1080x1920, 60 fps. **Neither is on his Google Drive (okdinesh@gmail.com) yet.** Re-render from the branch if the chat copies are gone (commands in section 4).
- Audio/video files are git-ignored except the old episodes' `voice.wav`. The s901 voice take must be re-downloaded from Higgsfield (job `aa3f4e80-6e5a-4a19-b730-b40f4538a8fc`).

## 3. Voice
- Narrator voice is now his own Higgsfield clone **"Dinesh-english"**: `voice_type=element`, `voice_id=fc84f22a-2378-4385-8592-23ee2e777ac1`, model `text2speech_v2`, `variant=elevenlabs`.
- His rule (11 Dec 12:21): the **whole script goes to Higgsfield once**, as one take; the preview is sent in chat.
- The s901 take came back fast (38.7 s for 119 words). It was slowed 7% and given pauses. If he says it is rushed, ask Higgsfield for a slower read; do not stretch more.
- ElevenLabs had 7 credits left; do not plan on it.
- Nobody has listened to the mixes: Claude cannot hear. Masters measure about -15.1 LUFS (target -14).

## 4. Make or re-make a Short (fresh container)
```
bash ga/tools/setup_session.sh        # or: uv venv --python 3.12 ga/.venv + skia-python numpy pillow soundfile scipy pyloudnorm opencv-python-headless faster-whisper "av<16"
cd ga
# voice (new Shorts): send the whole script to Higgsfield once, save as episodes/sNNN/voice_raw_higgsfield.mp3, then
.venv/bin/python tools/voice_fit.py episodes/sNNN episodes/sNNN/voice_raw_higgsfield.mp3 --tempo 0.93 --gap 0.5 --pauses l03=0.8,...
# picture
.venv/bin/python tools/build_sNNN.py episodes/sNNN --stills 0,2.5,...        # look at frames
.venv/bin/python tools/build_sNNN.py episodes/sNNN --fps 20 --strip 15.0,15.8 # every frame around a hit or cut
.venv/bin/python tools/build_sNNN.py episodes/sNNN --check                    # must end "failing: 0"
.venv/bin/python tools/build_sNNN.py episodes/sNNN --fps 60 --out episodes/sNNN/picture_p25.mp4   # 8-10 min on 2 cores
.venv/bin/python tools/build_sNNN.py episodes/sNNN --cues && .venv/bin/python tools/sfx.py episodes/sNNN/sfx_cues.json episodes/sNNN/sfx_master.wav --duration <D>
.venv/bin/python tools/finish25.py episodes/sNNN --pic picture_p25.mp4 --voice voice.wav --name <name>.mp4
```
- s901: build file `build_s901_v4.py`, picture name `picture_v4.mp4`, D = 52.0, voice_fit pauses `l03=0.8,l04=0.8,l07=0.6,l10=0.7,l12=0.9,l14=0.8,l15=0.9` (timeline.json on the branch is already fitted).
- s032: build file `build_s032_p25.py`, D = 58.2, voice.wav is in the repo; the old engine's cue sheet is kept as `sfx_cues_old_engine.json`.
- Older queued Shorts (s026-s045) can be re-edited the same way: their `script.json`, `timeline.json`, `captions.json` and `voice.wav` are in `ga/episodes/`.

## 5. Rules Dinesh set that matter most now
1. Every Short in his 2.5D shadow-puppet theme; never AI-painted stills; never a scene or character from an earlier Short.
2. Open-loop script: every line answers the last and opens a new question. Hooks never repeat a pattern; a 3-agent council argues every hook.
3. Animation must be noticeable: parallax, camera that moves on words, acting on the stressed word, subject 40-70% of frame, one shining idea-object, no glitches, nothing popping or passing through solids, living source card, last frame = first frame.
4. Comfortable pace, no dead space, every word easy to hear; captions simple, clear of the Shorts buttons (centre y 1500).
5. Krishna and Arjuna only speak faithful paraphrases of the verse. No verse numbers in titles or descriptions.
6. Never more than about 8 Shorts per UTC day (views collapse after the 10th).
7. Storage on Google Drive okdinesh@gmail.com, nothing permanent on his Mac. Low token use; scripts over hand work; Fable advises and reviews, Opus builds.

## 6. Usage (measured for this chat: kit + two videos)
81 requests; 216,952 tokens written; 532,924 stored; about 38.9 M re-read; roughly 6 M cost-weighted units. 56% was the fixed setup re-read on every step, 36% files and commands.
Estimate for one Short on the finished kit: about a tenth of that, if: one fresh chat per Short (12-15 steps), a shared library of sets and props so the build file only lists shots, one contact sheet + one strip per Short, Opus writes the build file and Fable only reviews the final sheet, and unused connectors are switched off in Gita chats.
**Not built yet:** the shared set/prop library (pull `room`, `bed`, `bell`, `grip`, `terrace`, `well_bg`, `jungle`, `hall`, `cobra`, `elephant`, `mouse` out of the two build files into `ga/tools/p25_sets.py`).

## 7. Posting status (unchanged by this chat)
- Per the 12:30 YouTube handoff (`handoff/HANDOFF_GITA_2026-12-11_1035_YT_KEY.md`): s023-s037 are on YouTube as PRIVATE, not scheduled; ids in `queue/posted.json`; uploader `poster/yt_api.py`; the OAuth sign-in still needs Dinesh's Allow click.
- `queue/queue.json` still points at the OLD s032 (`posts/s032_post.mp4`, slot 13 Dec 07:30 IST). Swap in the re-edit only if he says so.
- He said earlier: continue posting only after he approves a preview. Ask before uploading anything.

## 8. Soft spots he has not been asked to judge
- s901 v4: the leaping beast and the elephant's feet are the least detailed drawings; the lamps going out is quick.
- s032 re-edit: Krishna's peacock feather reads as a tall stalk; 46.9-47.6 s is nearly still; Sanskrit on the card is small.
- The gita-channel skill update was shown to him as a card; unknown whether he saved it. The same rules are in SHORT_RECIPE_V3_P25.md.

## 9. Next steps, in order
1. Get his verdict on the s032 re-edit and his "approve" (or changes) for s901 v4. Log his words in `ga/docs/critique_log_add.md` at once.
2. Copy both finished mp4s to his Google Drive before any posting.
3. If approved: title and description for s901 (no verse numbers), upload as in the YouTube handoff.
4. Build `p25_sets.py` once, then re-edit or make the next Shorts in fresh chats, one per Short.
5. Still open from earlier: which three council agents he installed in Claude Code; connect his channel to vidIQ for retention data; merge `preview-s900-s901` into main once he approves.

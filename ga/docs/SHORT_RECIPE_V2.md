# Gita Automation — how a Short is made (v2 recipe, 7 Dec 2026). Follow this for every Short.

## What Dinesh asked for (his words, 7 Dec 14:53 IST) and how each point is met
| He asked for | How it is built in (so it repeats on every Short) |
|---|---|
| Visuals first, voice-over fitted to them | Picture is built on the draft timeline; the voice is recorded line by line afterwards and placed on the same word slots. Only speaking shots re-render for lip sync (cache). |
| Strong hook immediately, a daily-life problem | Frame 1 shows the problem happening (s001: awake at 2 a.m.). He picks the problem per Short (ask him once, one question). Narration starts at 0.08 s, caption on screen with it. |
| Not repetitive | No two neighbouring shots share size + staging + camera move. Sizes used: wide 1.1-1.6, full 1.7-2.3, medium 2.9-4.5, close-up 5.2-6.4 (zoom values). Hand inserts and face close-ups in every Short. Krishna standing in front of a disc: 2 shots at most. |
| Something shining in every scene | fx.json per shot: `spark` (the idea of the Short as a moving light with a trail) and/or `glints` (tracked sparkle on a crown, arrowhead, moon). Every shot has one. |
| Ease in / ease out everywhere | Camera: `EasedCam` keys with ease names inout/out/in/whip_in/whip_out (never linear between keys). Actors: engine easings ease/soft/big. Spark: eased keys with arcs. |
| Smooth zoom with motion blur | `Post.cam_blur`: frame is averaged along the camera path inside the shutter (shutter 1.15 frames, 1.6 on whips). Whip between two shots = whip_out at the end of one + whip_in at the start of the next. |
| Life in the characters, expressions, hands | Presets in build file: WORRY, SAD, TENSE, CALM, HAPPY (brow/smile/nod/lean/eye) + hand kinds hn 0-5 + arm_near gestures on stressed words. Never use `look` (reads as a glitch). Blinks are automatic; add extra blinks on reaction shots. |
| SFX with the camera moves | tools/sfx.py (all synthesized, licence-safe) + tools/cues_sNNN.py: every cue is tied to a shot start. Swish on camera moves, glint on sparkles, body sounds on gestures, one ambience per location, tanpura bed. |
| Every word comfortably heard | SFX master sits at about -22 LUFS, little energy at 2-5 kHz; loudest hits kept under the voice; the voice goes on top, then master to -14 LUFS / -1 dBTP. |
| Looks hand-made by a team | Bloom, grade, fine grain, tracked light, real depth parallax from the engine, and a new idea-object per Short (never reuse s001's spark as-is; give each Short its own shining object). |

## Files
- tools/fx.py — EasedCam, camera motion blur, bloom, glints, spark + trail, wind streaks, grade and grain.
- tools/render2.py — shot-by-shot render with the finish pass (cached). `--stills 0.1,0.5,0.9 --scale 0.33 --debug` gives a review sheet with a world-coordinate grid and tracked joints.
- tools/build_sNNN.py — the shot plan: writes shots.json (engine) and fx.json (camera keys, glints, spark).
- tools/captions_sNNN.py — hand-set English captions, each chunk starting on the Hindi word that carries its meaning.
- tools/sfx.py + tools/cues_sNNN.py — sounds and the cue sheet -> sfx_master.wav.
- Layout: feet at screen y 1425, captions centred at y 1500 (GA_CAP_Y=1500), bottom fade from 1700.

## Order of work (about 2 hours of machine time per Short)
1. One question to Dinesh: which daily-life problem opens the Short. Script from the verse (no invented words for Krishna or Arjuna).
2. timeline_draft.py -> timeline.json. build_sNNN.py. Stills at 0.33 scale with --debug; fix framing and positions.
3. Half-size 30 fps draft (4 min), motion strips, fix.
4. Full render 1080x1920 60 fps (about 45 min on 2 cores, 1.4 s per frame). check_picture.py.
5. Captions, cue sheet, sfx_master. Preview to Dinesh.
6. Voice (ElevenLabs, his voices) -> real word times -> re-render speaking shots -> mix -> his "approve" -> upload.

## Engine facts learned today
- Camera transform: sx = (wx - cx) * z + 540, sy = (wy - cy) * z + 960. `shot.cam` can be replaced by any object with `.at(t)`.
- Joint tracking works for standing/walking/chariot figures (fx.joint_world). Seated and lying figures: place by hand with the --debug grid.
- A standing scale-2 figure is 304 px tall; head centre is 262 px above its floor. The chariot deck is 50 px above the ground.
- `right_hand` needs size "medium". finish3 refuses a silent voice track (use placeholder_voice.py for a no-voice preview, then swap the audio).
- pose values: lean nod eye brow mouth smile arm_near arm_far wrist_* hn hf (0 relax 1 open 2 fist 3 point 4 flat 5 grip).

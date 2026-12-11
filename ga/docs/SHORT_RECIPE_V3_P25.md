# Shorts recipe v3: the p25 kit (set 11 Dec 2026, s901 v4 "the man in the well")

Why this exists: Dinesh on s901 v3 (made by Opus alone, renderer `tools/well25.py`): "The animation is good, but can you make it
more noticeable?" Fable reviewed v3, rebuilt the picture as v4 and wrote the lessons down here so every later Short starts from v4.

## 1. What was weak in v3 (measured, not guessed)
| # | v3 | v4 fix (now the rule) |
|---|----|------------------------|
| 1 | No parallax at all: one canvas transform per shot, so "2.5D" was flat 2D | Every set is drawn through `V(p)` layers: sky 0-0.35, far wall 0.6-0.8, subject 1.0, foreground 1.3-1.55 |
| 2 | One straight camera move per shot (zoom 1.0 -> 1.12), no blur, hard cuts only | Timed camera keys with eases, handheld drift, impact shake, whip cuts, real motion blur and zoom blur, one camera roll |
| 3 | Subject 20-30% of frame height in most shots; 38% of all picture pixels near-black; 30% of frames were more than 45% black | Subject 40-70% of the frame; near-black share 23%; `--check` fails any shot over 45% black |
| 4 | Puppet = slab: capsule arms, no hands, eye never blinks, no brow, no jaw, cloth never moves | `p25.human`: hands (open / fist / reach), blinking eye that looks, brow, jaw, sash, shawl and hair that hang with gravity and lag |
| 5 | Acting = one sine loop per limb; nothing reacts to the words | Every line has a keyed action on its stressed word (strike on "snake", snap on "caught", heads pop on "six faces", stomps on "twelve feet") |
| 6 | Honey (the idea-object) was a 20 px dot | Honey has its own halo and sparkle and is the hottest pixel in every shot it is in; drops land in his mouth exactly on the word |
| 7 | Elephant legs read as a comb, six heads as one blob (all parts shared one rim pass) | Each head is its own rig drawn back to front; legs in two depth rows; heads fan out |
| 8 | 9 s near-black source card = 14% of the film dead | Card text sits over a living, dimmed wide shot (the whole tableau slowly pulling back) |
| 9 | Last frame did not match the first | Loop shot replays the hook's function at `t - D`, camera drift fades to zero at both ends: frame N == frame 0 |
| 10 | Motion energy (mean frame difference) 6.3 | 15.0 |
| 11 | Glitch risks: `cos` terms that jump at their start time, per-frame re-seeded random crumbs | Every impulse uses a term that is 0 at its start (`sin`, `pulse`), and motion strips are looked at around every hit |

Process waste in the v3 chat (do not repeat): v1 reused old sets, v2 used AI stills, both thrown away; previews lived only in the
cloud container and were lost; the finish step depended on the old compiled engine (needs `scenes3.py`, Python 3.12).

## 2. Files
- `tools/p25.py`: the kit (easing, `kf` keys, parallax `View`, `Film.shot`, `Rig` with lit edge, `human`, ribbons, smear, cached art,
  renderer on 2 processes, `--stills`, `--strip`, `--check`, `--cues`).
- `tools/build_s901_v4.py`: the pattern to copy for a new story (sets, creatures, then `build(ep)` with one block per script line).
- `tools/voice_fit.py`: ONE whole-script voice take -> `voice.wav` + `timeline.json` (word times by faster-whisper, pauses widened
  only between lines, optional gentle slow-down). Refuses if the word count does not match the script.
- `tools/finish25.py`: house captions + source card + mix + master in one encode. No old engine needed.

## 3. Order of work for one Short (about 25 minutes of machine time, voice included)
1. Script approved (open-loop chain, council on the hook).
2. Voice: send the WHOLE script to Higgsfield once (`text2speech_v2`, variant `elevenlabs`, Dinesh's element voice
   `Dinesh-english`, id fc84f22a-2378-4385-8592-23ee2e777ac1), download the mp3 into the episode.
3. `python tools/voice_fit.py episodes/sNNN episodes/sNNN/voice_raw_higgsfield.mp3 --tempo 0.93 --gap 0.5 --pauses l03=0.8,...`
4. Write `tools/build_sNNN.py` from the s901 v4 pattern. Cut points come from words (`at("l06", 2)`), never from typed seconds.
5. `python tools/build_sNNN.py episodes/sNNN --stills <times>` until every frame reads; `--strip t0,t1` around every hit, snap and cut.
6. `--check` (must print `failing: 0`), then `--fps 60` render (about 8 min on 2 cores), `--cues`, `tools/sfx.py`.
7. `python tools/finish25.py episodes/sNNN --pic picture_v4.mp4 --voice voice.wav --name <name>.mp4`
8. Preview to Dinesh. Nothing posts before his "approve".

## 4. Picture rules added by this Short (on top of SHORT_RECIPE_V2.md)
- 1.2 s is the shortest shot; about 2 s is the average; one shot per line unless the line has two pictures in it.
- The first frame is a close-up of a face or the idea-object, already moving, caption on from frame 0.
- A camera move must start or land on a word. Whips only between shots that travel in the same screen direction.
- Rim width is constant on screen (the kit handles it); light side follows the idea-object's light.
- Anything that appears must come from somewhere (slide, pop with `back` ease, grow); nothing may teleport or pass through a solid.
- Foreground layers are thin (trunks 70-110 px) so they wipe, never black out, the frame.
- Flashes at most 0.38 opacity for 0.22 s; halos must not white out the cells of the honeycomb.
- The source card is never on black.

# HANDOFF to Fable 5.2: BhagavadGita Chronicles Shorts (22 Dec 2026, morning IST)

Paste this as the first message of the new chat:

> Read `handoff/FABLE_5_2.md` in my GitHub repo okdineshh-creator/gita-automation (branch main) and continue from it. Start with section 2. Short replies, simple English.

If GitHub is not attached in that chat, attach the repo with push access first. Everything below lives in that repo; nothing depends on the old chat.

---

## 1. What this is

YouTube channel **BhagavadGita Chronicles** (id `UCs1Nq_I62sP3B7MsMzjUE7A`), about 4 Shorts a day. There are now two ways to make a Short:

| | A. 2D story Shorts (`s9NN`) | B. 3D Shorts (new, `s3d/`) |
|---|---|---|
| Look | Black figures, thin gold outline, painted sky, drawn in 2D | Same look, real 3D: Blender, fog, light beams, depth, moving camera |
| Made by | Daily task "Gita daily: build 4 Shorts", 07:12 IST, by itself | You, by hand, one at a time |
| Method | `ga/docs/DAILY_BATCH.md` | Sections 4 to 8 below |
| Model Short | `s905` Abhimanyu | `s3d/moon` "One Paper to the Moon" |

The owner's goal for B: a Short far beyond the usual ones, that people stop for, watch to the end and copy.

## 2. Where things stand: do this first

**a) The 3D Short "One Paper to the Moon" (48 s, folder `s3d/moon`)**
- A watchable preview with voice, music and captions went to the owner on 22 Dec, 06:09 IST. He has not answered yet. Ask what he thinks, then fix or finish.
- Full size 1080x1920: look for `s3d/moon.mp4` on branch `media`. If it is there, it is finished and checked. If it is not, the frames are in GitHub run `50935966695` (kept until 25 Dec) and this finishes it:
  ```bash
  bash s3d/setup.sh; git show origin/media:s3d/moon_mix.m4a > /tmp/mix.m4a
  s3d/fetch.sh /tmp/pic.mp4 50935966695        # must say 1080,1920,1440
  cd s3d/moon && ../.v/bin/python final.py /tmp/pic.mp4 /tmp/mix.m4a /tmp/moon.mp4 1080 1920 20
  ```
- Voice take and final sound: `s3d/moon_voice.mp3` and `s3d/moon_mix.m4a` on branch `media`. Do not record the voice again.
- **Not posted.** It needs his yes and a slot (section 9). Ready text:
  - Title: `One paper. 42 days. The Moon. 🌙`
  - Description: `Day 1: nothing. Day 7: a book. Day 42: the Moon. Paper is about 0.1 mm thick. Double it 42 times and you get 439,805 km. The Moon is about 384,400 km away. "...the mind is hard to curb and restless; but it may be curbed by constant practice..." Bhagavad Gita. What are you starting today? Write Day 1 in the comments. #shorts #bhagavadgita #motivation`

**b) The channel today (22 Dec), all uploaded and timed:** 07:30 Karna `xd5S-Jdynmo` · 13:00 Ekalavya `9Xz7vUiGpFE` · 17:30 Bhishma `pVqCcOWcTnc` · 20:00 Jayadratha `27Yfh9hM6u0`. Tomorrow's four are made by the daily task at 07:12 IST; the Mac must be on and plugged in from 07:00. A check of all this runs by itself at 09:15 IST. Nothing for you to do.

**c) Voice credits (ElevenLabs), 22 Dec 06:22 IST:** 6,410 of 40,000 used, 33,590 left, reset 19 Jan 2027. The daily four use about 1,320 a day, so they alone last about 25 of the 28 days. Every 3D Short takes about 400 more: one voice take each, never a second.


## 3. The owner's rules (binding)

**Look**
- Only his style: black silhouettes, thin gold/cream outline, painted skies. The old cut-out style is retired (branch `archive/old-style`). No cute mascots or puppets: not his style, and disrespectful next to God.
- **Never put the camera on a face.** Characters are seen from behind, from the side or small in a wide shot. Close-ups look funny.
- Natural depth: something near, something in the middle, something far, fog between them.
- Handmade and real, never childish.

**Story**
- Simple common words. Must not feel like a teacher. Starts in real life (bed, phone, fridge), then blows up.
- Crazy hook in the first second. Strong transitions and camera moves. Something changes every 2 to 3 seconds.
- One Gita verse near the end, Annie Besant translation **word for word**. If you cannot confirm the words, show only the reference. Old verse cards are searchable: `git grep "hard to curb" origin/archive/old-style`.
- Never invent words for Krishna or Arjuna. Popular tradition is framed "Believers say". Never repeat a story in `ga/docs/STORIES_DONE.md`.

**Voice and music**
- **ElevenLabs only for the voice, one take per Short.** The credits must last the month. Music and effects are made in code (free).
- The voice must sound like a real person on an expensive mic: playful, serious, shouting, whispering as the line needs.
- Before you send any video, prove the voice is audible (`s3d/listen.sh`).
- No copyrighted songs baked in. He can add a trending sound in the YouTube app at low volume.

**Working with him**
- Short replies in simple English. He does not use Terminal. No jargon, no repeated warnings.
- "Preview" means a video he can watch, not a picture or a list.
- He handles keys himself. Never print, ask for or paste a key or token.
- Never delete his files: move them to a bin folder (90 days).
- He likes each reply to end with a chat health line. Use real numbers only if the chat shows them; do not make one up.

## 4. Make a 3D Short, step by step

Cost: 300 to 450 voice credits. GitHub renders are free (public repo).

```bash
git clone https://github.com/okdineshh-creator/gita-automation && cd gita-automation
bash s3d/setup.sh                       # once per workspace, about 2 min; makes s3d/.v
cp -r s3d/moon s3d/NEW && cd s3d/NEW    # start from the Moon Short, then replace what is inside
P=../.v/bin/python
```

1. **Script** (section 8). About 100 words for 48 s (the Moon Short has 98), so the pictures and the music get room. Show it to him only if he asks.
2. **Voice.** One take of the whole script: ElevenLabs connector, model `eleven_v4`, voice dinesh2007 `XDHME09fRHRrwyhbMON6`, `generations_count 1`, feelings in square brackets in the text (yawn, whisper, shout, laugh). Never call it twice to retry. Save as `voice.mp3`.
3. **Cut the voice.** `$P ../engine/voice_map.py voice.mp3 map.png`, look at `map.png`, then fill the `PH` table in `vo.py`: source start, source end, time in the film, loudness, words with their start. Run `$P vo.py`. Cut on silences, not on ElevenLabs word times: those were up to 0.3 s late and chopped words.
4. **Scenes.** Write `film.py` (section 5). Look at stills all the time: `$P film.py 360 640 8 out.png 1.0 2.5 4.0`
5. **Test render in the cloud, whole film, small:** `s3d/render.sh NEW 540 960 8 0-1440 20`, then `s3d/fetch.sh status`, then `s3d/fetch.sh pic.mp4`. About 10 to 20 min. Make a contact sheet and look at every scene. Fix, and re-render only the changed frames (`0-525,705-840`).
6. **Sound.** Write `score.py` (section 6), run it, check with `../engine/meter.py` and `../engine/kw.py`.
7. **Edit.** Captions, day counter, whips, flashes in `final.py` (section 7). Stills: `$P final.py pic.mp4 mix.wav out.png 432 768 17 1.0 20.5`. Every cut frame by frame: `$P ../engine/cuts.py pic.mp4 out.png 5 14.5 26`
8. **Send him the preview video** (720x1280, under 25 MB). Do not wait for the big render.
9. **Full size:** `s3d/render.sh NEW 1080 1920 8 0-1440 40` (30 to 50 min), fetch, `$P final.py pic.mp4 mix.wav NEW.mp4 1080 1920 20`
10. **Check:** 1080x1920, 30 fps, right length, voice heard (`s3d/listen.sh NEW.mp4`), first and last frame match, verse text correct.
11. **Post** only after his yes (section 9).

## 5. Scenes cheat sheet (`film.py`)

Smallest working example, tested: `s3d/hello_scene.py`. Read that first, not the whole `film.py` (63 KB); grep `film.py` for one scene when you need a model.

A scene is a class with `t0,t1` and four methods: `build()` once, `update(t)` every frame, `cam(t)` returning `dict(loc,tgt,lens,f,focus)`, `post(t,cam)` returning finishing settings (`ray` light beams, `exp` brightness, `bl` glow, `line` outline). Add it to `SCENES`. x is right, y goes away from the camera, z is up, 1 unit = 1 m (the boy is 1.6 m).

| Need | Use |
|---|---|
| World | `fog(...)`, `world(...)`, `backdrop(sky(...),...,haze=(z,h))` (haze hides the horizon line), `cosmos()` for space |
| Materials | `ink` dark with gold rim, `paper` glowing, `glow` pure light, `toon` painted, `puffmat` smoke |
| Shapes | `box ball cyl tube lathe shape gridmesh ring plane`; big ones: `city mountains moonball globe cloudmesh` |
| Moving things | `Tower.grow(h)` stack grows, `Swirl.at(t)` sheets fly in, `motes/drift` dust, `birds/flap`, `puffs` smoke |
| Light | `sun point area` |
| Camera | `path(t,[(time,(x,y,z,tx,ty,tz)),...])`, add `hand(t)` for life and `shake(t,t0,amp)` for hits |
| The boy | `b=Boy(...)`; `p=act(t,[(0,1,POSE),(1.2,.4,POSE2,back)])`; set `p['loc']`, `p['rz']` (0 = faces camera, pi = from behind, pi/2 = faces right); `b.pose(t=t,**p)` |
| Crowd | `crowd_mesh(b,material)` freezes a pose; reuse the mesh for 100+ people |

Ready poses: `SIT LAZY LEAN REACH SHRUG CHIN UP RANT CROUCH WAVE AWE MOONSIT`, and `P(POSE,hR=(x,y,z))` to change one thing.

Best scenes to copy: `S_Field` (crowd, storm), `S_Fridge` (comedy), `S_City` and `S_Everest` (tower shoots up), `S_Space` (Earth with city lights), `S_Boom` (explosion), `S_Bed` + `S_Loop` (perfect loop).

## 6. Sound (`score.py`, instruments in `engine/syn.py`)

- 120 BPM. Put cuts and hits on the half-second grid. A length that is a multiple of 2 s loops in time.
- One short tune ("da da DAA, da da DAA") from the first second; it grows and becomes the beat at the drop. Drop = kick on every beat, distorted 808, tuned cowbell + santoor, dhol, claps.
- Sound for every action: paper snaps, whooshes on cuts, thuds, thunder, and **silence just before the biggest hit**.
- Targets: whole mix -14 LUFS; voice 6 dB or more above the music in every line (`meter.py`); melody about as loud as the drums (`kw.py`). In the first mix the tune was 15 dB too quiet and nobody would have heard it.

## 7. Edit (`final.py`)

- Captions appear word by word, white, spoken word gold, big words in capitals. Around y 1400 of 1920; lower than 1500 is hidden by YouTube's buttons. Move them (`CY`) when they cover the action.
- `UP` = whip-up cuts, `ZOOM` = zoom cuts, `PUNCH` = zoom hits, `DAYS` = the counter, `VERSE` = the card.
- The master is 10-bit and clean; grain is added here so dark skies do not band.

## 8. The formula that worked, and next ideas

Beat sheet of the Moon Short (48 s): **0 s** the ending first (Day 42, gold tower touching the Moon), rewind to Day 0 → **0.7 s** a lie everyone tells ("I'll start tomorrow") → **5 s** one tiny rule → **9 s** nothing happens, joke → **17.5 s** "this is where everyone quits" → **20 s** shouted turn → **21.5 s** drop, every 2 s bigger than the last → **34.5 s** false defeat → **37.5 s** whisper, silence → **39.5 s** BOOM → **42 s** calm, one line of meaning + verse → **46.5 s** last line runs into the first line.

Facts were checked by maths: 0.1 mm paper doubled 42 times = 439,805 km; the Moon is about 384,400 km away.

Next ideas (mine, he has not approved them):
1. **"Skip one day."** The same boy skips once; the tower falls, floor by floor. Pays off "Do not quit".
2. **"Two brothers, one rupee."** One takes a crore today, one takes a rupee doubled for 30 days. Who laughs last?
3. **"Your phone weighs 200 kg."** Every scroll adds weight until the floor breaks. He puts it down and floats.
4. **"The whole world shouts, one voice whispers."** A noisy street freezes; the Kurukshetra moment told as a boy before an exam.

## 9. Posting

- Slots 07:30, 13:00, 17:30, 20:00 IST. The daily task fills them; look at `queue/posted.json` and the channel first. A 3D Short can go in an extra slot, for example 21:30.
- **Ask him before posting a 3D Short.** He approved making them; he has not yet said when to post.
- How: put the mp4 (under 95 MB) on branch `media` as `shorts/NAME.mp4`, then add an item to `queue/queue.json` on `main` with `id, slot_ist, media_path, yt_title, yt_description, yt_tags, sha256, approved: true, checked: true`. His Mac (`poster/yt_own.py`, every 5 min, Mac awake) uploads it private and sets the time; YouTube publishes it.
- Never upload to YouTube through Composio (shared quota, and YouTube has removed uploads made that way). Never create `client_secret*.json` in his Downloads or `~/.gita_yt`: an old watcher would start uploading.

## 10. Traps already paid for

- Changing a pose dictionary in place moved the boy a little further every frame until he left the picture. `act()` now returns a copy; keep it that way.
- Render each scene in its own process (`chunk.py` does). Old scene data can leak into the next one.
- GitHub runs 20 jobs at once. A running render makes `listen.sh` wait. Artifacts live 3 days: fetch them.
- A cloud slice can hang. `chunk.py` restarts a stuck block; if a slice still fails, render those frames locally and join.
- Files over 100 MB cannot be pushed to GitHub.
- The camera can fly through a building or a wall: check the first 5 frames of every scene.
- `emission_sampling='NONE'` on glowing materials keeps renders fast. Keep it.
- ElevenLabs 401 = bad key (he fixes it). 404 voice_not_found = key from another account.

## 11. Do not

Touch the daily task, the slots or `ga/` while making a 3D Short · make or post `s047` to `s051` (old style, on hold) · spend a second voice take without asking · push to branch `render-3d` or `lab-3d` while a render you need is running (it cancels it) · post anything without his yes.

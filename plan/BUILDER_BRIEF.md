# Builder brief: one Gita Short (sNNN) for BhagavadGita Chronicles
You build ONE Short's data + sound, NOT the final render (the main chat renders in a queue). Be frugal with tokens:
read only what is listed (plan files are in the plan/ folder next to ga/ in the repo, or /home/claude/gita/plan in the main chat), write files with scripts, check pictures at small scale, at most 3 fix rounds.

Workdir: the ga/ folder (main chat: /home/claude/gita/src/ga; nightly sessions: /home/claude/gita-automation/ga) (shared with other builders). Python: `.venv/bin/python`. Never edit shared tools
(tools/fx.py, render2.py, voice_s001.py, voice_first.py, sfx.py, finish2.py, build_s002.py, cues_s002.py). Your files:
episodes/sNNN/*, tools/build_sNNN.py, tools/cues_sNNN.py. Never touch the ElevenLabs key file except through voice_first.py.
Never post, upload or message anyone.

Read first (once): plan/SERIES_PLAN.md row for your id (at /home/claude/gita/plan/SERIES_PLAN.md), tools/build_s002.py
(the template: copy its helpers and patterns), tools/cues_s002.py, episodes/s002/script.json (format incl. "tts" tags and "cap").

## Steps
1. ENGLISH RECIPE (from s033, Dinesh 9 Dec 2026). episodes/sNNN/script.json, same keys as episodes/s033/script.json (copy it as the
   template) incl. "lang": "en" and "voices": {"N": "PiugkJEYUcLFTilZkV22" (Dinesh (English), his own cloned voice),
   "krishna": "m5qndnI7u4OAdXhH0Mr5", "arjuna": "3Wxdd5OOkNks1q9m8yFK"}. EVERY line is English: narrator "N" speaks about the
   viewer's life; Krishna/Arjuna lines are ONLY faithful plain-English paraphrases of the cited verses (field "source"): keep the
   verse's own nouns and verbs (e.g. 9.26 says "water", not "a little water"; "offering", not "gift"); never put the modern
   application in Krishna's mouth. A narrator line that applies the verse to modern life says it is the narrator's reading.
   The SERIES_PLAN rows are written in Hindi: translate the idea, not word for word.
   HOOK FIRST: write 4-6 English first-line options (problem + payoff in the viewer's words; a concrete number, name or object;
   at most 8 spoken words so it is said within 3 s; tested with ig-reel beats.py on s033: a 12-word hook ran 4.3 s) to a file and run `.venv/bin/python tools/hookscore.py <file>`; use only the top one and only if it scores >= 80.
   Use the same line as yt_title if it is <= 60 chars. Example that scored 81: "Only ₹500 for the envelope, so you skipped the wedding?"
   "text" = clean English (word timing + captions; write numbers as words, e.g. "five hundred rupees"). "tts" = same text with
   ElevenLabs v4 audio tags, 1-2 per line: [curious] [sighs] [worried] [warmly] [calm] [reassuring] [playful] [whispers]
   [determined]. Never [frustrated]/[angry] on a line addressed to the viewer (it sounds like scolding in English).
   "cap" = English caption chunks [[text, word_index], ...]; the text may differ in form (e.g. "Only ₹500" over "Only five
   hundred rupees") but never in meaning; indices count whitespace tokens of "text" after replacing "…" with "… " and skipping
   punctuation-only tokens. 2-5 words per chunk, never ending on a bare connective (what, and, the...). Target 105-115 words.
   Last line = verse card line ("Gita, chapter nine, verse twenty-six. " + a short loop line that leads back to frame 1) with
   "verse_card" {ref_en, sa (Devanagari, two lines with ।/॥), en (Besant 1905 text from the plan)}. No verse numbers anywhere else.
2. `.venv/bin/python tools/voice_first.py episodes/sNNN` -> voice.wav + timeline.json (real word times) + captions.json.
   Then `.venv/bin/python tools/verify_voice.py episodes/sNNN` (Whisper word check). For any line it flags, fix the text or tags,
   delete only that line's takes/<line>.*, and rerun voice_first (it re-records only missing lines: CREDITS ARE LIMITED, never
   delete takes of lines that passed; at most 2 re-takes per Short). Duration must be <= 59.7 s (English target 48-56 s);
   if longer, shorten words (not meaning) the same way.
3. tools/build_sNNN.py (copy structure of build_s002.py): 22-28 shots, each cut `at(line, word)` on a real word; one
   idea-object per the plan (spark/flame/glints; fx.py supports spark "shape":"flame", "gkeys" brightness keys, glint
   "shape":"phone", glint "on":[a,b]); EVERY shot has a shining object. Rules: frame 1 shows the problem happening; no two
   neighbouring shots share size+staging+camera move; use wides, fulls, mediums, true face close-ups (zoom 5.2-6.6) and
   inserts; eased cameras only (EasedCam eases inout/out/whip_in/whip_out); acting on every line (presets WORRY SAD TENSE CALM
   HAPPY, hand kinds hn 0-5, arm_near gestures, blinks via eye 0->1); never pose value "look"; Krishna in front of the cosmic
   disc at most 2 shots; change locations (4 sets from the plan); last shot "loop" frames like shot 1.
   Engine facts: sets split battlefield dwaraka bedchamber palace_night gold_army seaside_army cosmic forest_clearing forest_ashram
   (floors 1462 1458 1470 1470 1470 1460 1450 1460 1450 1450). Standing scale-2 figure is 304 px tall, head centre 262 above floor.
   Seated/lying figures: joint tracking (who/joint) is unreliable -> place glints/sparks in world coords from a --debug still.
   Arjuna with pose bow_aim does NOT hold a bow (bow stays on his back) -> no archery for Arjuna; ekalavya holds his forest bow.
   Characters: krishna arjuna duryodhana dhrishtadyumna drona ekalavya clay_drona dhritarashtra sanjaya bhishma dog.
   speech: omit for the speaking character (mouth moves on its lines), speech=False for listeners.
4. Check: `.venv/bin/python tools/build_sNNN.py && .venv/bin/python tools/render2.py episodes/sNNN --stills 0.15,0.85 --scale 0.33 --cols 8 --out episodes/sNNN/stills.jpg`
   then Read the jpg. Fix: subject cut off, subject too tiny in a non-wide shot, empty frames, glints far from their target,
   bodies floating, two neighbouring shots alike. Use `--debug --only 3,7 --stills 0.5 --scale 0.4` for coordinates.
5. tools/cues_sNNN.py from cues_s002.py (shot names changed; sounds available: amb_night amb_battlefield amb_forest amb_cosmic
   amb_palace swish_soft swish_long whoosh_deep riser cloth_rustle bed_creak footstep_dirt footstep_stone sit_thump breath_sigh
   bow_creak bow_release arrow_fly arrow_thunk hand_clench wind_gust shimmer glint bell_soft chime_cloud bloom_pad boom_sub drum_low
   heartbeat tick phone_ping phone_buzz; continuous "bed" tanpura). Run it (writes sfx_master.wav).
6. episodes/sNNN/meta.json: {"id","yt_title" (plain everyday problem, no verse no., <=60 chars, from the plan),
   "yt_description" (2-3 plain lines + "#BhagavadGita #Krishna" + 2-3 topical hashtags; no verse numbers),
   "yt_tags" [8-12], "ig_caption" (from the plan)}.
7. `touch episodes/sNNN/READY`. Final reply <= 8 lines: duration, shot count, sets, idea-object, anything you could not do.

## Lessons from s003-s008 (read these)
- The engine ignores "prop" (no bow/mace/conch in hands, bow_slip draws no bow): draw objects with fx glints/spark only.
- Keep audio tags light (1-2 per line): tags add pauses; target 50-58 s.
- The verse card must stay on screen >= 7.5 s: start the first card shot on the last line's FIRST word or earlier
  (the main chat's tools/card_fix.py moves it if needed, but plan for it).
- Seated close-ups come out head-and-chest: for a true face close-up use a standing figure.
- Don't reuse an opening set used by the Short just before yours (posting order = id order).

## Fable notes (7 Dec night)
Looked at the s002 and s003 contact sheets (14 frames each). Verdict: s003 matches s002 on look, acting, caption style and shot-size variety, but is weaker in three places. Every next Short applies these:
1. **Idea-object must read in frame 1.** s002 opens on a medium shot with a big bright flame in the hand; s003 opens on a wide where the gold shine is a few pixels. Open on a medium or closer, with the idea-object at least about 1/12 of the frame width and brighter than anything else in the shot. In any wide, enlarge the object or add a halo so it is still the first thing the eye lands on.
2. **One staging at most twice (opening + loop).** s003 shows the same doorway two-shot (same set, same sizes, same sides) in 4 of 12 sampled frames. The middle of the Short must not return to the opening staging: change side, size or set.
3. **Verse card and captions.** Keep the card text on the plain dark card for its whole >= 7.5 s; never fade the next scene in under it (s003's last frame has the verse lying over the moon and domes, hard to read). Cut to the loop shot only after the text is gone. No one-word filler caption chunks ("So,"): 2-5 words per chunk, and a chunk never ends on a bare connective.

## Fable notes (9 Dec, first English Short s033: verdict SHIP; hook 9, big moment 8, variety 8, idea-object 7, card 7)
1. **The idea-object is always the hottest pixel.** In any shot containing it, keep the sun disc/sky at about 60% luminance or
   stage the object against the dark side; halo >= 1/12 frame width in close shots, >= 1/20 in wides. Rival lights (guests,
   army) only on dark ground at about 50% of the object's brightness. In s033 the gold_army sun outshone the leaf: avoid that.
2. **Captions always full white (or the gold keyword colour) with the dark stroke**, also on Krishna's lines; when a chunk sits
   over a bright sun or crowd, frame the shot so the caption band (y 1350-1650) is over dark ground.
3. **Wides: the main figure is >= 35% of frame height** and the ground line no higher than 85% of the frame (no dead black
   bottom quarter). Never let two silhouettes overlap into one blob: keep a visible gap between bodies.
4. Big moment on the key verse word between 50% and 75%, with a 0.8-1.0 s still breath before it (s033: "accept" at 53%).
5. (ig-reel beat check on s033) No spoken sentence longer than about 4 s: split long narrator lines into two lines (e.g. s033 l07 ran
   6.9 s). Run `python3 tools/beats.py <script.txt> --target <seconds>` if available; fix "hook past 3 s" and loop flags; ignore
   its "no number" flag when the caption shows the number (₹500) and its static-frame flag when shots cut inside the line.

## Lessons from the English re-edit of s003-s032 (9 Dec)
- hookscore.py counts any Capitalised mid-line word as "concrete": never capitalise to win points; judge the hook by a real
  viewer's first 3 s. The hook QUESTION must end by ~3 s (s014/s018 ran 5 s: too long).
- Words ElevenLabs/Whisper confuse: pills/bills, team/teen, reining/raining, verse/worst, reel/real, mine/mind, tamasic/domestic,
  rajasic. Prefer plain words; verify_voice now understands "2.3" citations, "Geeta", "%", and checks with the large model
  before flagging, so a CHECK is real.
- Krishna/Arjuna lines keep EVERY item the verse lists (s016 dropped two foods of 17.9 to save time: shorten narrator lines instead).

## Fable notes (9 Dec night, s034-s039)
1. **Repeat s038's peak and s037's chest flare: one BIG solid idea-object.** Solid shape or flare >= 1/6 frame width in mediums, >= 1/10 in wides. Stop thin dotted trails/lines (s034 sparkler, s039 chart zigzag): they vanish against the palace arch and the sun. A line-object needs 3x thicker dots plus a halo, and is never drawn over the crowd band.
2. **Colour-contrast the object with the set** (why s035's knot read): blue-white object on gold_army/seaside/battlefield, warm gold object on bedchamber/palace_night/cosmic. Never put the object inside or touching the sun/moon disc or the lit doorway: stage it on the opposite side of the figure, over plain sky.
3. **Wides: camera zoom never below 2.2** (standing figure 304 px x 2.2 = 35% of 1920) and floor line at 78-85% of frame. s034 shots 6/9/16 and s036 shots 3/8/15 had ~20% figures over a black bottom third: stop. A "wide" is 2 figures at zoom 2.2-2.6, not a far camera.
4. **At most 2 sun-on-horizon sets per Short** (gold_army, seaside_army, battlefield, forest read as one orange look: s035 and s038 were ~80% orange). Always include one blue set (bedchamber/palace_night) in the first 10 s and again after 60%; s037's palace window cut-ins are the model.
5. **Move the object: it changes at least 3 times** (size, position or brightness via gkeys) and peaks on the key verse word; s038's peak sat in the same top-left spot in 10 shots, s036's eyes worked because they multiplied then closed. The last story shot shows it resolved (dim, small or set down), and the loop shot restores frame 1.
6. **Length: write 112-120 words** (the English voice runs ~2.3 words/s; 105-110 words gave 47.4-49 s). Add the extra words as one more short narrator line after the verse (the practical step), never by padding Krishna. After voice_first, under 48.5 s is acceptable only if adding a line would need a 3rd re-take.

- **Re-anchor cuts after a language change (10 Dec 2026).** English lines are shorter than Hindi ones; cuts left on Hindi word numbers made 0.02-0.48 s flash shots (s032 had a 1-frame shot) and cue scripts with W[line][n] pointed past the end. After any re-voice: re-point every `at(line, word)` and every `W[...][n]` to the new words, keep the breath lead before the verse card short enough that the last shot keeps 0.6 s+, and run tools/short_shots.py (the runner gate now fails any shot under 0.5 s).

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
1. episodes/sNNN/script.json (same keys as s002). Lines: narrator "N" speaks about the viewer's life; Krishna/Arjuna lines
   are ONLY faithful Hindi paraphrases of the cited verses (field "source"). First line = the hook from the plan (payoff up front).
   "text" = clean Hindi (used for word timing + captions). "tts" = same text with ElevenLabs v4 audio tags to make it human
   (Dinesh's order): e.g. [curious] [sighs] [frustrated] [laughs] [gentle laugh] [warmly] [excited] [playful] [worried]
   [anxious] [whispers] [determined] [reassuring] [calm]. Krishna: calm/warm/gentle laugh, never shouty. 2-4 tags per line max.
   "cap" = English caption chunks [[text, hindi_word_index], ...] with increasing indices; word indices count whitespace tokens
   of "text" after replacing "…" with "… " and skipping tokens that are only punctuation (e.g. "—"). Last line = verse card
   line ("गीता, अध्याय X, श्लोक Y। ..." + a short loop line that leads back to frame 1) with "verse_card" {ref_en, sa (Devanagari,
   two lines with ।/॥), en (Besant 1905 text from the plan; if marked VERIFY keep the plan's text)}. No verse numbers anywhere else.
2. `.venv/bin/python tools/voice_first.py episodes/sNNN` -> voice.wav + timeline.json (real word times) + captions.json.
   Duration must be <= 59.7 s. If longer: shorten words (not meaning), delete episodes/sNNN/takes/<line>.* for changed lines, rerun.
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

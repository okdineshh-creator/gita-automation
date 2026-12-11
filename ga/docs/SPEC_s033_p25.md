# Build spec: s033 "Only ₹500 for the envelope" re-edit on the p25 kit (Fable, 11 Dec 2026)

Written for the Opus builder. Fable reviews the final contact sheet only. This file is also the template for every later re-edit spec.

## 0. What Dinesh decided today (binding)
- He loved the s032 p25 re-edit: fast pace, smooth animation, a reward for the viewer about every 5 seconds.
- He did NOT like that Arjuna and Krishna look different from the old Shorts. Decision: **old look, new animation**.
- Re-edits keep `script.json`, `voice.wav`, `timeline.json`, `captions.json` exactly. Only the picture and sound cues are new.
- Nothing is uploaded or posted. Output is a preview file only.

## 1. Job A: the cast (do this first, once, reusable)
Source of truth for the old look: `engine/engine3/puppets3.py` (readable source) and the old sheets
`episodes/s032/out/s032_sheet.jpg`, `episodes/s033/stills.jpg`. Read the Arjuna and Krishna drawing code there and carry the
*shapes* over, not the old rigging.

Add to `tools/p25.py` `human()` two kinds, `kind="arjuna"` and `kind="krishna"` (put shape data in a new `tools/p25_cast.py`
if that keeps p25.py small). Existing kinds and all existing pose keys must keep working: `build_s032_p25.py --stills auto`
and `build_s901_v4.py --stills auto` must still run without error.

What "old look" means, measured against the old sheets:
1. Proportions: slim. Head about 1/6.5 of standing height; shoulders narrow; torso tapers to the waist; long thin limbs
   (upper arm width about 60% of the current p25 arm). No slab torso.
2. Head: the old fine profile (forehead, nose, lips, chin as one curve), hair bun at the back, closed-arc eye that can open
   (keep p25's blink, look and brow). Jaw still moves on speech.
3. Arjuna's crown: the old multi-point crown with small jewels on the points, not the 5-spike p25 "prince" crown.
4. Krishna: old crown plus the peacock feather on a THIN stem with a clear eye disc (ring, blue centre). It must read as a
   feather at tile size 270 px, never a stalk. Flute or garland only if puppets3.py has them.
5. Jewellery: small bright sparkle points (necklace, armlets, waist), 30-40% of the current dot size, a few of them twinkling.
   Not rows of big dots.
6. Keep from p25: hands (open / fist / reach), cloth, shawl and hair that hang and lag, lit rim, smear.

Acceptance for Job A (make this image, look at it, fix, then go on): `/home/claude/out/cast_check.jpg`, one row old
(crops from the two old sheets), one row new: Arjuna standing, Arjuna seated, Arjuna close-up, Krishna standing with raised
palm, Krishna close-up. At a glance the new row must read as the same two people as the old row.

## 2. Job B: the film
`tools/build_s033_p25.py`, pattern = `build_s032_p25.py`. All cut and action times from `at("lNN", word_index)`, never typed
seconds. Put this film's sets and props in a new `tools/p25_sets.py` (functions `wedding_hall`, `gift`, `leaf`, `grove`,
`glow_void`) and import them, so the next build file only lists shots. Do not refactor the s032 / s901 build files now.

Lesson: an offering is measured by the devotion in it, not its price (Gita 9.26). Viewer = Arjuna. Idea-object = a small
leaf of light in his palm (emerald-lime; that green is used for nothing else). It is the hottest pixel whenever it is on screen.
Light: one warm gold key from screen-right (the hall door). Hall and Krishna are always screen-right; shame moves left; the
return moves left to right. Colours: sandstone ivory, deep indigo, warm gold. All sets are new drawings (no bedchamber, no
well, no terrace from s032).

Shot plan. One row per picture; R = the reward the viewer gets at that moment. Rewards are never more than 5 s apart.

| # | words (line, cue word) | subject, size | action ON the cue word | camera | R |
|---|---|---|---|---|---|
| 1 | l01 "Only five hundred rupees?" | Arjuna's open palm + leaf, close-up, face above it | palm already rising in frame 0; leaf flickers on "five hundred"; brow sad | slow push, handheld drift | hook picture |
| 2 | l01 "So you **skipped** the wedding?" | Arjuna medium, hall door glowing far right | fist snaps shut on "skipped", light cut to a slit; head turns left | whip left on "skipped" | snap |
| 3 | l02 "Your cousins bring a **mixer-grinder**" | guest 1 with a huge gold box, full | box pops up (back ease) on "mixer-grinder", guest's chest out | bump in on the pop | pop 1 |
| 4 | l02 "and a **silver set**." | guest 2 with a tall silver stack | stack fans up piece by piece, last piece on "set" | whip right, same direction | pop 2 |
| 5 | l02 "Yours fits in **one hand**," | insert: his hand, leaf tiny beside the gold glow | fingers open on "one hand" | fast push to the hand | contrast |
| 6 | l02 "so you **hide** it." | Arjuna medium-full among bright gifts | hand goes behind his back on "hide", his own light goes out, shoulders drop | pull back, he shrinks in frame | low point |
| 7 | l03 "Now hear what **Krishna** himself said he accepts." | grove at dusk; feather first, tilt down to Krishna's face | Krishna's eye opens on "Krishna"; palm starts to rise on "accepts" | dip in, tilt down, land on "Krishna" | reveal |
| 8 | l04 "a **leaf**, a **flower**, a **fruit**, or **water**" | Krishna's open palm, close; four small lights arrive | one light lands on each of the four words, each from a new side; water is a drop with a ring | step closer on every word (4 steps), small shake each | 4 beats |
| 9 | l05 "that offering, made with devotion by a **pure heart**," | Arjuna full, facing right, both hands coming forward | chest glow rises on "pure heart"; then 0.8 s near-still breath, drift only | slow push | breath |
| 10 | l05 "I **accept**." | two hands: Krishna's palm meets the leaf, close-up | contact exactly on "accept": flash (max 0.38), leaf flares brighter than every gold light, Krishna's small smile | zoom punch + shake 30 | BIG MOMENT |
| 11 | l06 "A leaf. Water. **No price** in that list." | the gifts from shots 3-4, price tags hanging | tags drop off on "No price", gold dims to half | whip left to right across both gifts | payoff |
| 12 | l06 "Only **devotion**." | leaf alone, glow void | leaf swells, sparkle on "devotion" | push in | glow |
| 13 | l07 "That verse is about offerings to God. I carry it to **weddings** too." | Arjuna outside the hall door, back to us, door glowing right | he turns toward the door on "weddings" | dip in, slow track right | turn |
| 14 | l07 "Hold your small gift out with **both hands**." | Arjuna medium, front three-quarter | both hands lift the leaf on "both hands", it lights his face | push in | lift |
| 15 | l07 "Walk in, **head up**." | Arjuna full, walking left to right into the hall | chin lifts on "head up"; guests turn to look | track with him, whip on "head up" | arrival |
| 16 | l08 card | source card text over the living, dimmed hall wide (he keeps walking in, gives the leaf) | hands meet on "show up" | slow pull back, drift 0.5 | card |
| 17 | loop | replays shot 1 at `t - D` | last frame == first frame | whip into it | loop |

Rules that fail the build if broken (all from SHORT_RECIPE_V3_P25.md): shortest shot 1.2 s; subject 40-70% of frame; no two
neighbouring shots with the same size + staging + move; nothing pops, teleports or passes through a solid; every impulse is
0 at its start; captions stay clear (keep the lower third calm around y 1500); Krishna only speaks the verse lines; guests
are distinct silhouettes (different height, headgear, build), never pegs; Krishna in front of a disc at most twice.

## 3. Checks, in this order (look at each image yourself; at most 6 sheets in total to save usage)
1. `cast_check.jpg` (Job A).
2. `--stills auto` sheet: every frame reads; fix.
3. `--strip` around shot 2 (fist), shot 10 (accept), shot 15 (walk): no jump, no limb through a body.
4. `--check` prints `failing: 0`.
5. `--fps 60` render -> `--cues` -> `tools/sfx.py` -> `tools/finish25.py` with the existing voice.wav and captions.
6. One frame per shot from the FINISHED mp4 (captions on) -> `/home/claude/out/s033_final_shots.jpg`.

## 4. Deliver
- `/home/claude/out/s033_envelope_p25_PREVIEW.mp4` (1080x1920, 60 fps), `/home/claude/out/cast_check.jpg`,
  `/home/claude/out/s033_final_shots.jpg`.
- Commit code and this spec on branch `preview-s900-s901` and push (`git -c push.negotiate=true push origin preview-s900-s901`).
  No media in git. No upload, no post, no queue change.
- Report in under 15 lines: file paths, the `--check` last line, loudness, the three weakest things you would still fix.

# SPEC s903: "Krishna Didn't Kill Ashwatthama. He Did Something Worse." (12 Dec 2026)
Director: Fable. Builder: one Opus agent. Kit: `tools/p25.py` (+ `p25_cast.py`, `p25_sets.py`). Pattern to copy: `tools/build_s902.py` and `tools/build_s901_v4.py`.
Read first: `docs/SHORT_RECIPE_V3_P25.md`, `docs/critique_log_add.md`. Script: `episodes/s903/script.json` (15 lines, final wording; do not change words).
`episodes/s903/timeline.json` is a DRAFT. The real voice arrives later and replaces it, so EVERY cut and every action must be tied to
words with `at("lNN", wordIndex)` style lookups, never typed seconds. The film must re-time itself when timeline.json changes.

## What this Short is testing
First story-format Short (a character, a crime, a curse) instead of a daily-life problem. It must hold a stranger for ~65 s.
Dinesh's asks tonight: more expression, movement and body language; when the story explains something, the scene shifts THROUGH a relevant object;
nothing AI-looking; no glitches.

## Idea-object (hottest pixel in every shot it is in)
The JEWEL in Ashwatthama's forehead: cool blue-white, own halo + sparkle. After he gives it up it becomes the WOUND: a dull red ember that pulses slowly.
Object-shift rule for this film: at least 5 cuts are match cuts on a round glow at the same screen position and size:
wound -> moon, jewel -> torch flame, torch/lamps -> dawn sun, burning grass blade -> streak in the sky -> glow in the womb, jewel in the open palm -> wound.

## Cast (same shadow-puppet theme; rim-lit ink figures)
- ASHWATTHAMA (new puppet, built on `p25.human` / the `puppet` helper): tall warrior, topknot + long hair, short beard, chest armour, the jewel on the forehead.
  Two states: WARRIOR (jewel bright) and WANDERER (shawl hooded over the head, bent, staff, ember wound, slower).
- KRISHNA: the OLD-LOOK cast from `tools/p25_cast.py` exactly as it is (peacock feather, flute at the waist). Do not redesign him.
  The narrator speaks Krishna's curse, so Krishna's MOUTH STAYS CLOSED in every shot (no jaw animation at all: this removes the jaw glitch Dinesh reported on s033). He acts with eyes, brow, head turn and arm.
- Extras as plain rim-lit figures: Draupadi (veiled, kneeling), Uttara (veiled, standing, hands over belly), Bhima's open hand (hand insert only), villagers (backs turning away), sleeping forms under cloth.
- Nothing graphic: no blood, no bodies shown being struck. The killing is told with lamps going out.

## Sets (each used once unless noted; every set in parallax layers: sky, far, subject, foreground)
A. MOOR at night, huge moon, blowing ash (hook, line 12b, loop).
B. BATTLEFIELD at dusk: broken chariot wheel, fallen banners, crows on poles.
C. CAMP at night: rows of tents, torches, five small oil lamps in a row in front of one tent.
D. GREY DAWN in the camp: the same five lamps, now smoke threads.
E. RIVERBANK by a sage's hut: reeds and tall grass, water glints, chariot dust behind.
F. SKY: the weapon's streak crossing clouds.
G. INNER ROOM: lamp niche, curtain; Uttara.
H. THE CURSE GROUND: riverbank again but low angle, storm light, Krishna against the sky.
I. TIME PASSING: one hill line; sun and moon wheel across the sky as arcs; seasons change colour.
J. VILLAGE WELL: villagers' backs, a door shutting.
K. ROAD TODAY: the wanderer on a ridge; far below a temple spire and one thin line of tiny moving headlights (the only modern thing in the film; keep it small and far).
L. THREE GATES: a rock wall with three dark doorways that can each flare red (card background, living and dim).

## Shot list (one block per line; split as shown; average about 2 s, shortest 1.2 s)
| line | words | shot | subject + acting (lands on the stressed word) | camera |
|---|---|---|---|---|
| l01 | "Krishna didn't kill Ashwatthama." | 1 ECU, set A | WANDERER's face in the hood, three-quarter. Ember wound pulses. Eye is shut, OPENS and looks into the lens on "Ashwatthama". Hair and hood move in wind. Moving from frame 0. | slow push-in, handheld drift |
| l01 | "He did something worse." | 2 extreme wide, set A | whip out: he is a tiny figure walking under a giant moon (moon sits where the wound was = match). Lands on "worse". | whip-out then settle |
| l02 | "The war was over." | 3 wide, set B | banners sag, a crow lands on a wheel on "over" | slow lateral track |
| l02 | "His side had lost." | 4 medium, set B | WARRIOR on one knee, head down; on "lost" his fist closes and his head snaps up, jewel flares | push-in to the jewel |
| l03 | "So that night, he walked into the enemy camp..." | 5 full, set C | jewel -> torch flame match cut. He walks in between tents, sword low, shoulders forward; his shadow slides over tent cloth | track with him, left to right |
| l03 | "while they slept." | 6 close, set C | inside glow of one tent: sleeping forms breathe slowly; his shadow rises across the cloth on "slept" | slow creep-in |
| l04 | "By morning, the five sons of Draupadi" | 7 close, set C | the five oil lamps in a row: they go out ONE BY ONE, left to right, the last on "Draupadi" | slide along the row |
| l04 | "were dead." | 8 medium, set D | grey dawn: Draupadi kneeling, hands rise to her face, shoulders shake; smoke threads from five lamps | static with slow sink; cold palette |
| l05 | "The Pandavas hunted him down." | 9 wide, set E | chariot wheels and horse legs tear through reeds, dust | fast whip pan left to right, motion blur |
| l05 | "Cornered, he picked up a blade of grass..." | 10 medium then insert, set E | he backs to the water, looks left/right (cornered), chest heaving; INSERT: his left hand plucks one blade on "grass" | snap zoom to the hand |
| l06 | "and turned it into a weapon of the gods." | 11 close, set E | light climbs the blade from his fingers to the tip; on "weapon" it ignites white-gold; his face lit from below, eyes wide, teeth set | zoom blur + impact shake (flash max 0.38 for 0.22 s) |
| l07 | "Then he aimed it at a child" | 12 wide, set F | he throws; the streak crosses the sky | whip follow, left to right |
| l07 | "still in the womb." | 13 medium, set G | streak -> womb glow match. Uttara, hands over belly, a small curled warm light inside; she turns to the window as the room lights up; on "womb" the inner light flickers | slow push-in |
| l08 | "Krishna promised the child would live." | 14 medium, set G | Krishna's open hand enters above her (abhaya gesture); on "live" the inner light steadies and turns gold | gentle rise |
| l08 | "Then he turned to Ashwatthama." | 15 close, set H | Krishna's head turns toward the lens, brow lowers, eyes narrow on "turned" | slow push; then 0.8 s of held silence (the breath before the hit) |
| l09 | "For three thousand years, you will wander this earth." | 16 low-angle medium, set H then 17 set I | 16: Krishna's arm sweeps out and points on "three". 17: sun and moon wheel across the sky again and again while the WANDERER walks on the hill line, bending lower each pass; jewel is gone | 16 low angle; 17 locked wide so the wheeling reads |
| l09 | "Alone." | 18 extreme wide, set I/A | one dot of a man in an empty plain. Nothing else moves | dead still for the word |
| l09 | "With no one to speak to." | 19 medium, set J | he lifts a hand toward villagers at a well; they turn their backs, a door shuts on "speak"; his hand lowers slowly | slight pull-back |
| l10 | "He was born with a jewel in his forehead." | 20 ECU | the JEWEL bright on a young face (no hood, hopeful eyes, soft brow), sparkle | slow orbit feel (parallax) |
| l10 | "It kept away weapons, disease, and hunger." | 21 medium, three beats | "weapons": an arrow shatters on a bubble of light around him. "disease": dark mist curls back. "hunger": an empty bowl in his hand fills with warm light. Each lands on its word | three small punch-ins |
| l11 | "That night, he had to give it up." | 22 insert | his own hand at his forehead; the jewel comes away; the light LEAVES his face and travels to Bhima's big open palm on "up" | follow the light |
| l12 | "Believers say the wound never healed..." | 23 ECU | palm jewel -> wound match: the ember wound, same framing as shot 1; he winces on "never" | slow push |
| l12 | "and that he is still walking, even today." | 24 wide, set K | the WANDERER crosses the ridge with his staff; on "today" the line of tiny headlights slides along the valley | slow track |
| l13 | "He wasn't born a monster." | 25 close | young bright face cross-fades into the hooded face (same position) | locked |
| l13 | "One night of rage did this." | 26 medium, set C memory | red torch flare (max 0.38), his fist with the sword, then back to the hooded face lowering | one shake on "rage" |
| l14 | "Krishna names three gates to hell: lust, anger, and greed." | 27 wide, set L (card over it) | WANDERER walks slowly past three doorways (ONE STEP PER SECOND, stride matched to ground speed). Each gate flares on its word: lust, anger, greed | very slow pull-back; picture dimmed for the card |
| l15 | "So no... Krishna didn't kill him." | 28 ECU, set A | the hook shot again: replay the hook's function at `t - D` so the LAST FRAME EQUALS THE FIRST | drift fades to zero at both ends |

## Hard rules (a shot failing any of these is not done)
1. Subject 40-70% of frame height except the deliberate tiny-figure shots (2, 18, 24).
2. First frame: moving close-up, caption already on. Captions sit at y 1500; keep faces, hands and the idea-object out of y 1380-1640 and out of the top 300 px during the card.
3. Every motion eased; every impulse 0 at its start; nothing teleports, pops or passes through a solid; no fast legs.
4. No two neighbouring shots share size + staging + camera move.
5. Eyes blink; brows and hands act on every line (sad, tense, angry, afraid, calm are all used at least once).
6. `--check` prints `failing: 0`. Look at `--stills` for every shot and `--strip` around every hit, match cut and whip.
7. Do NOT run the full 60 fps render. Stop after stills + strips + check and report. The director reviews first and the real voice re-times the film.

## Deliver
- `tools/build_s903.py` (runs as `python tools/build_s903.py episodes/s903 --check | --stills ... | --strip a,b | --fps 60 --out ...| --cues`).
- One contact sheet PNG of all shots (one mid-shot still each, labelled with shot number and line) at `episodes/s903/contact.png`, at most 2400 px wide.
- Strips for: the opening 1.5 s, the lamps going out, the grass igniting, the jewel leaving the forehead, the loop (last 0.5 s + first 0.5 s).
- A short report: what was built, anything in this spec you could not do and what you did instead, check output, render-time estimate for 60 fps.

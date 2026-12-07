# Old engine (engine3) cheat sheet, rebuilt 7 Dec 2026 from the compiled files
shots.json: {"shots":[{name, at (0 | seconds | {line, word, lead}), set, set_args, camera [[cx,cy,zoom],[cx,cy,zoom]], size (wide|medium),
  cast:[{character, x, y?, scale, support (floor|couch|stool|throne|chariot), pose, adjust{}, face (-1|1), prop, speech (False | {line,from,to}), actions, seed, anchor, glow_k, depth, blur}],
  before/after effects [[name, args...]], chariot [x, scale], verse_card (line id), dissolve, hold_end, track}, ..., {name, at, loop:true}]}
actions: [name, start_s, duration_s, {pose values}, easing]; walk: ["walk", start, dur, {"from":x,"to":x}]
easing: ease big soft quick lin smooth
sets: split battlefield dwaraka bedchamber palace_night gold_army seaside_army cosmic forest_clearing forest_ashram
characters: krishna arjuna duryodhana dhrishtadyumna drona ekalavya clay_drona dhritarashtra sanjaya bhishma dog
poses: stand namaste open_palms sit sit_throne blow_conch bow_slip sit_up lie kneel mace_ready bow_aim reins listen pranam kneel_offer right_hand bow_drawn bow_released
actions: pose divine_sight sit sit_throne blow_conch bow_slip kneel namaste bow lie sit_up raise_weapon raise_crown open_palms draw_bow release_bow listen pranam kneel_offer right_hand bark
effects: focus(t_land,ramp,a) bloom(start,dur,x,y,radius,opacity) grass(depth,blur,y,x0,x1,seed,scale) split_fg chamber_fg(x) terrace_fg stool(x,top,width) throne(x,scale,face)
  departing_army embers(depth,seed,count,cx,cy) dust(depth,seed,count) target_tree(x,y,scale) arrow_flight(start,dur,[x,y],[x,y])
timeline.json lines: who = "N" (narrator) or the character name (drives that puppet's mouth). A scale-2 figure is ~304 world px tall.
script.json: lines[{id, who, text, en, verse_card{ref_en, sa, en}}], caption_keywords, sound{cues[{line, word, layers[{sound, gain, offset}]}]}
sounds: bell boom chime_cloud clang conch drum pad swell thud whoosh
Gotchas: float cut times must be snapped to a frame; a cut needs its own first frame sampled just inside the shot; effects are flat lists.

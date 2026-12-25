# HOW TO MAKE A VIDEO WITH THE PUPPET KIT (read this, nothing else)

Everything lives in `GitaFolder/tholu` on Dinesh's Mac. Drawing, music and joining cost no Claude usage: they are scripts.
Start every command with: `cd ~/GitaFolder/tholu && . .venv/bin/activate`

## A Short, start to end (aim: under 5,000 tokens of writing)
1. **Folder.** `mkdir -p episodes/ep03/vo`
2. **script.txt.** Copy the layout of `episodes/ep02/script.txt`: one `[c1]` block per idea, line 1 Hindi, line 2 the same words in Roman letters, `|` = new caption line, CAPITALS = yellow word.
   Check: `python draw/make.py episodes/ep03 words` (it stops if the two lines don't have the same number of words).
   Spell names so the voice says them right: `काल यवन`, `रण छोड़` (two words).
3. **Voice.** One wav per block: `vo/c1.wav`, `vo/c2.wav` ... From best to worst:
   a) Dinesh records it himself in one take, two silent seconds between blocks: `python draw/make.py episodes/ep03 split recording.wav`
   b) his ElevenLabs voice (Hindi text, one request per block);
   c) free copy of his voice: slow (about 15 to 25 minutes for one Short), close other apps first: `python draw/say.py episodes/ep03`
   Then: `python draw/make.py episodes/ep03 voice` -> exact word times. (First time only: this downloads the word-timing tool Whisper large-v3-turbo, 1.6 GB, from Hugging Face into `models/`. Ask Dinesh before that first run.) No voice yet? It guesses times, so the picture can be built first.
4. **shots.py.** Copy `episodes/ep02/shots.py` and change the list. Rules under "Shot list".
5. **Look once.** `python episodes/ep03/shots.py sheet` -> open `sheet.jpg` ONE time, fix what is wrong, look only at changed shots: `python episodes/ep03/shots.py stills 12.4 30.1`
6. **Finish.** `python draw/make.py episodes/ep03 sound` then `caffeinate -i python draw/make.py episodes/ep03 film` -> `final.mp4` and `check.jpg`. Look at `check.jpg` once. Send Dinesh the film. (Drawing 70 seconds takes about 9 minutes on his Mac.)

## Shot list
Moments are `'c3:5'` = sixth word of block 3 (counting starts at 0; `make.py ... voice` prints every number).
```
E.use(29,'c2:3','c2:8',mood='war')                        library shot 29 (see CATALOGUE.jpg), stretched over these words
E.use(12,'c1:0','c1:6',swap={'KAAL':'RAVANA'},hit='c1:3') same shot, other puppet, its peak lands on that word
E.new('c4:0','c4:9','palace',[A('RAM',-200,'stand point@c4:3'),A('SITA',230,'pray',face='left')],cam='push',size='full',fx='halo',hit='c4:3')
E.tag('KARNA','c2:1','c2:3')                              leather name plate
```
- **Puppets:** KRISHNA BALKRISHNA RAM LAKSHMAN SITA HANUMAN RAVANA SHIVA ARJUNA KARNA BHISHMA DRAUPADI RISHI KING KINGOLD QUEEN CHILD INDRA DEVA KAAL ASURA ASURA2 FRIEND MAN MAN2 MODERN MODERNW
- **Worlds:** heaven cave war day dusk night mathura palace kailash forest sea cosmos city room, and plain colours red gold blue violet green
- **Poses:** stand calm talk tell point up pray bow bless fist arms shock laugh sad think tired weapon raise_ aim sleepy kneel sit. `'stand shock@c2:4'` changes pose on that word.
- **Props:** prop='sword' 'bow' 'trident' 'mace' 'stick'. **Extras:** talk=True (mouth follows the voice), run_=2.5, walk=120, burn='c5:2' (turns to ash), fade='in', sc=0.6, x or sc can move: `x=go(E,('c1:0',-300),('c1:5',200))`
- **cam:** push pull left right rise fall swing still. **size:** wide full mid near. **fx:** gold embers dust leaves rays halo bolt impact smoke whip flash
- **mood** picks the music: gold war run dark night calm holy sad none (default follows the world).
- A new shot about every 2 seconds. Never the same world, size and camera twice in a row. One `hit` in every important line. First shot moves from frame 1.
- Only 2 or 3 shots per Short should need special drawing (`draw=`). Copy the small functions in ep02.
- Krishna, Ram, Shiva: calm poses only (calm bless talk pray stand). Never laugh, shock, tired or burn on a god. No extreme close-ups of faces.

## A sleep video (aim: under 10,000 tokens, almost all of it the script)
1. Copy `long/` to `sleep/02_name/`. Write `script.py`: 45 to 55 short calm lines `(id, scene, pause, text)`. Keep the order: hook with the same pain as the Short, story, what it means tonight, five Gita lines, body relax, good night.
2. Keep `long/seg` where it is: scenes are already drawn there as 24-second loops (night wheel home lamp cave ages ridge light names came path river leaf1-6 cave2). Reuse them; add 2 or 3 new scenes per video in `draw/film_long.py`.
3. Voice per line into `vo/`, then: `python build.py plan`, `python build.py pieces --jobs 5`, `python build.py sound`, `python build.py srt`, `python build.py film out.mp4`

## If something breaks
Read the last line of the error, fix that one thing, run the same command again: finished parts are kept. Never delete files: move them to `old/`. Never draw while the voice engine runs: the Mac runs out of memory.

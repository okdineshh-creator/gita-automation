# Convert a finished Hindi Short to English (Dinesh, 9 Dec 2026): "do not start from scratch, work on what you have"
Shots, sets, acting, sound design stay. Only the spoken lines become English (Dinesh (English) voice), plus a stronger hook.
Workdir ga/ ; python .venv/bin/python ; never print/commit tools/elevenlabs.key ; touch only your Short's files.

1. `python3 -I tools/en_convert.py prep sNNN` shows every line (Hindi words with indices + the existing reviewed English `en`)
   and every Hindi word a cut hangs on.
2. Write episodes/sNNN/en_plan.json (format in the tool's docstring). Rules:
   - SAME line ids, same order, same speaker; you may put several short sentences in one line, never add/remove lines.
   - l01 = hook. First sentence = the hook question, at most 9 spoken words (said within ~3 s), the viewer's problem in their
     words with something concrete (number, object, person). Keep the SAME problem the Hindi l01 shows (frame 1 shows it).
     Write 4-6 options to a file, run `.venv/bin/python tools/hookscore.py <file>`; use the best, only if >= 80 (rewrite
     until one is). Anything else l01 said (e.g. "Krishna called this road dangerous.") stays as a 2nd sentence.
   - Krishna/Arjuna lines: start from `en`; it is already checked against the verse. Plain modern English, faithful: keep the
     verse's own nouns/verbs, add nothing, never put the modern application in their mouth.
   - Narrator lines: start from `en`, tighten. No sentence longer than ~11 words (4 s); split with full stops instead.
     Numbers as words in "text" (captions may show "₹500" via the optional "cap" override). Total length 45-58 s.
   - Last line (verse card): "Gita, chapter <n>, verse <n>." then a short loop line that repeats a word from the hook.
   - "tts" = same words + 1-2 ElevenLabs v4 tags per line ([curious] [sighs] [worried] [warmly] [calm] [reassuring]
     [playful] [whispers] [determined]). Never [angry]/[frustrated] on a line spoken to the viewer.
   - "map": every Hindi index listed under "cut on" -> the index of the English word carrying the same idea/moment
     (English index = whitespace token position after "…" -> "… ", punctuation-only tokens skipped). If that word has no
     English twin, use the first word of the English phrase that carries the idea. Variable references -> "patches".
   - "meta": yt_title = the hook question if <= 60 chars (no verse numbers anywhere in title/description), yt_description
     and ig_caption adapted from meta.json to the new hook (English, 3-5 hashtags, no "hindi" tags).
3. `python3 -I tools/en_convert.py apply sNNN episodes/sNNN/en_plan.json` (fix and rerun if it says NOT APPLIED).
4. `.venv/bin/python tools/voice_first.py episodes/sNNN` then the word check
   `<whisper python> -I tools/verify_voice.py episodes/sNNN`. For a CHECK line: change that line's words/tags (e.g. give a
   misheard word more context), delete ONLY episodes/sNNN/takes/<line>.*, rerun both. ElevenLabs credits are scarce:
   never delete takes of lines that passed; at most 2 re-takes per Short; if still failing, stop and report.
   verify_voice already asks the large Whisper model before flagging, so a CHECK is real: do not run extra models yourself.
   If the voice said a different word with the SAME meaning (e.g. "calls" for "called"), change the script text/cap to
   match the audio instead of paying for a re-take. en_convert.py apply can be re-run safely after editing en_plan.json.
5. When the word check passes (voice_check.txt says {"bad": []}), `touch episodes/sNNN/EN_VOICED`: a runner on this Mac then
   renders and ships it. Do NOT render, do not git commit/push. Report in <= 6 lines: hook + score, duration, re-takes used, anything you were unsure about.
6. Be brief: read only the brief and the prep output; no exploring other files. Batch: when given several Shorts, do them
   one after another with the same rules (voice runs one at a time).

## Lessons from the English re-edit of s003-s032 (9 Dec)
- hookscore.py counts any Capitalised mid-line word as "concrete": never capitalise to win points; judge the hook by a real
  viewer's first 3 s. The hook QUESTION must end by ~3 s (s014/s018 ran 5 s: too long).
- Words ElevenLabs/Whisper confuse: pills/bills, team/teen, reining/raining, verse/worst, reel/real, mine/mind, tamasic/domestic,
  rajasic. Prefer plain words; verify_voice now understands "2.3" citations, "Geeta", "%", and checks with the large model
  before flagging, so a CHECK is real.
- Krishna/Arjuna lines keep EVERY item the verse lists (s016 dropped two foods of 17.9 to save time: shorten narrator lines instead).

- **Re-anchor cuts after a language change (10 Dec 2026).** English lines are shorter than Hindi ones; cuts left on Hindi word numbers made 0.02-0.48 s flash shots (s032 had a 1-frame shot) and cue scripts with W[line][n] pointed past the end. After any re-voice: re-point every `at(line, word)` and every `W[...][n]` to the new words, keep the breath lead before the verse card short enough that the last shot keeps 0.6 s+, and run tools/short_shots.py (the runner gate now fails any shot under 0.5 s).

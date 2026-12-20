# HANDOFF — Master Short "Nani's Pot" (20 Dec 2026, 22:40 IST)

Owner: Dinesh. Reply in short, simple English. End every reply with a health line ("N% health").
Read first: `ga/docs/MASTER_SHORT_BRIEF.md`, `ga/docs/DAILY_BATCH.md`. Never delete anything (old files -> GitaFolder/_bin/<date>/).

## Status
- DONE: song beat analysis, story, character redesign, 60 fps style test (Dinesh liked the animation but said it had "no feel"), final timeline below.
- WAITING: Dinesh's OK on the timeline below (he last said: length doesn't matter, the hook is dropped inside a storytelling Short).
- NEXT: write `ga/episodes/s906/script.json` (lines + cap chunks + verse_card) -> ONE voice take (ElevenLabs `creative_generate_speech`, model eleven_v4,
  voice dinesh2007 `XDHME09fRHRrwyhbMON6`, generations_count 1, never retry) -> word times -> build the full film on the beat grid -> render 60 fps
  -> check voice audible (volumedetect mean > -30 dB) -> send the rough cut as a VIDEO -> after approval, upload private + publishAt (DAILY_BATCH upload steps).
- The final file must have NO song in it (Dinesh adds it in the YouTube app). No lyrics in captions. Previews may include the song so he can check the sync.

## Song (New_Computers_Demo.mp3, 151.6 s; Dinesh must re-attach it, it is not in the repo)
- 99.4 BPM, beat 0.604 s, bar 2.416 s. Beats/downbeats: `ga/master_short/beats.json` (song time).
- Sections: 0-23.7 quiet build (no sub) | 23.7 bass in | **50.46 = THE HOOK: 808 sub-bass drop (sub energy x2)**, 4 bars to 60.14 |
  60.14 switch | 69.87 hi-hat lift | second sub hook 128.3.
- **YouTube app: set song start to 0:26.1** -> drop lands at video **0:24.3** (42% of the Short = where viewers swiped away before).
- Video bar starts (= song downbeat - 26.12): 0, 2.44, 4.86, 7.32, 9.73, 12.17, 14.61, 17.05, 19.46, 21.90, **24.34 DROP**, 26.75, 29.14, 31.63,
  34.02, 36.50, 38.90, 41.33, 43.75, 46.23, 48.67, 51.09, 53.52, 55.99, 58.42.

## Look (approved direction)
- s905 house style: black silhouettes + hot rim line on the lit side, white almond side-eye, BRIGHT glowing skies (neon purple city night,
  golden/pink sunrise with rays), particles, quarter-size bloom. Adult proportions, NOT childish. Crisp, 60 fps.
- Cast (identity only from ChatGPT sheets, drawn in our style): DINESH (main, fluffy curls, hoodie, headphones round neck, cyan #2FB5A6 accent),
  NANI (bun, round gold glasses, saree, gold accent, holds a saffron Gita book, brass watering can), KABIR (cap with brim, amber accent).
- Code: `ga/master_short/test60.py` (cairo puppet(), bedroom(), balcony(), pot() with sprout, counter_card(), drops(), particles(), bloom).
  Run: `python3 test60.py | ffmpeg -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - ...` ; `python3 test60.py stills 25.0 29.5` for stills.
  Known fixes still needed: pot reads dark on dark (put it against the sky), water drops faint, needs FEEL: camera shake on 808 hits,
  punch-ins every beat, slow-mo into the drop, black+silence half-bar before drop, colour flashes, light leaks, speed-ramp on the counter,
  low whoosh/hit SFX (mixed low, they must not clash with the song).

## Final timeline (video time, ~58.4 s)
| time | song | picture | VO / caption |
|---|---|---|---|
| 0:00-2.4 | build | black -> phone lights Dinesh's face, counter **0** slams on beat | "He refreshed it 300 times a day." |
| 2.4-4.9 | build | beat cuts: upload button, progress bar, 0 | "Dinesh. One video. Every single day." |
| 4.9-7.3 | build | DAY 12 · 0 / DAY 31 · 0 / DAY 50 · 0 slam per beat | "Day 12. Zero. Day 50. Zero." |
| 7.3-9.7 | build | family group-chat bubble "Get a real job." | "Home said: get a real job." |
| 9.7-12.2 | build | neon living room, Kabir laughing on sofa | "Kabir laughed. 'Bro, just quit.'" |
| 12.2-14.6 | build | phone face-down, room light dies | "So he almost did." |
| 14.6-17.1 | build | sunrise balcony, Nani waters empty pot | "Until Nani said one line." |
| 17.1-19.5 | build | Dinesh arms crossed at the dirt | "'Nothing's growing, Nani. Why bother?'" |
| 19.5-21.9 | build | Gita book glows gold in her hands | "She said, the Gita teaches..." |
| 21.9-23.7 | build | slow-mo push to her eyes, whoosh rising | "Your job is only to do your..." |
| 23.7-24.3 | gap | BLACK + SILENCE | - |
| **24.3** | **DROP** | white flash, eyes snap open, hoodie up, headphones on | **"WORK."** |
| 24.3-34.0 | hook | grind montage, cut every beat, shake on 808s (mic, typing, upload, phone into drawer, sunrise, Nani watering, calendar, low hero walk vs sun) | no VO; captions NO CHECKING. / NO COUNTING. / JUST THE WORK. |
| 34.0-38.9 | switch | pot still empty, he reaches for drawer, stops | "Weeks passed. Still nothing. He didn't check." |
| 38.9-43.8 | build | slow push on pot, soil cracks on 41.3 | "Then one morning..." |
| **43.8** | hi-hat lift | sprout bursts + flare, Nani hands phone, counter speed-ramps 0 -> 1.2M | "Nani showed him his phone." |
| 46.2-48.7 | lift | Dinesh "wow", Kabir text "BRO??" | - |
| 48.7-53.5 | lift | verse card over golden sprout, Gita 2.47 (Annie Besant 1905; verify exact wording before the voice take) | "Thy business is with the action only, never with its fruits." |
| 53.5-56.0 | lift | phone face-down, smiles, hits record | "He never checked it again." |
| 56.0-58.4 | loop | dark room + phone glow; last frame = first frame | "He refreshed it 300 times a day..." |

Rules kept: never invent Krishna/Arjuna dialogue (Nani only says what the Gita teaches); story not on the channel yet - add "Nani's Pot (Gita 2.47)" to
`ga/docs/STORIES_DONE.md` when posted.

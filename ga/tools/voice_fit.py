#!/usr/bin/env python3
"""voice_fit.py - turn ONE whole-script voice take (Higgsfield / ElevenLabs clone) into voice.wav + timeline.json.
The script goes to the voice tool once, as one take (Dinesh, 11 Dec 2026); this cuts nothing out of it. It only
  1. cleans it gently (soft studio chain) and, if asked, slows it a little without changing pitch (--tempo 0.94),
  2. finds every word with faster-whisper and checks the count against script.json (refuses on a mismatch),
  3. widens the silences BETWEEN lines so the picture has room to breathe (never inside a line),
  4. writes episodes/<id>/voice.wav and timeline.json (same format the renderers and captions already read).
usage: voice_fit.py <episode dir> <raw voice file> [--tempo 0.94] [--gap 0.45] [--pauses l03=0.7,l12=0.8] [--card 7.6] [--tail 1.4]"""
import argparse, json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("rawfile"); ap.add_argument("--tempo", type=float, default=1.0); ap.add_argument("--gap", type=float, default=0.45)
ap.add_argument("--pauses", default=""); ap.add_argument("--card", type=float, default=7.6); ap.add_argument("--tail", type=float, default=1.4); ap.add_argument("--lead", type=float, default=0.12); ap.add_argument("--raw", action="store_true", help="a real recording: no EQ, no compressor"); ap.add_argument("--maxgap", type=float, default=0.0, help="shorten silences BETWEEN lines to this many seconds (0 = keep)")
a = ap.parse_args(); a.raw_flag = a.raw; a.raw = a.rawfile; ep = Path(a.ep); SR = 48000
sc = json.loads((ep / "script.json").read_text(encoding="utf-8")); pauses = dict((k, float(v)) for k, v in (p.split("=") for p in a.pauses.split(",") if p))
tmp = ep / "_voice_clean.wav"
chain = f"atempo={a.tempo}," if abs(a.tempo - 1) > 1e-3 else ""
chain += "highpass=f=70,equalizer=f=220:t=q:w=1.0:g=1.2,equalizer=f=3400:t=q:w=1.2:g=1.5,equalizer=f=10500:t=h:w=4000:g=2.5,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160:makeup=1.5"
if a.raw_flag: chain = "anull"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.raw, "-af", chain, "-ar", str(SR), "-ac", "1", str(tmp)], check=True)
from faster_whisper import WhisperModel
_a, _sr = sf.read(str(tmp), dtype="float32")                      # decode here: PyAV versions disagree with faster-whisper's own decoder
from scipy.signal import resample_poly
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(resample_poly(_a, 1, _sr // 16000).astype(np.float32), word_timestamps=True, beam_size=5)
W = [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in s.words]
toks = [[re.sub(r"[^\w']", "", x) for x in l["text"].replace("…", " ").split() if re.sub(r"[^\w']", "", x)] for l in sc["lines"]]
if sum(map(len, toks)) != len(W): sys.exit(f"word count mismatch: script {sum(map(len, toks))} vs voice {len(W)} -> listen to the take; a word was added, dropped or merged\n" + " ".join(w[0] for w in W))
for i in range(1, len(W)):                                        # whisper sometimes stacks two words on one time
    if W[i][1] < W[i - 1][1] + 0.07: W[i] = (W[i][0], W[i - 1][1] + 0.07, max(W[i][2], W[i - 1][1] + 0.12))
y, _ = sf.read(str(tmp), dtype="float32"); out = []; lines = []; k = 0; pos = 0.0; cut_prev = 0.0
for li, (l, tk) in enumerate(zip(sc["lines"], toks)):
    ws = W[k:k + len(tk)]; k += len(tk)
    nxt = W[k][1] if k < len(W) else len(y) / SR
    cut = (ws[-1][2] + nxt) / 2 if k < len(W) else len(y) / SR      # cut in the middle of the silence after the line
    st, en = cut_prev, cut
    if a.maxgap > 0 and li > 0: st = max(cut_prev, ws[0][1] - a.maxgap / 2)
    if a.maxgap > 0 and k < len(W): en = min(cut, ws[-1][2] + a.maxgap / 2)
    seg = y[int(st * SR):int(en * SR)].copy(); f = int(0.006 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    have = ws[0][1] - st                                       # silence already in front of the first word
    want = a.lead if li == 0 else pauses.get(l["id"], a.gap) / 2
    pad = max(0.0, want - have); out.append(np.zeros(int(pad * SR), np.float32)); pos += pad
    sh = pos - st
    lines.append(dict(id=l["id"], who=l["who"], text=l["text"], start=round(ws[0][1] + sh, 3), end=round(ws[-1][2] + sh, 3),
                      words=[dict(text=t, start=round(w[1] + sh, 3), end=round(w[2] + sh, 3)) for t, w in zip(tk, ws)]))
    out.append(seg); pos += len(seg) / SR
    tailpad = max(0.0, pauses.get(sc["lines"][li + 1]["id"], a.gap) / 2 - (en - ws[-1][2])) if li + 1 < len(sc["lines"]) else 0.0
    out.append(np.zeros(int(tailpad * SR), np.float32)); pos += tailpad; cut_prev = cut
last = sc["lines"][-1]; D = lines[-1]["end"] + 0.5
if last.get("verse_card"): D = max(D, lines[-1]["start"] - 0.3 + a.card)
D = round(D + a.tail, 2)
v = np.concatenate(out); v = np.concatenate([v, np.zeros(max(0, int(D * SR) - len(v)), np.float32)])[: int(D * SR)]
sf.write(str(ep / "voice.wav"), v, SR, subtype="PCM_24"); tmp.unlink()
(ep / "timeline.json").write_text(json.dumps(dict(duration=D, lines=lines), ensure_ascii=False, indent=1), encoding="utf-8")
(ep / "VO_TIMING.txt").write_text("".join(f"{l['start']:6.2f}s - {l['end']:6.2f}s  ({l['end'] - l['start']:.1f}s)  {l['text']}\n" for l in lines))
print("voice.wav", D, "s;", len(W), "words;", "speech ends", lines[-1]["end"]); print((ep / "VO_TIMING.txt").read_text())

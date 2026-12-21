#!/usr/bin/env python3
"""voice_lines.py - build voice.wav + timeline.json from ONE WAV PER SCRIPT LINE (VoiceStudio / OmniVoice clone takes).
Why per line: on Dinesh's Mac (M4, 16 GB) a whole-script clone take is abandoned after 305 s of compute; one line takes about a minute.
Word times come from faster-whisper inside each line; if whisper's word count differs from the script (numbers, names),
the script words are aligned to whisper's words and the rest are spread evenly, so a mismatch never blocks the build.
usage: voice_lines.py <episode dir> <dir with PREFIX_lNN.wav> [--prefix A] [--gap 0.45] [--pauses l09=0.9] [--tail 1.1] [--lead 0.12] [--tempo 1.0]"""
import argparse, json, re, subprocess, sys, difflib
from pathlib import Path
import numpy as np, soundfile as sf
ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("src"); ap.add_argument("--prefix", default="A"); ap.add_argument("--gap", type=float, default=0.45)
ap.add_argument("--pauses", default=""); ap.add_argument("--tail", type=float, default=1.1); ap.add_argument("--lead", type=float, default=0.12); ap.add_argument("--tempo", type=float, default=1.0); ap.add_argument("--card", type=float, default=5.5)
a = ap.parse_args(); ep = Path(a.ep); src = Path(a.src); SR = 48000
sc = json.loads((ep / "script.json").read_text(encoding="utf-8")); pauses = dict((k, float(v)) for k, v in (p.split("=") for p in a.pauses.split(",") if p))
CHAIN = (f"atempo={a.tempo}," if abs(a.tempo - 1) > 1e-3 else "") + "highpass=f=70,equalizer=f=220:t=q:w=1.0:g=1.2,equalizer=f=3400:t=q:w=1.2:g=1.5,equalizer=f=10500:t=h:w=4000:g=2.0,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160:makeup=1.5"
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
M = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
out = []; lines = []; pos = 0.0; report = []
for li, l in enumerate(sc["lines"]):
    f = src / f"{a.prefix}_{l['id']}.wav"; tmp = ep / "_line.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-af", CHAIN, "-ar", str(SR), "-ac", "1", str(tmp)], check=True)
    y, _ = sf.read(str(tmp), dtype="float32"); tmp.unlink()
    env = np.abs(y); thr = max(0.012, 0.04 * env.max()); idx = np.where(env > thr)[0]; s0 = max(0, idx[0] - int(0.03 * SR)); s1 = min(len(y), idx[-1] + int(0.12 * SR)); y = y[s0:s1]
    rms = np.sqrt(np.mean(y[np.abs(y) > thr] ** 2)); y = y * (0.085 / rms); y = np.clip(y, -0.89, 0.89)                      # same level on every line
    fd = int(0.008 * SR); y[:fd] *= np.linspace(0, 1, fd); y[-fd:] *= np.linspace(1, 0, fd)
    segs, _ = M.transcribe(resample_poly(y, 1, 3).astype(np.float32), word_timestamps=True, beam_size=5)
    W = [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in s.words]
    tk = [re.sub(r"[^\w']", "", x) for x in l["text"].replace("…", " ").split() if re.sub(r"[^\w']", "", x)]
    dur = len(y) / SR
    if len(W) == len(tk): T = [(w[1], w[2]) for w in W]; how = "exact"
    else:
        T = [None] * len(tk); sm = difflib.SequenceMatcher(None, [norm(t) for t in tk], [norm(w[0]) for w in W])
        for i, j, n in sm.get_matching_blocks():
            for k in range(n): T[i + k] = (W[j + k][1], W[j + k][2])
        i = 0
        while i < len(tk):                                              # spread unmatched runs evenly between their neighbours
            if T[i] is None:
                j = i
                while j < len(tk) and T[j] is None: j += 1
                t0 = T[i - 1][1] if i else 0.03; t1 = T[j][0] if j < len(tk) else dur - 0.12; step = (t1 - t0) / (j - i)
                for k in range(i, j): T[k] = (t0 + step * (k - i), t0 + step * (k - i + 1) - 0.02)
                i = j
            else: i += 1
        how = f"ALIGNED (whisper {len(W)} words vs script {len(tk)})"
    for k in range(1, len(T)):
        if T[k][0] < T[k - 1][0] + 0.07: T[k] = (T[k - 1][0] + 0.07, max(T[k][1], T[k - 1][0] + 0.12))
    pad = a.lead if li == 0 else pauses.get(l["id"], a.gap)
    out.append(np.zeros(int(pad * SR), np.float32)); pos += pad
    lines.append(dict(id=l["id"], who=l["who"], text=l["text"], start=round(pos + T[0][0], 3), end=round(pos + T[-1][1], 3),
                      words=[dict(text=t, start=round(pos + s, 3), end=round(pos + e, 3)) for t, (s, e) in zip(tk, T)]))
    out.append(y); pos += dur; report.append(f"{l['id']} {dur:5.2f}s {how}: {' '.join(w[0] for w in W)}")
D = lines[-1]["end"] + 0.5
card = [l for l in sc["lines"] if l.get("verse_card")]
if card: c0 = next(x for x in lines if x["id"] == card[0]["id"])["start"] - 0.3; D = max(D, c0 + a.card)
D = round(D + a.tail, 2)
v = np.concatenate(out); v = np.concatenate([v, np.zeros(max(0, int(D * SR) - len(v)), np.float32)])[: int(D * SR)]
sf.write(str(ep / "voice.wav"), v, SR, subtype="PCM_24")
(ep / "timeline.json").write_text(json.dumps(dict(duration=D, lines=lines), ensure_ascii=False, indent=1), encoding="utf-8")
(ep / "VO_TIMING.txt").write_text("".join(f"{l['start']:6.2f}s - {l['end']:6.2f}s  ({l['end'] - l['start']:.1f}s)  {l['text']}\n" for l in lines))
print("voice.wav", D, "s; speech ends", lines[-1]["end"]); print("\n".join(report))

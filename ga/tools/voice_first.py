#!/usr/bin/env python3
"""Voice for a Short, recorded BEFORE the picture is rendered (one render, perfect sync).
Picture is still designed first in the shot plan; every cut is then hung on the REAL word times this writes.
usage: voice_first.py <episode_dir>
 - ElevenLabs eleven_v4 Hindi with timestamps: narrator Best Dinesh, Arjuna 'Dinesh', Krishna stock calm voice (same as Short #1)
 - soft close-mic chain, each line -17 LUFS, lines placed back to back with natural gaps (script line 'gap' overrides)
 - writes voice.wav, voice_only_preview.mp3, timeline.json (real word times), captions.json (from script 'cap')"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, str(Path(__file__).parent))
import voice_s001 as V
SR = 48000
def main(ep):
    ep = Path(ep).resolve(); V.EP = ep
    sc = json.loads((ep / "script.json").read_text(encoding="utf-8"))
    V.tts(sc)
    t = 0.08; lines = []; clips = []
    for n, l in enumerate(sc["lines"]):
        mp3 = ep / "takes" / f"{l['id']}.mp3"; tmp = ep / f".{l['id']}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-af", V.CHAIN, str(tmp)], check=True)
        x, _ = sf.read(str(tmp), dtype="float32"); tmp.unlink()
        e = np.abs(x); idx = np.where(np.convolve(e > 0.03 * e.max(), np.ones(480), "same") > 0)[0]
        a = max(idx[0] - int(0.02 * SR), 0); b = min(idx[-1] + int(0.12 * SR), len(x)); off = a / SR
        y = x[a:b].copy(); f = int(0.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        m = pyln.Meter(SR); y = pyln.normalize.loudness(y, m.integrated_loudness(y), -17.0).astype(np.float32)
        dur = len(y) / SR
        wt = V.word_times(l["text"], json.loads((ep / "takes" / f"{l['id']}.align.json").read_text()))
        words = [{"text": w, "start": round(t + max(0, t0 - off), 3), "end": round(t + min(dur, max(0.02, t1 - off)), 3)} for w, t0, t1 in wt]
        lines.append({"id": l["id"], "who": l["who"], "text": l["text"], "start": round(t, 3), "end": round(t + dur, 3), "words": words})
        clips.append((t, y))
        t += dur + l.get("gap", 0.32 if l["who"] != (sc["lines"][n + 1]["who"] if n + 1 < len(sc["lines"]) else None) else 0.24)
    last = lines[-1]
    D = max(last["end"] + 1.55, last["start"] + 7.9) if sc["lines"][-1].get("verse_card") else last["end"] + 1.2
    D = math.ceil(D * 30) / 30
    v = np.zeros(int(round(D * SR)) + SR, dtype=np.float32)
    for st, y in clips: a = int(round(st * SR)); v[a:a + len(y)] += y
    v = v[:int(round(D * SR))]; pk = np.abs(v).max(); v = (v * min(1, 0.84 / pk)).astype(np.float32)
    sf.write(str(ep / "voice.wav"), v, SR, subtype="PCM_16")
    (ep / "timeline.json").write_text(json.dumps({"duration": D, "lines": lines, "note": "Real word times (ElevenLabs alignment), voice recorded first."}, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ep / "voice.wav"), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-b:a", "192k", str(ep / "voice_only_preview.mp3")], check=True)
    caps = {l["id"]: l["cap"] for l in sc["lines"] if l.get("cap")}
    for l, tl in zip(sc["lines"], lines):
        assert all(c[1] < len(tl["words"]) for c in l.get("cap", [])), ("caption word index out of range", l["id"], len(tl["words"]))
    (ep / "captions.json").write_text(json.dumps(caps, ensure_ascii=False, indent=1), encoding="utf-8")
    for l in lines: print(f"{l['id']} {l['who']:8s} {l['start']:6.2f}-{l['end']:6.2f}  {len(l['words'])} words")
    print("duration", D)
if __name__ == "__main__": main(sys.argv[1])

#!/usr/bin/env python3
"""ElevenLabs connector word times -> timeline.json (no Whisper). usage: el_timeline.py episodes/sNNN  (needs el_words.json + voice.mp3)
Maps the take's words onto script lines in order; refuses if the word counts differ. Also writes voice.wav (48 kHz mono)."""
import json, re, subprocess, sys
from pathlib import Path
ep = Path(sys.argv[1]); sc = json.loads((ep / "script.json").read_text())
ws = [w for w in json.loads((ep / "el_words.json").read_text()) if w.get("type", "word") == "word"]
need = sum(len(re.findall(r"[\w'’]+[^\w\s]*", L["text"])) for L in sc["lines"])
if need != len(ws): sys.exit(f"word count mismatch: script {need}, take {len(ws)}")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ep / "voice.mp3"), "-ar", "48000", "-ac", "1", str(ep / "voice.wav")], check=True)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ep / "voice.wav")], capture_output=True, text=True).stdout)
i = 0; out = []
for L in sc["lines"]:
    n = len(re.findall(r"[\w'’]+[^\w\s]*", L["text"])); W = [dict(text=re.sub(r"[^\w'’]", "", w["text"]), start=w["start"], end=w["end"]) for w in ws[i:i + n]]; i += n
    out.append(dict(id=L["id"], who=L.get("who", "N"), text=L["text"], start=W[0]["start"], end=W[-1]["end"], words=W))
json.dump(dict(duration=round(dur + 0.5, 2), lines=out), open(ep / "timeline.json", "w"), indent=1); print("timeline ->", round(dur + 0.5, 2), "s")

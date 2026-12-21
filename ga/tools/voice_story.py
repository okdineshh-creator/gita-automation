#!/usr/bin/env python3
"""One ElevenLabs take of the whole story script (narrator dinesh2007, eleven_v4) -> voice.mp3 + el_words.json (then run el_timeline.py).
Used by the cloud builder. Key comes from env EL and is never printed. Never makes a second take if voice.mp3 exists.
usage: EL=... voice_story.py episodes/sNNN"""
import base64, json, os, re, sys, urllib.error, urllib.request
from pathlib import Path
VOICE = "XDHME09fRHRrwyhbMON6"   # dinesh2007
def words(al):
    """character times -> word times, split exactly as el_timeline.py counts the script"""
    s = "".join(al["characters"]); a, b = al["character_start_times_seconds"], al["character_end_times_seconds"]
    return [dict(type="word", text=m.group(), start=a[m.start()], end=b[m.end() - 1]) for m in re.finditer(r"[\w'’]+[^\w\s]*", s)]
def main(ep):
    ep = Path(ep); sc = json.loads((ep / "script.json").read_text(encoding="utf-8"))
    if (ep / "voice.mp3").exists() and (ep / "el_words.json").exists(): print("voice already made"); return
    key = os.environ.get("EL", "").strip()
    if not key: sys.exit("no ElevenLabs key in the repo secret ELEVENLABS_API_KEY")
    text = " ".join(l["text"].strip() for l in sc["lines"])
    body = json.dumps(dict(text=text, model_id="eleven_v4", language_code="en", voice_settings=dict(stability=0.5, similarity_boost=0.75, use_speaker_boost=True))).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128", data=body, method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r: d = json.loads(r.read())
    except urllib.error.HTTPError as e: sys.exit(f"voice failed: HTTP {e.code} {e.read()[:300]}")
    W = words(d["alignment"]); (ep / "voice.mp3").write_bytes(base64.b64decode(d["audio_base64"])); (ep / "el_words.json").write_text(json.dumps(W, ensure_ascii=False, indent=1))
    print("voice ok:", len(text), "characters,", len(W), "words")
if __name__ == "__main__": main(sys.argv[1])

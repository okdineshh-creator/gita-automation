#!/usr/bin/env python3
"""Voice for s001, fitted to the finished picture (picture first, voice second).
1 freeze every cut at its current time (shots.json 'at' -> seconds; shots_key.json keeps the old data so finished silent shots stay cached)
2 ElevenLabs with-timestamps per line (narrator Best Dinesh, Arjuna 'Dinesh', Krishna stock voice), soft close-mic chain
3 each line is placed on its draft slot, gently time-fitted (tempo 0.88-1.12) so the words keep landing on the pictures made for them
4 writes voice.wav, voice_only_preview.mp3, timeline.json (real word times), captions_extra.ass"""
import base64, json, math, os, ssl, subprocess, sys, time, unicodedata, urllib.request, urllib.error
from pathlib import Path
import numpy as np, soundfile as sf
ROOT = Path(__file__).resolve().parents[1]; EP = ROOT / "episodes/s001"; SR = 48000
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
VOICES = {"N": "16djhwzCdIfFg98S0yiK", "arjuna": "3Wxdd5OOkNks1q9m8yFK", "krishna": "m5qndnI7u4OAdXhH0Mr5"}
VSET = {"N": dict(stability=0.5, similarity_boost=0.75, use_speaker_boost=True),
        "arjuna": dict(stability=0.5, similarity_boost=0.75, use_speaker_boost=True),
        "krishna": dict(stability=0.55, similarity_boost=0.6, style=0.1, use_speaker_boost=True, speed=0.92)}   # Krishna: slow and calm
CHAIN = ("highpass=f=70,afftdn=nr=6:nf=-48,lowshelf=f=150:g=1.5,equalizer=f=320:t=q:w=1:g=-2.5,"
         "equalizer=f=3000:t=q:w=1.2:g=1.2,highshelf=f=9500:g=2.0,deesser=i=0.5,"
         "acompressor=threshold=-22dB:ratio=2.5:attack=10:release=150:makeup=2")
def tts(sc):
    key = (ROOT / "tools/elevenlabs.key").read_text().strip(); td = EP / "takes"; td.mkdir(exist_ok=True)
    ca = os.path.expanduser("~/.ccr/ca-bundle.crt"); ctx = ssl.create_default_context(cafile=ca) if os.path.exists(ca) else None
    for l in sc["lines"]:
        mp3, al = td / f"{l['id']}.mp3", td / f"{l['id']}.align.json"
        if mp3.exists() and al.exists(): continue
        lang = sc.get("lang", "hi"); vid = sc.get("voices", {}).get(l["who"], VOICES[l["who"]])   # per-episode language + voice (English recipe: lang "en", narrator Dinesh (English))
        body = json.dumps({"text": l.get("tts", l["text"]), "model_id": "eleven_v4", "language_code": lang, "voice_settings": VSET[l["who"]], "seed": 1017}).encode()
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
                                     data=body, method="POST", headers={"xi-api-key": key, "Content-Type": "application/json"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=180, context=ctx) as r: d = json.loads(r.read())
                break
            except urllib.error.HTTPError as e:
                msg = e.read()[:300]; print("HTTP", e.code, l["id"], msg)
                if e.code in (400, 401, 403, 404, 422): raise SystemExit(f"TTS failed {l['id']}: {e.code}")
            except Exception as e: print("net", repr(e)[:120])
            time.sleep(5 * (attempt + 1))
        else: raise SystemExit(f"TTS failed {l['id']}")
        mp3.write_bytes(base64.b64decode(d["audio_base64"]))
        al.write_text(json.dumps(d.get("normalized_alignment") or d["alignment"], ensure_ascii=False))
        print("tts", l["id"], l["who"], len(l["text"]), "chars", flush=True)
def word_times(text, align):
    ch, st, en = align["characters"], align["character_start_times_seconds"], align["character_end_times_seconds"]
    s = "".join(ch); out = []; i = 0
    for raw in text.replace("…", "… ").split():
        w = "".join(c for c in raw if not unicodedata.category(c).startswith("P"))
        j = s.find(raw, i)
        if j < 0: j = s.find(w, i) if w else -1
        if j < 0: j = i
        k = min(j + len(raw), len(s)) - 1; i = k + 1
        if not w: continue
        out.append([w, st[min(j, len(st) - 1)], en[min(k, len(en) - 1)]])
    for n in range(len(out)):
        if n and out[n][1] < out[n - 1][2]: out[n][1] = out[n - 1][2]
        if out[n][2] <= out[n][1]: out[n][2] = out[n][1] + 0.05
    return out
def main():
    sc = json.loads((EP / "script.json").read_text(encoding="utf-8"))
    dpath = EP / "timeline_draft.json"
    if not dpath.exists():   # first run: keep the draft timeline and freeze the cuts
        dpath.write_text((EP / "timeline.json").read_text(encoding="utf-8"), encoding="utf-8")
        ga_env.setup(EP, 60, 1.0); import render3
        film, _ = render3.load_film(EP)
        raw = (EP / "shots.json").read_text(encoding="utf-8"); (EP / "shots_key.json").write_text(raw, encoding="utf-8")
        S = json.loads(raw)
        for sp, sh in zip(S["shots"], film.shots): sp["at"] = sh.t0 if sh.t0 > 0 else 0
        (EP / "shots.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
    draft = json.loads(dpath.read_text(encoding="utf-8")); D = draft["duration"]; dl = draft["lines"]
    tts(sc)
    v = np.zeros(int(round(D * SR)), dtype=np.float32); lines = []; prev_end = 0.0; rep = []
    for n, l in enumerate(sc["lines"]):
        tmp = EP / f".{l['id']}.wav"; mp3 = EP / "takes" / f"{l['id']}.mp3"
        def decode(tempo):
            af = CHAIN + (f",atempo={tempo:.4f}" if abs(tempo - 1) > 0.005 else "")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-af", af, str(tmp)], check=True)
            x, _ = sf.read(str(tmp), dtype="float32"); tmp.unlink()
            e = np.abs(x); idx = np.where(np.convolve(e > 0.03 * e.max(), np.ones(480), "same") > 0)[0]
            a = max(idx[0] - int(0.03 * SR), 0); b = min(idx[-1] + int(0.12 * SR), len(x))
            y = x[a:b].copy(); f = int(0.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
            return y, a / SR
        y, off = decode(1.0); nat = len(y) / SR
        s0 = dl[n]["start"]; Dd = dl[n]["end"] - s0
        nxt = dl[n + 1]["start"] if n + 1 < len(dl) else D - 0.5
        tempo = min(1.12, max(0.88, nat / Dd))
        if nat / tempo > nxt - s0 - 0.10: tempo = min(1.18, nat / (nxt - s0 - 0.10))
        y, off = decode(tempo); dur = len(y) / SR
        start = max(s0, prev_end + 0.10)
        if start + dur > nxt - 0.05: start = max(prev_end + 0.08, nxt - 0.05 - dur)
        # loudness per line so narrator and characters sit at the same level
        import pyloudnorm as pyln
        m = pyln.Meter(SR); y = pyln.normalize.loudness(y, m.integrated_loudness(y), -17.0).astype(np.float32)
        a = int(round(start * SR)); v[a:a + len(y)] += y[:len(v) - a]
        wt = word_times(l["text"], json.loads((EP / "takes" / f"{l['id']}.align.json").read_text()))
        words = [{"text": w, "start": round(start + max(0, (t0 / tempo) - off), 3), "end": round(start + min(dur, max(0.02, (t1 / tempo) - off)), 3)} for w, t0, t1 in wt]
        assert len(words) == len(dl[n]["words"]), (l["id"], len(words), len(dl[n]["words"]))
        lines.append({"id": l["id"], "who": l["who"], "text": l["text"], "start": round(start, 3), "end": round(start + dur, 3), "words": words})
        prev_end = start + dur
        drift = max(abs(w["start"] - d["start"]) for w, d in zip(words, dl[n]["words"]))
        rep.append(f"{l['id']} {l['who']:8s} natural {nat:5.2f}s draft {Dd:5.2f}s tempo {tempo:4.2f} -> {start:5.2f}-{start+dur:5.2f} (next {nxt:5.2f}) max word drift {drift:4.2f}s")
    pk = np.abs(v).max(); v = (v * min(1, 0.84 / pk)).astype(np.float32)
    sf.write(str(EP / "voice.wav"), v, SR, subtype="PCM_16")
    (EP / "timeline.json").write_text(json.dumps({"duration": D, "lines": lines, "note": "Real word times (ElevenLabs alignment), lines fitted to the picture's slots."}, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(EP / "voice.wav"), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-b:a", "192k", str(EP / "voice_only_preview.mp3")], check=True)
    w9 = lines[-1]["words"]
    def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
    (EP / "captions_extra.ass").write_text(
        f"Dialogue: 2,{ts(w9[5]['start'])},{ts(w9[8]['start'])},Narr,,0,0,0,,{{\\an5\\pos(540,860)\\fad(90,60)}}Krishna's {{\\c&H006AD3FF}}answer{{\\c&H00FFFFFF}}…\n"
        f"Dialogue: 2,{ts(w9[8]['start'])},{ts(min(D - 3.0, w9[-1]['end'] + 0.9))},Narr,,0,0,0,,{{\\an5\\pos(540,860)\\fad(90,60)}}in the {{\\c&H006AD3FF}}next{{\\c&H00FFFFFF}} video.\n", encoding="utf-8")
    print("\n".join(rep)); print("voice.wav + timeline.json written; duration", D)
if __name__ == "__main__": main()

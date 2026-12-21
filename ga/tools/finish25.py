#!/usr/bin/env python3
"""finish25.py - finish an episode rendered with the p25 kit. Needs nothing from the old compiled engine.
Makes the house captions (same .ass styles as every posted Short: white DejaVu Sans 66 at y 1500, key words gold),
the source card (gold title, rule, the line in English) over the living picture, then one encode with the mix:
voice on top, SFX/bed ducked under every word, master -14 LUFS / -1 dBTP.
usage: finish25.py <episode dir> --pic picture_v4.mp4 [--voice voice.wav] [--name out.mp4]
       (no --voice = silent picture preview with SFX only)"""
import argparse, json, re, subprocess, sys
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--pic", default="picture_v4.mp4"); ap.add_argument("--voice", default=""); ap.add_argument("--name", default="")
ap.add_argument("--cap-y", type=int, default=1500); ap.add_argument("--tail", type=float, default=1.4)
a = ap.parse_args(); ep = Path(a.ep).resolve(); out = ep / "out"; out.mkdir(exist_ok=True); FONTS = Path(__file__).resolve().parents[1] / "engine" / "fonts"
sc = json.loads((ep / "script.json").read_text(encoding="utf-8")); tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8")); D = tl["duration"]
CAPS = json.loads((ep / "captions.json").read_text(encoding="utf-8")) if (ep / "captions.json").exists() else {}
by = {l["id"]: l for l in tl["lines"]}; KEY = {k.lower() for k in sc.get("caption_keywords", [])}; GOLD = "&H006AD3FF"; WHITE = "&H00FFFFFF"
def ts(t): t = max(0.0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
def colour(text): return " ".join((f"{{\\c{GOLD}}}{w}{{\\c{WHITE}}}" if re.sub(r"\W", "", w).lower() in KEY else w) for w in text.split())
def wrap(text, n=30):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return lines + [cur]
ev = []
for l in sc["lines"]:
    T = by[l["id"]]; W = T["words"]; caps = [c for c in (l.get("cap") or CAPS.get(l["id"], [])) if c[0].strip("\u200b ")]; st = "Narr" if l.get("who", "N") == "N" else "Char"
    for i, (text, wi) in enumerate(caps):
        t0 = W[min(wi, len(W) - 1)]["start"] - 0.04; t0 = 0.0 if t0 < 0.3 else t0; t1 = W[min(caps[i + 1][1], len(W) - 1)]["start"] - 0.04 if i + 1 < len(caps) else T["end"] + 0.22
        ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},{st},,0,0,0,,{{\\an5\\pos(540,{a.cap_y})\\fad({0 if t0 <= 0 else 90},60)}}{colour(text)}")
    vc = l.get("verse_card")
    if vc:
        c0 = T["start"] - 0.3; c1 = D - a.tail; f = "\\fad(500,300)"
        if vc.get("end_before"): c1 = by[vc["end_before"]]["start"] - 0.12      # card leaves before a later line (s903: the loop line)
        ev.append(f"Dialogue: 0,{ts(c0)},{ts(c1)},RefGlow,,0,0,0,,{{\\an8\\pos(540,170){f}\\blur10}}{vc['ref_en']}")
        ev.append(f"Dialogue: 1,{ts(c0)},{ts(c1)},RefBig,,0,0,0,,{{\\an8\\pos(540,170){f}}}{vc['ref_en']}")
        ev.append(f"Dialogue: 1,{ts(c0)},{ts(c1)},Rule,,0,0,0,,{{\\an8\\pos(540,258){f}\\p1}}m 0 0 l 560 0 l 560 4 l 0 4{{\\p0}}")
        sa = [x for x in vc.get("sa", "").split("\n") if x.strip()]; y0 = 296
        for k, ln in enumerate(sa): ev.append(f"Dialogue: 1,{ts(c0 + 0.15)},{ts(c1)},Sa,,0,0,0,,{{\\an8\\pos(540,{y0 + k * 100}){f}}}{ln}")
        y0 += len(sa) * 100 + (30 if sa else 0)
        for k, ln in enumerate(wrap(vc["en"], 34 if sa else 30)): ev.append(f"Dialogue: 1,{ts(c0 + 0.3)},{ts(c1)},EnCard,,0,0,0,,{{\\an8\\pos(540,{y0 + k * 62}){f}}}{ln}")
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Narr,DejaVu Sans,66,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,3,5,60,60,0,1
Style: Char,DejaVu Sans,64,&H00BEE7FF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,3,5,60,60,0,1
Style: Sa,Noto Sans Devanagari,60,&H00E0F3FF,&H000000FF,&H00140A0A,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,8,60,60,0,1
Style: RefBig,DejaVu Serif,64,&H006AD3FF,&H000000FF,&H00101020,&H00000000,-1,0,0,0,100,100,3,0,1,2.5,0,8,80,80,0,1
Style: RefGlow,DejaVu Serif,64,&H806AD3FF,&H000000FF,&H903A9BFF,&HFF000000,-1,0,0,0,100,100,3,0,1,10,0,8,80,80,0,1
Style: Rule,DejaVu Sans,20,&H006AD3FF,&H000000FF,&H00000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,8,80,80,0,1
Style: EnCard,DejaVu Sans,46,&H00FFFFFF,&H000000FF,&H00140A0A,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,8,80,80,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass = out / "captions_final.ass"; ass.write_text(HEAD + "\n".join(ev) + "\n", encoding="utf-8")
name = a.name or (f"{ep.name}_FINAL.mp4" if a.voice else f"{ep.name}_PREVIEW_no_voice.mp4"); dst = out / name; sfx = ep / "sfx_master.wav"
VENC = ["-vf", f"ass={ass}:fontsdir={FONTS}:shaping=complex", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-t", f"{D:.3f}"]
AENC = ["-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"]
VENC[VENC.index("21") + 1:VENC.index("21") + 1] = ["-maxrate", "10M", "-bufsize", "20M"]          # film grain at 60 fps is costly; cap it for phones
if a.voice:
    mix = ("[0:a]highpass=f=60,asplit=2[v][vk];[1:a]volume=0.8[s];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=280[sd];"
           "[v][sd]amix=inputs=2:normalize=0,volume=3dB,alimiter=limit=0.8:attack=3:release=60:level=false")   # tame the few voice peaks so -14 is reachable
    m1 = subprocess.run(["ffmpeg", "-v", "info", "-i", str(ep / a.voice), "-i", str(sfx), "-filter_complex", mix + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[m]", "-map", "[m]", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m1[m1.rindex("{"):m1.rindex("}") + 1])                                      # two-pass loudness so the master really lands on -14
    ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    fc = mix.replace("[0:a]", "[1:a]").replace("[1:a]volume", "[2:a]volume") + "," + ln + "[m]"
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", ep / a.pic, "-i", ep / a.voice, "-i", sfx, "-filter_complex", fc, "-map", "0:v", "-map", "[m]", *VENC, *AENC, dst]
else:
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", ep / a.pic, "-i", sfx, "-map", "0:v", "-map", "1:a", *VENC, "-af", "loudnorm=I=-19:TP=-2:LRA=14", *AENC, dst]
r = subprocess.run(list(map(str, cmd)), capture_output=True, text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
m = subprocess.run(["ffmpeg", "-v", "info", "-i", str(dst), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", m); P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m)
print("->", dst, round(dst.stat().st_size / 1e6, 1), "MB;", len(ev), "caption events; loudness", I[-1] if I else "?", "LUFS, true peak", P[-1] if P else "?", "dBTP")

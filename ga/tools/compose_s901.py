#!/usr/bin/env python3
"""s901 picture: painted scenes (Higgsfield stills in art/) animated in 2.5D -> episodes/s901/picture3.mp4.
Eased camera moves (crop centre + zoom), hanging sway, falling honey drops, eye glints, vignette and grain.
usage: compose_s901.py [fps] [W]   (default 30 fps, 1080 wide)"""
import json, sys, math, subprocess
from pathlib import Path
import numpy as np, cv2
EP = Path(__file__).resolve().parents[1] / "episodes/s901"; ART = EP / "art"
FPS = int(sys.argv[1]) if len(sys.argv) > 1 else 30; OW = int(sys.argv[2]) if len(sys.argv) > 2 else 1080; OH = OW * 16 // 9
TL = json.loads((EP / "timeline.json").read_text()); D = TL["duration"]
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return max(0.0, W[line][word] - lead)
def ease(u, kind="inout"):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u) if kind == "inout" else (1 - (1 - u) ** 2 if kind == "out" else u)
SRC = {}
def img(n):
    if n not in SRC:
        im = cv2.imread(str(ART / f"{n:02d}.png"), cv2.IMREAD_COLOR)
        im = cv2.resize(im, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
        im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2.0), -0.35, 0)   # gentle sharpen after upscale
        SRC[n] = im
    return SRC[n]
# shot = (start, image, (cx0, cy0, z0), (cx1, cy1, z1), extras)   cx/cy in 0..1 of the image, z >= 1
SH = [
 (0.0,              1, (0.50, 0.50, 1.00), (0.48, 0.40, 1.22), {"sway": 1.0, "drops": [(0.62, 0.20, 0.47, 0.33)]}),
 (at("l01", 8),     8, (0.50, 0.45, 1.25), (0.50, 0.42, 1.05), {"eyes": [(0.43, 0.46), (0.57, 0.46)], "eyecol": (80, 255, 120)}),
 (at("l02", 0),     2, (0.50, 0.55, 1.15), (0.48, 0.50, 1.32), {"drops": [(0.48, 0.05, 0.48, 0.31)]}),
 (at("l03", 0),     3, (0.50, 0.55, 1.05), (0.50, 0.50, 1.20), {}),
 (at("l03", 8),     4, (0.50, 0.45, 1.20), (0.52, 0.40, 1.05), {"flicker": True}),
 (at("l04", 0),     5, (0.38, 0.55, 1.30), (0.60, 0.55, 1.30), {"eyes": [(0.22, 0.38), (0.78, 0.30)], "eyecol": (60, 190, 255)}),
 (at("l05", 0),     6, (0.50, 0.40, 1.05), (0.50, 0.62, 1.30), {}),
 (at("l05", 5),     7, (0.50, 0.50, 1.00), (0.50, 0.52, 1.45), {"spin": 6.0}),
 (at("l06", 0),     1, (0.42, 0.40, 1.60), (0.40, 0.38, 1.75), {"sway": 1.6}),
 (at("l07", 0),     8, (0.50, 0.70, 1.00), (0.50, 0.48, 1.30), {"eyes": [(0.43, 0.46), (0.57, 0.46)], "eyecol": (80, 255, 120)}),
 (at("l08", 0),     9, (0.50, 0.70, 1.25), (0.50, 0.42, 1.05), {}),
 (at("l09", 0),    10, (0.50, 0.30, 1.35), (0.50, 0.33, 1.60), {"jitter": True}),
 (at("l10", 0),    11, (0.50, 0.40, 1.10), (0.52, 0.62, 1.30), {"drops": [(0.57, 0.80, 0.57, 1.05), (0.42, 0.78, 0.42, 1.05)]}),
 (at("l11", 0),     2, (0.48, 0.45, 1.40), (0.48, 0.40, 1.60), {"drops": [(0.48, 0.05, 0.48, 0.31)]}),
 (at("l11", 3),     1, (0.48, 0.38, 1.35), (0.50, 0.50, 1.00), {"sway": 1.0, "drops": [(0.62, 0.20, 0.47, 0.33)]}),
 (at("l12", 0),     3, (0.68, 0.40, 1.45), (0.66, 0.38, 1.60), {}),
 (at("l12", 7),    12, (0.50, 0.45, 1.00), (0.50, 0.45, 1.25), {"glow": (0.50, 0.44)}),
 (at("l13", 0),    12, (0.50, 0.45, 1.35), (0.50, 0.45, 1.15), {"glow": (0.50, 0.44)}),
 (at("l13", 5),    10, (0.30, 0.20, 1.70), (0.70, 0.20, 1.70), {"jitter": True}),
 (at("l14", 0),    11, (0.50, 0.55, 1.40), (0.50, 0.70, 1.55), {"drops": [(0.57, 0.80, 0.57, 1.05)]}),
 (at("l14", 3),     2, (0.48, 0.42, 1.25), (0.48, 0.42, 1.45), {"drops": [(0.48, 0.05, 0.48, 0.31)]}),
 (at("l15", 0, 0.3), 12, (0.50, 0.45, 1.10), (0.50, 0.45, 1.20), {"card": True}),
 (D - 1.4,          1, (0.48, 0.40, 1.22), (0.50, 0.50, 1.00), {"sway": 1.0}),
]
def view(im, cx, cy, z, rot=0.0):
    h, w = im.shape[:2]; z = max(z, 1.0)
    cx = min(max(cx * w, w / (2 * z)), w - w / (2 * z)); cy = min(max(cy * h, h / (2 * z)), h - h / (2 * z))
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[0, 2] += OW / 2 - cx; M[1, 2] += OH / 2 - cy
    return cv2.warpAffine(im, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def glow(frame, pts, col, r, strength):
    small = np.zeros((OH // 4, OW // 4, 3), np.uint8)
    for (x, y, a) in pts:
        cv2.circle(small, (int(x / 4), int(y / 4)), max(1, int(r / 4)), tuple(int(c * a) for c in col), -1, cv2.LINE_AA)
    small = cv2.GaussianBlur(small, (0, 0), r / 6 + 1)
    big = cv2.resize(small, (OW, OH), interpolation=cv2.INTER_LINEAR)
    out = cv2.addWeighted(frame, 1.0, big, strength, 0)
    for (x, y, a) in pts: cv2.circle(out, (int(x), int(y)), max(2, int(r / 5)), tuple(int(min(255, c * 0.4 + 160) * a) for c in col), -1, cv2.LINE_AA)
    return out
yy, xx = np.mgrid[0:OH, 0:OW]; VIG = (1 - 0.38 * (((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2) * 0.5).clip(0.55, 1)[..., None].astype(np.float32)
rng = np.random.default_rng(7); GRAIN = [rng.integers(-6, 7, (OH, OW, 1), dtype=np.int16) for _ in range(4)]
HONEY = (40, 175, 255)   # BGR
out = EP / "picture3.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
N = int(round(D * FPS))
for f in range(N):
    t = f / FPS
    k = max(i for i, s in enumerate(SH) if s[0] <= t + 1e-6)
    t0, n, a0, a1, ex = SH[k]; t1 = SH[k + 1][0] if k + 1 < len(SH) else D
    u = (t - t0) / max(t1 - t0, 1e-3); e = ease(u)
    cx, cy, z = (a0[i] + (a1[i] - a0[i]) * e for i in range(3))
    rot = ex.get("sway", 0) * math.sin(t * 1.7) + ex.get("spin", 0) * e
    if ex.get("jitter"): cx += 0.002 * math.sin(t * 40); cy += 0.002 * math.cos(t * 37)
    fr = view(img(n), cx, cy, z, rot)
    if ex.get("flicker"): fr = cv2.convertScaleAbs(fr, alpha=1.0 + 0.04 * math.sin(t * 13) * math.sin(t * 7.3))
    def to_screen(px, py): return ((px - cx) * OW * z + OW / 2, (py - cy) * OH * z + OH / 2)
    if "drops" in ex:
        pts = []
        for j, (x0, y0, x1, y1) in enumerate(ex["drops"]):
            ph = ((t - t0) / 1.1 + j * 0.45) % 1.0; q = ph ** 1.8
            x, y = to_screen(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q)
            pts.append((x, y, min(1.0, ph * 6) * (1 - max(0, ph - 0.9) * 10)))
        fr = glow(fr, pts, HONEY, 26 * z, 1.6)
    if "eyes" in ex:
        a = 0.55 + 0.45 * math.sin(t * 5.0) ** 2
        fr = glow(fr, [(*to_screen(x, y), a) for x, y in ex["eyes"]], ex["eyecol"], 30 * z, 1.4)
    if "glow" in ex:
        x, y = to_screen(*ex["glow"]); fr = glow(fr, [(x, y, 0.7 + 0.3 * math.sin(t * 3))], HONEY, 60 * z, 1.2)
    if ex.get("card"):
        fr = cv2.GaussianBlur(fr, (0, 0), 6); fr = cv2.convertScaleAbs(fr, alpha=0.28)
    fr = (fr.astype(np.float32) * VIG).astype(np.int16) + GRAIN[f % 4]
    p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("picture ->", out, f"{N} frames {D:.2f}s")

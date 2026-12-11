#!/usr/bin/env python3
"""cast_check.py - acceptance sheet for the p25 cast (Job A of SPEC_s033_p25.md): top row = crops from the old engine3 sheets,
bottom row = the new p25 Arjuna / Krishna. usage: cast_check.py [out.jpg] [t]"""
import sys, math
from pathlib import Path
import numpy as np, cv2, skia
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
EP = Path(__file__).resolve().parents[1] / "episodes"
TW, TH = 360, 640

def old_row():
    st = cv2.imread(str(EP / "s033/stills.jpg")); sh = cv2.imread(str(EP / "s032/out/s032_sheet.jpg"))
    def tile(img, r, c, w, h, crop=None):
        im = img[r * h:(r + 1) * h, c * w:(c + 1) * w]
        if crop: x0, y0, x1, y1 = crop; im = im[int(y0 * im.shape[0]):int(y1 * im.shape[0]), int(x0 * im.shape[1]):int(x1 * im.shape[1])]
        return cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA)
    w, h = st.shape[1] // 8, st.shape[0] // 6; w2, h2 = sh.shape[1] // 7, sh.shape[0] // 2
    return [tile(st, 2, 4, w, h), tile(sh, 0, 0, w2, h2), tile(st, 1, 2, w, h), tile(st, 3, 0, w, h), tile(st, 2, 1, w, h, (0.15, 0.05, 0.85, 0.5))]

def new_tile(kind, pose, x, y, s, t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    gradient_rect(c, W, H, [(0, (60, 40, 110)), (0.45, (214, 110, 90)), (0.7, (255, 180, 100)), (1, (40, 20, 30))], y0=0, y1=1920)
    disc(c, 600, 1150, 260, (255, 236, 180), halo=2.0)
    rig = Rig(); c.save(); c.translate(x, y); c.scale(s, s); human(c, rig, pose, kind, t, seed=3); c.restore()
    rig.draw(c, rim=col((255, 214, 160)), rw=4.2, light=(-4, -3))
    im = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
    return cv2.cvtColor(cv2.resize(np.ascontiguousarray(im), (TW, TH), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR)

def new_row(t=1.3):
    stand = dict(sh_f=-20, el_f=-40, hand_f="open", sh_b=14, el_b=-20, hip_f=-6, hip_b=6, look=(3, 0))
    seat = dict(hip_f=-86, kn_f=88, hip_b=-80, kn_b=84, sh_f=-30, el_f=-60, hand_f="open", sh_b=10, el_b=-40, torso=6, neck=6, brow=-0.6, look=(2, 3))
    close = dict(neck=-4, eye=1.0, brow=-0.5, look=(4, -2), sh_f=-40, el_f=-80, hand_f="open")
    palm = dict(sh_f=-58, el_f=-96, wr_f=-10, hand_f="open", sh_b=12, el_b=-24, hip_f=-4, hip_b=8, smile=0.6, look=(-2, 1))
    kclose = dict(neck=2, eye=0.8, smile=0.7, look=(-2, 1), sh_f=-58, el_f=-96, hand_f="open")
    return [new_tile("arjuna", stand, 520, 1020, 2.2, t), new_tile("arjuna", seat, 500, 1150, 2.2, t), new_tile("arjuna", close, 470, 1640, 4.0, t),
            new_tile("krishna", palm, 500, 1060, 2.2, t), new_tile("krishna", kclose, 470, 1660, 4.0, t)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/cast_check.jpg"; t = float(sys.argv[2]) if len(sys.argv) > 2 else 1.3
    S = np.vstack([np.hstack(old_row()), np.hstack(new_row(t))])
    for k, txt in enumerate(("OLD (engine3 sheets)", "NEW (p25 cast)")): cv2.putText(S, txt, (10, 30 + k * TH), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(out, S, [cv2.IMWRITE_JPEG_QUALITY, 88]); print("cast check ->", out, S.shape)

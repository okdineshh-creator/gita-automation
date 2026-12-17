#!/usr/bin/env python3
"""s904 - "Why Did Krishna Break His Own Promise?" on the p25 kit (17 Dec 2026; Opus build, Fable advisor notes applied).
Story (Ganguli, Udyoga Parva 7 + Bhishma Parva 59): Krishna said he would not fight, only drive Arjuna's chariot. On the third
day Bhishma routs the Pandavas and Arjuna holds back; Krishna drops the reins, jumps down and runs at Bhishma whirling his
discus. Bhishma bows: "Come, Lord of the gods. To be slain by you is my good fortune." Arjuna seizes his hands, then his legs,
and stops him at the tenth step: "I will not withdraw." Verse card Gita 2.3 ("Stand up").
Idea-object: the DISCUS, a white-gold spinning ring, always the hottest pixel. It appears in the hook, then only from l07.
Match cuts on a round glow: ring -> dawn sun -> chariot hub -> ... -> gold ring of the void -> ring of the hook (loop).
The hook question is drawn in the picture at 60 fps (word stagger, back-ease pop), caption off for l01.
Every cut / action comes from word lookups (F.at), so the real VoiceStudio timeline re-times the film.
run: .venv/bin/python tools/build_s904.py episodes/s904 [--fps 60] [--stills auto] [--check] [--strip a,b] [--contact]"""
import math, sys
from pathlib import Path
import numpy as np, skia, cv2
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
from p25_sets import puppet, joint, at_world, walk, walk_bob, glow_void
from build_s903 import (stroke, mix, clamp, camfor, scr, hills, horse, chariot, wheel, big_hand, top_dim, ash_drift, contact, streak)
FL = 1500
SUN = (255, 196, 120); WARM = (255, 214, 160); BONE = (236, 230, 214); DUST = (214, 150, 90); RINGC = (255, 236, 170); COOLR = (200, 214, 255)
FONT = skia.Typeface.MakeFromFile(str(Path(__file__).resolve().parents[1] / "engine" / "fonts" / "DejaVuSans-Bold.ttf"))

# ================================================================== idea-object: the discus
def discus(cc, x, y, r, t, spin=1.0, a=1.0, flare=0.0, rot0=0.0):
    """white-gold spinning ring with teeth; spin 0 = still. Always the hottest thing in frame."""
    if a <= 0.01 or r <= 0.5: return
    halo(cc, x, y, r * (3.2 + 2.2 * flare), (255, 210, 120), (0.75 + 0.25 * flare) * a)
    ang = rot0 + t * 900 * spin
    cc.save(); cc.translate(x, y); cc.rotate(ang)
    ring = skia.Path(); ring.addCircle(0, 0, r); cc.drawPath(ring, stroke((255, 196, 90), 255 * a, r * 0.34))
    cc.drawPath(ring, stroke(RINGC, 255 * a, r * 0.20)); cc.drawPath(ring, stroke((255, 255, 240), 255 * a, r * 0.07))
    for k in range(12):
        cc.save(); cc.rotate(k * 30); cc.drawPath(P((-r * 0.09, -r * 1.12), (r * 0.09, -r * 1.12), (r * 0.03, -r * 1.36)), skia.Paint(Color=col(RINGC, 255 * a), AntiAlias=True)); cc.restore()
    for k in range(3):                                                     # motion arcs while spinning
        if spin > 0.05:
            arc = skia.Path(); arc.addArc(skia.Rect(-r * 1.5, -r * 1.5, r * 1.5, r * 1.5), k * 120, 70)
            cc.drawPath(arc, stroke((255, 230, 160), 120 * a * min(1, spin), r * 0.06))
    cc.restore()
    glow(cc, x, y, r * 0.35, (255, 250, 230), 0.6 * a)
    sparkle(cc, x + r * 0.7, y - r * 0.7, r * (0.9 + 0.5 * math.sin(t * 5) + 1.6 * flare), (255, 250, 230), (0.6 + flare) * a, rot=t * 60)

def bow(cc, x, y, L, ang, rim=WARM, a=1.0):
    """a tall bow (arc + string) gripped at (x, y), rotated ang deg (0 = upright)"""
    cc.save(); cc.translate(x, y); cc.rotate(ang)
    p = skia.Path(); p.moveTo(0, -L / 2); p.quadTo(L * 0.22, 0, 0, L / 2)
    cc.drawPath(p, stroke((16, 12, 18), 255 * a, 13)); cc.drawPath(p, stroke(rim, 150 * a, 3))
    cc.drawLine(0, -L / 2, 0, L / 2, stroke(rim, 110 * a, 2)); cc.restore()

def puff(cc, x, y, t, t0, s=1.0, rgb=DUST):
    """a dust puff that grows and fades (never pops)"""
    u = (t - t0) / 1.1
    if u <= 0 or u >= 1: return
    e = E(u, "out"); r = 40 * s + 160 * s * e
    cc.drawOval(skia.Rect(x - r * 1.5, y - r * 0.7, x + r * 1.5, y + r * 0.3), skia.Paint(Color=col(rgb, 150 * (1 - u)), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.35)))

def hook_text(c, tau):
    """the opening question, screen space, 60 fps: word stagger 4 frames, back-ease from 85%, PROMISE in gold.
    tau = time since frame 0 (negative = end of the loop, where the first word returns so last frame == first frame)"""
    ROWS = (["WHY", "DID", "KRISHNA"], ["BREAK", "HIS", "OWN"], ["PROMISE?"]); s0 = RS[0]
    c.save(); c.scale(s0, s0)
    if tau < 0: out = 0.0
    else: out = ramp(tau, T_HOOK_END - 0.22, 0.2, "in")
    k = 0
    for row, words in enumerate(ROWS):
        sz = 124 if row == 2 else 92; font = skia.Font(FONT, sz)
        widths = [font.measureText(w) for w in words]; sp = 24; tot = sum(widths) + sp * (len(words) - 1); x = 540 - tot / 2; y = (372, 488, 634)[row]
        for w, wd in zip(words, widths):
            d = k * 4 / 60.0
            if tau >= 0: u = 1.0 if k == 0 else clamp((tau - d) / 0.1); sc = 0.85 + 0.15 * E(clamp((tau - d) / 0.2), "back") if k else 0.85 + 0.15 * E(clamp(tau / 0.2), "back")
            else: u = (1.0 - ramp(tau, -0.7, 0.6, "inout")) * 0 + (ramp(tau, -0.7, 0.6) if k == 0 else 0.0); sc = 0.85
            a = u * (1 - out)
            if a > 0.01:
                cx = x + wd / 2; c.save(); c.translate(cx, y - sz * 0.35); c.scale(sc, sc); c.translate(-cx, -(y - sz * 0.35))
                gold = w.startswith("PROMISE")
                c.drawString(w, x + 4, y + 6, font, skia.Paint(Color=skia.Color(0, 0, 0, int(140 * a)), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
                c.drawString(w, x, y, font, skia.Paint(Color=skia.Color(8, 6, 16, int(255 * a)), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14, StrokeJoin=skia.Paint.kRound_Join))
                c.drawString(w, x, y, font, skia.Paint(Color=skia.Color(*((255, 200, 70) if gold else (255, 255, 255)), int(255 * a)), AntiAlias=True))
                c.restore()
            x += wd + sp; k += 1
    c.restore()

# ================================================================== sets (all new for this film)
def dawn_field(c, t, V, sun=(820, 1180, 120), dust=0.0, army=1.0, white=1.0, arrows=0.0, fg=True, t_arrow0=0.0):
    """A: Kurukshetra at dawn: indigo sky to saffron, low sun screen-right, two armies as spear rows, white banners on Bhishma's side"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (24, 20, 52)), (0.38, (70, 44, 82)), (0.6, (196, 108, 70)), (0.74, (246, 170, 96)), (1, (60, 34, 30))], y0=0, y1=1800)
    with V(0.12) as cc:
        sx, sy, sr = sun; halo(cc, sx, sy, sr * 4, (255, 170, 90), 0.42); disc(cc, sx, sy, sr, (255, 214, 150), halo=2.0, a=0.8)
    with V(0.35) as cc: hills(cc, 1330, 70, 3.1, (84, 46, 56), edge=(255, 170, 110), ea=60)
    with V(0.55) as cc:
        for side, (x0, x1, rgb) in enumerate(((-900, 420, (52, 30, 44)), (700, 2200, (60, 36, 46)))):
            for k in range(int((x1 - x0) / 22)):
                x = x0 + k * 22 + 6 * math.sin(k); h = 70 + 30 * h01(k, side + 4)
                fill(cc, P((x - 2, 1410), (x + 2, 1410), (x + 1, 1410 - h), (x - 1, 1410 - h)), col(rgb, 255 * army))
            fill(cc, P((x0, 1410), (x1, 1410), (x1, 1450), (x0, 1450)), col(rgb, 255 * army))
        for k, x in enumerate((900, 1160, 1460, 1760)):                  # Bhishma's white banners
            cc.save(); cc.translate(x, 1410); fill(cc, P((-3, 0), (3, 0), (2, -380), (-2, -380)), col((50, 30, 40)))
            pts = chain(0, -370, 260, 5, 34, 2, 14, t + k, 2.4, 0.7); cc.drawPath(ribbon(pts, 46, 26, False), skia.Paint(Color=col(BONE, 230 * white), AntiAlias=True)); cc.restore()
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((44, 26, 22))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 176, 110), 130, 3))
        for k in range(14):
            x = -500 + k * 170 + 50 * h01(k, 8); fill(cc, P((x - 60, FL + 30 + 20 * h01(k, 2)), (x + 70, FL + 26), (x + 20, FL + 14)), col((30, 18, 16)))
        ash_drift(cc, t, 26, (255, 190, 130), 0.4, 21, 0.5, 600, 1600)
        if arrows > 0:
            for k in range(9):                                            # Bhishma's arrows: white streaks right to left
                ph = ((t - t_arrow0) * 1.3 + h01(k, 61)) % 1.0; x = 1900 - ph * 2600; y = 700 + 500 * h01(k, 62) + ph * 240
                streak(cc, t, x, y, 188 + 6 * h01(k, 63), 260, arrows * (1 - abs(ph - 0.5) * 1.6))
    if dust > 0:
        with V(1.35) as cc:
            for k in range(5):
                y = 1560 + k * 90; x = -700 + ((t * (60 + 20 * k) + k * 420) % 2400)
                cc.drawOval(skia.Rect(x - 700, y - 60, x + 700, y + 60), skia.Paint(Color=col(DUST, 70 * dust), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 34)))
    if fg:
        with V(1.5) as cc:
            for k, x in enumerate((-260, 1320)):
                cc.save(); cc.translate(x, 2300); cc.rotate(14 if k else -18); fill(cc, P((-7, 0), (7, 0), (4, -1500), (-4, -1500)), col((10, 6, 8))); cc.restore()

def ground_set(c, t, V, sun=(900, 900, 90), dust=1.0):
    """C: ground level, low angle: churned earth close to the lens, sky band with the low sun, dust drifting"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (40, 28, 60)), (0.4, (210, 120, 76)), (0.6, (250, 184, 110)), (1, (70, 40, 30))], y0=0, y1=1700)
    with V(0.15) as cc: sx, sy, sr = sun; halo(cc, sx, sy, sr * 4, (255, 180, 100), 0.4); disc(cc, sx, sy, sr, (255, 220, 160), halo=1.8, a=0.75)
    with V(0.5) as cc: hills(cc, 1160, 40, 7.3, (90, 52, 50), edge=(255, 180, 110), ea=70)
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((56, 34, 26))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 186, 120), 140, 3))
        for k in range(30):
            x = -1200 + k * 160 + 60 * h01(k, 3); cc.drawOval(skia.Rect(x - 50, FL + 20 + 120 * h01(k, 5), x + 50, FL + 36 + 120 * h01(k, 5)), skia.Paint(Color=col((36, 22, 18)), AntiAlias=True))
    with V(1.4) as cc:
        for k in range(4):
            y = 1500 + k * 100; x = -600 + ((t * (90 + 30 * k) + k * 520) % 2400)
            cc.drawOval(skia.Rect(x - 600, y - 70, x + 600, y + 70), skia.Paint(Color=col(DUST, 80 * dust), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 36)))
        for k in range(6):
            x = -300 + k * 300 + 60 * h01(k, 9); cc.drawOval(skia.Rect(x - 120, 1880, x + 120, 1990), skia.Paint(Color=col((20, 12, 10)), AntiAlias=True))

def void_set(c, t, V, ring_a=1.0, spin=0.15, ring_r=130, ring_xy=(500, 1010)):
    """E: the timeless gold void for the verse; the discus as a slow gold ring behind Krishna"""
    glow_void(c, t, V, 1.0, 1.0)
    with V(0.6) as cc: discus(cc, ring_xy[0], ring_xy[1], ring_r, t, spin, ring_a * 0.75)

# ================================================================== cast helpers
def KR(**k):
    p = dict(torso=0, neck=2, sh_f=8, el_f=-14, sh_b=10, el_b=-18, hip_f=-4, hip_b=6, eye=1.0, brow=0.0, flutter=7, trail=6); p.update(k); return p
def AR(**k):
    p = dict(torso=0, neck=0, sh_f=6, el_f=-16, sh_b=12, el_b=-20, hip_f=-4, hip_b=6, eye=1.0, brow=0.0, flutter=7, trail=6); p.update(k); return p
def BH(**k):
    p = dict(torso=0, neck=0, sh_f=-10, el_f=-40, sh_b=20, el_b=-30, hand_b="fist", hip_f=-3, hip_b=5, flutter=6, trail=4); p.update(k); return p
def krishna(cc, pose, x, y, s, t, flip=1.0, rim=WARM, light=(4, -3)): puppet(cc, "krishna", pose, x, y, s, t, 5, flip, rim, 4.4, light)
def arjuna(cc, pose, x, y, s, t, flip=1.0, rim=WARM, light=(4, -3), bow_a=0.0):
    puppet(cc, "arjuna", pose, x, y, s, t, 7, flip, rim, 4.4, light)
    if bow_a > 0: hx, hy = at_world(x, y, s, flip, joint(pose, "hand_b")); bow(cc, hx, hy, 560 * s, -8 * flip + pose.get("bow_tilt", 0), rim, bow_a)
def bhishma(cc, pose, x, y, s, t, flip=-1.0, rim=BONE, light=(4, -3)):
    puppet(cc, "king", pose, x, y, s, t, 11, flip, rim, 4.6, light)
    hx, hy = at_world(x, y, s, flip, joint(pose, "hand_b")); bow(cc, hx, hy, 600 * s, 6 + pose.get("bow_tilt", 0), rim)
def hip(s): return FL - 312 * s
def kr_hand(pose, x, y, s, flip=1.0, sd="f"): return at_world(x, y, s, flip, joint(pose, "hand_" + sd, 24))
def headw(pose, x, y, s, flip=1.0): return at_world(x, y, s, flip, joint(pose, "head"))
def run_pose(ph, amp=1.3, lean=-16): p = dict(walk(ph, amp)); p.update(torso=lean, neck=8, kn_f=p["kn_f"] * 1.6, kn_b=p["kn_b"] * 1.6); return p

def pandava_chariot(cc, x, t, s=1.0, spin=0.0, kpose=None, apose=None, gallop=0.0, rim=WARM, bow_a=1.0, reins=1.0, kx_off=0.0):
    """B: Arjuna's chariot facing right; Krishna at the front holding the reins, Arjuna behind. Returns (krishna hip, arjuna hip)."""
    hs = 1.15 * s; hy = FL - 222 * hs
    for k, dx in enumerate((760, 900)): horse(cc, x + dx * s, hy - 8 * k * s, hs, t, gallop * t * 1.6 + k * 0.3, rim)
    chariot(cc, x, t, s, rim, spin)
    floor = FL - 260 * s - 70 * s; ks = 0.92 * s
    kp = kpose or KR(sh_f=-58, el_f=-50, hand_f="fist", sh_b=-40, el_b=-60, hand_b="fist")
    ap = apose or AR()
    kx, ky = x + 110 * s + kx_off, floor - 312 * ks; ax, ay = x - 130 * s, floor - 312 * ks * 1.02
    arjuna(cc, ap, ax, ay, ks * 1.02, t, 1.0, rim, bow_a=bow_a)
    krishna(cc, kp, kx, ky, ks, t, 1.0, rim)
    if reins > 0:
        hx, hy = kr_hand(kp, kx, ky, ks); tx, ty = x + 960 * s, hy + 40 * s
        pts = [(lerp(hx, tx, u), lerp(hy, ty, u) + 60 * s * math.sin(math.pi * u) * (1 + 0.3 * math.sin(t * 6))) for u in np.linspace(0, 1, 12)]
        pth = skia.Path(); pth.moveTo(*pts[0]); [pth.lineTo(*p) for p in pts[1:]]; cc.drawPath(pth, stroke((40, 26, 20), 255 * reins, 7)); cc.drawPath(pth, stroke(rim, 120 * reins, 2))
    return (kx, ky, ks), (ax, ay, ks * 1.02)

def bhishma_chariot(cc, x, t, s=1.0, pose=None, rim=BONE):
    """D: Bhishma's chariot facing LEFT with a white banner; Bhishma standing, bow in hand"""
    cc.save(); cc.translate(2 * x, 0); cc.scale(-1, 1); chariot(cc, x, t, s, rim, 0.0); cc.restore()
    floor = FL - 260 * s - 70 * s; bs = 0.95 * s; bx, by = x - 20 * s, floor - 312 * bs
    pts = chain(x + 110 * s, FL - 260 * s - 690 * s, 300, 5, 44 * s, 2, 12, t, 2.0, 0.7)
    cc.drawPath(ribbon(pts, 60 * s, 30 * s, False), skia.Paint(Color=col(BONE, 235), AntiAlias=True))
    bhishma(cc, pose or BH(), bx, by, bs, t, -1.0, rim)
    return bx, by, bs

# ================================================================== the film
def build(ep):
    global T_HOOK_END
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def end(line): return F.ends[line]

    # ---- l01 hook: ECU Krishna, the discus spinning above his raised finger, the question pops in
    T2 = at("l02"); T_HOOK_END = T2; t_prom = at("l01", 6)
    HX, HS = 470, 3.0; HY = hip(HS) + 520
    def hook_pose(tau):
        k = math.sin(tau * 1.1)
        return KR(torso=-2, neck=-6 + 1.5 * k, sh_f=-112 + 3 * k, el_f=-70, wr_f=-20, hand_f="reach", sh_b=12, eye=1.0, look=(5, -3), brow=0.6 + 0.2 * k, trail=10, flutter=10)
    RING_HOOK = None
    def ring_pos(tau):
        p = hook_pose(tau); hx, hy = kr_hand(p, HX, HY, HS); return hx + 10, hy - 120
    def hook(c, t, V, tau=None):
        tau = t if tau is None else tau; t = tau
        dawn_field(c, t, V, sun=(1500, 600, 60), fg=False, army=0.0, white=0.0)
        with V(1.0) as cc:
            halo(cc, 300, 900, 900, (90, 70, 170), 0.35)
            krishna(cc, hook_pose(tau), HX, HY, HS, t, 1.0, (255, 220, 170), (4, -3))
            rx, ry = ring_pos(tau); discus(cc, rx, ry, 88, t, 1.0, 1.0, 0.6 * pulse(tau, t_prom, 0.08, 0.5) if tau >= 0 else 0.0)
        with V(1.3) as cc: ash_drift(cc, t, 14, (255, 200, 140), 0.9, 31, 0.8, 0, 1920, 2.2)
        hook_text(c, tau)
    R0 = ring_pos(0.0); HH = headw(hook_pose(0.0), HX, HY, HS); WS = (430 + (R0[0] - HH[0]) * 0.95, 1110 + (R0[1] - HH[1]) * 0.95)
    hook_keys = [(0, camfor(R0[0], R0[1], *WS, 0.95)), (T2, camfor(R0[0], R0[1], *WS, 1.04), "lin")]
    hand = lambda t: (6 * math.sin(t * 1.6 + 0.4), 5 * math.sin(t * 2.0 + 1.1))
    F.shot("1 hook", 0, hook, hook_keys, track=hand, amb="amb_battlefield")
    sfx(0.0, "shimmer", 0.35); sfx(t_prom, "glint", 0.45); sfx(T2 - 0.3, "riser", 0.25, dur=0.3)

    # ---- l02 Before the war, / he gave his word: he would not fight.   ring -> dawn sun (match)
    T3 = at("l02", 3); T4 = at("l03"); t_fight = at("l02", 10)
    SUNA = (820, 1180, 120)
    def before(c, t, V):
        dawn_field(c, t, V, sun=SUNA, army=1.0)
        with V(1.0) as cc:
            ks = 1.0; kp = KR(neck=-4, look=(3, 1)); krishna(cc, kp, 330, hip(ks), ks, t, 1.0, WARM)
            ap = AR(neck=4, look=(-3, 0)); arjuna(cc, ap, 560, hip(ks), ks * 1.04, t, -1.0, WARM, bow_a=1.0)
    c_sun = camfor(SUNA[0], SUNA[1], *scr(*R0, hook_keys[-1][1]), 1.6, 0.12)
    F.shot("2 before war", T2, before, keys(T2, (T2, (620, 1040, 1.15)), (T3, (500, 1100, 1.32), "out")), amb="amb_battlefield")
    sfx(T2, "whoosh_deep", 0.3)
    def word_pose(t):
        u = ramp(t, t_fight - 0.25, 0.35, "back"); return KR(torso=-2, neck=lerp(4, -2, u), sh_f=lerp(10, -78, u), el_f=lerp(-14, -40, u), wr_f=lerp(0, -40, u), hand_f="open", brow=lerp(0.0, 0.5, u), look=(5, -1), smile=0.2)
    def gaveword(c, t, V):
        dawn_field(c, t, V, sun=(980, 1050, 90), army=1.0)
        with V(1.0) as cc:
            ks = 1.0; krishna(cc, word_pose(t), 420, hip(ks), ks, t, 1.0, WARM)
            hx, hy = kr_hand(word_pose(t), 420, hip(ks), ks); halo(cc, hx, hy, 70, (255, 220, 150), 0.35 * ramp(t, t_fight, 0.3))
    KH2 = headw(KR(), 420, hip(1.0), 1.0)
    F.shot("3 gave word", T3, gaveword, keys(T3, (T3, camfor(KH2[0], KH2[1] + 200, 520, 900, 1.8)), (T4, camfor(KH2[0], KH2[1] + 200, 520, 880, 2.0), "out")), amb="amb_battlefield")
    sfx(t_fight, "hand_clench", 0.35)

    # ---- l03 No weapons. / He would only drive Arjuna's chariot.
    T5 = at("l03", 2); T6 = at("l04"); t_weap = at("l03", 1)
    def noweap(c, t, V):
        dawn_field(c, t, V, sun=(780, 820, 70), army=0.6, fg=False)
        with V(1.0) as cc:
            e = ramp(t, T4, 0.5, "out"); big_hand(cc, 600, 1560, 1.5, lerp(196, 182, e), t, "open", WARM, curl=lerp(30, 0, e))
            halo(cc, 560, 1180, 160, (255, 220, 160), 0.25 * e)
    F.shot("4 no weapons", T4, noweap, keys(T4, (T4, (560, 1000, 1.0)), (T5, (560, 960, 1.1), "out")), amb="amb_battlefield")
    sfx(t_weap, "cloth_rustle", 0.35)
    CX = 300
    def drive(c, t, V):
        dawn_field(c, t, V, sun=(1100, 1150, 90), dust=0.7, army=0.8)
        with V(1.0) as cc:
            pandava_chariot(cc, CX + 120 * (t - T5), t, 1.0, spin=(t - T5) * 140, gallop=1.0)
    F.shot("5 chariot", T5, drive, keys(T5, (T5, (760, 1080, 0.95)), (T6, (900, 1060, 1.0), "lin")), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(T5, "footstep_dirt", 0.4); sfx(T5 + 0.3, "footstep_dirt", 0.35)

    # ---- l04 Then Bhishma began / tearing their army apart.
    T7 = at("l04", 3); T8 = at("l05"); t_tear = at("l04", 4)
    BX = 640
    def bhishma_rises(c, t, V):
        dawn_field(c, t, V, sun=(1500, 1160, 70), army=1.0, arrows=ramp(t, T6 + 0.3, 0.4), t_arrow0=T6)
        with V(1.0) as cc:
            u = ramp(t, T6 + 0.2, 0.5, "back"); bp = BH(sh_b=lerp(20, -70, u), el_b=lerp(-30, -10, u), bow_tilt=lerp(0, -70, u), neck=lerp(4, -4, u))
            bhishma_chariot(cc, BX, t, 1.0, bp)
    F.shot("6 bhishma", T6, bhishma_rises, keys(T6, (T6, (520, 1000, 1.05)), (T7, (600, 960, 1.22), "out")), amb="amb_battlefield")
    sfx(T6 + 0.25, "bow_creak", 0.4); sfx(T6 + 0.6, "bow_release", 0.4)
    def tear(c, t, V):
        dawn_field(c, t, V, sun=(860, 1160, 100), army=1.0, arrows=1.0, dust=1.0, t_arrow0=T7)
        with V(1.0) as cc:
            for k, x in enumerate((180, 420, 660, 900)):               # Pandava banners fall one by one (no bodies)
                tf = t_tear + 0.18 * k; a = -70 * E(clamp((t - tf) / 0.5), "in") * (1 if k % 2 else -1) * 0.6 - 70 * E(clamp((t - tf) / 0.5), "in")
                cc.save(); cc.translate(x, FL); cc.rotate(a * 0.9); fill(cc, P((-4, 0), (4, 0), (3, -620), (-3, -620)), col((30, 18, 16)))
                pts = chain(0, -610, 90, 5, 36, 6, 10, t + k, 2.4, 0.7); cc.drawPath(ribbon(pts, 50, 24, False), skia.Paint(Color=col((210, 120, 70)), AntiAlias=True)); cc.restore()
                puff(cc, x + 300, FL, t, tf + 0.45, 1.0)
    F.shot("7 tearing", T7, tear, keys(T7, (T7, (560, 1060, 1.2)), (T8, (520, 1040, 1.3), "lin")), shake=[(t_tear, 18, 0.5)], amb="amb_battlefield")
    for k in range(4): sfx(t_tear + 0.18 * k + 0.4, "arrow_thunk", 0.3)
    sfx(T7, "arrow_fly", 0.45)

    # ---- l05 And Arjuna... / was holding back against his own grandfather.
    T9 = at("l05", 2); T10 = at("l06"); t_hold = at("l05", 3); t_grand = at("l05", 8)
    AS5 = 2.8
    def ar_face(t):
        u = ramp(t, t_hold - 0.1, 0.6); return AR(torso=4, neck=lerp(-4, 14, u), brow=lerp(0.2, -0.9, u), eye=lerp(1.0, 0.6, u), look=(lerp(4, 2, u), lerp(-1, 4, u)), sh_b=-20, el_b=-50, hand_b="fist", trail=10)
    AX5 = 520; AY5 = hip(AS5) + 640
    def arj_close(c, t, V):
        dawn_field(c, t, V, sun=(1200, 700, 60), army=0.0, fg=False)
        with V(1.0) as cc: halo(cc, 900, 600, 700, (255, 170, 100), 0.3); arjuna(cc, ar_face(t), AX5, AY5, AS5, t, 1.0, WARM)
    AH5 = headw(ar_face(T8), AX5, AY5, AS5)
    F.shot("8 arjuna close", T8, arj_close, keys(T8, (T8, camfor(AH5[0], AH5[1], 480, 820, 1.0)), (T9, camfor(AH5[0], AH5[1], 500, 820, 1.08), "out")), drift=0.6, amb="amb_battlefield")
    def grandsire(c, t, V):
        dawn_field(c, t, V, sun=(900, 1090, 80), army=0.8)
        with V(1.0) as cc:
            u = ramp(t, t_grand - 0.2, 0.5); bp = BH(neck=-2, sh_b=-60, el_b=-12, bow_tilt=-60)
            bhishma_chariot(cc, 1180, t, 0.7, bp)
            ap = AR(torso=6, neck=lerp(0, 16, u), sh_b=lerp(-40, 16, u), el_b=lerp(-60, -20, u), hand_b="relax", bow_tilt=lerp(-40, 30, u), brow=-0.8, eye=0.7)
            arjuna(cc, ap, 300, hip(1.5) + 330, 1.5, t, 1.0, WARM, bow_a=1.0)
    F.shot("9 grandfather", T9, grandsire, keys(T9, (T9, (640, 960, 1.0)), (T10, (720, 980, 1.06), "lin")), amb="amb_battlefield")
    sfx(t_grand, "breath_sigh", 0.4)

    # ---- l06 Krishna saw it. / He dropped the reins,
    T11 = at("l06", 3); T12 = at("l07"); t_saw = at("l06", 1); t_drop = at("l06", 4)
    KS6 = 2.9; KX6 = 560; KY6 = hip(KS6) + 620
    def kr_saw(t):
        u = ramp(t, t_saw - 0.1, 0.3, "back"); return KR(torso=-4, neck=lerp(8, -4, u), brow=lerp(0.0, 1.0, u), eye=lerp(0.8, 1.15, u), look=(lerp(2, 6, u), 0), sh_f=-58, el_f=-50, hand_f="fist", trail=12)
    def saw(c, t, V):
        dawn_field(c, t, V, sun=(260, 760, 70), army=0.0, fg=False)
        with V(1.0) as cc: halo(cc, 200, 700, 700, (255, 170, 100), 0.3); krishna(cc, kr_saw(t), KX6, KY6, KS6, t, 1.0, WARM)
    KH6 = headw(kr_saw(T10), KX6, KY6, KS6)
    F.shot("10 krishna saw", T10, saw, keys(T10, (T10, camfor(KH6[0], KH6[1], 520, 800, 1.0)), (t_saw + 0.3, camfor(KH6[0], KH6[1], 520, 800, 1.16), "out"), (T11, camfor(KH6[0], KH6[1], 520, 800, 1.18), "lin")), drift=0.5, amb="amb_battlefield")
    sfx(t_saw, "drum_low", 0.35)
    def reins(c, t, V):
        dawn_field(c, t, V, sun=(700, 900, 80), army=0.0, fg=False)
        with V(1.0) as cc:
            u = ramp(t, t_drop - 0.05, 0.45, "in"); op = ramp(t, t_drop - 0.05, 0.2, "out")
            big_hand(cc, 640, 760 + 40 * u, 1.05, 200 - 20 * op, t, "open" if op > 0.5 else "cup", WARM, curl=lerp(60, 0, op))
            ys = 1180 + 520 * u; pth = skia.Path(); pth.moveTo(-100, ys + 60); pth.quadTo(560, ys - 120 + 300 * u, 1200, ys + 40)
            cc.drawPath(pth, stroke((40, 26, 20), 255, 14)); cc.drawPath(pth, stroke(WARM, 140, 3))
    F.shot("11 drops reins", T11, reins, keys(T11, (T11, (600, 1100, 1.1)), (T12, (600, 1160, 1.18), "out")), amb="amb_battlefield")
    sfx(t_drop, "cloth_rustle", 0.45)

    # ---- l07 jumped down, / and ran at Bhishma, / whirling his discus.
    T13 = at("l07", 2); T14 = at("l07", 6); T15 = at("l08"); t_whirl = at("l07", 6)
    def jump(c, t, V):
        dawn_field(c, t, V, sun=(1000, 1120, 90), army=0.8, dust=0.6)
        with V(1.0) as cc:
            u = clamp((t - T12) / max(0.4, T13 - T12)); e = E(u, "inout")
            kx = lerp(400, 760, e); ky = lerp(FL - 330 * 0.82 - 312 * 0.75, hip(0.82), e) - 260 * math.sin(math.pi * u)
            kp = KR(torso=lerp(-10, -20, u), neck=6, sh_f=lerp(-40, -120, u), el_f=-20, sh_b=lerp(10, 60, u), el_b=-20, hip_f=lerp(-60, -10, u), kn_f=lerp(80, 20, u), hip_b=lerp(20, 10, u), kn_b=lerp(40, 30, u), brow=1.0, trail=20, flutter=14)
            pandava_chariot(cc, 260, t, 0.82, kpose=AR(), apose=AR(neck=8, brow=-0.5, sh_f=-30, el_f=-40), reins=0.0, kx_off=-4000)
            krishna(cc, kp, kx, ky, 0.75, t, 1.0, WARM); puff(cc, 780, FL, t, T13 - 0.1, 1.2)
    F.shot("12 jumps down", T12, jump, keys(T12, (T12, (560, 1060, 1.0)), (T13, (680, 1080, 1.05), "out")), amb="amb_battlefield")
    sfx(T13 - 0.05, "sit_thump", 0.45)
    RUNV = 520
    def runner(t, t0, x0, s): ph = (t - t0) * 2.2; return x0 + RUNV * (t - t0), hip(s) + walk_bob(ph, 1.4) * s, ph
    def ran(c, t, V):
        dawn_field(c, t, V, sun=(1500, 1120, 100), army=1.0, dust=1.0)
        with V(1.0) as cc:
            x, y, ph = runner(t, T13, 200, 1.3); kp = run_pose(ph); kp.update(sh_f=-30, el_f=-50, hand_f="fist", brow=1.0, trail=24, flutter=16)
            krishna(cc, kp, x, y, 1.3, t, 1.0, WARM)
            for k in range(6): puff(cc, 200 + RUNV * (T13 + 0.45 * k - T13), FL, t, T13 + 0.45 * k, 0.7)
    F.shot("13 runs", T13, ran, keys(T13, (T13, (420, 1060, 1.05)), (T14, (420 + RUNV * (T14 - T13), 1060, 1.05), "lin")), tin=("whip", 1, 0), amb="amb_battlefield")
    for k in range(4): sfx(T13 + 0.23 * k, "footstep_dirt", 0.35)
    def whirl_pose(t, ph):
        u = ramp(t, t_whirl - 0.2, 0.3, "back"); p = run_pose(ph); p.update(sh_f=lerp(-30, -160, u), el_f=lerp(-50, -10, u), wr_f=-10, hand_f="reach", brow=1.0, trail=24, flutter=16); return p
    def whirl(c, t, V):
        ground_set(c, t, V, sun=(1500, 980, 80))
        with V(1.0) as cc:
            x, y, ph = runner(t, T14, 260, 1.25); p = whirl_pose(t, ph); krishna(cc, p, x, y, 1.25, t, 1.0, WARM)
            hx, hy = kr_hand(p, x, y, 1.25); a = ramp(t, t_whirl - 0.05, 0.25, "out"); discus(cc, hx + 8, hy - 110, 60 + 40 * a, t, 1.0, a, pulse(t, t_whirl, 0.08, 0.7))
            for k in range(4): puff(cc, 260 + RUNV * 0.45 * k, FL, t, T14 + 0.45 * k, 0.8)
    F.shot("14 whirling", T14, whirl, keys(T14, (T14, (560, 980, 1.0)), (T15, (560 + RUNV * (T15 - T14) * 0.9, 980, 1.1), "lin")), flash=(t_whirl, (255, 230, 170)), shake=[(t_whirl, 22, 0.5)], amb="amb_battlefield")
    sfx(t_whirl, "whoosh_deep", 0.5); sfx(t_whirl, "shimmer", 0.4)

    # ---- l08 Bhishma did not run. / He bowed.    (0.5 s hold after "bowed")
    T16 = at("l08", 4); T17 = at("l09"); t_bow = at("l08", 5)
    def notrun(c, t, V):
        dawn_field(c, t, V, sun=(1300, 1000, 80), army=0.5)
        with V(1.0) as cc:
            bp = BH(neck=2 * math.sin(t), sh_b=-20, el_b=-20, bow_tilt=-20); bhishma_chariot(cc, 700, t, 1.0, bp)
            halo(cc, -60, 900, 380, (255, 220, 140), 0.55 + 0.1 * math.sin(t * 9))      # the discus' light coming from the left
    F.shot("15 did not run", T15, notrun, keys(T15, (T15, (560, 980, 1.0)), (T16, (620, 980, 1.08), "out")), amb="amb_battlefield")
    BS17 = 2.4; BX17 = 640; BY17 = hip(BS17) + 520
    def bowpose(t): u = ramp(t, t_bow - 0.1, 0.6, "inout"); return BH(torso=lerp(0, 16, u), neck=lerp(0, 26, u), sh_f=lerp(-10, -60, u), el_f=lerp(-40, -90, u), hand_f="open", sh_b=-14, el_b=-20, bow_tilt=-10, smile=0.4 * u)
    def bowed(c, t, V):
        dawn_field(c, t, V, sun=(900, 520, 60), army=0.0, fg=False)
        with V(1.0) as cc:
            bhishma(cc, bowpose(t), BX17, BY17, BS17, t, -1.0, BONE)
            bh = headw(bowpose(t), BX17, BY17, BS17, -1.0); halo(cc, bh[0] - 300, bh[1] - 120, 300, (255, 220, 140), 0.45)
    BH17 = headw(BH(), BX17, BY17, BS17, -1.0)
    F.shot("16 bowed", T16, bowed, keys(T16, (T16, camfor(BH17[0], BH17[1] + 60, 540, 800, 1.0)), (T17, camfor(BH17[0], BH17[1] + 120, 540, 820, 1.08), "inout")), drift=0.4, amb="amb_battlefield")
    sfx(t_bow, "bell_soft", 0.35)

    # ---- l09 "Come, Lord of the gods. / To be slain by you is my good fortune."
    T18 = at("l09", 5); T19 = at("l10")
    def come(c, t, V):
        dawn_field(c, t, V, sun=(1000, 1100, 70), army=0.3, fg=False)
        with V(1.0) as cc:
            p = BH(torso=8, neck=lerp(26, 6, ramp(t, T17, 0.6)), sh_f=lerp(-60, -100, ramp(t, T17 + 0.2, 0.6)), el_f=-30, hand_f="open", sh_b=-14, el_b=-20, bow_tilt=-10, smile=0.5)
            bhishma(cc, p, 760, hip(1.2) + 140, 1.2, t, -1.0, BONE)
            x = lerp(-200, 220, ramp(t, T17, T18 - T17, "out")); kp = KR(torso=-6, sh_f=-160, el_f=-10, hand_f="reach", brow=0.9, neck=-4)
            krishna(cc, kp, x, hip(1.2) + 140, 1.2, t, 1.0, WARM); hx, hy = kr_hand(kp, x, hip(1.2) + 140, 1.2); discus(cc, hx + 6, hy - 120, 80, t, 1.0, 1.0)
    F.shot("17 come lord", T17, come, keys(T17, (T17, (520, 980, 1.0)), (T18, (560, 1000, 1.06), "lin")), amb="amb_battlefield")
    BS18 = 3.0; BX18 = 620; BY18 = hip(BS18) + 700
    def fortune(c, t, V):
        dawn_field(c, t, V, sun=(1100, 520, 50), army=0.0, fg=False)
        with V(1.0) as cc:
            p = BH(torso=4, neck=6 + 1.5 * math.sin(t), smile=0.7, sh_f=-20, el_f=-30, sh_b=-14, el_b=-20, bow_tilt=-10)
            bhishma(cc, p, BX18, BY18, BS18, t, -1.0, BONE, (-4, -3))
            bh = headw(p, BX18, BY18, BS18, -1.0); halo(cc, bh[0] - 260, bh[1], 380, (255, 220, 150), 0.55); discus(cc, bh[0] - 420, bh[1] - 80, 70, t, 1.0, 0.9)
    BH18 = headw(BH(), BX18, BY18, BS18, -1.0)
    F.shot("18 good fortune", T18, fortune, keys(T18, (T18, camfor(BH18[0], BH18[1], 560, 800, 1.0)), (T19, camfor(BH18[0], BH18[1], 560, 780, 1.12), "inout")), drift=0.4, amb="amb_battlefield")

    # ---- l10 Arjuna leapt down, / grabbed his hands, / then his legs...
    T20 = at("l10", 3); T21 = at("l10", 6); T22 = at("l11"); t_hands = at("l10", 4); t_legs = at("l10", 8)
    def leapt(c, t, V):
        dawn_field(c, t, V, sun=(1200, 1080, 90), army=0.8, dust=0.8)
        with V(1.0) as cc:
            u = clamp((t - T19) / max(0.4, T20 - T19)); x = lerp(200, 620, E(u, "inout")); y = lerp(hip(0.95) - 200, hip(0.95), E(u, "in")) - 200 * math.sin(math.pi * u)
            ap = AR(torso=-18, neck=8, sh_f=-110, el_f=-20, hand_f="reach", sh_b=40, el_b=-20, hip_f=lerp(-70, -20, u), kn_f=lerp(90, 20, u), hip_b=20, kn_b=40, brow=0.8, trail=20, flutter=14)
            arjuna(cc, ap, x, y, 0.95, t, 1.0, WARM); puff(cc, 640, FL, t, T20 - 0.1, 1.0)
            kx = 900 + 300 * (t - T19); kp = run_pose((t - T19) * 2.2); kp.update(sh_f=-160, el_f=-10, hand_f="reach"); krishna(cc, kp, kx, hip(0.95), 0.95, t, 1.0, WARM)
            hx, hy = kr_hand(kp, kx, hip(0.95), 0.95); discus(cc, hx + 6, hy - 90, 50, t, 1.0, 1.0)
    F.shot("19 arjuna leaps", T19, leapt, keys(T19, (T19, (600, 1040, 1.0)), (T20, (700, 1040, 1.05), "out")), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(T20 - 0.1, "sit_thump", 0.4)
    def grab(c, t, V):
        dawn_field(c, t, V, sun=(900, 700, 70), army=0.0, fg=False)
        with V(1.0) as cc:
            u = ramp(t, t_hands - 0.2, 0.3, "back")
            big_hand(cc, 840 + 10 * math.sin(t * 7), 380, 1.0, 40, t, "open", WARM, curl=10)            # Krishna's hand, straining down-left
            discus(cc, 640, 640, 60, t, 1.0, 0.9)
            big_hand(cc, lerp(140, 640, u), lerp(1260, 760, u), 0.95, 217, t, "cup" if u > 0.8 else "open", (255, 200, 150), curl=40 * u)
            big_hand(cc, lerp(60, 560, u), lerp(1380, 880, u), 0.9, 222, t, "cup" if u > 0.8 else "open", (255, 200, 150), curl=40 * u)
    F.shot("20 grabbed hands", T20, grab, keys(T20, (T20, (560, 900, 1.0)), (T21, (580, 880, 1.08), "out")), shake=[(t_hands, 14, 0.35)], amb="amb_battlefield")
    sfx(t_hands, "hand_clench", 0.5)
    def legs(c, t, V):
        ground_set(c, t, V, sun=(300, 980, 70))
        with V(1.0) as cc:
            x0 = 520; kx = x0 + 120 * ramp(t, T21, T22 - T21, "out"); kp = run_pose((t - T21) * 1.2, 0.7, -24); kp.update(sh_f=-160, el_f=-10, hand_f="reach", brow=1.0)
            krishna(cc, kp, kx, hip(1.05), 1.05, t, 1.0, WARM); hx, hy = kr_hand(kp, kx, hip(1.05), 1.05); discus(cc, hx + 6, hy - 100, 70, t, 1.0, 1.0)
            u = ramp(t, t_legs - 0.3, 0.35, "back")
            ap = AR(root=lerp(-30, -62, u), torso=-10, neck=30, sh_f=-28, el_f=-10, hand_f="fist", sh_b=-38, el_b=-6, hand_b="fist", hip_f=40, kn_f=60, hip_b=70, kn_b=40, brow=0.9, trail=10)
            arjuna(cc, ap, kx - lerp(400, 230, u), FL - 170, 1.0, t, 1.0, (255, 200, 150))
    F.shot("21 grabbed legs", T21, legs, keys(T21, (T21, (480, 1120, 1.05)), (T22, (520, 1120, 1.1), "lin")), shake=[(t_legs, 16, 0.4)], amb="amb_battlefield")
    sfx(t_legs, "cloth_rustle", 0.5); sfx(t_legs, "drum_low", 0.35)

    # ---- l11 and stopped him / only at the tenth step.   big moment, then a 1 s breath
    T23 = at("l12"); t_tenth = at("l11", 6)
    STEP0 = T22 + 0.1; NSTEP = 10; DT = (t_tenth - STEP0) / NSTEP
    def drag_x(t): n = clamp((t - STEP0) / (t_tenth - STEP0)); return 300 + 520 * E(n, "out")
    def tenth(c, t, V):
        ground_set(c, t, V, sun=(860, 980, 80), dust=1.2)
        with V(1.0) as cc:
            kx = drag_x(t); stop = ramp(t, t_tenth - 0.05, 0.3, "out"); ph = (t - STEP0) * (1 / DT) * 0.5 * (1 - stop)
            kp = run_pose(ph, 0.8 * (1 - stop) + 0.1, lerp(-26, -6, stop)); kp.update(sh_f=lerp(-160, -120, stop), el_f=-10, hand_f="reach", brow=lerp(1.0, 0.2, stop), neck=lerp(8, -6, stop))
            krishna(cc, kp, kx, hip(1.1), 1.1, t, 1.0, WARM)
            hx, hy = kr_hand(kp, kx, hip(1.1), 1.1); discus(cc, hx + 6, hy - 100, 74, t, 1.0 - 0.95 * stop, 1.0, 0.3 * pulse(t, t_tenth, 0.08, 0.7))
            ap = AR(root=-64, torso=-8, neck=34, sh_f=-26, el_f=-8, hand_f="fist", sh_b=-34, el_b=-6, hand_b="fist", hip_f=40, kn_f=40, hip_b=70, kn_b=30, brow=1.0)
            arjuna(cc, ap, kx - 250, FL - 170, 1.05, t, 1.0, (255, 200, 150))
            for k in range(NSTEP): puff(cc, lerp(300, 820, E((k + 1) / NSTEP, "out")) - 230, FL + 10, t, STEP0 + DT * (k + 1), 0.6 + 0.04 * k)
    F.shot("22 tenth step", T22, tenth, keys(T22, (T22, (420, 1160, 1.0)), (t_tenth, (760, 1140, 1.12), "out"), (T23, (770, 1130, 1.16), "lin")), shake=[(t_tenth, 30, 0.6)], drift=0.4, amb="amb_battlefield")
    for k in range(NSTEP): sfx(STEP0 + DT * (k + 1), "footstep_dirt", 0.22 + 0.02 * k)
    sfx(t_tenth + 0.25, "heartbeat", 0.4)

    # ---- l12 "I swear," Arjuna said. / "I will not withdraw."
    T24 = at("l12", 4); T25 = at("l13"); t_with = at("l12", 7)
    AS12 = 2.6; AX12 = 480; AY12 = hip(AS12) + 600
    def swear_pose(t): u = ramp(t, T23, 0.6); return AR(torso=-6, neck=lerp(-20, -12, u), brow=lerp(-0.6, 0.9, u), eye=lerp(0.7, 1.1, u), look=(6, -4), sh_f=-40, el_f=-60, hand_f="fist", trail=10)
    def swear(c, t, V):
        ground_set(c, t, V, sun=(1000, 600, 60), dust=0.4)
        with V(1.0) as cc: halo(cc, 1000, 500, 500, (255, 220, 150), 0.4); arjuna(cc, swear_pose(t), AX12, AY12, AS12, t, 1.0, WARM)
    AH12 = headw(swear_pose(T23), AX12, AY12, AS12)
    F.shot("23 i swear", T23, swear, keys(T23, (T23, camfor(AH12[0], AH12[1], 500, 820, 1.0)), (T24, camfor(AH12[0], AH12[1], 500, 800, 1.1), "out")), drift=0.5, amb="amb_battlefield")
    def withdraw(c, t, V):
        dawn_field(c, t, V, sun=(860, 1120, 90), army=0.6, fg=False)
        with V(1.0) as cc:
            u = ramp(t, t_with - 0.1, 0.8, "inout")
            kp = KR(torso=-2, neck=lerp(-8, 4, u), sh_f=lerp(-150, -60, u), el_f=lerp(-10, -60, u), hand_f="open", brow=lerp(0.8, -0.2, u), smile=0.4 * u, look=(-2, 3))
            krishna(cc, kp, 640, hip(1.2) + 120, 1.2, t, -1.0, WARM); hx, hy = kr_hand(kp, 640, hip(1.2) + 120, 1.2, -1.0)
            discus(cc, hx, hy - lerp(120, 40, u), lerp(80, 56, u), t, lerp(0.6, 0.0, u), 1.0)
            ap = AR(torso=-6, neck=-12, sh_f=-30, el_f=-60, hand_f="fist", brow=0.8, look=(4, -3)); arjuna(cc, ap, 330, hip(1.2) + 120, 1.2, t, 1.0, WARM, bow_a=1.0)
    F.shot("24 not withdraw", T24, withdraw, keys(T24, (T24, (480, 980, 1.05)), (T25, (500, 960, 1.12), "inout")), amb="amb_battlefield")
    sfx(t_with, "chime_cloud", 0.3)

    # ---- l13 Before the first arrow, Krishna had told him:   still ring -> gold ring of the void
    T26 = at("l14")
    def told(c, t, V):
        void_set(c, t, V, ring_a=ramp(t, T25, 0.5), spin=0.12)
        with V(1.0) as cc:
            kp = KR(neck=-6, sh_f=-40, el_f=-50, hand_f="open", brow=0.2, look=(3, 4)); krishna(cc, kp, 420, hip(1.0), 1.0, t, 1.0, (255, 214, 150))
            ap = dict(AR(torso=40, neck=34, sh_f=20, el_f=-90, hand_f="relax", sh_b=10, el_b=-60, brow=-0.8, eye=0.6), hip_f=-92, kn_f=118, hip_b=-6, kn_b=96, ft_b=40)
            arjuna(cc, ap, 700, hip(1.0) + 150, 1.0, t, -1.0, (255, 214, 150))
    F.shot("25 before arrow", T25, told, keys(T25, (T25, (560, 1100, 0.92)), (T26, (560, 1060, 1.0), "out")), tin="dip", amb="amb_cosmic")
    sfx(T25, "bloom_pad", 0.35)

    # ---- l14 the verse (card over the living void): on "Stand up" Arjuna rises
    T27 = at("l15"); t_stand = at("l14", 16)
    def verse(c, t, V):
        void_set(c, t, V, ring_a=1.0, spin=0.1 + 0.5 * ramp(t, t_stand, 0.6), ring_r=140)
        with V(1.0) as cc:
            k = math.sin(t * 1.2); u = ramp(t, t_stand - 0.1, 0.7, "out")
            kp = KR(neck=-4 + k, sh_f=lerp(-40, -110, u), el_f=lerp(-50, -20, u), hand_f="open", brow=lerp(0.3, 0.8, u), look=(3, lerp(4, -2, u)))
            krishna(cc, kp, 400, hip(1.0) + 60, 1.0, t, 1.0, (255, 214, 150))
            kneel = dict(hip_f=-92, kn_f=118, hip_b=-6, kn_b=96, ft_b=40); stand = dict(hip_f=-4, kn_f=0, hip_b=6, kn_b=0, ft_b=0)
            lg = {k2: lerp(kneel[k2], stand[k2], u) for k2 in kneel}
            ap = dict(AR(torso=lerp(40, 0, u), neck=lerp(34, -4, u), sh_f=lerp(20, -20, u), el_f=lerp(-90, -30, u), hand_f="fist" if u > 0.5 else "relax", brow=lerp(-0.8, 0.8, u), eye=lerp(0.6, 1.1, u)), **lg)
            arjuna(cc, ap, 700, hip(1.0) + 60 + lerp(150, 0, u), 1.0, t, -1.0, (255, 214, 150), bow_a=u)
        top_dim(c, V, 0.85)
    F.shot("card", T26, verse, keys(T26, (T26, (560, 1060, 1.0)), (T27, (560, 1000, 1.1), "inout")), drift=0.6, amb="amb_cosmic")
    sfx(t_stand, "riser", 0.3, dur=0.5); sfx(t_stand + 0.3, "bloom_pad", 0.35)

    # ---- l15 Days later, Arjuna held back. / So Krishna broke his word... / so Arjuna would keep his.   -> loop
    T28 = at("l15", 5); T29 = at("l15", 10); t_broke = at("l15", 7)
    def recap(c, t, V):
        dawn_field(c, t, V, sun=(900, 1100, 90), army=1.0, arrows=0.6, t_arrow0=T27)
        with V(1.0) as cc:
            ap = AR(torso=8, neck=16, sh_b=10, el_b=-20, hand_b="relax", bow_tilt=40, brow=-0.8, eye=0.6); arjuna(cc, ap, 480, hip(1.4) + 200, 1.4, t, 1.0, WARM, bow_a=1.0)
    F.shot("26 held back", T27, recap, keys(T27, (T27, (500, 1000, 1.0)), (T28, (480, 1040, 1.1), "out")), tin="dip", amb="amb_battlefield")
    def broke(c, t, V):
        ground_set(c, t, V, sun=(1500, 980, 80))
        with V(1.0) as cc:
            x, y, ph = runner(t, T28, 240, 1.25); p = run_pose(ph); p.update(sh_f=-160, el_f=-10, hand_f="reach", brow=1.0, trail=24, flutter=16)
            krishna(cc, p, x, y, 1.25, t, 1.0, WARM); hx, hy = kr_hand(p, x, y, 1.25); discus(cc, hx + 8, hy - 110, 100, t, 1.0, 1.0, 0.5 * pulse(t, t_broke, 0.08, 0.6))
    F.shot("27 broke word", T28, broke, keys(T28, (T28, (520, 980, 1.0)), (T29, (520 + RUNV * (T29 - T28) * 0.9, 980, 1.08), "lin")), tin=("whip", 1, 0), flash=(t_broke, (255, 230, 170)), amb="amb_battlefield")
    sfx(t_broke, "whoosh_deep", 0.4)
    # loop: replay the hook at t - D so the last frame equals the first
    k0 = hook_keys[0][1]; k1 = hook_keys[1][1]; vz = (k1[2] - k0[2]) / T2; kpre = camfor(R0[0], R0[1], *WS, k0[2] - vz * 1.0)
    F.shot("28 loop", T29, lambda c, t, V: hook(c, t, V, t - D), keys(T29, (T29, camfor(R0[0], R0[1], 600, 1000, 0.8)), (D - 1.0, kpre, "inout"), (D, k0, "lin")), track=lambda t: hand(t - D), amb="amb_battlefield")
    return F

T_HOOK_END = 2.0
if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

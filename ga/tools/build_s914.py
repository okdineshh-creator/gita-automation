#!/usr/bin/env python3
"""s914 - "The strongest man alive could not lift an old monkey's tail." (Bhima meets Hanuman, Vana Parva, the Saugandhika flower) on the kit.
New here: the high peaks set (snow ridges, dawn, mist), the old monkey lying across the path with its long tail, the golden flower,
Bhima's mace, the giant Hanuman that fills the sky, the monkey flag on the chariot. Krishna speaks only the verse.
run:  .venv/bin/python tools/build_s914.py episodes/s914 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s913 import krishna, KRIM
from build_s904 import bow, puff
from build_s903 import contact

BHR = (255, 150, 110)                                          # Bhima: ember rim
HAN = (255, 196, 110)                                          # Hanuman: saffron gold
SNOW = (220, 230, 255)

def peaks(c, t, V, dawn=0.6, mist=1.0, gold=0.0):
    """the high Himalaya: dawn sky, three ranks of snow ridges with rim light, drifting mist, a stony path"""
    top = mix((10, 12, 34), (60, 40, 70), dawn); mid = mix((30, 30, 70), (230, 140, 90), dawn); low = mix((18, 18, 40), (90, 60, 80), dawn)
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, top), (0.5, mid), (0.75, low), (1, (12, 10, 22))], y0=0, y1=1920)
    with V(0.1) as cc:
        stars(cc, W, H, t, n=40, a=0.6 * (1 - dawn))
        if gold > 0: halo(cc, 540, 700, 900, HAN, 0.5 * gold)
    for p, y, amp, seed, rgb in ((0.25, 1050, 260, 2.1, (40, 40, 80)), (0.45, 1200, 180, 3.7, (28, 26, 58)), (0.7, 1360, 110, 5.3, (18, 16, 36))):
        with V(p) as cc:
            pts = [(-1600, 1920)]
            for k in range(-16, 30):
                x = k * 110; yy = y - amp * (0.5 + 0.5 * math.sin(k * 0.9 + seed)) * (0.6 + 0.4 * math.sin(k * 0.37 + seed * 2)); pts.append((x, yy))
            pts.append((3300, 1920)); fill(cc, P(*pts), col(rgb))
            for k in range(1, len(pts) - 2):
                (x0, y0), (x1, y1) = pts[k], pts[k + 1]
                if min(y0, y1) < y - amp * 0.55: cc.drawLine(x0, y0, x1, y1, stroke(mix(SNOW, (255, 200, 160), dawn * 0.6), 170, 4))
    with V(0.85) as cc:
        for k in range(5):
            fx = (h01(k, 71) * 2400 + t * (22 + 6 * k)) % 2400 - 700
            cc.drawOval(skia.Rect(fx - 420, 1330 + 40 * k - 50, fx + 420, 1330 + 40 * k + 50), skia.Paint(Color=col((220, 210, 230), 34 * mist), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
    with V(1.0) as cc:
        gp = P((-900, FL - 10), (2400, FL - 30), (2400, 3400), (-1300, 3400)); cc.drawPath(gp, skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, FL - 30), skia.Point(0, 2200)], [col(mix((60, 44, 60), (110, 70, 60), dawn)), col((10, 8, 14))]), AntiAlias=True))
        for k in range(9):
            rx = -500 + k * 330 + 90 * h01(k, 13); ry = FL + 140 + 180 * h01(k, 14); rr = 50 + 60 * h01(k, 15)
            fill(cc, P((rx - rr, ry + 20), (rx - rr * 0.6, ry - rr * 0.6), (rx + rr * 0.3, ry - rr * 0.8), (rx + rr, ry + 20)), col((16, 12, 18))); cc.drawLine(rx - rr * 0.6, ry - rr * 0.6, rx + rr * 0.3, ry - rr * 0.8, stroke((255, 190, 150), 70, 2))
        cc.drawLine(-900, FL - 10, 2000, FL - 30, stroke(mix(SNOW, (255, 190, 150), dawn), 120, 3))
        for k in range(14):
            x = -400 + k * 150 + 50 * h01(k, 3); fill(cc, oval(x, FL + 4, 22 + 14 * h01(k, 4), 7), col((40, 30, 40)))

def mace(cc, hx, hy, s, ang, rim=BHR, a=1.0):
    """a heavy war mace held at (hx, hy), ang deg from straight up"""
    r = math.radians(ang); ex, ey = hx + 260 * s * math.sin(r), hy - 260 * s * math.cos(r); bx, by = hx - 40 * s * math.sin(r), hy + 40 * s * math.cos(r)
    cc.drawLine(bx, by, ex, ey, stroke((16, 12, 14), 255 * a, 14 * s)); cc.drawLine(bx, by, ex, ey, stroke(rim, 120 * a, 2))
    cc.drawCircle(ex, ey, 46 * s, skia.Paint(Color=col((16, 12, 14), 255 * a), AntiAlias=True)); cc.drawCircle(ex, ey, 46 * s, stroke(rim, 200 * a, 3))
    for k in range(6): q = math.radians(60 * k); cc.drawCircle(ex + 46 * s * math.cos(q), ey + 46 * s * math.sin(q), 7 * s, skia.Paint(Color=col(rim, 170 * a), AntiAlias=True))

def bhima(cc, pose, x, s, t, flip=1.0, mace_ang=None, dy=0.0):
    y = FL - 312 * s + 40 + dy; hero(cc, pose, x, y, s, t, flip, BHR)
    if mace_ang is not None:
        hx, hy = ashw(pose, x, y, s, flip, "hand_b"); mace(cc, hx, hy, s, mace_ang * flip)
    return y

def tail_pts(x, y, s, t, L=620, lift=0.0, tremble=0.0, to=None):
    ex, ey = (x + L * s, y) if to is None else to; pts = []
    for k in range(14):
        u = k / 13; px = lerp(x, ex, u); base = lerp(y, ey, u ** 3) if to is not None else y
        py = base - 6 * s + 18 * s * math.sin(u * 7 + t * 0.6) * (1 - u) * (1 - u) - lift * 70 * s * u ** 3 + tremble * 3 * s * math.sin(t * 61 + k)
        pts.append((px, py))
    if to is None: pts[-1] = (pts[-1][0] + 20 * s, pts[-1][1] - 50 * s - 8 * s * math.sin(t * 1.7))
    return pts

def monkey(cc, x, s, t, rim=HAN, a=1.0, lift=0.0, tremble=0.0, eye=0.4, L=620, glow_a=0.0, to=None):
    """the old monkey sitting hunched against a rock at the path's edge, facing right, its long tail laid across the way.
    to = (x, y) ends the tail there (in Bhima's hands); eye opens one old eye"""
    y = FL - 30 * s; ink = skia.Paint(Color=col((12, 10, 14), 255 * a), AntiAlias=True); rs = stroke(rim, 210 * a, 3)
    fill(cc, P((x - 190 * s, y + 20 * s), (x - 200 * s, y - 120 * s), (x - 130 * s, y - 210 * s), (x - 40 * s, y - 190 * s), (x - 20 * s, y + 20 * s)), col((20, 18, 26), 255 * a))
    cc.drawLine(x - 200 * s, y - 120 * s, x - 130 * s, y - 210 * s, stroke(rim, 90 * a, 2))
    if glow_a > 0: halo(cc, x, y - 160 * s, 320 * s, rim, 0.5 * glow_a * a)
    tp = tail_pts(x + 40 * s, y - 6 * s, s, t, L, lift, tremble, to)
    cc.drawPath(ribbon(tp, 18 * s, 8 * s), ink); cc.drawPath(ribbon(tp, 18 * s, 8 * s), stroke(rim, 170 * a, 2.5))
    br = 1 + 0.025 * math.sin(t * 1.2)
    body = oval(x - 30 * s, y - 95 * s, 80 * s, 100 * s * br); cc.drawPath(body, ink); cc.drawPath(body, rs)
    for k in range(6):                                                                   # old white fur along the back
        q = math.radians(200 + 26 * k); fx, fy = x - 30 * s + 82 * s * math.cos(q), y - 95 * s + 100 * s * math.sin(q) * br
        cc.drawLine(fx, fy, fx - 14 * s * math.cos(q + 0.6), fy - 14 * s * math.sin(q + 0.6), stroke((235, 230, 225), 150 * a, 2))
    hx, hy = x + 30 * s, y - 210 * s + 3 * s * math.sin(t * 0.8)
    for sx_ in (-1, 1):
        ex_ = hx - 6 * s + sx_ * 46 * s; cc.drawCircle(ex_, hy - 4 * s, 15 * s, ink); cc.drawCircle(ex_, hy - 4 * s, 15 * s, stroke(rim, 150 * a, 2))
    cc.drawCircle(hx, hy, 46 * s, ink); cc.drawCircle(hx, hy, 46 * s, rs)
    mz = oval(hx + 38 * s, hy + 16 * s, 30 * s, 22 * s); cc.drawPath(mz, ink); cc.drawPath(mz, stroke(rim, 190 * a, 2.5))
    cc.drawLine(hx + 40 * s, hy + 26 * s, hx + 62 * s, hy + 24 * s, stroke(rim, 120 * a, 1.6))
    cc.drawArc(skia.Rect.MakeLTRB(hx - 16 * s, hy - 40 * s, hx + 46 * s, hy - 6 * s), 200, 150, False, stroke((240, 236, 230), 200 * a, 4))   # white brow
    for k in range(4): cc.drawLine(hx + 10 * s + 8 * k * s, hy + 38 * s, hx + 6 * s + 9 * k * s, hy + 58 * s, stroke((235, 230, 225), 150 * a, 2))  # beard
    if eye > 0.05: glow(cc, hx + 22 * s, hy - 6 * s, 5 * s, (255, 240, 200), eye * a)
    else: cc.drawLine(hx + 14 * s, hy - 6 * s, hx + 30 * s, hy - 4 * s, stroke(rim, 170 * a, 2))
    for k in (0, 1):                                                                     # arm on knee, feet
        lx = x + 10 * s + 30 * s * k; cc.drawLine(lx, y - 120 * s, lx + 40 * s, y - 50 * s, stroke((12, 10, 14), 255 * a, 14 * s)); cc.drawLine(lx, y - 120 * s, lx + 40 * s, y - 50 * s, stroke(rim, 120 * a, 2))
    cc.drawPath(oval(x + 30 * s, y - 10 * s, 50 * s, 16 * s), ink)
    return tp

def lotus(cc, x, y, s, t, a=1.0):
    """the golden thousand-petalled flower, glowing"""
    halo(cc, x, y, 220 * s, (255, 220, 140), 0.6 * a)
    for ring, n, L in ((0, 8, 70), (1, 6, 50), (2, 5, 30)):
        for k in range(n):
            q = math.radians(-90 + (k - (n - 1) / 2) * (150 / n) + 6 * math.sin(t * 1.3 + k)); ex, ey = x + L * s * math.cos(q) * 1.1, y + L * s * math.sin(q)
            pth = skia.Path(); pth.moveTo(x, y); pth.quadTo(x + (ex - x) * 0.5 - 18 * s * math.sin(q), y + (ey - y) * 0.5 + 18 * s * math.cos(q), ex, ey)
            pth.quadTo(x + (ex - x) * 0.5 + 18 * s * math.sin(q), y + (ey - y) * 0.5 - 18 * s * math.cos(q), x, y)
            cc.drawPath(pth, skia.Paint(Color=col(mix((255, 236, 170), (255, 170, 80), ring / 2), 230 * a), AntiAlias=True))
    glow(cc, x, y - 6 * s, 10 * s, (255, 252, 230), a)

def giant(cc, x, s, t, a=1.0, rim=HAN):
    """Hanuman's great form: a towering shadow warrior with a monkey's crowned head, a curled tail and a mace, rim-lit gold"""
    if a <= 0.01: return
    pose = dict(torso=-4, neck=2 + 1.0 * math.sin(t * 0.7), sh_f=-150, el_f=-20, hand_f="fist", sh_b=-30, el_b=-60, hand_b="fist", hip_f=-12, kn_f=6, hip_b=12, kn_b=6, eye=1.0, brow=0.4, look=(-3, 2))
    y = FL - 312 * s + 40
    tl = [(x + 60 * s, y + 220 * s), (x + 200 * s, y + 120 * s), (x + 240 * s, y - 60 * s), (x + 170 * s, y - 160 * s), (x + 120 * s, y - 120 * s + 6 * s * math.sin(t))]
    cc.drawPath(ribbon(tl, 26 * s, 10 * s), skia.Paint(Color=col((10, 8, 12), 255 * a), AntiAlias=True)); cc.drawPath(ribbon(tl, 26 * s, 10 * s), stroke(rim, 170 * a, 3))
    hero(cc, pose, x, y, s, t, -1.0, rim, ink=col((10, 8, 12), 255 * a))
    hx, hy = ashw(pose, x, y, s, -1.0, "head"); mz = oval(hx - 30 * s, hy + 20 * s, 26 * s, 18 * s)
    cc.drawPath(mz, skia.Paint(Color=col((10, 8, 12), 255 * a), AntiAlias=True)); cc.drawPath(mz, stroke(rim, 190 * a, 2.5))
    glow(cc, hx - 12 * s, hy - 4 * s, 4 * s, (255, 250, 220), a)
    fx, fy = ashw(pose, x, y, s, -1.0, "hand_f"); mace(cc, fx, fy, s * 1.1, -20, rim, a)

def flag(cc, x, y, s, t, a=1.0, glow_a=1.0):
    """a tall pole with a banner that carries a leaping monkey emblem"""
    cc.drawLine(x, y, x, y - 520 * s, stroke((16, 12, 14), 255 * a, 10 * s)); cc.drawLine(x, y, x, y - 520 * s, stroke(HAN, 120 * a, 2))
    pts = [(x, y - 520 * s + 20 * s * k) for k in range(1)]
    bw, bh = 260 * s, 150 * s; pth = skia.Path(); pth.moveTo(x, y - 520 * s)
    for k in range(9):
        u = k / 8; pth.lineTo(x + bw * u, y - 520 * s + 14 * s * math.sin(u * 5 - t * 4))
    for k in range(9):
        u = 1 - k / 8; pth.lineTo(x + bw * u, y - 520 * s + bh + 14 * s * math.sin(u * 5 - t * 4))
    pth.close(); cc.drawPath(pth, skia.Paint(Color=col((30, 14, 10), 240 * a), AntiAlias=True)); cc.drawPath(pth, stroke(HAN, 200 * a, 3))
    ex, ey = x + bw * 0.5, y - 520 * s + bh * 0.5; halo(cc, ex, ey, 120 * s, HAN, 0.5 * glow_a * a)
    cc.drawCircle(ex - 20 * s, ey - 20 * s, 16 * s, skia.Paint(Color=col(HAN, 230 * a), AntiAlias=True))
    cc.drawPath(ribbon([(ex - 10 * s, ey - 10 * s), (ex + 20 * s, ey + 10 * s), (ex + 50 * s, ey - 20 * s), (ex + 60 * s, ey - 50 * s)], 7 * s, 3 * s), skia.Paint(Color=col(HAN, 230 * a), AntiAlias=True))

def b_pose(t, pull=0.0, laugh=0.0, grab=0.0, shake=0.0):
    p = dict(torso=lerp(-2, -22, pull) + 3 * shake * math.sin(t * 40), neck=lerp(-4, 10, pull) + 2 * math.sin(t * 0.9) + lerp(0, -12, laugh * (0.5 + 0.5 * math.sin(t * 14))),
             sh_f=lerp(-20, lerp(-60, -45, pull), grab), el_f=lerp(-40, -10, grab), hand_f="fist", sh_b=lerp(-10, lerp(-30, -50, pull), grab), el_b=lerp(-50, -20, grab), hand_b="fist",
             hip_f=lerp(-6, -40, pull), kn_f=lerp(4, 50, pull), hip_b=lerp(6, 24, pull), kn_b=lerp(4, 10, pull), eye=1.0, brow=lerp(0.2, 0.9, pull), look=(5, lerp(0, 3, grab)), smile=0.6 * laugh, flutter=6)
    return p

def hands(p, x, s, flip=-1.0):
    y = FL - 312 * s + 40; a = ashw(p, x, y, s, flip, "hand_f"); b = ashw(p, x, y, s, flip, "hand_b"); return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    MX, MS, BX, BS = 250, 1.2, 830, 1.6

    # ---- l01  The strongest man alive / could not lift / an old monkey's tail.
    t_str = at("l01", 1); t_not = at("l01", 4); t_tail = at("l01", 9); T2 = at("l02")
    def hook(c, t, V):
        peaks(c, t, V, dawn=0.7)
        with V(1.0) as cc:
            pu = ramp(t, t_not - 0.3, 0.4) if t >= 0 else 0.0
            p = b_pose(t, pu, 0.0, 1.0, pu); hx, hy = hands(p, 760, BS)
            monkey(cc, MX, MS, t, tremble=1.0 if t >= 0 and t > t_not else 0.0, eye=0.5, to=(hx, hy))
            bhima(cc, p, 760, BS, t, -1.0)
            if t >= 0 and t > t_tail - 0.1: halo(cc, hx, hy, 220, HAN, 0.6 * pulse(t, t_tail, 0.05, 0.9))
        with V(1.3) as cc: ash_drift(cc, t, 14, (230, 230, 255), 0.3, 6, 0.4, 0, 1920, 0.8)
    k0 = (540, 1100, 1.12)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_not, (600, 1150, 1.2), "inout"), *[(k[0], k[1], k[2]) for k in punch(t_tail, 1.3, 420, 1300)], (T2, (420, 1300, 1.34), "lin")],
           shake=[(t_not, 16, 0.4)], track=sway, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_str, "drum_low", 0.45); sfx(t_not, "hand_clench", 0.5); sfx(t_tail, "boom_sub", 0.45)

    # ---- l02  Bhima had the strength / of ten thousand elephants.
    t_st = at("l02", 3); t_ten = at("l02", 5); t_el = at("l02", 7); T3 = at("l03")
    def strength(c, t, V):
        peaks(c, t, V, dawn=0.4); cover(c, V, (60, 10, 0), 0.2 * ramp(t, t_el, 0.4))
        with V(0.6) as cc:
            for k in range(14):                                                          # a herd of elephant shadows on the ridge
                u = ramp(t, t_ten + 0.05 * k, 0.3); ex = -200 + 110 * k; ey = 1270 + 18 * (k % 3)
                if u > 0.01:
                    fill(cc, oval(ex, ey, 60, 38), col((10, 8, 12), 255 * u)); fill(cc, oval(ex - 56, ey - 12, 24, 22), col((10, 8, 12), 255 * u))
                    cc.drawLine(ex - 70, ey, ex - 80, ey + 50, stroke((10, 8, 12), 255 * u, 9)); cc.drawArc(skia.Rect.MakeLTRB(ex - 64, ey - 50, ex + 64, ey + 24), 200, 140, False, stroke(BHR, 120 * u, 2))
        with V(1.0) as cc:
            g = ramp(t, t_st - 0.2, 0.5); p = dict(torso=-4, neck=-6 + 1.5 * math.sin(t), sh_f=-160, el_f=-20, hand_f="fist", sh_b=-160, el_b=-40, hand_b="fist", hip_f=-16, kn_f=8, hip_b=16, kn_b=8, eye=1.0, brow=0.8, look=(0, -3), flutter=10)
            y = bhima(cc, p, 540, 2.0, t, 1.0); hx, hy = ashw(p, 540, y, 2.0, 1, "hand_b"); mace(cc, hx, hy, 2.0, 10)
            halo(cc, 540, FL - 700, 420, BHR, 0.35 + 0.3 * g)
    F.shot("2 strength", T2, strength, keys(T2, (T2, (540, 1000, 1.25)), (t_st, (540, 960, 1.1), "inout"), (t_ten, (540, 1050, 0.95), "inout"), *punch(t_el, 0.9, 540, 1080), (T3, (540, 1080, 0.88), "lin")),
           shake=[(t_el, 30, 0.5)], tin="dip", amb="amb_battlefield")
    sfx(t_st, "drum_low", 0.45); sfx(t_ten, "riser", 0.3, dur=0.5); sfx(t_el, "boom_sub", 0.55)

    # ---- l03  High in the mountains, / he went looking / for a flower for Draupadi.
    t_mt = at("l03", 3); t_fl = at("l03", 9); t_dr = at("l03", 11); T4 = at("l04")
    def climb(c, t, V):
        peaks(c, t, V, dawn=0.5)
        with V(1.0) as cc:
            u = ramp(t, T3, T4 - T3, "lin"); p = walk(walk_ph(t, T3, 1.2), 1.0); p.update(eye=1.0, brow=0.3, look=(5, -2), hand_f="fist", hand_b="fist")
            bhima(cc, p, lerp(120, 520, u), 1.1, t, 1.0)
            a = ramp(t, t_fl - 0.3, 0.5); lotus(cc, 900, 1100, 1.3, t, a)
            if t > t_dr: woman(cc, dict(torso=2, neck=4, eye=0.8, brow=0.2, look=(-3, 0), hip_f=-6, hip_b=6, sh_f=-40, el_f=-60, hand_f="open", sh_b=-10, el_b=-40), 900, 0.7, t, -1.0, (255, 170, 190))
    F.shot("3 climb", T3, climb, keys(T3, (T3, (400, 1100, 0.85)), (t_mt, (500, 1080, 0.9), "inout"), (t_fl, (760, 1100, 1.1), "inout"), (T4, (800, 1120, 1.2), "lin")), tin=("whip", 1, 0), amb="amb_forest")
    sfx(t_mt, "wind_gust", 0.4); sfx(t_fl, "shimmer", 0.45); sfx(t_dr, "chime_cloud", 0.3)

    # ---- l04  An old monkey lay across the path. / Its tail blocked the way.
    t_old = at("l04", 1); t_pa = at("l04", 6); t_tl = at("l04", 8); t_bl = at("l04", 9); T5 = at("l05")
    def lay(c, t, V):
        peaks(c, t, V, dawn=0.65, mist=1.3)
        with V(1.0) as cc:
            tp = monkey(cc, 300, 1.4, t, eye=0.0 if t < t_bl else 0.4 * ramp(t, t_bl, 0.4))
            if t > t_tl: halo(cc, tp[8][0], tp[8][1], 260, HAN, 0.5 * pulse(t, t_tl, 0.1, 1.2))
    F.shot("4 lay", T4, lay, keys(T4, (T4, (200, 1300, 1.5)), (t_old, (260, 1320, 1.6), "inout"), (t_pa, (500, 1280, 1.0), "inout"), (t_tl, (700, 1380, 1.4), "inout"), (T5, (760, 1390, 1.45), "lin")), tin="dip", amb="amb_forest")
    sfx(t_old, "breath_sigh", 0.4); sfx(t_tl, "swish_soft", 0.35); sfx(t_bl, "drum_low", 0.4)

    # ---- l05  Bhima told it to move. / The monkey said it was too old. / Move the tail yourself.
    t_mv = at("l05", 4); T5b = at("l05", 5); t_too = at("l05", 10); t_your = at("l05", 12); T6 = at("l06")
    def told(c, t, V):
        peaks(c, t, V, dawn=0.7)
        with V(1.0) as cc:
            monkey(cc, MX, MS, t, eye=0.2)
            p = dict(torso=-6, neck=-8, sh_f=lerp(-20, -100, ramp(t, t_mv - 0.3, 0.3)), el_f=-10, hand_f="open", sh_b=-10, el_b=-50, hand_b="fist", hip_f=-10, kn_f=4, hip_b=10, kn_b=4, eye=1.0, brow=0.9, look=(-5, 2), flutter=6)
            bhima(cc, p, 800, BS, t, -1.0, 20)
    F.shot("5 told", T5, told, keys(T5, (T5, (720, 950, 1.3)), *punch(t_mv, 1.4, 720, 940), (T5b, (720, 940, 1.45), "lin")), tin="cut", amb="amb_forest")
    sfx(t_mv, "drum_low", 0.45)
    def said(c, t, V):
        peaks(c, t, V, dawn=0.7)
        with V(1.0) as cc:
            monkey(cc, 420, 2.2, t, eye=0.6, glow_a=0.4 * ramp(t, t_your, 0.4))
    F.shot("5b said", T5b, said, keys(T5b, (T5b, (200, 1250, 1.8)), (t_too, (160, 1280, 2.0), "inout"), (t_your, (300, 1300, 1.5), "inout"), (T6, (420, 1340, 1.2), "inout")), tin=("whip", -1, 0), amb="amb_forest")
    sfx(t_too, "breath_sigh", 0.35); sfx(t_your, "bell_soft", 0.4)

    # ---- l06  Bhima laughed. / He grabbed the tail / with one hand.
    t_la = at("l06", 1); t_gr = at("l06", 3); t_one = at("l06", 7); T7 = at("l07")
    def laughed(c, t, V):
        peaks(c, t, V, dawn=0.75)
        with V(1.0) as cc:
            g = ramp(t, t_gr - 0.2, 0.4); p = b_pose(t, 0.0, 1.0 - ramp(t, t_gr - 0.3, 0.3), g); bx = lerp(860, 760, g)
            hx, hy = hands(p, bx, BS); monkey(cc, MX, MS, t, eye=0.3, to=(lerp(MX + 40 + 620 * MS, hx, g), lerp(FL - 36, hy, g)))
            bhima(cc, p, bx, BS, t, -1.0, None if g > 0.5 else 30)
            if t > t_one: halo(cc, hx, hy, 200, BHR, 0.5 * pulse(t, t_one, 0.05, 0.8))
    F.shot("6 laughed", T6, laughed, keys(T6, (T6, (760, 950, 1.25)), (t_gr, (620, 1150, 1.15), "inout"), *punch(t_one, 1.5, 640, 1180), (T7, (640, 1180, 1.55), "lin")), tin="cut", amb="amb_forest")
    sfx(T6 + 0.1, "breath_sigh", 0.3); sfx(t_gr, "hand_clench", 0.5); sfx(t_one, "drum_low", 0.4)

    # ---- l07  It did not move.
    t_dn = at("l07", 2); t_mo = at("l07", 3); T8 = at("l08")
    S7 = hands(b_pose(0, 0.6, 0.0, 1.0, 0.0), 760, BS)
    def still(c, t, V):
        peaks(c, t, V, dawn=0.75); cover(c, V, (0, 0, 0), 0.25)
        with V(1.0) as cc:
            p = b_pose(t, 0.6, 0.0, 1.0, 1.0); hx, hy = hands(p, 760, BS)
            monkey(cc, MX, MS, t, tremble=1.0, eye=0.3, to=(hx, hy)); bhima(cc, p, 760, BS, t, -1.0)
            halo(cc, hx, hy, 180, HAN, 0.4 + 0.2 * math.sin(t * 6))
    F.shot("7 still", T7, still, keys(T7, (T7, (S7[0] - 60, S7[1] + 40, 2.0)), (t_mo, (S7[0] - 60, S7[1] + 40, 2.15), "inout"), (T8, (S7[0] - 60, S7[1] + 40, 2.2), "lin")), shake=[(t_dn, 14, 0.5)], tin="cut", amb="amb_forest")
    sfx(t_dn, "heartbeat", 0.5); sfx(t_mo, "boom_sub", 0.35)

    # ---- l08  He used both hands. / He pulled until his whole body shook. / Nothing.
    t_bo = at("l08", 2); t_pu = at("l08", 5); t_sh = at("l08", 10); t_no = at("l08", 11); T9 = at("l09")
    def pulled(c, t, V):
        peaks(c, t, V, dawn=0.8); cover(c, V, (80, 10, 0), 0.25 * ramp(t, t_pu, 1.0) * (1 - ramp(t, t_no, 0.3)))
        with V(1.0) as cc:
            pu = ramp(t, t_pu - 0.2, 0.6); sh = ramp(t, t_pu, 0.5) * (1 - ramp(t, t_no, 0.2))
            p = b_pose(t, 0.5 + 0.5 * pu, 0.0, 1.0, sh); hx, hy = hands(p, 760 + 20 * pu, BS)
            monkey(cc, MX, MS, t, tremble=1.0, eye=0.4, to=(hx, hy)); y = bhima(cc, p, 760 + 20 * pu, BS, t, -1.0)
            for k in range(6):
                if t > t_pu: puff(cc, 700 + 60 * k, FL - 20, t, t_pu + 0.3 * k, 0.6)
            halo(cc, 760, FL - 420, 360, BHR, 0.25 + 0.35 * sh)
    F.shot("8 pulled", T8, pulled, keys(T8, (T8, (720, 1100, 1.2)), (t_bo, (720, 1100, 1.3), "inout"), (t_pu, (760, 1050, 1.4), "inout"), (t_sh, (760, 1000, 1.6), "inout"), *punch(t_no, 1.0, 560, 1150), (T9, (560, 1150, 0.95), "lin")),
           shake=[(t_pu, 14, 1.0), (t_sh, 24, 0.5)], tin=("whip", 0, 1), amb="amb_forest")
    sfx(t_bo, "hand_clench", 0.5); sfx(t_pu, "riser", 0.4, dur=t_sh - t_pu + 0.2); sfx(t_sh, "drum_low", 0.5); sfx(t_no, "boom_sub", 0.5)

    # ---- l09  Then the monkey stood up. / And grew, / until it filled the sky.
    t_sto = at("l09", 3); t_gw = at("l09", 6); t_sky = at("l09", 11); T10 = at("l10")
    def grew(c, t, V):
        g = ramp(t, t_gw - 0.2, max(0.5, t_sky - t_gw + 0.3)); peaks(c, t, V, dawn=0.8, gold=g)
        with V(1.0) as cc:
            if g < 0.6: monkey(cc, MX, MS, t, a=1 - g / 0.6, eye=1.0)
            giant(cc, 400, lerp(0.8, 3.0, g), t, ramp(t, t_sto - 0.1, 0.4))
            bhima(cc, dict(torso=6, neck=-14, sh_f=-40, el_f=-60, hand_f="open", sh_b=-20, el_b=-40, hand_b="open", hip_f=-6, kn_f=10, hip_b=10, kn_b=6, eye=1.0, brow=-0.5, look=(-3, -5)), 880, 1.0, t, -1.0)
    F.shot("9 grew", T9, grew, keys(T9, (T9, (500, 1250, 1.2)), (t_sto, (480, 1200, 1.1), "inout"), (t_gw, (520, 1000, 0.8), "inout"), (t_sky, (540, 760, 0.52), "inout"), (T10, (540, 760, 0.5), "lin")),
           shake=[(t_gw, 30, 0.8), (t_sky, 34, 0.6)], flash=(t_sky, (255, 230, 180)), tin="cut", amb="amb_cosmic")
    sfx(t_sto, "whoosh_deep", 0.5); sfx(t_gw, "riser", 0.45, dur=t_sky - t_gw); sfx(t_sky, "boom_sub", 0.6)

    # ---- l10  It was Hanuman. / Son of the wind god. / Bhima's own elder brother.
    t_han = at("l10", 2); t_wi = at("l10", 6); t_br = at("l10", 8); t_eb = at("l10", 11); T11 = at("l11")
    def hanuman(c, t, V):
        peaks(c, t, V, dawn=0.9, gold=0.6)
        with V(0.9) as cc:
            if t > t_wi:
                for k in range(8): streak(cc, t, -200 + ((t - t_wi) * 900 + 260 * k) % 1500, 500 + 120 * k, -8, 260, 0.6 * ramp(t, t_wi, 0.3))
        with V(1.0) as cc:
            giant(cc, 360, 1.9, t, 1.0)
            b = ramp(t, t_br - 0.2, 0.5); p = dict(torso=lerp(6, 24, b), neck=lerp(-10, 10, b), sh_f=lerp(-40, -150, b), el_f=-20, hand_f="open", sh_b=lerp(-20, -150, b), el_b=-20, hand_b="open", hip_f=-6, kn_f=10, hip_b=10, kn_b=6, eye=1.0, brow=-0.2, look=(-4, -4))
            bhima(cc, p, 860, 1.3, t, -1.0)
            if t > t_eb: halo(cc, 620, FL - 500, 600, (255, 220, 160), 0.4 * ramp(t, t_eb, 0.5))
    F.shot("10 hanuman", T10, hanuman, keys(T10, (T10, (440, 950, 0.75)), *punch(t_han, 0.82, 420, 900), (t_wi, (500, 950, 0.75), "inout"), (t_br, (620, 1100, 0.8), "inout"), (T11, (600, 1080, 0.78), "lin")), tin="dip", amb="amb_cosmic")
    sfx(t_han, "drum_low", 0.5); sfx(t_han, "bloom_pad", 0.35); sfx(t_wi, "wind_gust", 0.5); sfx(t_eb, "chime_cloud", 0.4)

    # ---- l11  He promised to ride / on Arjuna's flag / in the great war.
    t_ri = at("l11", 3); t_fg = at("l11", 6); t_war = at("l11", 10); T12 = at("l12")
    def banner(c, t, V):
        battlefield(c, t, V, sag=0.6)
        with V(1.0) as cc:
            chariot(cc, 480, t, 0.8, HAN, spin=0.6)
            flag(cc, 640, FL - 260, 1.3, t, ramp(t, T11, 0.3), ramp(t, t_fg - 0.2, 0.5))
            if t > t_war: halo(cc, 540, 1100, 700, (255, 120, 60), 0.3 * ramp(t, t_war, 0.6))
    F.shot("11 banner", T11, banner, keys(T11, (T11, (780, 1000, 1.2)), (t_fg, (800, 1000, 1.35), "inout"), (t_war, (560, 1150, 0.85), "inout"), (T12, (560, 1150, 0.82), "lin")), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(t_fg, "cloth_rustle", 0.5); sfx(t_fg, "shimmer", 0.3); sfx(t_war, "drum_low", 0.5)

    # ---- l12  Krishna says: all work is done by nature. / Only a mind lost in pride thinks, I am the doer.
    t_na = at("l12", 7); t_pr = at("l12", 13); t_do = at("l12", 18); T13 = at("l13"); KRX, KRS = 600, 2.1
    def verse(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_pr - 0.2, 0.6); halo(cc, KRX - 200, 900, 400, GOLD, 0.4 + 0.2 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3 + 0.2 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, KRIM, 4.4)
    F.shot("12 krishna", T12, verse, keys(T12, (T12, (600, 900, 1.15)), (t_na, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_pr, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (560, 1120, 1.02)), (D - 1.0, (545, 1105, 1.09), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_forest")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

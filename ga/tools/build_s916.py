#!/usr/bin/env python3
"""s916 - "Arjuna fought a hunter and lost everything. The hunter was God." (Kiratarjuniya, Vana Parva) on the kit.
New here: the charging boar, the hunter (Kirata) with matted hair and a bow, the empty quiver, the snatched bow, the clay altar with
flowers, the garland that appears on the hunter's head, Shiva's reveal (crescent, third eye, trident) and the Pashupata light.
Nobody's dialogue is invented; Krishna speaks only the verse. Uses the high peaks set from s914.
run:  .venv/bin/python tools/build_s916.py episodes/s916 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s908 import lying_pose
from build_s913 import KRIM
from build_s914 import peaks
from build_s904 import bow, puff
from build_s903 import contact, KNEEL

AR = (255, 206, 120)                                           # Arjuna
SH = (170, 205, 255)                                           # the hunter / Shiva: cold blue-white
FLW = ((255, 120, 150), (255, 220, 120), (255, 255, 240), (255, 160, 90))

def boar(cc, x, s, t, run=1.0, flip=-1.0, a=1.0, dead=0.0, rim=(255, 170, 120)):
    """a huge wild boar; run animates the legs; dead lays it on its side; flip -1 faces left"""
    y = FL - 20; ink = skia.Paint(Color=col((14, 10, 12), 255 * a), AntiAlias=True)
    cc.save(); cc.translate(x, y); cc.scale(s * flip, s)
    if dead > 0: cc.translate(0, 70 * dead); cc.rotate(-8 * dead)
    bob = 8 * run * math.sin(t * 18)
    body = oval(0, -150 + bob, 170, 95); cc.drawPath(body, ink); cc.drawPath(body, stroke(rim, 200 * a, 3))
    for k in range(10):                                                                  # bristle ridge
        u = k / 9; bx = -140 + 260 * u; by = -150 + bob - 95 * math.sin(math.pi * (0.1 + 0.8 * u))
        cc.drawLine(bx, by, bx - 10, by - 28, stroke((14, 10, 12), 255 * a, 7)); cc.drawLine(bx, by, bx - 10, by - 28, stroke(rim, 130 * a, 2))
    hd = P((140, -200 + bob), (250, -150 + bob), (270, -110 + bob), (220, -80 + bob), (130, -100 + bob)); cc.drawPath(hd, ink); cc.drawPath(hd, stroke(rim, 200 * a, 3))
    cc.drawPath(ribbon([(230, -100 + bob), (260, -130 + bob), (250, -170 + bob)], 7, 2), skia.Paint(Color=col((250, 245, 230), 240 * a), AntiAlias=True))   # tusk
    glow(cc, 205, -160 + bob, 5, (255, 80, 50), a); cc.drawPath(P((160, -200 + bob), (175, -240 + bob), (190, -195 + bob)), ink)
    for k, ph in enumerate((0, math.pi, math.pi * 0.5, math.pi * 1.5)):
        lx = -110 + 80 * k; sw = 30 * run * math.sin(t * 18 + ph) + 70 * dead
        cc.drawLine(lx, -90 + bob, lx + sw, -60 * dead, stroke((14, 10, 12), 255 * a, 22)); cc.drawLine(lx, -90 + bob, lx + sw, -60 * dead, stroke(rim, 110 * a, 2))
    cc.restore()

def jata(cc, pose, x, y, s, flip, t, rim=SH, a=1.0, moon=0.0, eye3=0.0, garland=0.0):
    """matted hair piled high on the hunter's head; moon adds the crescent, eye3 opens the third eye, garland hangs the flowers"""
    hx, hy = ashw(pose, x, y, s, flip, "head"); ink = skia.Paint(Color=col((12, 10, 14), 255 * a), AntiAlias=True)
    bun = oval(hx - 4 * s * flip, hy - 62 * s, 34 * s, 40 * s); cc.drawPath(bun, ink); cc.drawPath(bun, stroke(rim, 190 * a, 2.5))
    for k in range(5):
        q = math.radians(-150 + 30 * k); cc.drawLine(hx, hy - 40 * s, hx + 60 * s * math.cos(q) * flip, hy - 40 * s + 60 * s * math.sin(q) + 50 * s, stroke((12, 10, 14), 255 * a, 6 * s))
    if moon > 0:
        mx, my = hx + 22 * s * flip, hy - 92 * s; cc.drawCircle(mx, my, 16 * s, skia.Paint(Color=col((240, 245, 255), 255 * moon * a), AntiAlias=True))
        cc.drawCircle(mx + 8 * s * flip, my - 4 * s, 14 * s, ink); halo(cc, mx, my, 34 * s, (220, 235, 255), 0.35 * moon * a)
    if eye3 > 0: glow(cc, hx + 10 * s * flip, hy - 26 * s, 5 * s, (200, 230, 255), eye3 * a); halo(cc, hx + 10 * s * flip, hy - 26 * s, 60 * s, SH, 0.6 * eye3 * a)
    if garland > 0:
        for k in range(11):
            q = math.radians(180 + 18 * k); gx, gy = hx - 4 * s * flip + 40 * s * math.cos(q), hy - 44 * s - 14 * s * math.sin(q)
            cc.drawCircle(gx, gy, 7 * s * garland, skia.Paint(Color=col(FLW[k % 4], 255 * garland * a), AntiAlias=True))
        halo(cc, hx, hy - 50 * s, 80 * s, (255, 220, 170), 0.35 * garland * a)
    return hx, hy

def hpose(t, draw=0.0, fight=0.0):
    return dict(torso=-4 + 6 * fight * math.sin(t * 9), neck=-4 + 1.2 * math.sin(t * 0.9), sh_f=lerp(-100, -150, fight * (0.5 + 0.5 * math.sin(t * 9))), el_f=-10, hand_f="fist",
                sh_b=lerp(-30, -95, draw), el_b=lerp(-40, -130, draw), hand_b="fist", hip_f=-16, kn_f=10, hip_b=16, kn_b=8, eye=1.0, brow=0.6, look=(5, -1), flutter=8)
def hunter(cc, x, s, t, flip=-1.0, pose=None, bow_a=1.0, **k):
    p = pose or hpose(t); y = FL - 312 * s + 40; hero(cc, p, x, y, s, t, flip, SH)
    hx, hy = jata(cc, p, x, y, s, flip, t, **k)
    if bow_a > 0: fx, fy = ashw(p, x, y, s, flip, "hand_f"); bow(cc, fx, fy, 300 * s, -8 * flip, SH, bow_a)
    return p, y
def arjuna(cc, x, s, t, flip=1.0, pose=None, bow_a=1.0, quiver=1.0):
    p = pose or hpose(t); y = FL - 312 * s + 40; hero(cc, p, x, y, s, t, flip, AR)
    if quiver > -1:
        bx, by = ashw(p, x, y, s, flip, "chest"); qx = bx - 40 * s * flip
        cc.drawLine(qx, by - 60 * s, qx - 10 * s * flip, by + 60 * s, stroke((16, 12, 14), 255, 18 * s)); cc.drawLine(qx, by - 60 * s, qx - 10 * s * flip, by + 60 * s, stroke(AR, 120, 2))
        for k in range(int(5 * max(0, quiver))): cc.drawLine(qx - 6 * s + 4 * k * s, by - 60 * s, qx - 10 * s + 5 * k * s, by - 100 * s, stroke(AR, 200, 2))
    if bow_a > 0: fx, fy = ashw(p, x, y, s, flip, "hand_f"); bow(cc, fx, fy, 300 * s, 8 * flip, AR, bow_a)
    return p, y

def altar(cc, x, s, t, a=1.0, flowers=0.0):
    """a small clay altar: a rounded mound on a base, with flowers heaped on it"""
    y = FL - 20; ink = skia.Paint(Color=col((40, 26, 20), 255 * a), AntiAlias=True)
    cc.drawPath(P((x - 90 * s, y), (x - 70 * s, y - 40 * s), (x + 70 * s, y - 40 * s), (x + 90 * s, y)), ink)
    cc.drawPath(oval(x, y - 90 * s, 40 * s, 60 * s), ink); cc.drawPath(oval(x, y - 90 * s, 40 * s, 60 * s), stroke((255, 190, 130), 160 * a, 2.5))
    for k in range(int(12 * flowers)):
        fx = x + (h01(k, 81) - 0.5) * 120 * s; fy = y - 40 * s - 60 * s * h01(k, 82); cc.drawCircle(fx, fy, 8 * s, skia.Paint(Color=col(FLW[k % 4], 240 * a), AntiAlias=True))
    if flowers > 0: halo(cc, x, y - 80 * s, 160 * s, (255, 210, 160), 0.4 * flowers * a)

def trident(cc, x, y, s, a=1.0, rim=SH):
    cc.drawLine(x, y, x, y - 560 * s, stroke((12, 10, 14), 255 * a, 10 * s)); cc.drawLine(x, y, x, y - 560 * s, stroke(rim, 160 * a, 2))
    for dx in (-50, 0, 50):
        pth = skia.Path(); pth.moveTo(x + dx * s * 0.2, y - 520 * s); pth.quadTo(x + dx * s, y - 540 * s, x + dx * s * 0.8, y - 640 * s - (30 * s if dx == 0 else 0))
        cc.drawPath(pth, stroke((12, 10, 14), 255 * a, 9 * s)); cc.drawPath(pth, stroke(rim, 200 * a, 2.5))
    halo(cc, x, y - 600 * s, 120 * s, rim, 0.5 * a)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    AX, HX, S = 300, 780, 1.4
    KNEELP = lambda t, look=(4, -3): dict(KNEEL, neck=10 + 1.0 * math.sin(t), sh_f=-20, el_f=-30, hand_f="open", sh_b=-10, el_b=-30, hand_b="open", eye=0.9, brow=0.8, look=look)

    # ---- l01  Arjuna fought a hunter / and lost everything. / The hunter was God.
    t_hu = at("l01", 3); t_lo = at("l01", 5); t_god = at("l01", 10); T2 = at("l02")
    def hook(c, t, V):
        g = ramp(t, t_god - 0.2, 0.5) if t >= 0 else 0.0; peaks(c, t, V, dawn=0.3, gold=0.0)
        with V(0.2) as cc:
            if g > 0: halo(cc, 640, 700, 800, SH, 0.5 * g)
        with V(1.0) as cc:
            hunter(cc, HX, 1.7, t, -1.0, hpose(t), 1.0, eye3=g, moon=g)
            hero(cc, KNEELP(t, (5, -5)), 330, FL - 312 * 1.3 + 150, 1.3, t, 1.0, AR)
            bow(cc, 140, FL - 30, 300, 80, AR, 0.9); cc.drawLine(200, FL - 40, 250, FL - 60, stroke(AR, 140, 2))
        with V(1.3) as cc: ash_drift(cc, t, 14, (220, 230, 255), 0.3, 6, 0.4, 0, 1920, 0.8)
    k0 = (540, 1080, 1.05)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_lo, (420, 1150, 1.18), "inout"), *[(k[0], k[1], k[2]) for k in punch(t_god, 1.25, 720, 800)], (T2, (720, 800, 1.3), "lin")],
           shake=[(t_god, 30, 0.5)], flash=(t_god, (210, 225, 255)), track=sway, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_hu, "drum_low", 0.4); sfx(t_lo, "breath_sigh", 0.4); sfx(t_god, "boom_sub", 0.5)

    # ---- l02  Before the war, / Arjuna went alone to the mountains / to pray for divine weapons.
    t_ar = at("l02", 3); t_mt = at("l02", 8); t_pr = at("l02", 10); T3 = at("l03")
    def pray(c, t, V):
        peaks(c, t, V, dawn=0.55)
        with V(1.0) as cc:
            u = ramp(t, t_pr - 0.3, 0.8); p = dict(torso=-4, neck=lerp(0, -14, u), sh_f=lerp(-20, -165, u), el_f=-10, hand_f="open", sh_b=lerp(-10, -160, u), el_b=-10, hand_b="open", hip_f=-6, kn_f=4, hip_b=6, kn_b=4, eye=lerp(1, 0.2, u), brow=-0.2, look=(3, -4))
            y = FL - 312 * 0.9 + 40; hero(cc, p, 540, y, 0.9, t, 1.0, AR)
            halo(cc, 540, FL - 500, 300, (255, 230, 180), 0.3 + 0.3 * u)
    F.shot("2 pray", T2, pray, keys(T2, (T2, (540, 800, 0.75)), (t_mt, (540, 1000, 0.85), "inout"), (t_pr, (540, 1150, 1.2), "inout"), (T3, (540, 1150, 1.25), "lin")), tin="dip", amb="amb_cosmic")
    sfx(t_mt, "wind_gust", 0.45); sfx(t_pr, "chime_cloud", 0.4)

    # ---- l03  A wild boar charged at him.
    t_wb = at("l03", 1); t_ch = at("l03", 3); T4 = at("l04")
    def charge(c, t, V):
        peaks(c, t, V, dawn=0.5); cover(c, V, (60, 10, 0), 0.2 * ramp(t, t_ch, 0.3))
        with V(1.0) as cc:
            u = ramp(t, T3, T4 - T3 + 0.4, "in"); boar(cc, lerp(1300, 700, u), 1.5, t, 1.0)
            for k in range(5):
                if t > t_ch: puff(cc, lerp(1300, 700, u) + 200 + 60 * k, FL - 30, t, t_ch + 0.15 * k, 0.8)
            arjuna(cc, 200, 1.2, t, 1.0, hpose(t, ramp(t, t_ch, 0.4)))
    F.shot("3 charge", T3, charge, keys(T3, (T3, (900, 1250, 1.4)), *punch(t_ch, 1.1, 760, 1200), (T4, (560, 1200, 0.95), "inout")), shake=[(t_ch, 26, 0.8)], tin=("whip", 1, 0), amb="amb_forest")
    sfx(t_wb, "boom_sub", 0.4); for_k = [sfx(t_ch + 0.18 * k, "footstep_dirt", 0.45) for k in range(5)]

    # ---- l04  He shot it. / At the same moment, / a hunter's arrow hit it too.
    t_sh = at("l04", 1); t_sa = at("l04", 5); t_ha = at("l04", 8); t_hit = at("l04", 10); T5 = at("l05")
    BX = 560
    def shot(c, t, V):
        peaks(c, t, V, dawn=0.5)
        with V(1.0) as cc:
            dd = ramp(t, t_hit, 0.5); boar(cc, BX, 1.0, t, 1.0 - dd, -1.0, 1.0, dd)
            arjuna(cc, 120, 1.1, t, 1.0, hpose(t, 1.0 - ramp(t, t_sh, 0.1)))
            hunter(cc, 980, 1.1, t, -1.0, hpose(t, 1.0 - ramp(t, t_hit - 0.2, 0.1)))
            arrow_shot(cc, 200, FL - 330, BX - 40, FL - 190, t, t_sh - 0.05, 0.3, shatter=False)
            arrow_shot(cc, 900, FL - 330, BX + 40, FL - 170, t, t_hit - 0.3, 0.3, (200, 225, 255), shatter=False)
            if t > t_hit: halo(cc, BX, FL - 180, 300, (255, 240, 220), 0.6 * pulse(t, t_hit, 0.05, 0.6))
    F.shot("4 shot", T4, shot, keys(T4, (T4, (300, 1150, 1.2)), (t_sa, (560, 1150, 0.95), "inout"), (t_ha, (800, 1150, 1.15), "inout"), *punch(t_hit, 1.3, BX, 1300), (T5, (BX, 1300, 1.35), "lin")),
           shake=[(t_hit, 28, 0.5)], flash=(t_hit, (255, 240, 220)), tin="cut", amb="amb_forest")
    sfx(t_sh - 0.05, "bow_release", 0.45); sfx(t_sh, "arrow_thunk", 0.5); sfx(t_hit - 0.3, "arrow_fly", 0.45); sfx(t_hit, "arrow_thunk", 0.55)

    # ---- l05  Both claimed the kill. / So they fought.
    t_cl = at("l05", 1); t_fo = at("l05", 6); T6 = at("l06")
    def claim(c, t, V):
        peaks(c, t, V, dawn=0.45); cover(c, V, (70, 0, 0), 0.25 * ramp(t, t_fo, 0.3))
        with V(1.0) as cc:
            boar(cc, 540, 0.7, t, 0.0, -1.0, 1.0, 1.0)
            pt = lambda d: dict(torso=-6, neck=-6, sh_f=lerp(-40, -100, d), el_f=-10, hand_f="open", sh_b=-20, el_b=-40, hand_b="fist", hip_f=-14, kn_f=8, hip_b=14, kn_b=6, eye=1.0, brow=0.9, look=(5, 2))
            arjuna(cc, 230, 1.4, t, 1.0, pt(ramp(t, t_cl, 0.4))); hunter(cc, 860, 1.4, t, -1.0, pt(ramp(t, t_cl + 0.3, 0.4)))
            if t > t_fo:
                for k in range(6): arrow_shot(cc, 300 if k % 2 == 0 else 800, FL - 400, 800 if k % 2 == 0 else 300, FL - 380, t, t_fo + 0.15 * k, 0.25, AR if k % 2 == 0 else SH, shatter=False)
    F.shot("5 claim", T5, claim, keys(T5, (T5, (540, 1050, 1.1)), (t_cl, (540, 1000, 1.2), "inout"), *punch(t_fo, 1.0, 540, 1050), (T6, (540, 1050, 0.95), "lin")), shake=[(t_fo, 24, 0.4)], tin="cut", amb="amb_battlefield")
    sfx(t_cl, "drum_low", 0.4); [sfx(t_fo + 0.15 * k, "arrow_fly", 0.35) for k in range(4)]

    # ---- l06  Arjuna's arrows ran out. / His great bow was snatched away.
    t_ro = at("l06", 2); t_bw = at("l06", 6); t_sn = at("l06", 8); T7 = at("l07")
    def empty(c, t, V):
        peaks(c, t, V, dawn=0.4)
        with V(1.0) as cc:
            reach = ramp(t, t_ro - 0.3, 0.4); p = dict(hpose(t), sh_b=lerp(-30, -160, reach), el_b=lerp(-40, -150, reach))
            sn = ramp(t, t_sn - 0.1, 0.4); _, y = arjuna(cc, 420, 1.6, t, 1.0, p, 1.0 - sn, 1.0 - ramp(t, T6, t_ro - T6))
            if sn > 0:
                fx, fy = ashw(p, 420, y, 1.6, 1, "hand_f"); bx, by = lerp(fx, 1300, sn), lerp(fy, fy - 300, sn) - 200 * math.sin(math.pi * sn)
                bow(cc, bx, by, 480, 8 + 540 * sn, AR, 1.0)
    F.shot("6 empty", T6, empty, keys(T6, (T6, (380, 800, 1.6)), (t_ro, (360, 820, 1.7), "inout"), (t_bw, (560, 900, 1.2), "inout"), *punch(t_sn, 1.1, 700, 900), (T7, (760, 900, 1.08), "lin")), tin="cut", amb="amb_forest")
    sfx(t_ro, "tick", 0.45); sfx(t_ro + 0.25, "tick", 0.35); sfx(t_sn, "swish_long", 0.5); sfx(t_sn, "drum_low", 0.4)

    # ---- l07  He fought with his fists. / The hunter crushed him to the ground.
    t_fi = at("l07", 4); t_cr = at("l07", 7); t_gd = at("l07", 11); T8 = at("l08")
    def crush(c, t, V):
        peaks(c, t, V, dawn=0.35); cover(c, V, (0, 0, 20), 0.2)
        with V(1.0) as cc:
            dn = ramp(t, t_cr, max(0.4, t_gd - t_cr))
            fp = dict(torso=lerp(-10, 0, dn) + 8 * math.sin(t * 10) * (1 - dn), neck=-6, sh_f=-90 + 40 * math.sin(t * 10), el_f=-60, hand_f="fist", sh_b=-90 - 40 * math.sin(t * 10), el_b=-60, hand_b="fist", hip_f=-20, kn_f=20, hip_b=20, kn_b=10, eye=1.0, brow=0.9, look=(5, 0), flutter=8)
            if dn < 0.5: arjuna(cc, 430, 1.5, t, 1.0, fp, 0.0, -2)
            else: hero(cc, lying_pose(t, 0.8, 0.5), 400, FL - 30, 1.2, t, 1.0, AR)
            hp = dict(hpose(t), sh_f=lerp(-90, -150, dn), sh_b=lerp(-90, -150, dn), el_f=-40, el_b=-40)
            hunter(cc, 680 - 60 * dn, 1.5, t, -1.0, hp, 0.0)
            for k in range(5):
                if t > t_gd: puff(cc, 300 + 80 * k, FL - 30, t, t_gd + 0.05 * k, 1.0)
    F.shot("7 crush", T7, crush, keys(T7, (T7, (540, 950, 1.15)), (t_fi, (540, 950, 1.3), "inout"), (t_cr, (560, 900, 1.1), "inout"), *punch(t_gd, 1.4, 430, 1300), (T8, (430, 1300, 1.45), "lin")),
           shake=[(t_fi, 16, 0.4), (t_fi + 0.6, 16, 0.4), (t_gd, 36, 0.6)], tin="cut", amb="amb_battlefield")
    sfx(t_fi, "hand_clench", 0.5); sfx(t_fi + 0.6, "drum_low", 0.4); sfx(t_gd, "boom_sub", 0.6); sfx(t_gd, "sit_thump", 0.5)

    # ---- l08  Beaten, / Arjuna made a small altar of clay, / and offered it flowers.
    t_be = at("l08", 0); t_al = at("l08", 5); t_cy = at("l08", 7); t_of = at("l08", 9); t_fl = at("l08", 11); T9 = at("l09")
    def altar_sh(c, t, V):
        peaks(c, t, V, dawn=0.2, mist=1.4)
        with V(1.0) as cc:
            a = ramp(t, t_al - 0.3, 0.6); altar(cc, 640, 1.7, t, a, ramp(t, t_of, max(0.4, t_fl - t_of + 0.3)))
            p = dict(KNEELP(t, (5, 3)), sh_f=lerp(-20, -80, ramp(t, t_of - 0.2, 0.4)), el_f=-20)
            hero(cc, p, 360, FL - 312 * 1.3 + 150, 1.3, t, 1.0, AR)
    F.shot("8 altar", T8, altar_sh, keys(T8, (T8, (400, 1000, 1.1)), (t_al, (520, 1150, 1.2), "inout"), (t_fl, (600, 1300, 1.6), "inout"), (T9, (620, 1320, 1.65), "lin")), tin="dip", amb="amb_forest")
    sfx(t_be, "breath_sigh", 0.4); sfx(t_cy, "footstep_dirt", 0.3); sfx(t_fl, "shimmer", 0.4)

    # ---- l09  The flowers / appeared on the hunter's head.
    t_fw = at("l09", 1); t_ap = at("l09", 2); t_hh = at("l09", 6); T10 = at("l10")
    HH = ashw(hpose(0), 600, FL - 312 * 1.8 + 40, 1.8, -1, "head")
    def garland(c, t, V):
        peaks(c, t, V, dawn=0.3)
        with V(1.0) as cc:
            g = ramp(t, t_ap, 0.6); hunter(cc, 600, 1.8, t, -1.0, hpose(t), 1.0, garland=g)
    F.shot("9 garland", T9, garland, keys(T9, (T9, (600, 1100, 1.1)), (t_ap, (HH[0], HH[1] + 120, 1.6), "inout"), *punch(t_hh, 2.0, HH[0], HH[1] + 40), (T10, (HH[0], HH[1] + 40, 2.05), "lin")), tin=("whip", 0, -1), amb="amb_forest")
    sfx(t_ap, "shimmer", 0.5); sfx(t_ap, "bloom_pad", 0.35); sfx(t_hh, "bell_soft", 0.45)

    # ---- l10  The hunter was Shiva. / He had come to test him.
    t_sv = at("l10", 3); t_te = at("l10", 8); T11 = at("l11")
    def shiva(c, t, V):
        r = ramp(t, t_sv - 0.2, 0.6); peaks(c, t, V, dawn=0.2); cover(c, V, (10, 20, 60), 0.3 * r)
        with V(0.2) as cc: halo(cc, 600, 800, 900, SH, 0.5 * r)
        with V(1.0) as cc:
            p = dict(hpose(t), sh_f=-40, el_f=-40, hand_f="open", sh_b=-20, el_b=-30, brow=-0.3, smile=0.3 * r)
            _, y = hunter(cc, 600, 2.0, t, -1.0, p, 1.0 - r, garland=1.0, moon=r, eye3=r)
            hx, hy = ashw(p, 600, y, 2.0, -1, "hand_b"); trident(cc, hx, hy + 200, 1.2, r)
            if t > t_te: hero(cc, KNEELP(t, (5, -6)), 160, FL - 312 * 1.0 + 115, 1.0, t, 1.0, AR, ink=col((14, 10, 14), 255 * ramp(t, t_te, 0.4)))
    F.shot("10 shiva", T10, shiva, keys(T10, (T10, (600, 700, 1.3)), *punch(t_sv, 1.0, 560, 900), (t_te, (480, 1050, 0.95), "inout"), (T11, (480, 1050, 0.93), "lin")),
           shake=[(t_sv, 32, 0.6)], flash=(t_sv, (200, 220, 255)), tin="cut", amb="amb_cosmic")
    sfx(t_sv, "boom_sub", 0.6); sfx(t_sv, "bloom_pad", 0.45); sfx(t_te, "bell_soft", 0.35)

    # ---- l11  Pleased, Shiva gave Arjuna / his most terrible weapon.
    t_gv = at("l11", 2); t_tr = at("l11", 6); t_wp = at("l11", 7); T12 = at("l12")
    def weapon(c, t, V):
        peaks(c, t, V, dawn=0.2, gold=0.3); cover(c, V, (10, 20, 60), 0.3)
        with V(1.0) as cc:
            p = dict(hpose(t), sh_f=lerp(-40, -100, ramp(t, t_gv - 0.2, 0.5)), el_f=-10, hand_f="open", sh_b=-20, el_b=-30, brow=-0.3, smile=0.3)
            hunter(cc, 900, 1.5, t, -1.0, p, 0.0, garland=1.0, moon=1.0, eye3=1.0)
            u = ramp(t, t_gv, max(0.6, t_wp - t_gv)); ap = dict(KNEELP(t, (5, -4)), sh_f=lerp(-20, -110, u), el_f=-10, sh_b=lerp(-10, -100, u), el_b=-10)
            y = FL - 312 * 1.4 + 160; hero(cc, ap, 300, y, 1.4, t, 1.0, AR)
            sx, sy = lerp(760, 440, u), FL - 620 + 60 * u; spear_light(cc, sx, sy, 380, -20, t, 0.4 + 0.6 * u, (190, 220, 255))
            if t > t_tr: halo(cc, sx, sy, 400, SH, 0.6 * ramp(t, t_tr, 0.4))
    F.shot("11 weapon", T11, weapon, keys(T11, (T11, (560, 1000, 1.0)), (t_gv, (520, 950, 1.1), "inout"), *punch(t_wp, 1.35, 440, 880), (T12, (440, 880, 1.4), "lin")),
           shake=[(t_wp, 30, 0.5)], flash=(t_wp, (210, 230, 255)), tin="dip", amb="amb_cosmic")
    sfx(t_gv, "riser", 0.4, dur=max(0.3, t_wp - t_gv)); sfx(t_wp, "boom_sub", 0.55); sfx(t_wp, "glint", 0.45)

    # ---- l12  Krishna says: however people come to me, I welcome them. / Every path is mine.
    t_we = at("l12", 8); t_ev = at("l12", 10); T13 = at("l13"); KRX, KRS = 600, 2.1
    def verse(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_ev - 0.2, 0.6); halo(cc, KRX - 200, 900, 400, GOLD, 0.4 + 0.2 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, t_we - 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3 + 0.2 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, KRIM, 4.4)
    F.shot("12 krishna", T12, verse, keys(T12, (T12, (600, 900, 1.15)), (t_we, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_ev, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (560, 1060, 0.95)), (D - 1.0, (545, 1075, 1.02), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_forest")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

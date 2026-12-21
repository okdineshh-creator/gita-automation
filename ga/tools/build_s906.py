#!/usr/bin/env python3
"""s906 - "He cut the armor off his own skin. And gave it to his enemy." (Karna and Indra) on the s903/s905 kit.
New here (shared with s907-s909, which import this file): golden armor plates on a figure, the sun disc, a priest with a staff,
arrows that shatter on a target, blood/gold drops, the one-use spear of light. Every cut is a word lookup (re-times on a new timeline).
run:  .venv/bin/python tools/build_s906.py episodes/s906 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s905 import *          # noqa: F401,F403  (s903 kit + vyuha, spiral, boy)
from build_s903 import contact

SUNG = (255, 196, 90)
def hero(cc, pose, x, y, s, t, flip=1.0, rim=GOLD, light=(4, -3), ink=None, rw=4.4, st="warrior"):
    p = dict(pose); p.setdefault("jewel", 0.0); p.setdefault("prop", None); p.setdefault("hand_b", "open"); ash(cc, p, x, y, s, t, st, flip, rim, light, ink=ink, rw=rw)
def armor(cc, pose, x, y, s, flip, t, a=1.0, crack=0.0, rgb=SUNG):
    """golden scale armor over the torso + two earring glints; crack 0..1 peels it (gaps open, plates darken)"""
    if a <= 0.01: return
    cx, cy = ashw(pose, x, y, s, flip, "chest"); hx, hy = ashw(pose, x, y, s, flip, "head")
    halo(cc, cx, cy + 20 * s, 150 * s, rgb, 0.35 * a * (1 - 0.6 * crack))
    for r in range(5):
        for k in range(3):
            px = cx + (-26 + 22 * k + (11 if r % 2 else 0)) * s * flip; py = cy + (-20 + 20 * r) * s
            if crack > 0 and h01(r * 7 + k, 4) < crack: continue
            cc.drawArc(skia.Rect.MakeLTRB(px - 12 * s, py - 10 * s, px + 12 * s, py + 12 * s), 20, 140, False,
                       stroke(mix(rgb, (255, 250, 220), 0.3 + 0.2 * math.sin(t * 3 + r + k)), 230 * a, 3.2 * s))
    ex, ey = hx - 16 * s * flip, hy + 46 * s; glow(cc, ex, ey, 3.2 * s, (255, 236, 180), a * (1 - crack)); halo(cc, ex, ey, 18 * s, rgb, 0.45 * a * (1 - crack))
def sun_disc(cc, x, y, R, t, a=1.0, rgb=SUNG, red=0.0):
    c = mix(rgb, (255, 60, 40), red); halo(cc, x, y, R * 3.2, c, 0.45 * a); halo(cc, x, y, R * 1.6, c, 0.7 * a)
    cc.drawCircle(x, y, R, skia.Paint(Color=col(mix(c, (255, 250, 230), 0.55), 255 * a), AntiAlias=True))
    for k in range(12):
        ang = k * math.pi / 6 + 0.15 * t; L = R * (1.25 + 0.12 * math.sin(t * 2 + k))
        cc.drawLine(x + R * 1.08 * math.cos(ang), y + R * 1.08 * math.sin(ang), x + L * math.cos(ang), y + L * math.sin(ang), stroke(c, 200 * a, 6))
def priest(cc, x, y, s, t, flip=-1.0, rim=(220, 210, 255), bend=1.0, reach=0.0):
    """old priest with a staff, hip at (x, y); reach 0..1 holds the front hand out"""
    p = dict(torso=18 * bend, neck=20 * bend + 2 * math.sin(t), hip_f=-8, hip_b=8, kn_f=10, kn_b=10, eye=0.6, brow=-0.2, look=(3, 2), beard=True, shawl=True,
             sh_b=-30, el_b=-50, hand_b="fist", hand_f="open")
    ik(p, "f", lerp(40, 150, reach), lerp(-90, -170, reach))
    person(cc, p, x, y, s, t, flip, rim, (4, -3), turban)
    sx, sy = ashw(p, x, y, s, flip, "hand_b"); cc.drawLine(sx, sy - 120 * s, sx + 10 * s * flip, y + 312 * s, stroke((30, 22, 26), 255, 9 * s)); cc.drawLine(sx, sy - 120 * s, sx + 10 * s * flip, y + 312 * s, stroke(rim, 150, 2))
    return p
def arrow_shot(cc, x0, y0, x1, y1, t, t0, dur=0.35, rgb=(255, 230, 190), shatter=True):
    """an arrow flies x0,y0 -> x1,y1 from t0; on arrival it breaks into sparks"""
    u = (t - t0) / dur
    if u < 0: return
    if u <= 1:
        x, y = lerp(x0, x1, u), lerp(y0, y1, u); ang = math.atan2(y1 - y0, x1 - x0)
        cc.drawLine(x - 90 * math.cos(ang), y - 90 * math.sin(ang), x, y, stroke(rgb, 240, 5)); streak(cc, t, x, y, math.degrees(ang) + 180, 260, 0.6)
    elif shatter and u < 1 + 0.6 / dur:
        v = (u - 1) * dur; halo(cc, x1, y1, 160, (255, 220, 150), 0.8 * (1 - v / 0.6))
        for k in range(8):
            a = h01(k, int(t0 * 10)) * 6.28; r = 30 + 500 * v
            cc.drawLine(x1 + r * math.cos(a), y1 + r * math.sin(a), x1 + (r + 30) * math.cos(a), y1 + (r + 30) * math.sin(a), stroke((255, 240, 200), 255 * (1 - v / 0.6), 4))
def drops(cc, x, y, t, t0, n=10, rgb=(200, 20, 20), seed=3, spread=60):
    if t < t0: return
    u = t - t0
    for k in range(n):
        dx = (h01(k, seed) - 0.5) * spread; vy = 200 + 300 * h01(k, seed + 1); d0 = 0.15 * h01(k, seed + 2)
        if u < d0: continue
        yy = y + vy * (u - d0) + 900 * (u - d0) ** 2
        cc.drawCircle(x + dx, yy, 6 + 4 * h01(k, seed + 3), skia.Paint(Color=col(rgb, 230), AntiAlias=True))
def spear_light(cc, x, y, L, ang, t, a=1.0, rgb=(200, 230, 255)):
    """a spear of light (Indra's one-use weapon)"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); x2, y2 = x + L * ca, y + L * sa
    cc.drawLine(x, y, x2, y2, skia.Paint(Color=col(rgb, 120 * a), AntiAlias=True, StrokeWidth=30, Style=skia.Paint.kStroke_Style, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    cc.drawLine(x, y, x2, y2, stroke((255, 255, 255), 240 * a, 6))
    fill(cc, P((x2 + 70 * ca, y2 + 70 * sa), (x2 - 26 * sa, y2 + 26 * ca), (x2 + 26 * sa, y2 - 26 * ca)), col((240, 250, 255), 255 * a)); halo(cc, x2, y2, 200, rgb, 0.6 * a)
    for k in range(3):                                         # crackle
        f = (k + 1) / 4; px, py = x + L * f * ca, y + L * f * sa; j = 30 * math.sin(t * 40 + k * 3)
        cc.drawLine(px, py, px - 50 * sa + j, py + 50 * ca, stroke((220, 240, 255), 160 * a, 2.5))
def cover(c, V, rgb, a):
    if a <= 0.01: return
    with V(0.0) as cc: fill(cc, P((-400, -400), (W + 400, -400), (W + 400, H + 400), (-400, H + 400)), col(rgb, 255 * a))

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]

    # ---- l01  He cut the armor off his own skin. / And gave it to his enemy.
    t_cut = at("l01", 2); t_skin = at("l01", 6); T1b = at("l01", 7); t_enemy = at("l01", 12); T2 = at("l02")
    HX, HY, HS = 470, 1760, 3.1
    def hook_pose(tau):
        k = math.sin(tau * 0.9); u = ramp(tau, t_cut - 0.1, max(0.3, t_skin - t_cut), "inout") if tau >= 0 else 0.0
        p = dict(torso=10, neck=-4 + 1.5 * k + 6 * u, eye=1.0, look=(3, 3 * u), catch=1.0, catchc=(255, 210, 120), catch_r=2.6, brow=0.4 + 0.5 * u, teeth=0.4 * u,
                 sh_b=10, el_b=-30, hand_b="fist", flutter=10, trail=10 + 4 * math.sin(tau * 2.1), strands=1.0)
        ik(p, "f", lerp(90, 30, u), lerp(-120, -170, u)); p["hand_f"] = "fist"; return p
    def hook(c, t, V):
        riverbank(c, t, V, wind=1.0, low=True)
        with V(0.25) as cc: sun_disc(cc, 820, 1000, 110, t, 0.9)
        with V(1.0) as cc:
            p = hook_pose(t); hero(cc, p, HX, HY, HS, t, 1.0, (255, 214, 150), (5, -3), ink=col((40, 22, 20)), rw=6.0)
            armor(cc, p, HX, HY, HS, 1.0, t, 1.0, 0.35 * ramp(t, t_skin, 0.3) if t >= 0 else 0.0)
            hx, hy = ashw(p, HX, HY, HS, 1, "hand_f"); u = ramp(t, t_cut - 0.1, max(0.3, t_skin - t_cut)) if t >= 0 else 0.0
            cc.drawLine(hx, hy, hx + 40 * HS, hy - 130 * HS, stroke((240, 240, 255), 240, 7)); glow(cc, hx + 40 * HS, hy - 130 * HS, 6, (255, 255, 255), 0.8)
            if t >= 0: drops(cc, hx - 30, hy + 40, t, t_skin, 8, (210, 30, 24), 5, 80)
        with V(1.3) as cc: ash_drift(cc, t, 14, (255, 200, 130), 1.0, 7, 0.8, 0, 1920, 1.4)
    CH = ashw(hook_pose(0), HX, HY, HS, 1, "head"); k0 = camfor(CH[0], CH[1] + 120, 560, 760, 1.0)
    hand = lambda tau: (8 * math.sin(tau * 1.7 + 0.4) + 4 * math.sin(tau * 3.1), 6 * math.sin(tau * 2.1 + 1.1))
    F.shot("1 hook", 0, hook, [(0, k0), (t_skin, camfor(CH[0], CH[1] + 160, 560, 760, 1.25), "inout"), (T1b, camfor(CH[0], CH[1] + 200, 560, 760, 1.4), "in")],
           shake=[(t_skin, 22, 0.4)], track=hand, amb="amb_battlefield")
    sfx(0.05, "heartbeat", 0.5); sfx(t_cut, "swish_soft", 0.4); sfx(t_skin, "drum_low", 0.45); sfx(T1b - 0.35, "riser", 0.3, dur=0.35)
    def give(c, t, V):
        sky_set(c, t, V, glow_xy=(300, 700))
        with V(1.0) as cc:
            red = ramp(t, t_enemy, 0.3)
            priest(cc, 860, FL - 312 * 1.5 + 200, 1.5, t, -1.0, mix((210, 200, 255), (255, 90, 70), red), 1.0, ramp(t, T1b, 0.6))
            ax = lerp(280, 600, ramp(t, T1b, max(0.5, t_enemy - T1b), "inout"))
            halo(cc, ax, 900, 260, SUNG, 0.6);
            for r in range(5):
                for k in range(4): cc.drawArc(skia.Rect.MakeLTRB(ax - 70 + 36 * k + (18 if r % 2 else 0) - 16, 800 + 34 * r - 14, ax - 70 + 36 * k + (18 if r % 2 else 0) + 16, 800 + 34 * r + 16), 20, 140, False, stroke(SUNG, 240, 4))
            big_hand(cc, ax - 150, 1000, 1.1, -100, t, "cup", (255, 210, 150), 0.0, (4, -3))
            if red > 0: halo(cc, 860, 900, 500, (255, 50, 40), 0.35 * red)
    F.shot("1b give", T1b, give, keys(T1b, (T1b, (520, 960, 1.15)), (t_enemy, (640, 940, 1.0), "inout"), (T2, (660, 930, 1.05), "lin")), tin=("whip", 1, 0), shake=[(t_enemy, 26, 0.4)], amb="amb_palace")
    sfx(t_enemy, "boom_sub", 0.45)

    # ---- l02  Karna was born wearing it. / Golden armor. / Golden earrings.
    t_born = at("l02", 2); t_arm = at("l02", 5); t_ear = at("l02", 7); T3 = at("l03")
    KX, KS = 540, 2.0
    def karna_pose(t): return dict(torso=-2, neck=-6 + 1.2 * math.sin(t), sh_f=-14, el_f=-24, hand_f="fist", sh_b=12, el_b=-20, hand_b="fist", hip_f=-8, hip_b=8, brow=0.5, eye=1.0, look=(3, -1), flutter=8, trail=10)
    def born(c, t, V):
        riverbank(c, t, V, wind=0.8)
        with V(0.25) as cc: sun_disc(cc, 540, 900, 140 + 30 * ramp(t, t_born, 0.6), t)
        with V(1.0) as cc:
            p = karna_pose(t); y = FL - 312 * KS + 40; hero(cc, p, KX, y, KS, t, 1.0, (255, 220, 160))
            armor(cc, p, KX, y, KS, 1.0, t, ramp(t, t_arm - 0.1, 0.4))
            if t > t_ear: hx, hy = ashw(p, KX, y, KS, 1, "head"); sparkle(cc, hx, hy + 70, 60 * pulse(t, t_ear, 0.05, 0.6), (255, 240, 200), 1.0)
    HD = ashw(karna_pose(0), KX, FL - 312 * KS + 40, KS, 1, "head")
    F.shot("2 born", T2, born, keys(T2, (T2, (540, 1100, 0.9)), (t_arm, (540, 1000, 1.15), "inout"), (t_ear, camfor(HD[0], HD[1] + 60, 540, 860, 1.7), "inout"), (T3, camfor(HD[0], HD[1] + 60, 540, 860, 1.8), "lin")),
           tin="dip", amb="amb_palace")
    sfx(t_born, "bloom_pad", 0.35); sfx(t_arm, "shimmer", 0.4); sfx(t_ear, "glint", 0.45)

    # ---- l03  No weapon could pierce him. / Not even Arjuna's arrows.
    t_no = at("l03", 0); t_pierce = at("l03", 3); T3b = at("l03", 5); T4 = at("l04")
    tA = [t_no + 0.1, t_pierce, t_pierce + 0.35]
    def pierce(c, t, V):
        battlefield(c, t, V, sag=0.6)
        with V(1.0) as cc:
            p = dict(karna_pose(t)); p.update(sh_f=-60, el_f=-60, prop="sword", prop_ang=-40); y = FL - 312 * 1.6 + 40
            hero(cc, p, 640, y, 1.6, t, -1.0, (255, 220, 160)); armor(cc, p, 640, y, 1.6, -1.0, t, 1.0)
            cx, cy = ashw(p, 640, y, 1.6, -1, "chest")
            for k, ta in enumerate(tA): arrow_shot(cc, -200, 500 + 200 * k, cx, cy + 40 * k - 20, t, ta - 0.3, 0.3)
    F.shot("3 pierce", T3, pierce, keys(T3, (T3, (600, 1000, 1.0)), *punch(tA[1], 1.12, 600, 980), (T3b, (600, 980, 1.2), "lin")), shake=[(x, 14, 0.25) for x in tA], amb="amb_battlefield")
    for x in tA: sfx(x - 0.3, "arrow_fly", 0.35); sfx(x, "glint", 0.4)
    def arjuna_far(c, t, V):
        moor(c, t, V, moon=(800, 600, 200), dark=0.3)
        with V(1.0) as cc:
            p = dict(torso=-4, neck=-6, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-120, hand_b="fist", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=0.6, look=(4, 0))
            silhouette(cc, p, 380, FL - 312 * 1.4 + 80, 1.4, t, "warrior", 1.0, col((10, 6, 12)), 0)
            hx, hy = ashw(p, 380, FL - 312 * 1.4 + 80, 1.4, 1, "hand_f"); cc.drawArc(skia.Rect.MakeLTRB(hx - 50, hy - 260, hx + 50, hy + 260), -80, 160, False, stroke((30, 20, 30), 255, 9))
            arrow_shot(cc, hx, hy, 1400, hy - 80, t, T3b + 0.3, 0.45, shatter=False)
    F.shot("3b arjuna", T3b, arjuna_far, keys(T3b, (T3b, (420, 1000, 1.3)), (T4, (520, 1000, 1.05), "inout")), tin=("whip", -1, 0), amb="amb_night")
    sfx(T3b + 0.1, "bow_creak", 0.4); sfx(T3b + 0.3, "bow_release", 0.45)

    # ---- l04  So Indra, Arjuna's father, came to him disguised as a priest.
    t_indra = at("l04", 1); t_dis = at("l04", 7); t_pr = at("l04", 10); T5 = at("l05")
    def indra(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 600))
        with V(0.6) as cc:
            fl = pulse(t, t_indra, 0.03, 0.4) + pulse(t, t_indra + 0.5, 0.03, 0.3)
            if fl > 0:
                pts = [(540 + 60 * math.sin(k * 2.3), 200 + k * 110) for k in range(10)]
                pa = skia.Path(); pa.moveTo(*pts[0]); [pa.lineTo(*q) for q in pts[1:]]
                cc.drawPath(pa, stroke((230, 240, 255), 255 * fl, 8)); halo(cc, 540, 700, 600, (200, 220, 255), 0.5 * fl)
        with V(1.0) as cc:
            m = ramp(t, t_dis - 0.1, 0.5)
            p = dict(torso=-2, neck=-4, sh_f=-150, el_f=-10, hand_f="open", sh_b=10, el_b=-20, brow=0.7, eye=1.0, look=(0, -2), crown="prince")
            silhouette(cc, p, 540, FL - 312 * 1.8 + 120, 1.8, t, "warrior", 1.0, col((14, 10, 26), 255 * (1 - m)), 0)
            if m > 0: priest(cc, 540, FL - 312 * 1.8 + 120, 1.8, t, -1.0, (220, 210, 255), lerp(0.2, 1.0, m))
            if m > 0 and m < 1: halo(cc, 540, 1000, 500, (220, 230, 255), 0.7 * (1 - abs(m - 0.5) * 2))
    F.shot("4 indra", T4, indra, keys(T4, (T4, (540, 1000, 0.95)), (t_dis, (540, 1050, 1.1), "inout"), (t_pr, (560, 1100, 1.25), "inout"), (T5, (560, 1100, 1.3), "lin")),
           shake=[(t_indra, 22, 0.35)], flash=(t_indra, (220, 230, 255)), tin="dip", amb="amb_cosmic")
    sfx(t_indra, "boom_sub", 0.5); sfx(t_dis, "shimmer", 0.4); sfx(t_pr, "footstep_dirt", 0.3)

    # ---- l05  After his prayer to the sun, / Karna refused no one.
    t_sun = at("l05", 5); t_ref = at("l05", 7); T6 = at("l06")
    def prayer(c, t, V):
        riverbank(c, t, V, wind=0.5, low=True)
        with V(0.25) as cc: sun_disc(cc, 540, 760, 150 + 40 * ramp(t, t_sun, 0.6), t)
        with V(1.0) as cc:
            u = ramp(t, T5, 0.8); p = dict(torso=-6, neck=lerp(0, -20, u), eye=0.4, brow=-0.2, hip_f=-6, hip_b=6, hand_f="open", hand_b="open")
            ik(p, "f", 40, lerp(-120, -420, u)); ik(p, "b", 20, lerp(-120, -420, u))
            y = FL - 312 * 1.7 + 160; hero(cc, p, 540, y, 1.7, t, 1.0, (255, 210, 140)); armor(cc, p, 540, y, 1.7, 1.0, t)
            for k in range(3):
                if t > t_ref + 0.15 * k: big_hand(cc, 120 + 400 * k, 1950, 0.6, 180 - 10 * (k - 1), t, "cup", (255, 200, 150), 0.0, (4, -3))
    F.shot("5 prayer", T5, prayer, keys(T5, (T5, (540, 900, 1.2)), (t_sun, (540, 900, 1.0), "inout"), (t_ref, (540, 1100, 0.9), "inout"), (T6, (540, 1100, 0.9), "lin")), amb="amb_palace")
    sfx(t_sun, "bell_soft", 0.35); sfx(t_ref, "cloth_rustle", 0.3)

    # ---- l06  The Sun had warned him in a dream. / It was a trap.
    t_dream = at("l06", 6); t_trap = at("l06", 10); T7 = at("l07")
    def dream(c, t, V):
        tent_inside(c, t, V, glow_a=0.3, breathe=1.0)
        cover(c, V, (6, 4, 16), 0.55)
        with V(0.5) as cc: sun_disc(cc, 540, 620, 120, t, ramp(t, T6, 0.6), SUNG, ramp(t, t_trap - 0.05, 0.25))
        with V(1.0) as cc:
            p = dict(root=-90, torso=0, neck=-6, hip_f=-4, kn_f=4, hip_b=4, kn_b=6, eye=0.06, brow=-0.3, hand_f="open", hand_b="open", sh_f=6, sh_b=-6, el_f=-10, el_b=-10)
            hero(cc, p, 640, 1440, 1.3, t, 1.0, (200, 190, 240))
    F.shot("6 dream", T6, dream, keys(T6, (T6, (540, 1100, 1.1)), (t_dream, (540, 900, 1.0), "inout"), *punch(t_trap, 1.25, 540, 700), (T7, (540, 700, 1.3), "lin")), shake=[(t_trap, 30, 0.45)], tin="dip", amb="amb_night")
    sfx(t_dream, "chime_cloud", 0.35); sfx(t_trap, "boom_sub", 0.5)

    # ---- l07  Karna knew. / He gave it anyway.
    T7b = at("l07", 2); T8 = at("l08")
    EX, EY, ES = 520, 1500, 3.0
    def knew_pose(t): return dict(torso=6, neck=-4 + math.sin(t * 0.8), eye=0.9, brow=0.9, look=(4, -1), catch=1.0, catchc=(255, 210, 120), sh_f=-10, el_f=-20, hand_f="fist", flutter=8, trail=10, strands=1.0)
    def knew(c, t, V):
        riverbank(c, t, V, wind=1.2, low=True)
        with V(0.25) as cc: sun_disc(cc, 860, 900, 120, t, 1.0, SUNG, 0.3)
        with V(1.0) as cc: p = knew_pose(t); hero(cc, p, EX, EY, ES, t, 1.0, (255, 214, 150), (5, -3), rw=5.6); armor(cc, p, EX, EY, ES, 1.0, t)
    KE = ashw(knew_pose(0), EX, EY, ES, 1, "eye")
    F.shot("7 knew", T7, knew, keys(T7, (T7, camfor(KE[0], KE[1], 560, 820, 1.3)), (T7b, camfor(KE[0], KE[1], 560, 820, 1.7), "inout"), (T8, camfor(KE[0], KE[1], 560, 820, 1.9), "lin")), amb="amb_night")
    sfx(T7, "heartbeat", 0.5); sfx(T7b, "drum_low", 0.4)

    # ---- l08  He cut the armor from his body. / Blood on gold.
    t_c = at("l08", 1); T8b = at("l08", 7); t_gold = at("l08", 9); T9 = at("l09")
    def cutbody(c, t, V):
        riverbank(c, t, V, wind=1.0, low=True)
        cover(c, V, (60, 0, 0), 0.25 * ramp(t, t_c, 0.3))
        with V(1.0) as cc:
            u = ramp(t, t_c - 0.1, 0.6); p = dict(torso=14, neck=14, brow=1.0, eye=0.7, teeth=1.0, look=(2, 4), sh_b=-20, el_b=-60, hand_b="fist", flutter=10, trail=12)
            ik(p, "f", lerp(60, 40, u), lerp(-170, -40, u)); p["hand_f"] = "fist"
            y = FL - 312 * 2.0 + 200; hero(cc, p, 520, y, 2.0, t, 1.0, (255, 200, 140)); armor(cc, p, 520, y, 2.0, 1.0, t, 1.0, 0.6 * u)
            hx, hy = ashw(p, 520, y, 2.0, 1, "hand_f"); cc.drawLine(hx, hy, hx + 70, hy - 230, stroke((240, 240, 255), 240, 8))
            drops(cc, hx, hy + 30, t, t_c + 0.2, 14, (200, 24, 20), 9, 140)
    F.shot("8 cut", T8, cutbody, keys(T8, (T8, (540, 1000, 1.1)), *punch(t_c, 1.3, 540, 960), (T8b, (540, 960, 1.4), "lin")), shake=[(t_c, 30, 0.45)], flash=(t_c, (255, 220, 200)), amb="amb_battlefield")
    sfx(t_c, "swish_long", 0.45); sfx(t_c + 0.1, "drum_low", 0.5)
    def bloodgold(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (20, 8, 8)), (1, (50, 14, 10))], y0=0, y1=1920)
        with V(1.0) as cc:
            for r in range(6):
                for k in range(5):
                    px, py = 300 + 110 * k + (55 if r % 2 else 0), 620 + 100 * r
                    cc.drawArc(skia.Rect.MakeLTRB(px - 46, py - 40, px + 46, py + 46), 20, 140, False, stroke(SUNG, 240, 9))
            halo(cc, 540, 900, 500, SUNG, 0.4)
            drops(cc, 540, 300, t, T8b, 22, (210, 20, 18), 11, 600); drops(cc, 400, 200, t, t_gold, 10, (210, 20, 18), 13, 400)
    F.shot("8b blood", T8b, bloodgold, keys(T8b, (T8b, (540, 960, 1.3)), (T9, (540, 980, 1.05), "inout")), amb="amb_battlefield")
    sfx(t_gold, "glint", 0.4); sfx(t_gold, "tick", 0.3)

    # ---- l09  Ashamed, Indra gave him one weapon. / It would work only once.
    t_one = at("l09", 4); T9b = at("l09", 6); t_once = at("l09", 10); T10 = at("l10")
    def gift(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 700))
        with V(1.0) as cc:
            a = ramp(t, t_one - 0.2, 0.4); spear_light(cc, 120, 1300, 760, -40, t, a)
            big_hand(cc, 200, 1500, 1.0, -130, t, "cup", (220, 230, 255), 0.0, (4, -3))
    F.shot("9 gift", T9, gift, keys(T9, (T9, (540, 1000, 1.0)), (t_one, (560, 960, 1.15), "inout"), (T9b, (580, 940, 1.2), "lin")), flash=(t_one, (220, 235, 255)), tin="dip", amb="amb_cosmic")
    sfx(t_one, "shimmer", 0.45)
    def once(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (6, 8, 20)), (1, (20, 24, 50))], y0=0, y1=1920)
        with V(1.0) as cc:
            g = 1 - ramp(t, t_once + 0.3, 0.5); spear_light(cc, 200, 1500, 800, -60, t, max(0.15, g))
            glow(cc, 540, 600, 30, (255, 255, 255), pulse(t, t_once, 0.05, 0.5))
            for k in range(3): cc.drawCircle(540, 600, 60 + 200 * k * ramp(t, t_once, 0.6), stroke((220, 235, 255), 200 * (1 - ramp(t, t_once, 0.8)), 4))
    F.shot("9b once", T9b, once, keys(T9b, (T9b, (540, 1000, 1.1)), *punch(t_once, 1.25, 540, 700), (T10, (540, 700, 1.3), "lin")), shake=[(t_once, 16, 0.3)], amb="amb_cosmic")
    sfx(t_once, "bell_soft", 0.45); sfx(t_once, "drum_low", 0.35)

    # ---- l10  Karna traded his life to keep his word.
    t_life = at("l10", 3); t_word = at("l10", 7); T11 = at("l11")
    def walkoff(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc:
            s = 1.2; p = dict(walk(t * 0.7, 0.7)); p.update(neck=-4, brow=0.6, eye=1.0, look=(4, 0), hand_f="fist", prop="sword", prop_ang=60, flutter=10, trail=12)
            x = 300 + 60 * (t - T10); hero(cc, p, x, FL - 312 * s, s, t, 1.0, (255, 200, 140))
            cx, cy = ashw(p, x, FL - 312 * s, s, 1, "chest"); halo(cc, cx, cy, 120, (255, 80, 50), 0.3 * ramp(t, t_life, 0.4))
            glow(cc, 900, 600, 10, (255, 255, 255), 0.6 * pulse(t, t_word, 0.05, 0.8))
    F.shot("10 word", T10, walkoff, keys(T10, (T10, (520, 1080, 1.25)), (T11, (560, 1040, 0.95), "inout")), track=lambda t: (40 * (t - T10), 0), drift=0.5, amb="amb_battlefield")
    sfx(t_life, "breath_sigh", 0.35); sfx(t_word, "bloom_pad", 0.35)

    # ---- l11  Krishna says: what you truly are is never slain, even when the body is.
    T12 = at("l12"); t_never = at("l11", 7)
    KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_never - 0.2, 0.6)
            sun_disc(cc, KRX + 20, FL - 312 * KRS + 10, 210 + 40 * g, t, 0.55 + 0.3 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T11 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.4 + 0.3 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("11 krishna", T11, krishna, keys(T11, (T11, (600, 900, 1.15)), (t_never, (600, 860, 1.0), "inout"), (T12, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T11, "bell_soft", 0.35); sfx(t_never, "chime_cloud", 0.4); sfx(t_never, "bloom_pad", 0.35)

    # ---- l12  He cut the armor off his own skin.   loop: replay the hook at t - D
    kpre = camfor(CH[0], CH[1] + 120, 560, 760, 0.9)
    F.shot("12 loop", T12, lambda c, t, V: hook(c, t - D, V), keys(T12, (T12, camfor(CH[0], CH[1] + 120, 540, 860, 0.85)), (D - 1.0, kpre, "inout"), (D, k0, "lin")),
           track=lambda t: hand(t - D), tin="dip", amb="amb_battlefield")
    sfx(T12, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

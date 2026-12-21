#!/usr/bin/env python3
"""s909 - "His father's blessing was meant to save him. It killed the father." (Jayadratha and Vriddhakshatra) on the kit.
New here: the seated old father in the dusk forest, the pyre, the disc that covers the sun, the head that flies as a comet
into the father's lap, the burst (a white-red flare at the head, never gore). Krishna never speaks; the darkness is 'Believers say'.
run:  .venv/bin/python tools/build_s909.py episodes/s909 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest, dog, clay idol + s906 props + s905 kit)
from build_s903 import contact

VR = (255, 120, 90)                                            # Jayadratha's rim (a cold red)
def father_pose(t, rise=0.0, bless=0.0):
    p = dict(KNEEL); p.update(torso=lerp(10, -2, rise), neck=lerp(14, -4, rise) + 1.2 * math.sin(t * 0.8), eye=lerp(0.1, 1.0, rise), brow=lerp(-0.2, 0.6, rise), look=(3, 2), beard=True, shawl=True,
                              sh_b=-20, el_b=-60, hand_b="open", hand_f="open")
    if rise > 0: p.update(hip_f=lerp(-92, -10, rise), kn_f=lerp(118, 10, rise), hip_b=lerp(-6, 8, rise), kn_b=lerp(96, 8, rise), ft_b=lerp(40, 0, rise))
    ik(p, "f", lerp(60, 120, bless), lerp(-60, -260, bless)); return p
def father(cc, x, s, t, rise=0.0, bless=0.0, rim=(230, 220, 255), burst=0.0):
    p = father_pose(t, rise, bless); y = FL - 312 * s + lerp(150, 0, rise) * s
    person(cc, p, x, y, s, t, 1.0, rim, (4, -3), turban)
    hx, hy = ashw(p, x, y, s, 1, "head")
    if burst > 0:
        halo(cc, hx, hy, 520 * burst, (255, 70, 50), 0.9 * (1 - burst * 0.6)); halo(cc, hx, hy, 180 * burst, (255, 240, 220), 1.0 - burst * 0.5)
        for k in range(14):
            a = k / 14 * 6.28 + 0.3; r = 60 + 600 * burst; cc.drawLine(hx + r * 0.6 * math.cos(a), hy + r * 0.6 * math.sin(a), hx + r * math.cos(a), hy + r * math.sin(a), stroke((255, 230, 200), 255 * (1 - burst), 5))
    return p, y
def pyre(cc, x, y, s, t, a=1.0):
    for k in range(7): cc.drawLine(x - 200 * s + 60 * s * k, y - 20 * s * (k % 2), x - 140 * s + 40 * s * k + 30 * s * h01(k, 2), y - 110 * s, stroke((30, 18, 14), 255 * a, 16 * s))
    halo(cc, x, y - 200 * s, 420 * s, (255, 120, 50), 0.6 * a)
    for k in range(7):
        fx = x - 170 * s + 56 * s * k + 20 * s * math.sin(k * 2.7); fy = y - (70 + 60 * h01(k, 9)) * s; sz = s * (1.4 + 2.2 * h01(k, 3) * (1 - abs(k - 3) / 5))
        flame(cc, fx, fy, sz, t, a, k * 3)
def comet(cc, x, y, ang, t, a=1.0):
    """the head in flight: a dark round with a long fire tail"""
    streak(cc, t, x, y, ang, 600, a); halo(cc, x, y, 120, (255, 150, 90), 0.8 * a)
    cc.drawCircle(x, y, 34, skia.Paint(Color=col((20, 12, 12), 255 * a), AntiAlias=True)); cc.drawCircle(x, y, 34, stroke((255, 200, 150), 220 * a, 4))

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    FX, FS = 600, 1.7

    # ---- l01  His father's blessing was meant to save him. / It killed the father.
    t_bless = at("l01", 2); t_save = at("l01", 6); T1b = at("l01", 8); t_kill = at("l01", 9); T2 = at("l02")
    def hook(c, t, V):
        forest(c, t, V, night=0.5, fire=0.0)
        with V(1.0) as cc:
            b = ramp(t, t_bless - 0.3, 0.6) if t >= 0 else 0.0
            p, y = father(cc, FX, FS, t, 0.0, max(0.25, b))
            hx, hy = ashw(p, FX, y, FS, 1, "hand_f"); halo(cc, hx, hy, 260, GOLD, 0.6 * max(0.25, b)); glow(cc, hx, hy, 8, (255, 240, 200), max(0.25, b))
            q = dict(KNEEL); q.update(neck=20, sh_f=-30, el_f=-40, hand_f="open", sh_b=-20, el_b=-40, eye=0.5, look=(3, -2))
            hero(cc, q, 1010, FL - 312 * 1.3 + 150 * 1.3, 1.3, t, -1.0, VR)
        with V(1.3) as cc: ash_drift(cc, t, 12, LEAF, 0.4, 7, 0.6, 0, 1920, 1.2)
    k0 = (520, 1000, 1.05)
    hand = lambda tau: (6 * math.sin(tau * 1.5 + 0.4), 5 * math.sin(tau * 2.1 + 1.1))
    F.shot("1 hook", 0, hook, [(0, k0), (t_save, (560, 960, 1.2), "inout"), (T1b, (580, 920, 1.3), "in")], track=hand, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_bless, "chime_cloud", 0.35); sfx(T1b - 0.35, "riser", 0.3, dur=0.35)
    def killed(c, t, V):
        forest(c, t, V, night=0.6); cover(c, V, (100, 0, 0), 0.3 * ramp(t, t_kill, 0.2))
        with V(1.0) as cc: father(cc, FX, FS, t, 1.0, 0.0, (230, 220, 255), ramp(t, t_kill, 0.6) if t > t_kill else 0.0)
    FH = ashw(father_pose(0, 1.0), FX, FL - 312 * FS, FS, 1, "head")
    F.shot("1b killed", T1b, killed, keys(T1b, (T1b, camfor(FH[0], FH[1], 540, 820, 1.4)), *punch(t_kill, 1.2, FH[0], FH[1] + 100), (T2, camfor(FH[0], FH[1], 540, 900, 1.0), "inout")),
           shake=[(t_kill, 34, 0.5)], flash=(t_kill, (255, 210, 200)), tin="cut", amb="amb_night")
    sfx(t_kill, "boom_sub", 0.55); sfx(t_kill, "drum_low", 0.5)

    # ---- l02  Jayadratha sealed the trap that killed Abhimanyu.
    t_seal = at("l02", 1); t_ab = at("l02", 6); T3 = at("l03")
    def trap(c, t, V):
        g = 1 - ramp(t, t_seal - 0.1, 0.3, "in"); vyuha(c, t, V, gap=g, red=0.5 * ramp(t, t_seal, 0.4), hot=(0, 0, 0, pulse(t, t_seal, 0.04, 0.5)))
        with V(1.0) as cc:
            runner_top(cc, 540, 960, t, 1.0 - 0.6 * ramp(t, t_ab, 0.5), (0, 0.3))
            p = dict(torso=0, neck=10, sh_f=-150, el_f=-10, hand_f="fist", prop="sword", prop_ang=-90, sh_b=-140, el_b=-20, hip_f=-14, kn_f=10, hip_b=14, kn_b=8, eye=1.0, brow=1.0, teeth=1.0, look=(0, 4))
            silhouette(cc, p, 540, 1700, 0.9, t, "warrior", 1.0, col((40, 6, 6)), 0)
    F.shot("2 trap", T2, trap, keys(T2, (T2, (540, 1500, 1.3)), (t_seal, (540, 1300, 1.0), "inout"), (T3, (540, 1000, 0.8), "inout")), shake=[(t_seal, 30, 0.45)], tin="dip", amb="amb_battlefield")
    sfx(t_seal, "boom_sub", 0.5); sfx(t_seal, "drum_low", 0.45); sfx(t_ab, "bell_soft", 0.3)

    # ---- l03  Arjuna swore to kill him by sunset. / Or walk into fire.
    t_sun = at("l03", 6); T3b = at("l03", 7); t_fire = at("l03", 10); T4 = at("l04")
    def swore(c, t, V):
        battlefield(c, t, V, sag=0.6)
        with V(0.3) as cc: sun_disc(cc, 760, 1180, 120, t, 1.0, SUNG, 0.3 + 0.4 * ramp(t, t_sun, 0.5))
        with V(1.0) as cc:
            p = dict(torso=-4, neck=-8, sh_f=-170, el_f=-10, hand_f="fist", sh_b=-20, el_b=-40, hand_b="fist", hip_f=-14, kn_f=10, hip_b=14, kn_b=8, eye=1.0, brow=1.0, look=(5, -2), flutter=10)
            x, y = 360, FL - 312 * 2.0 + 120; silhouette(cc, p, x, y, 2.0, t, "warrior", 1.0, col((12, 6, 10)), 0)
            hx, hy = ashw(p, x, y, 2.0, 1, "hand_f"); cc.drawArc(skia.Rect.MakeLTRB(hx - 60, hy - 300, hx + 60, hy + 300), -80, 160, False, stroke((12, 6, 10), 255, 12))
    F.shot("3 swore", T3, swore, keys(T3, (T3, (520, 980, 0.8)), (t_sun, (560, 1000, 0.9), "inout"), (T3b, (560, 1000, 0.95), "lin")), tin=("whip", -1, 0), amb="amb_battlefield")
    sfx(T3, "drum_low", 0.4); sfx(t_sun, "bloom_pad", 0.3)
    def fire(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (20, 8, 10)), (1, (70, 20, 10))], y0=0, y1=1920)
        with V(1.0) as cc: pyre(cc, 540, 1400, 1.4, t, ramp(t, T3b, 0.3)); ash_drift(cc, t, 30, (255, 170, 90), 0.4, 9, 0.9, 400, 1500, 1.4)
    F.shot("3b fire", T3b, fire, keys(T3b, (T3b, (540, 1100, 1.25)), *punch(t_fire, 1.1, 540, 1150), (T4, (540, 1150, 1.05), "lin")), shake=[(t_fire, 18, 0.3)], amb="amb_night")
    sfx(T3b, "whoosh_deep", 0.45); sfx(t_fire, "boom_sub", 0.35)

    # ---- l04  But his father had blessed him.
    t_bl = at("l04", 4); T5 = at("l05")
    def blessed(c, t, V):
        forest(c, t, V, night=0.4)
        with V(1.0) as cc:
            b = ramp(t, t_bl - 0.3, 0.5); p, y = father(cc, 400, 1.5, t, 0.0, b)
            hx, hy = ashw(p, 400, y, 1.5, 1, "hand_f"); halo(cc, hx, hy, 300, GOLD, 0.7 * b)
            q = dict(KNEEL); q.update(neck=24, sh_f=-30, el_f=-40, hand_f="open", eye=0.4, look=(3, -2)); hero(cc, q, 820, FL - 312 * 1.4 + 150 * 1.4, 1.4, t, -1.0, VR)
            halo(cc, 820, FL - 312 * 1.4 + 100, 260, GOLD, 0.4 * b)
    F.shot("4 blessed", T4, blessed, keys(T4, (T4, (540, 1000, 1.1)), (t_bl, (520, 1050, 1.0), "inout"), (T5, (520, 1050, 1.0), "lin")), tin="dip", amb="amb_forest")
    sfx(t_bl, "chime_cloud", 0.4)

    # ---- l05  Whoever made his head fall to the ground, / that man's own head would burst.
    t_fall = at("l05", 4); t_gr = at("l05", 7); T5b = at("l05", 8); t_burst = at("l05", 12); T6 = at("l06")
    def rule(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (14, 10, 24)), (1, (40, 24, 30))], y0=0, y1=1920)
        with V(1.0) as cc:
            cc.drawLine(-200, 1400, 1300, 1400, stroke((255, 220, 170), 160, 3))
            u = ramp(t, t_fall - 0.2, max(0.3, t_gr - t_fall + 0.2), "in"); y = lerp(760, 1366, u)
            cc.drawCircle(540, y, 34, skia.Paint(Color=col((20, 12, 12)), AntiAlias=True)); cc.drawCircle(540, y, 34, stroke(VR, 220, 4))
            if t > t_gr: halo(cc, 540, 1400, 300, (255, 220, 170), 0.6 * pulse(t, t_gr, 0.03, 0.5))
    F.shot("5 rule", T5, rule, keys(T5, (T5, (540, 820, 1.3)), (t_fall, (540, 860, 1.25), "inout"), (t_gr, (540, 1250, 1.2), "inout"), (T5b, (540, 1250, 1.25), "lin")), shake=[(t_gr, 20, 0.3)], amb="amb_cosmic")
    sfx(t_gr, "drum_low", 0.5)
    def burst(c, t, V):
        battlefield(c, t, V, sag=0.8); cover(c, V, (10, 4, 10), 0.5)
        with V(1.0) as cc:
            p = dict(torso=-4, neck=-6, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-130, hand_b="fist", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=0.6, look=(5, 0))
            x, y = 540, FL - 312 * 1.8 + 120; silhouette(cc, p, x, y, 1.8, t, "warrior", 1.0, col((16, 10, 16)), 0)
            hx, hy = ashw(p, x, y, 1.8, 1, "head"); u = ramp(t, t_burst, 0.6) if t > t_burst else 0.0
            if u > 0: halo(cc, hx, hy, 420 * u, (255, 70, 50), 0.9 * (1 - 0.6 * u)); halo(cc, hx, hy, 140 * u, (255, 240, 220), 1 - 0.5 * u)
    F.shot("5b burst", T5b, burst, keys(T5b, (T5b, (540, 760, 0.85)), *punch(t_burst, 1.2, 540, 620), (T6, (540, 620, 1.25), "lin")), shake=[(t_burst, 32, 0.45)], flash=(t_burst, (255, 200, 190)), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(t_burst, "boom_sub", 0.5)

    # ---- l06  All day, the Kauravas hid him. / The sun went down.
    t_hid = at("l06", 5); T6b = at("l06", 6); t_down = at("l06", 8); T7 = at("l07")
    def hid(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc:
            p = dict(torso=8, neck=20, sh_f=-20, el_f=-60, hand_f="fist", sh_b=10, el_b=-40, hip_f=-30, kn_f=50, hip_b=10, kn_b=40, eye=1.0, brow=0.8, look=(4, 0))
            hero(cc, p, 540, FL - 312 * 1.3 + 60, 1.3, t, 1.0, VR)
            for k, x in enumerate((120, 300, 780, 960, 220, 860)):
                fl = 1.0 if x < 540 else -1.0; s = 1.6 if k < 4 else 1.9; u = ramp(t, T6 + 0.12 * k, 0.3, "back")
                silhouette(cc, dict(torso=6 * fl, neck=10, sh_f=-60, el_f=-30, prop="sword", prop_ang=30, hip_f=-8, hip_b=8), x + (1 - u) * 300 * fl * -1, FL - 312 * s + 120, s, t, "warrior", -fl, col((10, 6, 10)), 0)
    F.shot("6 hid", T6, hid, keys(T6, (T6, (540, 1050, 1.0)), (t_hid, (540, 1050, 1.1), "inout"), (T6b, (540, 1050, 1.12), "lin")), amb="amb_battlefield")
    for k in range(6): sfx(T6 + 0.12 * k, "sit_thump", 0.3)
    def down(c, t, V):
        with V(0.0) as cc:
            d = ramp(t, T6b, max(0.6, t_down - T6b + 0.4)); gradient_rect(cc, W, H, [(0, mix((120, 60, 60), (20, 14, 30), d)), (0.7, mix((255, 150, 80), (80, 30, 30), d)), (1, (20, 10, 12))], y0=0, y1=1920)
            sun_disc(cc, 540, lerp(800, 1330, d), 140, t, 1.0, SUNG, 0.6)
        with V(1.0) as cc: hills(cc, 1380, 40, 7, (14, 8, 10)); fill(cc, P((-400, 1400), (1500, 1400), (1500, 2400), (-400, 2400)), col((14, 8, 10)))
    F.shot("6b down", T6b, down, keys(T6b, (T6b, (540, 1150, 1.0)), (T7, (540, 1250, 1.15), "inout")), tin="dip", amb="amb_night")
    sfx(t_down, "whoosh_deep", 0.35)

    # ---- l07  Believers say Krishna covered the sun.
    t_kr = at("l07", 2); t_cov = at("l07", 4); T8 = at("l08")
    def covered(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 500))
        with V(0.5) as cc:
            sun_disc(cc, 760, 520, 130, t, 1.0 - 0.8 * ramp(t, t_cov, 0.5), SUNG, 0.4)
            u = ramp(t, t_cov - 0.4, 0.6); dx = lerp(-300, 760, u)
            cc.drawCircle(dx, 520, 150, skia.Paint(Color=col((10, 8, 20)), AntiAlias=True)); cc.drawCircle(dx, 520, 150, stroke(GOLD, 200, 5))
            for k in range(12): a = k * math.pi / 6 + t * 4; cc.drawLine(dx + 150 * math.cos(a), 520 + 150 * math.sin(a), dx + 175 * math.cos(a), 520 + 175 * math.sin(a), stroke(GOLD, 200, 5))
        cover(c, V, (4, 4, 14), 0.55 * ramp(t, t_cov, 0.5))
        with V(1.0) as cc:
            pk = dict(torso=-2, neck=-6, sh_f=lerp(-60, -160, ramp(t, t_kr, 0.6)), el_f=-10, wr_f=10, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=0.2, smile=0.2, look=(3, -4), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, 360, FL - 312 * 1.9 + 330, 1.9, t, 5, 1.0, (255, 226, 170), 4.4)
    F.shot("7 covered", T7, covered, keys(T7, (T7, (500, 900, 1.0)), (t_cov, (620, 700, 1.1), "inout"), (T8, (620, 700, 1.12), "lin")), tin="dip", amb="amb_cosmic")
    sfx(t_kr, "bell_soft", 0.35); sfx(t_cov, "whoosh_deep", 0.45); sfx(t_cov + 0.2, "boom_sub", 0.35)

    # ---- l08  Jayadratha stepped out to watch Arjuna burn.
    t_step = at("l08", 1); t_burn = at("l08", 6); T9 = at("l09")
    def stepped(c, t, V):
        battlefield(c, t, V, sag=1.0); cover(c, V, (4, 4, 14), 0.55)
        with V(1.0) as cc:
            pyre(cc, 900, FL + 20, 1.0, t, 1.0)
            u = ramp(t, t_step, 0.8); s = 1.6; p = dict(walk((t - T8) * 0.7, 0.6 * (1 - u * 0.5))); p.update(neck=-4, brow=0.6, eye=1.0, look=(4, -1), smile=0.8 * ramp(t, t_burn, 0.4), teeth=0.6 * ramp(t, t_burn, 0.4), hand_f="fist")
            hero(cc, p, lerp(120, 420, u), FL - 312 * s, s, t, 1.0, VR)
            for x in (40, 200): silhouette(cc, dict(torso=6, neck=10, prop="sword", prop_ang=30), x, FL - 312 * 1.7 + 100, 1.7, t, "warrior", 1.0, col((8, 4, 10)), 0)
    F.shot("8 stepped", T8, stepped, keys(T8, (T8, (400, 1050, 1.1)), (t_burn, (480, 900, 1.25), "inout"), (T9, (480, 900, 1.3), "lin")), amb="amb_night")
    sfx(t_step, "footstep_dirt", 0.4); sfx(t_step + 0.4, "footstep_dirt", 0.35); sfx(t_burn, "whoosh_deep", 0.3)

    # ---- l09  Then the sun came back.
    t_back = at("l09", 3); T10 = at("l10")
    def back(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 700))
        u = ramp(t, t_back - 0.2, 0.4)
        with V(0.5) as cc:
            sun_disc(cc, 760, 520, 130 + 60 * u, t, 0.2 + 0.8 * u, SUNG, 0.2); dx = lerp(760, 1600, u)
            cc.drawCircle(dx, 520, 150, skia.Paint(Color=col((10, 8, 20)), AntiAlias=True)); cc.drawCircle(dx, 520, 150, stroke(GOLD, 200, 5))
        cover(c, V, (4, 4, 14), 0.55 * (1 - u))
    F.shot("9 back", T9, back, keys(T9, (T9, (620, 700, 1.1)), *punch(t_back, 1.25, 700, 560), (T10, (700, 560, 1.3), "lin")), flash=(t_back, (255, 240, 200)), shake=[(t_back, 26, 0.4)], amb="amb_cosmic")
    sfx(t_back, "boom_sub", 0.45); sfx(t_back, "shimmer", 0.45)

    # ---- l10  One arrow. / The head flew for miles, / into his old father's lap.
    t_one = at("l10", 0); T10b = at("l10", 2); t_miles = at("l10", 6); T10c = at("l10", 7); t_lap = at("l10", 11); T11 = at("l11")
    def onearrow(c, t, V):
        battlefield(c, t, V, sag=0.6)
        with V(1.0) as cc:
            p = dict(torso=-4, neck=-4, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=lerp(-130, -60, ramp(t, t_one + 0.3, 0.1)), hand_b="fist", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=1.0, look=(5, 0), flutter=10)
            x, y = 360, FL - 312 * 2.0 + 140; silhouette(cc, p, x, y, 2.0, t, "warrior", 1.0, col((12, 6, 10)), 0)
            hx, hy = ashw(p, x, y, 2.0, 1, "hand_f"); cc.drawArc(skia.Rect.MakeLTRB(hx - 60, hy - 300, hx + 60, hy + 300), -80, 160, False, stroke((12, 6, 10), 255, 12))
            arrow_shot(cc, hx, hy, 1400, hy - 200, t, t_one + 0.3, 0.3, shatter=False)
    F.shot("10 one arrow", T10, onearrow, keys(T10, (T10, (420, 900, 1.3)), (T10b, (560, 900, 1.1), "inout")), amb="amb_battlefield")
    sfx(T10, "bow_creak", 0.4); sfx(t_one + 0.3, "bow_release", 0.5); sfx(t_one + 0.35, "arrow_fly", 0.45)
    def flight(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (40, 60, 110)), (0.7, (255, 190, 130)), (1, (60, 30, 30))], y0=0, y1=1920)
        with V(0.5) as cc: hills(cc, 1300, 120, 3, (50, 34, 50)); hills(cc, 1450, 90, 9, (30, 20, 30))
        with V(1.0) as cc:
            u = ramp(t, T10b, max(0.5, T10c - T10b), "lin"); x = lerp(-200, 1300, u); y = 900 - 400 * math.sin(math.pi * u)
            comet(cc, x, y, 180 + math.degrees(math.atan2(-400 * math.pi * math.cos(math.pi * u), 1500)) * -1, t)
    F.shot("10b flight", T10b, flight, keys(T10b, (T10b, (300, 900, 1.0)), (T10c, (900, 800, 1.0), "lin")), tin=("whip", 1, 0), amb="amb_cosmic")
    sfx(T10b, "whoosh_deep", 0.45); sfx(t_miles, "wind_gust", 0.4)
    def lap(c, t, V):
        forest(c, t, V, night=0.5)
        with V(1.0) as cc:
            p, y = father(cc, FX, FS, t, 0.0, 0.0); lx, ly = FX + 60 * FS, FL - 60
            u = ramp(t, T10c, max(0.3, t_lap - T10c), "in")
            if u < 1: comet(cc, lerp(-200, lx, u), lerp(200, ly, u), 225, t)
            else: cc.drawCircle(lx, ly, 34, skia.Paint(Color=col((20, 12, 12)), AntiAlias=True)); cc.drawCircle(lx, ly, 34, stroke((255, 200, 150), 200, 4)); halo(cc, lx, ly, 200, (255, 150, 90), 0.5 * pulse(t, t_lap, 0.03, 0.6))
    F.shot("10c lap", T10c, lap, keys(T10c, (T10c, (540, 1000, 1.0)), *punch(t_lap, 1.2, FX, 1250), (T11, (FX, 1250, 1.25), "lin")), shake=[(t_lap, 16, 0.3)], amb="amb_forest")
    sfx(t_lap, "sit_thump", 0.5)

    # ---- l11  The father stood up. / The head rolled to the ground. / And his own head burst.
    t_stood = at("l11", 2); T11b = at("l11", 4); t_roll = at("l11", 6); t_gr2 = at("l11", 9); t_own = at("l11", 11); t_b2 = at("l11", 13); T12 = at("l12")
    def stood(c, t, V):
        forest(c, t, V, night=0.6); cover(c, V, (100, 0, 0), 0.3 * ramp(t, t_b2, 0.2))
        with V(1.0) as cc:
            r = ramp(t, t_stood - 0.2, 0.6); bu = ramp(t, t_b2, 0.6) if t > t_b2 else 0.0
            father(cc, FX, FS, t, r, 0.0, (230, 220, 255), bu)
            lx = FX + 60 * FS; ru = ramp(t, t_roll - 0.2, max(0.3, t_gr2 - t_roll + 0.2), "in")
            if r > 0.05 or t > T11: hx, hy = lerp(lx, lx + 260, ru), lerp(lerp(FL - 60, FL - 300, r * (1 - ru)), FL - 20, ru); cc.drawCircle(hx, hy, 34, skia.Paint(Color=col((20, 12, 12)), AntiAlias=True)); cc.drawCircle(hx, hy, 34, stroke((255, 200, 150), 200, 4))
            if t > t_gr2: halo(cc, lx + 260, FL - 20, 250, (255, 220, 170), 0.6 * pulse(t, t_gr2, 0.03, 0.5))
    F.shot("11 burst", T11, stood, keys(T11, (T11, (560, 1100, 1.0)), (t_stood, (580, 950, 1.05), "inout"), (t_roll, (700, 1250, 1.15), "inout"), (t_own, (620, 900, 1.2), "inout"), *punch(t_b2, 1.35, FH[0], FH[1] + 80), (T12, (FH[0], FH[1] + 80, 1.4), "lin")),
           shake=[(t_gr2, 18, 0.3), (t_b2, 36, 0.55)], flash=(t_b2, (255, 210, 200)), amb="amb_night")
    sfx(t_stood, "cloth_rustle", 0.35); sfx(t_gr2, "sit_thump", 0.45); sfx(t_b2, "boom_sub", 0.55); sfx(t_b2, "drum_low", 0.5)

    # ---- l12  Krishna says: your own self is your friend, and your own enemy.
    T13 = at("l13"); t_fr = at("l12", 6); t_en = at("l12", 11)
    KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_fr - 0.2, 0.6); e = ramp(t, t_en - 0.2, 0.5)
            halo(cc, KRX - 200, 900, 400, GOLD, 0.5 * g); halo(cc, KRX + 260, 900, 400, (255, 70, 50), 0.45 * e)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.4 + 0.2 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("12 krishna", T12, krishna, keys(T12, (T12, (600, 900, 1.15)), (t_fr, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_fr, "chime_cloud", 0.4); sfx(t_en, "drum_low", 0.35)

    # ---- l13  loop: replay the hook at t - D
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (520, 1060, 0.92)), (D - 1.0, (520, 1010, 1.0), "inout"), (D, k0, "lin")),
           track=lambda t: hand(t - D), tin="dip", amb="amb_forest")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

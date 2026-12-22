#!/usr/bin/env python3
"""s913 - "A grieving mother cursed Krishna. And he accepted it." (Gandhari's curse, Stri Parva; its end in the Mausala Parva) on the kit.
New here: Gandhari's blindfold, a hundred small flames that go out, the years wheeling on the hill (time_hill from s903),
the Yadavas falling on each other in red, the hunter's arrow at Krishna's foot. Krishna never speaks; his acceptance is narrated.
run:  .venv/bin/python tools/build_s913.py episodes/s913 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s908 import lying_pose
from build_s903 import contact

GR = (230, 220, 255)                                           # Gandhari: pale silver-violet
KRIM = (255, 226, 170)
def gandhari(cc, x, s, t, flip=1.0, point=0.0, band=1.0, walkph=None, rim=GR):
    p = dict(torso=2, neck=4 + 1.0 * math.sin(t * 0.8), eye=0.0, brow=0.6, look=(3, 0), hip_f=-6, hip_b=6, sh_f=lerp(-10, -95, point), el_f=lerp(-40, -5, point), hand_f="open", sh_b=-10, el_b=-50)
    if walkph is not None: p.update(walk(walkph, 0.6)); p.update(eye=0.0, brow=0.6)
    p, y = woman(cc, p, x, s, t, flip, rim)
    if band > 0:
        hx, hy = ashw(p, x, y, s, flip, "head"); bx = hx + 6 * s * flip; by = hy + 2 * s
        cc.drawLine(bx - 34 * s, by - 2 * s, bx + 34 * s, by + 2 * s, stroke((240, 236, 250), 255 * band, 11 * s)); cc.drawLine(bx - 34 * s, by - 2 * s, bx + 34 * s, by + 2 * s, stroke((150, 140, 170), 200 * band, 2))
        tl = [(bx - 32 * s * flip, by), (bx - 52 * s * flip, by + 30 * s + 4 * s * math.sin(t * 2)), (bx - 46 * s * flip, by + 70 * s)]
        cc.drawPath(ribbon(tl, 7 * s, 3 * s), skia.Paint(Color=col((240, 236, 250), 230 * band), AntiAlias=True))
    return p, y
def krishna(cc, x, s, t, flip=-1.0, palm=0.0, look=(-2, 3), smile=0.2):
    pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-20, -80, palm), el_f=lerp(-40, -60, palm), wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.8, brow=-0.2,
              smile=smile, look=look, hip_f=-4, hip_b=6, crown="peacock")
    puppet(cc, "krishna", pk, x, FL - 312 * s + 330 * s / 2.1, s, t, 5, flip, KRIM, 4.4)
    return pk
def flames100(cc, t, lit_fn, cx=540, cy=1000, cols=10, dx=86, dy=86, s=0.55):
    for k in range(100):
        r, cidx = divmod(k, cols); x = cx + (cidx - (cols - 1) / 2) * dx; y = cy + (r - 4.5) * dy; a = lit_fn(k)
        if a > 0.02: flame(cc, x, y, s, t, a, k)
        else: dot(cc, x, y + 10, 4, (80, 70, 90), 0.6)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    GX, GS, KX, KS = 250, 1.6, 880, 1.7

    # ---- l01  A grieving mother cursed Krishna. / And he accepted it.
    t_cur = at("l01", 3); t_acc = at("l01", 7); T2 = at("l02")
    def hook(c, t, V):
        battlefield(c, t, V, sag=0.9); cover(c, V, (60, 0, 0), 0.25 * pulse(t, t_cur, 0.05, 0.8) if t >= 0 else 0.0)
        with V(1.0) as cc:
            gandhari(cc, GX, GS, t, 1.0, ramp(t, t_cur - 0.4, 0.4) if t >= 0 else 0.0)
            a = ramp(t, t_acc - 0.2, 0.5) if t >= 0 else 0.0; krishna(cc, KX, KS, t, -1.0, a)
            if a > 0: halo(cc, KX - 120, FL - 640, 260, GOLD, 0.6 * a)
            if t >= 0 and t > t_cur - 0.1: halo(cc, GX + 200, FL - 640, 240, (255, 60, 50), 0.6 * pulse(t, t_cur, 0.05, 0.8))
        with V(1.3) as cc: ash_drift(cc, t, 18, (200, 190, 200), 0.5, 7, 0.6, 0, 1920, 1.1)
    k0 = (560, 980, 1.0)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), *[(k[0], k[1], k[2]) for k in punch(t_cur, 1.12, 480, 950)], (t_acc, (660, 950, 1.1), "inout"), (T2, (680, 940, 1.14), "lin")],
           shake=[(t_cur, 28, 0.45)], track=sway, amb="amb_battlefield")
    sfx(0.05, "heartbeat", 0.5); sfx(t_cur, "drum_low", 0.55); sfx(t_cur, "boom_sub", 0.45); sfx(t_acc, "bell_soft", 0.4)

    # ---- l02  Gandhari had tied a cloth over her eyes for life. / Her husband was blind, so she chose to be.
    t_g = at("l02", 0); t_cl = at("l02", 4); t_eyes = at("l02", 7); T2b = at("l02", 10); t_bl = at("l02", 13); t_ch = at("l02", 16); T3 = at("l03")
    def tie(c, t, V):
        room(c, t, V, gold=0.3)
        with V(1.0) as cc:
            b = ramp(t, t_cl, max(0.4, t_eyes - t_cl + 0.2)); p, y = gandhari(cc, 540, 2.0, t, 1.0, 0.0, b)
            hx, hy = ashw(p, 540, y, 2.0, 1, "head"); halo(cc, hx, hy, 260, GR, 0.4 * pulse(t, t_eyes, 0.05, 0.6))
    GH = (540 + 20, FL - 312 * 2.0 - 400)
    F.shot("2 tie", T2, tie, keys(T2, (T2, (540, 900, 1.0)), (t_eyes, (560, 720, 1.4), "inout"), (T2b, (560, 710, 1.45), "lin")), tin="dip", amb="amb_palace")
    sfx(t_cl, "cloth_rustle", 0.45); sfx(t_eyes, "chime_cloud", 0.35)
    def husband(c, t, V):
        room(c, t, V, gold=0.2)
        with V(1.0) as cc:
            q = dict(torso=4, neck=8, eye=0.0, brow=-0.3, look=(0, 0), beard=True, hip_f=-6, hip_b=6, sh_f=-30, el_f=-30, hand_f="open", sh_b=-10, el_b=-40)
            person(cc, q, 720, FL - 312 * 1.6, 1.6, t, -1.0, (255, 214, 160), (4, -3), turban)
            gandhari(cc, 320, 1.5, t, 1.0, 0.0, 1.0)
            if t > t_ch: halo(cc, 340, FL - 900, 300, GR, 0.5 * ramp(t, t_ch, 0.4))
    F.shot("2b husband", T2b, husband, keys(T2b, (T2b, (620, 950, 1.0)), (t_bl, (680, 900, 1.08), "inout"), *punch(t_ch, 1.15, 380, 880), (T3, (380, 880, 1.2), "lin")), tin=("whip", -1, 0), amb="amb_palace")
    sfx(t_bl, "bell_soft", 0.3); sfx(t_ch, "drum_low", 0.45)

    # ---- l03  She had a hundred sons.
    t_hun = at("l03", 3); T4 = at("l04")
    def hundred(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 8, 22)), (1, (32, 18, 26))], y0=0, y1=1920)
        with V(1.0) as cc: flames100(cc, t, lambda k: ramp(t, T3 + 0.05 + (t_hun - T3) * k / 100, 0.2))
    F.shot("3 hundred", T3, hundred, keys(T3, (T3, (540, 1000, 1.3)), (T4, (540, 1000, 0.95), "inout")), tin="dip", amb="amb_palace")
    sfx(t_hun, "shimmer", 0.45); sfx(t_hun, "bloom_pad", 0.3)

    # ---- l04  After eighteen days of war, / not one was alive.
    t_18 = at("l04", 1); t_not = at("l04", 5); t_al = at("l04", 8); T5 = at("l05")
    def out(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 8, 22)), (1, mix((32, 18, 26), (70, 10, 10), ramp(t, t_al, 0.4)))], y0=0, y1=1920)
        with V(1.0) as cc: flames100(cc, t, lambda k: 1.0 - ramp(t, T4 + (t_al - T4) * h01(k, 9), 0.15))
    F.shot("4 out", T4, out, keys(T4, (T4, (540, 1000, 0.95)), (t_not, (540, 1000, 1.05), "inout"), *punch(t_al, 1.15, 540, 1000), (T5, (540, 1000, 1.2), "lin")), shake=[(t_al, 22, 0.4)], tin="cut", amb="amb_night")
    sfx(t_18, "drum_low", 0.35); sfx(t_not, "wind_gust", 0.4); sfx(t_al, "boom_sub", 0.5)

    # ---- l05  She walked the battlefield among the bodies.
    t_wk = at("l05", 1); t_bod = at("l05", 6); T6 = at("l06")
    def walked(c, t, V):
        battlefield(c, t, V, sag=1.0); cover(c, V, (10, 4, 10), 0.3)
        with V(1.0) as cc:
            for k, x in enumerate((-60, 260, 640, 980)): hero(cc, lying_pose(t, 0.7, 0.0), x, FL + 40 - 30 * 0.9, 0.9, t, 1.0 if k % 2 else -1.0, (120, 100, 110))
            u = ramp(t, T6 - (T6 - T5), T6 - T5 + 0.5, "lin"); gandhari(cc, lerp(80, 640, u), 1.5, t, 1.0, 0.0, 1.0, (t - T5) * 0.6)
    F.shot("5 walked", T5, walked, keys(T5, (T5, (380, 1050, 1.0)), (T6, (640, 1050, 1.05), "lin")), tin="dip", amb="amb_battlefield")
    sfx(t_wk, "footstep_dirt", 0.3); sfx(t_wk + 0.8, "footstep_dirt", 0.3); sfx(t_bod, "wind_gust", 0.35)

    # ---- l06  Then she turned to Krishna. / He could have stopped this war. / He did not.
    t_kr = at("l06", 4); t_st = at("l06", 8); t_dn = at("l06", 13); T7 = at("l07")
    def turned(c, t, V):
        battlefield(c, t, V, sag=0.9)
        with V(1.0) as cc:
            gandhari(cc, GX, GS, t, 1.0, ramp(t, t_st - 0.3, 0.5)); krishna(cc, KX, KS, t, -1.0, 0.0)
            halo(cc, KX - 100, FL - 640, 300, GOLD, 0.4 * ramp(t, t_kr, 0.5))
            if t > t_dn: halo(cc, KX - 100, FL - 640, 300, (255, 60, 50), 0.5 * pulse(t, t_dn, 0.05, 0.7))
    F.shot("6 turned", T6, turned, keys(T6, (T6, (400, 1000, 1.1)), (t_kr, (640, 950, 1.05), "inout"), *punch(t_dn, 1.2, 700, 900), (T7, (700, 900, 1.25), "lin")), shake=[(t_dn, 22, 0.4)], tin="cut", amb="amb_battlefield")
    sfx(t_kr, "bell_soft", 0.35); sfx(t_dn, "drum_low", 0.5)

    # ---- l07  So she cursed him.
    t_c2 = at("l07", 2); T8 = at("l08")
    def cursed(c, t, V):
        battlefield(c, t, V, sag=0.9); cover(c, V, (80, 0, 0), 0.35 * ramp(t, t_c2, 0.2))
        with V(1.0) as cc:
            p, y = gandhari(cc, 480, 2.2, t, 1.0, 1.0); hx, hy = ashw(p, 480, y, 2.2, 1, "hand_f")
            if t > t_c2: halo(cc, hx, hy, 500 * ramp(t, t_c2, 0.5), (255, 70, 50), 0.8 * (1 - 0.5 * ramp(t, t_c2, 0.8)))
    GHD = ashw(dict(torso=2, neck=4, sh_f=-95, el_f=-5), 480, FL - 312 * 2.2, 2.2, 1, "head")
    F.shot("7 cursed", T7, cursed, keys(T7, (T7, camfor(GHD[0], GHD[1], 540, 800, 1.1)), *punch(t_c2, 1.35, GHD[0] + 100, GHD[1] + 60), (T8, (GHD[0] + 100, GHD[1] + 60, 1.4), "lin")),
           shake=[(t_c2, 36, 0.55)], flash=(t_c2, (255, 200, 190)), tin="cut", amb="amb_battlefield")
    sfx(t_c2, "boom_sub", 0.6); sfx(t_c2, "drum_low", 0.55)

    # ---- l08  In thirty six years, your own family will kill each other. / And you will die alone in a forest.
    t_36 = at("l08", 1); t_fam = at("l08", 6); t_kill = at("l08", 8); T8b = at("l08", 11); t_die = at("l08", 14); t_for = at("l08", 18); T9 = at("l09")
    def years(c, t, V):
        time_hill(c, t, V, T8, rate=2.4); cover(c, V, (60, 0, 0), 0.3 * ramp(t, t_kill, 0.4))
        with V(1.0) as cc:
            for k in range(8):
                x = 150 + 110 * k; u = ramp(t, t_fam + 0.05 * k, 0.3)
                silhouette(cc, dict(torso=6, neck=10, sh_f=-120, el_f=-30, hand_f="fist", hip_f=-8, hip_b=8), x, FL - 312 * 0.7 + 20, 0.7, t, "warrior", 1.0 if k % 2 else -1.0, col((10, 6, 10), 255 * u), 0)
            if t > t_kill: halo(cc, 540, FL - 200, 500, (255, 60, 50), 0.5 * pulse(t, t_kill, 0.05, 0.6))
    F.shot("8 years", T8, years, keys(T8, (T8, (540, 900, 0.95)), (t_fam, (540, 1150, 1.05), "inout"), (T8b, (540, 1180, 1.1), "lin")), shake=[(t_kill, 22, 0.35)], tin="dip", amb="amb_cosmic")
    sfx(t_36, "riser", 0.35, dur=0.6); sfx(t_kill, "drum_low", 0.5)
    def alone(c, t, V):
        forest(c, t, V, night=0.9)
        with V(1.0) as cc:
            krishna(cc, 540, 1.0, t, -1.0, 0.0, (0, 3), 0.0)
            if t > t_for: halo(cc, 540, FL - 400, 400, (170, 190, 255), 0.4 * ramp(t, t_for, 0.5))
    F.shot("8b alone", T8b, alone, keys(T8b, (T8b, (540, 1100, 1.3)), (t_die, (540, 1100, 0.9), "inout"), (T9, (540, 1080, 0.85), "inout")), tin="dip", amb="amb_night")
    sfx(t_die, "bell_soft", 0.35); sfx(t_for, "wind_gust", 0.35)

    # ---- l09  Krishna did not argue. / He accepted the curse.
    t_arg = at("l09", 3); t_ac = at("l09", 5); t_cu = at("l09", 7); T10 = at("l10")
    def accepted(c, t, V):
        battlefield(c, t, V, sag=0.9); cover(c, V, (6, 4, 14), 0.3)
        with V(1.0) as cc:
            a = ramp(t, t_ac - 0.2, 0.6); krishna(cc, 600, 2.0, t, -1.0, a, (-2, 3), 0.3 * a)
            halo(cc, 460, FL - 760, 360, GOLD, 0.6 * a); glow(cc, 470, FL - 740, 10, (255, 250, 220), a)
    F.shot("9 accepted", T9, accepted, keys(T9, (T9, (600, 820, 1.2)), (t_ac, (540, 860, 1.1), "inout"), (T10, (540, 860, 1.12), "lin")), tin="dip", amb="amb_palace")
    sfx(t_arg, "breath_sigh", 0.35); sfx(t_ac, "chime_cloud", 0.45)

    # ---- l10  Thirty six years later, / the Yadavas fought each other to the last man.
    t_lat = at("l10", 3); t_fou = at("l10", 6); t_last = at("l10", 11); T11 = at("l11")
    def yadavas(c, t, V):
        riverbank(c, t, V, wind=1.2, storm=0.8, fg=False); cover(c, V, (60, 0, 0), 0.3 * ramp(t, t_fou, 0.5))
        with V(1.0) as cc:
            for k in range(8):
                x = 80 + 130 * k; fl = 1.0 if k % 2 == 0 else -1.0; tf = t_fou + 0.25 * k + 0.4
                if t < tf:
                    sw = 0.5 + 0.5 * math.sin(t * 8 + k)
                    silhouette(cc, dict(torso=-6 * fl, neck=-4, sh_f=lerp(-170, -60, sw), el_f=-10, hand_f="fist", prop="sword", prop_ang=lerp(-80, 10, sw), hip_f=-16, kn_f=12, hip_b=14, kn_b=8),
                               x, FL - 312 * 1.0, 1.0, t, "warrior", fl, col((14, 6, 10)), 0)
                else: hero(cc, lying_pose(t, 0.7, 0.0), x, FL - 28, 0.9, t, fl, (140, 60, 60))
            if t > t_last: halo(cc, 540, FL - 300, 600, (255, 60, 50), 0.4 * pulse(t, t_last, 0.05, 0.8))
    F.shot("10 yadavas", T10, yadavas, keys(T10, (T10, (540, 1000, 1.05)), (t_fou, (540, 1150, 1.0), "inout"), *punch(t_last, 1.1, 540, 1250), (T11, (540, 1250, 1.12), "lin")),
           shake=[(t_fou, 16, 0.3), (t_last, 26, 0.45)], tin="dip", amb="amb_battlefield")
    for k in range(4): sfx(t_fou + 0.5 * k, "swish_long", 0.3)
    sfx(t_last, "boom_sub", 0.5)

    # ---- l11  And a hunter's arrow found Krishna's foot, / alone in the forest.
    t_hun = at("l11", 2); t_foot = at("l11", 6); t_al2 = at("l11", 7); T12 = at("l12")
    FX_, FY_ = 640, FL - 20
    def arrow(c, t, V):
        forest(c, t, V, night=0.8)
        with V(1.0) as cc:
            krishna(cc, 720, 1.3, t, -1.0, 0.0, (0, 3), 0.1)
            arrow_shot(cc, -100, FL - 120, FX_ + 20, FY_ - 10, t, t_foot - 0.35, 0.35, shatter=False)
            if t > t_foot: halo(cc, FX_ + 20, FY_ - 20, 300 * ramp(t, t_foot, 0.4), (255, 220, 170), 0.8 * (1 - 0.5 * ramp(t, t_foot, 1.0))); glow(cc, FX_ + 20, FY_ - 20, 8, (255, 250, 230), ramp(t, t_foot, 0.2))
            silhouette(cc, dict(torso=10, neck=10, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-130, hand_b="fist", hip_f=-30, kn_f=40, hip_b=10, kn_b=30), 120, FL - 312 * 1.1 + 40, 1.1, t, "warrior", 1.0, col((6, 6, 8)), 0)
    F.shot("11 arrow", T11, arrow, keys(T11, (T11, (420, 1200, 0.92)), (t_hun, (480, 1150, 1.05), "inout"), *punch(t_foot, 1.6, FX_ + 20, FY_ - 120), (t_al2, (FX_, 1150, 1.2), "inout"), (T12, (600, 1000, 0.95), "inout")),
           shake=[(t_foot, 26, 0.4)], flash=(t_foot, (255, 236, 210)), tin="dip", amb="amb_forest")
    sfx(t_foot - 0.35, "bow_release", 0.45); sfx(t_foot - 0.3, "arrow_fly", 0.45); sfx(t_foot, "arrow_thunk", 0.55); sfx(t_al2, "bell_soft", 0.35)

    # ---- l12  Krishna says: death is certain for the born. / Do not grieve over what must happen.
    t_dt = at("l12", 2); t_gr = at("l12", 10); T13 = at("l13"); KRX, KRS = 600, 2.1
    def verse(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_gr - 0.2, 0.6); halo(cc, KRX - 200, 900, 400, GOLD, 0.4 + 0.2 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3 + 0.2 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, KRIM, 4.4)
    F.shot("12 krishna", T12, verse, keys(T12, (T12, (600, 900, 1.15)), (t_dt, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_gr, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (580, 1000, 0.92)), (D - 1.0, (565, 985, 0.98), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_battlefield")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

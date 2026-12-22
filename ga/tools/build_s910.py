#!/usr/bin/env python3
"""s910 - "Three arrows could end the war in one minute. So Krishna asked for his head." (Barbarika, folk tradition) on the kit.
New here: the three glowing arrows, two armies that shrink as he switches sides, red target marks, the head on the hilltop
watching the war, the discus (from s904) as the only killer it sees. Krishna never speaks in the story; all of it is 'Believers say'.
run:  .venv/bin/python tools/build_s910.py episodes/s910 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest, dog, idol + s906 props + s905 kit)
from build_s903 import contact
from build_s904 import discus

BR = (120, 170, 255)                                            # Barbarika's rim: the blue of Shyam
ARMY_A, ARMY_B = (255, 206, 120), (255, 90, 70)
def three_arrows(cc, x, y, s, t, a=1.0, red=0.0, spread=1.0):
    """three upright glowing arrows fanned out from a point (x, y), tips up"""
    c = mix((200, 230, 255), (255, 70, 50), red)
    for k, ang in enumerate((-14, 0, 14)):
        r = math.radians(ang * spread - 90); L = 300 * s
        x1, y1 = x + L * math.cos(r), y + L * math.sin(r)
        halo(cc, x1, y1, 60 * s, c, 0.6 * a * (0.8 + 0.2 * math.sin(t * 4 + k)))
        cc.drawLine(x, y, x1, y1, stroke(c, 230 * a, 6 * s)); cc.drawLine(x, y, x1, y1, stroke((255, 255, 250), 255 * a, 2 * s))
        cc.drawPath(P((x1 - 10 * s * math.sin(-r), y1), (x1 + 22 * s * math.cos(r), y1 + 22 * s * math.sin(r)), (x1 + 10 * s * math.sin(-r), y1)), skia.Paint(Color=col(c, 255 * a), AntiAlias=True))
        glow(cc, x1, y1, 5 * s, (255, 255, 240), a)
def army(cc, x0, x1, y, s, n, rgb, t, a=1.0, flip=1.0, seed=0, marks=0.0, hit=0.0):
    """a row of shadow soldiers with spears; marks puts a red target dot on each, hit flares them"""
    if n <= 0 or a <= 0.01: return
    for k in range(n):
        x = lerp(x0, x1, (k + 0.5) / n) + 16 * h01(k, seed); ss = s * (0.9 + 0.2 * h01(k, seed + 3))
        p = dict(torso=4 * flip, neck=6, sh_f=-150, el_f=-10, hand_f="fist", prop="sword", prop_ang=-80, sh_b=-20, el_b=-40, hip_f=-8, kn_f=6, hip_b=8, kn_b=6)
        silhouette(cc, p, x, y - 312 * ss + 120 * ss, ss, t + k, "warrior", flip, col(mix((8, 6, 10), rgb, 0.12), 255 * a), 0)
        hy = y - 600 * ss
        if marks > 0: dot(cc, x, hy, 8 * ss + 2, (255, 60, 50), marks * a); halo(cc, x, hy, 40 * ss, (255, 60, 50), 0.4 * marks * a)
        if hit > 0: halo(cc, x, hy, 120 * ss * hit, (255, 230, 200), (1 - hit) * a)
    cc.drawLine(x0 - 40, y + 2, x1 + 40, y + 2, stroke(rgb, 120 * a, 3))
def head_on_pole(cc, x, y, s, t, a=1.0, look=0.0):
    """the head on the hilltop: dark round, blue rim, two eye glints that turn toward the field"""
    cc.drawLine(x, y + 40 * s, x, y + 300 * s, stroke((20, 14, 20), 255 * a, 10 * s))
    halo(cc, x, y, 160 * s, BR, 0.4 * a)
    cc.drawCircle(x, y, 44 * s, skia.Paint(Color=col((14, 10, 18), 255 * a), AntiAlias=True)); cc.drawCircle(x, y, 44 * s, stroke(BR, 230 * a, 4 * s))
    cc.drawPath(P((x - 46 * s, y - 20 * s), (x, y - 70 * s), (x + 46 * s, y - 20 * s)), skia.Paint(Color=col((14, 10, 18), 255 * a), AntiAlias=True))   # crown
    for dx in (-14, 14): glow(cc, x + (dx + 10 * look) * s, y - 4 * s, 4 * s, (220, 240, 255), a * (0.7 + 0.3 * math.sin(t * 2)))
def bpose(t, draw=0.0, bow=1.0):
    p = dict(torso=-2, neck=-4 + 1.2 * math.sin(t * 0.9), sh_f=-100, el_f=-10, hand_f="fist", sh_b=lerp(-30, -95, draw), el_b=lerp(-40, -130, draw), hand_b="fist",
             hip_f=-14, kn_f=10, hip_b=14, kn_b=8, eye=1.0, brow=0.8, look=(5, -1), flutter=8); return p

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    BX, BS = 520, 1.9

    # ---- l01  Three arrows could end the war in one minute. / So Krishna asked for his head.
    t_three = at("l01", 0); t_min = at("l01", 8); T1b = at("l01", 9); t_kr = at("l01", 10); t_head = at("l01", 14); T2 = at("l02")
    def hook(c, t, V):
        battlefield(c, t, V, sag=0.7); cover(c, V, (6, 6, 20), 0.35)
        with V(1.0) as cc:
            p = bpose(t, 0.0); y = FL - 312 * BS + 130; hero(cc, p, BX, y, BS, t, 1.0, BR)
            hx, hy = ashw(p, BX, y, BS, 1, "hand_f"); u = ramp(t, t_three - 0.2, 0.5) if t >= 0 else 1.0
            three_arrows(cc, hx, hy, 1.0, t, max(0.3, u), 0.0, lerp(0.2, 1.0, max(0.3, u)))
            if t > t_min - 0.1: halo(cc, hx, hy - 200, 400, (200, 230, 255), 0.5 * pulse(t, t_min, 0.05, 0.6))
        with V(1.3) as cc: ash_drift(cc, t, 14, (200, 210, 255), 0.5, 7, 0.6, 0, 1920, 1.2)
    HA = ashw(bpose(0), BX, FL - 312 * BS + 130, BS, 1, "hand_f")
    k0 = (600, 980, 0.95)
    sway = lambda tau: (6 * math.sin(tau * 1.4 + 0.3), 5 * math.sin(tau * 2.0 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_min, (620, 900, 1.12), "inout"), (T1b, (630, 880, 1.16), "lin")], track=sway, amb="amb_battlefield")
    sfx(0.05, "heartbeat", 0.5); sfx(t_three, "shimmer", 0.4); sfx(t_min, "boom_sub", 0.45); sfx(T1b - 0.35, "riser", 0.3, dur=0.35)
    BH = ashw(bpose(0), BX, FL - 312 * BS + 130, BS, 1, "head")
    def asked(c, t, V):
        sky_set(c, t, V, glow_xy=(900, 700)); cover(c, V, (4, 4, 16), 0.4)
        with V(1.0) as cc:
            hero(cc, bpose(t), BX, FL - 312 * BS + 130, BS, t, 1.0, BR)
            u = ramp(t, t_kr, max(0.4, t_head - t_kr), "out"); big_hand(cc, lerp(1500, BH[0] + 260, u), BH[1] + 40, 1.4, 180, t, "open", GOLD)
            if t > t_head: halo(cc, BH[0], BH[1], 300, GOLD, 0.5 * pulse(t, t_head, 0.04, 0.6))
    F.shot("1b asked", T1b, asked, keys(T1b, (T1b, camfor(BH[0], BH[1], 540, 900, 1.2)), *punch(t_head, 1.45, BH[0] + 80, BH[1]), (T2, (BH[0] + 80, BH[1], 1.5), "lin")),
           shake=[(t_head, 30, 0.45)], tin="cut", amb="amb_cosmic")
    sfx(t_kr, "bell_soft", 0.35); sfx(t_head, "drum_low", 0.55); sfx(t_head, "boom_sub", 0.45)

    # ---- l02  Believers say his name was Barbarika, the grandson of Bhima.
    t_name = at("l02", 5); t_bh = at("l02", 9); T3 = at("l03")
    def walkin(c, t, V):
        moor(c, t, V, moon=(700, 640, 260), wind=1.0)
        with V(1.0) as cc:
            p = dict(walk((t - T2) * 0.8, 0.8)); p.update(neck=-4, eye=1.0, brow=0.6, look=(4, -1), hand_f="fist", flutter=8)
            x = lerp(120, 620, ramp(t, T2, T3 - T2 + 0.6, "lin")); y = FL - 312 * 1.6 + walk_bob((t - T2) * 0.8, 0.8) * 1.6
            hero(cc, p, x, y, 1.6, t, 1.0, BR)
            hx, hy = ashw(p, x, y, 1.6, 1, "chest"); three_arrows(cc, hx - 60, hy + 60, 0.6, t, 0.7, 0.0, 0.5)
            if t > t_name: halo(cc, x, y - 200, 340, BR, 0.4 * ramp(t, t_name, 0.5))
            if t > t_bh: halo(cc, 980, 900, 500, (255, 170, 110), 0.3 * ramp(t, t_bh, 0.6))
    F.shot("2 walk", T2, walkin, keys(T2, (T2, (420, 1000, 1.0)), (t_name, (520, 980, 1.1), "inout"), (T3, (600, 960, 1.12), "lin")), tin="dip", amb="amb_night")
    sfx(T2 + 0.2, "footstep_dirt", 0.35); sfx(T2 + 0.9, "footstep_dirt", 0.3); sfx(t_name, "chime_cloud", 0.35)

    # ---- l03  He came to Kurukshetra with one vow: / fight for the losing side.
    t_kur = at("l03", 3); t_vow = at("l03", 6); t_lose = at("l03", 10); T4 = at("l04")
    def vow(c, t, V):
        battlefield(c, t, V, sag=0.8)
        with V(1.0) as cc:
            d = ramp(t, t_lose, 0.5)
            army(cc, -120, 480, FL + 80, 0.7, 7, ARMY_A, t, 1.0 - 0.45 * d, 1.0, 1)
            army(cc, 600, 1200, FL + 80, 0.7, 7, ARMY_B, t, 1.0, -1.0, 5)
            if d > 0: halo(cc, 180, FL - 200, 500, (255, 60, 50), 0.35 * d)
            fill(cc, P((300, FL + 60), (540, FL - 210), (780, FL + 60)), col((14, 10, 16))); cc.drawLine(330, FL + 30, 540, FL - 210, stroke(BR, 90, 3))
            x, y = 540, FL - 210 - 312 * 0.9; hero(cc, bpose(t), x, y, 0.9, t, 1.0, BR)
            if t > t_vow: halo(cc, x, y - 150, 260, BR, 0.5 * pulse(t, t_vow, 0.05, 0.8))
    F.shot("3 vow", T3, vow, keys(T3, (T3, (540, 1100, 0.85)), (t_vow, (540, 1050, 0.95), "inout"), (t_lose, (300, 1200, 1.05), "inout"), (T4, (280, 1220, 1.08), "lin")), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(t_kur, "drum_low", 0.4); sfx(t_vow, "bell_soft", 0.35); sfx(t_lose, "whoosh_deep", 0.35)

    # ---- l04  His first arrow marked every target. / The next one destroyed them all.
    t_mark = at("l04", 3); T4b = at("l04", 6); t_dest = at("l04", 9); T5 = at("l05")
    def marked(c, t, V):
        battlefield(c, t, V, sag=0.6)
        with V(1.0) as cc:
            m = ramp(t, t_mark - 0.1, 0.5)
            army(cc, -200, 1280, FL + 60, 0.75, 11, ARMY_B, t, 1.0, -1.0, 2, m)
            u = ramp(t, T4 + 0.1, max(0.4, t_mark - T4), "lin"); streak(cc, t, lerp(-200, 1400, u), lerp(700, 600, u), 0, 700, 1.0 if u < 1 else 0.0)
    F.shot("4 marked", T4, marked, keys(T4, (T4, (540, 1000, 0.9)), (t_mark, (540, 900, 1.0), "inout"), (T4b, (540, 900, 1.02), "lin")), tin="cut", amb="amb_battlefield")
    sfx(T4 + 0.1, "arrow_fly", 0.45); sfx(t_mark, "shimmer", 0.4)
    def destroyed(c, t, V):
        battlefield(c, t, V, sag=0.6); cover(c, V, (60, 0, 0), 0.25 * ramp(t, t_dest, 0.3))
        with V(1.0) as cc:
            h = ramp(t, t_dest, 0.7) if t > t_dest else 0.0
            army(cc, -200, 1280, FL + 60, 0.75, 11, ARMY_B, t, 1.0 - h, -1.0, 2, 1.0 - h, h)
            u = ramp(t, T4b + 0.1, max(0.3, t_dest - T4b - 0.1), "lin"); streak(cc, t, lerp(1400, -200, u), lerp(600, 700, u), 180, 900, 1.0 if u < 1 else 0.0)
    F.shot("4b destroyed", T4b, destroyed, keys(T4b, (T4b, (540, 900, 1.05)), *punch(t_dest, 1.2, 540, 950), (T5, (540, 950, 1.25), "lin")),
           shake=[(t_dest, 34, 0.5)], flash=(t_dest, (255, 230, 210)), tin=("whip", -1, 0), amb="amb_battlefield")
    sfx(T4b + 0.1, "arrow_fly", 0.5); sfx(t_dest, "boom_sub", 0.55); sfx(t_dest, "drum_low", 0.5)

    # ---- l05  But the vow was a trap.
    t_trap = at("l05", 5); T6 = at("l06")
    def trap(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (8, 8, 22)), (1, (30, 10, 20))], y0=0, y1=1920)
        with V(1.0) as cc:
            r = ramp(t, t_trap - 0.1, 0.4); three_arrows(cc, 540, 1250, 1.6, t, 1.0, r, 1.0)
            for k in range(3): halo(cc, 540, 1250 - 200 * k, 200, (255, 60, 50), 0.3 * r)
    F.shot("5 trap", T5, trap, keys(T5, (T5, (540, 1000, 1.0)), *punch(t_trap, 1.25, 540, 900), (T6, (540, 900, 1.3), "lin")), shake=[(t_trap, 24, 0.4)], tin="dip", amb="amb_cosmic")
    sfx(t_trap, "drum_low", 0.55); sfx(t_trap, "boom_sub", 0.4)

    # ---- l06  Whichever side he joined would start losing. / So he would switch. / And switch again.
    t_join = at("l06", 3); t_ls = at("l06", 6); t_sw = at("l06", 10); t_sw2 = at("l06", 12); T7 = at("l07")
    def switch(c, t, V):
        battlefield(c, t, V, sag=0.9)
        with V(1.0) as cc:
            side = 0 if t < t_sw else (1 if t < t_sw2 else 0)
            na = 9 - (2 if t > t_ls else 0) - (2 if t > t_sw2 + 0.3 else 0); nb = 9 - (3 if t > t_sw + 0.3 else 0)
            army(cc, -150, 470, FL + 80, 0.7, max(2, na - (3 if side == 0 and t > t_ls else 0)), ARMY_A, t, 1.0, 1.0, 1)
            army(cc, 610, 1230, FL + 80, 0.7, max(2, nb - (3 if side == 1 else 0)), ARMY_B, t, 1.0, -1.0, 5)
            x = 260 if side == 0 else 820
            for mx in (260, 820): fill(cc, P((mx - 240, FL + 80), (mx, FL - 120), (mx + 240, FL + 80)), col((14, 10, 16)))
            hero(cc, bpose(t, 0.6), x, FL - 120 - 312 * 1.0, 1.0, t, 1.0 if side == 0 else -1.0, BR)
            for ts in (t_sw, t_sw2):
                if ts < t < ts + 0.5: streak(cc, t, lerp(260, 820, ramp(t, ts, 0.3)) if ts == t_sw else lerp(820, 260, ramp(t, ts, 0.3)), FL - 600, 0 if ts == t_sw else 180, 500, 1.0 - ramp(t, ts + 0.3, 0.2))
    F.shot("6 switch", T6, switch, keys(T6, (T6, (300, 1150, 1.0)), (t_sw, (540, 1150, 0.85), "inout"), (t_sw2, (760, 1150, 0.9), "inout"), (T7, (400, 1150, 0.92), "inout")),
           shake=[(t_sw, 16, 0.3), (t_sw2, 16, 0.3)], tin="cut", amb="amb_battlefield")
    sfx(t_join, "drum_low", 0.35); sfx(t_sw, "whoosh_deep", 0.45); sfx(t_sw2, "whoosh_deep", 0.45)

    # ---- l07  Until nobody was left but him.
    t_nob = at("l07", 1); t_him = at("l07", 5); T8 = at("l08")
    def alone(c, t, V):
        battlefield(c, t, V, t_crow=t_nob, sag=1.0); cover(c, V, (20, 6, 10), 0.3)
        with V(1.0) as cc:
            hero(cc, bpose(t), 540, FL - 312 * 1.1 + 60, 1.1, t, 1.0, BR)
            if t > t_him: halo(cc, 540, FL - 500, 400, BR, 0.4 * ramp(t, t_him, 0.5))
    F.shot("7 alone", T7, alone, keys(T7, (T7, (540, 900, 0.75)), (T8, (540, 1050, 1.0), "inout")), tin="dip", amb="amb_night")
    sfx(t_nob, "wind_gust", 0.45); sfx(t_him, "bell_soft", 0.3)

    # ---- l08  So a brahmin stopped him on the road and asked for a gift.
    t_br = at("l08", 2); t_stop = at("l08", 3); t_gift = at("l08", 12); T9 = at("l09")
    PX, PS = 840, 1.45
    def road(c, t, V):
        riverbank(c, t, V, wind=0.8, low=False, fg=False)
        with V(1.0) as cc:
            u = ramp(t, T8, max(0.5, t_stop - T8), "out"); p = dict(walk((t - T8) * 0.8, 0.7 * (1 - u))); p.update(neck=-4, eye=1.0, brow=0.4, look=(4, -1), hand_f="fist")
            hero(cc, p, lerp(-40, 250, u), FL - 312 * 1.6, 1.6, t, 1.0, BR)
            priest(cc, PX, FL - 312 * PS, PS, t, -1.0, (255, 226, 170), 1.0, ramp(t, t_gift - 0.3, 0.5))
            halo(cc, PX, FL - 312 * PS - 300, 300, GOLD, 0.25 + 0.15 * math.sin(t * 2))
    F.shot("8 road", T8, road, keys(T8, (T8, (480, 1050, 1.0)), (t_br, (600, 1000, 1.05), "inout"), (t_gift, (640, 950, 1.15), "inout"), (T9, (640, 950, 1.18), "lin")), tin="dip", amb="amb_forest")
    sfx(t_stop, "footstep_dirt", 0.4); sfx(t_gift, "chime_cloud", 0.4)

    # ---- l09  His head.
    t_hd = at("l09", 1); T10 = at("l10")
    def hishead(c, t, V):
        riverbank(c, t, V, wind=0.8, storm=0.5, fg=False); cover(c, V, (4, 4, 16), 0.3)
        with V(1.0) as cc:
            priest(cc, PX, FL - 312 * PS, PS, t, -1.0, (255, 226, 170), 1.0, 1.0)
            halo(cc, PX, FL - 312 * PS - 300, 420, GOLD, 0.5 * ramp(t, t_hd, 0.4))
    PH = (PX - 120 * PS, FL - 312 * PS - 160 * PS)
    F.shot("9 head", T9, hishead, keys(T9, (T9, (PH[0], PH[1], 1.3)), *punch(t_hd, 1.6, PH[0], PH[1]), (T10, (PH[0], PH[1], 1.65), "lin")), shake=[(t_hd, 26, 0.4)], tin="cut", amb="amb_cosmic")
    sfx(t_hd, "drum_low", 0.6); sfx(t_hd, "boom_sub", 0.45)

    # ---- l10  He gave it. / His one wish was to watch the war.
    t_gave = at("l10", 1); T10b = at("l10", 3); t_watch = at("l10", 8); T11 = at("l11")
    def gave(c, t, V):
        moor(c, t, V, moon=(540, 700, 300), wind=0.6, dark=0.3)
        with V(1.0) as cc:
            q = dict(KNEEL); q.update(neck=lerp(10, 50, ramp(t, T10, 0.6)), sh_f=-20, el_f=-30, hand_f="open", sh_b=-20, el_b=-30, eye=0.3, look=(3, 3))
            hero(cc, q, 540, FL - 312 * 1.6 + 150 * 1.6, 1.6, t, 1.0, BR)
        if t > t_gave: cover(c, V, (230, 236, 255), 0.9 * pulse(t, t_gave, 0.05, 0.5))
    F.shot("10 gave", T10, gave, keys(T10, (T10, (540, 1050, 1.1)), (T10b, (540, 1000, 1.2), "inout")), tin="dip", amb="amb_night")
    sfx(T10, "cloth_rustle", 0.35); sfx(t_gave, "swish_long", 0.45); sfx(t_gave + 0.05, "boom_sub", 0.4)
    def wish(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 900))
        with V(1.0) as cc:
            u = ramp(t, T10b, max(0.6, t_watch - T10b)); head_on_pole(cc, 540, lerp(1500, 900, u), 1.5, t, 1.0, ramp(t, t_watch, 0.5))
            if t > t_watch: halo(cc, 540, 900, 500, BR, 0.4 * pulse(t, t_watch, 0.05, 0.8))
    F.shot("10b wish", T10b, wish, keys(T10b, (T10b, (540, 1200, 1.0)), (t_watch, (540, 950, 1.15), "inout"), (T11, (540, 930, 1.2), "lin")), tin=("whip", 0, 1), amb="amb_cosmic")
    sfx(T10b, "riser", 0.35, dur=0.6); sfx(t_watch, "shimmer", 0.45)

    # ---- l11  From a hilltop, the head saw eighteen days. / It saw only one thing killing everyone: / Krishna's discus.
    t_hill = at("l11", 2); t_18 = at("l11", 6); T11b = at("l11", 8); t_kill = at("l11", 13); t_disc = at("l11", 15); T12 = at("l12")
    def hill(c, t, V):
        battlefield(c, t, V, sag=0.8)
        with V(1.0) as cc:
            fill(cc, P((-200, 1100), (200, 700), (560, 1100)), col((14, 10, 16))); cc.drawPath(P((-200, 1100), (200, 700), (560, 1100)), stroke(BR, 120, 3))
            head_on_pole(cc, 200, 600, 0.9, t, 1.0, 1.0)
            army(cc, 400, 900, FL + 40, 0.4, 7, ARMY_A, t, 0.9, 1.0, 3); army(cc, 800, 1300, FL + 40, 0.4, 7, ARMY_B, t, 0.9, -1.0, 6)
            d = ramp(t, t_18 - 0.2, 0.8); sun_disc(cc, lerp(600, 1100, d), lerp(700, 500, d), 70, t, 0.6, SUNG)
    F.shot("11 hill", T11, hill, keys(T11, (T11, (300, 900, 1.2)), (t_18, (600, 1050, 0.85), "inout"), (T11b, (700, 1100, 0.85), "lin")), tin="dip", amb="amb_battlefield")
    sfx(t_hill, "wind_gust", 0.4); sfx(t_18, "drum_low", 0.4)
    def sawdisc(c, t, V):
        battlefield(c, t, V, sag=0.9); cover(c, V, (6, 4, 14), 0.4)
        with V(1.0) as cc:
            dv = ramp(t, t_disc - 0.3, 0.5); h = ramp(t, t_kill, 1.2)
            army(cc, -150, 520, FL + 60, 0.75, 6, ARMY_A, t, 1.0 - 0.6 * h, 1.0, 3, 0, h * dv)
            army(cc, 560, 1250, FL + 60, 0.75, 6, ARMY_B, t, 1.0 - 0.6 * h, -1.0, 6, 0, h * dv)
            ang = t * 2.2; discus(cc, 540 + 380 * math.cos(ang) * dv, 900 + 140 * math.sin(ang) * dv, lerp(20, 90, dv), t, 1.0, max(0.15, dv), 0.5 * pulse(t, t_disc, 0.05, 0.6))
    F.shot("11b discus", T11b, sawdisc, keys(T11b, (T11b, (540, 1000, 0.9)), (t_kill, (540, 980, 1.0), "inout"), *punch(t_disc, 1.15, 540, 920), (T12, (540, 920, 1.2), "lin")),
           shake=[(t_disc, 26, 0.45)], flash=(t_disc, (255, 236, 200)), tin="cut", amb="amb_battlefield")
    sfx(t_kill, "swish_long", 0.4); sfx(t_disc, "boom_sub", 0.5); sfx(t_disc, "shimmer", 0.5)

    # ---- l12  Krishna says: I am Time, the destroyer of worlds.
    t_time = at("l12", 4); t_wd = at("l12", 8); T13 = at("l13"); KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_time - 0.2, 0.6); discus(cc, KRX - 40, 620, 150 * (0.6 + 0.4 * g), t, 0.25, 0.5 + 0.4 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("12 krishna", T12, krishna, keys(T12, (T12, (600, 900, 1.15)), (t_time, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_time, "chime_cloud", 0.4); sfx(t_wd, "drum_low", 0.4)

    # ---- l13  loop: replay the hook at t - D
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (560, 960, 0.92)), (D - 1.0, (560, 920, 1.0), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_battlefield")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

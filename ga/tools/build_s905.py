#!/usr/bin/env python3
"""s905 - "He knew how to get in. Nobody taught him how to get out." (Abhimanyu and the Chakravyuha) on the s903 kit.
Reuses every puppet, set and prop of build_s903 (imported, not copied). New here: the Chakravyuha seen from above (rings of
soldiers that turn against each other, a gate that opens and shuts), the boy who becomes a streak of light, the spiral 'secret'.
Every cut and action is a word lookup, so a voiced timeline.json re-times the film with no code change.
run:  .venv/bin/python tools/build_s905.py episodes/s905 [--stills auto] [--check] [--contact] [--fps 30]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s903 import *          # noqa: F401,F403  (p25 kit, s903 puppets, sets and props)
from build_s903 import contact

GOLD = (255, 206, 120); BLOOD = (255, 60, 40); DUSK = (255, 170, 110)
ST = "young"                                   # Abhimanyu: the young body, no jewel
def boy(cc, pose, x, y, s, t, flip=1.0, rim=GOLD, light=(4, -3), ink=None, rw=4.4):
    p = dict(pose); p.setdefault("jewel", 0.0); p.setdefault("prop", None); p.setdefault("hand_b", "open"); ash(cc, p, x, y, s, t, ST, flip, rim, light, ink=ink, rw=rw)

# ------------------------------------------------------------------ the Chakravyuha from above
RINGS = (230, 410, 600, 800)                   # radius of each ring, inner to outer
GATE = math.pi / 2                             # the gap faces the bottom of the screen
def vyuha_ground(c, t, V, red=0.0):
    with V(0.0) as cc:
        gradient_rect(cc, W, H, [(0, mix((40, 24, 26), (70, 14, 16), red)), (0.5, mix((92, 52, 40), (130, 30, 26), red)), (1, mix((36, 20, 22), (60, 10, 12), red))], y0=0, y1=1920)
    with V(0.5) as cc:
        for k in range(26):                     # dust drifting across the field
            x = (h01(k, 7) * 2200 + t * (60 + 40 * h01(k, 9))) % 2200 - 560; y = h01(k, 11) * 2400 - 240
            cc.drawCircle(x, y, 60 + 90 * h01(k, 13), skia.Paint(Color=col((255, 190, 140), 18), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
def soldier_top(cc, x, y, ang, s, rim, a=1.0, hot=0.0):
    """one soldier seen from above: shield disc, helmet dot, a spear pointing outward"""
    ca, sa = math.cos(ang), math.sin(ang)
    cc.drawLine(x - ca * 10 * s, y - sa * 10 * s, x + ca * 46 * s, y + sa * 46 * s, stroke(mix((60, 40, 40), rim, 0.5), 220 * a, 3.2 * s))
    cc.drawCircle(x, y, 17 * s, skia.Paint(Color=col(mix((26, 14, 18), (120, 30, 24), hot), 255 * a), AntiAlias=True))
    cc.drawCircle(x, y, 17 * s, stroke(rim, 200 * a, 2.6 * s)); cc.drawCircle(x - ca * 3 * s, y - sa * 3 * s, 6 * s, skia.Paint(Color=col(rim, 160 * a), AntiAlias=True))
def vyuha(c, t, V, show=(1, 1, 1, 1), gap=1.0, red=0.0, hot=(0, 0, 0, 0), cx=540, cy=960, spin=1.0):
    """show[i] 0..1 grows ring i in; gap 0..1 opens the gate; hot[i] flashes ring i (a breach)"""
    vyuha_ground(c, t, V, red)
    with V(1.0) as cc:
        halo(cc, cx, cy, 980, mix((255, 160, 90), BLOOD, red), 0.22 + 0.2 * red)
        for i, R in enumerate(RINGS):
            u = show[i]
            if u <= 0: continue
            e = E(clamp(u), "back"); n = int(2 * math.pi * R / 54); w = (0.16 if i % 2 == 0 else -0.12) * spin
            half = 0.22 * gap + 0.02
            for k in range(n):
                a = 2 * math.pi * k / n + w * t; d = math.atan2(math.sin(a - GATE), math.cos(a - GATE))
                if abs(d) < half: continue
                rr = R * (0.6 + 0.4 * e); x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
                soldier_top(cc, x, y, a, 1.0 + 0.1 * i, mix(DUSK, BLOOD, max(red, hot[i])), min(1.0, u * 1.4), hot[i])
            if hot[i] > 0: cc.drawCircle(cx, cy, R, stroke((255, 230, 190), 200 * hot[i], 10 + 30 * hot[i]))
        # the centre: an empty sand circle (where he will be trapped)
        cc.drawCircle(cx, cy, 120, stroke(mix(DUSK, BLOOD, red), 120, 3))
def runner_top(cc, x, y, t, a=1.0, trail=(0, 1)):
    """the boy from above: a hot point of light with a tail"""
    halo(cc, x, y, 170, GOLD, 0.7 * a); glow(cc, x, y, 16, (255, 246, 220), a)
    cc.drawLine(x, y, x + trail[0] * 220, y + trail[1] * 220, stroke((255, 220, 150), 150 * a, 10))

# ------------------------------------------------------------------ the secret: a glowing spiral (the way in), drawn as it is told
def spiral(cc, x, y, R, u, t, rgb=GOLD, a=1.0, turns=3.2, w=6, broken=None):
    """u 0..1 = how much is drawn, from outside in; broken: draw only up to this fraction and fray the end"""
    n = 160; pts = []
    for k in range(int(n * u) + 1):
        f = k / n; ang = f * turns * 2 * math.pi + 0.3 * t; r = R * (1 - 0.9 * f)
        pts.append((x + r * math.cos(ang), y + r * math.sin(ang)))
    if len(pts) < 2: return
    pa = skia.Path(); pa.moveTo(*pts[0])
    for p in pts[1:]: pa.lineTo(*p)
    cc.drawPath(pa, skia.Paint(Color=col(rgb, 90 * a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w * 4, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14), BlendMode=skia.BlendMode.kPlus))
    cc.drawPath(pa, stroke(mix(rgb, (255, 255, 255), 0.5), 240 * a, w))
    hx, hy = pts[-1]; glow(cc, hx, hy, 8, (255, 250, 230), a)

UTT = dict(WOMAN, torso=-4, hip_f=-6, hip_b=6, hand_f="open", hand_b="open")
def mother_pose(t, sleep=0.0):
    p = dict(UTT); p.update(neck=lerp(-4, 34, sleep) + 1.5 * math.sin(t * 0.8), eye=lerp(1.0, 0.06, sleep), brow=lerp(0.2, -0.5, sleep), look=(3, 2), smile=0.3 * (1 - sleep))
    ik(p, "f", 64, -70); ik(p, "b", 52, -40); return p
def womb_at(x, y, s): return at_world(x, y, s * 0.92, 1.0, (40, -86))

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]

    # ---- l01  He knew how to get in. / Nobody taught him how to get out.
    T1b = at("l01", 6); T2 = at("l02"); t_in = at("l01", 5); t_out = at("l01", 12)
    HX, HY, HS = 430, 1820, 3.3
    def hook_pose(tau):
        k = math.sin(tau * 0.9); hit = ramp(tau, t_in - 0.05, 0.2, "back") if tau >= 0 else 0.0
        return dict(torso=14, neck=-8 + 1.5 * k - 4 * hit, eye=1.0 + 0.2 * hit, look=(2 + 5 * hit, -1), catch=1.0, catchc=(255, 200, 120), catch_r=2.6,
                    brow=0.2 + 0.8 * hit, sh_f=-24, el_f=-36, hand_f="fist", sh_b=10, flutter=12, trail=10 + 4 * math.sin(tau * 2.1), strands=1.0, jewel=0.0)
    def spears_far(cc, t):
        for k in range(40):                     # the wall of spears on the horizon behind him
            x = -600 + k * 62 + 20 * h01(k, 3); hgt = 300 + 160 * h01(k, 5)
            cc.drawLine(x, 1500, x + 6 * math.sin(t * 0.7 + k), 1500 - hgt, stroke((30, 12, 16), 255, 7))
            fill(cc, P((x - 10, 1500 - hgt), (x + 10, 1500 - hgt), (x, 1500 - hgt - 40)), col((30, 12, 16)))
    def hook(c, t, V):
        battlefield(c, t, V, sag=1.0, fg=False)
        with V(0.6) as cc: spears_far(cc, t)
        with V(1.0) as cc:
            halo(cc, 900, 700, 900, (255, 120, 70), 0.35)
            boy(cc, hook_pose(t), HX, HY, HS, t, 1.0, (255, 214, 160), (5, -3), ink=col((44, 22, 26)), rw=6.0)
        with V(1.3) as cc: ash_drift(cc, t, 18, (255, 170, 110), 1.2, 7, 0.9, 0, 1920, 1.6)
    EYE = ashw(hook_pose(0), HX, HY, HS, 1, "eye"); ES = (600, 760)
    hand = lambda tau: (8 * math.sin(tau * 1.7 + 0.4) + 4 * math.sin(tau * 3.1), 6 * math.sin(tau * 2.1 + 1.1) + 3 * math.sin(tau * 3.7))
    k0 = camfor(EYE[0], EYE[1], *ES, 1.25)
    F.shot("1 hook", 0, hook, [(0, k0), (t_in, camfor(EYE[0], EYE[1], *ES, 1.45), "inout"), (T1b, camfor(EYE[0], EYE[1], *ES, 2.4), "in")], track=hand, amb="amb_night")
    sfx(0.05, "heartbeat", 0.5); sfx(t_in, "drum_low", 0.4); sfx(T1b - 0.35, "riser", 0.3, dur=0.35)
    # from above: a point of light slips in through the gate... and the gate shuts on "out"
    def inout(c, t, V):
        u = ramp(t, T1b, max(0.4, t_out - T1b - 0.3), "inout"); y = lerp(1780, 980, u)
        g = 1 - ramp(t, t_out - 0.1, 0.3, "in")
        vyuha(c, t, V, gap=g, red=0.6 * ramp(t, t_out, 0.4), hot=(0, 0, 0, pulse(t, t_out, 0.05, 0.5)))
        with V(1.0) as cc: runner_top(cc, 540, y, t)
    F.shot("1b in-out", T1b, inout, keys(T1b, (T1b, (540, 1250, 1.25)), (t_out, (540, 1000, 0.82), "inout"), (T2, (540, 980, 0.76), "lin")), tin="dip",
           shake=[(t_out, 30, 0.5)], amb="amb_battlefield")
    sfx(T1b, "whoosh_deep", 0.4); sfx(t_out, "boom_sub", 0.5); sfx(t_out + 0.02, "drum_low", 0.5)

    # ---- l02  He was sixteen. / Arjuna's son, Abhimanyu.
    T3 = at("l02", 3); T4 = at("l03"); t_16 = at("l02", 2); t_name = at("l02", 5)
    CS = 0.9
    def ride(c, t, V):
        battlefield(c, t, V, sag=0.4)
        with V(1.0) as cc:
            ph = t * 2.2; x = 150
            for k, dx in enumerate((640, 700)): horse(cc, x + dx * CS, FL - 170 * CS + 6 * math.sin(2 * math.pi * (ph + 0.3 * k)), 0.9 * CS, t, ph + 0.3 * k, (255, 200, 140))
            chariot(cc, x, t, CS, (255, 200, 140), spin=t * 3)
            p = dict(torso=-6, neck=-4, sh_f=-150, el_f=-20, hand_f="fist", prop="sword", prop_ang=-80, sh_b=-30, el_b=-40, hand_b="fist", hip_f=-10, kn_f=10, hip_b=10, kn_b=6,
                     brow=0.6, eye=1.0, look=(4, -2), flutter=16, trail=18)
            boy(cc, p, x - 30, FL - 260 * CS - 90 * CS - 312 * CS * 0.95 + 4 * math.sin(t * 9), CS * 0.95, t, 1.0, (255, 210, 150))
        with V(1.3) as cc: ash_drift(cc, t, 14, (255, 190, 140), 2.0, 5, 0.6, 600, 1900, 1.2)
    F.shot("2 sixteen", T2, ride, keys(T2, (T2, (560, 1180, 1.0)), *punch(t_16, 1.16, 560, 1140), (T3, (600, 1120, 1.2), "lin")), track=lambda t: (40 * (t - T2), 0), amb="amb_battlefield")
    for k in range(int((T3 - T2) * 4)): sfx(T2 + k / 4, "footstep_dirt", 0.22)
    sfx(t_16, "drum_low", 0.35)
    def name_pose(t):
        u = ramp(t, t_name - 0.1, 0.4); return dict(torso=8, neck=lerp(12, -6, u) + 1.2 * math.sin(t), eye=lerp(0.8, 1.15, u), brow=lerp(-0.2, 0.5, u), look=(lerp(-2, 4, u), lerp(4, -1, u)),
                                               smile=0.35 * u, sh_f=-20, el_f=-30, hand_f="fist", flutter=10, trail=12, catch=u, catchc=(255, 230, 170))
    NX, NS = 520, 2.5
    def name(c, t, V):
        dawn_camp(c, t, V)
        with V(1.0) as cc:
            halo(cc, 760, 860, 700, GOLD, 0.25 + 0.35 * ramp(t, t_name, 0.4))
            boy(cc, name_pose(t), NX, FL - 312 * NS + 380, NS, t, 1.0, (255, 220, 160), (5, -3))
    NE = ashw(name_pose(T4), NX, FL - 312 * NS + 380, NS, 1, "eye")
    F.shot("3 abhimanyu", T3, name, keys(T3, (T3, camfor(NE[0], NE[1], 560, 820, 1.0)), (t_name, camfor(NE[0], NE[1], 560, 800, 1.12), "inout"), (T4, camfor(NE[0], NE[1], 560, 790, 1.2), "lin")), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(T3, "swish_long", 0.35); sfx(t_name, "bloom_pad", 0.35); sfx(t_name, "glint", 0.3)

    # ---- l03  On the thirteenth day, / Drona built a trap.
    t_drona = at("l03", 4); t_trap = at("l03", 7); T5 = at("l04")
    SPX, SPY = 560, 1050
    def sand(c, t, V):
        vyuha_ground(c, t, V, red=0.5 * ramp(t, t_trap, 0.3))
        with V(1.0) as cc:
            u = ramp(t, t_drona - 0.3, max(0.4, t_trap - t_drona + 0.2), "inout"); r = 0.0 + pulse(t, t_trap, 0.05, 0.6)
            spiral(cc, SPX, SPY, 360, u, 0.0, mix(GOLD, BLOOD, ramp(t, t_trap, 0.2)), 1.0, 3.0, 7)
            f = 160 * 3.0 * u; ang = (u * 3.0 * 2 * math.pi); rr = 360 * (1 - 0.9 * u); fx, fy = SPX + rr * math.cos(ang), SPY + rr * math.sin(ang)
            big_hand(cc, fx + 40, fy - 10, 1.25, -150 + 8 * math.sin(t * 2), t, "pinch", (255, 200, 150), 0.0, (4, -3))
            if r > 0: halo(cc, SPX, SPY, 500 * r, BLOOD, 0.6 * r)
    F.shot("4 trap", T4, sand, keys(T4, (T4, (560, 1040, 1.3)), (t_trap, (560, 1050, 1.06), "inout"), (T5, (560, 1050, 1.0), "lin")), shake=[(t_trap, 22, 0.4)], tin="dip", amb="amb_battlefield")
    sfx(t_drona, "swish_soft", 0.4, dur=max(0.4, t_trap - t_drona)); sfx(t_trap, "boom_sub", 0.45)

    # ---- l04  Soldiers in rings. / Ring inside ring inside ring.
    tr = [at("l04", 2), at("l04", 3), at("l04", 5), at("l04", 7)]; T6 = at("l05")
    def rings(c, t, V):
        vyuha(c, t, V, show=tuple(ramp(t, tr[i] - 0.1, 0.35) for i in range(4)), gap=0.0, hot=tuple(pulse(t, tr[i], 0.04, 0.35) * 0.6 for i in range(4)))
    zs = (2.2, 1.5, 1.05, 0.78)
    ks = [(T5, (540, 960, 2.5))] + [k for i in range(4) for k in [(tr[i] - 0.05, (540, 960, zs[i] * 1.06), "inout"), (tr[i] + 0.2, (540, 960, zs[i]), "out")]] + [(T6, (540, 960, 0.72), "lin")]
    F.shot("5 rings", T5, rings, keys(T5, *ks), shake=[(x, 12, 0.25) for x in tr], amb="amb_battlefield")
    for x in tr: sfx(x, "drum_low", 0.38); sfx(x + 0.02, "glint", 0.3)

    # ---- l05  Only Arjuna could break it. / And Arjuna was far away.
    T6b = at("l05", 5); T7 = at("l06"); t_far = at("l05", 8)
    def arjuna_pose(t): return dict(torso=-4, neck=-6, sh_f=-110, el_f=-60, hand_f="fist", prop="sword", prop_ang=-120, sh_b=-80, el_b=-10, hand_b="open", hip_f=-14, kn_f=14, hip_b=12, kn_b=6, eye=1.0, brow=0.5, look=(4, 0), flutter=10)
    def only(c, t, V):
        vyuha(c, t, V, gap=0.0, spin=0.6)
        with V(1.0) as cc:                  # Arjuna's shadow falls across the rings, then pulls away
            a = 1 - ramp(t, T6b - 0.3, 0.4); silhouette(cc, arjuna_pose(t), 540, 300, 3.4, t, "warrior", 1.0, col((8, 2, 4), 150 * a), 10)
    F.shot("6 only arjuna", T6, only, keys(T6, (T6, (540, 960, 0.9)), (T6b, (540, 1000, 1.05), "inout")), amb="amb_battlefield")
    sfx(T6, "cloth_rustle", 0.3)
    AX = 760
    def far(c, t, V):
        riverbank(c, t, V, wind=1.0, dust=0.6, fg=True)
        with V(1.0) as cc:
            s = 0.3; p = dict(walk(t * 0.6, 0.5)); p.update(arjuna_pose(t)); p.pop("prop_ang", None); p.update(prop="sword", prop_ang=-60)
            person(cc, p, AX, FL - 312 * s, s, t, -1.0, (220, 220, 255), (-4, -3), None)
    F.shot("7 far away", T6b, far, keys(T6b, (T6b, camfor(AX, FL - 60, 540, 1100, 3.0)), (t_far, camfor(AX, FL - 60, 540, 1100, 1.2), "inout"), (T7, camfor(AX, FL - 60, 540, 1200, 0.8), "lin")), tin=("whip", -1, 0), amb="amb_battlefield")
    sfx(t_far, "whoosh_deep", 0.35); sfx(t_far + 0.2, "wind_gust", 0.3)

    # ---- l06  Believers say Abhimanyu heard the secret in his mother's womb...
    T8 = at("l07"); t_secret = at("l06", 5); t_womb = at("l06", 9)
    MX, MS = 600, 1.6
    def mother(c, t, V, sleep=0.0, stream=1.0, cut=None, lamp_out=None):
        room(c, t, V, flash=0.0, gold=0.4 * (1 - sleep))
        with V(1.0) as cc:
            p = mother_pose(t, sleep); y = FL - 312 * MS
            diya(cc, 180, FL - 260, 1.3, t, 1.0, 3, lamp_out)
            person(cc, p, MX, y, MS, t, 1.0, mix((255, 210, 160), (180, 190, 230), sleep), (4, -3), veil, 0.92)
            wx, wy = womb_at(MX, y, MS)
            halo(cc, wx, wy, 150 * (1 - 0.6 * sleep), (255, 190, 120), 0.6); glow(cc, wx, wy, 10, (255, 236, 200), 1 - 0.5 * sleep)
            # the secret streams in as a spiral of light from the lamp side
            u = stream if cut is None else min(stream, cut)
            spiral(cc, wx, wy, 300, u, t, GOLD, 1.0 - (0.0 if cut is None else ramp(t, T9 - 0.4, 0.4)), 2.4, 5)
    T9 = at("l08")
    def heard(c, t, V): mother(c, t, V, 0.0, ramp(t, T7 + 0.2, max(0.5, t_womb - T7)))
    WB = womb_at(MX, FL - 312 * MS, MS)
    F.shot("8 womb", T7, heard, keys(T7, (T7, camfor(WB[0], WB[1], 560, 1000, 1.0)), (t_womb, camfor(WB[0], WB[1], 560, 980, 1.3), "inout"), (T8, camfor(WB[0], WB[1], 560, 960, 1.4), "lin")), tin="dip", amb="amb_palace")
    sfx(T7 + 0.1, "bell_soft", 0.3); sfx(t_secret, "chime_cloud", 0.35); sfx(t_womb, "heartbeat", 0.45)

    # ---- l07  but she fell asleep before the way out.
    t_asleep = at("l07", 3); t_wout = at("l07", 7)
    def asleep(c, t, V):
        s = ramp(t, t_asleep - 0.4, 0.7)
        mother(c, t, V, s, 1.0, cut=lerp(1.0, 0.55, ramp(t, T8, 0.05)) if t < t_asleep else 0.55 + 0.0, lamp_out=t_wout)
        with V(0.0) as cc: fill(cc, P((0, 0), (W, 0), (W, H), (0, H)), col((4, 4, 16), 120 * ramp(t, t_wout, 0.4)))
    F.shot("9 asleep", T8, asleep, keys(T8, (T8, camfor(WB[0], WB[1], 560, 960, 1.4)), (t_asleep, camfor(WB[0], WB[1] - 260, 560, 900, 1.25), "inout"), (T9, camfor(WB[0], WB[1] - 200, 560, 900, 1.1), "inout")), amb="amb_palace")
    sfx(t_asleep, "breath_sigh", 0.35); sfx(t_wout, "swish_soft", 0.4); sfx(t_wout + 0.05, "tick", 0.3)

    # ---- l08  He broke through every ring.
    T10 = at("l09"); t_broke = at("l08", 1); t_ring = at("l08", 4)
    cross = [lerp(t_broke, t_ring, k / 3) for k in range(4)]                  # crossing ring 3, 2, 1, 0
    def broke(c, t, V):
        u = clamp((t - t_broke + 0.15) / max(0.3, t_ring - t_broke + 0.15)); y = lerp(1900, 1050, E(u, "inout"))
        hot = [0, 0, 0, 0]
        for k, x in enumerate(cross): hot[3 - k] = pulse(t, x, 0.03, 0.4)
        vyuha(c, t, V, gap=0.0, hot=tuple(hot))
        with V(1.0) as cc: runner_top(cc, 540, y, t)
    F.shot("10 broke", T9, broke, keys(T9, (T9, (540, 1500, 1.1)), (t_ring, (540, 1060, 1.0), "inout"), (T10, (540, 1000, 1.05), "lin")), track=None,
           shake=[(x, 26, 0.3) for x in cross], tin=("whip", 0, 1), amb="amb_battlefield")
    for x in cross: sfx(x, "drum_low", 0.45); sfx(x + 0.01, "boom_sub", 0.25)

    # ---- l09  Then the wall closed behind him.
    T11 = at("l10"); t_closed = at("l09", 3)
    def closed(c, t, V):
        g = 1 - ramp(t, t_closed - 0.15, 0.3, "in"); g = max(g, 0.0)
        vyuha(c, t, V, gap=g * 0.0 + (1 - ramp(t, t_closed - 0.15, 0.3, "in")), red=ramp(t, t_closed, 0.3), hot=(0, 0, 0, pulse(t, t_closed, 0.04, 0.5)))
        with V(1.0) as cc: runner_top(cc, 540, 1000, t, 1.0, (0, 0.3))
    F.shot("11 closed", T10, closed, keys(T10, (T10, (540, 1600, 1.4)), (t_closed, (540, 1500, 1.5), "in"), (t_closed + 0.3, (540, 1150, 0.95), "out"), (T11, (540, 1080, 0.9), "lin")),
           shake=[(t_closed, 34, 0.5)], amb="amb_battlefield")
    sfx(t_closed, "drum_low", 0.5); sfx(t_closed, "boom_sub", 0.5)

    # ---- l10  Six great warriors. / One boy.
    T11b = at("l10", 3); T12 = at("l11"); t_six = [lerp(T11, at("l10", 2) + 0.2, k / 5) for k in range(6)]
    BS = 0.85; GX = [70, 260, 430, 650, 820, 1010]
    def ring_of_six(c, t, V):
        battlefield(c, t, V, sag=1.0, fg=False)
        with V(0.0) as cc: fill(cc, P((0, 0), (W, 0), (W, H), (0, H)), col((120, 0, 0), 60))
        with V(1.0) as cc:
            for k, x in enumerate(GX):
                if t < t_six[k] - 0.05: continue
                u = ramp(t, t_six[k] - 0.05, 0.22, "back"); s = 1.9 * (0.6 + 0.4 * u); fl = 1.0 if x < 540 else -1.0
                p = dict(torso=4 * fl, neck=10, sh_f=-70, el_f=-30, hand_f="fist", prop="sword", prop_ang=40, sh_b=-20, el_b=-30, hip_f=-14, kn_f=10, hip_b=14, kn_b=8, brow=1.0, eye=0.8, teeth=1.0, look=(3, 4))
                silhouette(cc, p, x, FL - 312 * s + 260 - 140 * (1 - u), s, t, "warrior", fl, col((14, 4, 8), 255 * min(1.0, u * 2)), 0)
            p = dict(torso=0, neck=-14, sh_f=-30, el_f=-40, hand_f="fist", prop="sword", prop_ang=-40, sh_b=20, el_b=-20, brow=0.8, eye=1.15, look=(0, -4), flutter=8)
            boy(cc, p, 540, FL - 312 * BS + 40, BS, t, 1.0, (255, 220, 170))
    F.shot("12 six", T11, ring_of_six, keys(T11, (T11, (540, 1150, 0.9)), (T11b, (540, 1100, 1.05), "inout")), shake=[(x, 14, 0.25) for x in t_six], amb="amb_battlefield")
    for x in t_six: sfx(x, "sit_thump", 0.38)
    UX, US = 540, 2.6
    def boy_up(t): return dict(torso=6, neck=-24 + 1.5 * math.sin(t * 1.3), eye=1.2, brow=1.0, look=(2, -5), teeth=0.3, sh_f=-20, el_f=-40, hand_f="fist", flutter=10, trail=12, catch=1.0, catchc=(255, 120, 90))
    def one_boy(c, t, V):
        battlefield(c, t, V, sag=1.0, fg=False)
        with V(0.0) as cc: fill(cc, P((0, 0), (W, 0), (W, H), (0, H)), col((120, 0, 0), 70))
        with V(1.0) as cc: boy(cc, boy_up(t), UX, FL - 312 * US + 420, US, t, 1.0, (255, 200, 160), (4, -3))
    UE = ashw(boy_up(T12), UX, FL - 312 * US + 420, US, 1, "eye")
    F.shot("13 one boy", T11b, one_boy, keys(T11b, (T11b, camfor(UE[0], UE[1], 540, 900, 1.0)), (T12, camfor(UE[0], UE[1], 540, 860, 1.15), "inout")), tin="cut", amb="amb_battlefield")
    sfx(T11b, "heartbeat", 0.5)

    # ---- l11  They cut his bow. / His horses. / His sword.
    t_bow, t_hor, t_swd = at("l11", 3), at("l11", 5), at("l11", 7); T13 = at("l12")
    FX, FS = 520, 1.7
    def fight_pose(t, sword=True):
        b = pulse(t, t_bow, 0.04, 0.4); s = pulse(t, t_swd, 0.04, 0.4)
        return dict(torso=-4 + 10 * b + 10 * s, neck=-6, sh_f=-120 + 40 * b, el_f=-30, hand_f="fist", prop="sword" if (sword and t < t_swd) else None, prop_ang=-100, sh_b=-60 + 30 * b, el_b=-40, hand_b="open",
                    hip_f=-16, kn_f=14, hip_b=14, kn_b=8, brow=1.0, eye=1.1, teeth=0.6, look=(4, -1), flutter=14, trail=16)
    def shards(cc, x, y, t, t0, rgb=(255, 230, 190)):
        if t < t0: return
        u = t - t0
        for k in range(9):
            a = -math.pi / 2 + (h01(k, 17) - 0.5) * 2.6; v = 700 + 500 * h01(k, 19)
            px, py = x + math.cos(a) * v * u, y + math.sin(a) * v * u + 1500 * u * u
            cc.drawLine(px, py, px + 22 * math.cos(a + u * 9), py + 22 * math.sin(a + u * 9), stroke(rgb, 255 * clamp(1 - u / 0.8), 5))
    def cut(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc:
            p = fight_pose(t); y = FL - 312 * FS + 60; boy(cc, p, FX, y, FS, t, 1.0, (255, 200, 150))
            hx, hy = ashw(p, FX, y, FS, 1, "hand_f")
            if t < t_bow: cc.drawArc(skia.Rect.MakeLTRB(hx - 60, hy - 300, hx + 60, hy + 60), 100, 160, False, stroke((255, 214, 160), 240, 8))
            shards(cc, hx, hy - 120, t, t_bow); shards(cc, hx, hy - 40, t, t_swd, (255, 250, 230))
            for k in range(2):
                if t > t_hor: halo(cc, 1000, FL - 200, 300, BLOOD, 0.4 * pulse(t, t_hor, 0.04, 0.6))
    F.shot("14 cut", T12, cut, keys(T12, (T12, (560, 1100, 1.15)), *punch(t_bow, 1.3, 560, 1060), *punch(t_hor, 1.18, 600, 1080), *punch(t_swd, 1.4, 540, 1000), (T13, (540, 980, 1.45), "lin")),
           shake=[(t_bow, 24, 0.3), (t_hor, 30, 0.4), (t_swd, 28, 0.35)], flash=(t_swd, (255, 255, 255)), amb="amb_battlefield")
    sfx(t_bow, "bow_release", 0.5); sfx(t_hor, "whoosh_deep", 0.4); sfx(t_hor + 0.05, "sit_thump", 0.4); sfx(t_swd, "glint", 0.5)

    # ---- l12  So he lifted a chariot wheel... / and kept fighting.
    t_lift = at("l12", 2); t_wheel = at("l12", 5); T13b = at("l12", 6); T14 = at("l13"); t_fight = at("l12", 8)
    LX, LS = 520, 1.45
    def lift_pose(t):
        u = ramp(t, t_lift - 0.1, max(0.4, t_wheel - t_lift + 0.2), "inout")
        p = dict(torso=lerp(30, -6, u), neck=lerp(20, -12, u), hip_f=lerp(-60, -18, u), kn_f=lerp(80, 16, u), hip_b=lerp(10, 16, u), kn_b=lerp(60, 8, u), brow=1.0, eye=1.15, teeth=u, look=(2, -4), flutter=16, trail=18, hand_f="fist", hand_b="fist")
        ik(p, "f", lerp(120, 40, u), lerp(-60, -330, u)); ik(p, "b", lerp(60, -20, u), lerp(-60, -330, u)); return p, u
    def lift(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(0.12) as cc: halo(cc, 520, 900, 700, (255, 200, 120), 0.4 + 0.3 * ramp(t, t_wheel, 0.3))
        with V(1.0) as cc:
            p, u = lift_pose(t); y = FL - 312 * LS + 40
            hx, hy = ashw(p, LX, y, LS, 1, "hand_f")
            wheel(cc, hx - 20 * LS, hy - 120 * LS * u - 20, 160 * LS * (0.9 + 0.1 * u), t, 0.4 * pulse(t, t_fight, 0.05, 0.5), True, (255, 220, 150), (4, -3), 10 * math.sin(t * 2))
            boy(cc, p, LX, y, LS, t, 1.0, (255, 214, 150))
    F.shot("15 wheel", T13, lift, keys(T13, (T13, (540, 1300, 1.25)), (t_wheel, (540, 980, 0.92), "inout"), (T14, (540, 960, 0.98), "lin")), shake=[(t_wheel, 30, 0.45), (t_fight, 20, 0.3)], tin=("whip", 0, -1), amb="amb_battlefield")
    sfx(t_lift, "breath_sigh", 0.4); sfx(t_wheel, "drum_low", 0.5); sfx(t_wheel, "boom_sub", 0.4); sfx(t_fight, "drum_low", 0.45)

    # ---- l13  Not one of them beat him alone.
    T15 = at("l14"); t_alone = at("l13", 6)
    KX, KS = 560, 1.5
    def alone(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc:
            for k, x in enumerate((60, 260, 860, 1060)):
                fl = 1.0 if x < 540 else -1.0
                silhouette(cc, dict(torso=6 * fl, neck=20, sh_f=10, el_f=-10, prop="sword", prop_ang=70, hip_f=-6, hip_b=6), x, FL - 312 * 1.7, 1.7, t, "warrior", fl, col((14, 4, 8), 140 - 60 * ramp(t, t_alone, 0.6)), 4)
            wheel(cc, KX + 300, FL - 190, 190, t, 0.0, True, (255, 210, 150), (4, -3), 18)
            p = dict(KNEEL); p.update(neck=24 + 2 * math.sin(t), sh_f=-20, el_f=-40, hand_f="open", sh_b=10, el_b=-30, brow=-0.3, eye=0.5, look=(2, 5), flutter=6, trail=6)
            boy(cc, p, KX, FL - 312 * KS + 150 * KS, KS, t, 1.0, (255, 220, 170), (4, -3))
            halo(cc, KX, 700, 600, GOLD, 0.3 * ramp(t, t_alone, 0.5))
    F.shot("16 alone", T14, alone, keys(T14, (T14, (560, 1120, 1.0)), (T15, (560, 1060, 1.18), "inout")), drift=0.4, tin="dip", amb="amb_night")
    sfx(T14, "bell_soft", 0.3); sfx(t_alone, "bloom_pad", 0.35)

    # ---- l14  Krishna says: no effort on this path is ever lost.   (match cut: the wheel becomes Krishna's halo)
    T16 = at("l15"); t_lost = at("l14", 9)
    KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_lost - 0.2, 0.6)
            halo(cc, KRX, FL - 312 * KRS + 40, 520 + 160 * g, GOLD, 0.45 + 0.35 * g)
            wheel(cc, KRX + 30, FL - 312 * KRS + 20, 300, t, 0.15 * t, False, GOLD, (4, -3), 0.0, 0.6)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -140, ramp(t, T15 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2, smile=0.4 + 0.3 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("17 krishna", T15, krishna, keys(T15, (T15, (600, 900, 1.15)), (t_lost, (600, 860, 1.0), "inout"), (T16, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T15, "bell_soft", 0.35); sfx(t_lost, "chime_cloud", 0.4); sfx(t_lost, "bloom_pad", 0.35)

    # ---- l15  He knew how to get in.   the loop: replay the hook at t - D so the last frame equals the first
    kpre = camfor(EYE[0], EYE[1], *ES, 1.12)
    F.shot("18 loop", T16, lambda c, t, V: hook(c, t - D, V), keys(T16, (T16, camfor(EYE[0], EYE[1], 520, 900, 0.95)), (D - 1.0, kpre, "inout"), (D, k0, "lin")), track=lambda t: hand(t - D), tin="dip", amb="amb_night")
    sfx(T16, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

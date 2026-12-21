#!/usr/bin/env python3
"""s908 - "He lay on a bed of arrows for fifty eight nights. By choice." (Bhishma) on the s903/s905/s906 kit.
New here: the bed of arrows (a body held off the ground by shafts), the arrow pillow, the spring that rises from the earth,
the ten-day tally, the sun's path turning north, the soul light that leaves the body.
run:  .venv/bin/python tools/build_s908.py episodes/s908 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s906 import *          # noqa: F401,F403
from build_s903 import contact

SILVER = (225, 230, 255); WATER = (140, 200, 255)
def bhishma(cc, pose, x, y, s, t, flip=1.0, rim=SILVER, light=(4, -3), ink=None, rw=4.4):
    p = dict(pose); p.setdefault("jewel", 0.0); p.setdefault("hand_b", "open"); p.setdefault("beard", True); ash(cc, p, x, y, s, t, "warrior", flip, rim, light, ink=ink, rw=rw)
def lying_pose(t, droop=0.0, breath=1.0):
    return dict(root=-90, torso=0, neck=lerp(-4, 34, droop) + 1.2 * breath * math.sin(t * 0.9), hip_f=-4, kn_f=4, hip_b=4, kn_b=6, eye=0.5, brow=0.2, look=(0, -3),
                hand_f="open", hand_b="open", sh_f=-6, el_f=-10, sh_b=-20, el_b=-10, strands=1.0, trail=-84)
BED_Y = 1360
def arrow_bed(cc, x, s, t, n=26, rgb=(230, 210, 180), up=1.0):
    """shafts from the ground into the body line, plus fletched ends sticking up through him"""
    for k in range(n):
        f = k / (n - 1); ax = x - 300 * s + 640 * s * f + 10 * math.sin(k * 3.1); lean = 18 * math.sin(k * 1.7)
        cc.drawLine(ax + lean, FL + 20, ax, BED_Y + 20 * s, stroke((26, 18, 16), 255, 5 * s)); cc.drawLine(ax + lean, FL + 20, ax, BED_Y + 20 * s, stroke(rgb, 130, 1.6 * s))
    for k in range(int(14 * up)):
        f = (k + 0.5) / 14; ax = x - 260 * s + 560 * s * f; ang = math.radians(-90 + 30 * math.sin(k * 2.3)); L = (60 + 50 * h01(k, 3)) * s
        ex, ey = ax + L * math.cos(ang), BED_Y - 40 * s + L * math.sin(ang)
        cc.drawLine(ax, BED_Y - 30 * s, ex, ey, stroke((26, 18, 16), 255, 5 * s)); cc.drawLine(ax, BED_Y - 30 * s, ex, ey, stroke(rgb, 150, 1.6 * s))
        fill(cc, P((ex, ey), (ex - 10 * s, ey + 18 * s), (ex + 10 * s, ey + 18 * s)), col(mix(rgb, (255, 255, 255), 0.3), 200))
def spring(cc, x, y, t, t0, rgb=WATER):
    """water rising from where the arrow struck"""
    u = clamp((t - t0) / 0.6)
    if u <= 0: return
    h = 520 * E(u, "out")
    for k in range(9):
        dx = (k - 4) * 18; w = 1 - abs(k - 4) / 5
        pts = [(x + dx * (1 + j * 0.4) + 6 * math.sin(t * 9 + k + j), y - h * w * j / 8) for j in range(9)]
        pa = skia.Path(); pa.moveTo(*pts[0]); [pa.lineTo(*q) for q in pts[1:]]; cc.drawPath(pa, stroke(rgb, 200 * w, 6))
    for k in range(20):
        a = -math.pi / 2 + (h01(k, 5) - 0.5) * 1.6; v = (t - t0) % 0.9
        cc.drawCircle(x + math.cos(a) * 300 * v, y - h + math.sin(a) * 300 * v + 600 * v * v, 5, skia.Paint(Color=col(rgb, 220 * (1 - v)), AntiAlias=True))
    halo(cc, x, y - h * 0.5, 300, rgb, 0.4 * u)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    BX, BS = 600, 1.5
    def bed_scene(c, t, V, droop=0.0, eye=None, moon_a=1.0, red=0.0, glowup=0.0):
        moor(c, t, V, moon=(760, 640, 260), dark=0.2, moon_a=moon_a)
        if red > 0: cover(c, V, (90, 10, 0), 0.3 * red)
        with V(1.0) as cc:
            arrow_bed(cc, BX, BS, t)
            p = lying_pose(t, droop);
            if eye is not None: p["eye"] = eye
            bhishma(cc, p, BX, BED_Y, BS, t, 1.0, SILVER, (3, -4))
            if glowup > 0:
                cx, cy = ashw(p, BX, BED_Y, BS, 1, "chest"); y = cy - 900 * E(glowup, "in"); halo(cc, cx, y, 220, (255, 240, 200), 0.8 * (1 - glowup * 0.5)); glow(cc, cx, y, 14, (255, 255, 240), 1.0)
        with V(1.3) as cc: ash_drift(cc, t, 12, (220, 220, 255), 0.4, 7, 0.6, 0, 1920, 1.2)
    HEAD = ashw(lying_pose(0), BX, BED_Y, BS, 1, "head")

    # ---- l01  He lay on a bed of arrows for fifty eight nights. / By choice.
    t_bed = at("l01", 4); t_58 = at("l01", 7); T1b = at("l01", 10); T2 = at("l02")
    def hook(c, t, V): bed_scene(c, t, V, 0.0, 0.5 if t < T1b else lerp(0.5, 1.15, ramp(t, T1b, 0.3)))
    k0 = camfor(HEAD[0], HEAD[1], 540, 900, 1.7)
    hand = lambda tau: (6 * math.sin(tau * 1.3 + 0.4), 4 * math.sin(tau * 1.9 + 1.1))
    F.shot("1 hook", 0, hook, [(0, k0), (t_bed, camfor(HEAD[0], HEAD[1], 540, 900, 1.25), "inout"), (t_58, (BX, 1300, 0.85), "inout"), (T1b, (BX, 1300, 0.82), "lin")], track=hand, amb="amb_night")
    sfx(0.05, "heartbeat", 0.5); sfx(t_bed, "arrow_thunk", 0.45); sfx(t_58, "drum_low", 0.4)
    def choice(c, t, V): bed_scene(c, t, V, 0.0, lerp(0.5, 1.15, ramp(t, T1b, 0.3)))
    F.shot("1b choice", T1b, choice, keys(T1b, (T1b, camfor(HEAD[0], HEAD[1], 540, 900, 2.3)), (T2, camfor(HEAD[0], HEAD[1], 540, 900, 2.5), "lin")), tin="cut", amb="amb_night")
    sfx(T1b, "glint", 0.4); sfx(T1b, "boom_sub", 0.35)

    # ---- l02  Bhishma could die only when he allowed it. / His father's boon.
    t_name = at("l02", 0); t_allow = at("l02", 6); T2b = at("l02", 8); T3 = at("l03")
    SX, SS = 540, 2.0
    def stand_pose(t): return dict(torso=-2, neck=-6 + math.sin(t), sh_f=-20, el_f=-20, hand_f="fist", sh_b=12, el_b=-20, hip_f=-6, hip_b=6, brow=0.6, eye=1.0, look=(3, -1), flutter=8, trail=12, strands=1.0)
    def stand(c, t, V):
        dawn_camp(c, t, V)
        with V(1.0) as cc:
            g = ramp(t, t_allow, 0.5); halo(cc, SX, 900, 500, SILVER, 0.3 + 0.3 * g)
            bhishma(cc, stand_pose(t), SX, FL - 312 * SS + 60, SS, t, 1.0, SILVER)
            for k in range(3): cc.drawCircle(SX, 1000, 300 + 60 * k + 20 * math.sin(t * 2 + k), stroke(SILVER, 120 * g, 3))
    F.shot("2 bhishma", T2, stand, keys(T2, (T2, (540, 1100, 0.95)), (t_allow, (540, 980, 1.1), "inout"), (T3, (540, 960, 1.15), "lin")), tin="dip", amb="amb_palace")
    sfx(t_name, "bloom_pad", 0.35); sfx(t_allow, "shimmer", 0.4)
    def boon(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 600))
        with V(1.0) as cc:
            big_hand(cc, 540, 200, 1.4, 0, t, "abhaya", (255, 220, 170), 0.0, (4, -3))
            u = ramp(t, T2b, 0.6); spiral(cc, 540, 1100, 320, u, t, SILVER, 1.0, 2.6, 5)
    F.shot("2b boon", T2b, boon, keys(T2b, (T2b, (540, 800, 1.1)), (T3, (540, 900, 0.95), "inout")), tin=("whip", 0, -1), amb="amb_cosmic")
    sfx(T2b + 0.1, "chime_cloud", 0.4)

    # ---- l03  For ten days of war, nobody could bring him down.
    t_ten = at("l03", 1); t_nobody = at("l03", 5); T4 = at("l04")
    ticks = [lerp(T3 + 0.1, t_nobody, k / 9) for k in range(10)]
    def tenday(c, t, V):
        battlefield(c, t, V, sag=0.8)
        with V(1.0) as cc:
            p = dict(torso=-4, neck=-4, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-130 + 20 * math.sin(t * 9), hand_b="fist", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=0.9, look=(5, 0), flutter=10, trail=12)
            x, y = 420, FL - 312 * 1.6 + 40; bhishma(cc, p, x, y, 1.6, t, 1.0, SILVER); hx, hy = ashw(p, x, y, 1.6, 1, "hand_f")
            cc.drawArc(skia.Rect.MakeLTRB(hx - 50, hy - 260, hx + 50, hy + 260), -80, 160, False, stroke((26, 18, 16), 255, 9))
            for k, tk in enumerate(ticks):
                arrow_shot(cc, hx, hy, 1300, 600 + 60 * (k % 5), t, tk, 0.25, shatter=False)
                if t > tk: cc.drawLine(160 + 80 * k, 260, 160 + 80 * k, 380, stroke((255, 240, 220), 230, 9))
    F.shot("3 ten days", T3, tenday, keys(T3, (T3, (560, 900, 1.0)), (t_nobody, (560, 960, 0.92), "inout"), (T4, (560, 960, 0.9), "lin")), shake=[(x, 8, 0.15) for x in ticks], amb="amb_battlefield")
    for x in ticks: sfx(x, "bow_release", 0.22); sfx(x, "tick", 0.3)

    # ---- l04  Then Arjuna fought from behind Shikhandi. / And Bhishma lowered his bow.
    t_shik = at("l04", 5); T4b = at("l04", 6); t_low = at("l04", 8); T5 = at("l05")
    def shikhandi(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc:
            ph = t * 2.0; x = 260; CS = 0.85
            for k, dx in enumerate((640, 700)): horse(cc, x + dx * CS, FL - 170 * CS + 6 * math.sin(2 * math.pi * (ph + 0.3 * k)), 0.9 * CS, t, ph + 0.3 * k, (255, 200, 150))
            chariot(cc, x, t, CS, (255, 200, 150), spin=t * 3)
            base = FL - 260 * CS - 90 * CS - 312 * CS * 0.95
            pa = dict(torso=-4, neck=-6, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-130, hand_b="fist", eye=1.0, brow=0.6, look=(5, 0))
            silhouette(cc, pa, x - 80, base - 20, CS * 0.95, t, "warrior", 1.0, col((12, 8, 12)), 0)
            ps = dict(WOMAN); ps.update(torso=-2, neck=-4, sh_f=-60, el_f=-40, hand_f="fist", prop="sword", prop_ang=-60, eye=1.0, brow=0.8, look=(4, -1), flutter=10, trail=10)
            person(cc, ps, x + 90, base, CS * 0.95, t, 1.0, mix((255, 200, 150), (255, 240, 220), ramp(t, t_shik, 0.3)), (4, -3), veil)
    F.shot("4 shikhandi", T4, shikhandi, keys(T4, (T4, (500, 1150, 1.0)), (t_shik, (420, 1100, 1.25), "inout"), (T4b, (420, 1100, 1.3), "lin")), track=lambda t: (40 * (t - T4), 0), tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(t_shik, "glint", 0.4)
    def lower(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc:
            u = ramp(t, t_low - 0.1, 0.6); p = dict(torso=lerp(-4, 6, u), neck=lerp(-4, 14, u), sh_f=lerp(-90, 10, u), el_f=lerp(0, -10, u), hand_f="fist", sh_b=lerp(-90, 10, u), el_b=lerp(-130, -20, u), hand_b="open",
                                                hip_f=-8, hip_b=8, eye=lerp(1.0, 0.6, u), brow=lerp(0.9, -0.3, u), look=(3, 3), flutter=8, trail=10)
            x, y = 600, FL - 312 * 1.9 + 120; bhishma(cc, p, x, y, 1.9, t, -1.0, SILVER); hx, hy = ashw(p, x, y, 1.9, -1, "hand_f")
            cc.save(); cc.translate(hx, hy); cc.rotate(lerp(0, 70, u)); cc.drawArc(skia.Rect.MakeLTRB(-50, -280, 50, 280), -80, 160, False, stroke((26, 18, 16), 255, 10)); cc.restore()
    F.shot("4b lower", T4b, lower, keys(T4b, (T4b, (600, 900, 1.25)), (t_low, (600, 980, 1.1), "inout"), (T5, (600, 1000, 1.05), "lin")), amb="amb_battlefield")
    sfx(t_low, "breath_sigh", 0.4); sfx(t_low + 0.3, "sit_thump", 0.35)

    # ---- l05  So many arrows hit him, / his body never touched the ground.
    T5b = at("l05", 5); t_never = at("l05", 7); t_ground = at("l05", 9); T6 = at("l06")
    hits = [T5 + 0.1 + 0.11 * k for k in range(int(max(1, (T5b - T5 - 0.1) / 0.11)))]
    def hit(c, t, V):
        battlefield(c, t, V, sag=1.0); cover(c, V, (90, 0, 0), 0.25)
        with V(1.0) as cc:
            p = dict(torso=10, neck=14, sh_f=20, el_f=-30, hand_f="open", sh_b=-40, el_b=-30, hand_b="open", hip_f=-8, hip_b=8, eye=0.8, brow=0.8, teeth=0.6, look=(3, 2), flutter=12, trail=14)
            x, y = 600, FL - 312 * 1.6 + 40; bhishma(cc, p, x, y, 1.6, t, -1.0, SILVER); cx, cy = ashw(p, x, y, 1.6, -1, "chest")
            for k, th in enumerate(hits):
                arrow_shot(cc, -200, 300 + 140 * (k % 6), cx + 30 * math.sin(k * 2.1), cy + 80 * math.cos(k * 1.3), t, th - 0.22, 0.22, shatter=False)
                if t > th: a = math.atan2(cy - 300 - 140 * (k % 6), cx + 200); ex, ey = cx + 30 * math.sin(k * 2.1), cy + 80 * math.cos(k * 1.3); cc.drawLine(ex, ey, ex - 120 * math.cos(a), ey - 120 * math.sin(a), stroke((230, 210, 180), 230, 4))
    F.shot("5 arrows", T5, hit, keys(T5, (T5, (600, 1000, 1.1)), (T5b, (600, 1000, 1.25), "in")), shake=[(x, 10, 0.15) for x in hits], amb="amb_battlefield")
    for x in hits[::2]: sfx(x, "arrow_thunk", 0.3)
    def fall(c, t, V): bed_scene(c, t, V, 0.0, 0.6)
    F.shot("5b bed", T5b, fall, keys(T5b, (T5b, (BX, 1000, 1.2)), (t_ground, (BX, 1400, 1.25), "inout"), (T6, (BX, 1400, 1.3), "lin")), tin=("whip", 0, 1), shake=[(T5b, 30, 0.45)], amb="amb_night")
    sfx(T5b, "boom_sub", 0.5); sfx(T5b, "drum_low", 0.45)

    # ---- l06  His head hung. / Arjuna gave him three arrows as a pillow.
    t_hung = at("l06", 2); T6b = at("l06", 3); t_three = at("l06", 6); t_pil = at("l06", 9); T7 = at("l07")
    def head_hung(c, t, V):
        d = ramp(t, T6, max(0.3, t_hung - T6 + 0.3)) * (1 - ramp(t, t_pil - 0.2, 0.5))
        bed_scene(c, t, V, d)
        with V(1.0) as cc:
            hx, hy = ashw(lying_pose(t, d), BX, BED_Y, BS, 1, "head")
            for k in range(3):
                ta = t_three + 0.18 * k; arrow_shot(cc, hx - 600, hy - 500, hx - 20 + 25 * k, hy + 70, t, ta - 0.25, 0.25, shatter=False)
                if t > ta: cc.drawLine(hx - 20 + 25 * k, hy + 70, hx - 20 + 25 * k, FL + 20, stroke((230, 210, 180), 230, 5)); cc.drawLine(hx - 20 + 25 * k, hy + 70, hx - 20 + 25 * k, FL + 20, stroke((26, 18, 16), 200, 2))
    F.shot("6 pillow", T6, head_hung, keys(T6, (T6, camfor(HEAD[0], HEAD[1], 540, 860, 2.0)), (t_three, camfor(HEAD[0], HEAD[1] + 40, 540, 900, 1.6), "inout"), (T7, camfor(HEAD[0], HEAD[1] + 40, 540, 900, 1.7), "lin")), amb="amb_night")
    sfx(t_hung, "breath_sigh", 0.4)
    for k in range(3): sfx(t_three + 0.18 * k, "arrow_thunk", 0.45)

    # ---- l07  He was thirsty. / Arjuna shot the earth, and water rose.
    t_th = at("l07", 2); T7b = at("l07", 3); t_earth = at("l07", 6); t_water = at("l07", 8); T8 = at("l08")
    def thirst(c, t, V): bed_scene(c, t, V, 0.3, 0.3)
    F.shot("7 thirst", T7, thirst, keys(T7, (T7, camfor(HEAD[0], HEAD[1], 540, 900, 2.2)), (T7b, camfor(HEAD[0], HEAD[1], 540, 900, 2.5), "lin")), amb="amb_night")
    sfx(t_th, "breath_sigh", 0.35)
    def water(c, t, V):
        bed_scene(c, t, V, 0.0, 0.8)
        with V(1.0) as cc:
            wx = HEAD[0] - 140; arrow_shot(cc, wx - 500, 300, wx, FL + 20, t, t_earth - 0.25, 0.25)
            if t > t_earth: cc.drawLine(wx, FL + 20, wx - 70, FL - 60, stroke((230, 210, 180), 230, 5))
            spring(cc, wx, FL + 10, t, t_water - 0.1)
    F.shot("7b water", T7b, water, keys(T7b, (T7b, (HEAD[0], 1300, 1.2)), *punch(t_earth, 1.35, HEAD[0] - 100, 1350), (t_water, (HEAD[0] - 80, 1150, 1.1), "inout"), (T8, (HEAD[0] - 80, 1100, 1.05), "lin")),
           shake=[(t_earth, 22, 0.35)], tin=("whip", -1, 0), amb="amb_night")
    sfx(t_earth - 0.25, "arrow_fly", 0.4); sfx(t_earth, "boom_sub", 0.4); sfx(t_water, "shimmer", 0.45); sfx(t_water, "wind_gust", 0.25)

    # ---- l08  Still, Bhishma would not die.
    t_not = at("l08", 3); T9 = at("l09")
    def still(c, t, V): bed_scene(c, t, V, 0.0, lerp(0.5, 1.15, ramp(t, t_not, 0.3)))
    F.shot("8 still", T8, still, keys(T8, (T8, (BX, 1250, 0.8)), (t_not, camfor(HEAD[0], HEAD[1], 540, 900, 1.6), "inout"), (T9, camfor(HEAD[0], HEAD[1], 540, 900, 1.8), "lin")), tin="dip", amb="amb_night")
    sfx(t_not, "drum_low", 0.45); sfx(t_not, "glint", 0.3)

    # ---- l09  He was waiting. / For the sun to turn north.
    t_wait = at("l09", 2); T9b = at("l09", 3); t_north = at("l09", 7); T10 = at("l10")
    def waiting(c, t, V):
        time_hill(c, t, V, T9, rate=1.4)
        with V(1.0) as cc: bhishma(cc, lying_pose(t), 540, 1440, 0.7, t, 1.0, SILVER)
    F.shot("9 waiting", T9, waiting, keys(T9, (T9, (540, 1200, 1.0)), (T9b, (540, 1150, 1.1), "lin")), tin="dip", amb="amb_night")
    sfx(T9, "tick", 0.35); sfx(t_wait, "tick", 0.35)
    def north(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (20, 26, 60)), (0.6, (120, 90, 110)), (1, (40, 30, 40))], y0=0, y1=1920)
        with V(0.4) as cc:
            for k in range(60): cc.drawCircle(h01(k, 3) * 1080, h01(k, 5) * 1100, 1.6, skia.Paint(Color=col((255, 255, 255), 120), AntiAlias=True))
            cc.drawArc(skia.Rect.MakeLTRB(140, 600, 940, 1400), 180, 180, False, stroke((255, 220, 160), 90, 3))
            u = ramp(t, T9b, max(0.5, t_north - T9b), "inout"); a = math.pi + math.pi * 0.5 * u; sx, sy = 540 + 400 * math.cos(a), 1000 + 400 * math.sin(a)
            n = ramp(t, t_north, 0.5); sy -= 500 * n; sun_disc(cc, sx, sy, 70, t)
            if n > 0: cc.drawLine(540, 600, 540, 600 - 300 * n, stroke((255, 230, 170), 220, 6)); fill(cc, P((540, 260 - 40 * n), (510, 320), (570, 320)), col((255, 230, 170), 255 * n))
        with V(1.0) as cc: hills(cc, FL, 60, 5, (16, 12, 20))
    F.shot("9b north", T9b, north, keys(T9b, (T9b, (540, 1000, 1.0)), (t_north, (540, 800, 1.1), "inout"), (T10, (540, 600, 1.15), "inout")), tin=("whip", 0, -1), amb="amb_cosmic")
    sfx(T9b, "riser", 0.3, dur=max(0.4, t_north - T9b)); sfx(t_north, "bloom_pad", 0.4)

    # ---- l10  Then, on the day he chose, he let go.
    t_chose = at("l10", 5); t_go = at("l10", 7); T11 = at("l11")
    def letgo(c, t, V): bed_scene(c, t, V, 0.0, lerp(1.0, 0.0, ramp(t, t_chose, 0.6)), moon_a=0.4, glowup=ramp(t, t_go - 0.1, 1.2))
    F.shot("10 let go", T10, letgo, keys(T10, (T10, (BX, 1250, 0.95)), (t_go, (BX, 1100, 0.9), "inout"), (T11, (BX, 700, 0.85), "inout")), tin="dip", amb="amb_night")
    sfx(t_chose, "bell_soft", 0.35); sfx(t_go, "chime_cloud", 0.45); sfx(t_go, "breath_sigh", 0.3)

    # ---- l11  Krishna says: the soul drops the body like worn out clothes.
    T12 = at("l12"); t_drop = at("l11", 4); t_cl = at("l11", 10)
    KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_drop - 0.2, 0.6); halo(cc, KRX, FL - 312 * KRS + 40, 520 + 160 * g, SILVER, 0.4 + 0.35 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -130, ramp(t, T11 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.4 + 0.3 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
            u = ramp(t, t_cl - 0.2, 1.2)                                   # a cloth falls away and fades
            if u > 0: cl = skia.Path(); x0, y0 = 220, 600 + 700 * u; cl.moveTo(x0, y0); cl.cubicTo(x0 + 80, y0 + 60 * math.sin(t * 3), x0 + 160, y0 - 40, x0 + 220, y0 + 30); cc.drawPath(cl, stroke((255, 230, 200), 220 * (1 - u), 14))
    F.shot("11 krishna", T11, krishna, keys(T11, (T11, (600, 900, 1.15)), (t_drop, (600, 860, 1.0), "inout"), (T12, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T11, "bell_soft", 0.35); sfx(t_drop, "chime_cloud", 0.4); sfx(t_cl, "cloth_rustle", 0.35)

    # ---- l12  loop: replay the hook at t - D
    F.shot("12 loop", T12, lambda c, t, V: bed_scene(c, t - D, V, 0.0, 0.5), keys(T12, (T12, (BX, 1250, 0.85)), (D - 1.0, camfor(HEAD[0], HEAD[1], 540, 900, 1.45), "inout"), (D, k0, "lin")),
           track=lambda t: hand(t - D), tin="dip", amb="amb_night")
    sfx(T12, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

#!/usr/bin/env python3
"""s907 - "He cut off his own thumb. For a teacher who never taught him." (Ekalavya) on the s903/s905/s906 kit.
New here: the forest set (trunks, fog, fireflies), the clay Drona that rises out of the earth, the dog, tree targets.
run:  .venv/bin/python tools/build_s907.py episodes/s907 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s906 import *          # noqa: F401,F403  (s905 kit + armor, sun_disc, priest, arrow_shot, drops, spear_light, cover, hero)
from build_s903 import contact

CLAY = (92, 54, 38); LEAF = (150, 220, 160)
def forest(c, t, V, night=0.0, fire=0.0):
    """deep forest: sky through the canopy, three layers of trunks, low fog, fireflies"""
    with V(0.0) as cc:
        gradient_rect(cc, W, H, [(0, mix((40, 60, 70), (8, 12, 26), night)), (0.55, mix((120, 120, 90), (24, 30, 50), night)), (1, mix((30, 30, 24), (6, 8, 14), night))], y0=0, y1=1920)
        halo(cc, 560, 700, 700, mix((255, 230, 170), (170, 190, 255), night), 0.35)
    for p, n, rgb, w in ((0.3, 9, mix((60, 70, 60), (20, 26, 40), night), 60), (0.6, 7, mix((34, 38, 32), (12, 14, 24), night), 100), (1.0, 4, (14, 12, 14), 170)):
        with V(p) as cc:
            for k in range(n):
                x = -700 + k * (2500 / n) + 160 * h01(k, int(p * 10)); ww = w * (0.7 + 0.6 * h01(k, 3))
                fill(cc, P((x - ww / 2, -400), (x + ww / 2, -400), (x + ww * 0.7, FL + 40), (x - ww * 0.7, FL + 40)), col(rgb))
                cc.drawLine(x + ww * 0.45, -400, x + ww * 0.6, FL, stroke(mix(rgb, (255, 220, 160), 0.35), 120, 3))
    with V(0.9) as cc:
        fill(cc, P((-800, FL), (2000, FL), (2000, 2600), (-800, 2600)), col(mix((26, 24, 18), (8, 8, 12), night)))
        grass_row(cc, -800, 2000, FL + 6, t, 30, 90, mix((22, 22, 16), (8, 8, 12), night), 24, 0.6, 7)
        for k in range(5):
            fx = (h01(k, 31) * 2400 + t * 40) % 2400 - 600; cc.drawCircle(fx, FL - 40 + 20 * math.sin(t + k), 260, skia.Paint(Color=col((200, 210, 220), 22), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 80)))
    with V(1.1) as cc:
        for k in range(16):
            x = h01(k, 41) * 1300 - 100 + 40 * math.sin(t * 0.7 + k); y = 600 + h01(k, 43) * 900 + 30 * math.sin(t * 1.1 + 2 * k)
            glow(cc, x, y, 3, LEAF, (0.3 + 0.7 * night) * (0.5 + 0.5 * math.sin(t * 3 + k)))
        if fire > 0: halo(cc, 540, FL, 600, (255, 140, 60), 0.4 * fire)
def dog(cc, x, y, s, t, bark=0.0, flip=1.0, rim=(220, 210, 200), shut=0.0):
    """feet at (x, y); bark 0..1 opens the jaw; shut 0..1 = arrows close it"""
    rig = Rig(); cc.save(); cc.translate(x, y); cc.scale(s * flip, s)
    rig.add(cc, oval(0, -120, 110, 46))
    for lx in (-80, -50, 60, 90): rig.add(cc, P((lx - 9, -110), (lx + 9, -110), (lx + 6, 0), (lx - 6, 0)))
    cc.save(); cc.translate(-100, -140); cc.rotate(-30 + 10 * math.sin(t * 6)); rig.add(cc, taper(80, 14, 5)); cc.restore()
    cc.save(); cc.translate(100, -150); cc.rotate(-20 - 8 * bark * (1 - shut)); rig.add(cc, oval(30, -30, 46, 36)); rig.add(cc, P((40, -66), (62, -110), (70, -60)))
    rig.add(cc, P((50, -30), (130, -22), (128, -6), (50, -4)))
    o = 26 * bark * (1 - shut); cc.save(); cc.translate(52, -6); cc.rotate(o); rig.add(cc, P((0, -4), (72, 0), (70, 12), (0, 12))); cc.restore()
    rig.later(cc, lambda q: dot(q, 44, -40, 4, (255, 230, 180)))
    cc.restore(); cc.restore(); rig.draw(cc, rim=col(rim), rw=3.6, light=(3, -3))
def drona_pose(t, turn=0.0):
    return dict(torso=4, neck=6 + 1.2 * math.sin(t), eye=0.7, brow=0.4 + 0.5 * turn, look=(3, 1), beard=True, shawl=True, sh_f=-20, el_f=-40, hand_f="open", sh_b=10, el_b=-30, hip_f=-6, hip_b=6)
def clay_drona(cc, x, y, s, t, a=1.0, rise=1.0):
    """the clay idol: Drona's pose, earth coloured, rising out of the ground (rise 0..1 clips from below)"""
    if a <= 0.01 or rise <= 0.01: return
    cc.save(); top = y - 300 * s; cc.clipRect(skia.Rect.MakeLTRB(-2000, lerp(y + 330 * s, top - 40 * s, rise), 3000, y + 330 * s))
    ash(cc, dict(drona_pose(0.0), eye=0.0, jewel=0.0), x, y, s, 0.0, "plain", -1.0, (230, 150, 100), (4, -3), ink=col(CLAY, 255 * a))
    cc.restore(); halo(cc, x, y - 100 * s, 260 * s, (255, 170, 110), 0.1 * a * rise)
def bow_in(cc, hx, hy, s, draw=0.0, rgb=(255, 214, 160)):
    cc.drawArc(skia.Rect.MakeLTRB(hx - 50 * s + 30 * draw * s, hy - 240 * s, hx + 50 * s, hy + 240 * s), 100, 160, False, stroke((30, 20, 20), 255, 9 * s)); cc.drawArc(skia.Rect.MakeLTRB(hx - 50 * s + 30 * draw * s, hy - 240 * s, hx + 50 * s, hy + 240 * s), 100, 160, False, stroke(rgb, 160, 2))
YS = "young"

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]

    # ---- l01  He cut off his own thumb. / For a teacher who never taught him.
    t_thumb = at("l01", 5); T1b = at("l01", 6); t_never = at("l01", 10); T2 = at("l02")
    def hook(c, t, V):
        forest(c, t, V, night=0.3)
        with V(1.0) as cc:
            u = ramp(t, t_thumb - 0.5, 0.45, "in") if t >= 0 else 0.0
            big_hand(cc, 470, 1700, 2.1, 180, t, "open", (255, 210, 150), 0.0, (4, -3))
            bx, by = lerp(-60, 330, u), lerp(800, 1560, u)
            cc.drawLine(bx, by, bx - 200, by - 340, stroke((26, 18, 18), 255, 22)); cc.drawLine(bx, by, bx - 120, by - 205, stroke((240, 240, 255), 240, 5)); glow(cc, bx, by, 6, (255, 255, 255), 0.9)
            if t >= 0: drops(cc, 330, 1580, t, t_thumb + 0.05, 10, (205, 26, 22), 4, 120)
        with V(1.3) as cc: ash_drift(cc, t, 10, LEAF, 0.4, 7, 0.6, 0, 1920, 1.2)
    k0 = (480, 1250, 1.1)
    hand = lambda tau: (8 * math.sin(tau * 1.7 + 0.4), 6 * math.sin(tau * 2.1 + 1.1))
    F.shot("1 hook", 0, hook, [(0, k0), (t_thumb, (400, 1400, 1.35), "inout"), (T1b, (380, 1420, 1.45), "lin")], shake=[(t_thumb, 30, 0.45)], flash=(t_thumb, (255, 200, 190)), track=hand, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_thumb - 0.2, "swish_soft", 0.45)
    def teacher(c, t, V):
        forest(c, t, V, night=0.5)
        with V(1.0) as cc: clay_drona(cc, 560, FL - 312 * 2.0 + 120, 2.0, t, 1.0, 1.0); halo(cc, 560, 700, 400, (255, 60, 40), 0.3 * ramp(t, t_never, 0.3))
    F.shot("1b teacher", T1b, teacher, keys(T1b, (T1b, (560, 760, 1.5)), (t_never, (560, 840, 1.15), "inout"), (T2, (560, 860, 1.1), "lin")), tin=("whip", 0, -1), amb="amb_forest")
    sfx(t_never, "drum_low", 0.45)

    # ---- l02  Ekalavya was a hunter's son from the forest.
    t_name = at("l02", 0); t_for = at("l02", 7); T3 = at("l03")
    def hunter(c, t, V):
        forest(c, t, V)
        with V(1.0) as cc:
            s = 1.4; ph = (t - T2) * 0.8; p = dict(walk(ph, 0.8)); p.update(neck=-4, brow=0.5, eye=1.0, look=(4, -1), hand_f="fist", flutter=8, trail=10)
            x = 260 + 70 * (t - T2); y = FL - 312 * s; boy(cc, p, x, y, s, t, 1.0, (255, 220, 170))
            hx, hy = ashw(p, x, y, s, 1, "hand_f"); bow_in(cc, hx, hy, s * 0.8)
    F.shot("2 hunter", T2, hunter, keys(T2, (T2, (380, 1050, 1.3)), (t_for, (560, 980, 0.95), "inout"), (T3, (580, 980, 0.92), "lin")), track=lambda t: (50 * (t - T2), 0), tin="dip", amb="amb_forest")
    for k in range(int((T3 - T2) * 2.5)): sfx(T2 + k / 2.5, "footstep_dirt", 0.2)
    sfx(t_name, "bloom_pad", 0.3)

    # ---- l03  He asked Drona to teach him archery. / Drona refused.
    t_ask = at("l03", 1); T3b = at("l03", 6); t_ref = at("l03", 7); T4 = at("l04")
    def ask(c, t, V):
        gates(c, t, V)
        with V(1.0) as cc:
            turn = ramp(t, t_ref - 0.1, 0.4)
            person(cc, drona_pose(t, turn), 760, FL - 312 * 1.6, 1.6, t, -1.0 if turn < 0.5 else 1.0, mix((255, 214, 160), (255, 90, 70), turn), (4, -3), turban)
            p = dict(KNEEL); p.update(neck=lerp(10, 30, turn), sh_f=-60, el_f=-40, hand_f="open", sh_b=-50, el_b=-40, hand_b="open", brow=-0.2, eye=1.0, look=(3, -3))
            boy(cc, p, 300, FL - 312 * 1.2 + 150 * 1.2, 1.2, t, 1.0, (255, 220, 170))
    F.shot("3 ask", T3, ask, keys(T3, (T3, (520, 1100, 1.0)), (T3b, (600, 1040, 1.15), "inout"), *punch(t_ref, 1.3, 720, 900), (T4, (720, 900, 1.35), "lin")), shake=[(t_ref, 20, 0.35)], tin=("whip", 1, 0), amb="amb_palace")
    sfx(t_ask, "cloth_rustle", 0.3); sfx(t_ref, "drum_low", 0.5)

    # ---- l04  So he made Drona out of clay, / and bowed to it every day.
    t_clay = at("l04", 6); t_bow = at("l04", 8); T5 = at("l05")
    def make(c, t, V):
        forest(c, t, V, night=0.15)
        with V(1.0) as cc:
            clay_drona(cc, 720, FL - 312 * 1.6, 1.6, t, 1.0, ramp(t, T4 + 0.2, max(0.6, t_clay - T4)))
            b = ramp(t, t_bow - 0.1, 0.5) * (0.7 + 0.3 * math.sin(max(0.0, t - t_bow) * 2.5))
            p = dict(KNEEL); p.update(torso=lerp(30, 80, b), neck=lerp(10, 30, b), sh_f=lerp(-60, -150, b), el_f=-10, sh_b=lerp(-50, -140, b), el_b=-10, hand_f="open", hand_b="open", eye=0.5, brow=0.0, look=(3, 2))
            boy(cc, p, 300, FL - 312 * 1.2 + 150 * 1.2, 1.2, t, 1.0, (255, 220, 170))
    F.shot("4 clay", T4, make, keys(T4, (T4, (700, 1200, 1.2)), (t_clay, (600, 1050, 1.0), "inout"), (T5, (560, 1080, 1.05), "lin")), amb="amb_forest")
    sfx(T4 + 0.2, "cloth_rustle", 0.35); sfx(t_clay, "bloom_pad", 0.35); sfx(t_bow, "bell_soft", 0.35)

    # ---- l05  Then he practiced. / Alone. / For years.
    t_prac = at("l05", 2); t_alone = at("l05", 3); t_years = at("l05", 4); T6 = at("l06")
    shots_t = [t_prac + 0.15 * k for k in range(4)]
    def practice(c, t, V):
        forest(c, t, V, night=0.2)
        with V(1.0) as cc:
            s = 1.5; p = dict(torso=-4, neck=-4, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-130, hand_b="fist", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=0.8, look=(5, 0), flutter=8, trail=10)
            x, y = 280, FL - 312 * s; boy(cc, p, x, y, s, t, 1.0, (255, 220, 170)); hx, hy = ashw(p, x, y, s, 1, "hand_f"); bow_in(cc, hx, hy, s)
            cc.drawCircle(980, 900, 50, stroke((255, 220, 160), 220, 5)); cc.drawCircle(980, 900, 16, stroke((255, 220, 160), 220, 5))
            for k, ts in enumerate(shots_t): arrow_shot(cc, hx, hy, 980, 900 + 6 * k, t, ts - 0.2, 0.2, shatter=k == 3)
    F.shot("5 practice", T5, practice, keys(T5, (T5, (600, 1000, 1.05)), (t_alone, (560, 1000, 0.95), "inout"), (t_years, (560, 1000, 0.9), "lin")), amb="amb_forest")
    for ts in shots_t: sfx(ts - 0.2, "bow_release", 0.3); sfx(ts, "arrow_thunk", 0.4)
    def years(c, t, V):
        time_hill(c, t, V, t_years, rate=1.6)
        with V(1.0) as cc:
            s = 0.9; p = dict(torso=-4, neck=-4, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=-130 + 10 * math.sin(t * 6), hand_b="fist", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=0.8, look=(5, 0))
            silhouette(cc, p, 540, FL - 312 * s, s, t, "warrior", 1.0, col((12, 10, 14)), 0)
    F.shot("5b years", t_years, years, keys(t_years, (t_years, (540, 1100, 1.0)), (T6, (540, 1050, 1.1), "inout")), tin="dip", amb="amb_forest")
    sfx(t_years, "swish_long", 0.35)

    # ---- l06  One day a dog barked at him. / Seven arrows sealed its mouth, without a wound.
    t_bark = at("l06", 4); T6b = at("l06", 6); t_seal = at("l06", 9); t_wound = at("l06", 12); T7 = at("l07")
    arr = [t_seal - 0.35 + 0.08 * k for k in range(7)]
    def bark(c, t, V):
        forest(c, t, V, night=0.6)
        with V(1.0) as cc:
            b = abs(math.sin((t - t_bark) * 9)) if t > t_bark - 0.1 else 0.0; shut = ramp(t, arr[-1], 0.15)
            dog(cc, 600, FL + 10, 2.0, t, b, 1.0, (230, 210, 200), shut)
            mx, my = 600 + (100 + 30 + 130) * 2.0 - 40, FL + 10 - 150 * 2.0 - 10
            for k, ta in enumerate(arr):
                arrow_shot(cc, 1400, 400 + 60 * k, mx - 10 * k, my + 4 * k - 10, t, ta - 0.2, 0.2, shatter=False)
                if t > ta: cc.drawLine(mx - 10 * k, my + 4 * k - 10, mx + 120 - 10 * k, my - 60 + 14 * k, stroke((230, 220, 200), 230, 4))
    F.shot("6 dog", T6, bark, keys(T6, (T6, (700, 1150, 0.95)), *punch(t_bark, 1.15, 760, 1080), (T6b, (820, 1060, 1.2), "inout"), (t_seal, (900, 1050, 1.55), "inout"), (T7, (900, 1050, 1.6), "lin")),
           shake=[(t_bark, 14, 0.25), (t_seal, 18, 0.3)], tin=("whip", 1, 0), amb="amb_night")
    sfx(t_bark, "drum_low", 0.35); sfx(t_bark + 0.25, "drum_low", 0.3)
    for ta in arr: sfx(ta - 0.2, "arrow_fly", 0.22); sfx(ta, "arrow_thunk", 0.3)
    sfx(t_wound, "bell_soft", 0.3)

    # ---- l07  Arjuna saw it. / A forest boy had beaten Drona's best student.
    T7b = at("l07", 3); t_beat = at("l07", 7); T8 = at("l08")
    def saw(c, t, V):
        forest(c, t, V, night=0.5)
        with V(1.0) as cc:
            p = dict(torso=2, neck=-2, sh_f=-30, el_f=-30, hand_f="fist", prop="sword", prop_ang=60, sh_b=10, el_b=-20, hip_f=-8, hip_b=8, eye=1.15, brow=1.0, look=(5, 0), flutter=6)
            silhouette(cc, p, 300, FL - 312 * 2.0 + 260, 2.0, t, "warrior", 1.0, col((10, 8, 12)), 0)
            ex, ey = ashw(p, 300, FL - 312 * 2.0 + 260, 2.0, 1, "head"); glow(cc, ex + 36, ey - 10, 7, (255, 240, 220), 0.9)
    F.shot("7 arjuna", T7, saw, keys(T7, (T7, (360, 760, 1.4)), (T7b, (380, 800, 1.55), "lin")), amb="amb_night")
    sfx(T7, "heartbeat", 0.45)
    def beaten(c, t, V):
        forest(c, t, V, night=0.4)
        with V(1.0) as cc:
            u = ramp(t, t_beat - 0.1, 0.4)
            p = dict(torso=-2, neck=-6, sh_f=-20, el_f=-30, hand_f="fist", sh_b=10, el_b=-20, brow=0.8, eye=1.0, look=(4, -1), flutter=8)
            boy(cc, p, 380, FL - 312 * lerp(1.2, 1.6, u), lerp(1.2, 1.6, u), t, 1.0, (255, 220, 170))
            silhouette(cc, dict(torso=6, neck=20, sh_f=10, el_f=-10, prop="sword", prop_ang=70, hip_f=-6, hip_b=6, eye=0.6, brow=-0.4), 820, FL - 312 * lerp(1.6, 1.1, u), lerp(1.6, 1.1, u), t, "warrior", -1.0, col((10, 8, 12), 255 - 80 * u), 0)
    F.shot("7b beaten", T7b, beaten, keys(T7b, (T7b, (600, 1000, 1.0)), *punch(t_beat, 1.12, 560, 1000), (T8, (560, 1000, 1.15), "lin")), shake=[(t_beat, 16, 0.3)], tin=("whip", 1, 0), amb="amb_forest")
    sfx(t_beat, "drum_low", 0.45)

    # ---- l08  So Drona came, and asked for his fee. / The right thumb.
    t_came = at("l08", 2); t_fee = at("l08", 7); T8b = at("l08", 8); t_r = at("l08", 10); T9 = at("l09")
    def came(c, t, V):
        forest(c, t, V, night=0.2)
        with V(1.0) as cc:
            s = 1.6; ph = (t - T8) * 0.6; p = dict(drona_pose(t)); w = walk(ph, 0.6 * (1 - ramp(t, t_fee - 0.4, 0.4))); p.update({k: v for k, v in w.items() if k.startswith(("hip", "kn", "ft"))})
            x = lerp(1100, 760, ramp(t, T8, max(0.5, t_fee - T8 - 0.2), "out")); person(cc, p, x, FL - 312 * s, s, t, -1.0, (255, 210, 160), (4, -3), turban)
            q = dict(KNEEL); q.update(neck=10, sh_f=-40, el_f=-40, hand_f="open", sh_b=-30, el_b=-40, hand_b="open", eye=1.0, look=(3, -3), brow=0.2)
            boy(cc, q, 300, FL - 312 * 1.2 + 180, 1.2, t, 1.0, (255, 220, 170))
            clay_drona(cc, 60, FL - 312 * 1.4, 1.4, t, 0.7, 1.0)
    F.shot("8 came", T8, came, keys(T8, (T8, (700, 1060, 1.0)), (t_fee, (600, 1000, 1.08), "inout"), (T8b, (600, 1000, 1.1), "lin")), amb="amb_forest")
    for k in range(int(max(0, t_fee - T8) * 2)): sfx(T8 + k / 2, "footstep_dirt", 0.22)
    def thumb(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (30, 14, 12)), (1, (60, 24, 18))], y0=0, y1=1920)
        with V(1.0) as cc:
            big_hand(cc, 420, 500, 1.8, -20, t, "open", (255, 210, 150), 0.0, (4, -3))
            a = math.radians(-20); tx, ty = 75 * 1.8, 125 * 1.8; px, py = 420 + tx * math.cos(a) - ty * math.sin(a), 500 + tx * math.sin(a) + ty * math.cos(a)
            halo(cc, px, py, 160, (255, 60, 40), 0.7 * pulse(t, t_r, 0.05, 0.8)); glow(cc, px, py, 8, (255, 220, 200), pulse(t, t_r, 0.05, 0.8))
    F.shot("8b thumb", T8b, thumb, keys(T8b, (T8b, (560, 900, 1.0)), *punch(t_r, 1.3, 560, 760), (T9, (560, 760, 1.35), "lin")), shake=[(t_r, 20, 0.3)], tin="cut", amb="amb_night")
    sfx(t_r, "drum_low", 0.5); sfx(t_r, "boom_sub", 0.35)

    # ---- l09  Ekalavya did not argue. / One cut.
    T9b = at("l09", 4); t_one = at("l09", 5); T10 = at("l10")
    EX, EY, ES = 520, 1560, 3.0
    def face_pose(t): return dict(torso=8, neck=6 + math.sin(t * 0.9), eye=0.85, brow=0.3, look=(3, 2), catch=1.0, catchc=(255, 210, 150), flutter=6, trail=8, sh_f=-10, el_f=-20, hand_f="open")
    def calm(c, t, V):
        forest(c, t, V, night=0.3)
        with V(1.0) as cc: boy(cc, face_pose(t), EX, EY, ES, t, 1.0, (255, 214, 160), (5, -3), rw=5.6)
    FE = ashw(face_pose(0), EX, EY, ES, 1, "eye")
    F.shot("9 calm", T9, calm, keys(T9, (T9, camfor(FE[0], FE[1], 560, 820, 1.3)), (T9b, camfor(FE[0], FE[1], 560, 820, 1.6), "lin")), amb="amb_forest")
    sfx(T9, "heartbeat", 0.45)
    def onecut(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 6, 8)), (1, (30, 10, 10))], y0=0, y1=1920)
        with V(1.0) as cc:
            u = ramp(t, t_one - 0.15, 0.15, "in"); cc.drawLine(lerp(-100, 1180, u) - 300, lerp(300, 1500, u) - 300, lerp(-100, 1180, u), lerp(300, 1500, u), stroke((255, 255, 255), 255 * (1 - ramp(t, t_one + 0.2, 0.3)), 10))
            drops(cc, 540, 900, t, t_one, 16, (210, 20, 18), 21, 400)
    F.shot("9b one cut", T9b, onecut, keys(T9b, (T9b, (540, 960, 1.0)), (T10, (540, 1000, 1.1), "out")), shake=[(t_one, 34, 0.5)], flash=(t_one, (255, 220, 220)), amb="amb_night")
    sfx(t_one, "swish_long", 0.5); sfx(t_one + 0.05, "boom_sub", 0.5)

    # ---- l10  Believers say he learned to shoot again, with four fingers.
    t_shoot = at("l10", 6); t_four = at("l10", 8); T11 = at("l11")
    def again(c, t, V):
        forest(c, t, V, night=0.1, fire=0.0)
        with V(1.0) as cc:
            s = 1.7; dr = ramp(t, T10 + 0.3, max(0.5, t_four - T10 - 0.3))
            p = dict(torso=-4, neck=-4, sh_f=-90, el_f=0, hand_f="fist", sh_b=-90, el_b=lerp(-90, -150, dr), hand_b="open", hip_f=-16, kn_f=12, hip_b=14, kn_b=8, eye=1.0, brow=0.9, look=(5, 0), flutter=10, trail=12)
            x, y = 380, FL - 312 * s + 60; boy(cc, p, x, y, s, t, 1.0, (255, 224, 170)); hx, hy = ashw(p, x, y, s, 1, "hand_f"); bow_in(cc, hx, hy, s, dr)
            bx, by = ashw(p, x, y, s, 1, "hand_b"); glow(cc, bx, by, 8, (255, 230, 180), 0.8 * ramp(t, t_four, 0.3)); halo(cc, bx, by, 100, GOLD, 0.6 * ramp(t, t_four, 0.3))
            arrow_shot(cc, hx, hy, 1500, hy - 40, t, t_four + 0.35, 0.35, shatter=False)
    F.shot("10 again", T10, again, keys(T10, (T10, (500, 1000, 1.0)), (t_four, (460, 900, 1.25), "inout"), (T11, (520, 920, 1.1), "inout")), tin="dip", amb="amb_forest")
    sfx(T10, "bloom_pad", 0.3); sfx(t_shoot, "bow_creak", 0.4); sfx(t_four + 0.35, "bow_release", 0.5); sfx(t_four + 0.4, "arrow_fly", 0.35)

    # ---- l11  Krishna says: your business is with the action, never with its fruits.
    T12 = at("l12"); t_act = at("l11", 6); t_fr = at("l11", 10)
    KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_act - 0.2, 0.6)
            halo(cc, KRX, FL - 312 * KRS + 40, 520 + 160 * g, GOLD, 0.45 + 0.35 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -130, ramp(t, T11 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.4 + 0.3 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("11 krishna", T11, krishna, keys(T11, (T11, (600, 900, 1.15)), (t_act, (600, 860, 1.0), "inout"), (T12, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T11, "bell_soft", 0.35); sfx(t_act, "chime_cloud", 0.4); sfx(t_fr, "bloom_pad", 0.35)

    # ---- l12  He cut off his own thumb.   loop: replay the hook at t - D
    F.shot("12 loop", T12, lambda c, t, V: hook(c, t - D, V), keys(T12, (T12, (540, 1060, 0.95)), (D - 1.0, (540, 1080, 1.08), "inout"), (D, k0, "lin")),
           track=lambda t: hand(t - D), tin="dip", amb="amb_forest")
    sfx(T12, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

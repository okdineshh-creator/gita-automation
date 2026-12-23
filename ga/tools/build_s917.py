#!/usr/bin/env python3
"""s917 - "Ten thousand hungry sages were coming to eat. She had one grain of rice." (Draupadi's pot and Durvasa, Vana Parva) on the kit.
New here: the forest hermitage, the Sun's copper pot (glow inside, steam, the one grain on its rim), the long line of sages with staffs
and top-knots, Durvasa's anger, the sages wading at the river and the gold wave that fills them. Krishna's part is framed
'Believers say' in the narration; he never speaks except the verse.
run:  .venv/bin/python tools/build_s917.py episodes/s917 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s913 import krishna, KRIM
from build_s915 import duryo
from build_s903 import contact

DRA = (255, 170, 190)                                          # Draupadi
DUR = (255, 110, 60)                                           # Durvasa: anger
SAGE = (230, 220, 200)
COPPER = (255, 160, 90)

def hut(cc, x, s, t, lamp=1.0):
    """a leaf-thatched forest hut with a warm doorway"""
    y = FL - 20; fill(cc, P((x - 200 * s, y), (x - 200 * s, y - 180 * s), (x + 200 * s, y - 180 * s), (x + 200 * s, y)), col((22, 16, 14)))
    roof = P((x - 260 * s, y - 170 * s), (x, y - 360 * s), (x + 260 * s, y - 170 * s)); fill(cc, roof, col((16, 12, 10))); cc.drawPath(roof, stroke((255, 200, 140), 150, 3))
    for k in range(9): cc.drawLine(x - 240 * s + 60 * s * k, y - 175 * s, x - 200 * s + 50 * s * k, y - 150 * s, stroke((200, 160, 110), 90, 2))
    fill(cc, P((x - 50 * s, y), (x - 50 * s, y - 130 * s), (x + 50 * s, y - 130 * s), (x + 50 * s, y)), col((255, 170, 90), 200 * lamp)); halo(cc, x, y - 70 * s, 160 * s, (255, 170, 90), 0.4 * lamp)

def patra(cc, x, y, s, t, glow_a=0.0, grain=0.0, steam=0.0):
    """the Sun's copper pot: round belly, wide lip; glow_a lights it from inside; grain puts one bright grain on the rim"""
    ink = skia.Paint(Color=col((30, 16, 10)), AntiAlias=True)
    belly = oval(x, y, 150 * s, 110 * s); cc.drawPath(belly, ink); cc.drawPath(belly, stroke(COPPER, 220, 3.5))
    cc.drawArc(skia.Rect.MakeLTRB(x - 120 * s, y - 80 * s, x + 120 * s, y + 90 * s), 200, 50, False, stroke((255, 220, 170), 150, 4))
    lip = oval(x, y - 100 * s, 120 * s, 26 * s); cc.drawPath(lip, skia.Paint(Color=col(mix((14, 8, 6), (255, 210, 120), glow_a)), AntiAlias=True)); cc.drawPath(lip, stroke(COPPER, 230, 3.5))
    if glow_a > 0: halo(cc, x, y - 110 * s, 260 * s, (255, 200, 110), 0.6 * glow_a)
    for k in range(4):
        if steam > 0: smoke(cc, x - 60 * s + 40 * s * k, y - 110 * s, t, 0.0, 0.5 * steam, 260 * s, 10 * s, k)
    if grain > 0:
        gx, gy = x + 96 * s, y - 108 * s; halo(cc, gx, gy, 60 * s, (255, 240, 200), 0.7 * grain)
        cc.drawOval(skia.Rect(gx - 6 * s, gy - 3 * s, gx + 6 * s, gy + 3 * s), skia.Paint(Color=col((255, 252, 240), 255 * grain), AntiAlias=True))

def sages(cc, x0, x1, y, s, n, t, a=1.0, walk_t=None, full=0.0, wade=0.0, flip=1.0, seed=0):
    """a row of thin sages: top-knot, beard, a staff each; full lays their hands on their bellies; wade sinks them to the waist"""
    if a <= 0.01: return
    for k in range(n):
        u = k / max(1, n - 1); x = lerp(x0, x1, u) + 18 * s * (h01(k, seed) - 0.5); sk = s * (0.9 + 0.2 * h01(k, seed + 1))
        b = 4 * sk * math.sin((t if walk_t is None else (t - walk_t) * 4) * 2 + k) if walk_t is not None else 2 * sk * math.sin(t + k)
        yy = y + wade * 120 * sk; ink = skia.Paint(Color=col((14, 12, 16), 255 * a), AntiAlias=True); rim = stroke(SAGE, 150 * a, 2)
        body = P((x - 34 * sk, yy), (x - 22 * sk, yy - 170 * sk + b), (x + 22 * sk, yy - 170 * sk + b), (x + 34 * sk, yy)); cc.drawPath(body, ink); cc.drawPath(body, rim)
        cc.drawCircle(x, yy - 196 * sk + b, 24 * sk, ink); cc.drawCircle(x, yy - 196 * sk + b, 24 * sk, rim)
        cc.drawCircle(x - 4 * sk * flip, yy - 228 * sk + b, 11 * sk, ink)
        cc.drawPath(P((x + 4 * sk * flip, yy - 184 * sk + b), (x + 22 * sk * flip, yy - 186 * sk + b), (x + 10 * sk * flip, yy - 140 * sk + b)), skia.Paint(Color=col(SAGE, 170 * a), AntiAlias=True))
        if full > 0: cc.drawArc(skia.Rect.MakeLTRB(x - 30 * sk, yy - 120 * sk + b, x + 30 * sk, yy - 70 * sk + b), 0, 180, False, stroke(GOLD, 220 * a * full, 4))
        else: cc.drawLine(x + 30 * sk * flip, yy + 10 * sk, x + 36 * sk * flip, yy - 240 * sk + b, stroke((14, 12, 16), 255 * a, 6 * sk)); cc.drawLine(x + 30 * sk * flip, yy + 10 * sk, x + 36 * sk * flip, yy - 240 * sk + b, stroke(SAGE, 110 * a, 1.5))
    if wade > 0: fill(cc, P((x0 - 200, y + 60 * s), (x1 + 200, y + 60 * s), (x1 + 200, y + 600), (x0 - 200, y + 600)), col((24, 40, 64), 235 * a))

def drau(cc, x, s, t, flip=1.0, up=0.0, look=(4, 2), rim=DRA):
    p = dict(torso=4, neck=lerp(8, -10, up) + 1.0 * math.sin(t * 0.9), eye=lerp(0.8, 0.5, up), brow=0.5, look=look, hip_f=-6, hip_b=6, sh_f=lerp(-20, -160, up), el_f=lerp(-60, -20, up), hand_f="open", sh_b=lerp(-10, -150, up), el_b=lerp(-40, -20, up))
    return woman(cc, p, x, s, t, flip, rim)

def durvasa(cc, x, s, t, flip=-1.0, rage=0.0):
    q = dict(torso=-4, neck=-6 + 1.5 * math.sin(t * 1.3), eye=1.0, brow=1.0, look=(-4, 0), beard=True, hip_f=-8, hip_b=8, sh_f=lerp(-30, -150, rage), el_f=-10, hand_f="fist", sh_b=-10, el_b=-40)
    person(cc, q, x, FL - 312 * s, s, t, flip, DUR, (4, -3), turban)
    if rage > 0: halo(cc, x, FL - 312 * s - 100 * s, 400 * s, (255, 80, 40), 0.5 * rage)

def hermitage(c, t, V, night=0.3, gold=0.0):
    forest(c, t, V, night=night)
    if gold > 0:
        with V(0.3) as cc: halo(cc, 540, 800, 900, GOLD, 0.45 * gold)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    PX, PY, PS = 620, FL - 90, 1.0

    # ---- l01  Ten thousand hungry sages / were coming to eat. / She had one grain of rice.
    t_ten = at("l01", 0); t_co = at("l01", 5); t_she = at("l01", 8); t_gr = at("l01", 11); T2 = at("l02")
    def hook(c, t, V):
        hermitage(c, t, V, night=0.6)
        with V(0.6) as cc:
            for r in range(3): sages(cc, -500 + 120 * r, 1700 - 80 * r, 1330 + 50 * r, 0.42 + 0.1 * r, 22 - 5 * r, t, 0.9, walk_t=0.0, flip=-1.0, seed=r)
        with V(1.0) as cc:
            patra(cc, PX, PY, PS, t, 0.0, ramp(t, t_gr - 0.2, 0.4) if t >= 0 else 0.0)
            drau(cc, 330, 1.5, t, 1.0, 0.0, (4, 4))
        with V(1.3) as cc: ash_drift(cc, t, 12, (255, 220, 170), 0.25, 6, 0.4, 0, 1920, 0.8)
    k0 = (520, 1120, 1.0)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_co, (560, 1000, 0.95), "inout"), (t_she, (520, 1150, 1.1), "inout"), *[(k[0], k[1], k[2]) for k in punch(t_gr, 1.8, PX + 96, PY - 60)], (T2, (PX + 96, PY - 60, 1.85), "lin")],
           track=sway, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_ten, "drum_low", 0.45); [sfx(t_co + 0.3 * k, "footstep_dirt", 0.3) for k in range(4)]; sfx(t_gr, "glint", 0.5)

    # ---- l02  In exile, Draupadi had a pot from the Sun god. / It fed everyone, / until she herself had eaten.
    t_ex = at("l02", 1); t_pot = at("l02", 5); t_sun = at("l02", 8); t_fed = at("l02", 11); t_un = at("l02", 13); t_eat = at("l02", 17); T3 = at("l03")
    def sun(c, t, V):
        g = ramp(t, t_pot - 0.2, 0.6) * (1 - ramp(t, t_eat - 0.2, 0.6)); hermitage(c, t, V, night=0.2, gold=0.5 * g)
        with V(0.5) as cc: sun_disc(cc, 560, lerp(500, 760, ramp(t, t_sun - 0.3, 0.8)), 120, t, ramp(t, t_sun - 0.5, 0.5) * (1 - ramp(t, t_un, 0.6)))
        with V(1.0) as cc:
            hut(cc, 900, 0.9, t, 0.7)
            patra(cc, 540, FL - 110, 1.2, t, g, 0.0, ramp(t, t_fed - 0.2, 0.4) * (1 - ramp(t, t_eat, 0.4)))
            if t > t_fed: sages(cc, 120, 360, FL - 10, 0.55, 3, t, 1.0)
            if t > t_fed: hero(cc, dict(torso=-2, neck=2, sh_f=-30, el_f=-60, hand_f="open", sh_b=-10, el_b=-40, hand_b="open", hip_f=-8, kn_f=4, hip_b=8, kn_b=4, eye=1, brow=0, look=(4, 1), smile=0.3), 830, FL - 312 * 0.8 + 40, 0.8, t, -1.0, (255, 150, 110))
            drau(cc, 680, 1.0, t, -1.0, 0.0, (-4, 3))
    F.shot("2 sun", T2, sun, keys(T2, (T2, (540, 1000, 0.9)), (t_sun, (560, 800, 0.95), "inout"), (t_fed, (540, 1150, 1.05), "inout"), (t_eat, (560, 1250, 1.35), "inout"), (T3, (560, 1260, 1.4), "lin")), tin="dip", amb="amb_forest")
    sfx(t_sun, "bloom_pad", 0.4); sfx(t_sun, "shimmer", 0.4); sfx(t_fed, "bell_soft", 0.35); sfx(t_eat, "breath_sigh", 0.35)

    # ---- l03  Duryodhana knew this. / So he sent the angry sage Durvasa, / with ten thousand disciples.
    t_kn = at("l03", 1); T3b = at("l03", 3); t_an = at("l03", 7); t_dv = at("l03", 9); t_dis = at("l03", 11); T4 = at("l04")
    def knew(c, t, V):
        room(c, t, V, gold=0.4); cover(c, V, (60, 0, 0), 0.2)
        with V(1.0) as cc: duryo(cc, 540, 1.8, t, -1.0, ramp(t, t_kn, 0.5) * 0.6, 0.9)
    F.shot("3 knew", T3, knew, keys(T3, (T3, (540, 900, 1.2)), *punch(t_kn, 1.4, 540, 820), (T3b, (540, 820, 1.45), "lin")), tin=("whip", 1, 0), amb="amb_palace")
    sfx(t_kn, "drum_low", 0.45)
    def sent(c, t, V):
        moor(c, t, V, wind=1.0); cover(c, V, (70, 10, 0), 0.25 * ramp(t, t_an, 0.4))
        with V(0.7) as cc:
            for r in range(4): sages(cc, -700 + 60 * r, 1800, 1340 + 30 * r, 0.3 + 0.05 * r, int(36 * ramp(t, t_dis - 0.3 + 0.1 * r, 0.6)), t, 1.0, walk_t=0.0, seed=r + 5)
        with V(1.0) as cc: durvasa(cc, 640, 1.7, t, -1.0, ramp(t, t_an - 0.2, 0.4))
    F.shot("3b sent", T3b, sent, keys(T3b, (T3b, (640, 900, 1.3)), *punch(t_dv, 1.5, 620, 780), (t_dis, (560, 1150, 0.8), "inout"), (T4, (540, 1150, 0.75), "lin")), shake=[(t_dv, 28, 0.5)], tin="cut", amb="amb_battlefield")
    sfx(t_an, "drum_low", 0.45); sfx(t_dv, "boom_sub", 0.55); sfx(t_dis, "riser", 0.4, dur=0.8)

    # ---- l04  They arrived late, after Draupadi had eaten. / The pot was empty.
    t_ar = at("l04", 1); t_dr = at("l04", 4); t_pt = at("l04", 8); t_em = at("l04", 10); T5 = at("l05")
    def arrive(c, t, V):
        hermitage(c, t, V, night=0.65)
        with V(0.8) as cc: sages(cc, lerp(1700, 700, ramp(t, T4, T5 - T4)), 2300, FL - 40, 0.5, 18, t, 1.0, walk_t=0.0, flip=-1.0, seed=9)
        with V(1.0) as cc:
            hut(cc, 200, 0.9, t, 0.6); patra(cc, PX - 100, PY, PS, t, 0.0)
            drau(cc, 330, 1.2, t, 1.0, 0.0, (5, 0))
            durvasa(cc, lerp(1200, 900, ramp(t, T4, T5 - T4)), 1.3, t, -1.0)
    F.shot("4 arrive", T4, arrive, keys(T4, (T4, (900, 1050, 1.0)), (t_dr, (500, 1100, 1.0), "inout"), (t_pt, (PX - 100, PY - 100, 1.7), "inout"), *punch(t_em, 2.0, PX - 100, PY - 110), (T5, (PX - 100, PY - 110, 2.05), "lin")), tin="cut", amb="amb_forest")
    for k in range(5): sfx(t_ar + 0.3 * k, "footstep_dirt", 0.3)
    sfx(t_em, "drum_low", 0.5); sfx(t_em, "wind_gust", 0.3)

    # ---- l05  The sages went to the river to bathe. / They would come back hungry.
    t_rv = at("l05", 5); t_ba = at("l05", 7); t_hu = at("l05", 12); T6 = at("l06")
    def river(c, t, V):
        riverbank(c, t, V, wind=0.6, fg=False)
        with V(1.0) as cc:
            w = ramp(t, t_ba - 0.3, 0.8)
            for r in range(2): sages(cc, -150 + 100 * r, 1250 - 60 * r, FL - 120 + 120 * r, 0.95 + 0.25 * r, 8 - r, t, 1.0, wade=w, seed=r + 11)
            if t > t_hu: halo(cc, 540, FL - 200, 500, (255, 90, 50), 0.35 * ramp(t, t_hu, 0.4))
    F.shot("5 river", T5, river, keys(T5, (T5, (540, 1000, 0.9)), (t_ba, (540, 1200, 1.05), "inout"), (t_hu, (560, 1250, 1.15), "inout"), (T6, (560, 1250, 1.18), "lin")), tin="dip", amb="amb_forest")
    sfx(t_ba, "swish_soft", 0.35); sfx(t_hu, "drum_low", 0.4)

    # ---- l06  Durvasa's curses could burn a kingdom. / Draupadi had nothing to cook.
    t_cu = at("l06", 1); t_bu = at("l06", 3); T6b = at("l06", 6); t_no = at("l06", 8); T7 = at("l07")
    def curse(c, t, V):
        moor(c, t, V); cover(c, V, (90, 10, 0), 0.4 * ramp(t, t_bu - 0.1, 0.3))
        with V(0.6) as cc:
            for k in range(8):
                if t > t_bu: flame(cc, -200 + 200 * k, 1300, 3.0, t, ramp(t, t_bu + 0.05 * k, 0.3), k, (255, 120, 50))
        with V(1.0) as cc: durvasa(cc, 540, 2.0, t, -1.0, ramp(t, t_cu - 0.1, 0.4))
    F.shot("6 curse", T6, curse, keys(T6, (T6, (540, 800, 1.3)), *punch(t_bu, 1.0, 540, 1000), (T6b, (540, 1000, 0.95), "lin")), shake=[(t_bu, 34, 0.6)], flash=(t_bu, (255, 170, 110)), tin="cut", amb="amb_battlefield")
    sfx(t_cu, "drum_low", 0.5); sfx(t_bu, "whoosh_deep", 0.55); sfx(t_bu, "boom_sub", 0.5)
    def nothing(c, t, V):
        hermitage(c, t, V, night=0.75); cover(c, V, (0, 0, 10), 0.3)
        with V(1.0) as cc:
            patra(cc, PX, PY, PS, t, 0.0); drau(cc, 360, 1.4, t, 1.0, 0.0, (4, 5))
    F.shot("6b nothing", T6b, nothing, keys(T6b, (T6b, (480, 1100, 1.2)), (t_no, (540, 1250, 1.45), "inout"), (T7, (560, 1280, 1.5), "lin")), tin="dip", amb="amb_night")
    sfx(t_no, "heartbeat", 0.5)

    # ---- l07  Believers say she called out to Krishna. / And he came.
    t_ca = at("l07", 3); t_kr = at("l07", 6); t_hc = at("l07", 9); T8 = at("l08")
    def called(c, t, V):
        g = ramp(t, t_hc - 0.2, 0.6); hermitage(c, t, V, night=0.6, gold=g)
        with V(1.0) as cc:
            drau(cc, 320, 1.4, t, 1.0, ramp(t, t_ca - 0.2, 0.6), (4, -5))
            if g > 0: krishna(cc, 820, 1.4, t, -1.0, 0.3 * g, (-2, 3), 0.3); halo(cc, 760, FL - 560, 340, GOLD, 0.6 * g)
    F.shot("7 called", T7, called, keys(T7, (T7, (360, 950, 1.35)), (t_kr, (420, 900, 1.25), "inout"), *punch(t_hc, 1.05, 600, 1000), (T8, (600, 1000, 1.0), "lin")), flash=(t_hc, (255, 236, 200)), tin="dip", amb="amb_palace")
    sfx(t_ca, "breath_sigh", 0.4); sfx(t_hc, "chime_cloud", 0.5); sfx(t_hc, "bloom_pad", 0.4)

    # ---- l08  He looked inside the empty pot. / One grain of rice was stuck to its edge.
    t_lk = at("l08", 1); t_one = at("l08", 6); t_st = at("l08", 11); t_ed = at("l08", 14); T9 = at("l09")
    def looked(c, t, V):
        hermitage(c, t, V, night=0.5, gold=0.3)
        with V(1.0) as cc:
            patra(cc, PX, PY, PS, t, 0.0, ramp(t, t_one - 0.1, 0.4)); krishna(cc, 860, 1.3, t, -1.0, 0.0, (-4, 5), 0.2)
            drau(cc, 280, 1.2, t, 1.0, 0.0, (4, 3))
    F.shot("8 looked", T8, looked, keys(T8, (T8, (600, 1000, 1.0)), (t_lk, (640, 1150, 1.2), "inout"), (t_one, (PX + 96, PY - 108, 2.4), "inout"), *punch(t_ed, 2.8, PX + 96, PY - 108), (T9, (PX + 96, PY - 108, 2.85), "lin")), tin="cut", amb="amb_forest")
    sfx(t_lk, "swish_soft", 0.3); sfx(t_one, "glint", 0.55); sfx(t_one, "shimmer", 0.35); sfx(t_ed, "tick", 0.4)

    # ---- l09  Krishna ate that single grain.
    t_at = at("l09", 1); t_sg = at("l09", 3); T10 = at("l10")
    def ate(c, t, V):
        g = ramp(t, t_sg, 0.4); hermitage(c, t, V, night=0.5, gold=0.4 + 0.4 * g)
        with V(1.0) as cc:
            u = ramp(t, T9, max(0.3, t_sg - T9)); gx, gy = lerp(PX + 96, 700, u), lerp(PY - 108, FL - 600, u)
            patra(cc, PX, PY, PS, t, 0.0, 0.0)
            pk = krishna(cc, 820, 1.6, t, -1.0, u, (-3, 2), 0.3 + 0.3 * g)
            if g < 1: glow(cc, gx, gy, 6, (255, 252, 240), 1 - g); halo(cc, gx, gy, 50, (255, 240, 200), 0.6 * (1 - g))
            if g > 0: halo(cc, 700, FL - 600, 900 * g, GOLD, 0.6 * (1 - 0.6 * g))
    F.shot("9 ate", T9, ate, keys(T9, (T9, (640, 1150, 1.4)), (t_sg, (700, 900, 1.2), "inout"), (T10, (640, 950, 0.95), "inout")), flash=(t_sg, (255, 240, 200)), tin="cut", amb="amb_palace")
    sfx(t_at, "swish_soft", 0.35); sfx(t_sg, "bloom_pad", 0.5); sfx(t_sg, "chime_cloud", 0.45)

    # ---- l10  At the river, ten thousand sages suddenly felt full. / Too full to eat another bite.
    t_rv2 = at("l10", 2); t_sud = at("l10", 6); t_fu = at("l10", 8); t_too = at("l10", 9); t_bi = at("l10", 14); T11 = at("l11")
    def full(c, t, V):
        riverbank(c, t, V, wind=0.6, fg=False)
        with V(1.0) as cc:
            wv = ramp(t, t_sud - 0.2, 0.8, "lin"); f = ramp(t, t_fu - 0.2, 0.4)
            for r in range(2): sages(cc, -150 + 100 * r, 1250 - 60 * r, FL - 120 + 120 * r, 0.95 + 0.25 * r, 8 - r, t, 1.0, full=f, wade=0.6, seed=r + 11)
            if 0 < wv < 1: cc.drawLine(-200 + 1500 * wv, 600, -200 + 1500 * wv, 1900, stroke(GOLD, 200 * (1 - wv), 40)); halo(cc, -200 + 1500 * wv, 1200, 400, GOLD, 0.5 * (1 - wv))
            if t > t_too: halo(cc, 540, 1250, 700, GOLD, 0.25)
    F.shot("10 full", T10, full, keys(T10, (T10, (540, 1000, 0.9)), (t_sud, (540, 1100, 1.0), "inout"), *punch(t_fu, 1.3, 500, 1250), (t_bi, (560, 1250, 1.35), "inout"), (T11, (560, 1250, 1.36), "lin")),
           shake=[(t_fu, 18, 0.4)], tin=("whip", -1, 0), amb="amb_forest")
    sfx(t_sud, "riser", 0.4, dur=max(0.3, t_fu - t_sud)); sfx(t_fu, "sit_thump", 0.5); sfx(t_fu, "shimmer", 0.4); sfx(t_bi, "breath_sigh", 0.35)

    # ---- l11  Ashamed to face her without hunger, / they slipped away.
    t_as = at("l11", 0); t_sl = at("l11", 7); T12 = at("l12")
    def away(c, t, V):
        riverbank(c, t, V, wind=0.8, fg=False)
        with V(0.8) as cc:
            u = ramp(t, t_sl - 0.4, T12 - t_sl + 0.6, "in"); sages(cc, lerp(100, 1300, u), lerp(1200, 2500, u), FL - 40, 0.8, 10, t, 1.0 - 0.6 * u, walk_t=0.0, seed=21)
        with V(1.2) as cc:
            for k in range(5):
                fx = (h01(k, 31) * 2200 + t * 40) % 2200 - 600; cc.drawCircle(fx, 1350 + 40 * k, 260, skia.Paint(Color=col((210, 220, 235), 30), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 80)))
    F.shot("11 away", T11, away, keys(T11, (T11, (500, 1150, 1.1)), (t_sl, (700, 1100, 1.0), "inout"), (T12, (820, 1080, 0.95), "lin")), tin="dip", amb="amb_forest")
    for k in range(5): sfx(t_sl + 0.3 * k, "footstep_dirt", 0.25)

    # ---- l12  Krishna says: offer me even a leaf, a flower, a fruit, with love, / and I accept it.
    t_lf = at("l12", 6); t_fw = at("l12", 8); t_fr = at("l12", 10); t_lv = at("l12", 12); T13 = at("l13"); KRX, KRS = 600, 2.1
    def verse(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_lv - 0.2, 0.6); halo(cc, KRX - 200, 900, 400, GOLD, 0.4 + 0.2 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3 + 0.2 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, KRIM, 4.4)
            for k, tk in enumerate((t_lf, t_fw, t_fr)):
                a = ramp(t, tk - 0.1, 0.4); x = 170 + 90 * k; y = 1250 - 30 * k
                if a > 0: halo(cc, x, y, 80, (255, 230, 170), 0.5 * a); glow(cc, x, y, 10, ((120, 220, 120), (255, 160, 190), (255, 170, 80))[k], a, core=False)
    F.shot("12 krishna", T12, verse, keys(T12, (T12, (600, 900, 1.15)), (t_lf, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_lv, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (520, 1100, 0.92)), (D - 1.0, (520, 1115, 0.97), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_forest")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

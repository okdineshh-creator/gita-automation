#!/usr/bin/env python3
"""s915 - "They built a palace to burn five brothers alive. The brothers lit the fire themselves." (the house of lac, Adi Parva) on the kit.
New here: Varanavata at dusk and night, the house of lac (gleaming walls, windows, roofline flames), dripping lac, the riddle glyphs,
the earth cutaway with the secret tunnel and the digger's lamp, the smoking ruin at dawn. Krishna speaks only the verse.
run:  .venv/bin/python tools/build_s915.py episodes/s915 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s908 import lying_pose
from build_s913 import KRIM
from build_s912 import throne, kunti
from build_s904 import run_pose, puff
from build_s903 import contact

DR = (255, 90, 70)                                             # Duryodhana
LAC = (255, 170, 90)                                           # the lac's oily amber
PAN = ((200, 220, 255), (255, 150, 110), (255, 206, 120), (170, 255, 190), (150, 220, 255))   # Yudhishthira, Bhima, Arjuna, Nakula, Sahadeva
GROUND_Y = 1180                                                # cutaway: the surface line

def varana(c, t, V, night=0.0, fire=0.0, dawn=0.0):
    """Varanavata: sky from dusk to night (or grey dawn), low hills, a few far roofs, a lit plain"""
    top = mix(mix((40, 30, 70), (6, 6, 20), night), (60, 60, 80), dawn); mid = mix(mix((220, 130, 90), (30, 24, 60), night), (150, 140, 150), dawn)
    mid = mix(mid, (160, 50, 20), fire * 0.7)
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, top), (0.55, mid), (0.78, mix((60, 34, 40), (90, 30, 10), fire)), (1, (14, 10, 16))], y0=0, y1=1920)
    with V(0.1) as cc: stars(cc, W, H, t, n=60, a=0.7 * night * (1 - fire) * (1 - dawn))
    with V(0.4) as cc:
        hills(cc, 1290, 60, 2.2, mix((60, 40, 60), (20, 16, 36), night), edge=mix((255, 190, 140), (190, 190, 240), night), ea=60)
        for k in range(7):
            x = -300 + 260 * k; hh = 60 + 40 * h01(k, 3); fill(cc, P((x, 1330), (x, 1330 - hh), (x + 50, 1330 - hh - 40), (x + 100, 1330 - hh), (x + 100, 1330)), col((16, 12, 20)))
    with V(1.0) as cc:
        gp = P((-1300, FL - 20), (2400, FL - 20), (2400, 3400), (-1300, 3400))
        cc.drawPath(gp, skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, FL - 20), skia.Point(0, 2200)], [col(mix(mix((90, 60, 50), (30, 24, 40), night), (130, 50, 20), fire)), col((10, 8, 12))]), AntiAlias=True))
        cc.drawLine(-1300, FL - 20, 2400, FL - 20, stroke(mix((255, 200, 150), (255, 120, 60), fire), 110, 3))

def lac_house(cc, x, s, t, burn=0.0, gleam=1.0, win=1.0, ruin=0.0, shadow=0.0):
    """the house of lac: wide plinth, pillars, a curved roof with finials; walls gleam with oily highlights.
    burn 0..1 puts flames on the windows then the whole roofline; ruin turns it into black smoking beams; shadow = a man in the window"""
    y = FL - 20; ink = col((18, 12, 14)); rim = mix(LAC, (255, 120, 50), burn)
    if ruin < 1.0:
        a = 1 - ruin; wl, wr, top = x - 330 * s, x + 330 * s, y - 380 * s
        fill(cc, P((wl - 40 * s, y), (wl - 40 * s, y - 40 * s), (wr + 40 * s, y - 40 * s), (wr + 40 * s, y)), col((18, 12, 14), 255 * a))
        fill(cc, P((wl, y - 40 * s), (wl, top), (wr, top), (wr, y - 40 * s)), col((24, 14, 14), 255 * a))
        roof = skia.Path(); roof.moveTo(wl - 70 * s, top); roof.quadTo(x, top - 260 * s, wr + 70 * s, top); roof.close(); cc.drawPath(roof, skia.Paint(Color=col((18, 12, 14), 255 * a), AntiAlias=True))
        cc.drawPath(roof, stroke(rim, 200 * a, 3)); cc.drawLine(wl, top, wl, y - 40 * s, stroke(rim, 150 * a, 3)); cc.drawLine(wr, top, wr, y - 40 * s, stroke(rim, 150 * a, 3))
        cc.drawLine(x, top - 130 * s, x, top - 190 * s, stroke(rim, 200 * a, 3)); glow(cc, x, top - 196 * s, 6 * s, (255, 230, 170), a)
        for k in range(5):                                                               # pillars + windows
            px = wl + (k + 0.5) * (wr - wl) / 5
            cc.drawLine(px - 50 * s, top + 10 * s, px - 50 * s, y - 40 * s, stroke(rim, 80 * a, 2))
            wx0, wy0, wx1, wy1 = px - 26 * s, top + 90 * s, px + 26 * s, top + 220 * s
            wp = skia.Path(); wp.moveTo(wx0, wy1); wp.lineTo(wx0, wy0 + 20 * s); wp.quadTo(px, wy0 - 24 * s, wx1, wy0 + 20 * s); wp.lineTo(wx1, wy1); wp.close()
            cc.drawPath(wp, skia.Paint(Color=col(mix((255, 190, 110), (255, 110, 40), burn), 220 * a * win), AntiAlias=True))
            if shadow > 0 and k == 2: fill(cc, oval(px, wy0 + 60 * s, 14 * s, 16 * s), col((10, 6, 8), 255 * shadow * a)); fill(cc, P((px - 22 * s, wy1), (px - 16 * s, wy0 + 76 * s), (px + 16 * s, wy0 + 76 * s), (px + 22 * s, wy1)), col((10, 6, 8), 255 * shadow * a))
        for k in range(18):                                                              # oily gleams that slide down the walls
            gx = wl + (wr - wl) * h01(k, 41); gy = top + ((t * (18 + 10 * h01(k, 42)) + 300 * h01(k, 43)) % (y - 40 * s - top))
            cc.drawLine(gx, gy, gx, gy + 26 * s, stroke((255, 230, 170), 120 * gleam * a, 2))
        if burn > 0:
            for k in range(5):
                px = wl + (k + 0.5) * (wr - wl) / 5
                if shadow > 0.05 and k == 2: continue
                flame(cc, px, top + 210 * s, 1.6 * s, t, min(1, burn * 3), k, (255, 150, 60))
            for k in range(14):
                u = k / 13; fx = lerp(wl - 60 * s, wr + 60 * s, u); fy = top - 240 * s * 4 * u * (1 - u) * 0.95
                flame(cc, fx, fy + 10 * s, (2.4 + 1.2 * h01(k, 9)) * s, t, ramp(burn, 0.3 + 0.03 * k, 0.3, "lin"), k + 7, (255, 140, 50))
            halo(cc, x, top - 60 * s, 700 * s, (255, 110, 40), 0.4 * burn)
            for k in range(3): smoke(cc, x - 200 * s + 200 * s * k, top - 200 * s, t, 0.0, 0.5 * burn, 700, 30, k)
    if ruin > 0:
        for k in range(7):
            bx = x - 300 * s + 100 * s * k; hh = (80 + 140 * h01(k, 61)) * s; lean = (h01(k, 62) - 0.5) * 50 * s
            cc.drawLine(bx, y, bx + lean, y - hh, stroke((14, 10, 12), 255 * ruin, 14 * s)); glow(cc, bx + lean, y - hh, 5 * s, (255, 120, 50), 0.6 * ruin * (0.6 + 0.4 * math.sin(t * 3 + k)))
        fill(cc, oval(x, y, 380 * s, 40 * s), col((20, 16, 18), 255 * ruin))
        for k in range(4): smoke(cc, x - 240 * s + 160 * s * k, y - 40 * s, t, 0.0, 0.5 * ruin, 600, 22, k + 3)

def under(c, t, V, dig=1.0, fire=0.0, lamp=1.0, night=1.0, house=True):
    """the earth cutaway: night above the surface line (the house's floor at left), packed earth layers below, and the tunnel
    that reaches dig*1400 px to the right toward the forest"""
    varana(c, t, V, night=night, fire=fire)
    with V(1.0) as cc:
        gp = P((-1300, GROUND_Y), (2600, GROUND_Y), (2600, 3400), (-1300, 3400)); cc.drawPath(gp, skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, GROUND_Y), skia.Point(0, GROUND_Y + 700)], [col((96, 64, 46)), col((40, 26, 22))]), AntiAlias=True))
        for k in range(8):
            yy = GROUND_Y + 60 + 120 * k; cc.drawLine(-1300, yy + 14 * math.sin(k), 2600, yy - 10 * math.cos(k), stroke((130, 90, 64), 140, 3))
        for k in range(30): fill(cc, oval(-800 + 110 * k + 40 * h01(k, 5), GROUND_Y + 80 + 700 * h01(k, 6), 18 + 14 * h01(k, 7), 10), col((70, 48, 36)))
        cc.drawLine(-1300, GROUND_Y, 2600, GROUND_Y, stroke(mix((255, 200, 150), (255, 120, 60), fire), 140, 3))
        if house: lac_house_small(cc, 60, t, fire)
        x0, x1, ty = 60, 60 + 1400 * dig, GROUND_Y + 300
        cc.drawLine(x0, GROUND_Y, x0, ty, stroke((8, 6, 8), 255, 90))
        tp = skia.Path(); tp.moveTo(x0 - 45, ty - 90); tp.lineTo(x1, ty - 90); tp.quadTo(x1 + 80, ty, x1, ty + 90); tp.lineTo(x0 - 45, ty + 90); tp.close()
        cc.drawPath(tp, skia.Paint(Color=col((8, 6, 8)), AntiAlias=True)); cc.drawPath(tp, stroke((255, 200, 140), 200, 3))
        if lamp > 0: halo(cc, x1 - 40, ty, 240, (255, 190, 110), 0.55 * lamp); glow(cc, x1 - 40, ty + 10, 6, (255, 240, 200), lamp)
    return (x0, x1, ty)
def lac_house_small(cc, x, t, fire):
    y = GROUND_Y; fill(cc, P((x - 250, y), (x - 250, y - 220), (x + 250, y - 220), (x + 250, y)), col((24, 14, 14)))
    roof = skia.Path(); roof.moveTo(x - 300, y - 220); roof.quadTo(x, y - 400, x + 300, y - 220); roof.close(); cc.drawPath(roof, skia.Paint(Color=col((18, 12, 14)), AntiAlias=True)); cc.drawPath(roof, stroke(LAC, 180, 3))
    for k in range(3): fill(cc, oval(x - 150 + 150 * k, y - 120, 22, 40), col(mix((255, 190, 110), (255, 110, 40), fire), 220))
    if fire > 0:
        for k in range(9): flame(cc, x - 260 + 65 * k, y - 230 - 80 * math.sin(math.pi * k / 8), 2.6, t, fire, k, (255, 140, 50))
        halo(cc, x, y - 300, 600, (255, 110, 40), 0.5 * fire)

def glyphs(cc, x0, y0, x1, y1, t, t0, n=7, a=1.0):
    """glowing riddle marks that float from a speaker's mouth to a listener"""
    for k in range(n):
        u = ramp(t, t0 + 0.12 * k, 1.0, "inout"); x = lerp(x0, x1, u); y = lerp(y0, y1, u) - 80 * math.sin(math.pi * u); al = a * (1 - abs(2 * u - 1) ** 3) if u > 0 else 0
        if al <= 0.01: continue
        cc.save(); cc.translate(x, y); cc.rotate(20 * math.sin(t * 2 + k)); r = 16
        if k % 3 == 0: cc.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 30, 260, False, stroke(GOLD, 230 * al, 3))
        elif k % 3 == 1: cc.drawLine(-r, -r, r, r, stroke(GOLD, 230 * al, 3)); cc.drawLine(-r, r, 0, 0, stroke(GOLD, 230 * al, 3))
        else: cc.drawLine(-r, 0, r, 0, stroke(GOLD, 230 * al, 3)); cc.drawCircle(0, -r, 4, skia.Paint(Color=col(GOLD, 230 * al), AntiAlias=True))
        cc.restore(); halo(cc, x, y, 40, GOLD, 0.4 * al)

def stand(k, t, smile=0.0):
    return dict(torso=-2, neck=2 + 1.2 * math.sin(t * 0.9 + k), sh_f=-20, el_f=-40, hand_f="fist", sh_b=-10, el_b=-40, hand_b="fist", hip_f=-8, kn_f=4, hip_b=8, kn_b=4, eye=1.0, brow=0.2, look=(4, 0), smile=smile, flutter=6)
def five(cc, xs, s, t, flip=1.0, smile=0.0, a=1.0, run=None):
    for k, x in enumerate(xs):
        p = run_pose(walk_ph(t, 0, 2.2) + 0.13 * k) if run is not None else stand(k, t, smile)
        if run is not None: p.update(eye=1.0, brow=0.6, look=(5, 0), hand_f="fist", hand_b="fist")
        hero(cc, p, x, FL - 312 * s + 40, s, t, flip, PAN[k], ink=col((14, 10, 14), 255 * a))

def duryo(cc, x, s, t, flip=-1.0, give=0.0, smile=0.3):
    q = dict(torso=-4, neck=-2 + 1.0 * math.sin(t * 0.8), eye=1.0, brow=lerp(0.6, -0.2, smile), look=(-4, 0), smile=smile, beard=True, hip_f=-8, hip_b=8, sh_f=lerp(-20, -90, give), el_f=lerp(-40, -10, give), hand_f="open", sh_b=-10, el_b=-40)
    person(cc, q, x, FL - 312 * s, s, t, flip, DR, (4, -3), turban)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]

    # ---- l01  They built a palace / to burn five brothers alive. / The brothers lit the fire themselves.
    t_pal = at("l01", 3); t_bu = at("l01", 5); t_al = at("l01", 8); t_lit = at("l01", 11); t_th = at("l01", 14); T2 = at("l02")
    def hook(c, t, V):
        b = ramp(t, t_lit - 0.1, 1.2) if t >= 0 else 0.0
        varana(c, t, V, night=1.0, fire=b)
        with V(1.0) as cc:
            lac_house(cc, 540, 1.15, t, b, 1.0)
            five(cc, (90, 210, 870, 980, 1080), 0.8, t, -1.0 if t < t_lit else 1.0)
            if t >= 0 and t < t_lit + 0.4:                                               # Bhima's torch flies in
                u = ramp(t, t_lit - 0.5, 0.5, "in"); tx, ty = lerp(330, 540, u), lerp(FL - 420, FL - 520, u) - 160 * math.sin(math.pi * u)
                flame(cc, tx, ty, 1.0, t, 1.0, 3, (255, 170, 70))
        with V(1.3) as cc: ash_drift(cc, t, 16, (255, 170, 100), 0.4 * b + 0.1, 7, 0.6, 0, 1920, 1.0)
    k0 = (540, 1150, 0.95)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_bu, (540, 1100, 1.05), "inout"), *[(k[0], k[1], k[2]) for k in punch(t_lit, 1.18, 540, 1100)], (t_th, (540, 1080, 1.12), "inout"), (T2, (540, 1080, 1.14), "lin")],
           shake=[(t_lit, 30, 0.6)], flash=(t_lit, (255, 190, 120)), track=sway, amb="amb_night")
    sfx(0.05, "heartbeat", 0.5); sfx(t_bu, "drum_low", 0.45); sfx(t_lit - 0.5, "swish_long", 0.4); sfx(t_lit, "whoosh_deep", 0.55)

    # ---- l02  Duryodhana gave his cousins, the Pandavas, / a beautiful new house.
    t_gv = at("l02", 1); t_pd = at("l02", 5); t_ho = at("l02", 9); T3 = at("l03")
    def gift(c, t, V):
        varana(c, t, V, night=0.0)
        with V(1.0) as cc:
            lac_house(cc, 540, 0.9, t, 0.0, 1.0, 0.4)
            duryo(cc, 250, 1.3, t, 1.0, ramp(t, t_gv - 0.2, 0.5), 0.6)
            five(cc, (700, 790, 880, 960, 1040), 0.8, t, -1.0, 0.3, ramp(t, t_pd - 0.3, 0.4))
            if t > t_ho: halo(cc, 540, FL - 450, 500, GOLD, 0.35 * ramp(t, t_ho, 0.5))
    F.shot("2 gift", T2, gift, keys(T2, (T2, (300, 950, 1.35)), (t_pd, (700, 1100, 1.1), "inout"), (t_ho, (540, 1150, 0.9), "inout"), (T3, (540, 1150, 0.88), "lin")), tin="dip", amb="amb_palace")
    sfx(t_gv, "bell_soft", 0.4); sfx(t_ho, "chime_cloud", 0.4)

    # ---- l03  It was made of lac, wax and oil. / One spark, / and it would become a furnace.
    t_lac = at("l03", 4); t_wax = at("l03", 5); t_oil = at("l03", 7); t_sp = at("l03", 9); t_fu = at("l03", 15); T4 = at("l04")
    def wall(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (40, 20, 16)), (1, (16, 8, 10))], y0=0, y1=1920)
        with V(1.0) as cc:
            for k in range(26):                                                          # lac drips thicken
                x = 40 + 40 * k; L = 200 + 900 * ramp(t, T3 + 0.08 * (k % 9), 2.6) * (0.5 + 0.5 * h01(k, 21))
                cc.drawLine(x, 0, x, L, stroke(mix((120, 60, 20), LAC, h01(k, 22)), 200, 10 + 8 * h01(k, 23))); glow(cc, x, L, 7, (255, 220, 160), 0.7)
            if t > t_sp:
                u = ramp(t, t_sp, 0.5, "in"); sx, sy = 540, lerp(300, 1100, u); glow(cc, sx, sy, 8, (255, 240, 200), 1.0); halo(cc, sx, sy, 80, (255, 180, 90), 0.8)
            if t > t_fu: halo(cc, 540, 1100, 1200 * ramp(t, t_fu - 0.1, 0.5), (255, 110, 40), 0.85)
    F.shot("3 wall", T3, wall, keys(T3, (T3, (540, 700, 1.3)), (t_oil, (540, 900, 1.1), "inout"), (t_sp, (540, 900, 1.15), "inout"), *punch(t_fu, 1.4, 540, 1050), (T4, (540, 1050, 1.45), "lin")),
           shake=[(t_fu, 32, 0.5)], flash=(t_fu, (255, 160, 80)), tin="cut", amb="amb_palace")
    sfx(t_lac, "tick", 0.4); sfx(t_wax, "tick", 0.4); sfx(t_oil, "tick", 0.4); sfx(t_sp, "glint", 0.5); sfx(t_fu, "whoosh_deep", 0.55)

    # ---- l04  But their uncle Vidura sent a warning, / in a riddle only Yudhishthira understood.
    t_vi = at("l04", 3); t_wa = at("l04", 6); t_ri = at("l04", 9); t_yu = at("l04", 11); t_un = at("l04", 12); T5 = at("l05")
    def warn(c, t, V):
        room(c, t, V, gold=0.2)
        with V(1.0) as cc:
            q = dict(torso=8, neck=12, eye=0.8, brow=0.6, look=(4, 2), beard=True, hip_f=-6, hip_b=6, sh_f=lerp(-20, -70, ramp(t, t_wa - 0.3, 0.4)), el_f=-50, hand_f="open", sh_b=-10, el_b=-40)
            person(cc, q, 260, FL - 312 * 1.5, 1.5, t, 1.0, (230, 220, 255), (4, -3), turban)
            hero(cc, stand(0, t), 820, FL - 312 * 1.5 + 40, 1.5, t, -1.0, PAN[0])
            glyphs(cc, 360, FL - 620, 760, FL - 640, t, t_ri - 0.2, 8)
            if t > t_un: halo(cc, 790, FL - 650, 220, PAN[0], 0.6 * pulse(t, t_un, 0.05, 0.9))
    F.shot("4 warn", T4, warn, keys(T4, (T4, (300, 900, 1.4)), (t_wa, (380, 900, 1.25), "inout"), (t_ri, (540, 880, 1.0), "inout"), (t_yu, (760, 870, 1.25), "inout"), (T5, (780, 860, 1.3), "lin")), tin=("whip", 1, 0), amb="amb_palace")
    sfx(t_wa, "breath_sigh", 0.35); sfx(t_ri, "shimmer", 0.45); sfx(t_un, "bell_soft", 0.45)

    # ---- l05  A digger came in secret. / Night after night, / he dug a tunnel under the floor.
    t_dg = at("l05", 1); t_ni = at("l05", 5); t_tu = at("l05", 11); T6 = at("l06")
    def dig(c, t, V):
        d = 0.08 + 0.55 * ramp(t, t_ni - 0.2, T6 - t_ni + 0.2, "lin")
        x0, x1, ty = under(c, t, V, dig=d)
        with V(1.0) as cc:
            sw = math.sin(t * 7); p = dict(torso=30, neck=10, sh_f=lerp(-150, -60, 0.5 + 0.5 * sw), el_f=-20, hand_f="fist", sh_b=lerp(-140, -70, 0.5 + 0.5 * sw), el_b=-30, hand_b="fist", hip_f=-70, kn_f=100, hip_b=-10, kn_b=90)
            sx = x1 - 120; silhouette(cc, p, sx, ty + 90 - 312 * 0.5, 0.5, t, "warrior", 1.0, col((10, 8, 10)), 0)
            hx, hy = sx + 80, ty - 30 + 20 * sw; cc.drawLine(hx, hy, hx + 50, hy + 30, stroke((200, 160, 110), 200, 4))
            if 0.5 + 0.5 * sw > 0.9: puff(cc, x1 - 10, ty + 20, t, t - 0.1, 0.4)
            with_moon = 0.5 + 0.5 * math.sin((t - t_ni) * 6)
            glow(cc, 900, 700, 30, (230, 235, 255), 0.5 * with_moon if t > t_ni else 0.3, core=False)
    F.shot("5 dig", T5, dig, keys(T5, (T5, (400, 1300, 1.2)), (t_ni, (520, 1100, 0.85), "inout"), (t_tu, (620, 1350, 1.05), "inout"), (T6, (680, 1360, 1.1), "lin")), tin="dip", amb="amb_night")
    for k in range(5): sfx(t_dg + 0.5 + 0.6 * k, "footstep_dirt", 0.35)
    sfx(t_ni, "tick", 0.4); sfx(t_tu, "drum_low", 0.4)

    # ---- l06  For a whole year, / the brothers smiled and waited.
    t_yr = at("l06", 3); t_sm = at("l06", 6); t_wt = at("l06", 8); T7 = at("l07")
    def year(c, t, V):
        time_hill(c, t, V, T6, rate=1.6)
        with V(1.0) as cc:
            lac_house(cc, 540, 0.55, t, 0.0, 0.6)
            five(cc, (160, 300, 780, 900, 1010), 0.95, t, 1.0, ramp(t, t_sm - 0.2, 0.5))
    F.shot("6 year", T6, year, keys(T6, (T6, (540, 900, 0.9)), (t_sm, (540, 1150, 1.05), "inout"), (T7, (540, 1180, 1.1), "lin")), tin="dip", amb="amb_cosmic")
    sfx(t_yr, "riser", 0.3, dur=0.8); sfx(t_sm, "bell_soft", 0.3); sfx(t_wt, "tick", 0.35)

    # ---- l07  Then one night, Bhima set the house on fire. / With the man sent to burn them still inside.
    t_bh = at("l07", 3); t_fi = at("l07", 8); T7b = at("l07", 9); t_man = at("l07", 11); t_in = at("l07", 17); T8 = at("l08")
    def torch(c, t, V):
        b = ramp(t, t_fi - 0.2, 0.8); varana(c, t, V, night=1.0, fire=b)
        with V(1.0) as cc:
            lac_house(cc, 640, 1.0, t, b, 1.0)
            th = ramp(t, t_bh, max(0.3, t_fi - t_bh - 0.1)); p = dict(torso=-6, neck=-4, sh_f=lerp(-120, -60, th), el_f=-20, hand_f="fist", sh_b=-20, el_b=-50, hand_b="fist", hip_f=-20, kn_f=10, hip_b=16, kn_b=6, eye=1.0, brow=0.9, look=(5, 0), flutter=8)
            y = FL - 312 * 1.5 + 40; hero(cc, p, 180, y, 1.5, t, 1.0, PAN[1]); hx, hy = ashw(p, 180, y, 1.5, 1, "hand_f")
            if t < t_fi: flame(cc, hx, hy - 20, 1.2, t, 1.0, 2, (255, 170, 70))
    F.shot("7 torch", T7, torch, keys(T7, (T7, (220, 1000, 1.4)), (t_bh, (260, 950, 1.3), "inout"), *punch(t_fi, 0.95, 540, 1100), (T7b, (540, 1100, 0.92), "lin")), shake=[(t_fi, 28, 0.6)], tin="dip", amb="amb_night")
    sfx(t_bh, "swish_soft", 0.4); sfx(t_fi, "whoosh_deep", 0.55); sfx(t_fi, "boom_sub", 0.4)
    WIN = (640, FL - 20 - 380 + 150)
    def inside(c, t, V):
        varana(c, t, V, night=1.0, fire=1.0)
        with V(1.0) as cc: lac_house(cc, 640, 1.0, t, 0.4, 1.0, shadow=ramp(t, t_man - 0.2, 0.5))
    F.shot("7b inside", T7b, inside, keys(T7b, (T7b, (WIN[0], WIN[1] + 100, 1.4)), (t_man, (WIN[0], WIN[1], 2.0), "inout"), *punch(t_in, 2.5, WIN[0], WIN[1] - 20), (T8, (WIN[0], WIN[1] - 20, 2.6), "lin")),
           shake=[(t_in, 20, 0.4)], tin="cut", amb="amb_night")
    sfx(t_man, "heartbeat", 0.5); sfx(t_in, "drum_low", 0.55)

    # ---- l08  The brothers and their mother / ran through the tunnel, / into the dark forest.
    t_mo = at("l08", 4); t_ran = at("l08", 5); t_dk = at("l08", 11); T9 = at("l09")
    def run(c, t, V):
        x0, x1, ty = under(c, t, V, dig=1.0, fire=1.0, lamp=0.4)
        with V(1.0) as cc:
            u = ramp(t, T8, T9 - T8 + 0.3, "lin"); lead = lerp(150, 1300, u)
            for k in range(6):
                x = lead - 130 * k; p = run_pose(walk_ph(t, 0, 2.4) + 0.17 * k); p.update(eye=1.0, brow=0.6, look=(5, 0), hand_f="fist", hand_b="fist")
                if k == 5: kunti(cc, x, 0.5, t, 1.0, 0.0, ty + 88 - FL)
                else: hero(cc, p, x, ty + 88 - 312 * 0.5 + 20, 0.5, t, 1.0, PAN[k])
            if t > t_dk:
                for k in range(6): fill(cc, P((1300 + 80 * k, GROUND_Y), (1330 + 80 * k, GROUND_Y - 260 - 40 * (k % 2)), (1360 + 80 * k, GROUND_Y)), col((10, 12, 14)))
    F.shot("8 run", T8, run, keys(T8, (T8, (300, 1300, 1.3)), (t_ran, (500, 1320, 1.15), "inout"), (t_dk, (1100, 1250, 1.0), "inout"), (T9, (1250, 1250, 1.0), "lin")), tin="dip", amb="amb_night")
    for k in range(6): sfx(t_ran + 0.3 * k, "footstep_dirt", 0.35)
    sfx(t_dk, "wind_gust", 0.4)

    # ---- l09  In the morning, / the town found bodies in the ashes.
    t_mn = at("l09", 2); t_bod = at("l09", 6); t_as = at("l09", 9); T10 = at("l10")
    def ashes(c, t, V):
        varana(c, t, V, night=0.2, dawn=1.0)
        with V(1.0) as cc:
            lac_house(cc, 540, 1.0, t, 0.0, 0.0, ruin=1.0)
            for k, x in enumerate((380, 520, 660)):
                if t > t_bod: hero(cc, lying_pose(t, 0.7, 0.0), x, FL - 28, 0.6, t, 1.0, (140, 120, 120), ink=col((10, 8, 10), 255 * ramp(t, t_bod + 0.15 * k, 0.4)))
            for k, x in enumerate((90, 980)):
                q = dict(torso=10, neck=14, eye=0.8, brow=0.8, look=(0, 3), hip_f=-6, hip_b=6, sh_f=-40, el_f=-80, hand_f="open", sh_b=-10, el_b=-40)
                person(cc, q, x, FL - 312 * 1.1, 1.1, t, 1.0 if k == 0 else -1.0, (200, 200, 220), (4, -3), turban)
        with V(1.3) as cc: ash_drift(cc, t, 20, (200, 190, 190), 0.5, 7, 0.6, 0, 1920, 1.0)
    F.shot("9 ashes", T9, ashes, keys(T9, (T9, (540, 900, 0.9)), (t_bod, (540, 1250, 1.2), "inout"), (t_as, (540, 1280, 1.3), "inout"), (T10, (540, 1290, 1.32), "lin")), tin="dip", amb="amb_battlefield")
    sfx(t_mn, "wind_gust", 0.4); sfx(t_bod, "drum_low", 0.45)

    # ---- l10  Duryodhana believed his cousins were dead. / He was wrong.
    t_be = at("l10", 1); t_de = at("l10", 5); t_wr = at("l10", 8); T11 = at("l11")
    def believed(c, t, V):
        room(c, t, V, gold=0.5); cover(c, V, (90, 0, 0), 0.35 * ramp(t, t_wr, 0.2))
        with V(1.0) as cc:
            throne(cc, 540, FL - 20, 1.3, 1.0, 1.0); duryo(cc, 540, 1.6, t, -1.0, 0.0, 1.0 - ramp(t, t_wr - 0.1, 0.3))
            if t > t_wr: halo(cc, 520, FL - 620, 400, (255, 60, 50), 0.6 * pulse(t, t_wr, 0.05, 0.8))
    F.shot("10 believed", T10, believed, keys(T10, (T10, (540, 1000, 1.0)), (t_de, (540, 820, 1.35), "inout"), *punch(t_wr, 1.7, 520, 760), (T11, (520, 760, 1.75), "lin")), shake=[(t_wr, 32, 0.5)], tin="cut", amb="amb_palace")
    sfx(t_de, "bell_soft", 0.35); sfx(t_wr, "boom_sub", 0.55)

    # ---- l11  They came back. / And the war came with them.
    t_bk = at("l11", 2); t_war = at("l11", 5); T12 = at("l12")
    def back(c, t, V):
        battlefield(c, t, V, sag=0.8); cover(c, V, (60, 10, 0), 0.25 * ramp(t, t_war, 0.5))
        with V(1.0) as cc:
            u = ramp(t, T11, T12 - T11, "lin")
            for k in range(5):
                p = walk(walk_ph(t, T11, 1.3) + 0.2 * k, 1.0); p.update(eye=1.0, brow=0.8, look=(5, 0), hand_f="fist", hand_b="fist")
                hero(cc, p, lerp(-200, 260, u) + 150 * k, FL - 312 * 1.2 + 40, 1.2, t, 1.0, PAN[k])
            if t > t_war: halo(cc, 540, FL - 400, 700, (255, 110, 50), 0.4 * ramp(t, t_war, 0.4))
    F.shot("11 back", T11, back, keys(T11, (T11, (400, 1150, 1.1)), (t_bk, (540, 1100, 1.0), "inout"), *punch(t_war, 0.9, 540, 1100), (T12, (540, 1100, 0.88), "lin")), shake=[(t_war, 30, 0.5)], tin=("whip", 1, 0), amb="amb_battlefield")
    sfx(t_bk, "footstep_dirt", 0.4); sfx(t_bk + 0.4, "footstep_dirt", 0.4); sfx(t_war, "drum_low", 0.55)

    # ---- l12  Krishna says: weapons cannot cut the self. / Fire cannot burn it.
    t_wp = at("l12", 2); t_fr = at("l12", 7); T13 = at("l13"); KRX, KRS = 600, 2.1
    def verse(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_fr - 0.2, 0.6); halo(cc, KRX - 200, 900, 400, GOLD, 0.4 + 0.2 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3 + 0.2 * g, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, KRIM, 4.4)
            if t > t_fr: flame(cc, KRX - 330, 1150, 2.0, t, g, 4, (255, 190, 110))
    F.shot("12 krishna", T12, verse, keys(T12, (T12, (600, 900, 1.15)), (t_wp, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_fr, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (540, 1180, 0.88)), (D - 1.0, (540, 1160, 0.93), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_night")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

#!/usr/bin/env python3
"""s032 "Five snoozes..." re-edit on the p25 kit (Fable, 11 Dec 2026). Script, voice, captions and timing are the
approved ones already in episodes/s032; ONLY the picture is new: the problem is shown (a bell, a hand that silences it,
a sleeper), the "grip" of Gita 18.35 is a giant shadow hand whose five fingers are sleep, fear, grief, despair, pride,
and the idea-object is the morning light. New set (dawn bedchamber), new props, new staging: nothing from older Shorts.
run:  .venv/bin/python tools/build_s032_p25.py episodes/s032 [--fps 60 --out episodes/s032/picture_p25.mp4] [--stills ..] [--check] [--cues]"""
import math, sys
from pathlib import Path
import numpy as np, skia
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
from p25 import _rr, _stroke_path
FLOOR = 1420; VIOLET = (150, 110, 255); SHADOW = col((14, 8, 34), 240)

# ================================================================== set: the bedchamber
def room(c, t, V, sun=0.5, night=0.0, curtain=0.0, light=0.0):
    with V(0.0) as cc:
        if night > 0.5: gradient_rect(cc, W, H, [(0, (10, 12, 40)), (0.6, (30, 34, 86)), (1, (16, 16, 44))], y0=0, y1=1920)
        else: gradient_rect(cc, W, H, [(0, (70, 40, 110)), (0.3, (214, 96, 90)), (0.55, (255, 176, 96)), (1, (255, 214, 140))], y0=200 - 300 * sun, y1=1300)
    with V(0.25) as cc:
        if night > 0.5: stars(cc, W, H, t, n=60, a=0.9); disc(cc, 800, 520, 90, (236, 240, 255), halo=3.6)
        else: disc(cc, 770, lerp(930, 470, sun), 130, (255, 244, 200), halo=3.2); halo(cc, 770, lerp(930, 470, sun), 420, (255, 190, 90), 0.35 + 0.3 * light)
    with V(0.85) as cc:
        wall = skia.Path(); wall.addRect(skia.Rect(-2000, -2000, 3200, 3400)); arch = skia.Path(); arch.moveTo(560, 960); arch.lineTo(560, 520)
        arch.cubicTo(560, 380, 700, 330, 760, 250); arch.cubicTo(820, 330, 960, 380, 960, 520); arch.lineTo(960, 960); arch.close(); wall.addPath(arch); wall.setFillType(skia.PathFillType.kEvenOdd)
        fill(cc, wall, col((26, 20, 52) if night > 0.5 else (64, 26, 56))); cc.drawPath(arch, rim_paint(6, col((255, 200, 130), 220)))
        for k in range(14): a = k / 13; dot(cc, lerp(520, 1000, a), 1000 + 10 * math.sin(k), 5, GOLD if k % 2 else CYAN, 0.8)
        for i in range(-6, 16):                                                # wall pattern
            for j in range(-2, 10): dot(cc, i * 150 + (j % 2) * 75, 120 + j * 150, 2.4, (255, 190, 140), 0.16)
        fill(cc, P((540, 960), (980, 960), (990, 990), (530, 990)), col((30, 14, 30)))
        cw = 205 * curtain                                                      # curtains
        for sd, x0 in ((1, 552), (-1, 968)):
            pts = [(x0, 250), (x0 + sd * (30 + cw), 250), (x0 + sd * (30 + cw + 16 * math.sin(t * 1.3)), 1000), (x0, 1000)]
            fill(cc, P(*pts), col((110, 30, 60), 244)); cc.drawLine(pts[1][0], 250, pts[2][0], 1000, skia.Paint(Color=col((255, 190, 130), 200), StrokeWidth=4, AntiAlias=True))
        cc.drawLine(300, -400, 300, 380, skia.Paint(Color=col((20, 12, 26)), StrokeWidth=5)); fill(cc, P((270, 380), (330, 380), (348, 440), (300, 470), (252, 440)), col((20, 12, 26)))
        glow(cc, 300, 430, 16, AMBER, 0.25 + 0.75 * night); halo(cc, 300, 430, 150, (255, 160, 70), 0.4 * night)
        if light > 0:
            light_rays(cc, 760, 300, 300, 1500, (255, 214, 130), a=0.5 * light, n=6, t=t, tilt=-0.22)
    with V(1.0) as cc:
        fill(cc, P((-3000, FLOOR), (4000, FLOOR), (4000, 3400), (-3000, 3400)), col((18, 10, 22)))
        cc.drawLine(-3000, FLOOR, 4000, FLOOR, skia.Paint(Color=col((255, 180, 130), 110), StrokeWidth=3))
        sh = skia.GradientShader.MakeLinear([skia.Point(0, FLOOR), skia.Point(0, FLOOR + 260)], [col((200, 110, 90), 90 + int(90 * light)), col((200, 110, 90), 0)], [0, 1])
        cc.drawRect(skia.Rect(-3000, FLOOR, 4000, FLOOR + 260), skia.Paint(Shader=sh))
def room_fg(c, t, V):
    with V(1.3) as cc:
        fill(cc, P((1230 + 16 * math.sin(t), -900), (1700, -900), (1700, 3200), (1260 + 22 * math.sin(t * 0.9 + 1), 3200)), col((12, 6, 16)))
    with V(1.25) as cc:
        for i in range(16):
            x = 100 + h01(i, 31) * 900 + 30 * math.sin(t * 0.6 + i); y = (h01(i, 47) * 1700 - t * (14 + 26 * h01(i, 3))) % 1700
            dot(cc, x, y, 1.8 + 2.2 * h01(i, 2), GOLD, 0.3 + 0.35 * abs(math.sin(t * 1.3 + i)))
def bed(c):
    rig = Rig()
    rig.add(c, P((200, 1186), (950, 1186), (960, 1246), (190, 1246)))                                  # mattress
    rig.add(c, P((176, 880), (206, 840), (236, 880), (236, 1250), (176, 1250)))                        # headboard
    rig.add(c, P((930, 1060), (966, 1060), (966, 1250), (930, 1250)))                                  # footboard
    for x in (196, 560, 924): rig.add(c, P((x - 16, 1246), (x + 16, 1246), (x + 10, FLOOR), (x - 10, FLOOR)))
    rig.add(c, oval(322, 1170, 92, 30))                                                                # pillow
    rig.later(c, lambda cc: ([dot(cc, 206, 900 + k * 60, 6, GOLD if k % 2 else CYAN) for k in range(5)], [dot(cc, 260 + k * 76, 1218, 4.5, AMBER) for k in range(9)]))
    rig.draw(c, rim=col((255, 196, 140)), light=(3, -3))
BELL = (112, 1010)
def bell(c, t, ring=0.0, hit=0.0):
    """a brass waking-bell on a bedside stand; ring 0..1 shakes it and throws sound arcs"""
    rig = Rig(); rig.add(c, P((56, 1124), (168, 1124), (160, 1146), (64, 1146))); rig.add(c, P((100, 1146), (124, 1146), (136, FLOOR), (88, FLOOR)))
    rig.draw(c, rim=col((255, 196, 140)))
    c.save(); c.translate(BELL[0], BELL[1] - 78); c.rotate(11 * math.sin(t * 44) * ring * (1 - hit)); c.translate(0, 6 * hit)
    rg = Rig(); b = skia.Path(); b.moveTo(-14, 0); b.cubicTo(-22, 34, -60, 60, -66, 120); b.lineTo(66, 120); b.cubicTo(60, 60, 22, 34, 14, 0); b.close()
    rg.add(c, b); rg.add(c, oval(0, -10, 16, 16)); rg.add(c, oval(14 * math.sin(t * 44) * ring, 130, 13, 13))
    rg.later(c, lambda cc: ([dot(cc, -44 + k * 22, 104, 5, GOLD) for k in range(5)], cc.drawLine(-52, 86, 52, 86, skia.Paint(Color=col(GOLD, 200), StrokeWidth=3, AntiAlias=True))))
    rg.draw(c, rim=col((255, 214, 120)), rw=5, ink=col((60, 38, 14)), light=(3, -3)); c.restore()
    if ring > 0.05 and hit < 0.5:
        for k in range(3):
            u = ((t * 2.6 + k / 3) % 1.0); r = 90 + 150 * u
            for sd in (-1, 1):
                a = skia.Path(); a.addArc(skia.Rect(BELL[0] - r, BELL[1] - r, BELL[0] + r, BELL[1] + r), -28 if sd > 0 else 152, 56)
                c.drawPath(a, skia.Paint(Color=col((255, 220, 130), 220 * (1 - u) * ring), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap))
        halo(c, BELL[0], BELL[1], 190, (255, 200, 90), 0.45 * ring)
def tally(c, n, t, x=60, y=820):
    for k in range(5):
        on = k < n; dot(c, x + k * 34, y, 8 if on else 5, (255, 120, 90) if on else (120, 90, 110), 1.0 if on else 0.5)
HIPX, HIPY = 590, 1150
def sleeper(c, t, pose, cover=0.6, slip=0.0, lit=(3, -3), blanket=True):
    rig = Rig(); c.save(); c.translate(HIPX, HIPY)
    base = dict(root=-90, shawl=False, hip_f=-4, kn_f=6, hip_b=4, kn_b=-2, ft_f=-60, ft_b=-50, sh_f=36, el_f=-70, sh_b=30, el_b=-50, neck=-6, flutter=0)
    base.update(pose); human(c, rig, base, "traveller", t, seed=7); c.restore(); rig.draw(c, rim=col((255, 210, 160)), light=lit)
    if blanket and slip < 1:
        c.save(); c.translate(150 * slip, 230 * slip * slip); c.rotate(16 * slip, 940, 1200)
        xc = lerp(560, 392, cover); br = 5 * math.sin(t * 1.6)
        b = skia.Path(); b.moveTo(xc, 1196); b.lineTo(xc - 6, 1104 - br); b.cubicTo(xc + 120, 1070 - br, 700, 1096, 800, 1086); b.cubicTo(860, 1080, 920, 1060, 948, 1100); b.lineTo(972, 1300); b.cubicTo(800, 1270, 600, 1290, xc + 10, 1262); b.close()
        fill(c, b, col((92, 28, 56), 255 * (1 - slip * 0.3))); c.drawPath(b, rim_paint(4, col((255, 186, 140), 230)))
        for k in range(6): dot(c, xc + 40 + k * 84, 1236 + 8 * math.sin(k * 1.3), 4.5, GOLD, 0.9)
        c.restore()
def shadow_shape(c, paths):
    """one hand, one outline: every rim first, then every fill"""
    for p_ in paths: c.drawPath(p_, rim_paint(5, col(VIOLET, 215)))
    for p_ in paths: fill(c, p_, col((36, 22, 78)))                   # lighter than the dark behind it, so the hand reads as a mass
def grip(c, t, g=1.0, close=0.0, squeeze=0.0):
    """the shadow hand behind the bed: slides in from the dark (g), its claw comes down over the sleeper (close)"""
    if g <= 0.01: return
    c.save(); c.translate(-760 * (1 - E(g, "out")), 0); paths = [_rr(skia.Rect(-700, 380, 210, 820), 150)]; tips = []
    for i in range(5):                                             # fingers side by side, reaching right, curling down at the tips
        pts = chain(150, 430 + i * 72, -98 + i * 7 + 2.5 * math.sin(t * 1.4 + i), 6, (78, 92, 98, 90, 72)[i], 3 + (13 + 3 * squeeze) * close, 1.5, t + i, 2.0, 0.7)
        paths.append(ribbon(pts, 84, 34)); tips.append(pts[-1])
    paths.append(ribbon(chain(110, 800, -40, 3, 78, 12 + 14 * close, 2, t, 2), 90, 40))           # thumb
    shadow_shape(c, paths)
    for x, y in tips: glow(c, x, y, 8, VIOLET, 0.8)
    c.restore()
def glyph(c, k, x, y, s=1.0, a=1.0):
    """five small signs: sleep, fear, grief, despair, pride"""
    if a <= 0.02: return
    c.save(); c.translate(x, y); c.scale(s, s); halo(c, 0, 0, 90, (255, 190, 90), 0.5 * a)
    c.drawCircle(0, 0, 46, skia.Paint(Color=col((30, 16, 40), 255 * a), AntiAlias=True)); c.drawCircle(0, 0, 46, rim_paint(4, col(GOLD, 255 * a)))
    g = skia.Paint(Color=col((255, 214, 120), 255 * a), AntiAlias=True); st = skia.Paint(Color=col((255, 214, 120), 255 * a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap)
    if k == 0:   m = skia.Path(); m.addCircle(0, 0, 26); m.addCircle(12, -8, 22); m.setFillType(skia.PathFillType.kEvenOdd); c.save(); c.clipPath(oval(0, 0, 26, 26), doAntiAlias=True); c.drawPath(m, g); c.restore()
    elif k == 1: e = skia.Path(); e.moveTo(-28, 0); e.quadTo(0, -26, 28, 0); e.quadTo(0, 22, -28, 0); c.drawPath(e, st); c.drawCircle(0, 0, 8, g)
    elif k == 2: d = skia.Path(); d.moveTo(0, -28); d.cubicTo(20, 0, 18, 24, 0, 24); d.cubicTo(-18, 24, -20, 0, 0, -28); c.drawPath(d, g)
    elif k == 3: sp = skia.Path(); sp.moveTo(-22, -22); sp.lineTo(-6, -4); sp.lineTo(4, -14); sp.lineTo(22, 20); sp.moveTo(22, 20); sp.lineTo(6, 16); sp.moveTo(22, 20); sp.lineTo(20, 2); c.drawPath(sp, st)
    else:        c.drawPath(P((-26, 18), (26, 18), (28, -16), (14, 0), (0, -24), (-14, 0), (-28, -16)), g)
    c.restore()
def giant_hand(c, t, curls, g=1.0, squeeze=0.0, glyphs=None, flash=()):
    """the same grip, huge, over a tiny sleeper: one finger per word of the verse"""
    c.save(); c.translate(0, -1000 * (1 - E(g, "out")))
    palm = skia.Path(); palm.moveTo(170, 470); palm.cubicTo(150, 120, 330, -700, 540, -700); palm.cubicTo(750, -700, 930, 120, 910, 470); palm.cubicTo(700, 560, 380, 560, 170, 470); palm.close()
    paths = [palm]; tips = []
    for i in range(5):
        cu = curls[i]; sp = (i - 2) * 22
        pts = chain(540 + (i - 2) * 150, 450, sp * (1 - 0.3 * cu), 6, (128 - abs(i - 2) * 12) * (1 - 0.08 * cu), -(i - 2) * (7.5 + 1.5 * squeeze) * cu + (5 * cu if i == 2 else 0), 2.0, t + i, 1.6, 0.6)
        paths.append(ribbon(pts, 124, 58)); tips.append(pts[-1])
    shadow_shape(c, paths)
    for i in range(5):                                             # knuckle lines so it reads as a hand
        x = 540 + (i - 2) * 150; c.drawLine(x - 40, 452, x + 40, 452, skia.Paint(Color=col(VIOLET, 110), StrokeWidth=4, AntiAlias=True))
    for i, (x, y) in enumerate(tips):
        if glyphs: glyph(c, i, x, y + 20, 1.0 + 0.5 * (flash[i] if flash else 0), glyphs[i])
    c.restore(); return tips
def void(c, t, V, glowc=1.0):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (24, 20, 70)), (0.55, (86, 52, 140)), (1, (30, 18, 56))], y0=0, y1=1920)
    with V(0.3) as cc: stars(cc, W, H, t, n=70, a=0.7); halo(cc, 540, 520, 700, (120, 90, 220), 0.35)
    with V(1.0) as cc:
        halo(cc, 540, 1240, 460, (255, 170, 80), 0.5 * glowc)
        rig = Rig(); rig.add(cc, P((270, 1296), (840, 1296), (850, 1340), (260, 1340))); rig.add(cc, oval(345, 1284, 70, 22))
        for x in (290, 820): rig.add(cc, P((x - 10, 1340), (x + 10, 1340), (x + 6, 1400), (x - 6, 1400)))
        cc.save(); cc.translate(560, 1262); cc.scale(0.85, 0.85)
        human(cc, rig, dict(root=-90, shawl=False, torso=8, neck=8, hip_f=-38, kn_f=72, hip_b=-26, kn_b=58, ft_f=-40, ft_b=-40, sh_f=30, el_f=-84, sh_b=24, el_b=-70, eye=0.0, flutter=0), "traveller", t, seed=7); cc.restore()
        rig.draw(cc, rim=col((255, 200, 150), 255 * max(0.25, glowc)), rw=3.2)

def terrace(c, t, V, dark=0.0, talk=1.0, point=0.0):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (26, 30, 90)), (0.45, (150, 70, 130)), (0.75, (255, 170, 110)), (1, (60, 30, 60))], y0=0, y1=1500)
    with V(0.2) as cc: disc(cc, 640, 780, 270, (255, 232, 170), halo=2.2, a=1 - 0.7 * dark); stars(cc, W, 500, t, n=40, a=0.5)
    with V(0.5) as cc:
        for i in range(-2, 9):
            x = i * 210 + 60; hgt = 200 + 160 * h01(i, 3); fill(cc, P((x - 60, 1500), (x - 60, 1300 - hgt * 0.4), (x - 20, 1300 - hgt * 0.6), (x, 1300 - hgt), (x + 20, 1300 - hgt * 0.6), (x + 60, 1300 - hgt * 0.4), (x + 60, 1500)), col((70, 36, 90)))
            dot(cc, x, 1296 - hgt, 4, GOLD, 0.8)
    if dark > 0:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-3000, -3000, 4000, 5000), skia.Paint(Color=skia.Color(6, 4, 20, int(215 * dark))))
    with V(0.85) as cc:
        for x in (-140, 1180):
            fill(cc, P((x - 60, -900), (x + 60, -900), (x + 60, 3000), (x - 60, 3000)), col((30, 14, 40)))
            for k in range(8): dot(cc, x + (48 if x < 0 else -48), 200 + k * 150, 5, GOLD, 0.7)
    with V(1.0) as cc:
        fill(cc, P((-3000, FLOOR), (4000, FLOOR), (4000, 3400), (-3000, 3400)), col((16, 8, 24)))
        for k in range(20): dot(cc, -300 + k * 90 + 20 * math.sin(k * 3.0), FLOOR + 40 + 30 * math.sin(k * 1.7), 4, CYAN, 0.25 + 0.5 * abs(math.sin(t * 1.4 + k)))
        halo(cc, 650, 820, 300, (255, 220, 150), 0.35 + 0.25 * dark)
        rig = Rig(); cc.save(); cc.translate(650, FLOOR - 312 * 1.2); cc.scale(1.2, 1.2); g = math.sin(t * 1.9)
        human(cc, rig, dict(crown="peacock", beard=False, torso=3, neck=4 + 3 * g, jaw=10 * talk * abs(math.sin(t * 9.5)), eye=0.85, look=(-3, 2), smile=0.5, sh_f=lerp(-24, -66, point) + 6 * g, el_f=lerp(-70, -96, point) - 8 * g, wr_f=-24, hand_f="open",
                            sh_b=24, el_b=-70, hand_b="fist", hip_f=-6, hip_b=6, flutter=5), "traveller", t, seed=11)
        cc.restore(); rig.draw(cc, rim=col((255, 226, 150)), rw=4.6, light=(-4, -3))
        embers(cc, W, H, t, n=14, rgb=GOLD)
    with V(1.35) as cc:                                                         # Arjuna listens, close to the lens
        rig = Rig(); cc.save(); cc.translate(190, 1540); cc.scale(1.45, 1.45)
        human(cc, rig, dict(crown="prince", torso=4, neck=-8 + 2 * math.sin(t * 1.3), sh_f=10, el_f=-30, sh_b=20, el_b=-20, eye=1.0, look=(4, -3)), "traveller", t, seed=13); cc.restore()
        rig.draw(cc, rim=col((120, 170, 255), 200), ink=col((8, 6, 16)), light=(3, -2))

# ================================================================== the film
def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def slap_arm(s): return dict(sh_f=lerp(232, 206, s), el_f=lerp(-34, -8, s), hand_f="open")
    def scene(c, t, V, pose, sun=0.5, night=0.0, ring=0.0, hit=0.0, n=0, cover=0.6, slip=0.0, g=0.0, close=0.0, squeeze=0.0, curtain=0.15, light=0.0, blanket=True, show_tally=True):
        room(c, t, V, sun, night, curtain, light)
        with V(1.0) as cc:
            bed(cc); bell(cc, t, ring, hit)
            if show_tally and n: tally(cc, n, t)
            sleeper(cc, t, pose, cover, slip, blanket=blanket)
            grip(cc, t, g, close, squeeze)                                   # the shadow reaches over him
        room_fg(c, t, V)
    # ---- l01  Five snoozes, / and you already hate yourself before eight? / The Gita describes a grip that won't let go of sleep.
    t_and = at("l01", 2); t_gita = at("l01", 9); t_grip = at("l01", 13); t2 = at("l02")
    SL0 = [0.22 + k * 0.26 for k in range(5)]                                    # five quick slaps in the hook
    def hook(c, t, V):
        n = sum(1 for s in SL0 if t >= s + 0.08); nxt = min([s for s in SL0 if t < s + 0.14], default=None)
        s = 0.0 if nxt is None else E((t - (nxt - 0.12)) / 0.2, "in") * (1 - E((t - nxt - 0.08) / 0.06, "out")) ; hit = max(pulse(t, s_ + 0.08, 0.03, 0.14) for s_ in SL0)
        scene(c, t, V, dict(slap_arm(max(s, hit)), eye=0.0, brow=0.6, neck=-10), sun=0.75, ring=1.0, hit=hit, n=n, cover=0.75)
    F.shot("hook", 0, hook, [(0, (150, 1010, 2.7)), (0.5, (160, 1000, 2.5), "lin"), (t_and, (330, 1040, 1.75), "inout")], shake=[(s + 0.08, 14, 0.12) for s in SL0], amb="amb_palace")
    for k in range(6): sfx(k * 0.2, "bell_soft", 0.3, freq_hz=880.0, dur=0.5)
    for s in SL0: sfx(s + 0.08, "hand_clench", 0.5)
    def hate(c, t, V):
        u = ramp(t, t_and, 0.5, "back"); fr = math.sin(t * 13) * 5
        scene(c, t, V, dict(torso=52 * u, neck=14 + fr, eye=1.1, brow=1.0, jaw=8, sh_f=lerp(36, -150, u) + fr, el_f=lerp(-70, -128, u), hand_f="open", sh_b=lerp(30, -140, u) - fr, el_b=-130, hand_b="open"), sun=0.8, n=5, cover=0.25)
    F.shot("hate yourself", t_and, hate, [(0, (400, 1000, 1.7)), (t_gita - t_and, (420, 960, 2.05), "inout")], amb="amb_palace")
    def the_grip(c, t, V):
        g = ramp(t, t_gita + 0.2, 1.1); cl = ramp(t, t_grip - 0.1, 0.5, "back"); u = 1 - ramp(t, t_grip, 0.7)
        scene(c, t, V, dict(torso=52 * u, neck=14 * u, eye=1.3 * u, brow=-0.8, jaw=14 * u, look=(-6, -4), sh_f=lerp(36, -90, u), el_f=-80, hand_f="open", sh_b=30, el_b=-50), sun=0.8, n=5, cover=lerp(0.9, 0.25, u), g=g, close=cl, squeeze=pulse(t, t_grip, 0.1, 0.6))
    F.shot("a grip", t_gita, the_grip, [(0, (470, 1010, 1.5)), (t_grip - t_gita, (520, 940, 1.08), "inout"), (t2 - t_gita, (470, 980, 1.3), "inout")], tin=("whip", -1, 0), shake=[(t_grip, 34, 0.5)], amb="amb_palace")
    sfx(t_gita + 0.2, "riser", 0.3, dur=round(max(0.5, t_grip - t_gita - 0.2), 2)); sfx(t_grip + 0.5, "cloth_rustle", 0.4)
    # ---- l02  Every time, five more minutes... / and every time, the blanket back up to your shoulders.
    t_and2 = at("l02", 5); t_blank = at("l02", 9); t3 = at("l03")
    SL2 = [t2 + 0.55, at("l02", 2) + 0.75]
    def five_more(c, t, V):
        k = sum(1 for s in SL2 if t >= s); hit = max(pulse(t, s, 0.03, 0.22) for s in SL2); nxt = min([s for s in SL2 if t < s + 0.14], default=None)
        s = 0.0 if nxt is None else E((t - (nxt - 0.3)) / 0.3, "in"); ring = 1.0 if (nxt is not None) else max(0.0, 1 - (t - SL2[-1]) * 6)
        scene(c, t, V, dict(slap_arm(max(s, hit)), eye=0.0, brow=0.5), sun=kf(t, [(t2, 0.2), (SL2[0], 0.2), (SL2[0] + 0.35, 0.45, "out"), (SL2[1], 0.45), (SL2[1] + 0.35, 0.72, "out")]), ring=ring, hit=hit, n=1 + k * 2, cover=0.7, g=1.0, close=0.35)
    F.shot("five more minutes", t2, five_more, [(0, (200, 1010, 2.2)), (t_and2 - t2, (330, 980, 1.55), "inout")], tin=("whip", -1, 0), shake=[(s, 16, 0.15) for s in SL2], amb="amb_palace")
    for s in SL2: sfx(s - 0.5, "bell_soft", 0.32, freq_hz=880.0, dur=0.6); sfx(s, "hand_clench", 0.5); sfx(s + 0.05, "swish_long", 0.3)
    def blanket_up(c, t, V):
        u = ramp(t, t_blank - 0.25, 0.9)
        scene(c, t, V, dict(eye=0.0, smile=0.6 * u, neck=-6 - 8 * u, sh_f=lerp(36, 62, u), el_f=lerp(-70, -120, u), hand_f="fist"), sun=0.72, n=5, cover=lerp(0.1, 1.0, u), g=1.0, close=0.35 + 0.5 * u)
    F.shot("blanket back up", t_and2, blanket_up, [(0, (600, 1060, 1.6)), (t3 - t_and2, (470, 1070, 1.95), "inout")], amb="amb_palace")
    sfx(t_blank - 0.2, "cloth_rustle", 0.5)
    # ---- l03  Real tiredness needs rest. / This grip is different: even awake, you can't get up.
    t_this = at("l03", 4); t_awake = at("l03", 8) + 0.1; t_cant = at("l03", 11); t4 = at("l04")
    def real_rest(c, t, V):
        scene(c, t, V, dict(eye=0.0, smile=0.7, neck=-8 + 2 * math.sin(t * 1.6)), night=1.0, cover=0.85, curtain=0.1, show_tally=False)
        with V(1.0) as cc:
            for k in range(3):
                u = ((t * 0.5 + k / 3) % 1.0); sparkle(cc, 330 + 60 * u + 20 * math.sin(u * 6), 1060 - 230 * u, 16 + 22 * u, (200, 220, 255), 0.9 * (1 - u), rot=20 * k)
    F.shot("real rest", t3, real_rest, [(0, (520, 960, 1.2)), (t_this - t3, (440, 1020, 1.6), "inout")], tin="dip", amb="amb_night")
    def cant_rise(c, t, V):
        up = pulse(t, t_awake, 0.28, 0.5) * 0.55 + pulse(t, t_cant, 0.25, 0.6) * 0.75; push = max(pulse(t, t_awake + 0.3, 0.1, 0.5), pulse(t, t_cant + 0.28, 0.1, 0.8))
        scene(c, t, V, dict(torso=34 * up, neck=10 * up, eye=1.25, brow=-0.7 - 0.3 * push, jaw=6 + 10 * push, look=(-5, -6), sh_f=lerp(36, 4, up), el_f=-60, hand_f="open"), sun=0.82, n=5, cover=0.6, g=1.0, close=0.55 + 0.45 * push, squeeze=push)
    F.shot("can't get up", t_this, cant_rise, [(0, (430, 1050, 1.9)), (t_awake - t_this, (420, 1040, 2.1), "inout"), (t4 - t_this, (470, 1010, 1.6), "inout")], tin="dip", shake=[(t_awake + 0.3, 20, 0.35), (t_cant + 0.28, 30, 0.45)], amb="amb_palace")
    # ---- l04  Krishna: Partha, the grip by which the foolish cling to / sleep, fear, grief, despair and pride... / and never let go...
    W5 = [at("l04", 9), at("l04", 10), at("l04", 11), at("l04", 12), at("l04", 14)]; t_never = at("l04", 15); t5 = at("l05")
    F.shot("krishna", t4, lambda c, t, V: terrace(c, t, V, point=ramp(t, t4 + 0.2, 0.5, "back")), [(0, (500, 1010, 1.0)), (1.2, (520, 990, 1.05), "lin"), (W5[0] - 0.25 - t4, (660, 800, 1.9), "inout")], tin="dip", amb="amb_cosmic")
    sfx(t4 + 0.05, "bell_soft", 0.34); sfx(t4 + 0.1, "bloom_pad", 0.3)
    def five(c, t, V, squeeze=0.0):
        curls = [E((t - w) / 0.32, "back") if t >= w else 0.0 for w in W5]; left = 1 - sum(curls) / 5
        void(c, t, V, glowc=left * (1 - 0.6 * squeeze))
        with V(1.0) as cc: giant_hand(cc, t, curls, g=ramp(t, W5[0] - 0.3, 0.3), squeeze=squeeze, glyphs=curls, flash=[pulse(t, w, 0.08, 0.3) for w in W5])
    F.shot("five fingers", W5[0] - 0.3, five, [(0, (540, 800, 1.0)), (t_never - (W5[0] - 0.3), (540, 940, 1.2), "inout")], tin=("whip", 0, -1), shake=[(w + 0.1, 16, 0.2) for w in W5], amb="amb_cosmic")
    for k, w in enumerate(W5): sfx(w + 0.08, "drum_low", 0.36, freq_hz=90.0 - k * 6)
    F.shot("never let go", t_never, lambda c, t, V: five(c, t, V, squeeze=ramp(t, t_never, 1.0)), [(0, (540, 940, 1.2)), (t5 - t_never, (540, 1130, 1.8), "in")], shake=[(t_never + 0.5, 22, 0.5)], amb="amb_cosmic")
    sfx(t_never, "riser", 0.3, dur=round(t5 - t_never, 2))
    # ---- l05  that firmness is of darkness.
    t6 = at("l06"); t_dark = at("l05", 4)
    F.shot("of darkness", t5, lambda c, t, V: terrace(c, t, V, dark=ramp(t, t5 + 0.5, t_dark - t5), point=1.0), [(0, (690, 790, 2.2)), (t6 - t5, (705, 780, 2.6), "inout")], tin="dip", amb="amb_cosmic")
    sfx(t_dark, "boom_sub", 0.36)
    # ---- l06  On that list, sleep comes first. / Despair is on it too. / Cursing yourself only tightens the grip.
    t_first = at("l06", 3); t_desp = at("l06", 6); t_curse = at("l06", 11); t_tight = at("l06", 14); t7 = at("l07")
    def the_list(c, t, V):
        void(c, t, V, glowc=0.25)
        with V(1.0) as cc: giant_hand(cc, t, [1.0] * 5, glyphs=[1.0] * 5, flash=[1.6 * pulse(t, t_first, 0.12, 0.9), 0, 0, 1.6 * pulse(t, t_desp, 0.12, 0.9), 0])
    F.shot("the list", t6, the_list, [(0, (540, 1000, 1.5)), (t_first - t6, (380, 1010, 2.3), "inout"), (t_desp - 0.25 - t6, (380, 1010, 2.4), "lin"), (t_desp + 0.25 - t6, (640, 1020, 2.4), "inout"), (t_curse - t6, (650, 1020, 2.5), "lin")],
           tin=("whip", 0, 1), flash=None, amb="amb_cosmic")
    sfx(t_first, "glint", 0.42); sfx(t_desp, "glint", 0.42)
    HITS = [t_curse + 0.25, t_curse + 0.85, t_tight + 0.1]
    def cursing(c, t, V):
        h = max(pulse(t, x, 0.06, 0.25) for x in HITS); sq = sum(ramp(t, x, 0.2) for x in HITS) / 3
        scene(c, t, V, dict(torso=56 - 6 * sq, neck=26 + 10 * h, eye=0.0 if h > 0.3 else 0.8, brow=1.0, jaw=10 * h, sh_f=-150 + 26 * h, el_f=-124 - 10 * h, hand_f="fist", sh_b=-140, el_b=-128, hand_b="open"), sun=0.9, n=5, cover=0.25, g=1.0, close=0.5 + 0.5 * sq, squeeze=sq + h)
    F.shot("cursing yourself", t_curse, cursing, [(0, (410, 980, 1.9)), (t7 - t_curse, (470, 990, 1.45), "inout")], tin=("whip", 0, 1), shake=[(x, 18 + 6 * k, 0.3) for k, x in enumerate(HITS)], amb="amb_palace")
    for x in HITS: sfx(x, "sit_thump", 0.42)
    # ---- l07  So don't fight it. Just let go. / Once, let the blanket slip off your shoulders. / And let the light in.
    t_letgo = at("l07", 4); t_once = at("l07", 7); t_slip = at("l07", 11); t_and7 = at("l07", 15); t_light = at("l07", 18); t8 = at("l08")
    def let_go(c, t, V):
        u = ramp(t, t7 + 0.1, 0.9); op = ramp(t, t_letgo, 1.0)
        scene(c, t, V, dict(torso=lerp(56, 40, u), neck=lerp(26, 4, u), eye=lerp(0.8, 0.0, u), brow=lerp(1.0, -0.2, u), jaw=10 * pulse(t, t7 + 0.5, 0.3, 0.6), smile=0.5 * op, sh_f=lerp(-150, 20, u), el_f=lerp(-124, -50, u), hand_f="open", sh_b=lerp(-140, 24, u), el_b=lerp(-128, -40, u), hand_b="open"),
              sun=0.9, n=5, cover=0.25, g=1.0 - 0.75 * ramp(t, t_letgo + 0.5, 1.1), close=lerp(1.0, 0.0, op), light=0.15 * op)
    F.shot("let go", t7, let_go, [(0, (420, 990, 2.0)), (t_letgo - t7, (430, 980, 2.2), "inout"), (t_once - t7, (500, 960, 1.35), "inout")], tin="dip", amb="amb_palace")
    sfx(t7 + 0.5, "breath_sigh", 0.42); sfx(t_letgo + 0.3, "swish_long", 0.34)
    def slip_off(c, t, V):
        s = ramp(t, t_slip - 0.2, 0.9, "in"); up = ramp(t, t_once + 0.1, 1.2)
        scene(c, t, V, dict(torso=lerp(40, 84, up), neck=2, eye=1.0, brow=-0.1, smile=0.6, look=(5, -3), hip_f=lerp(-4, -40, up), kn_f=lerp(6, 86, up), sh_f=lerp(20, -10, up), el_f=-40, hand_f="open", sh_b=24, el_b=-30),
              sun=0.92, n=0, cover=0.25, slip=s, g=0.25 * (1 - ramp(t, t_once, 0.6)), light=0.15 + 0.2 * up, show_tally=False)
    F.shot("blanket slips off", t_once, slip_off, [(0, (560, 1040, 1.5)), (t_and7 - t_once, (600, 1000, 1.7), "inout")], amb="amb_palace")
    sfx(t_slip - 0.1, "cloth_rustle", 0.5)
    def light_in(c, t, V):
        o = ramp(t, t_and7 + 0.2, t_light - t_and7, "inout"); room(c, t, V, sun=1.0, curtain=0.9 * (1 - o), light=o)
        with V(1.0) as cc:
            bed(cc); bell(cc, t); rig = Rig(); cc.save(); cc.translate(480, FLOOR - 312); g = math.sin(t * 2)
            human(cc, rig, dict(shawl=False, torso=-4 - 4 * o, neck=-10 * o, eye=lerp(1.0, 0.25, o), smile=1.0, look=(5, -4), sh_f=lerp(-70, -128, o) + 3 * g, el_f=lerp(-60, -14, o), hand_f="open", sh_b=lerp(10, 118, o), el_b=lerp(-20, 14, o), hand_b="open", hip_f=-8, hip_b=10, flutter=6), "traveller", t, seed=7)
            cc.restore(); rig.draw(cc, rim=col((255, 226, 150)), rw=4.6, light=(5, -3))
            for i in range(10): sparkle(cc, 620 + 300 * h01(i, 5) - 200 * o * h01(i, 8), 500 + 700 * h01(i, 6), (20 + 30 * h01(i, 7)) * o * (0.6 + 0.4 * math.sin(t * 5 + i)), (255, 240, 190), 0.8 * o, t * 40 + i * 30)
        room_fg(c, t, V)
    F.shot("let the light in", t_and7, light_in, [(0, (560, 960, 1.6)), (t_light - t_and7, (620, 900, 1.25), "inout"), (t8 - 0.3 - t_and7, (640, 880, 1.15), "out")], tin=("whip", 1, 0), flash=(t_light, (255, 226, 150)), amb="amb_palace")
    sfx(t_light, "chime_cloud", 0.42); sfx(t_light, "bloom_pad", 0.36)
    # ---- l08  the verse card over a living picture: tomorrow he rises at the FIRST bell
    t_card = at("l08", 0, 0.3); t_rise = at("l08", 9); t_loop = D - 1.4
    def tomorrow(c, t, V):
        u = ramp(t, t_rise + 0.25, 0.9, "inout"); ring = 1.0 if t_rise - 0.5 < t < t_rise + 0.3 else 0.0; hit = pulse(t, t_rise + 0.3, 0.04, 0.3)
        scene(c, t, V, dict(torso=84 * u, neck=4, eye=lerp(0.0, 1.0, min(1, u * 3)), smile=0.8, hip_f=-40 * u, kn_f=86 * u, sh_f=lerp(36, -20, u), el_f=-50, hand_f="open"), sun=lerp(0.25, 0.6, ramp(t, t_card, t_loop - t_card)), ring=ring, hit=hit, n=0, cover=0.7, slip=ramp(t, t_rise + 0.3, 0.8, "in"),
              curtain=0.2, light=0.35 * u, show_tally=False)
        with V(0.0) as cc:
            sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1150)], [skia.Color(6, 4, 16, 235), skia.Color(6, 4, 16, 40)], [0, 1]); cc.drawRect(skia.Rect(-3000, -3000, 4000, 5000), skia.Paint(Shader=sh))
    F.shot("card", t_card, tomorrow, [(0, (540, 900, 0.92)), (t_loop - t_card, (500, 960, 1.12), "inout")], tin="dip", drift=0.5, amb="amb_palace")
    sfx(t_rise - 0.5, "bell_soft", 0.34, freq_hz=880.0, dur=0.8)
    F.shot("loop", t_loop, lambda c, t, V: hook(c, t - D, V), [(0, (330, 1040, 1.6)), (1.4, (150, 1010, 2.7), "inout")], tin=("whip", -1, 0), amb="amb_palace")
    return F

if __name__ == "__main__": cli(build)

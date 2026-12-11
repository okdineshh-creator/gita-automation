#!/usr/bin/env python3
"""s902 - "The rat in the bucket": Dinesh's own night of 12 Dec 2026, on the p25 kit (pattern: build_s901_v4.py).
New puppets (rat, bucket, the watcher, mother) and new sets (inside the bucket, night kitchen, yard, dawn temple).
Idea-object: the breath, a gold spark at the mouth every time the swimmer breaks the surface.
run:  python tools/build_s902.py episodes/s902 [--fps 60] [--stills auto] [--check] [--strip t0,t1]"""
import math, sys
from pathlib import Path
import numpy as np, skia
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
from p25 import _rr, _stroke_path
from p25_sets import puppet, joint, at_world, walk, walk_bob, head_extra, veil, grove, grove_fg
FL = 1500; WL = 620; TEAL = (170, 228, 255); WARM = (255, 214, 160); COOL = (190, 228, 255); SAFFRON = (255, 140, 40)
BOY = dict(beard=False, shawl=False)
def stroke(rgb, a, w): return skia.Paint(Color=col(rgb, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap)
def mix(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))

# ================================================================== puppets
def rat(c, t, pad=1.0, eye=1.0, mouth=0.0, brow=0.0, rim=WARM, rw=5.0, look=0.0, tail=1.0):
    """root at the body centre, facing right, about 330 px long"""
    rig = Rig()
    rig.add(c, ribbon(chain(-150, 10, 96, 9, 30, 7 * tail, 10, t, 5.0, 0.7), 18, 5))
    rig.add(c, oval(-70, 8, 86, 70)); rig.add(c, oval(0, 0, 112, 74))
    for i, x in enumerate((-96, -52, 36, 72)):
        c.save(); c.translate(x, 48); c.rotate(42 * math.sin(t * 13 * pad + i * 1.7) * min(1.0, pad) + (10 if i < 2 else -10)); rig.add(c, taper(50, 20, 11)); c.restore()
    c.save(); c.translate(98, -22); c.rotate(-10 * mouth)
    rig.add(c, oval(0, 0, 60, 52)); rig.add(c, P((28, -36), (132, 2), (120, 16), (30, 36)))
    rig.add(c, oval(-24, -50, 28, 34)); rig.add(c, oval(12, -58, 23, 28))
    c.save(); c.translate(40, 20); c.rotate(8 + 26 * mouth); rig.add(c, P((0, -6), (74, -2), (40, 14), (0, 12))); c.restore()
    def face(cc):
        for ex, ey, er in ((-24, -50, 16), (12, -58, 12)): cc.drawOval(skia.Rect(ex - er, ey - er * 1.2, ex + er, ey + er * 1.2), skia.Paint(Color=col((255, 168, 170)), AntiAlias=True))
        if eye < 0.3: cc.drawLine(28, -14, 58, -16, stroke((255, 240, 220), 230, 4))
        else:
            r = 15 * min(eye, 1.4); glow(cc, 42, -16, 12, (255, 236, 180), 0.5)
            cc.drawCircle(42, -16, r + 3, skia.Paint(Color=col((252, 248, 238)), AntiAlias=True)); cc.drawCircle(44 + look, -16, r * 0.72, skia.Paint(Color=INK, AntiAlias=True))
            cc.drawCircle(48 + look, -21, r * 0.28, skia.Paint(Color=col((255, 255, 255)), AntiAlias=True))
        cc.drawLine(24, -40 - 7 * brow, 60, -38 + 7 * brow, stroke((255, 226, 190), 220, 4))
        cc.drawCircle(128, 6, 7, skia.Paint(Color=col((255, 150, 160)), AntiAlias=True))
        for k in (-1, 0, 1): cc.drawLine(104, 12, 162, 6 + k * 17 + 3 * math.sin(t * 9 + k), stroke((255, 255, 255), 160, 1.8))
        if mouth > 0.1: fill(cc, oval(86, 30, 22, 5 + 13 * mouth), col((214, 60, 70)))
    rig.later(c, face); c.restore()
    rig.draw(c, rim=col(rim), rw=rw, light=(3.5, -3))
def bucket(c, t, x, y, s=1.0, tilt=0.0, water=1.0, handle=0.0, glint=1.0):
    """root = centre of the rim; body hangs 330 px below it. handle 0 = resting on the rim, 1 = held up"""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); rig = Rig()
    rig.add(c, P((-190, 0), (190, 0), (146, 330), (-146, 330))); rig.add(c, oval(0, 0, 190, 30)); rig.add(c, oval(0, 330, 146, 20))
    hp = skia.Path(); hp.moveTo(-186, 0); hp.cubicTo(-186, lerp(60, -210, handle), 186, lerp(60, -210, handle), 186, 0); rig.add(c, _stroke_path(hp, 12))
    def deco(cc):
        if water > 0.02:
            fill(cc, oval(0, 4, 170, 22), col((40, 150, 170), 235 * water)); glow(cc, 0, 4, 60, TEAL, 0.5 * water * glint, core=False)
            for k in range(3): cc.drawLine(-110 + 70 * k + 20 * math.sin(t * 2 + k), 2 + 5 * k, -50 + 70 * k + 20 * math.sin(t * 2.4 + k), 2 + 5 * k, stroke((220, 250, 255), 170 * water, 3))
        for yy in (70, 250): cc.drawLine(-180 + yy * 0.13, yy, 180 - yy * 0.13, yy, stroke((190, 220, 240), 90, 4))
        cc.drawLine(-120, 40, -100, 290, stroke((230, 245, 255), 70, 10))
    rig.later(c, deco); rig.draw(c, rim=col((190, 220, 240)), rw=4.5, ink=col((16, 18, 30)), light=(-3.5, -2)); c.restore()
def bub(cc, x, y, r, a=1.0):
    cc.drawCircle(x, y, r, stroke((225, 250, 255), 200 * a, max(1.6, r * 0.16))); cc.drawCircle(x - r * 0.35, y - r * 0.35, r * 0.2, skia.Paint(Color=col((255, 255, 255), 210 * a), AntiAlias=True))
def splash(cc, t, b, x, n=9, power=1.0):
    tau = t - b
    if not 0 <= tau < 0.9: return
    for k in range(n):
        vx = (h01(k, 3) - 0.5) * 760 * power; vy = (420 + 420 * h01(k, 5)) * power; px = x + vx * tau; py = WL - vy * tau + 1500 * tau * tau
        if py < WL + 10: dot(cc, px, py, 5 + 4 * h01(k, 8), TEAL, 1 - tau / 0.9)
    for k in range(2): cc.drawOval(skia.Rect(x - (80 + 520 * tau) * (1 + k * 0.4), WL - 10 - 16 * tau, x + (80 + 520 * tau) * (1 + k * 0.4), WL + 10 + 16 * tau), stroke((225, 250, 255), 190 * (1 - tau / 0.9), 4))
def breath(cc, t, b, x, y, size=1.0):
    """the idea-object: a gold spark of air at the mouth when the swimmer breaks the surface"""
    p = pulse(t, b, 0.08, 0.75)
    if p > 0.02: halo(cc, x, y, 190 * size * p, (255, 200, 90), 0.9 * p); sparkle(cc, x, y, (70 + 40 * p) * size, (255, 246, 210), p, rot=t * 70)
def bob(t, B, deep=230.0, rise=0.3, hold=0.35, sink=0.9):
    """depth under the surface for a swimmer who bursts up at each time in B and slowly sinks again (continuous)"""
    f = lambda t, prev: deep * E((t - prev - hold) / sink) if t > prev + hold else 0.0
    prev = None; d = deep
    for b in B:
        r0 = b - rise
        if prev is not None: d = f(r0, prev)
        if t < r0: return deep if prev is None else f(t, prev)
        if t < b: return d * (1 - E((t - r0) / rise, "out"))
        prev = b
    return f(t, prev)

# ================================================================== sets
def watcher(cc, t, a=1.0, lean=0.0):
    """the giant face over the rim, seen from the water"""
    cc.save(); cc.translate(540 + 30 * math.sin(t * 0.5), 120 + 60 * lean)
    p = skia.Path(); p.addCircle(0, 0, 300); p.addOval(skia.Rect(-80, -410, 80, -262))
    sh = skia.Path(); sh.moveTo(-620, 900); sh.cubicTo(-600, 400, -300, 280, 0, 280); sh.cubicTo(300, 280, 600, 400, 620, 900); sh.close(); p.addPath(sh)
    cc.drawPath(p, rim_paint(16, col((255, 180, 110), 120 * a))); fill(cc, p, col((30, 24, 62), 255 * a)); cc.drawPath(p, rim_paint(5, col((255, 200, 140), 200 * a)))
    for sd in (-1, 1): fill(cc, oval(sd * 300, 30, 36, 64), col((30, 24, 62), 255 * a)); cc.drawArc(skia.Rect(sd * 300 - 36, -34, sd * 300 + 36, 94), -90 if sd > 0 else 90, 180, False, stroke((255, 200, 140), 200 * a, 5))
    glow(cc, -310, 110, 10, GOLD, a)
    op = 1 - blink(t, 4)
    for sd in (-1, 1):
        e = skia.Path(); e.addOval(skia.Rect(sd * 110 - 52, 30 - 26 * op, sd * 110 + 52, 30 + 26 * op)); fill(cc, e, col((250, 246, 236), 255 * a))
        cc.save(); cc.clipPath(e, doAntiAlias=True); cc.drawCircle(sd * 110, 44, 22, skia.Paint(Color=INK, AntiAlias=True)); cc.restore()
        cc.drawLine(sd * 60, -40, sd * 170, -30, stroke((255, 200, 150), 200 * a, 7))
    cc.restore()
def tank(c, t, V, actor=None, watch=1.0, dark=0.0, god=0.0, lean=0.0):
    """inside the bucket: water line at WL, walls left and right, the kitchen (and the watcher) above"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (30, 24, 66)), (0.5, (46, 36, 92)), (1, (14, 12, 34))], y0=0, y1=1920)
    with V(0.35) as cc:
        if god > 0:
            stars(cc, W, 900, t, n=50, a=0.8 * god); halo(cc, 540, -260, 900, (255, 200, 110), 0.75 * god); disc(cc, 540, -260, 150, (255, 240, 200), halo=3.6, a=god)
            light_rays(cc, 540, -200, 520, 1700, (255, 214, 140), a=0.3 * god, n=7, t=t)
        else: halo(cc, 240, -260, 560, (255, 170, 80), 0.5)
        if watch > 0.02: watcher(cc, t, watch, lean)
    with V(1.0) as cc:
        sh = skia.GradientShader.MakeLinear([skia.Point(0, WL), skia.Point(0, WL + 1500)], [col((44, 156, 168)), col((18, 90, 116)), col((5, 28, 46))], [0, 0.4, 1])
        cc.drawRect(skia.Rect(-900, WL, 2000, 3600), skia.Paint(Shader=sh))
        light_rays(cc, 540, WL, 420, 1500, TEAL, a=0.24, n=6, t=t)
        for i in range(16):
            x = 150 + h01(i, 31) * 780 + 16 * math.sin(t * 1.3 + i); y = WL + 40 + (h01(i, 47) * 1500 - t * (60 + 90 * h01(i, 3))) % 1500
            bub(cc, x, y, 5 + 9 * h01(i, 2), 0.55)
        if actor: actor(cc, t)
        cc.drawRect(skia.Rect(-900, WL + 6, 2000, 3600), skia.Paint(Color=col((20, 112, 134), 96)))            # everything under the line is in the water
        p = skia.Path(); p.moveTo(-900, WL)
        for i in range(60): p.lineTo(-900 + i * 50, WL + 7 * math.sin(t * 2.2 + i * 0.9))
        cc.drawPath(p, stroke(TEAL, 120, 14)); cc.drawPath(p, stroke((240, 252, 255), 230, 4))
        for sd in (-1, 1):
            x0 = 540 + sd * 440
            fill(cc, P((x0, -900), (x0 + sd * 1600, -900), (x0 + sd * 1600, 3600), (x0 - sd * 70, 3600)), col((10, 14, 26)))
            cc.drawLine(x0, -900, x0 - sd * 70, 3600, stroke((190, 220, 240), 150, 4)); cc.drawLine(x0 + sd * 26, -900, x0 - sd * 44, 3600, stroke((190, 220, 240), 50, 12))
        if dark > 0: cc.drawRect(skia.Rect(-900, WL, 2000, 3600), skia.Paint(Color=skia.Color(3, 6, 14, int(190 * dark))))
    with V(1.45) as cc:
        for i in range(5):
            x = 80 + h01(i, 61) * 920; y = WL + 200 + (h01(i, 67) * 1300 - t * (150 + 80 * h01(i, 5))) % 1300
            cc.drawCircle(x, y, 20 + 16 * h01(i, 9), skia.Paint(Color=col((200, 240, 255), 46), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
def pot(cc, x, y, s, k=0):
    fill(cc, oval(x, y - 50 * s, 62 * s, 52 * s), col((16, 14, 36))); fill(cc, P((x - 30 * s, y - 96 * s), (x + 30 * s, y - 96 * s), (x + 40 * s, y - 116 * s), (x - 40 * s, y - 116 * s)), col((16, 14, 36)))
    cc.drawArc(skia.Rect(x - 62 * s, y - 102 * s, x + 62 * s, y + 2 * s), 200, 70, False, stroke((255, 200, 120), 130, 3.5)); dot(cc, x - 20 * s, y - 70 * s, 3.5, GOLD, 0.8)
def kitchen(c, t, V, light=0.0):
    """night kitchen: moon window right, shelf of brass pots, hanging bulb left (light 0..1), floor at FL"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, mix((12, 12, 40), (70, 40, 40), light)), (0.55, mix((30, 38, 92), (150, 90, 60), light)), (1, mix((14, 16, 40), (50, 30, 34), light))], y0=0, y1=1920)
    with V(0.3) as cc:
        fill(cc, _rr(skia.Rect(700, 330, 1010, 760), 26), col(mix((70, 100, 170), (90, 80, 120), light))); disc(cc, 880, 480, 70, (240, 244, 255), halo=3.0, a=1 - 0.5 * light)
        for x in (803, 906): cc.drawLine(x, 330, x, 760, stroke((16, 14, 36), 255, 12))
        cc.drawLine(700, 545, 1010, 545, stroke((16, 14, 36), 255, 12)); light_rays(cc, 850, 560, 260, 1300, TEAL, a=0.2 * (1 - light), n=4, t=t, tilt=-0.35)
    with V(0.6) as cc:
        fill(cc, P((-500, 900), (660, 900), (660, 926), (-500, 926)), col((16, 14, 36))); cc.drawLine(-500, 900, 660, 900, stroke((255, 200, 120), 110, 3))
        for k, (x, s) in enumerate(((-60, 1.2), (120, 0.9), (300, 1.35), (500, 1.0))): pot(cc, x, 900, s, k)
        for k, x in enumerate((40, 210, 420)):
            sw = 4 * math.sin(t * 1.2 + k); cc.drawLine(x, 926, x + sw, 1050, stroke((16, 14, 36), 255, 7)); fill(cc, oval(x + sw, 1070, 26, 30), col((16, 14, 36)))
        bx, by = 250, 240; cc.drawLine(bx, -400, bx, by, stroke((16, 14, 36), 255, 5)); fill(cc, P((bx - 60, by), (bx + 60, by), (bx + 26, by - 50), (bx - 26, by - 50)), col((16, 14, 36)))
        glow(cc, bx, by + 22, 20, (255, 190, 90), 0.15 + 0.85 * light); halo(cc, bx, by + 22, 620, (255, 170, 80), 0.6 * light)
    with V(1.0) as cc:
        fill(cc, P((-3000, FL), (5000, FL), (5000, 3600), (-3000, 3600)), col((12, 10, 24))); cc.drawLine(-3000, FL, 5000, FL, stroke(mix(TEAL, (255, 200, 130), light), 120, 3))
        sh = skia.GradientShader.MakeLinear([skia.Point(0, FL), skia.Point(0, FL + 240)], [col(mix((70, 110, 170), (200, 120, 70), light), 90), col((70, 110, 170), 0)], [0, 1]); cc.drawRect(skia.Rect(-3000, FL, 5000, FL + 240), skia.Paint(Shader=sh))
def kitchen_fg(c, t, V):
    with V(1.5) as cc:
        for x, l in ((-150, 900), (1230, 700)):
            pts = chain(x, -700, 0, 10, (l + 700) / 10, 0, 2.0, t, 1.0, 0.5); fill(cc, ribbon(pts, 20, 12), col((6, 6, 14))); fill(cc, oval(pts[-1][0], pts[-1][1] + 40, 44, 54), col((6, 6, 14)))
def yard(c, t, V):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (14, 14, 52)), (0.5, (48, 38, 100)), (0.8, (104, 62, 112)), (1, (24, 18, 40))], y0=0, y1=1920)
    with V(0.12) as cc: disc(cc, 800, 400, 110, (244, 240, 255), halo=3.4); stars(cc, W, H, t, n=60, a=0.8)
    with V(0.5) as cc:
        fill(cc, P((-1200, 3200), (-1200, 600), (-80, 600), (70, 460), (230, 600), (230, 3200)), col((26, 20, 54)))
        fill(cc, _rr(skia.Rect(-20, 1000, 170, 1700), 20), col((255, 176, 84))); halo(cc, 80, 1280, 330, (255, 160, 70), 0.4)
        for i in range(3):
            x = 760 + i * 330; fill(cc, P((x - 16, 3200), (x - 8, 760), (x + 8, 760), (x + 16, 3200)), col((34, 24, 64)))
            for k in range(3): fill(cc, oval(x + 50 * math.sin(i * 2 + k), 760 - 60 * k + 8 * math.sin(t * 0.7 + k), 170 - 30 * k, 90), col((34, 24, 64)))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 3600), (-4000, 3600)), col((12, 10, 22))); cc.drawLine(-4000, FL, 9000, FL, stroke((170, 130, 200), 120, 3))
        for i in range(-60, 160):
            x = i * 40 + 18 * h01(i, 1); hh = 26 + 60 * h01(i, 2); fill(cc, P((x - 7, FL + 2), (x + 7, FL + 2), (x + 3 + 10 * math.sin(t * 1.5 + i), FL - hh)), col((12, 10, 22)))
def yard_fg(c, t, V):
    with V(1.45) as cc:
        for i in range(-10, 30):
            x = i * 90 + 30 * h01(i, 4); hh = 120 + 130 * h01(i, 6); fill(cc, P((x - 12, 2100), (x + 12, 2100), (x + 20 * math.sin(t * 1.2 + i), 2100 - hh)), col((5, 5, 12)))
def dawn(c, t, V, rise=1.0):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (44, 30, 96)), (0.38, (206, 92, 84)), (0.62, (255, 170, 80)), (0.82, (255, 216, 150)), (1, (90, 50, 44))], y0=0, y1=1920)
    with V(0.15) as cc: disc(cc, 470, 1330 - 190 * rise, 180, (255, 240, 200), halo=3.2)
    with V(0.5) as cc:
        x = 850; pc = col((52, 22, 40))
        for k in range(7): w = 210 - k * 26; y = 1230 - k * 96; fill(cc, P((x - w, y), (x + w, y), (x + w - 24, y - 96), (x - w + 24, y - 96)), pc)
        fill(cc, P((x - 250, 3200), (x - 250, 1230), (x + 250, 1230), (x + 250, 3200)), pc); fill(cc, oval(x, 540, 30, 40), pc); dot(cc, x, 486, 8, GOLD)
        cc.drawLine(x, 500, x, 300, stroke((52, 22, 40), 255, 8)); fill(cc, ribbon(chain(x, 320, 270, 7, 36, 0, 16, t, 6.0, 0.8), 96, 26), col(SAFFRON))
        fill(cc, _rr(skia.Rect(x - 60, 1260, x + 60, 1700), 60), col((255, 190, 100))); halo(cc, x, 1400, 200, (255, 170, 80), 0.5)
        for i in range(5):
            bx = (t * 60 + i * 260) % 1700 - 300; by = 520 + 90 * math.sin(i * 2.3) + 20 * math.sin(t + i); fl = 12 * math.sin(t * 9 + i)
            cc.drawLine(bx - 20, by - fl, bx, by, stroke((52, 22, 40), 255, 5)); cc.drawLine(bx, by, bx + 20, by - fl, stroke((52, 22, 40), 255, 5))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 3600), (-4000, 3600)), col((30, 14, 22))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 200, 130), 150, 3))
        for k in range(-6, 16):
            x = k * 150 + 40; fl = 0.85 + 0.15 * math.sin(t * 9 + k); fill(cc, P((x - 16, FL + 30), (x + 16, FL + 30), (x + 10, FL + 42), (x - 10, FL + 42)), INK); glow(cc, x, FL + 16, 11 * fl, AMBER); halo(cc, x, FL + 16, 50, (255, 150, 60), 0.3)
def top_dim(c, V, a):
    """screen-space shade under the verse card so the text stays readable"""
    if a <= 0.01: return
    with V(0.0) as cc:
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 820)], [col((6, 4, 14), 225 * a), col((6, 4, 14), 0)], [0.45, 1]); cc.drawRect(skia.Rect(-200, -200, 1300, 820), skia.Paint(Shader=sh))

# ================================================================== the film
def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def boy(cc, pose, x, s=1.0, t=0.0, flip=1.0, dy=0.0, rim=WARM, light=(4, -3)):
        p = dict(BOY); p.update(pose); y = FL - 312 * s + dy; puppet(cc, "traveller", p, x, y, s, t, 7, flip, rim, 4.4, light); return p, y
    def rat_at(cc, t, x, y, s=1.0, ang=0.0, flip=1.0, **k):
        cc.save(); cc.translate(x, y); cc.rotate(ang); cc.scale(s * flip, s); rat(cc, t, **k); cc.restore()
    RX = 520                                                             # where the rat treads water
    def rat_swim(cc, t, dep, s=1.0, x=RX, **k):
        k.setdefault("rim", mix(WARM, COOL, min(1.0, dep / 120))); y = WL + 22 * s + dep + 8 * math.sin(t * 3.1)
        rat_at(cc, t, x, y, s, -14 * min(1.0, dep / 200) if k.pop("nose_up", True) else 0, **k); return x + 180 * s, y - 4 * s
    def boy_swim(cc, t, dep, mood, x=520, s=1.08):
        k = math.sin(t * 9); y = WL + 236 * s + dep + 8 * math.sin(t * 3.1)
        p = dict(BOY, torso=4 * k, neck=-20, hip_f=22 * k, kn_f=30 + 20 * k, hip_b=-22 * k, kn_b=30 - 20 * k, flutter=10)
        if dep > 100: p.update(sh_f=-156 + 8 * k, el_f=-10, sh_b=-164 - 8 * k, el_b=-8, hand_f="open", hand_b="open", brow=-0.7, eye=0.35, jaw=5, neck=-30)
        elif mood == "angry": p.update(sh_f=-166 + 14 * math.sin(t * 16), el_f=-30, hand_f="fist", sh_b=-106 - 20 * k, el_b=-60, hand_b="open", brow=1.0, jaw=14 + 9 * abs(math.sin(t * 13)), eye=1.25, look=(2, -5), neck=-30)
        else: p.update(sh_f=-118 + 24 * k, el_f=-74, hand_f="open", sh_b=-128 - 24 * k, el_b=-52, hand_b="open", brow=-1.0, jaw=7, eye=0.5, look=(0, -3), neck=-6)
        puppet(cc, "traveller", p, x, y, s, t, 7, 1.0, mix(WARM, COOL, min(1.0, dep / 120)), 4.4)
        hx, hy = at_world(x, y, s, 1, joint(p, "head"))
        if mood == "cry" and dep < 100:
            for j in range(4):
                ph = (t * 1.5 + j / 4) % 1.0; dot(cc, hx + 34 * s + 4 * math.sin(j), hy - 10 * s + ph * 190, 8, (210, 240, 255), 0.95 * (1 - ph))
        if mood == "angry" and dep < 100:
            for j in range(4):
                a = math.radians(-50 + j * 26 + 6 * math.sin(t * 20)); r0 = 96 * s + 14 * math.sin(t * 24 + j); r1 = r0 + 70 * s
                cc.drawLine(hx + 40 * s + r0 * math.cos(a), hy + 20 * s + r0 * math.sin(a), hx + 40 * s + r1 * math.cos(a), hy + 20 * s + r1 * math.sin(a), stroke((255, 150, 110), 230, 7))
        return hx + 120 * s, hy + 26 * s

    # ---- l01  I watched a rat / drowning... / for ten minutes.
    t_dr = at("l01", 4); t_for = at("l01", 5); t2 = at("l02")
    dip0 = lambda t: 150 * math.sin(math.pi * min(1.0, max(0.0, (t - t_dr) / 1.0))) ** 2
    def hook(c, t, V):
        def act(cc, t):
            d = dip0(t); g = 1 - min(1.0, d / 60); mx, my = rat_swim(cc, t, d, 1.0, pad=1.3, eye=1.3, mouth=0.9 * g * (0.6 + 0.4 * abs(math.sin(t * 7))), brow=-0.8)
            if d > 30:
                for j in range(5): bub(cc, mx - 20 + 26 * math.sin(t * 5 + j), WL + d - ((t - t_dr) * 260 + j * 46) % max(40.0, d + 40), 8 + 3 * j % 7)
            breath(cc, t, 0.0, mx + 30, my, 0.55); splash(cc, t, t_dr + 1.0, RX + 60, 6, 0.6)
        tank(c, t, V, act, watch=1.0)
    F.shot("hook", 0, hook, [(0, (RX + 130, WL - 20, 2.3)), (0.5, (RX + 120, WL - 10, 2.2), "lin"), (t_dr, (RX + 40, WL + 60, 1.5), "inout"), (t_for, (RX + 20, WL + 90, 1.35), "inout")], amb="amb_night")
    sfx(0.05, "heartbeat", 0.5); sfx(0.9, "heartbeat", 0.45); sfx(t_dr, "whoosh_deep", 0.3)
    def watching(c, t, V):
        tank(c, t, V, lambda cc, t: rat_swim(cc, t, 0, 0.8, pad=1.2, eye=1.2, mouth=0.4, brow=-0.6, look=-3), watch=1.0, lean=ramp(t, t_for, 0.6))
    F.shot("ten minutes", t_for, watching, [(0, (540, 420, 1.0)), (t2 - t_for, (540, 300, 1.16), "out")], tin=("whip", 0, -1), amb="amb_night")
    sfx(t_for + 0.1, "riser", 0.25, dur=round(t2 - t_for - 0.1, 2))

    # ---- l02  He fell in / our water bucket... / at night.
    t_bk = at("l02", 5) + 0.1; t3 = at("l03"); BX = 640; BY = FL - 330
    def fell(c, t, V):
        kitchen(c, t, V, 0.0)
        with V(1.0) as cc:
            bucket(cc, t, BX, BY, 1.0)
            u = (t - t2) / max(0.2, t_bk - t2 - 0.42); j = min(1.0, max(0.0, (t - (t_bk - 0.42)) / 0.42))
            if t < t_bk:
                if j <= 0: x = lerp(-120, 330, min(1.0, u)); y = 818 - 10 * abs(math.sin(t * 22)); ang = 0
                else: x = lerp(330, BX, j); y = lerp(818, BY - 20, j) - 230 * math.sin(math.pi * j) * (1 - j * 0.2); ang = lerp(-30, 80, j)
                smear(cc, lambda q, tt: rat_at(q, tt, x, y, 0.5, ang, pad=2.0, eye=1.3, brow=-0.6), t, 2, 1 / 60, 0.2)
            splash_y = t - t_bk
            if 0 <= splash_y < 0.9:
                for k in range(10):
                    vx = (h01(k, 3) - 0.5) * 700; vy = 500 + 400 * h01(k, 5); dot(cc, BX + vx * splash_y, BY - vy * splash_y + 1500 * splash_y ** 2, 6 + 4 * h01(k, 8), TEAL, 1 - splash_y / 0.9)
            halo(cc, BX, BY, 260, TEAL, 0.5 * pulse(t, t_bk, 0.06, 0.6))
        kitchen_fg(c, t, V)
    F.shot("fell in", t2, fell, [(0, (300, 880, 1.7)), (t_bk - 0.42 - t2, (380, 880, 1.6), "inout"), (t_bk - t2, (BX - 40, BY + 40, 1.75), "in"), (t3 - t2, (BX - 40, BY + 60, 1.95), "out")],
           tin="dip", shake=[(t_bk, 26, 0.45)], flash=(t_bk, (190, 236, 255)), amb="amb_night")
    for k in range(4): sfx(t2 + 0.1 + k * 0.16, "tick", 0.25)
    sfx(t_bk - 0.3, "swish_soft", 0.4); sfx(t_bk, "wind_gust", 0.3)

    # ---- l03  This rat... / makes my mom shout. / Every. Single. Day.
    t_sh = at("l03", 5); t_ev = at("l03", 6); t_si = at("l03", 7); t_da = at("l03", 8); t4 = at("l04")
    def mom(c, t, V):
        kitchen(c, t, V, 1.0)
        with V(1.0) as cc:
            sh = pulse(t, t_sh, 0.08, 0.5); beat = max(pulse(t, t_ev, 0.06, 0.3), pulse(t, t_si, 0.06, 0.3), pulse(t, t_da, 0.06, 0.3)); wag = math.sin(t * 15) * (6 + 14 * sh + 10 * beat)
            p = dict(beard=False, shawl=False, torso=10 + 4 * sh, neck=6, jaw=10 + 16 * abs(math.sin(t * 11)) * (0.4 + sh + beat), brow=1.0, eye=1.2, look=(4, 4),
                     sh_f=-150 + wag, el_f=-34, hand_f="fist", sh_b=-40, el_b=-96, hand_b="fist", hip_f=-8, hip_b=8)
            s = 1.12; x = 760; y = FL - 312 * s; puppet(cc, "traveller", p, x, y, s, t, 22, -1.0, (255, 196, 140), 4.4, extra=head_extra(p, veil), sx=0.95)
            hx, hy = at_world(x, y, s * 0.95, -1, joint(p, "hand_f")); a = math.radians(-150 + wag - 20)
            cc.drawLine(hx - 0, hy, hx - 150 * math.sin(a) * -1, hy - 150 * abs(math.cos(a)), stroke((16, 14, 30), 255, 26)); cc.drawLine(hx, hy, hx + 150 * math.sin(a), hy - 150 * abs(math.cos(a)), stroke((255, 200, 140), 150, 4))
            rx = lerp(560, -260, ramp(t, t3 + 0.3, t_ev - t3, "in")) if t < t_ev else 240 + 30 * math.sin(t * 30)
            rat_at(cc, t, rx, FL - 40 - 8 * abs(math.sin(t * 24)), 0.42, 0, -1.0, pad=2.2, eye=1.3, brow=-0.8)
            for k in range(3): dot(cc, rx + 90 + k * 40, FL - 14, 5 - k, (220, 200, 180), 0.4)
        kitchen_fg(c, t, V)
    F.shot("mom shouts", t3, mom, [(0, (520, 1060, 1.25)), (t_sh - t3, (600, 1000, 1.45), "inout"), (t_ev - t3, (620, 990, 1.5), "lin")], tin="cut", shake=[(t_sh, 22, 0.5)], amb="amb_palace")
    F.shot("every day", t_ev, mom, [(0, (700, 900, 1.9)), (t_si - 0.05 - t_ev, (704, 896, 1.95), "lin"), (t_si + 0.12 - t_ev, (712, 860, 2.35), "out"), (t_da - 0.05 - t_ev, (714, 858, 2.4), "lin"), (t_da + 0.12 - t_ev, (720, 830, 2.9), "out"), (t4 - t_ev, (722, 828, 3.0), "lin")],
           tin="cut", shake=[(t_ev, 14, 0.3), (t_si, 16, 0.3), (t_da, 20, 0.35)], amb="amb_palace")
    for tt in (t_sh, t_ev, t_si, t_da): sfx(tt, "drum_low", 0.34)

    # ---- l04  So I thought... / let him sink.
    t_let = at("l04", 3); t_sink = at("l04", 5); t5 = at("l05")
    def thought(c, t, V):
        kitchen(c, t, V, 0.3)
        with V(1.0) as cc:
            tu = ramp(t, t_sink, 0.5)
            boy(cc, dict(torso=8, neck=lerp(30, -4, tu), sh_f=-24, el_f=-112, sh_b=-34, el_b=-100, hand_f="fist", hand_b="fist", brow=1.0 - 0.4 * tu, eye=lerp(0.9, 0.2, tu), look=(1, 5)), 330, 1.15, t)
            bucket(cc, t, BX + 60, BY, 1.0); k = math.sin(t * 6)
            fill(cc, oval(BX + 40 + 30 * k, BY - 6, 22, 16), col((30, 26, 40))); cc.drawOval(skia.Rect(BX - 60, BY - 16, BX + 150, BY + 14), stroke(TEAL, 120 + 80 * k, 3))
            halo(cc, BX + 60, BY, 200, TEAL, 0.25)
        kitchen_fg(c, t, V)
    F.shot("let him sink", t4, thought, [(0, (440, 960, 1.3)), (t_let - t4, (430, 900, 1.42), "inout"), (t_sink - t4, (380, 800, 1.9), "inout"), (t5 - t4, (372, 790, 2.0), "out")], tin="dip", amb="amb_night")
    sfx(t_sink, "boom_sub", 0.3)

    # ---- l05  He sank. / Bubbles came up.
    t_bub = at("l05", 2); t6 = at("l06")
    sink5 = lambda t: lerp(60, 760, ramp(t, t5, t_bub - t5 + 0.5, "out"))
    def sank(c, t, V):
        def act(cc, t):
            d = sink5(t); rat_swim(cc, t, d, 1.0, pad=0.25, eye=0.2 + 0.5 * (1 - ramp(t, t5, 0.8)), brow=-1.0, nose_up=False)
            for j in range(4): bub(cc, RX + 170 + 20 * math.sin(t * 4 + j), WL + d - 40 - ((t - t5) * 220 + j * 60) % 300, 7 + 2 * j)
        tank(c, t, V, act, watch=0.9, dark=0.45 * ramp(t, t5, 1.0))
    def sank_all(c, t, V):
        def act(cc, t):
            d = sink5(t); rat_swim(cc, t, d, 1.0, pad=0.25, eye=0.2 + 0.5 * (1 - ramp(t, t5, 0.8)), brow=-1.0, nose_up=False)
            for j in range(9):
                tb = t_bub - 0.1 + j * 0.07
                if t < tb: continue
                y = WL + sink5(tb) - (t - tb) * (560 + 60 * (j % 3))
                if y > WL: bub(cc, RX + 150 + 40 * math.sin(t * 5 + j * 1.3), y, 9 + 5 * (j % 4))
                else:
                    tau = (WL - y) / 600; cc.drawOval(skia.Rect(RX + 150 - 30 - 200 * tau, WL - 8, RX + 150 + 30 + 200 * tau, WL + 8), stroke((240, 252, 255), 200 * max(0.0, 1 - tau * 2.5), 3))
        tank(c, t, V, act, watch=0.9, dark=0.45 * ramp(t, t5, 1.0) * (1 - ramp(t, t6 - 0.5, 0.5)))
    F.shot("he sank", t5, sank_all, [(0, (RX + 20, WL + 120, 1.5)), (t_bub - t5 + 0.15, (RX + 20, WL + 560, 1.6), "inout"), (t6 - t5, (RX + 100, WL + 20, 1.9), "inout")], tin=("whip", 0, 1), amb="amb_cosmic")
    sfx(t5, "whoosh_deep", 0.34); sfx(t5 + 0.2, "heartbeat", 0.4)
    def bubbles(c, t, V):
        def act(cc, t):
            rat_swim(cc, t, 760, 1.0, pad=0.2, eye=0.2, brow=-1.0, nose_up=False)
            for j in range(9):
                y = WL + 720 - (t - t_bub) * (520 + 60 * (j % 3)) - j * 26
                if y > WL: bub(cc, RX + 150 + 40 * math.sin(t * 5 + j * 1.3), y, 9 + 5 * (j % 4))
                else:
                    tau = (WL - y) / 600; cc.drawOval(skia.Rect(RX + 150 - 30 - 200 * tau, WL - 8, RX + 150 + 30 + 200 * tau, WL + 8), stroke((240, 252, 255), 200 * max(0.0, 1 - tau * 2.5), 3))
        tank(c, t, V, act, watch=0.9, dark=0.45 * (1 - ramp(t, t_bub, 0.9)))
    for k in range(5): sfx(t_bub + 0.1 + k * 0.17, "tick", 0.22, pan=0.2 * (-1) ** k)

    # ---- l06  And then... / he swam back up! / For one more breath.
    t_swam = at("l06", 2); t_up = at("l06", 5) + 0.05; t_for6 = at("l06", 6); t7 = at("l07")
    d6 = lambda t: 760 if t < t_swam else 760 * (1 - E((t - t_swam) / (t_up - t_swam), "in")) if t < t_up else 0.0
    def swam(c, t, V):
        def act(cc, t):
            d = d6(t); k = ramp(t, t6, 0.4)
            mx, my = rat_swim(cc, t, d, 1.0, pad=0.3 + 2.2 * k, eye=0.3 + 1.0 * k, brow=1.0 * k - 0.4, mouth=1.0 if d < 5 else 0.0)
            if d > 20 and t > t_swam:
                for j in range(4): bub(cc, RX - 60 + 30 * j, WL + d + 90 + 40 * j, 7 + 2 * j, 0.7)
            splash(cc, t, t_up, RX + 80, 11, 1.25); breath(cc, t, t_up, mx, my, 1.2)
        tank(c, t, V, act, watch=1.0, lean=0.5)
    F.shot("swam up", t6, swam, [(0, (RX + 60, WL + 700, 1.9)), (t_swam - t6, (RX + 70, WL + 690, 2.0), "lin"), (t_up - t6, (RX + 60, WL + 40, 1.45), "in"), (t_for6 - t6, (RX + 70, WL - 10, 1.6), "out")],
           shake=[(t_up, 34, 0.5)], flash=(t_up, (255, 226, 150)), amb="amb_night")
    sfx(t_swam, "riser", 0.35, dur=round(t_up - t_swam, 2)); sfx(t_up, "chime_cloud", 0.42); sfx(t_up + 0.05, "breath_sigh", 0.5)
    def gasp(c, t, V):
        def act(cc, t):
            b0 = at("l07", 0) + 0.12; d = 210 * math.sin(math.pi * min(1.0, max(0.0, (t - (t7 - 0.42)) / (b0 - (t7 - 0.42))))) ** 2 if t < b0 else 0.0
            mx, my = rat_swim(cc, t, d, 1.0, pad=1.4, eye=1.3, brow=0.5, mouth=(0.5 + 0.5 * abs(math.sin(t * 8))) * (d < 12))
            p = (0.55 + 0.45 * abs(math.sin((t - t_for6) * 5))) * (1 - ramp(t, t7 - 0.5, 0.3)); halo(cc, mx, my, 150 * p, (255, 200, 90), 0.8 * min(1.0, p * 2)); sparkle(cc, mx, my, 70 * p, (255, 246, 210), 0.95 * min(1.0, p * 2), rot=t * 70)
            splash(cc, t, b0, RX + 80, 8, 0.9); breath(cc, t, b0, mx, my, 1.0)
        tank(c, t, V, act, watch=1.0, lean=0.5)
    F.shot("one more breath", t_for6, gasp, [(0, (RX + 120, WL - 30, 2.2)), (t7 - 0.4 - t_for6, (RX + 140, WL - 40, 2.6), "out"), (t7 - t_for6, (RX + 110, WL + 50, 1.9), "inout"), (at("l07", 1) - t_for6, (RX + 120, WL + 10, 2.1), "out")],
           tin=("whip", 1, 0), shake=[(at("l07", 0) + 0.12, 22, 0.4)], amb="amb_night")
    sfx(t_for6 + 0.2, "bloom_pad", 0.3)

    # ---- l07  Again. / And again. / And again...
    B7 = [at("l07", 0) + 0.12, at("l07", 2) + 0.12, at("l07", 4) + 0.12]; t8 = at("l08")
    def again(c, t, V, s=1.0):
        def act(cc, t):
            d = bob(t, B7, 250, 0.26, 0.22, 0.6); up = d < 12
            mx, my = rat_swim(cc, t, d, s, pad=1.2 + 1.2 * (d > 40), eye=1.3 if up else 0.7, brow=0.8, mouth=0.9 if up else 0.0)
            for b in B7: splash(cc, t, b, RX + 80, 8, 0.9); breath(cc, t, b, mx, my, 1.0)
        tank(c, t, V, act, watch=1.0, lean=0.7)
    c7 = [[(0, (RX + 60, WL + 70, 1.7, -3)), (B7[0] - t7 + 0.3, (RX + 80, WL + 10, 1.9, -3), "out")],
          [(0, (540, 430, 0.95)), (B7[1] - at("l07", 1) + 0.3, (540, 470, 1.05), "out")],
          [(0, (RX + 130, WL + 30, 2.5, 3)), (B7[2] - at("l07", 3) + 0.2, (RX + 140, WL - 20, 3.0, 3), "out"), (t8 - at("l07", 3), (RX + 140, WL - 22, 3.1, 3), "lin")]]
    for i, (ts, nm) in enumerate(((t7, "again 1"), (at("l07", 1), "again 2"), (at("l07", 3), "again 3"))):
        if i: F.shot(nm, ts, again, c7[i], tin=("whip", (-1, 0, 1)[i], (0, -1, 0)[i]), shake=[(B7[i], 22 + 6 * i, 0.4)], flash=(B7[i], (255, 226, 150)), amb="amb_night")
        sfx(B7[i], "drum_low", 0.3 + 0.05 * i); sfx(B7[i], "glint", 0.3)

    # ---- l08  I kept waiting / for him to give up. / He never did.
    t_he = at("l08", 8); t_never = at("l08", 9); t9 = at("l09")
    def waiting(c, t, V):
        kitchen(c, t, V, 0.3)
        with V(1.0) as cc:
            u = ramp(t, t8, t_he - t8); fl = 0.5 + 0.5 * math.sin(t * 5)
            p, y = boy(cc, dict(torso=40, neck=4, hip_f=-12, kn_f=16, hip_b=8, kn_b=10, sh_f=-66, el_f=-22, hand_f="open", sh_b=-50, el_b=-30, hand_b="open", brow=lerp(0.9, -0.6, u), eye=lerp(0.9, 1.25, u), look=(3, 5), jaw=2), 300, 1.15, t)
            bucket(cc, t, BX + 60, BY, 1.0); halo(cc, BX + 60, BY, 300, TEAL, 0.3 + 0.25 * fl)
            for b in (t8 + 0.5, t8 + 1.3): halo(cc, BX + 60, BY - 20, 200, (255, 200, 90), 0.6 * pulse(t, b, 0.08, 0.5))
        kitchen_fg(c, t, V)
    F.shot("waiting", t8, waiting, [(0, (470, 1010, 1.45)), (t_he - t8, (430, 940, 1.95), "inout")], tin="dip", amb="amb_night")
    sfx(t8 + 0.5, "glint", 0.2); sfx(t8 + 1.3, "glint", 0.2)
    B8 = [t_never + 0.1]
    def never(c, t, V):
        def act(cc, t):
            d = bob(t, B8, 120, 0.22, 0.6, 0.8); mx, my = rat_swim(cc, t, d, 1.0, pad=2.2, eye=1.35, brow=1.0, mouth=0.7 if d < 10 else 0.0)
            splash(cc, t, B8[0], RX + 80, 8, 0.9); breath(cc, t, B8[0], mx, my, 1.3)
        tank(c, t, V, act, watch=1.0, lean=1.0)
    F.shot("never did", t_he, never, [(0, (RX + 60, WL + 60, 2.0)), (t9 - t_he, (RX + 120, WL - 10, 2.6), "inout")], tin=("whip", 0, 1), shake=[(B8[0], 26, 0.45)], flash=(B8[0], (255, 226, 150)), amb="amb_night")
    sfx(B8[0], "chime_cloud", 0.4)

    # ---- l09  And I saw myself / in him. / Because my life... / is hard right now too.
    t_my = at("l09", 3); t_bec = at("l09", 6); t_hard = at("l09", 10); t10 = at("l10")
    B9 = [t_bec + 0.25, t_hard + 0.1]
    def me(c, t, V):
        def act(cc, t):
            u = ramp(t, t_my - 0.1, 0.7); d = bob(t, B9, 190, 0.3, 0.45, 0.7) if t > t_bec - 0.3 else 0.0
            if u < 1: cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * (1 - u))))); rat_swim(cc, t, 0, 1.0, pad=1.4, eye=1.3, brow=0.6, mouth=0.4); cc.restore()
            if u > 0:
                cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * u)))); mx, my = boy_swim(cc, t, d, "angry" if t < t_hard - 0.3 else "cry"); cc.restore()
                for b in B9: splash(cc, t, b, 560, 9, 1.0); breath(cc, t, b, mx, my, 0.5)
                halo(cc, 700, WL - 200, 200, (255, 200, 90), 0.4 * pulse(t, t_my, 0.1, 0.7))
        tank(c, t, V, act, watch=1.0, lean=1.0)
    F.shot("saw myself", t9, me, [(0, (RX + 60, WL - 10, 2.0)), (t_my - t9, (580, WL - 60, 1.7), "inout"), (t_bec - t9, (590, WL - 90, 1.55), "inout")], flash=(t_my, (255, 226, 170)), amb="amb_cosmic")
    F.shot("my life is hard", t_bec, me, [(0, (590, WL - 20, 1.75, -2)), (t_hard - t_bec, (600, WL - 90, 1.9, -2), "inout"), (t10 - t_bec, (560, WL - 200, 1.2, 0), "inout")],
           shake=[(B9[0], 22, 0.4), (B9[1], 22, 0.4)], amb="amb_cosmic")
    sfx(t_my, "bloom_pad", 0.36); sfx(B9[0], "drum_low", 0.3); sfx(B9[1], "drum_low", 0.3); sfx(B9[1] + 0.1, "breath_sigh", 0.45)

    # ---- l10  So I picked up / the bucket... / carried it outside... / and tipped it.
    t_pick = at("l10", 2); t_car = at("l10", 6); t_and = at("l10", 9); t_tip = at("l10", 10) + 0.05; t11 = at("l11")
    def pick(c, t, V):
        kitchen(c, t, V, 0.3)
        with V(1.0) as cc:
            u = ramp(t, t_pick, 0.5, "inout"); v = ramp(t, t_pick + 0.45, 0.5, "back")
            p = dict(BOY, torso=lerp(8, 46, u) - 34 * v, neck=lerp(10, 20, u) - 14 * v, sh_f=lerp(-10, -42, u) + 30 * v, el_f=-10, hand_f="fist", sh_b=-10, el_b=-20, brow=-0.3, look=(2, 4), hip_f=-10 * u + 10 * v, kn_f=24 * u - 20 * v, hip_b=6, kn_b=20 * u - 16 * v)
            s = 1.15; x = 360; y = FL - 312 * s + 30 * u - 26 * v; puppet(cc, "traveller", p, x, y, s, t, 7, 1.0, WARM, 4.4)
            hx, hy = at_world(x, y, s, 1, joint(p, "hand_f")); by = lerp(BY, hy + 150, max(0.0, min(1.0, v))) if t > t_pick + 0.45 else BY
            bucket(cc, t, lerp(BX + 60, hx + 10, max(0.0, min(1.0, v))), by, 1.0, 5 * math.sin(t * 7) * v, handle=u); halo(cc, BX + 60, by, 240, TEAL, 0.3)
        kitchen_fg(c, t, V)
    F.shot("picked up", t10, pick, [(0, (480, 1020, 1.35)), (t_pick + 0.5 - t10, (500, 1080, 1.5), "inout"), (t_car - t10, (500, 1000, 1.6), "out")], tin="dip", amb="amb_night")
    sfx(t_pick + 0.45, "hand_clench", 0.4); sfx(t_pick + 0.6, "cloth_rustle", 0.3)
    CX0 = 300.0; VX = 300.0
    def carry_pose(t):
        ph = (t - t_car) * 1.9; p = dict(BOY); p.update(walk(ph, 1.0)); p.update(sh_f=-22 + 4 * math.sin(ph * 12.6), el_f=-8, hand_f="fist", torso=4, neck=6, brow=-0.3, look=(3, 2)); return p, ph
    def carry(c, t, V):
        yard(c, t, V)
        with V(1.0) as cc:
            p, ph = carry_pose(t); s = 1.1; x = CX0 + (t - t_car) * VX; y = FL - 312 * s + walk_bob(ph); puppet(cc, "traveller", p, x, y, s, t, 7, 1.0, WARM, 4.4, light=(-4, -3))
            hx, hy = at_world(x, y, s, 1, joint(p, "hand_f")); bucket(cc, t, hx + 6, hy + 150 * 0.8, 0.8, 6 * math.sin(ph * 12.6), handle=1.0)
            fill(cc, oval(hx + 6 + 20 * math.sin(t * 8), hy + 150 * 0.8 - 8, 18, 13), col((30, 26, 40))); dot(cc, hx + 16 + 20 * math.sin(t * 8), hy + 112, 3, (255, 236, 180))
        yard_fg(c, t, V)
    F.shot("carried out", t_car, carry, [(0, (560, 1040, 1.45)), (t_and - t_car, (600, 1040, 1.3), "inout")], tin=("whip", 1, 0), track=lambda t: (CX0 + (t - t_car) * VX - 300, 0), amb="amb_forest")
    for k in range(int((t_and - t_car) / 0.27)): sfx(t_car + 0.1 + k * 0.27, "footstep_dirt", 0.3, pan=0.15 * (-1) ** k)
    TX = CX0 + (t_and - t_car) * VX                                         # where he stops
    def tip(c, t, V, after=0.0, gone=0.0, look_back=0.0):
        yard(c, t, V)
        with V(1.0) as cc:
            a = lerp(118 * ramp(t, t_tip - 0.35, 0.55, "back"), 14, after); s = 1.1; x = TX
            p = dict(BOY, torso=14 + 10 * a / 118 - 14 * after, neck=18 - 8 * after, sh_f=-62 + 20 * after, el_f=-30, hand_f="fist", sh_b=-40 + 30 * after, el_b=-50 + 30 * after, hand_b="fist", hip_f=-14, kn_f=18, hip_b=12, kn_b=6, brow=-0.5, smile=after, look=(4, 5))
            y = FL - 312 * s; puppet(cc, "traveller", p, x, y, s, t, 7, 1.0, WARM, 4.4, light=(-4, -3))
            hx, hy = at_world(x, y, s, 1, joint(p, "hand_f")); bx, by = hx + 110 - 80 * after, hy + 40 + 80 * after; ar = math.radians(a)
            lx, ly = bx + 133 * math.cos(ar), by + 133 * math.sin(ar)                 # the pouring lip
            tau = t - t_tip
            if tau > -0.1 and a > 60:
                wa = max(0.0, 1 - max(0.0, tau - 0.9) / 0.5); pts = [(lx + 60 * q + 90 * q * q, lerp(ly, FL, q * q) + 6 * math.sin(t * 20 + q * 9)) for q in [k / 8 for k in range(9)]]
                if wa > 0: cc.drawPath(ribbon(pts, 70, 110), skia.Paint(Color=col((70, 180, 200), 200 * wa), AntiAlias=True)); cc.drawPath(ribbon(pts, 20, 30), skia.Paint(Color=col((230, 250, 255), 150 * wa), AntiAlias=True))
                for k in range(8):
                    ph = (tau * 2.2 + k / 8) % 1.0; dot(cc, lx + 150 + (h01(k, 3) - 0.3) * 260 * ph, FL - 190 * math.sin(math.pi * ph) * h01(k, 5), 5, TEAL, wa * (1 - ph))
            bucket(cc, t, bx, by, 0.7, a, water=max(0.0, 1 - a / 70) if tau < 0 else 0.0, handle=1.0)
            if tau > 0.05:                                                              # the rat rides the water out, lands, shakes, looks back, goes
                q = min(1.0, (tau - 0.05) / 0.45); rx = lerp(TX + 330, TX + 600, E(q, "out")) + gone * 900; ry = lerp(FL - 260, FL - 44, q * q) - 60 * math.sin(math.pi * q) * 0.4
                sh = math.sin(t * 40) * 5 * (1 - min(1.0, max(0.0, tau - 0.5) / 0.6)) if q >= 1 else 0
                rat_at(cc, t, rx + sh, ry - 8 * abs(math.sin(t * 22)) * (gone > 0), 0.5, lerp(60, 0, q), -1.0 if look_back > 0.5 and gone == 0 else 1.0, pad=2.0 if (q < 1 or gone > 0) else 0.0, eye=1.3, brow=-0.3, rim=WARM)
        yard_fg(c, t, V)
    F.shot("tipped it", t_and, tip, [(0, (TX + 120, 1080, 1.4)), (t_tip - t_and, (TX + 200, 1120, 1.55), "inout"), (t11 - t_and, (TX + 300, 1180, 1.75), "out")], shake=[(t_tip + 0.1, 20, 0.5)], flash=(t_tip + 0.05, (190, 236, 255)), amb="amb_forest")
    sfx(t_tip - 0.2, "swish_long", 0.4); sfx(t_tip, "wind_gust", 0.4); sfx(t_tip + 0.3, "chime_cloud", 0.3)

    # ---- l11  For me... / it was nothing. / For him... / it was his whole life.
    t_him = at("l11", 5); t_whole = at("l11", 10); t12 = at("l12")
    F.shot("nothing", t11, lambda c, t, V: tip(c, t, V, after=ramp(t, t11, 0.6)), [(0, (TX + 40, 900, 1.7)), (t_him - t11, (TX + 60, 860, 1.9), "inout")], amb="amb_forest")
    def whole(c, t, V):
        g = ramp(t, t_whole + 0.5, 0.7, "in"); tip(c, t, V, after=1.0, gone=g, look_back=1.0)
        with V(1.0) as cc:
            ar = math.radians(118); rx = TX + 40 + 0 + 152 * 0.0; ex = TX + 600; p = pulse(t, t_whole, 0.1, 0.9)
            halo(cc, ex - 150, FL - 90, 130 * p, (255, 200, 90), 0.5 * p * (1 - g)); sparkle(cc, ex - 150, FL - 86, 46 * p, (255, 246, 210), p * (1 - g), rot=t * 60)
    F.shot("his whole life", t_him, whole, [(0, (TX + 560, FL - 190, 2.1)), (t_whole - t_him, (TX + 570, FL - 180, 2.5), "inout"), (t12 - t_him, (TX + 680, FL - 180, 2.2), "inout")], tin=("whip", 1, 1), flash=(t_whole, (255, 226, 150)), amb="amb_forest")
    sfx(t_whole, "bloom_pad", 0.36); sfx(t_whole, "glint", 0.36)
    for k in range(4): sfx(t_whole + 0.6 + k * 0.12, "tick", 0.2)

    # ---- l12  Maybe God / tests us like that? / Watching us swim.   (Dinesh himself in the water: up, angry, under, up again, crying)
    t_tests = at("l12", 2); t_watch = at("l12", 6); t13 = at("l13")
    B12 = [t12 + 0.3, t_watch + 0.15]
    def god(c, t, V):
        def act(cc, t):
            d = bob(t, B12, 210, 0.3, 0.5, 0.6); mx, my = boy_swim(cc, t, d, "angry" if t < B12[1] - 0.35 else "cry")
            for b in B12: splash(cc, t, b, 560, 9, 1.0); breath(cc, t, b, mx, my, 0.5)
        tank(c, t, V, act, watch=0.0, god=1.0)
    F.shot("god tests", t12, god, [(0, (590, WL - 60, 1.8)), (t_tests - t12, (590, WL - 110, 1.6), "inout"), (t_watch - t12, (560, WL - 330, 0.95), "inout"), (t_watch + 0.5 - t12, (600, WL - 100, 1.7), "inout"), (t13 - t12, (604, WL - 110, 1.85), "out")],
           tin="dip", shake=[(B12[0], 22, 0.4), (B12[1], 22, 0.4)], flash=(B12[1], (255, 226, 170)), amb="amb_cosmic")
    sfx(t12, "bloom_pad", 0.4); sfx(B12[0], "drum_low", 0.3); sfx(B12[1], "chime_cloud", 0.4); sfx(t_watch + 0.5, "shimmer", 0.3)

    # ---- l13  If you see pain... / you are responsible.
    t_you = at("l13", 4); t_resp = at("l13", 6); t14 = at("l14")
    def eye_shot(c, t, V):
        yard(c, t, V)
        with V(1.0) as cc:
            p, y = boy(cc, dict(torso=4, neck=14, brow=-0.5, eye=1.35, look=(4, 4), sh_f=6, sh_b=10), 420, 1.5, t, light=(-4, -3))
            hx, hy = at_world(420, y, 1.5, 1, joint(p, "head")); k = 0.6 + 0.4 * math.sin(t * 5); glow(cc, hx + 34, hy - 12, 9, TEAL, k); halo(cc, hx + 200, hy + 260, 280, TEAL, 0.22 * k)
    F.shot("see pain", t13, eye_shot, [(0, (470, 760, 2.4)), (t_you - t13, (500, 750, 3.1), "inout")], tin="dip", amb="amb_forest")
    def resp(c, t, V):
        yard(c, t, V)
        with V(1.0) as cc:
            u = ramp(t, t_you, 0.45, "back"); k = pulse(t, t_resp, 0.08, 0.6)
            p, y = boy(cc, dict(torso=lerp(2, 16, u), neck=8, sh_f=lerp(6, -84, u), el_f=lerp(-12, -8, u), wr_f=-10, hand_f="reach", sh_b=12, el_b=-24, hip_f=lerp(0, -26, u), kn_f=lerp(4, 22, u), hip_b=lerp(0, 14, u), brow=0.4, eye=1.2, look=(5, 2)), 380, 1.2, t, light=(-4, -3))
            hx, hy = at_world(380, y, 1.2, 1, joint(p, "hand_f")); halo(cc, hx + 30, hy + 20, 170 + 120 * k, (255, 200, 90), 0.35 + 0.5 * k); sparkle(cc, hx + 34, hy + 20, 50 + 60 * k, (255, 246, 210), 0.5 + 0.5 * k, rot=t * 50)
        yard_fg(c, t, V)
    F.shot("responsible", t_you, resp, [(0, (520, 1010, 1.35)), (t_resp - t_you, (560, 1000, 1.5), "inout"), (t_resp + 0.2 - t_you, (600, 990, 1.85), "out"), (t14 - t_you, (606, 988, 1.9), "lin")], tin=("whip", 1, 0), shake=[(t_resp, 24, 0.45)], flash=(t_resp, (255, 226, 150)), amb="amb_forest")
    sfx(t_resp, "drum_low", 0.4); sfx(t_resp, "bell_soft", 0.3)

    # ---- l14  Daya... / means be kind. / Ahimsa... / means do not hurt.
    t_kind = at("l14", 3); t_ah = at("l14", 4); t_not = at("l14", 7); t_hurt = at("l14", 8); t15 = at("l15")
    def daya(c, t, V):
        yard(c, t, V)
        with V(1.0) as cc:
            u = ramp(t, t14, 0.8); k = ramp(t, t_kind, 0.4)
            p, y = boy(cc, dict(torso=34, neck=6, hip_f=-92, kn_f=118, hip_b=-6, kn_b=96, ft_b=40, sh_f=-52, el_f=-26, wr_f=-40, hand_f="open", sh_b=-20, el_b=-70, brow=-0.6, smile=k, look=(4, 5)), 330, 1.2, t, dy=150, light=(-4, -3))
            hx, hy = at_world(330, y, 1.2, 1, joint(p, "hand_f")); rx = lerp(hx + 520, hx + 190, u)
            halo(cc, hx + 90, hy, 150 + 110 * k, (255, 200, 90), 0.3 + 0.5 * k); sparkle(cc, hx + 96, hy - 6, 40 + 50 * k, (255, 246, 210), k, rot=t * 50)
            rat_at(cc, t, rx, FL - 44 - 6 * abs(math.sin(t * 20)) * (1 - u), 0.5, -6 * k, -1.0, pad=2.0 * (1 - u), eye=1.3, brow=-0.2, look=-3)
        yard_fg(c, t, V)
    F.shot("daya", t14, daya, [(0, (640, 1180, 1.5)), (t_kind - t14, (600, 1200, 1.85), "inout"), (t_ah - t14, (596, 1204, 1.95), "out")], tin="dip", flash=(t_kind, (255, 226, 150)), amb="amb_forest")
    sfx(t_kind, "chime_cloud", 0.36)
    def ahimsa(c, t, V):
        yard(c, t, V)
        with V(1.0) as cc:
            u = ramp(t, t_not - 0.1, 0.5); dr = max(0.0, t - t_hurt)
            p, y = boy(cc, dict(torso=lerp(-8, 6, u), neck=lerp(-4, 16, u), sh_f=lerp(-164, -20, u), el_f=lerp(-30, -12, u), hand_f="fist" if dr <= 0 else "open", sh_b=lerp(14, 8, u), el_b=-22, brow=lerp(1.0, -0.5, u), eye=1.1, look=(3, 4), hip_f=-8, hip_b=8), 400, 1.2, t, light=(-4, -3))
            hx, hy = at_world(400, y, 1.2, 1, joint(p, "hand_f")); ang = lerp(-164, -20, u) + 222
            if dr <= 0: sx, sy, sa = hx, hy, ang
            else:
                fy = hy + 1400 * dr * dr; g = FL - 16; sx = hx + 60 * dr; sy = min(fy, g) - (60 * abs(math.sin((dr - 0.36) * 9)) * math.exp(-4 * max(0.0, dr - 0.36)) if fy >= g else 0); sa = ang + 300 * min(dr, 0.5)
            cc.save(); cc.translate(sx, sy); cc.rotate(sa); cc.drawLine(0, 50, 0, -260, stroke((255, 200, 140), 230, 40)); cc.drawLine(0, 50, 0, -260, stroke((16, 14, 30), 255, 32)); cc.restore()
            rat_at(cc, t, 860, FL - 44, 0.5, 0, -1.0, pad=0.0, eye=1.3, brow=lerp(-1.0, 0.0, u), look=-3)
            halo(cc, 860, FL - 60, 200, (255, 200, 90), 0.5 * ramp(t, t_hurt, 0.5))
        yard_fg(c, t, V)
    F.shot("ahimsa", t_ah, ahimsa, [(0, (500, 800, 1.6)), (t_not - t_ah, (520, 840, 1.75), "inout"), (t_hurt + 0.3 - t_ah, (600, 1150, 1.7), "inout"), (t15 - t_ah, (640, 1160, 1.75), "out")], tin=("whip", -1, 0), shake=[(t_hurt + 0.3, 14, 0.3)], amb="amb_forest")
    sfx(t_hurt + 0.3, "sit_thump", 0.4); sfx(t_hurt + 0.5, "bell_soft", 0.3)

    # ---- l15  This... / is your dharma.
    t_dh = at("l15", 3); t16 = at("l16")
    def dharma(c, t, V):
        yard(c, t, V)
        with V(1.0) as cc:
            k = ramp(t, t15, t_dh - t15 + 0.2)
            p, y = boy(cc, dict(torso=-2, neck=-6, sh_f=-40, el_f=-124, hand_f="open", sh_b=10, el_b=-14, brow=0.2, eye=1.15, look=(4, -2)), 480, 1.3, t, light=(-4, -3))
            cx, cy = at_world(480, y, 1.3, 1, joint(p, "chest")); fl = 0.9 + 0.1 * math.sin(t * 11)
            halo(cc, cx + 20, cy, (120 + 260 * k) * fl, (255, 190, 80), 0.5 + 0.4 * k); sparkle(cc, cx + 24, cy, (40 + 70 * k), (255, 246, 210), 0.6 + 0.4 * k, rot=t * 40)
            embers(cc, W, H, t, n=16)
        yard_fg(c, t, V)
    F.shot("your dharma", t15, dharma, [(0, (520, 900, 1.3)), (t_dh - t15, (520, 860, 1.6), "inout"), (t16 - t15, (520, 850, 1.75), "out")], tin=("whip", 0, -1), flash=(t_dh, (255, 220, 140)), amb="amb_forest")
    sfx(t_dh, "bloom_pad", 0.4); sfx(t_dh, "bell_soft", 0.36)

    # ---- l16  Krishna says: ... is dear to me.   (verse card on top, living picture below)
    t_dear = at("l16", 13); t17 = at("l17")
    def krishna(c, t, V):
        grove(c, t, V)
        with V(1.0) as cc:
            g = math.sin(t * 1.6); k = ramp(t, t_dear, 0.6)
            halo(cc, 640, 1000, 520, (255, 200, 110), 0.5); disc(cc, 640, 1010, 250, (255, 224, 150), halo=2.2, a=0.55)
            pk = dict(torso=-2, neck=6 + 2 * g, sh_f=-96 + 4 * g, el_f=-80, wr_f=30, hand_f="open", sh_b=14, el_b=-22, smile=0.8, eye=0.9, look=(-2, 4), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, 650, 1500 - 312 * 1.3, 1.3, t, 5, -1.0, (255, 220, 160), 4.4)
            rat_at(cc, t, 330, 1500 - 46, 0.55, -8, 1.0, pad=0.0, eye=1.3, brow=-0.2, look=3)
            halo(cc, 360, 1440, 130 + 90 * k, (255, 200, 90), 0.35 + 0.4 * k); sparkle(cc, 420, 1400, 30 + 50 * k, (255, 246, 210), k, rot=t * 40)
        grove_fg(c, t, V); top_dim(c, V, ramp(t, t16 - 0.3, 0.6))
    F.shot("krishna", t16, krishna, [(0, (560, 1010, 1.25)), (t17 - t16, (540, 960, 1.0), "inout")], tin="dip", drift=0.6, amb="amb_forest")
    sfx(t16 + 0.1, "bell_soft", 0.36); sfx(t_dear, "shimmer", 0.34)

    # ---- l17  This is / Sanatan Dharma. / Be a proud Hindu.
    t_be = at("l17", 4); t_proud = at("l17", 6); t_loop = D - 1.1
    def namaste(t): k = math.sin(t * 1.4); return dict(torso=-2, neck=-8 + k, sh_f=-30, el_f=-98, wr_f=-36, hand_f="reach", sh_b=-34, el_b=-94, wr_b=-36, hand_b="reach", brow=0.1, smile=0.6, eye=1.0, look=(4, -3))
    def sanatan(c, t, V, s=1.0, x=300):
        dawn(c, t, V, ramp(t, t17, 2.5, "out"))
        with V(1.0) as cc:
            boy(cc, namaste(t), x, s, t, rim=(255, 226, 170), light=(4, -3)); embers(cc, W, H, t, n=14)
        top_dim(c, V, 1.0)
    F.shot("sanatan dharma", t17, lambda c, t, V: sanatan(c, t, V), [(0, (540, 900, 0.92)), (t_be - t17, (540, 880, 1.04), "inout")], tin=("whip", 0, -1), drift=0.6, amb="amb_forest")
    F.shot("proud hindu", t_be, lambda c, t, V: sanatan(c, t, V, 1.5, 380), [(0, (480, 900, 1.25)), (t_proud - t_be + 0.2, (500, 860, 1.5), "inout"), (t_loop - t_be, (506, 850, 1.58), "out")], flash=(t_proud, (255, 220, 140)), drift=0.6, amb="amb_forest")
    sfx(t17, "bloom_pad", 0.4); sfx(t_proud, "bell_soft", 0.4); sfx(t_proud, "shimmer", 0.3)
    F.shot("loop", t_loop, lambda c, t, V: hook(c, t - D, V), [(0, (RX + 40, WL + 200, 1.2)), (D - t_loop, (RX + 130, WL - 20, 2.3), "inout")], tin=("whip", 0, 1), amb="amb_night")
    return F

if __name__ == "__main__": cli(build)

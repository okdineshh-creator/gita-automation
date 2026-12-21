#!/usr/bin/env python3
"""s901 v4 - Vidura's parable of the man in the well, directed by Fable on the p25 kit.
Same script, same line timing (timeline.json) and same house look as v3; the animation is rebuilt so it is NOTICEABLE:
34 shots instead of 24, subjects 40-70% of the frame, parallax on every set, whip cuts with motion blur, a camera roll,
acting on every line (eyes, brow, jaw, hands, cloth), honey as the hottest pixel, a living source card, a true loop.
run:  .venv/bin/python tools/build_s901_v4.py episodes/s901 [--fps 60] [--stills auto] [--check] [--strip t0,t1]"""
import math, sys
from pathlib import Path
import numpy as np, skia
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
from p25 import _rr, _stroke_path
import well25 as v3
CACHE = {}
SNAKE_RIM = col((150, 255, 170)); TEAL = (170, 228, 255)
def rot(x, y, a):
    r = math.radians(a); return (x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r))

# ================================================================== sets
def stones(k, w, h, bw, bh, rgb, seed=1):
    k.drawRect(skia.Rect(0, 0, w, h), skia.Paint(Color=col(tuple(v * 0.42 for v in rgb))))
    rng = np.random.default_rng(seed)
    for r in range(int(h / bh)):
        for i in range(-1, int(w / bw) + 1):
            x = i * bw + (r % 2) * bw / 2; y = r * bh; s = rng.uniform(0.8, 1.12)
            if rng.uniform() < 0.05: continue
            fill(k, _rr(skia.Rect(x + 5, y + 5, x + bw - 5, y + bh - 5), 15), col(tuple(min(255, v * s) for v in rgb)))
            k.drawLine(x + 18, y + 9, x + bw - 18, y + 9, skia.Paint(Color=col(tuple(min(255, v * s * 1.35 + 8) for v in rgb), 110), StrokeWidth=3, AntiAlias=True))
def well_bg(c, t, V, scroll=0.0, water=True, moon=True):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (36, 82, 124)), (0.4, (24, 94, 110)), (0.85, (12, 46, 60)), (1, (5, 16, 24))], y0=0, y1=1920)
    if moon:
        with V(0.35) as cc: disc(cc, 540, -160, 190, (235, 242, 255), halo=3.4)
    with V(0.8) as cc:
        img = cached(CACHE, "far", 1700, 1560, lambda k: stones(k, 1700, 1560, 100, 78, (20, 58, 72), 3)); off = scroll % 1560
        for j in range(-1, 4): cc.drawImage(img, -310, -1000 + j * 1560 - off)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, -300), skia.Point(0, 2300)], [col((4, 14, 22), 0), col((4, 14, 22), 215)], [0, 1])
        cc.drawRect(skia.Rect(-400, -1400, 1500, 3600), skia.Paint(Shader=sh))                    # the shaft sinks into the dark
        light_rays(cc, 540, -460, 470, 2600, TEAL, a=0.26, n=6, t=t)
        for i in range(16):
            a = 0.35 + 0.65 * abs(math.sin(t * 0.8 + i)); dot(cc, 190 + h01(i, 5) * 700, (-300 + h01(i, 9) * 2300 - scroll) % 2600 - 400, 3.6, CYAN, a * 0.7)
    with V(1.0) as cc:
        img = cached(CACHE, "near", 460, 1560, lambda k: stones(k, 460, 1560, 132, 104, (46, 108, 122), 8)); off = (scroll * 1.25) % 1560
        for j in range(-1, 4): cc.drawImage(img, -300, -1000 + j * 1560 - off); cc.drawImage(img, 920, -1000 + j * 1560 - off)
        for x0, x1 in ((160, 60), (920, 1020)):
            sh = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)], [col((2, 8, 14), 170), col((2, 8, 14), 0)], [0, 1])
            cc.drawRect(skia.Rect(min(x0, x1), -1400, max(x0, x1), 3600), skia.Paint(Shader=sh))
            cc.drawLine(x0, -1400, x0, 3600, skia.Paint(Color=col(TEAL, 110), StrokeWidth=3, AntiAlias=True))
        if water:
            fill(cc, P((-600, 2200), (1700, 2200), (1700, 3900), (-600, 3900)), col((5, 14, 22)))
            glow(cc, 540, 2235, 130, TEAL, 0.25, core=False)
            for k in range(8):
                y = 2206 + k * 24; a = 0.6 - k * 0.07
                cc.drawLine(200 + 50 * math.sin(t * 1.1 + k), y, 880 - 50 * math.sin(t * 1.4 + k), y, skia.Paint(Color=col((130, 215, 190), 255 * a), StrokeWidth=3.5, AntiAlias=True))
def well_fg(c, t, V, dust=True):
    with V(1.55) as cc:
        for i, (x, l) in enumerate(((20, 800), (1060, 620), (-70, 1500), (1150, 1300))):
            pts = chain(x, -800, 0, 12, (l + 800) / 12, 0, 3.0, t + i, 1.1, 0.5); fill(cc, ribbon(pts, 28, 10), col((5, 9, 15)))
            for j in range(3, 12, 2):
                cc.save(); cc.translate(*pts[j]); cc.rotate(70 if j % 4 == 1 else -70); fill(cc, oval(0, -30, 17, 34), col((5, 9, 15))); cc.restore()
    if dust:
        with V(1.25) as cc:
            for i in range(18):
                x = 180 + h01(i, 31) * 720 + 30 * math.sin(t * 0.6 + i); y = (h01(i, 47) * 2200 - t * (18 + 30 * h01(i, 3))) % 2200 - 150
                dot(cc, x, y, 1.8 + 2.4 * h01(i, 2), GOLD, 0.35 + 0.4 * abs(math.sin(t * 1.3 + i)))
def comb_at(c, t, x=380, y=150, s=0.8, bright=1.0):
    halo(c, x, y + 90 * s, 330 * s, (255, 170, 60), 0.34 * bright); honeycomb(c, t, x, y, s, min(1.0, bright) * 0.6)
    for k in range(4): bee(c, t, x + 120 * s * math.cos(t * 2.3 + k * 1.7), y + 90 * s + 70 * s * math.sin(t * 3.1 + k * 1.1), k)
def well_top(c, t, mice=True):
    rig = Rig(); v3.branch(c, rig, -80, 150, 1160, 100, w=64, leaves=14, t=t); rig.draw(c, rim=RIM, light=(-4, 4))
    if mice:
        for x, white, fl in ((470, True, -1), (640, False, 1)):
            c.save(); c.translate(x, 96); c.scale(0.34 * fl, 0.34); mouse(c, t + white, white); c.restore()

def trunks(cc, t, layer, dark, n0, n1, spacing, wmin, wmax, vines=True):
    for i in range(n0, n1):
        x = i * spacing + (h01(i, layer) - 0.5) * spacing * 0.5; w = wmin + (wmax - wmin) * h01(i, layer + 9)
        fill(cc, P((x - w / 2, 2100), (x + w / 2, 2100), (x + w * 0.36, -900), (x - w * 0.36, -900)), col(dark))
        fill(cc, oval(x + 40 * (h01(i, 4) - 0.5), 40 + 220 * h01(i, 6), 240 + 120 * h01(i, 8), 150 + 60 * h01(i, 2)), col(dark))
        if vines:
            v = skia.Path(); vx = x + (h01(i, 12) - 0.5) * 60; v.moveTo(vx, -100); v.cubicTo(vx + 50, 300, vx - 50, 600, vx + 12 * math.sin(t + i), 760 + 200 * h01(i, 3))
            cc.drawPath(v, skia.Paint(Color=col(dark), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8))
def jungle(c, t, V, eyes=(), eyes_t=None, mouth=None):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (30, 26, 76)), (0.42, (78, 50, 120)), (0.72, (150, 86, 128)), (1, (30, 20, 44))], y0=0, y1=1920)
    with V(0.12) as cc: disc(cc, 760, 430, 130, (244, 240, 255), halo=3.6); stars(cc, W, H, t, n=50, a=0.7)
    with V(0.35) as cc: trunks(cc, t, 1, (70, 46, 104), -6, 20, 250, 40, 80, False)
    with V(0.6) as cc: trunks(cc, t, 2, (38, 26, 62), -6, 22, 330, 60, 110)
    with V(1.0) as cc:
        for i, (x, y) in enumerate(eyes):
            if eyes_t is not None and t < eyes_t + i * 0.14: continue
            pop = 1 + 0.8 * pulse(t, (eyes_t or 0) + i * 0.14, 0.06, 0.25); bl = 0.1 if math.sin(t * 0.9 + i * 2.1) > 0.97 else 1.0
            glow(cc, x - 20, y, 12 * pop, (255, 190, 60), bl); glow(cc, x + 20, y, 12 * pop, (255, 190, 60), bl)
        fill(cc, P((-4000, 1424), (9000, 1424), (9000, 3200), (-4000, 3200)), INK)
        cc.drawLine(-4000, 1424, 9000, 1424, skia.Paint(Color=col((170, 120, 190), 120), StrokeWidth=3))
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 1424), skia.Point(0, 1640)], [col((110, 70, 140), 110), col((110, 70, 140), 0)], [0, 1])
        cc.drawRect(skia.Rect(-4000, 1424, 9000, 1640), skia.Paint(Shader=sh))                     # moonlit mist on the ground
        for i in range(-60, 200):
            x = i * 44 + 20 * h01(i, 1); hh = 40 + 90 * h01(i, 2)
            fill(cc, P((x - 9, 1426), (x + 9, 1426), (x + 4 + 14 * math.sin(t * 1.5 + i), 1426 - hh)), INK)
        if mouth is not None:                      # the hidden well mouth with its creeper mat
            mx, broken = mouth
            fill(cc, oval(mx, 1440, 250, 56), col((16, 14, 26))); cc.drawPath(oval(mx, 1440, 250, 56), rim_paint(5, col((150, 170, 200), 200)))
            if broken < 1:
                for i in range(40):
                    a = h01(i, 3) * 6.283; r = h01(i, 5) ** 0.5; cc.save(); cc.translate(mx + 235 * r * math.cos(a), 1440 + 50 * r * math.sin(a)); cc.rotate(h01(i, 7) * 360)
                    fill(cc, oval(0, 0, 26, 12), col((26, 74, 42))); cc.restore()
                for i in range(5): dot(cc, mx - 160 + i * 80, 1436 + 10 * math.sin(i * 2.0), 4, GREEN, 0.5 + 0.4 * math.sin(t * 2 + i))
def jungle_fg(c, t, V):
    with V(1.4) as cc: trunks(cc, t, 5, (6, 5, 12), -6, 14, 1500, 70, 110, False)

def hall(c, t, V, lamps_t=None, dark=0.0):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (52, 14, 28)), (0.5, (130, 50, 44)), (0.8, (214, 124, 64)), (1, (50, 22, 20))], y0=0, y1=1920)
    with V(0.2) as cc: disc(cc, 600, 800, 190, (255, 214, 150), halo=2.6, a=0.6 * (1 - dark * 0.6))
    with V(0.55) as cc:
        for i in range(-3, 9):
            x = -200 + i * 300; arch = skia.Path(); arch.moveTo(x - 140, 1600); arch.lineTo(x - 140, 520)
            for k in range(5): arch.quadTo(x - 140 + k * 56 + 28, 420 - 30 * math.sin(k / 4 * math.pi), x - 140 + (k + 1) * 56, 520 - 70 * math.sin((k + 1) / 5 * math.pi))
            for q in ((x + 140, 1600), (x + 170, 1600), (x + 170, -600), (x - 170, -600), (x - 170, 1600)): arch.lineTo(*q)
            arch.close(); fill(cc, arch, col((36, 12, 20)))
            for k in range(6): dot(cc, x - 155, 600 + k * 130, 4, GOLD, 0.6)
    with V(1.0) as cc:
        fill(cc, P((-3000, 1300), (5000, 1300), (5000, 3200), (-3000, 3200)), col((14, 8, 14)))
        for k in range(100):
            r = k // 25; i = k % 25; s = 1 + r * 0.5; x = 540 + (i - 12 + (r % 2) * 0.5) * 78 * s; y = 1318 + r * 62 * s ** 0.6
            off = None if lamps_t is None else lamps_t + r * 0.22 + ((i * 7) % 25) * 0.028
            a = 1.0
            if off is not None and t > off:
                a = max(0.0, 1 - (t - off) * 5)
                if a <= 0:
                    sm = max(0.0, 1 - (t - off) / 1.6); u = (t - off)
                    cc.drawPath(ribbon(chain(x, y - 14 * s, 180, 5, 16 * s * (0.4 + u), 0, 14, t, 3, 0.9), 3 * s, 9 * s), skia.Paint(Color=col((220, 210, 200), 90 * sm), AntiAlias=True))
            fl = 0.85 + 0.15 * math.sin(t * 9 + k)
            if a > 0: glow(cc, x, y - 14 * s, 13 * s * fl, AMBER, a); halo(cc, x, y - 14 * s, 40 * s, (255, 150, 60), 0.3 * a)
            fill(cc, P((x - 10 * s, y), (x + 10 * s, y), (x + 6 * s, y + 8 * s), (x - 6 * s, y + 8 * s)), INK)
    if dark > 0:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-3000, -3000, 4000, 5000), skia.Paint(Color=skia.Color(8, 4, 14, int(200 * dark))))
def hall_fg(c, t, V):
    with V(1.7) as cc:
        for x in (-520, 1500):
            fill(cc, P((x - 110, -900), (x + 110, -900), (x + 110, 3000), (x - 110, 3000)), col((10, 5, 10)))
            for k in range(8): dot(cc, x + 80 * (1 if x < 0 else -1), 300 + k * 170, 6, GOLD, 0.7)
def throne(c, rig, x, y):
    rig.add(c, P((x - 120, y), (x + 130, y), (x + 130, y + 26), (x - 120, y + 26)))
    rig.add(c, P((x - 120, y - 360), (x - 86, y - 420), (x - 56, y - 360), (x - 56, y), (x - 120, y)))
    rig.add(c, P((x - 110, y + 20), (x - 84, y + 20), (x - 84, y + 190), (x - 110, y + 190))); rig.add(c, P((x + 96, y + 20), (x + 122, y + 20), (x + 122, y + 190), (x + 96, y + 190)))
    rig.add(c, P((x - 60, y - 96), (x + 96, y - 96), (x + 110, y - 74), (x - 60, y - 74)))                       # armrest
    rig.later(c, lambda cc: [dot(cc, x - 90, y - 370 + k * 62, 6.5, GOLD if k % 2 else CYAN) for k in range(6)])

# ================================================================== creatures
def mouse(c, t, white=False, chew=1.0, rw=5.0):
    """root at the feet, facing right, ~330 px long"""
    rig = Rig(); j = math.sin(t * 24) * chew
    rig.add(c, ribbon(chain(-150, -40, 100, 8, 34, -16, 10, t, 4.0, 0.7), 16, 5))                               # curling tail
    rig.add(c, oval(-50, -62, 104, 70)); rig.add(c, oval(30, -54, 92, 58))
    for x in (-90, -40, 60): rig.add(c, P((x - 16, -14), (x + 16, -14), (x + 24, 0), (x - 12, 0)))
    c.save(); c.translate(100, -60); c.rotate(4 * j)
    rig.add(c, oval(0, -4, 50, 44)); rig.add(c, P((20, -34), (104, 6), (20, 30)))
    rig.add(c, oval(-16, -52, 26, 30)); rig.add(c, oval(14, -54, 22, 26))
    c.save(); c.translate(30, 22); c.rotate(10 + 9 * j); rig.add(c, P((0, -6), (58, -4), (30, 12), (0, 10))); c.restore()   # chewing jaw
    def face(cc):
        for ex, ey, er in ((-16, -52, 15), (14, -54, 12)): cc.drawOval(skia.Rect(ex - er, ey - er * 1.2, ex + er, ey + er * 1.2), skia.Paint(Color=col((255, 170, 180) if white else (90, 60, 70)), AntiAlias=True))
        cc.drawCircle(44, -12, 8, skia.Paint(Color=col((200, 40, 70) if white else (255, 224, 150)), AntiAlias=True)); cc.drawCircle(46, -14, 2.6, skia.Paint(Color=col((255, 255, 255)), AntiAlias=True))
        if not white: glow(cc, 44, -12, 7, (255, 224, 150), 0.8)
        cc.drawCircle(102, 6, 5, skia.Paint(Color=col((255, 150, 160)), AntiAlias=True))
        for k in (-1, 0, 1): cc.drawLine(84, 8, 140, 2 + k * 18 + 4 * j, skia.Paint(Color=col((255, 255, 255) if not white else (90, 80, 110), 170), StrokeWidth=1.8, AntiAlias=True))
        cc.drawRect(skia.Rect(74, 20, 84, 32), skia.Paint(Color=col((255, 250, 235)), AntiAlias=True))             # teeth
    rig.later(c, face); c.restore()
    if white: rig.draw(c, rim=col((64, 54, 96)), rw=rw, ink=col((228, 224, 238)), light=(3, -3), lit=col((255, 255, 255)))
    else: rig.draw(c, rim=RIM, rw=rw, light=(4, -4))
def cobra(c, t, rise=1.0, hood=1.0, strike=0.0, mouth=0.0, s=1.0):
    """root at the water line"""
    rig = Rig(); c.save(); c.scale(s, s); h = 440 * rise; pts = []
    for i in range(16):
        u = i / 15; x = 70 * math.sin(u * 3.0 + t * 1.5) * (1 - u * 0.55) * min(1, rise) + strike * 60 * u * u; pts.append((x, 30 - h * u - strike * 110 * u * u))
    coil = skia.Path(); coil.moveTo(-40, 40); coil.cubicTo(-300, 70, -280, 130, -90, 112); coil.cubicTo(80, 100, 200, 122, 300, 70); coil.cubicTo(350, 40, 390, 60, 430, 48)
    rig.add(c, _stroke_path(coil, 54)); rig.add(c, ribbon(pts, 72, 50))
    hx, hy = pts[-1]; nx, ny = pts[-4]; ang = math.degrees(math.atan2(hx - nx, -(hy - ny)))
    c.save(); c.translate(hx, hy); c.rotate(ang * 0.6); w = 56 + 84 * hood
    hd = skia.Path(); hd.moveTo(0, 190); hd.cubicTo(-w * 0.5, 150, -w * 1.15, 20, -w * 0.7, -70); hd.cubicTo(-w * 0.5, -120, -40, -128, 0, -128)
    hd.cubicTo(40, -128, w * 0.5, -120, w * 0.7, -70); hd.cubicTo(w * 1.15, 20, w * 0.5, 150, 0, 190); hd.close(); rig.add(c, hd)
    rig.add(c, P((-52, -96), (52, -96), (60, -150), (34, -196), (-34, -196), (-60, -150)))
    def deco(cc):
        for sd in (-1, 1):                         # hood ribs
            for k in range(3):
                r_ = skia.Path(); r_.moveTo(sd * 16, -60 + k * 44); r_.quadTo(sd * w * 0.5, -70 + k * 44, sd * w * (0.78 - k * 0.1), -30 + k * 50)
                cc.drawPath(r_, skia.Paint(Color=col(GREEN, 120 * hood), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, StrokeCap=skia.Paint.kRound_Cap))
        for k in range(6): cc.drawLine(-24 + (k % 2) * 6, 78 + k * 17, 24 - (k % 2) * 6, 78 + k * 17, skia.Paint(Color=col(GREEN, 90), StrokeWidth=3, AntiAlias=True))
        e = 0.7 + 0.3 * math.sin(t * 6) ** 2
        for sd in (-1, 1):
            glow(cc, sd * 27, -156, 17, (200, 255, 120), e)
            cc.drawPath(P((sd * 27 - 3.5, -170), (sd * 27 + 3.5, -170), (sd * 27 + 3.5, -142), (sd * 27 - 3.5, -142)), skia.Paint(Color=INK, AntiAlias=True))
        if mouth > 0.05:
            fill(cc, oval(0, -116, 36, 6 + 24 * mouth), col((214, 50, 60)))
            for sd in (-1, 1): fill(cc, P((sd * 24, -116 - 18 * mouth), (sd * 13, -116 - 18 * mouth), (sd * 17, -116 + 16 * mouth)), col((255, 250, 235)))
        if mouth > 0.05 or math.sin(t * 3.1) > 0.45:
            tg = skia.Path(); y0 = -196 if mouth <= 0.05 else -110; tg.moveTo(0, y0); tg.lineTo(0, y0 - 40); tg.lineTo(-12, y0 - 58); tg.moveTo(0, y0 - 40); tg.lineTo(12, y0 - 58)
            cc.drawPath(tg, skia.Paint(Color=skia.Color(240, 70, 80), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, StrokeCap=skia.Paint.kRound_Cap))
    rig.later(c, deco); c.restore()
    rig.draw(c, rim=SNAKE_RIM, rw=4.5, light=(0, -4)); c.restore()
EHEADS = [(-78, 300, 0.80), (30, 250, 0.84), (-46, 380, 0.90), (4, 420, 0.96), (-22, 250, 1.0), (40, 400, 1.06)]     # (angle up from forward, reach, size) back to front
def ehead(c, t, i, pop=1.0, trunk_reach=0.0, rw=5.0):
    rig = Rig(); c.save(); c.scale(pop, pop); c.rotate(-6 + 4 * math.sin(t * 1.3 + i * 1.7))
    c.save(); c.translate(-50, 0); c.rotate(14 * math.sin(t * 2.2 + i)); rig.add(c, oval(-34, 18, 78, 110)); c.restore()                     # flapping ear
    rig.add(c, oval(0, 0, 92, 86)); rig.add(c, oval(40, -52, 50, 40))
    L = 9 + int(5 * trunk_reach)
    rig.add(c, ribbon(chain(70, 24, -34, L, 34, 13 - 5 * trunk_reach, 16, t + i * 0.9, 2.6, 0.6), 56, 20))
    def deco(cc):
        tk = skia.Path(); tk.moveTo(52, 56); tk.quadTo(120, 120, 168, 84)
        cc.drawPath(tk, skia.Paint(Color=skia.Color(250, 242, 220), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=13, StrokeCap=skia.Paint.kRound_Cap))
        e = skia.Path(); e.moveTo(28, -14); e.quadTo(42, -27, 58, -14); e.quadTo(42, -5, 28, -14)
        cc.drawPath(e, skia.Paint(Color=skia.Color(250, 246, 236), AntiAlias=True)); cc.drawCircle(45, -15, 4.6, skia.Paint(Color=INK, AntiAlias=True))
        for k in range(4): dot(cc, 6 + k * 20, -66 - 6 * math.sin(k * 1.2), 5.5, GOLD if (k + i) % 2 else CYAN)
        dot(cc, 36, -90, 7.5, AMBER)
    rig.later(c, deco); rig.draw(c, rim=RIM_COOL, rw=rw, light=(4, -5), ink=col((10 + (5 - i) * 4, 9 + (5 - i) * 4, 16 + (5 - i) * 8))); c.restore()
def elephant(c, t, heads=6.0, legs=12, stomp=0.0, rw=5.0):
    """six heads fanned so each one reads, twelve legs in two depth rows; root at the feet line centre, ~1000 px wide"""
    def leg(x, lift, back):
        w = 36 if back else 48; top = -300
        p = P((x - w, top), (x + w, top), (x + w * 0.9, -22 - lift), (x + w * 1.1, -lift), (x - w * 1.1, -lift), (x - w * 0.9, -22 - lift)); return p
    for row, back in ((0, True), (1, False)):
        rig = Rig()
        if not back:
            body = skia.Path(); body.moveTo(-430, -250); body.cubicTo(-490, -560, -270, -740, -20, -730); body.cubicTo(230, -720, 370, -640, 390, -400); body.lineTo(400, -250); body.close(); rig.add(c, body)
            rig.add(c, ribbon(chain(-440, -500, 40, 6, 44, -4, 12, t, 3, 0.8), 18, 8))
        for i in range(6):
            n = i * 2 + (0 if back else 1)
            if n >= legs: continue
            x = -350 + i * 138 + (46 if back else 0); lift = 95 * stomp * max(0.0, math.sin(t * 7 - n * 0.52)) ** 2
            rig.add(c, leg(x, lift, back))
            if not back: rig.later(c, lambda cc, x=x, lift=lift: [dot(cc, x - 20 + k * 20, -8 - lift, 4.5, WHITE, 0.9) for k in range(3)])
        if not back:
            def saddle(cc):
                bl = skia.Path(); bl.moveTo(-330, -560); bl.quadTo(-40, -470, 250, -560); bl.lineTo(240, -330); bl.quadTo(-40, -270, -320, -330); bl.close()
                cc.drawPath(bl, skia.Paint(Color=col((120, 40, 70), 150), AntiAlias=True)); cc.drawPath(bl, rim_paint(4, col(GOLD, 200)))
                for k in range(8): dot(cc, -300 + k * 76, -320 + 30 * math.sin(k / 7 * math.pi), 7, GOLD if k % 2 else AMBER)
            rig.later(c, saddle)
        rig.draw(c, rim=RIM_COOL, rw=rw, light=(4, -5), ink=col((26, 24, 48)) if back else INK)
    for i, (a, r, sz) in enumerate(EHEADS):
        pop = heads[i] if isinstance(heads, (list, tuple)) else 1.0
        if pop <= 0.01: continue
        c.save(); c.translate(300 + r * math.cos(math.radians(a)) * 0.9, -520 + r * math.sin(math.radians(a)) * 0.8 + 6 * math.sin(t * 1.4 + i)); ehead(c, t, i, pop * sz * 0.9, rw=rw); c.restore()
def big_cat(c, t, rw=5.0):
    """a leaping beast: only a shape and two eyes"""
    rig = Rig(); rig.add(c, ribbon([(-330, 30), (-180, -30), (0, -50), (170, -20), (300, 40)], 150, 110))
    rig.add(c, oval(340, 20, 96, 80)); rig.add(c, P((290, -50), (300, -110), (340, -56))); rig.add(c, P((360, -56), (400, -112), (410, -40)))
    for x, a in ((-300, 50), (-250, 70), (250, -60), (310, -75)):
        c.save(); c.translate(x, 40); c.rotate(a); rig.add(c, taper(250, 70, 34)); c.restore()
    rig.add(c, ribbon(chain(-340, 10, 60, 8, 44, 9, 10, t, 5, 0.6), 34, 14))
    rig.later(c, lambda cc: (glow(cc, 372, 6, 13, (255, 190, 60)), fill(cc, P((392, 40), (430, 52), (396, 66)), col((255, 250, 235)))))
    rig.draw(c, rim=col((255, 170, 90)), rw=rw, light=(0, -5))

# ================================================================== the hanging man
PIV = (540, 110); HIP = 780; MS = 1.25
def hang_pose(t, th_lag=0.0, drink=0.0, reach=0.0, fear=0.5, smile=0.0, jaw=0.0, eye=1.0, look=(0, 0), flail=0.0):
    fw = 40 * flail * math.sin(t * 13)
    return dict(root=180, shawl=False, torso=12 * drink, neck=-6 + 44 * drink, jaw=jaw, smile=smile, eye=eye, look=look, brow=-fear, flutter=7,
                hip_f=-5 + fw * 0.2, kn_f=8, hip_b=6 - fw * 0.2, kn_b=-4, ft_f=-24, ft_b=-12,
                sh_f=lerp(150, -16, reach) + th_lag * 1.6 + fw, el_f=lerp(-22, -14, reach), hand_f="reach" if reach > 0.4 else ("open" if flail > 0.3 or fear > 0.8 else "relax"),
                sh_b=126 + th_lag * 2.2 - fw, el_b=34, hand_b="open" if flail > 0.3 else "relax")
def hang(c, t, th, pose, dip=0.0, fray=0.0, light=(-3.5, -3)):
    c.save(); c.translate(PIV[0], PIV[1] + dip); c.rotate(th); rig = Rig()
    top = -30 - dip; slack = max(0.0, min(1.0, -dip / 300))            # the creeper pays out from the branch, slack while he still falls
    pts = [(lerp(0, 60 * math.sin(k * 2.2 + t * 9), slack) * (1 if 0 < k < 4 else 0) + (0, 9, -7, 5, 0)[k], lerp(top, 402, k / 4)) for k in range(5)]
    rig.add(c, ribbon(pts, 18 - 8 * fray, 18)); rig.add(c, oval(0, 404, 40, 17))
    for j, (x, y) in enumerate(pts[1:4]):
        c.save(); c.translate(x, y); c.rotate(75 if j % 2 else -75); rig.add(c, oval(0, -26, 15, 30)); c.restore()
    c.translate(0, HIP); c.scale(MS, MS); human(c, rig, pose, "traveller", t, seed=3); rig.draw(c, rim=col((255, 220, 150)), light=light); c.restore()
def mouth_xy(th, drink, dip=0.0):
    x, y = rot(62, -44, -6 + 44 * drink); x, y = rot(x + 4, y - 204, 12 * drink); x, y = rot(x * MS, y * MS, 180); x, y = rot(x, y + HIP, th)
    return PIV[0] + x, PIV[1] + dip + y
def face_xy(th, drink=0.0, dip=0.0):
    x, y = rot(20, -70, -6 + 44 * drink); x, y = rot(x + 4, y - 204, 12 * drink); x, y = rot(x * MS, y * MS, 180); x, y = rot(x, y + HIP, th)
    return PIV[0] + x, PIV[1] + dip + y
def honey_fall(c, t, hits, th_fn, drink_fn, x0=386, y0=300, dur=0.85, size=1.5):
    """drops that leave the comb and land in his mouth exactly at each hit time"""
    for ht in hits:
        u = (t - (ht - dur)) / dur
        if 0 <= u < 1:
            mx, my = mouth_xy(th_fn(ht), drink_fn(ht)); q = u * u
            drop(c, lerp(x0, mx, q), lerp(y0, my - 10, q), size * (1 + 0.5 * u)); halo(c, lerp(x0, mx, q), lerp(y0, my - 10, q), 70, (255, 200, 80), 0.5)
        a = pulse(t, ht, 0.05, 0.45)
        if a > 0:
            mx, my = mouth_xy(th_fn(t), drink_fn(t)); sparkle(c, mx, my, 80 * a + 16, (255, 236, 170), a, rot=t * 90); halo(c, mx, my, 200, (255, 180, 60), 0.5 * a)

def run_pose(ph, fear=0.6, reach=0.0, look=(0, 0), smile=0.0, jaw=6.0):
    s = math.sin(ph); k = math.cos(ph)
    return dict(torso=16, neck=-10 - 10 * reach, hip_f=-46 * s, kn_f=38 + 44 * max(0, k), hip_b=46 * s, kn_b=38 + 44 * max(0, -k), ft_f=10 * s, ft_b=-10 * s,
                sh_f=lerp(56 * s, -128, reach), el_f=lerp(-80, -8, reach), hand_f="reach" if reach > 0.5 else "fist", sh_b=-56 * s, el_b=-80, hand_b="fist",
                trail=58, flutter=12, brow=-fear, eye=1.25 if fear > 0.5 else 1.0, look=look, jaw=jaw, smile=smile)

# ================================================================== the film (25 shots, cut to the real voice)
def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    t_snap = at("l06", 2); t_jerk = at("l09", 7) + 0.12
    def th(t):
        a = 5.5 * math.sin(1.5 * t + 0.5)
        if t >= t_snap: tau = t - t_snap; a += 26 * math.exp(-0.75 * tau) * math.sin(3.4 * tau)
        if t >= t_jerk: tau = t - t_jerk; a += 7 * math.exp(-1.8 * tau) * math.sin(9 * tau)
        return a
    lag = lambda t, f=th: f(t - 0.16) - f(t)
    def well(c, t, V, th_fn=th, drink=lambda t: 0.0, reach=0.0, fear=0.5, smile=0.0, jaw=0.0, eye=1.0, look=(0, 0), hits=(), cobra_kw=None, dip=0.0, fray=0.0,
             flail=0.0, comb=1.0, mice=True, idle_drops=True, man=True):
        well_bg(c, t, V)
        with V(1.0) as cc:
            well_top(cc, t, mice); comb_at(cc, t, bright=comb)
            if cobra_kw is not None:
                cc.save(); cc.translate(620, 2205); cobra(cc, t, **cobra_kw); cc.restore()
            if man: hang(cc, t, th_fn(t), hang_pose(t, lag(t, th_fn), drink(t), reach, fear, smile, jaw, eye, look, flail), dip, fray)
            if idle_drops and not hits:
                for j in range(2):
                    ph = (t / 1.5 + j * 0.5) % 1.0; drop(cc, 386, lerp(300, 1500, ph * ph), 1.3, min(1, ph * 8) * (1 - max(0, ph - 0.9) * 10))
            honey_fall(cc, t, hits, th_fn, drink)
        well_fg(c, t, V)
    th0 = lambda t: 7.0 * math.sin(1.6 * t + 0.5)                       # the hook's swing; the loop shot replays it shifted by D
    M0 = mouth_xy(0, 1.0)
    # ---- l01  A man hangs in a dark well, / over a snake.   ONE move: face -> whole man -> down to the strike
    t_over = at("l01", 7); t_snake = at("l01", 9); t2 = at("l02")
    def hook(c, t, V):
        r = 0.3 + 0.75 * ramp(t, t_over - 0.1, 0.45, "back"); s = pulse(t, t_snake, 0.10, 0.5)
        well(c, t, V, th0, fear=0.9, eye=1.3, look=(0, 3 + 3 * ramp(t, t_over, 0.3)), jaw=10, flail=0.7 * s,
             cobra_kw=dict(rise=r, hood=ramp(t, t_over + 0.1, 0.25, "back"), strike=s, mouth=s, s=1.0 + 0.12 * s))
    fx0, fy0 = face_xy(th0(0))
    F.shot("hook", 0, hook, [(0, (fx0, fy0, 2.4)), (0.25, (fx0, fy0, 2.3), "lin"), (1.35, (540, 900, 1.2), "inout"), (t_over, (540, 930, 1.22), "lin"),
                             (t_snake + 0.05, (585, 1640, 1.45), "inout"), (t2, (592, 1600, 1.58), "out")], shake=[(t_snake, 34, 0.5)], amb="amb_night")
    sfx(0.05, "heartbeat", 0.5); sfx(0.95, "heartbeat", 0.45); sfx(t_over, "riser", 0.3, dur=round(t_snake - t_over, 2)); sfx(t_snake, "whoosh_deep", 0.4)
    # ---- l02  And all he wants / is more honey.   mouth close-up, the drop lands, then up to the comb
    t_hit2 = at("l02", 3) + 0.08; t_more = at("l02", 5); t3 = at("l03")
    dr2 = lambda t: ramp(t, t2 + 0.05, 0.4)
    def wants(c, t, V):
        b = ramp(t, t_hit2, 0.4)
        well(c, t, V, drink=dr2, fear=0.6 * (1 - b), smile=b, jaw=20 * dr2(t) * (1 - 0.6 * b), eye=1.2 - 0.9 * b, look=(4, -4), hits=(t_hit2,), reach=b,
             comb=1.0 + 0.25 * ramp(t, t_more, 0.3), cobra_kw=dict(rise=1.0, hood=1.0))
        with V(1.0) as cc:
            sw = ramp(t, t_more - 0.2, 0.9); drop(cc, 385, 300 + 22 * sw, 1.3 + 1.3 * sw); sparkle(cc, 385, 302 + 22 * sw, (50 + 26 * math.sin(t * 7)) * sw, (255, 240, 190), 0.9 * sw, rot=t * 60)
    w2 = lambda t: 1 - ramp(t, t_more - 0.1, 0.55)
    F.shot("he wants", t2, wants, [(0, (M0[0] + 50, M0[1] - 50, 1.7)), (t_more - 0.1 - t2, (M0[0] + 30, M0[1] - 40, 2.0), "inout"), (t_more + 0.5 - t2, (400, 400, 1.9, 3), "inout"), (t3 - t2, (388, 320, 2.3, 4), "out")],
           tin=("whip", 0, -1), track=lambda t: ((mouth_xy(th(t), dr2(t))[0] - M0[0]) * w2(t), (mouth_xy(th(t), dr2(t))[1] - M0[1]) * w2(t)), flash=(t_hit2, (255, 226, 150)), amb="amb_night")
    sfx(t_hit2, "chime_cloud", 0.4); sfx(t_more + 0.3, "bloom_pad", 0.3)
    # ---- l03  Vidura told this / to a king who lost / a hundred sons.
    t_king = at("l03", 5); t_100 = at("l03", 9); t4 = at("l04")
    def court(c, t, V, lamps_t=None, talk=1.0, dark=0.0, bow=0.0, point=0.0):
        hall(c, t, V, lamps_t, dark)
        with V(1.0) as cc:
            rig = Rig(); throne(cc, rig, 700, 1150); cc.save(); cc.translate(710, 1140)
            human(cc, rig, dict(torso=6 + 10 * bow, neck=10 + 22 * bow + 3 * math.sin(t), hip_f=-88, kn_f=90, hip_b=-84, kn_b=86, sh_f=-34, el_f=-58, hand_f="fist", sh_b=-12, el_b=-40), "king", t)
            cc.restore(); rig.draw(cc, rim=col((255, 200, 140)), light=(-3.5, -2))
            tear = (t * 0.7) % 1.0; glow(cc, 762 + 50 * bow, 866 + 44 * bow + tear * 130, 8, (200, 232, 255), 0.95 * (1 - tear))
            rig = Rig(); cc.save(); cc.translate(270, 1130); g = math.sin(t * 2.1)
            human(cc, rig, dict(torso=5, neck=6 + 3 * g, jaw=9 * talk * abs(math.sin(t * 10)), sh_f=lerp(-20, -52, point) + 8 * g, el_f=lerp(-50, -84, point) - 10 * g, wr_f=-20, hand_f="open", sh_b=14, el_b=-30, look=(3, 0), brow=-0.4), "vidura", t, seed=5)
            cc.restore(); rig.draw(cc, rim=col((255, 214, 160)))
            embers(cc, W, H, t, n=14)
        hall_fg(c, t, V)
    F.shot("vidura", t3, lambda c, t, V: court(c, t, V, point=ramp(t, t3 + 0.15, 0.45, "back")), [(0, (250, 900, 1.8)), (t_king - t3, (390, 900, 1.6), "inout")], tin="dip", amb="amb_palace")
    F.shot("the king", t_king, lambda c, t, V: court(c, t, V, bow=ramp(t, t_king + 0.15, 0.8), lamps_t=t_100 + 0.05, talk=0.0),
           [(0, (700, 900, 2.0)), (t_100 - t_king, (735, 890, 2.15), "inout"), (t4 - t_king, (600, 1150, 1.05), "inout")], tin=("whip", 1, 0), amb="amb_palace")
    sfx(t3 + 0.1, "bell_soft", 0.34); sfx(t_100 + 0.05, "wind_gust", 0.34, dur=1.2); sfx(t_100 + 0.3, "breath_sigh", 0.3)
    # ---- l04  A man was running / from wild beasts.
    t_wild = at("l04", 5); t5 = at("l05"); t_fell = at("l05", 2); t_shaft = at("l05", 5) - 0.05
    WELL_X = 3400.0; VX = 760.0
    def runner_x(t): return WELL_X - (t_fell - t) * VX
    EYES = [(runner_x(t4) + dx, y) for dx, y in ((-420, 1180), (-700, 980), (-180, 860), (-950, 1240), (-560, 760), (-1200, 1050), (-100, 1260), (380, 700), (900, 1150), (1500, 900), (2100, 1200), (2600, 800))]
    def run(c, t, V):
        fear = lerp(0.6, 1.0, ramp(t, t_wild - 0.1, 0.2)); jungle(c, t, V, eyes=EYES, eyes_t=t4 + 0.15, mouth=(WELL_X + 60, 0))
        with V(1.0) as cc:
            ph = t * 11.5; x = runner_x(t)
            for k in range(5):                                    # kicked-up leaves
                u = ((t * 3 + k * 0.2) % 1.0); cc.save(); cc.translate(x - 60 - 240 * u, 1410 - 150 * math.sin(u * 3.1) * (0.5 + h01(k, 2))); cc.rotate(t * 500 + k * 70); fill(cc, oval(0, 0, 15, 7), col((60, 130, 80), 255 * (1 - u))); cc.restore()
            rig = Rig(); cc.save(); cc.translate(x, 1424 - 312 - 16 * abs(math.sin(ph)))
            human(cc, rig, run_pose(ph, fear, look=(-7, 0) if fear > 0.8 else (2, 0)), "traveller", t, seed=3); cc.restore(); rig.draw(cc, rim=col((255, 205, 170)))
        with V(1.3) as cc:
            if 0 <= (t - t_wild) / 0.7 <= 1:
                def cat(k, tt):
                    uu = (tt - t_wild) / 0.7; k.save(); k.translate(runner_x(tt) - 1150 + 1250 * uu, 1080 - 330 * math.sin(uu * 3.14)); k.rotate(-22 + 44 * uu); k.scale(1.25, 1.25); big_cat(k, tt); k.restore()
                smear(cc, cat, t, 3, 1 / 60)
        jungle_fg(c, t, V)
    F.shot("running", t4, run, [(0, (640, 1010, 1.3)), (t_wild - t4, (620, 1000, 1.4), "inout"), (t5 - t4, (520, 940, 1.75), "inout")], tin=("whip", 1, 0), track=lambda t: (runner_x(t) - 540, 0),
           shake=[(t_wild + 0.4, 22, 0.4)], amb="amb_forest")
    for k in range(int((t_fell - t4) / 0.27)): sfx(t4 + 0.1 + k * 0.27, "footstep_dirt", 0.34, pan=0.15 * (-1) ** k)
    sfx(t_wild, "whoosh_deep", 0.42)
    # ---- l05  He fell into a well, / hidden by creepers.
    def mat(c, t, V):
        jungle(c, t, V, eyes=EYES, mouth=(WELL_X + 60, 1.0 if t > t_fell else 0.0))
        with V(1.0) as cc:
            f = t - t_fell; x = min(runner_x(t), WELL_X + 60); ph = t * 11.5
            y = 1424 - 312 - 16 * abs(math.sin(ph)) if f < 0 else 1424 - 312 + f * f * 2600
            pose = run_pose(ph, 1.0, look=(-7, 0)) if f < 0 else dict(torso=-10, neck=-20, sh_f=-150 + 30 * math.sin(t * 20), sh_b=160 + 30 * math.sin(t * 17), el_f=-20, el_b=20, hand_f="open", hand_b="open", hip_f=-30, kn_f=60, hip_b=30, kn_b=30, jaw=24, eye=1.4, brow=-1, trail=-150, flutter=16)
            rig = Rig(); cc.save(); cc.translate(x, y); human(cc, rig, pose, "traveller", t, seed=3); cc.restore()
            cc.save(); clip = skia.Path(); clip.addRect(skia.Rect(-9000, -9000, 9000, 1440)); cc.clipPath(clip, doAntiAlias=True); rig.draw(cc, rim=col((255, 205, 170))); cc.restore()
            if f >= 0:                                            # the creeper mat bursts
                for k in range(34):
                    a = -1.57 + (h01(k, 3) - 0.5) * 2.6; sp = 500 + 900 * h01(k, 5); px = WELL_X + 60 + math.cos(a) * sp * f + (h01(k, 8) - 0.5) * 300; py = 1430 + math.sin(a) * sp * f + 1500 * f * f
                    cc.save(); cc.translate(px, py); cc.rotate(k * 40 + t * 600); fill(cc, oval(0, 0, 28, 12), col((40, 120, 66))); cc.restore()
                fill(cc, oval(WELL_X + 60, 1440, 250 * min(1, f * 6), 56 * min(1, f * 6)), col((4, 6, 10)))
        jungle_fg(c, t, V)
    F.shot("he fell", t5, mat, [(0, (runner_x(t5) + 120, 1120, 1.5)), (t_fell - t5, (WELL_X + 20, 1180, 1.75), "in"), (t_shaft - t5, (WELL_X + 60, 1300, 2.0, -5), "out")], shake=[(t_fell, 30, 0.45)], amb="amb_forest")
    sfx(t_fell, "cloth_rustle", 0.5); sfx(t_fell + 0.05, "bow_release", 0.3)
    t6 = at("l06")
    def falling(c, t, V):
        u = t - t_shaft; well_bg(c, t, V, scroll=u * 3300, water=False, moon=False)
        with V(1.0) as cc:
            for k in range(16):                                   # speed lines and torn leaves racing upward
                x = 200 + h01(k, 21) * 680; y = (h01(k, 22) * 2400 - u * (2600 + 1500 * h01(k, 23))) % 2400 - 240
                cc.drawLine(x, y, x, y - 260 - 200 * h01(k, 4), skia.Paint(Color=col(TEAL, 70), StrokeWidth=4, AntiAlias=True))
            for k in range(10):
                x = 220 + h01(k, 41) * 640; y = (h01(k, 42) * 2400 - u * 2300) % 2400 - 240; cc.save(); cc.translate(x, y); cc.rotate(u * 700 + k * 50); fill(cc, oval(0, 0, 30, 13), col((40, 120, 66))); cc.restore()
            for k, x in enumerate((250, 830)):                    # creepers whipping past, reaching in
                fill(cc, ribbon(chain(x, -300, (20 if k == 0 else -20) * math.sin(u * 7 + k), 12, 190, 0, 26, t, 9, 0.8), 22, 14), col((14, 40, 26)))
            def man(k, tt):
                uu = tt - t_shaft; rig = Rig(); k.save(); k.translate(540 + 70 * math.sin(uu * 3.3), 900 + 90 * math.sin(uu * 2.1)); k.scale(1.3, 1.3)
                human(k, rig, dict(root=uu * 300, sh_f=-140 + 40 * math.sin(tt * 15), sh_b=150 + 40 * math.sin(tt * 13), el_f=-40, el_b=40, hand_f="open", hand_b="open", hip_f=-40 + 30 * math.sin(tt * 12), hip_b=40, kn_f=60, kn_b=30, jaw=24, eye=1.4, brow=-1, flutter=18, trail=180 - uu * 300), "traveller", tt, seed=3)
                rig.draw(k, rim=col((255, 220, 150)), light=(-3.5, -3)); k.restore()
            smear(cc, man, t, 3, 1 / 55)
        well_fg(c, t, V, dust=False)
    F.shot("falling", t_shaft, falling, [(0, (540, 900, 1.55, -5)), (t6 - t_shaft, (540, 940, 1.2, 6), "inout")], tin=("whip", 0, 1), amb="amb_night")
    sfx(t_shaft, "wind_gust", 0.5, dur=round(t6 - t_shaft + 0.3, 2))
    # ---- l06  The creepers caught him, / upside down.
    t_up = at("l06", 4); t7 = at("l07")
    def dipf(t): return -360 * (1 - ((t - t6) / (t_snap - t6)) ** 2) if t < t_snap else 70 * math.exp(-5 * (t - t_snap)) * math.sin(16 * (t - t_snap))   # continuous: no pop at the snap
    def caught(c, t, V):
        s = pulse(t, t_snap, 0.06, 0.6)
        well(c, t, V, fear=1.0, eye=1.4, jaw=22, dip=dipf(t), flail=max(s, 0.6 if t < t_snap else 0), cobra_kw=dict(rise=0.3, hood=0.2), idle_drops=False, mice=False)
        with V(1.0) as cc:
            f = t - t_snap
            if f >= 0:
                for k in range(22):                               # leaves and dust shaken loose by the jolt
                    a = h01(k, 3) * 6.283; sp = 200 + 500 * h01(k, 5); cc.save(); cc.translate(540 + math.cos(a) * sp * f * 0.9, 300 + math.sin(a) * sp * f * 0.5 + 1100 * f * f); cc.rotate(k * 40 + t * 500)
                    fill(cc, oval(0, 0, 24, 10), col((40, 120, 66), 255 * max(0, 1 - f / 1.3))); cc.restore()
                sparkle(cc, 540, 510, 150 * s + 10, TEAL, s)
    F.shot("caught", t6, caught, [(0, (540, 560, 1.5)), (t_snap - t6, (540, 640, 1.65), "in"), (t_up - t6, (540, 880, 1.18), "out")], shake=[(t_snap, 46, 0.6)], flash=(t_snap, (200, 240, 255)), amb="amb_night")
    sfx(t_snap, "bow_creak", 0.5); sfx(t_snap, "cloth_rustle", 0.4)
    F.shot("upside down", t_up, lambda c, t, V: well(c, t, V, fear=0.9, eye=1.3, look=(4 * math.sin(t * 5), 3), jaw=12, cobra_kw=dict(rise=0.3, hood=0.2), idle_drops=False),
           [(0, (540, 1150, 1.9, 180)), (0.22, (540, 1150, 1.9, 180), "lin"), (1.05, (540, 1000, 1.25, 0), "inout"), (t7 - t_up, (540, 990, 1.3, 0))], drift=0.6, amb="amb_night")
    sfx(t_up + 0.2, "swish_long", 0.4)
    # ---- l07  Below him, / a huge snake.
    t_huge = at("l07", 3); t8 = at("l08")
    def below(c, t, V):
        s = pulse(t, t_huge, 0.10, 0.6)
        well(c, t, V, fear=1.0, eye=1.4, look=(0, 6), jaw=18, flail=0.5 * s, cobra_kw=dict(rise=0.3 + 0.85 * ramp(t, t7 + 0.15, 0.6, "back"), hood=ramp(t, t_huge - 0.05, 0.22, "back"), mouth=0.8 * s, s=1.12 + 0.15 * s), idle_drops=False)
    F.shot("below him", t7, below, [(0, (540, 1300, 1.3)), (t_huge - t7, (600, 1680, 1.45), "inout"), (t8 - t7, (605, 1620, 1.62), "out")], tin=("whip", 0, 1), shake=[(t_huge, 40, 0.55)], flash=(t_huge, (170, 255, 190)), amb="amb_night")
    sfx(t7 + 0.15, "riser", 0.3, dur=round(max(0.4, t_huge - t7 - 0.15), 2))
    # ---- l08  Above, an elephant / with six faces / and twelve feet.
    t_six = at("l08", 3); t_twelve = at("l08", 6); t9 = at("l09")
    def above(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (20, 26, 70)), (0.5, (44, 50, 112)), (1, (20, 26, 70))], y0=0, y1=1920)
        with V(0.3) as cc: stars(cc, W, H, t, n=70); disc(cc, 540, 780, 350, (244, 242, 255), halo=2.0)
        with V(0.75) as cc:                                        # the elephant leans over the rim, trunk reaching into the well
            lean = ramp(t, t8, 0.6, "back"); cc.save(); cc.translate(230 + 150 * lean, 500 + 120 * lean); cc.rotate(58); ehead(cc, t, 4, 3.2, trunk_reach=1.0, rw=1.6); cc.restore()
        with V(1.0) as cc:
            v3.well_ring(cc, t)
            for k in range(12):
                u = ((t - t8) * 0.9 + h01(k, 6)) % 1.0; dot(cc, 250 + h01(k, 2) * 500, 420 + u * 1300, 4 + 5 * h01(k, 9), (200, 190, 170), 0.8 * (1 - u))
        with V(1.3) as cc:
            rig = Rig(); v3.branch(cc, rig, -160, 1420, 1240, 1330, w=70, leaves=10, t=t); rig.draw(cc, rim=RIM_COOL, light=(0, -4))
    F.shot("above", t8, above, [(0, (540, 1040, 1.0, -4)), (t_six - t8, (540, 900, 1.2, 3), "out")], tin=("whip", 0, -1), shake=[(t8 + 0.4, 26, 0.5)], amb="amb_night")
    HEAD_T = [at("l08", 4) + k * 0.11 for k in range(5)]
    def eleph(c, t, V):
        stomp = ramp(t, t_twelve - 0.1, 0.25); jungle(c, t, V, mouth=(1250, 1.0))
        with V(1.0) as cc:
            order = (0, 1, 2, 3, 5); pops = [1.0] * 6                       # the main head is there from the start; five more pop in on "six faces"
            for n, i in enumerate(order): pops[i] = E((t - HEAD_T[n]) / 0.2, "back") if t >= HEAD_T[n] else 0.0
            cc.save(); cc.translate(330, 1424); cc.scale(0.85, 0.85); elephant(cc, t, heads=pops, stomp=stomp); cc.restore()
            if stomp > 0:
                for n in range(12):
                    ph = (t * 7 - n * 0.52) % 6.283
                    if 3.3 < ph < 4.6: x = 330 + (-350 + (n // 2) * 138 + (46 if n % 2 == 0 else 0)) * 0.85; glow(cc, x, 1418, 40 * (ph - 3.3), (190, 170, 200), 0.35 * (4.6 - ph), core=False)
        jungle_fg(c, t, V)
    STOMPS = [t_twelve + 0.05 + k * 0.224 for k in range(int((t9 - t_twelve) / 0.224))]
    F.shot("six faces twelve feet", t_six, eleph, [(0, (720, 900, 1.3)), (t_twelve - 0.12 - t_six, (760, 900, 1.45), "inout"), (t_twelve + 0.3 - t_six, (350, 1190, 1.9), "inout"), (t9 - t_six, (370, 1170, 1.75), "lin")],
           shake=[(h, 12, 0.12) for h in HEAD_T] + [(s_, 16, 0.2) for s_ in STOMPS], drift=0.5, amb="amb_forest")
    for k, h in enumerate(HEAD_T): sfx(h, "tick", 0.4, tock=bool(k % 2))
    # ---- l09  White and black mice / chew the creeper / holding him.
    t_chew = at("l09", 4); t_hold = at("l09", 7); t10 = at("l10")
    SNAPS = [t_chew + 0.12 + k * 0.27 for k in range(3)]
    def mice(c, t, V):
        well_bg(c, t, V, water=False)
        with V(1.0) as cc:
            rig = Rig(); v3.branch(cc, rig, -300, 880, 1400, 840, w=130, leaves=6, t=t); rig.draw(cc, rim=RIM, light=(0, -4))
            n_s = sum(1 for s_ in SNAPS if t >= s_)
            for k in range(7):                                    # the creeper is seven strands; they snap one by one
                x = 520 + k * 13; broken = k in (1, 5, 3)[:n_s]
                if not broken:
                    pts = [(x + 5 * math.sin(j * 1.1 + k * 2 + t * 2), 900 + j * 110) for j in range(13)]
                    cc.drawPath(ribbon(pts, 13, 13), rim_paint(3, col((120, 220, 140), 200))); fill(cc, ribbon(pts, 13, 13), col((12, 34, 22))); continue
                f = t - SNAPS[(1, 5, 3).index(k)]
                cc.drawPath(ribbon(chain(x, 900, (k - 3) * 22 * min(1, f * 6), 4, 34, (k - 3) * 9, 12, t, 14, 0.9), 11, 4), skia.Paint(Color=col((70, 150, 80)), AntiAlias=True))
            for j in range(4): cc.save(); cc.translate(512 + (j % 2) * 98, 1040 + j * 230); cc.rotate(-70 if j % 2 == 0 else 70); fill(cc, oval(0, -34, 20, 40), col((16, 50, 30))); cc.drawPath(oval(0, -34, 20, 40), rim_paint(3, col((120, 220, 140), 180))); cc.restore()
            for k in range(8):
                u = ((t * 1.6 + h01(k, 3)) % 1.0); dot(cc, 500 + 120 * h01(k, 4), 900 + u * 500, 3.5, (210, 180, 120), 1 - u)
            win = E((t - t9) / 0.3, "back"); bin_ = E((t - at("l09", 2) + 0.1) / 0.3, "back")
            cc.save(); cc.translate(lerp(-300, 330, win), 792); cc.scale(1.25, 1.25); mouse(cc, t, True, 1.0); cc.restore()
            cc.save(); cc.translate(lerp(1400, 800, bin_), 776); cc.scale(-1.25, 1.25); mouse(cc, t + 0.13, False, 1.0); cc.restore()
            for s_ in SNAPS: sparkle(cc, 560, 930, 130 * pulse(t, s_, 0.05, 0.3) + 1, (220, 255, 200), pulse(t, s_, 0.05, 0.3))
    F.shot("mice", t9, mice, [(0, (560, 800, 1.0)), (t_chew - t9, (560, 830, 1.2), "inout"), (t_hold - t9, (560, 900, 2.0), "inout")], tin=("whip", 0, -1), shake=[(s_, 16, 0.2) for s_ in SNAPS], amb="amb_night")
    for s_ in SNAPS: sfx(s_, "hand_clench", 0.5)
    def holding(c, t, V):
        j = t - t_jerk; dip = 0 if j < 0 else 46 * (1 - math.exp(-9 * j) * math.cos(20 * j))
        well(c, t, V, fear=1.0 if j > 0 else 0.5, eye=1.4 if j > 0 else 1.0, look=(0, -6), jaw=20 if j > 0 else 4, dip=dip, fray=min(1, max(0, j * 5)) * 0.7, flail=pulse(t, t_jerk, 0.05, 0.5), idle_drops=False, cobra_kw=dict(rise=0.75, hood=1.0))
    F.shot("holding him", t_hold, holding, [(0, (540, 430, 1.8)), (t10 - t_hold, (540, 880, 1.25), "inout")], tin=("whip", 0, 1), shake=[(t_jerk, 38, 0.5)], amb="amb_night")
    sfx(t_jerk, "bow_creak", 0.5)
    # ---- l10 + l11a  But honey drips / into his mouth. / He keeps drinking,   one shot: the drop swells, falls, the camera follows it into his mouth
    t_mouth = at("l10", 5) + 0.1; t11 = at("l11"); t_more2 = at("l11", 3); t12 = at("l12"); t_rel = t_mouth - 0.85
    HITS = [t_mouth] + [t11 + 0.15 + k * 0.42 for k in range(int((t_more2 - t11 - 0.1) / 0.42) + 1)]
    dr10 = lambda t: ramp(t, t10, 0.5)
    def drips(c, t, V):
        b = ramp(t, t_mouth, 0.4); gulp = max(pulse(t, h, 0.05, 0.25) for h in HITS)
        well(c, t, V, drink=dr10, fear=0.5 * (1 - b), smile=b, jaw=(8 + 16 * ramp(t, t_rel, 0.5)) * (1 - 0.6 * gulp), eye=1.2 - 0.9 * b, look=(4, -5), hits=HITS, reach=0.4 + 0.6 * b, comb=0.9, cobra_kw=dict(rise=0.85, hood=1.0))
        if t < t_rel + 0.1:
            with V(1.0) as cc:
                sw = ramp(t, t10, t_rel - t10, "in"); yb = 300 + 60 * sw; p = skia.Path(); p.moveTo(373, 290); p.cubicTo(366, 300 + 30 * sw, 360 - 14 * sw, yb, 385, yb + 22 + 20 * sw); p.cubicTo(410 + 14 * sw, yb, 404, 300 + 30 * sw, 397, 290); p.close()
                halo(cc, 385, yb + 10, 120, (255, 190, 70), 0.3); fill(cc, p, col((255, 196, 60))); cc.drawCircle(379, yb + 6, 5 + 4 * sw, skia.Paint(Color=col((255, 252, 226), 235), AntiAlias=True))
                sparkle(cc, 385, yb + 8, 40 + 16 * math.sin(t * 7), (255, 244, 200), 0.7, rot=t * 80)
    w10 = lambda t: ramp(t, t_rel, 0.8, "in")
    F.shot("honey drips", t10, drips, [(0, (385, 340, 2.5, -3)), (t_rel - t10, (385, 372, 2.8, 0), "inout"), (t_mouth - t10, (M0[0] + 20, M0[1] - 20, 2.3), "in"), (t11 - t10, (M0[0] + 50, M0[1] - 60, 1.95), "out"), (t_more2 - t10, (M0[0] + 60, M0[1] - 90, 1.75), "inout")],
           tin=("whip", 0, -1), track=lambda t: ((mouth_xy(th(t), 1.0)[0] - M0[0]) * w10(t), (mouth_xy(th(t), 1.0)[1] - M0[1]) * w10(t)), flash=(t_mouth, (255, 220, 130)), shake=[(h, 8, 0.2) for h in HITS], amb="amb_night")
    for k, h in enumerate(HITS): sfx(h, "glint" if k else "chime_cloud", 0.4)
    # ---- l11b  and keeps wanting more.   the big pull-back: everything that is about to kill him, and he only sees the honey
    TAB_HITS = [t_more2 + 0.3 + k * 0.62 for k in range(40)]
    def tableau(c, t, V, dim=0.0):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (30, 26, 76)), (0.3, (78, 50, 120)), (0.5, (24, 94, 110)), (1, (5, 16, 24))], y0=0, y1=1920)
        with V(0.3) as cc: disc(cc, 800, -520, 150, (244, 240, 255), halo=3.4); stars(cc, W, 400, t, n=40, a=0.7)
        with V(0.6) as cc: cc.save(); cc.translate(0, -1900); trunks(cc, t, 2, (38, 26, 62), -3, 8, 330, 60, 110); cc.restore()
        with V(0.8) as cc:
            img = cached(CACHE, "far", 1700, 1560, lambda k: stones(k, 1700, 1560, 100, 78, (20, 58, 72), 3))
            cc.save(); cc.clipRect(skia.Rect(-400, -60, 1500, 3600)); cc.drawImage(img, -310, -60); cc.drawImage(img, -310, 1500)
            sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 2100)], [col((4, 14, 22), 0), col((4, 14, 22), 215)], [0, 1]); cc.drawRect(skia.Rect(-400, -60, 1500, 3600), skia.Paint(Shader=sh))
            light_rays(cc, 540, -80, 470, 2400, TEAL, a=0.26, n=6, t=t); cc.restore()
        with V(1.0) as cc:
            img = cached(CACHE, "near", 460, 1560, lambda k: stones(k, 460, 1560, 132, 104, (46, 108, 122), 8))
            for j in range(2): cc.drawImage(img, -300, -60 + j * 1560); cc.drawImage(img, 920, -60 + j * 1560)
            fill(cc, P((-1500, -110), (165, -110), (165, -40), (-1500, -40)), INK); fill(cc, P((915, -110), (2600, -110), (2600, -40), (915, -40)), INK)
            cc.drawLine(-1500, -110, 2600, -110, skia.Paint(Color=col((170, 120, 190), 140), StrokeWidth=4))
            fill(cc, P((-600, 2200), (1700, 2200), (1700, 3900), (-600, 3900)), col((5, 14, 22)))
            for k in range(6): cc.drawLine(220 + 50 * math.sin(t + k), 2208 + k * 24, 860 - 50 * math.sin(t * 1.3 + k), 2208 + k * 24, skia.Paint(Color=col((130, 215, 190), 150 - k * 20), StrokeWidth=3.5, AntiAlias=True))
            cc.save(); cc.translate(470, -110); cc.scale(0.86, 0.86); elephant(cc, t, stomp=0.6); cc.restore()
            well_top(cc, t, True); comb_at(cc, t, bright=1.25)
            cc.save(); cc.translate(620, 2205); cobra(cc, t, rise=1.05 + 0.08 * math.sin(t * 2), hood=1.0, mouth=0.5 + 0.5 * math.sin(t * 3) ** 2, s=1.1); cc.restore()
            gulp = max(pulse(t, h, 0.05, 0.25) for h in TAB_HITS)
            hang(cc, t, th(t), hang_pose(t, lag(t), 1.0, 1.0, 0.0, 1.0, 24 - 16 * gulp, 0.3))
            honey_fall(cc, t, TAB_HITS, th, lambda t: 1.0)
        well_fg(c, t, V)
        if dim > 0:
            with V(0.0) as cc:
                sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1100)], [skia.Color(4, 4, 12, int(255 * min(1, dim * 1.45))), skia.Color(6, 6, 16, int(255 * dim * 0.75))], [0, 1])
                cc.drawRect(skia.Rect(-3000, -3000, 4000, 5000), skia.Paint(Shader=sh))
    F.shot("wanting more", t_more2, tableau, [(0, (575, 1050, 1.9)), (1.1, (540, 800, 0.56), "inout"), (t12 - t_more2, (540, 790, 0.60), "lin")], shake=[(t_more2 + 0.8 + k * 0.45, 9, 0.2) for k in range(2)], amb="amb_night")
    sfx(t_more2 - 0.1, "whoosh_deep", 0.45); sfx(t_more2 + 0.9, "boom_sub", 0.34)
    # ---- l12  Vidura said: / the well is our body. / The snake, time.
    t_body = at("l12", 2); t_time = at("l12", 7); t13 = at("l13")
    F.shot("vidura said", t12, lambda c, t, V: court(c, t, V, lamps_t=t12 - 9, dark=0.45, bow=1.0, point=1.0), [(0, (240, 800, 2.2)), (t_body - t12, (262, 790, 2.5), "inout")], tin="dip", amb="amb_palace")
    sfx(t12 + 0.05, "bell_soft", 0.34)
    def body(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (22, 20, 60)), (0.55, (40, 60, 110)), (1, (12, 12, 34))], y0=0, y1=1920)
        with V(0.3) as cc: stars(cc, W, H, t, n=60, a=0.7); disc(cc, 540, 820, 330, (60, 110, 150), halo=1.8, a=0.5)
        with V(1.0) as cc:
            rig = Rig(); cc.save(); cc.translate(520, 1260); cc.scale(2.3, 2.3)
            human(cc, rig, dict(sh_f=-18, el_f=-14, sh_b=20, el_b=-8, hand_f="open", hand_b="open", neck=-4 + 2 * math.sin(t * 2), eye=1.0, look=(0, 5)), "traveller", t, seed=4); cc.restore(); rig.draw(cc, rim=col((255, 214, 160)), rw=5)
            g = E((t - t_body - 0.1) / 0.45, "back")
            if g > 0.01:                                          # the well opens inside his chest
                cc.save(); cc.translate(530, 1000); cc.scale(g, g); win = _rr(skia.Rect(-92, -230, 92, 230), 90)
                halo(cc, 0, 0, 300, TEAL, 0.35); cc.save(); cc.clipPath(win, doAntiAlias=True)
                gradient_rect(cc, W, H, [(0, (60, 130, 170)), (1, (6, 20, 30))], y0=-230, y1=230)
                for r in range(-5, 6):
                    for sd in (-1, 1): fill(cc, _rr(skia.Rect(sd * 92 - 26 + (r % 2) * 10, r * 44 - 18, sd * 92 + 26 + (r % 2) * 10, r * 44 + 18), 8), col((40, 100, 116)))
                light_rays(cc, 0, -240, 90, 470, TEAL, 0.5, 4, t)
                rg = Rig(); cc.save(); cc.translate(0, -230); cc.rotate(6 * math.sin(t * 2)); rg.add(cc, P((-2, 0), (2, 0), (2, 150), (-2, 150))); cc.translate(0, 236); cc.scale(0.27, 0.27)
                human(cc, rg, hang_pose(t, 0, 1, 1, 0, 1, 10, 0.4), "traveller", t); cc.restore(); rg.draw(cc, rw=1.6, light=None)
                drop(cc, -40, -200 + ((t * 0.9) % 1.0) ** 2 * 260, 0.7); glow(cc, 30, 212, 6, GREEN); glow(cc, 46, 212, 6, GREEN); dot(cc, -44, -214, 10, GOLD)
                cc.restore(); cc.drawPath(win, rim_paint(6, col(TEAL))); cc.restore()
    F.shot("our body", t_body, body, [(0, (540, 900, 1.0)), (t_time - t_body, (535, 990, 1.7), "inout")], tin=("whip", 1, 0), amb="amb_cosmic")
    sfx(t_body + 0.1, "bloom_pad", 0.36)
    def wheel_sky(c, t, V, flip=0.0):
        with V(0.0) as cc:
            cc.save(); cc.translate(540, 960); cc.rotate(flip); cc.translate(-540, -960)
            gradient_rect(cc, W, H, [(0, (255, 196, 110)), (0.47, (236, 124, 84)), (0.53, (44, 32, 96)), (1, (10, 10, 44))], x0=-1, y0=960, x1=1080, y1=960); cc.restore()
        with V(0.3) as cc: stars(cc, W, H, t, n=60, a=0.8)
        with V(1.4) as cc: embers(cc, W, H, t, n=16, rgb=GOLD)
    def snake_time(c, t, V):
        wheel_sky(c, t, V)
        with V(1.0) as cc:
            halo(cc, 540, 900, 520, (255, 200, 90), 0.3); v3.wheel(cc, t, 540, 900, R=350, spin=t * 60, serpent=min(1.0, (t - t_time) / 0.9)); sparkle(cc, 540, 900, 80 + 20 * math.sin(t * 6), (255, 244, 200), 0.9, t * 50)
    F.shot("snake is time", t_time, snake_time, [(0, (540, 900, 1.9, -20)), (t13 - t_time, (540, 900, 1.12, 0), "out")], tin=("whip", 0, -1), amb="amb_cosmic")
    # ---- l13  The elephant is the year. / The mice, / our days and nights.
    t_mice = at("l13", 5); t14 = at("l14")
    def year(c, t, V):
        wheel_sky(c, t, V)
        with V(1.0) as cc:
            halo(cc, 540, 900, 520, (255, 200, 90), 0.3); sp = (t - t13) * 22; n6 = int((t - t13 - 0.1) / 0.14); n12 = int((t - t13 - 0.9) / 0.07)
            v3.wheel(cc, t, 540, 900, R=350, spin=sp, spokes_on=max(0, n6), marks_on=max(0, n12), serpent=1.0)
            for k in range(min(6, max(0, n6))):               # six little elephant faces ride the six spokes: the six seasons
                a = math.radians(k * 60 + sp); pop = E((t - t13 - 0.1 - k * 0.14) / 0.25, "back")
                cc.save(); cc.translate(540 + 230 * math.cos(a), 900 + 230 * math.sin(a)); ehead(cc, t, k, 0.42 * pop, rw=2.2); cc.restore()
    F.shot("the year", t13, year, [(0, (540, 900, 1.12)), (t_mice - t13, (540, 900, 1.3, 6), "inout")], shake=[(t13 + 0.1 + k * 0.14, 12, 0.1) for k in range(6)], drift=0.5, amb="amb_cosmic")
    for k in range(12): sfx(t13 + 0.9 + k * 0.07, "tick", 0.3, tock=bool(k % 2))
    def days(c, t, V):
        u = (t - t_mice); wheel_sky(c, t, V, flip=180 * E((u % 1.1) / 0.5, "inout") + 180 * int(u / 1.1))
        with V(1.0) as cc:
            halo(cc, 540, 900, 520, (255, 200, 90), 0.3); v3.wheel(cc, t, 540, 900, R=350, spin=u * 200, serpent=1.0)
            eaten = min(0.8, u / (t14 - t_mice) * 0.85)                # the mice eat the rim away: time running out
            arc = skia.Path(); arc.addArc(skia.Rect(540 - 350, 900 - 350, 540 + 350, 900 + 350), u * 150 - 90, 360 * eaten)
            cc.drawPath(arc, skia.Paint(Color=col((30, 22, 60)), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=40))
            for k, white in ((0, True), (1, False)):
                a = math.radians(u * 150 - 90 + (0 if k == 0 else 360 * eaten)); cc.save(); cc.translate(540 + 380 * math.cos(a), 900 + 380 * math.sin(a)); cc.rotate(math.degrees(a) + (90 if k else -90))
                cc.scale(0.62 * (1 if k else -1), 0.62); cc.translate(0, 40); mouse(cc, t, white, 1.0, rw=6); cc.restore()
    F.shot("days and nights", t_mice, days, [(0, (540, 900, 1.3, 6)), (t14 - t_mice, (540, 900, 1.5, -6), "inout")], amb="amb_cosmic")
    for k in range(int((t14 - t_mice) / 1.1) + 1): sfx(t_mice + k * 1.1, "swish_long", 0.34)
    # ---- l14  And the honey? / Every small pleasure / we chase.
    t_every = at("l14", 5); t15 = at("l15", 0, 0.3)
    def honey_macro(c, t, V):
        well_bg(c, t, V, water=False, moon=False)
        with V(1.0) as cc:
            wob = 1 + 0.04 * math.sin(t * 5); halo(cc, 540, 900, 620, (255, 180, 60), 0.45)
            cc.save(); cc.translate(540, 870); cc.scale(21 * wob, 21 / wob); drop(cc, 0, 0, 1.0); cc.restore()
            k = int((t - t14) / 0.36) % 3; a = E(((t - t14) % 0.36) / 0.14, "back")      # small pleasures flicker inside the drop
            cc.save(); cc.translate(540, 960); cc.scale(1.7 * a, 1.7 * a); ink = col((150, 84, 10), 230)
            if k == 0: fill(cc, _rr(skia.Rect(-34, -60, 34, 60), 10), ink); dot(cc, 20, -44, 7, (255, 90, 90))
            elif k == 1: fill(cc, oval(0, 0, 52, 52), ink); cc.drawCircle(0, 0, 36, rim_paint(5, col((255, 236, 170))))
            else:
                for dx, dy in ((-34, 20), (34, 20), (0, -30)): fill(cc, oval(dx, dy, 32, 32), ink)
            cc.restore()
            for i in range(8): sparkle(cc, 540 + 330 * math.cos(t * 0.8 + i * 0.8), 880 + 420 * math.sin(t * 0.8 + i * 0.8), 34 + 20 * math.sin(t * 5 + i), (255, 244, 200), 0.8, t * 70 + i * 20)
        well_fg(c, t, V)
    F.shot("the honey", t14, honey_macro, [(0, (540, 900, 0.9)), (t_every - t14, (540, 900, 1.25), "out")], flash=(t14, (255, 220, 130)), tin=("whip", 0, 1), amb="amb_night")
    CH_X0 = 400.0
    def chase(c, t, V):
        u = t - t_every; x = CH_X0 + u * 560; mx = CH_X0 + (t15 - t_every) * 560 + 520
        jungle(c, t, V, eyes=[(x - 500 + dx, y) for dx, y in ((0, 1150), (-260, 950), (-520, 1230), (-140, 780))], mouth=(mx, 0.0))
        with V(1.0) as cc:
            lx, ly = x + 330 + 30 * math.sin(u * 5), 900 - 60 * math.sin(u * 3.2)
            halo(cc, lx, ly, 300, (255, 190, 70), 0.8); drop(cc, lx, ly, 3.4); sparkle(cc, lx, ly, 70 + 24 * math.sin(t * 7), (255, 244, 200), 0.9, t * 80)
            for k in range(6): dot(cc, lx - 40 - k * 46, ly + 14 * math.sin(t * 6 + k), 6 - k * 0.8, GOLD, 0.8 - k * 0.12)
            ph = t * 10.5; rig = Rig(); cc.save(); cc.translate(x, 1424 - 312 - 14 * abs(math.sin(ph)))
            human(cc, rig, run_pose(ph, 0.0, reach=1.0, look=(6, -3), smile=1.0, jaw=12), "traveller", t, seed=3); cc.restore(); rig.draw(cc, rim=col((255, 214, 150)))
        jungle_fg(c, t, V)
    F.shot("we chase", t_every, chase, [(0, (700, 980, 1.55)), (t15 - t_every, (780, 1000, 1.3), "inout")], tin=("whip", 1, 0), track=lambda t: (CH_X0 + (t - t_every) * 560 - 540, 0), amb="amb_forest")
    for k in range(int((t15 - t_every) / 0.29)): sfx(t_every + 0.1 + k * 0.29, "footstep_dirt", 0.3, pan=0.15 * (-1) ** k)
    # ---- l15  the source card over a living picture, then the loop back to frame 1
    t_loop = D - 1.4
    F.shot("card", t15, lambda c, t, V: tableau(c, t, V, dim=0.62 * ramp(t, t15, 0.5)), [(0, (540, 860, 0.84)), (t_loop - t15, (540, 810, 0.57), "inout")], tin="dip", drift=0.5, amb="amb_night")
    sfx(t15 + 0.1, "bell_soft", 0.36)
    F.shot("loop", t_loop, lambda c, t, V: hook(c, t - D, V), [(0, (540, 880, 1.0)), (1.4, (fx0, fy0, 2.4), "inout")], tin=("whip", 0, 1), amb="amb_night")
    return F

if __name__ == "__main__": cli(build)

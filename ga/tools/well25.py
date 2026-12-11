#!/usr/bin/env python3
"""well25.py - a small 2.5D shadow-puppet renderer in the BhagavadGita Chronicles house style, built for s901
(Vidura's parable of the man in the well). Everything here is NEW: puppets (traveller, blind king, Vidura, cobra,
six-headed elephant, white and black mice, bees, honeycomb) and sets (well interior, jungle at night, creeper-covered
well mouth, hall of lamps, looking up the well at the moon, the wheel of time).
House look: near-black silhouettes with a thin warm rim, white almond eyes, glowing ornament dots, smooth gradient
skies with a big soft disc, floating embers, grain, vignette, bloom.
usage: well25.py <episode dir> [--fps 30] [--scale 1.0] [--stills t1,t2,..] [--out file]"""
import json, math, sys, argparse, subprocess
from pathlib import Path
import numpy as np, cv2, skia

# ------------------------------------------------------------------ style
INK = skia.Color(10, 9, 16); RIM = skia.Color(255, 214, 160); RIM_COOL = skia.Color(200, 225, 255)
GOLD = (255, 205, 90); AMBER = (255, 150, 50); CYAN = (130, 220, 255); WHITE = (255, 250, 235); GREEN = (120, 255, 140)
def col(rgb, a=255): return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(min(255, max(0, a))))   # clamped: overshooting eases must never crash a render
def ease(u, k="inout"):
    u = min(max(u, 0.0), 1.0)
    if k == "inout": return u * u * (3 - 2 * u)
    if k == "out": return 1 - (1 - u) ** 3
    if k == "in": return u ** 3
    return u
def lerp(a, b, u): return a + (b - a) * u
def P(*pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def fill(c, path, color=INK):
    c.drawPath(path, skia.Paint(Color=color, AntiAlias=True))
def rim_paint(w=5, color=RIM):
    return skia.Paint(Color=color, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join)
def glow(c, x, y, r, rgb, a=1.0, core=True):
    if a <= 0.01: return
    p = skia.Paint(Color=col(rgb, 255 * 0.55 * a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 1.1))
    c.drawCircle(x, y, r * 1.6, p)
    if core:
        c.drawCircle(x, y, r * 0.55, skia.Paint(Color=col(tuple(min(255, v * 0.35 + 170) for v in rgb), 255 * a), AntiAlias=True))
def dot(c, x, y, r, rgb, a=1.0):
    c.drawCircle(x, y, r * 2.2, skia.Paint(Color=col(rgb, 120 * a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 1.4)))
    c.drawCircle(x, y, r, skia.Paint(Color=col(rgb, 255 * a), AntiAlias=True))
def gradient_rect(c, w, h, stops, x0=0, y0=0, x1=None, y1=None):
    x1 = w / 2 if x1 is None else x1; y1 = h if y1 is None else y1
    pos = [s[0] for s in stops]; cols = [col(s[1]) for s in stops]
    sh = skia.GradientShader.MakeLinear([skia.Point(x0 if x0 else w / 2, y0), skia.Point(x1, y1)], cols, pos)
    c.drawRect(skia.Rect(-4000, -4000, 8000, 8000), skia.Paint(Shader=sh))
def disc(c, x, y, r, rgb, halo=2.6, a=1.0):
    for k, al in ((halo, 0.10), (halo * 0.6, 0.18), (1.25, 0.35)):
        c.drawCircle(x, y, r * k, skia.Paint(Color=col(rgb, 255 * al * a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * k * 0.35)))
    c.drawCircle(x, y, r, skia.Paint(Color=col(rgb, 255 * a), AntiAlias=True))

# ------------------------------------------------------------------ puppet rig (two passes: rim strokes, then ink fill)
class Rig:
    """collects parts as (path, matrix) so the whole puppet gets one continuous rim"""
    def __init__(s): s.parts = []; s.after = []
    def add(s, c, path): s.parts.append((path, c.getTotalMatrix()))
    def later(s, c, fn): s.after.append((fn, c.getTotalMatrix()))
    def draw(s, c, rim=RIM, rw=5.0, ink=INK):
        for pass_ in (0, 1):
            for path, m in s.parts:
                c.save(); c.setMatrix(m)
                if pass_ == 0: c.drawPath(path, rim_paint(rw / max(1e-3, math.sqrt(abs(m.getScaleX() * m.getScaleY() - m.getSkewX() * m.getSkewY()))) , rim))
                else: fill(c, path, ink)
                c.restore()
        for fn, m in s.after:
            c.save(); c.setMatrix(m); fn(c); c.restore()
def limb(L, w0, w1):
    return P((-w0 / 2, 0), (w0 / 2, 0), (w1 / 2, L), (-w1 / 2, L))
def capsule(L, w):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -w / 2, w / 2, L + w / 2), w / 2, w / 2)); return p
def oval(cx, cy, rx, ry):
    p = skia.Path(); p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry)); return p

def human(c, rig, pose, kind="traveller", t=0.0):
    """root at hip; facing right; ~600 px tall standing at scale 1. pose angles in degrees (0 = limb straight down)."""
    g = pose.get
    thin = 0.86 if kind in ("vidura",) else 1.0
    def arm(side):
        c.save(); c.translate(6 if side == "f" else -8, -190); c.rotate(g("sh_" + side, 10))
        rig.add(c, capsule(118, 36 * thin)); c.translate(0, 118); c.rotate(g("el_" + side, -10))
        rig.add(c, capsule(108, 30 * thin)); c.translate(0, 112); rig.add(c, oval(0, 8, 15, 20))
        if kind == "vidura" and side == "f":     # the staff
            rig.add(c, P((-5, -170), (5, -170), (5, 330), (-5, 330)))
            rig.later(c, lambda cc: dot(cc, 0, -172, 7, GOLD))
        c.restore()
    def leg(side):
        c.save(); c.translate(8 if side == "f" else -6, 8); c.rotate(g("hip_" + side, 0))
        rig.add(c, capsule(150, 48 * thin)); c.translate(0, 152); c.rotate(g("kn_" + side, 0))
        rig.add(c, capsule(150, 38 * thin)); c.translate(0, 156); c.rotate(g("ft_" + side, 0))
        rig.add(c, P((-14, -10), (12, -12), (44, 6), (40, 16), (-14, 16)))
        if kind == "traveller": rig.later(c, lambda cc: dot(cc, 0, -6, 4.5, AMBER))      # anklet
        c.restore()
    c.save(); c.rotate(g("root", 0))
    arm("b"); leg("b")
    # torso
    c.save(); c.rotate(g("torso", 0))
    if kind == "king": rig.add(c, P((-58, 10), (58, 10), (64, -120), (46, -205), (-44, -205), (-62, -120)))
    else: rig.add(c, P((-48 * thin, 12), (50 * thin, 12), (60 * thin, -110), (46 * thin, -200), (-42 * thin, -200), (-58 * thin, -110)))
    # garment
    if kind == "traveller":
        rig.add(c, P((-50, -14), (52, -14), (70, 150), (20, 168), (-10, 150), (-62, 160)))        # dhoti
        rig.add(c, P((-40, -198), (-8, -200), (-60, -40), (-78, -60)))                           # shawl flap on the back
    elif kind == "vidura":
        rig.add(c, P((-46, -14), (46, -14), (60, 300), (-58, 300)))                               # long robe
        rig.add(c, P((-38, -200), (20, -196), (-30, -20), (-66, 60), (-70, -100)))               # shawl
    elif kind == "king":
        rig.add(c, P((-62, -10), (62, -10), (78, 120), (-70, 120)))                               # robe over the lap
    # head
    c.save(); c.translate(4, -206); c.rotate(g("neck", 0))
    rig.add(c, P((-16, 6), (16, 6), (14, -24), (-14, -24)))
    hp = skia.Path(); hp.addCircle(4, -66, 52)
    face = P((36, -96), (52, -72), (62, -64), (50, -58), (52, -46), (44, -40), (42, -28), (30, -18), (0, -20), (0, -96))
    hp.addPath(face); rig.add(c, hp)
    eye_closed = kind == "king" or g("eye", 1.0) < 0.3
    if kind == "traveller":
        rig.add(c, oval(-34, -98, 22, 20))                                                       # hair bun
        rig.add(c, P((24, -24), (46, -30), (40, -4), (22, -2)))                                  # short beard
    elif kind == "vidura":
        rig.add(c, P((-44, -92), (-20, -122), (30, -122), (50, -96), (40, -88), (-40, -84)))     # turban
        rig.add(c, P((18, -34), (50, -36), (44, 40), (26, 70), (12, 10)))                        # long beard
    elif kind == "king":
        rig.add(c, P((14, -36), (52, -38), (50, 60), (30, 96), (8, 20)))                         # long white-ish beard
        crown = P((-42, -96), (44, -96), (40, -130), (30, -112), (20, -150), (8, -118), (-2, -162), (-12, -118), (-24, -150), (-32, -112), (-42, -130))
        rig.add(c, crown)
        def crown_dots(cc):
            for k, x in enumerate((-30, -14, 2, 18, 32)): dot(cc, x, -104, 5.5, GOLD if k % 2 == 0 else CYAN)
            dot(cc, -2, -160, 6, AMBER)
        rig.later(c, crown_dots)
    def eye(cc):
        if eye_closed:
            cc.drawPath(P((26, -72), (42, -70), (42, -68), (26, -69)), skia.Paint(Color=RIM, AntiAlias=True))
        else:
            e = skia.Path(); e.moveTo(24, -70); e.quadTo(34, -80, 46, -70); e.quadTo(34, -62, 24, -70)
            cc.drawPath(e, skia.Paint(Color=skia.Color(245, 240, 230), AntiAlias=True))
            cc.drawCircle(37 + g("look", 0), -70, 3.6, skia.Paint(Color=INK, AntiAlias=True))
        m = skia.Path(); m.moveTo(38, -40); m.quadTo(46, -38 + 6 * g("smile", 0), 52, -44)
        cc.drawPath(m, skia.Paint(Color=RIM, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2))
    rig.later(c, eye)
    c.restore()
    # ornaments: necklace, belt
    def orn(cc):
        for k in range(7):
            a = math.radians(-160 + k * 22); dot(cc, 6 + 34 * math.cos(a) * 0.9, -176 + 26 * math.sin(a) + 30, 4.8, CYAN if k % 3 == 0 else GOLD)
        for k in range(5): dot(cc, -34 + k * 18, 2, 4.2, AMBER)
    rig.later(c, orn)
    c.restore()
    leg("f"); arm("f")
    c.restore()

def cobra(c, rig, t, rise=1.0, open_hood=1.0, eyes=1.0):
    """root at the water line; the neck rises in an S to ~360 px"""
    h = 360 * rise; sway = 22 * math.sin(t * 1.6)
    body = skia.Path(); body.moveTo(-60, 30); body.cubicTo(80, 10, -90, -h * 0.45, sway * 0.6, -h * 0.7); body.cubicTo(sway, -h * 0.85, sway, -h * 0.9, sway, -h)
    rig.add(c, _stroke_path(body, 58))
    coil = skia.Path(); coil.moveTo(-60, 30); coil.cubicTo(-260, 60, -240, 110, -90, 96); coil.cubicTo(60, 86, 170, 104, 250, 60); coil.cubicTo(300, 30, 330, 50, 360, 40)
    rig.add(c, _stroke_path(coil, 46))
    c.save(); c.translate(sway, -h)
    w = 70 + 80 * open_hood
    hood = skia.Path(); hood.moveTo(0, 50); hood.cubicTo(-w, 30, -w * 0.95, -90, -18, -120); hood.lineTo(18, -120); hood.cubicTo(w * 0.95, -90, w, 30, 0, 50); hood.close()
    rig.add(c, hood)
    head = P((-24, -112), (24, -112), (32, -146), (14, -176), (-14, -176), (-32, -146)); rig.add(c, head)
    def deco(cc):
        for k in range(5): dot(cc, -0.55 * w + k * 0.275 * w, -30 - 10 * math.sin(k * 1.3), 4.5, GREEN, 0.75)
        e = 0.65 + 0.35 * math.sin(t * 6) ** 2
        glow(cc, -13, -150, 12, GREEN, eyes * e); glow(cc, 13, -150, 12, GREEN, eyes * e)
        if math.sin(t * 3.1) > 0.6:
            tg = skia.Path(); tg.moveTo(0, -176); tg.lineTo(0, -204); tg.lineTo(-8, -216); tg.moveTo(0, -204); tg.lineTo(8, -216)
            cc.drawPath(tg, skia.Paint(Color=skia.Color(230, 70, 70), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    rig.later(c, deco); c.restore()
def _stroke_path(path, w):
    p = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, AntiAlias=True)
    out = skia.Path(); p.getFillPath(path, out); return out

def elephant(c, rig, t, heads_on=6, legs_on=12):
    """six-headed elephant, side-on facing right, ~1000 px wide; root at the feet line centre"""
    body = skia.Path(); body.moveTo(-420, -230); body.cubicTo(-470, -520, -260, -700, -20, -690); body.cubicTo(220, -680, 360, -600, 380, -380)
    body.lineTo(390, -230); body.close(); rig.add(c, body)
    tail = skia.Path(); tail.moveTo(-430, -480); tail.cubicTo(-500, -420, -480, -320, -500, -260); rig.add(c, _stroke_path(tail, 14))
    for i in range(min(12, legs_on)):
        x = -372 + i * 64
        rig.add(c, P((x - 22, -260), (x + 22, -260), (x + 21, -14), (x + 27, 0), (x - 27, 0), (x - 22, -14)))
    hp = [(330, -660), (420, -560), (470, -440), (300, -520), (390, -400), (250, -400)]
    for i in range(min(6, heads_on)):
        hx, hy = hp[i]
        c.save(); c.translate(hx, hy); c.rotate(-8 + 3 * math.sin(t * 1.3 + i))
        rig.add(c, oval(-62, 18, 64, 92))                                           # ear
        head = skia.Path(); head.addCircle(0, 0, 80); rig.add(c, head)
        trunk = skia.Path(); trunk.moveTo(52, 10); sw = 16 * math.sin(t * 1.7 + i * 0.8)
        trunk.cubicTo(110, 60, 100 + sw, 170, 60 + sw, 200); trunk.cubicTo(40 + sw, 215, 30 + sw, 195, 44 + sw, 185)
        rig.add(c, _stroke_path(trunk, 30))
        def tusk(cc, i=i):
            tk = skia.Path(); tk.moveTo(46, 40); tk.quadTo(96, 84, 124, 62)
            cc.drawPath(tk, skia.Paint(Color=skia.Color(245, 236, 210), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8, StrokeCap=skia.Paint.kRound_Cap))
            e = skia.Path(); e.moveTo(22, -16); e.quadTo(32, -24, 44, -16); e.quadTo(32, -10, 22, -16)
            cc.drawPath(e, skia.Paint(Color=skia.Color(240, 235, 225), AntiAlias=True)); cc.drawCircle(34, -16, 3, skia.Paint(Color=INK, AntiAlias=True))
            for k in range(3): dot(cc, -30 + k * 22, -62, 5, GOLD if (k + i) % 2 else CYAN)
        rig.later(c, tusk); c.restore()
    def saddle(cc):
        for k in range(9): dot(cc, -330 + k * 72, -520 + 30 * math.sin(k * 0.7), 6, GOLD if k % 2 else AMBER)
    rig.later(c, saddle)

def mouse(c, rig, t, white=False, chew=1.0):
    s = 1.0; j = 6 * math.sin(t * 22) * chew
    body = oval(0, 0, 70, 40); rig.add(c, body)
    head = P((50, -24), (110 + j * 0.3, 0), (52, 22)); rig.add(c, head)
    rig.add(c, oval(46, -28, 16, 18))
    tail = skia.Path(); tail.moveTo(-66, 10); tail.cubicTo(-130, 30, -150, -40, -190, -10); rig.add(c, _stroke_path(tail, 7))
    rig.add(c, P((-30, 30), (-18, 30), (-22, 48), (-36, 48))); rig.add(c, P((24, 30), (36, 30), (32, 48), (18, 48)))
    def eye(cc):
        glow(cc, 82, -8, 4, (255, 90, 90) if white else (255, 230, 160), 0.9)
    rig.later(c, eye)

def honeycomb(c, t, x, y, s=1.0, bright=1.0):
    """the idea-object: glowing hex cells; hottest thing on screen"""
    glow(c, x, y + 40 * s, 150 * s, GOLD, 0.55 * bright, core=False)
    shape = skia.Path(); shape.moveTo(x - 80 * s, y - 60 * s); shape.cubicTo(x - 120 * s, y + 80 * s, x - 40 * s, y + 170 * s, x, y + 180 * s)
    shape.cubicTo(x + 40 * s, y + 170 * s, x + 120 * s, y + 80 * s, x + 80 * s, y - 60 * s); shape.close()
    fill(c, shape, col((230, 150, 30))); c.drawPath(shape, rim_paint(4, col((255, 230, 150))))
    c.save(); c.clipPath(shape, doAntiAlias=True)
    r = 22 * s
    for row in range(-3, 10):
        for k in range(-5, 6):
            cx = x + k * r * 1.75 + (row % 2) * r * 0.87; cy = y + row * r * 1.5
            hx = skia.Path()
            for m in range(6):
                a = math.radians(60 * m + 30); q = (cx + r * 0.82 * math.cos(a), cy + r * 0.82 * math.sin(a))
                hx.moveTo(*q) if m == 0 else hx.lineTo(*q)
            hx.close()
            lum = 0.75 + 0.25 * math.sin(t * 2 + row + k)
            fill(c, hx, col((255, int(190 * lum), int(60 * lum))))
    c.restore()
    glow(c, x - 20 * s, y + 40 * s, 40 * s, (255, 240, 180), 0.6 * bright)
def drop(c, x, y, s=1.0, a=1.0):
    p = skia.Path(); p.moveTo(x, y - 18 * s); p.cubicTo(x + 12 * s, y, x + 10 * s, y + 14 * s, x, y + 14 * s); p.cubicTo(x - 10 * s, y + 14 * s, x - 12 * s, y, x, y - 18 * s)
    glow(c, x, y + 2 * s, 26 * s, GOLD, 0.8 * a, core=False)
    fill(c, p, col((255, 200, 70), 255 * a)); c.drawCircle(x - 3 * s, y + 3 * s, 3 * s, skia.Paint(Color=col((255, 250, 220), 230 * a), AntiAlias=True))
def bee(c, t, x, y, k=0):
    fill(c, oval(x, y, 7, 5), col((40, 30, 10))); c.drawCircle(x, y, 4, skia.Paint(Color=col(GOLD), AntiAlias=True))
    wa = 120 + 100 * math.sin(t * 60 + k)
    fill(c, oval(x - 2, y - 7, 6, 4), col((230, 240, 255), wa))

def branch(c, rig, x0, y0, x1, y1, w=46, leaves=10, t=0.0, seed=1):
    b = skia.Path(); b.moveTo(x0, y0); b.cubicTo(lerp(x0, x1, 0.3), y0 - 40, lerp(x0, x1, 0.7), y1 + 30, x1, y1)
    rig.add(c, _stroke_path(b, w))
    rng = np.random.default_rng(seed)
    for i in range(leaves):
        u = (i + 0.5) / leaves; x = lerp(x0, x1, u); y = lerp(y0, y1, u) - 10 + rng.uniform(-20, 20)
        a = rng.uniform(-60, 60) + 6 * math.sin(t * 1.4 + i)
        c.save(); c.translate(x, y); c.rotate(a); rig.add(c, oval(0, -56, 24, 46)); c.restore()
def creeper(c, rig, x0, y0, x1, y1, t, sway=12, w=12, leaves=8):
    v = skia.Path(); m = sway * math.sin(t * 1.2)
    v.moveTo(x0, y0); v.cubicTo(x0 + 30 + m, lerp(y0, y1, 0.35), x1 - 30 + m, lerp(y0, y1, 0.7), x1, y1)
    rig.add(c, _stroke_path(v, w))
    for i in range(leaves):
        u = (i + 1) / (leaves + 1); x = lerp(x0, x1, u) + m * math.sin(u * 3.1); y = lerp(y0, y1, u)
        c.save(); c.translate(x, y); c.rotate(70 if i % 2 else -70); rig.add(c, oval(0, -22, 13, 25)); c.restore()

# ------------------------------------------------------------------ sets (backgrounds, drawn in world space with parallax)
def stars(c, W, H, t, n=90, seed=3, a=1.0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x, y = rng.uniform(-300, W + 300), rng.uniform(-300, H * 0.75); tw = 0.5 + 0.5 * math.sin(t * rng.uniform(1, 3) + i)
        c.drawCircle(x, y, rng.uniform(1.2, 2.8), skia.Paint(Color=col((255, 245, 220), 200 * tw * a), AntiAlias=True))
def embers(c, W, H, t, n=26, seed=5, rgb=AMBER):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, sp = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(15, 40)
        y = (y0 - t * sp) % H; x = x0 + 20 * math.sin(t * 0.7 + i)
        dot(c, x, y, rng.uniform(1.5, 3.5), rgb, 0.5 + 0.4 * math.sin(t + i))

def set_well_inside(c, t, W=1080, H=1920):
    """cut-away of an old stone well at night: teal stone, moonlit mouth at the top, black water below"""
    gradient_rect(c, W, H, [(0, (20, 40, 70)), (0.35, (18, 52, 66)), (0.8, (8, 22, 30)), (1, (3, 8, 12))], y0=-600, y1=2600)
    disc(c, 540, -260, 150, (235, 240, 255), halo=3.2)
    stars(c, W, 300, t, n=30, a=0.6)
    # inner walls: curved courses of stones in two shades
    for side in (-1, 1):
        for row in range(-6, 30):
            y = row * 90
            for k in range(3):
                x = 540 + side * (330 + k * 70 + (row % 2) * 30)
                r = skia.Rect(x - 34, y - 38, x + 34, y + 38)
                fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(r, 14, 14)) if False else _rr(r, 14), col((30 + 10 * k, 60 + 8 * k, 74 + 8 * k)))
    sh = skia.GradientShader.MakeLinear([skia.Point(540, -100), skia.Point(540, 1500)], [col((190, 220, 255), 70), col((190, 220, 255), 0)], [0, 1])
    c.drawPath(P((300, -100), (780, -100), (980, 1600), (100, 1600)), skia.Paint(Shader=sh, AntiAlias=True))
    # rim of the mouth
    fill(c, P((-200, -120), (1280, -120), (1280, -40), (-200, -40)), col((12, 20, 28)))
    # water
    fill(c, P((-400, 1870), (1480, 1870), (1480, 3000), (-400, 3000)), col((4, 10, 16)))
    for k in range(6):
        y = 1880 + k * 22; a = 0.5 - k * 0.07
        c.drawLine(300 + 40 * math.sin(t + k), y, 780 - 40 * math.sin(t * 1.3 + k), y, skia.Paint(Color=col((120, 200, 170), 255 * a), StrokeWidth=3, AntiAlias=True))
def _rr(r, rad):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(r, rad, rad)); return p

def set_jungle(c, t, W=1080, H=1920, cam_x=540):
    gradient_rect(c, W, H, [(0, (26, 22, 60)), (0.45, (60, 40, 96)), (0.75, (118, 70, 110)), (1, (20, 14, 30))], y0=-400, y1=2400)
    disc(c, 760, 420, 120, (240, 236, 255), halo=3.4)
    stars(c, W, H, t, n=50, a=0.7)
    for layer, (dark, ys, n) in enumerate((((44, 30, 70), 1180, 7), ((24, 16, 40), 1240, 6), ((10, 9, 16), 1320, 5))):
        rng = np.random.default_rng(10 + layer)
        for i in range(n):
            x = -300 + i * (1700 / n) + rng.uniform(-60, 60); w = rng.uniform(40, 80) * (1 + layer * 0.3)
            fill(c, P((x - w / 2, ys + 600), (x + w / 2, ys + 600), (x + w * 0.35, -400), (x - w * 0.35, -400)), col(dark))
            for k in range(3):
                vx = x + rng.uniform(-30, 30); v = skia.Path(); v.moveTo(vx, -200); v.cubicTo(vx + 40, 300, vx - 40, 600, vx + 10 * math.sin(t + i), 800 + k * 120)
                c.drawPath(v, skia.Paint(Color=col(dark), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7))
            canopy = oval(x, rng.uniform(0, 200), rng.uniform(220, 320), rng.uniform(140, 200)); fill(c, canopy, col(dark))
    fill(c, P((-600, 1420), (1700, 1420), (1700, 3000), (-600, 3000)), INK)
    rng = np.random.default_rng(2)
    for i in range(60):    # ferns / grass
        x = -500 + i * 40 + rng.uniform(-10, 10); h = rng.uniform(40, 120)
        fill(c, P((x - 8, 1424), (x + 8, 1424), (x + 3 + 12 * math.sin(t * 1.5 + i), 1424 - h)), INK)
def set_jungle_eyes(c, t, pairs, on_t=None, dt=0.18, rgb=(255, 190, 60)):
    for i, (x, y) in enumerate(pairs):
        if on_t is not None and t < on_t + i * dt: continue
        blink = 1.0 if (math.sin(t * 0.9 + i * 2.1) < 0.97) else 0.1
        glow(c, x - 18, y, 11, rgb, blink); glow(c, x + 18, y, 11, rgb, blink)

def set_well_mouth(c, t, W=1080, H=1920):
    """jungle floor: a round stone well mouth smothered in creepers"""
    set_jungle(c, t, W, H)
    fill(c, oval(560, 1440, 230, 54), col((14, 12, 22))); c.drawPath(oval(560, 1440, 230, 54), rim_paint(4, col((120, 140, 160), 160)))
    rng = np.random.default_rng(9)
    for i in range(34):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 1) ** 0.5
        x, y = 560 + 220 * r * math.cos(a), 1440 + 50 * r * math.sin(a)
        c.save(); c.translate(x, y); c.rotate(rng.uniform(0, 360)); fill(c, oval(0, 0, 22, 10), col((22, 60, 34))); c.restore()

def set_hall(c, t, W=1080, H=1920, lamps_off_t=None, n_lamps=100):
    """a dim hall of carved pillars and a hundred oil lamps (new set)"""
    gradient_rect(c, W, H, [(0, (40, 12, 22)), (0.5, (110, 44, 38)), (0.8, (190, 110, 60)), (1, (40, 18, 16))], y0=-300, y1=2300)
    disc(c, 540, 820, 170, (255, 210, 150), halo=2.4, a=0.55)
    for i in range(6):     # cusped arches
        x = -200 + i * 300
        arch = skia.Path(); arch.moveTo(x - 140, 1500); arch.lineTo(x - 140, 520)
        for k in range(5): arch.quadTo(x - 140 + k * 56 + 28, 420 - 30 * math.sin(k / 4 * math.pi), x - 140 + (k + 1) * 56, 520 - 70 * math.sin((k + 1) / 5 * math.pi))
        arch.lineTo(x + 140, 1500); arch.lineTo(x + 170, 1500); arch.lineTo(x + 170, -400); arch.lineTo(x - 170, -400); arch.lineTo(x - 170, 1500); arch.close()
        fill(c, arch, col((30, 10, 16)))
    fill(c, P((-600, 1460), (1700, 1460), (1700, 3000), (-600, 3000)), INK)
    rng = np.random.default_rng(4)
    for k in range(n_lamps):
        row = k // 25; i = k % 25
        x = -250 + i * 66 + (row % 2) * 33; y = 1330 + row * 34
        off_at = None if lamps_off_t is None else lamps_off_t + (k * 0.031) % 1.7
        if off_at is not None and t > off_at:
            a = max(0.0, 1 - (t - off_at) * 2.5)
            if a <= 0:
                sm = 1 - min(1, (t - off_at) / 2.0)
                c.drawLine(x, y - 10, x + 6 * math.sin(t * 2 + k), y - 40, skia.Paint(Color=col((200, 190, 180), 80 * sm), StrokeWidth=2, AntiAlias=True)); continue
        else: a = 1.0
        fl = 0.85 + 0.15 * math.sin(t * 9 + k)
        glow(c, x, y - 10, 9 * fl, AMBER, a); fill(c, P((x - 9, y), (x + 9, y), (x + 5, y + 7), (x - 5, y + 7)), INK)

def throne(c, rig, x, y):
    rig.add(c, P((x - 110, y), (x + 120, y), (x + 120, y + 24), (x - 110, y + 24)))
    rig.add(c, P((x - 110, y - 320), (x - 80, y - 360), (x - 60, y - 320), (x - 60, y), (x - 110, y)))
    rig.add(c, P((x - 100, y + 20), (x - 80, y + 20), (x - 80, y + 200), (x - 100, y + 200)))
    rig.add(c, P((x + 90, y + 20), (x + 110, y + 20), (x + 110, y + 200), (x + 90, y + 200)))
    rig.later(c, lambda cc: [dot(cc, x - 85, y - 330 + k * 60, 6, GOLD) for k in range(6)])

def set_moon_mouth(c, t, W=1080, H=1920):
    """looking straight up out of the well: a ring of stones round a giant moon"""
    gradient_rect(c, W, H, [(0, (16, 20, 54)), (0.5, (36, 40, 92)), (1, (16, 20, 54))], y0=-200, y1=2200)
    stars(c, W, H, t, n=70)
    disc(c, 540, 760, 330, (240, 238, 255), halo=2.2)
def well_ring(c, t, W=1080, H=1920):
    ring = skia.Path(); ring.addRect(skia.Rect(-800, -800, 1880, 2720)); ring.addCircle(540, 900, 560); ring.setFillType(skia.PathFillType.kEvenOdd)
    fill(c, ring, col((10, 16, 24)))
    for k in range(28):
        a = k / 28 * 2 * math.pi
        x, y = 540 + 600 * math.cos(a), 900 + 600 * math.sin(a)
        c.save(); c.translate(x, y); c.rotate(math.degrees(a) + 90); fill(c, _rr(skia.Rect(-54, -30, 54, 30), 12), col((26, 40, 54))); c.restore()

def set_wheel_sky(c, t, W=1080, H=1920):
    """half day, half night sky (new): warm gold on the left, deep indigo on the right"""
    gradient_rect(c, W, H, [(0, (255, 190, 110)), (0.48, (230, 120, 80)), (0.52, (40, 30, 90)), (1, (10, 10, 40))], x0=-1, y0=960, x1=1080, y1=960)
    stars(c, W, H, t, n=60, a=0.8)
def wheel(c, t, x, y, R=330, spin=0.0, spokes_on=6, marks_on=12, serpent=1.0, mice_run=0.0):
    c.save(); c.translate(x, y)
    glow(c, 0, 0, R * 0.9, GOLD, 0.25, core=False)
    c.save(); c.rotate(spin)
    half = skia.Path(); half.addArc(skia.Rect(-R, -R, R, R), -90, 180); half.close(); fill(c, half, col((240, 232, 210)))
    half2 = skia.Path(); half2.addArc(skia.Rect(-R, -R, R, R), 90, 180); half2.close(); fill(c, half2, col((16, 14, 26)))
    c.drawCircle(0, 0, R, rim_paint(16, col((200, 160, 80))))
    for k in range(min(spokes_on, 6)):
        a = math.radians(k * 60); c.drawLine(0, 0, R * math.cos(a), R * math.sin(a), skia.Paint(Color=col((200, 160, 80)), StrokeWidth=12, AntiAlias=True))
    for k in range(min(marks_on, 12)):
        a = math.radians(k * 30); dot(c, (R + 30) * math.cos(a), (R + 30) * math.sin(a), 10, WHITE)
    c.drawCircle(0, 0, 46, skia.Paint(Color=col((200, 160, 80)), AntiAlias=True))
    c.restore()
    drop(c, 0, 0, 1.6)
    if serpent > 0:
        s = skia.Path(); n = 90
        for k in range(n + 1):
            u = k / n * serpent; a = u * 2 * math.pi * 1.05 - 1.2; rr = R + 70 + 14 * math.sin(u * 30)
            q = (rr * math.cos(a), rr * math.sin(a)); s.moveTo(*q) if k == 0 else s.lineTo(*q)
        c.drawPath(_stroke_path(s, 34), rim_paint(6, col((120, 255, 150), 200))); fill(c, _stroke_path(s, 34), col((14, 40, 26)))
        a = serpent * 2 * math.pi * 1.05 - 1.2; hx, hy = (R + 70) * math.cos(a), (R + 70) * math.sin(a)
        glow(c, hx + 8, hy - 6, 10, GREEN); glow(c, hx - 8, hy - 6, 10, GREEN)
    if mice_run > 0:
        for k, white in ((0, True), (1, False)):
            a = t * 1.8 + k * math.pi; mx, my = (R + 26) * math.cos(a), (R + 26) * math.sin(a)
            c.save(); c.translate(mx, my); c.rotate(math.degrees(a) + 90); c.scale(0.55, 0.55)
            rg = Rig(); mouse(c, rg, t, white=white); rg.draw(c, rim=RIM if not white else skia.Color(90, 80, 100), ink=INK if not white else skia.Color(236, 232, 240)); c.restore()
    c.restore()

# ------------------------------------------------------------------ the film
def build(ep):
    tl = json.loads((ep / "timeline.json").read_text()); D = tl["duration"]
    Wd = {l["id"]: [w["start"] for w in l["words"]] for l in tl["lines"]}
    def at(line, word=0, lead=0.06): return max(0.0, Wd[line][word] - lead)
    S = []
    def shot(name, t0, draw, cam0, cam1, ease_k="inout"): S.append(dict(name=name, t0=t0, draw=draw, c0=cam0, c1=cam1, ek=ease_k))
    HANG = (540, 900)    # hip of the hanging man in the well set (he hangs head-down)
    def hanging_man(c, t, smile=0.0, drink=0.0, sway=1.0, jolt=0.0):
        rig = Rig(); c.save(); c.translate(*HANG); c.scale(1.3, 1.3)
        rot = 180 + 5 * sway * math.sin(t * 1.4) + jolt
        pose = dict(root=rot, hip_f=-8, kn_f=14, hip_b=10, kn_b=-6, sh_f=150 + 8 * math.sin(t * 1.4 + 0.5), el_f=10, sh_b=-152 + 6 * math.sin(t * 1.2), el_b=-12, neck=-12 - 10 * drink, smile=smile)
        human(c, rig, pose, "traveller", t); rig.draw(c); c.restore()
    def well_scene(c, t, dangers=True, comb=1.0, mice_on=True, cobra_rise=1.0, drops=True, smile=0.0, drink=0.0, jolt=0.0):
        set_well_inside(c, t)
        rig = Rig()
        branch(c, rig, -60, 140, 1140, 110, w=56, leaves=14, t=t)
        creeper(c, rig, 520, 150, 540, 495, t, sway=6, w=14)       # holds his feet (feet are ~at y 590 after flip)
        creeper(c, rig, 220, 130, 180, 700, t, sway=18, leaves=6); creeper(c, rig, 860, 120, 900, 820, t, sway=14, leaves=7)
        rig.draw(c)
        if mice_on:
            for x, white in ((430, True), (660, False)):
                rg = Rig(); c.save(); c.translate(x, 100); c.scale(-1 if white else 1, 1); c.scale(0.8, 0.8); mouse(c, rg, t, white=white)
                rg.draw(c, rim=RIM if not white else skia.Color(90, 80, 100), ink=INK if not white else skia.Color(236, 232, 240)); c.restore()
        honeycomb(c, t, 720, 150, 0.65, comb)
        hanging_man(c, t, smile=smile, drink=drink, jolt=jolt)
        if drops:
            for j in range(2):
                ph = (t / 1.3 + j * 0.5) % 1.0; q = ph ** 1.7
                drop(c, lerp(728, 464, q), lerp(290, 1300, q), 1.2, min(1, ph * 8) * (1 - max(0, ph - 0.92) * 12))
        if dangers:
            rig = Rig(); c.save(); c.translate(620, 1900); cobra(c, rig, t, rise=0.62 * cobra_rise); rig.draw(c, rim=col((150, 255, 170), 220)); c.restore()
        embers(c, 1080, 1920, t, n=14, rgb=GOLD)
    # ---- l01: hook
    shot("hang", 0, lambda c, t: well_scene(c, t), (540, 960, 1.0), (540, 900, 1.12))
    shot("snake", at("l01", 8), lambda c, t: well_scene(c, t), (600, 1560, 1.9), (600, 1540, 2.2))
    # ---- l02: honey into his mouth (close, he is head-down: face near y ~1200)
    shot("more honey", at("l02"), lambda c, t: well_scene(c, t, smile=0.8, drink=1.0), (500, 1200, 2.2), (490, 1210, 2.5))
    # ---- l03: Vidura and the grieving king, hall of lamps
    def hall(c, t, close=False, lamps_t=None):
        set_hall(c, t, lamps_off_t=lamps_t)
        rig = Rig(); throne(c, rig, 650, 1150)
        c.save(); c.translate(660, 1140)
        human(c, rig, dict(torso=4, neck=8 + 3 * math.sin(t), hip_f=-88, kn_f=90, hip_b=-84, kn_b=86, sh_f=-30, el_f=-60, sh_b=-10, el_b=-40, ft_f=0, eye=0.0), "king", t)
        c.restore()
        c.save(); c.translate(330, 1130)
        human(c, rig, dict(sh_f=-40 + 10 * math.sin(t * 1.7), el_f=-50, sh_b=8, el_b=-8, neck=4, hip_f=-4, hip_b=4, look=1), "vidura", t)
        c.restore(); rig.draw(c)
        tear = (t * 0.5) % 1.0; glow(c, 700, 1140 - 268 + tear * 90, 6, (200, 230, 255), 0.9)
        embers(c, 1080, 1920, t, n=12)
    shot("king", at("l03"), lambda c, t: hall(c, t), (560, 980, 1.0), (580, 960, 1.12))
    shot("hundred sons", at("l03", 8), lambda c, t: hall(c, t, lamps_t=at("l03", 8) + 0.2), (640, 1040, 1.7), (620, 1100, 1.4))
    # ---- l04: running from wild beasts
    def run_scene(c, t, x0, x1, t0, dur, eyes_t=None):
        set_jungle(c, t)
        set_jungle_eyes(c, t, [(120, 1180), (930, 1100), (300, 900), (800, 760), (60, 700), (1000, 1300)], on_t=eyes_t)
        u = ease((t - t0) / dur, "lin"); x = lerp(x0, x1, u); ph = t * 9
        rig = Rig(); c.save(); c.translate(x, 1424 - 318)
        human(c, rig, dict(torso=12, neck=-18, hip_f=-40 * math.sin(ph), kn_f=40 + 30 * math.sin(ph + 1), hip_b=40 * math.sin(ph), kn_b=40 + 30 * math.sin(ph + 4),
                          sh_f=50 * math.sin(ph + 3.1), el_f=-60, sh_b=-50 * math.sin(ph + 3.1), el_b=-60, look=-2), "traveller", t)
        c.restore(); rig.draw(c); embers(c, 1080, 1920, t, n=10, rgb=(200, 220, 255))
    t4 = at("l04"); t5 = at("l04", 5)
    shot("running", t4, lambda c, t: run_scene(c, t, 80, 1000, t4, at("l05") - t4, eyes_t=t4 + 0.2), (420, 1100, 1.25), (700, 1100, 1.25), "lin")
    shot("beasts", t5, lambda c, t: run_scene(c, t, 380, 760, t5, at("l05") - t5), (540, 900, 1.6), (560, 880, 1.85))
    # ---- l05: he falls into the hidden well
    tf = at("l05"); fall_at = at("l05", 4)
    def mouth_scene(c, t):
        set_well_mouth(c, t)
        rig = Rig(); u = ease((t - tf) / max(0.1, fall_at - tf), "lin"); x = lerp(150, 560, u)
        drop_y = 0 if t < fall_at else (t - fall_at) ** 2 * 1800
        c.save(); c.translate(x, 1424 - 318 + drop_y); ph = t * 9
        human(c, rig, dict(torso=10, hip_f=-40 * math.sin(ph), kn_f=50, hip_b=40 * math.sin(ph), kn_b=50, sh_f=40 * math.sin(ph) + (140 if t > fall_at else 0), el_f=-40, sh_b=-40 * math.sin(ph) + (150 if t > fall_at else 0), el_b=-40), "traveller", t)
        c.restore()
        c.save(); clip = skia.Path(); clip.addRect(skia.Rect(-800, -800, 1900, 1440)); clip.addRect(skia.Rect(-800, 1440, 330, 3000)); clip.addRect(skia.Rect(790, 1440, 1900, 3000))
        c.clipPath(clip, doAntiAlias=True); rig.draw(c); c.restore()
        fill(c, P((-800, 1470), (1900, 1470), (1900, 3000), (-800, 3000)), INK)
    shot("fell", tf, mouth_scene, (420, 1150, 1.3), (560, 1250, 1.45))
    def falling(c, t):
        set_well_inside(c, t)
        u = (t - at("l05", 5)); y = -300 + u * 1100
        rig = Rig(); c.save(); c.translate(540 + 30 * math.sin(u * 3), y); human(c, rig, dict(root=u * 260, sh_f=150, sh_b=-150, el_f=-40, el_b=40, hip_f=-30, hip_b=40, kn_f=60, kn_b=20), "traveller", t)
        c.restore(); rig.draw(c)
        for k in range(8): c.drawLine(540 - 200 + k * 55, y - 400 - k * 60, 540 - 200 + k * 55, y - 900 - k * 60, skia.Paint(Color=col((180, 220, 230), 50), StrokeWidth=3))
    shot("falling", at("l05", 5), falling, (540, 700, 1.0), (540, 1100, 1.15))
    # ---- l06: caught by the creepers, upside down (jolt)
    tc = at("l06")
    shot("caught", tc, lambda c, t: well_scene(c, t, jolt=25 * math.exp(-(t - tc) * 3) * math.cos((t - tc) * 14), cobra_rise=0.6, drops=False), (540, 760, 1.4), (540, 820, 1.6))
    # ---- l07: below, the snake (tilt down)
    t7 = at("l07")
    shot("below snake", t7, lambda c, t: well_scene(c, t, cobra_rise=lerp(0.6, 1.0, ease((t - t7) / 1.5))), (540, 1000, 1.25), (600, 1540, 1.7))
    # ---- l08: above, the six-faced elephant (looking up out of the well)
    t8 = at("l08"); t8f = at("l08", 3); t8l = at("l08", 6)
    def elephant_scene(c, t):
        set_moon_mouth(c, t)
        rig = Rig(); c.save(); c.translate(500, 1150); c.scale(0.72, 0.72)
        heads = 6 if t >= t8f else 1; legs = 12
        if t8f <= t < t8f + 0.9: heads = 1 + int((t - t8f) / 0.15)
        
        elephant(c, rig, t, min(6, heads), min(12, legs)); c.restore(); rig.draw(c)
        well_ring(c, t)
        rig = Rig(); branch(c, rig, -60, 520, 1140, 470, w=50, leaves=10, t=t); rig.draw(c)
    shot("elephant", t8, elephant_scene, (540, 1000, 1.0), (540, 900, 1.15))
    # ---- l09: the white and the black mouse chew the creeper
    def mice_scene(c, t):
        set_well_inside(c, t)
        rig = Rig(); branch(c, rig, -200, 900, 1300, 860, w=110, leaves=8, t=t)
        creeper(c, rig, 560, 880, 590, 1900, t, sway=4, w=26, leaves=5); rig.draw(c)
        for x, white, flip in ((380, True, 1), (760, False, -1)):
            rg = Rig(); c.save(); c.translate(x, 800); c.scale(flip * 1.6, 1.6); mouse(c, rg, t + (0.3 if white else 0), white=white, chew=1.0)
            rg.draw(c, rim=RIM if not white else skia.Color(90, 80, 100), ink=INK if not white else skia.Color(236, 232, 240)); c.restore()
        rng = np.random.default_rng(int(t * 10))
        for k in range(6):
            dot(c, 570 + rng.uniform(-40, 40), 900 + ((t * 300 + k * 60) % 400), 3, (200, 160, 110), 0.8)
    shot("mice", at("l09"), mice_scene, (560, 880, 1.15), (560, 900, 1.35))
    # ---- l10: honey drips into his mouth (the comb)
    def comb_scene(c, t):
        set_well_inside(c, t)
        rig = Rig(); branch(c, rig, -200, 560, 1300, 520, w=90, leaves=10, t=t); rig.draw(c)
        honeycomb(c, t, 560, 580, 2.0, 1.0)
        for k in range(5): bee(c, t, 560 + 260 * math.cos(t * 1.7 + k * 1.3), 760 + 160 * math.sin(t * 2.3 + k), k)
        for j in range(3):
            ph = (t / 1.1 + j * 0.33) % 1.0; drop(c, 520 + j * 40, 920 + ph ** 1.6 * 1100, 2.0, 1 - max(0, ph - 0.85) * 6)
    shot("drips", at("l10"), comb_scene, (560, 760, 1.0), (560, 900, 1.15))
    # ---- l11: he keeps drinking, wanting more; pull back to everything
    shot("drinking", at("l11"), lambda c, t: well_scene(c, t, smile=1.0, drink=1.0), (500, 1200, 2.5), (490, 1210, 2.8))
    shot("wanting more", at("l11", 3), lambda c, t: well_scene(c, t, smile=1.0), (540, 1000, 1.7), (540, 960, 1.0))
    # ---- l12: Vidura explains: the well is our body; the snake, time
    def vidura_close(c, t):
        hall(c, t)
    shot("vidura says", at("l12"), vidura_close, (380, 920, 1.9), (390, 930, 2.1))
    t12 = at("l12", 7)
    shot("snake time", t12, lambda c, t: (set_wheel_sky(c, t), wheel(c, t, 540, 960, spin=t * 4, serpent=min(1.0, (t - t12) / 1.2))), (540, 960, 1.25), (540, 960, 1.05))
    # ---- l13: the elephant is the year (6 seasons, 12 months); the mice, days and nights
    t13 = at("l13")
    shot("the year", t13, lambda c, t: (set_wheel_sky(c, t), wheel(c, t, 540, 960, spin=t * 4, spokes_on=int((t - t13) / 0.18), marks_on=int((t - t13) / 0.09))), (540, 960, 1.05), (540, 960, 1.2))
    shot("days nights", at("l13", 5), lambda c, t: (set_wheel_sky(c, t), wheel(c, t, 540, 960, spin=t * 25, mice_run=1.0)), (540, 960, 1.2), (540, 960, 1.35))
    # ---- l14: and the honey? every small pleasure we chase
    def macro_drop(c, t):
        set_well_inside(c, t); c.save(); c.translate(540, 900); c.scale(5, 5); drop(c, 0, 0, 1.0); c.restore()
        glow(c, 540, 900, 220, GOLD, 0.5, core=False)
    shot("the honey", at("l14"), macro_drop, (540, 900, 1.0), (540, 900, 1.2))
    t14 = at("l14", 3)
    def chase(c, t):
        set_jungle(c, t); u = (t - t14)
        lx, ly = 600 + u * 140, 900 - 40 * math.sin(u * 2)
        drop(c, lx, ly, 2.4); glow(c, lx, ly, 70, GOLD, 0.6, core=False)
        rig = Rig(); ph = t * 6; c.save(); c.translate(240 + u * 150, 1424 - 318)
        human(c, rig, dict(torso=6, hip_f=-25 * math.sin(ph), kn_f=30, hip_b=25 * math.sin(ph), kn_b=30, sh_f=-150, el_f=-10, sh_b=-20 * math.sin(ph), el_b=-30, neck=-14, smile=0.8), "traveller", t)
        c.restore(); rig.draw(c)
    shot("we chase", t14, chase, (420, 1100, 1.3), (620, 1080, 1.3), "lin")
    # ---- l15: source card (plain dark) + loop to frame 1
    def card(c, t):
        gradient_rect(c, 1080, 1920, [(0, (14, 14, 34)), (1, (4, 4, 12))]); stars(c, 1080, 1920, t, n=40, a=0.4)
        drop(c, 540, 1500, 1.4, 0.8)
    shot("card", at("l15", 0, 0.3), card, (540, 960, 1.0), (540, 960, 1.0))
    shot("loop", D - 1.4, lambda c, t: well_scene(c, t), (540, 900, 1.12), (540, 960, 1.0))
    return S, D

def render(ep, fps=30, scale=1.0, stills=None, out=None):
    S, D = build(ep)
    W, H = int(1080 * scale), int(1920 * scale)
    yy, xx = np.mgrid[0:H, 0:W]; vig = (1 - 0.5 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H / 2) / (H / 2)) ** 2 * 0.5)).clip(0.45, 1)[..., None].astype(np.float32)
    rng = np.random.default_rng(1); grain = [rng.integers(-5, 6, (H, W, 1), dtype=np.int16) for _ in range(4)]
    surf = skia.Surface(W, H)
    def frame(t, idx=0):
        k = max(i for i, s in enumerate(S) if s["t0"] <= t + 1e-6); s = S[k]; t1 = S[k + 1]["t0"] if k + 1 < len(S) else D
        u = ease((t - s["t0"]) / max(1e-3, t1 - s["t0"]), s["ek"])
        cx, cy, z = (lerp(s["c0"][i], s["c1"][i], u) for i in range(3))
        c = surf.getCanvas(); c.clear(skia.ColorBLACK); c.save()
        c.translate(W / 2, H / 2); c.scale(z * scale, z * scale); c.translate(-cx, -cy)
        s["draw"](c, t); c.restore()
        img = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        hi = cv2.GaussianBlur(np.clip(small.astype(np.int16) - 150, 0, 255).astype(np.uint8), (0, 0), 6)
        img = cv2.add(img, cv2.resize(hi, (W, H), interpolation=cv2.INTER_LINEAR))
        img = (img.astype(np.float32) * vig).astype(np.int16) + grain[idx % 4]
        return np.clip(img, 0, 255).astype(np.uint8)
    if stills:
        tiles = [frame(t) for t in stills]
        sm = [cv2.resize(x, (W // 4, H // 4)) for x in tiles]; cols = 8; rows = (len(sm) + cols - 1) // cols
        sheet = np.zeros((rows * (H // 4), cols * (W // 4), 3), np.uint8)
        for i, x in enumerate(sm): sheet[(i // cols) * (H // 4):(i // cols + 1) * (H // 4), (i % cols) * (W // 4):(i % cols + 1) * (W // 4)] = x
        cv2.imwrite(out, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR)); print("stills ->", out); return
    out = out or str(ep / "picture3.mp4"); N = int(round(D * fps))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f / fps, f).tobytes())
        if f % 300 == 0: print(f"frame {f}/{N}", flush=True)
    p.stdin.close(); p.wait(); print("picture ->", out, N, "frames")
    (ep / "shots_well25.json").write_text(json.dumps([{"name": s["name"], "t0": round(s["t0"], 3)} for s in S], indent=1))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--fps", type=int, default=30); ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--stills", default=""); ap.add_argument("--out", default="")
    a = ap.parse_args(); ep = Path(a.ep)
    if a.stills == "auto":
        S, D = build(ep); ts = []
        for i, s in enumerate(S):
            t1 = S[i + 1]["t0"] if i + 1 < len(S) else D; ts.append(lerp(s["t0"], t1, 0.55))
        render(ep, a.fps, a.scale, ts, a.out or "/tmp/well25_stills.jpg")
    elif a.stills: render(ep, a.fps, a.scale, [float(x) for x in a.stills.split(",")], a.out or "/tmp/well25_stills.jpg")
    else: render(ep, a.fps, a.scale, None, a.out or None)

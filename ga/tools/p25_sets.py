#!/usr/bin/env python3
"""p25_sets.py - sets, props and helpers for the s033 re-edit (and later Shorts) on the p25 kit (11 Dec 2026).
Sets draw through V(p) parallax layers. Palette: sandstone ivory, deep indigo, warm gold; the emerald-lime leaf green is the
idea-object's colour and is used for nothing else. Key light is warm gold from screen-right (the hall door).
  wedding_hall(c, t, V, ...)   interior (door right) or exterior facade (outside=True)
  gift(c, kind, x, y, s, t, ...)   'box' (huge gold box) or 'silver' (stack that fans up), with price tags that can drop
  leaf(c, x, y, s, t, ...)     the leaf of light: halo + vein + sparkle, always the hottest pixel
  grove(c, t, V, ...)          Krishna's grove at dusk (indigo foliage, gold fireflies)
  glow_void(c, t, V, ...)      the devotion space
  puppet(...), joint(...), walk(...), guest(...)   drawing and kinematics helpers"""
import math
import skia
from p25 import *
from p25 import _rr

FLOOR = 1500
IVORY = (236, 220, 190); SAND = (196, 168, 128); INDIGO = (26, 22, 66); DEEP = (12, 10, 34); GOLDW = (255, 196, 90)
LEAF = (150, 255, 80); LEAF2 = (40, 225, 120)                     # emerald-lime: the leaf only
SILVER = (210, 220, 236)

# ------------------------------------------------------------------ kinematics + puppets
def joint(pose, what="hand_f", along=14.0):
    """figure-space point of a joint for a p25 pose (same chain as p25.human / p25_cast): hand_f, hand_b, head, chest"""
    g = pose.get; m = skia.Matrix(); m.preRotate(g("root", 0.0)); m.preRotate(g("torso", 0.0))
    if what.startswith("hand"):
        sd = what[-1]; m.preTranslate(8 if sd == "f" else -6, -186); m.preRotate(g("sh_" + sd, 8.0)); m.preTranslate(0, 116)
        m.preRotate(g("el_" + sd, -12.0)); m.preTranslate(0, 108); m.preRotate(g("wr_" + sd, 0.0)); p = m.mapXY(0, along)
    elif what == "head": m.preTranslate(4, -204); m.preRotate(g("neck", 0.0)); p = m.mapXY(14, -62)
    else: p = m.mapXY(14, -140)
    return p.x(), p.y()
def at_world(x, y, s, flip, pt): return x + pt[0] * s * flip, y + pt[1] * s
def puppet(c, kind, pose, x, y, s=1.0, t=0.0, seed=3, flip=1.0, rim=(255, 214, 160), rw=4.4, light=(4, -3), ink=None, extra=None, sx=1.0):
    """draw a human at hip (x, y); flip -1 faces left; sx widens or narrows the build; extra(c, rig) adds parts in figure space"""
    rig = Rig(); c.save(); c.translate(x, y); c.scale(s * flip * sx, s); human(c, rig, pose, kind, t, seed)
    if extra: extra(c, rig)
    c.restore(); rig.draw(c, rim=col(rim), rw=rw, light=(light[0] * (1 if flip > 0 else 1), light[1]), ink=ink or INK)
def walk(ph, amp=1.0):
    """a walk cycle pose (phase in cycles)"""
    a = 2 * math.pi * ph; s = math.sin(a)
    return dict(hip_f=-24 * s * amp, hip_b=24 * s * amp, kn_f=10 + 26 * max(0, math.sin(a + 1.2)) * amp, kn_b=10 + 26 * max(0, math.sin(a + 1.2 + math.pi)) * amp,
                ft_f=-6, ft_b=-6, sh_f=16 * s * amp, sh_b=-16 * s * amp, el_f=-20, el_b=-20, root=-2, flutter=7)
def walk_bob(ph, amp=1.0): return -10 * abs(math.cos(2 * math.pi * ph)) * amp

def head_extra(pose, path_fn):
    """returns extra(c, rig) that adds a headgear path in the head's space"""
    def ex(c, rig):
        g = pose.get; c.save(); c.rotate(g("root", 0.0)); c.rotate(g("torso", 0.0)); c.translate(4, -204); c.rotate(g("neck", 0.0)); path_fn(c, rig); c.restore()
    return ex
def turban(c, rig):
    p = skia.Path(); p.moveTo(-58, -86); p.cubicTo(-70, -150, -10, -182, 30, -164); p.cubicTo(64, -150, 70, -110, 58, -88); p.close(); rig.add(c, p)
    rig.later(c, lambda cc: (dot(cc, 34, -132, 3.2, GOLDW), cc.drawLine(-50, -110, 52, -122, skia.Paint(Color=col(GOLDW, 120), StrokeWidth=3, AntiAlias=True))))
def veil(c, rig):
    p = skia.Path(); p.moveTo(-30, -126); p.cubicTo(10, -140, 40, -124, 46, -100); p.lineTo(-20, -96); p.cubicTo(-56, -60, -70, 40, -60, 120); p.lineTo(-84, 120); p.cubicTo(-96, 20, -76, -110, -30, -126); p.close(); rig.add(c, p)
def cap(c, rig):
    rig.add(c, P((-46, -104), (46, -104), (40, -138), (-40, -138)))
GUESTS = {   # distinct silhouettes: height, build, headgear
    "uncle": dict(s=1.22, sx=1.18, gear=turban, seed=21, pose=dict(beard=True, torso=-6, shawl=True)),
    "aunt": dict(s=1.02, sx=0.9, gear=veil, seed=22, pose=dict(beard=False, shawl=False)),
    "cousin": dict(s=0.92, sx=1.0, gear=cap, seed=23, pose=dict(beard=False, shawl=True)),
}
def guest(c, who, pose, x, y, t, flip=1.0, rim=(255, 214, 160), light=(4, -3), mul=1.0):
    G = GUESTS[who]; p = dict(G["pose"]); p.update(pose); s = G["s"] * mul
    puppet(c, "traveller", p, x, y - 312 * s if y > 0 else y, s, t, G["seed"], flip, rim, 4.0, light, extra=head_extra(p, G["gear"]), sx=G["sx"])

# ------------------------------------------------------------------ the idea-object
def leaf(c, x, y, s, t, glo=1.0, rot=-30.0, spark=0.0, a=1.0):
    """the leaf of light. glo scales the halo (it must stay the hottest pixel), spark 0..1 adds a star"""
    if a <= 0.01 or s <= 0.01: return
    halo(c, x, y, 120 * s * (0.6 + 0.4 * glo), LEAF, 0.85 * glo * a)
    c.save(); c.translate(x, y); c.rotate(rot + 4 * math.sin(t * 2.1)); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 34); p.cubicTo(-26, 10, -24, -24, 0, -44); p.cubicTo(24, -24, 26, 10, 0, 34); p.close()
    sh = skia.GradientShader.MakeRadial(skia.Point(0, -4), 44, [col((240, 255, 200), 255 * a), col(LEAF, 255 * a), col(LEAF2, 255 * a)], [0, 0.45, 1])
    c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True)); c.drawPath(p, rim_paint(2.2, col((230, 255, 190), 220 * a)))
    v = skia.Paint(Color=col((235, 255, 210), 200 * a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.8, StrokeCap=skia.Paint.kRound_Cap)
    c.drawLine(0, 40, 0, -36, v)
    for k in range(3): yy = 14 - k * 16; c.drawLine(0, yy, -12 + k * 2, yy - 12, v); c.drawLine(0, yy, 12 - k * 2, yy - 12, v)
    c.drawLine(0, 34, 2, 50, skia.Paint(Color=col(LEAF2, 255 * a), StrokeWidth=3.2, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
    glow(c, x, y, 14 * s, (230, 255, 200), 0.9 * a * glo)
    if spark > 0.02: sparkle(c, x + 6 * s, y - 20 * s, 70 * s * spark, (240, 255, 220), spark * a, t * 60)

def offering(c, k, x, y, s, t, a=1.0):
    """the four small lights of 9.26: 0 leaf (tiny copy), 1 flower, 2 fruit, 3 water drop with a ring. All dimmer than the leaf."""
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if k == 0: c.restore(); leaf(c, x, y, 0.45 * s, t, 0.35, 10, a=a); return
    halo(c, 0, 0, 60, GOLDW, 0.35 * a)
    if k == 1:
        for i in range(5):
            c.save(); c.rotate(i * 72 + 10 * math.sin(t)); c.drawOval(skia.Rect(-7, -26, 7, -4), skia.Paint(Color=col((255, 150, 70), 255 * a), AntiAlias=True)); c.restore()
        c.drawCircle(0, 0, 6, skia.Paint(Color=col((255, 230, 120), 255 * a), AntiAlias=True))
    elif k == 2:
        c.drawCircle(0, 4, 18, skia.Paint(Color=col((255, 120, 70), 255 * a), AntiAlias=True)); c.drawCircle(-6, -2, 5, skia.Paint(Color=col((255, 210, 170), 200 * a), AntiAlias=True))
        c.drawLine(0, -14, 4, -24, skia.Paint(Color=col((120, 70, 40), 255 * a), StrokeWidth=3, AntiAlias=True))
    else:
        d = skia.Path(); d.moveTo(0, -24); d.cubicTo(14, -4, 14, 14, 0, 14); d.cubicTo(-14, 14, -14, -4, 0, -24); d.close()
        c.drawPath(d, skia.Paint(Color=col((150, 210, 255), 255 * a), AntiAlias=True)); c.drawCircle(-4, 2, 3.5, skia.Paint(Color=col((240, 250, 255), 230 * a), AntiAlias=True))
        u = (t * 1.2) % 1.0; c.drawOval(skia.Rect(-20 - 30 * u, 22 - 4 * u, 20 + 30 * u, 30 + 4 * u), rim_paint(2.5, col((170, 220, 255), 200 * a * (1 - u))))
    c.restore()

# ------------------------------------------------------------------ gifts
def price_tag(c, x, y, t, drop=0.0, a=1.0, sd=1):
    """a paper tag on a string; drop 0..1 lets it fall away"""
    if a <= 0.01: return
    fy = 1100 * drop * drop; rot = 14 * math.sin(t * 2 + x) + 160 * drop * sd
    if drop < 0.02: c.drawLine(x, y - 40, x, y, skia.Paint(Color=col(IVORY, 200 * a), StrokeWidth=2, AntiAlias=True))
    c.save(); c.translate(x + 120 * drop * sd, y + fy); c.rotate(rot)
    tg = P((-22, 0), (22, 0), (22, 46), (0, 60), (-22, 46)); c.drawPath(tg, skia.Paint(Color=col((246, 232, 200), 255 * a), AntiAlias=True)); c.drawPath(tg, rim_paint(2, col((150, 110, 60), 255 * a)))
    c.drawCircle(0, 8, 4, skia.Paint(Color=col((120, 90, 50), 255 * a), AntiAlias=True))
    st = skia.Paint(Color=col((150, 40, 40), 255 * a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, StrokeCap=skia.Paint.kRound_Cap)
    for yy in (20, 27): c.drawLine(-11, yy, 11, yy, st)                     # the rupee sign, drawn
    r = skia.Path(); r.moveTo(-6, 20); r.cubicTo(8, 20, 8, 32, -6, 32); r.lineTo(9, 46); c.drawPath(r, st)
    c.restore()
def gift(c, kind, x, y, s, t, pop=1.0, dim=1.0, fan=None, tags=-1.0, tag_a=1.0):
    """kind 'box': huge gold box (pop 0..1 with back ease). kind 'silver': stack, fan = list of 0..1 per piece. y = bottom.
    tags: -1 no tags, else drop amount 0..1"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == "box":
        u = E(pop, "back"); sq = 1 + 0.18 * pulse(pop, 0.75, 0.1, 0.3); c.translate(0, -40 * (1 - min(1, pop * 1.4))); c.scale(u * sq, u / sq)
        if u > 0.02:
            halo(c, 0, -130, 330, GOLDW, 0.55 * dim)
            bx = skia.Rect(-150, -250, 150, 0); sh = skia.GradientShader.MakeLinear([skia.Point(-150, -250), skia.Point(150, 0)], [col((255, 226, 130)), col((214, 150, 40))], [0, 1])
            c.drawRect(bx, skia.Paint(Shader=sh, AntiAlias=True)); c.drawRect(bx, rim_paint(4, col((255, 240, 190))))
            c.drawRect(skia.Rect(-24, -250, 24, 0), skia.Paint(Color=col((190, 40, 60)), AntiAlias=True)); c.drawRect(skia.Rect(-150, -150, 150, -112), skia.Paint(Color=col((190, 40, 60)), AntiAlias=True))
            for sd in (-1, 1): c.drawOval(skia.Rect(-10 + sd * 40 - 40, -300, -10 + sd * 40 + 50, -246), skia.Paint(Color=col((210, 50, 70)), AntiAlias=True))
            for k in range(5): sparkle(c, -120 + k * 60, -230 + 40 * (k % 2), 16 + 10 * abs(math.sin(t * 3 + k)), (255, 240, 200), 0.6 * dim)
            if dim < 1: c.drawRect(skia.Rect(-152, -302, 152, 2), skia.Paint(Color=skia.Color(10, 8, 30, int(200 * (1 - dim)))))
            if tags >= 0: price_tag(c, 110, 6, t, tags, tag_a, 1)
    else:
        n = 6; fan = fan or [1.0] * n; halo(c, 0, -220, 300, SILVER, 0.4 * dim)
        for k in range(n):
            f = E(fan[k], "back")
            if f <= 0.01: continue
            yk = -(k * 62 + 20) * f; c.save(); c.translate((k % 2 * 2 - 1) * 10 * f, yk); c.rotate((k % 2 * 2 - 1) * 4 * f)
            sh = skia.GradientShader.MakeLinear([skia.Point(-100, -20), skia.Point(100, 20)], [col((245, 248, 255)), col((150, 160, 185))], [0, 1])
            if k == n - 1:                                   # a tall lota on top
                p = skia.Path(); p.moveTo(-26, -120); p.lineTo(26, -120); p.lineTo(18, -96); p.cubicTo(70, -70, 70, 10, 0, 14); p.cubicTo(-70, 10, -70, -70, -18, -96); p.close(); c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True))
            else:
                w = 120 - k * 10; c.drawOval(skia.Rect(-w, -18, w, 18), skia.Paint(Shader=sh, AntiAlias=True)); c.drawRect(skia.Rect(-w + 14, -2, w - 14, 30), skia.Paint(Shader=sh, AntiAlias=True))
            c.drawPath(oval(0, 0, 110 - k * 10, 18) if k < n - 1 else oval(0, -40, 50, 50), rim_paint(2.5, col((255, 255, 255), 160)))
            sparkle(c, 40 - k * 8, -6, 14 * f * abs(math.sin(t * 2.6 + k)), (240, 245, 255), 0.7 * dim); c.restore()
        if dim < 1: c.drawRect(skia.Rect(-140, -520, 140, 40), skia.Paint(Color=skia.Color(10, 8, 30, int(190 * (1 - dim)))))
        if tags >= 0: price_tag(c, -120, -60, t, tags, tag_a, -1)
    c.restore()

# ------------------------------------------------------------------ sets
def _arch(x0, x1, ytop, ybot):
    a = skia.Path(); xm = (x0 + x1) / 2; w = x1 - x0; a.moveTo(x0, ybot); a.lineTo(x0, ytop + w * 0.45)
    a.cubicTo(x0, ytop + w * 0.12, xm - w * 0.2, ytop + w * 0.05, xm, ytop); a.cubicTo(xm + w * 0.2, ytop + w * 0.05, x1, ytop + w * 0.12, x1, ytop + w * 0.45); a.lineTo(x1, ybot); a.close(); return a
def wedding_hall(c, t, V, door=1.0, dim=0.0, outside=False, crowd=1.0, rays=0.6):
    """interior: indigo vault, sandstone ivory columns, arched niches with lamps, marigold strings, the gold door far right.
    outside=True: the hall facade at night with the glowing door on the right."""
    if outside:
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (8, 8, 30)), (0.55, (30, 26, 80)), (1, (70, 46, 90))], y0=0, y1=1700)
        with V(0.2) as cc: stars(cc, W, H, t, n=60, a=0.8)
        with V(0.5) as cc:
            for i in range(-3, 10):
                x = i * 190; hgt = 260 + 140 * h01(i, 5); fill(cc, P((x - 90, 1500), (x - 90, 1400 - hgt), (x - 40, 1360 - hgt), (x + 40, 1360 - hgt), (x + 90, 1400 - hgt), (x + 90, 1500)), col((34, 26, 70)))
                for k in range(3): dot(cc, x - 40 + k * 40, 1420 - hgt * 0.5, 3, GOLDW, 0.4 + 0.3 * math.sin(t * 2 + i + k))
        with V(0.85) as cc:
            wall = skia.Path(); wall.addRect(skia.Rect(560, 380, 2600, FLOOR + 10)); arch = _arch(760, 1120, 640, FLOOR); wall.addPath(arch); wall.setFillType(skia.PathFillType.kEvenOdd)
            sh = skia.GradientShader.MakeLinear([skia.Point(560, 0), skia.Point(1500, 0)], [col((110, 92, 80)), col((170, 146, 112))], [0, 1])
            halo(cc, 940, 1100, 700, GOLDW, 0.5 * door)
            cc.drawPath(arch, skia.Paint(Color=col((255, 214, 130), 255 * (0.35 + 0.65 * door)), AntiAlias=True)); halo(cc, 940, 1150, 260, (255, 240, 190), 0.6 * door)
            cc.drawPath(wall, skia.Paint(Shader=sh, AntiAlias=True)); cc.drawPath(arch, rim_paint(10, col((255, 226, 150), 230)))
            fill(cc, P((540, 360), (2600, 360), (2600, 400), (540, 400)), col((90, 70, 70)))
            for k in range(26):
                u = k / 25; x = lerp(580, 1500, u); yy = 420 + 50 * math.sin(math.pi * ((x - 580) / 460 % 1)); dot(cc, x, yy, 4, (255, 160, 60) if k % 2 else GOLDW, 0.6 + 0.4 * math.sin(t * 3 + k))
            light_rays(cc, 940, 700, 300, 1100, (255, 214, 130), a=0.28 * door * rays, n=5, t=t, tilt=-0.5)
        with V(1.0) as cc:
            fill(cc, P((-3000, FLOOR), (4000, FLOOR), (4000, 3400), (-3000, 3400)), col((22, 18, 44)))
            sh = skia.GradientShader.MakeRadial(skia.Point(940, FLOOR + 60), 560, [col((255, 190, 100), 170 * door), col((255, 190, 100), 0)], [0, 1])
            cc.drawRect(skia.Rect(-3000, FLOOR, 4000, FLOOR + 600), skia.Paint(Shader=sh))
        return
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (14, 12, 40)), (0.45, (46, 34, 92)), (1, (90, 60, 80))], y0=0, y1=1700)
    with V(0.4) as cc:                                                       # far wall: niches with lamps, marigold strings
        fill(cc, P((-2000, 200), (3200, 200), (3200, FLOOR), (-2000, FLOOR)), col((70, 54, 96)))
        for i in range(-6, 14):
            x = i * 170; fill(cc, _arch(x - 50, x + 50, 640, 980), col((40, 28, 66))); glow(cc, x, 940, 7, GOLDW, 0.6 + 0.4 * math.sin(t * 3 + i * 1.7))
        for j in range(2):
            for k in range(60):
                x = -900 + k * 50; yy = 330 + j * 140 + 60 * math.sin(math.pi * ((x + 900) / 400 % 1)); dot(cc, x, yy, 4.2, (255, 150, 50) if (k + j) % 2 else (255, 200, 70), 0.75)
    with V(0.62) as cc:                                                      # the crowd: distinct small silhouettes with dim gold gifts
        if crowd > 0:
            for i in range(-4, 12):
                x = i * 120 + 40 * h01(i, 9); hh = 250 + 70 * h01(i, 4); gb = FLOOR - 40
                fill(cc, _rr(skia.Rect(x - 30, gb - hh, x + 30, gb), 26), col((30, 22, 56))); cc.drawCircle(x + 4, gb - hh - 24, 26, skia.Paint(Color=col((30, 22, 56)), AntiAlias=True))
                if i % 3 == 0: fill(cc, oval(x + 2, gb - hh - 44, 30, 18), col((30, 22, 56)))
                elif i % 3 == 1: fill(cc, P((x - 26, gb - hh - 30), (x + 30, gb - hh - 30), (x + 20, gb - hh - 70), (x - 18, gb - hh - 70)), col((30, 22, 56)))
                if h01(i, 2) > 0.45: halo(cc, x + 30, gb - hh * 0.5, 60, GOLDW, 0.32 * crowd); glow(cc, x + 30, gb - hh * 0.5, 9, GOLDW, 0.45 * crowd)
    with V(0.8) as cc:                                                       # sandstone columns and the gold door far right
        halo(cc, 1020, 1100, 760, GOLDW, 0.45 * door)
        arch = _arch(880, 1220, 560, FLOOR); cc.drawPath(arch, skia.Paint(Color=col((255, 214, 130), 255 * (0.35 + 0.65 * door)), AntiAlias=True))
        halo(cc, 1050, 1150, 300, (255, 245, 200), 0.55 * door); cc.drawPath(arch, rim_paint(12, col((255, 226, 150), 230)))
        for x in (-380, 120, 620, 1300, 1800):
            sh = skia.GradientShader.MakeLinear([skia.Point(x - 46, 0), skia.Point(x + 46, 0)], [col((120, 100, 96)), col(IVORY)], [0, 1])
            cc.drawRect(skia.Rect(x - 46, 260, x + 46, FLOOR), skia.Paint(Shader=sh)); fill(cc, P((x - 70, 260), (x + 70, 260), (x + 58, 300), (x - 58, 300)), col(SAND))
            fill(cc, P((x - 66, FLOOR - 40), (x + 66, FLOOR - 40), (x + 70, FLOOR), (x - 70, FLOOR)), col(SAND))
        light_rays(cc, 1040, 640, 320, 1300, (255, 214, 130), a=0.3 * door * rays, n=6, t=t, tilt=-0.55)
    with V(1.0) as cc:
        fill(cc, P((-3000, FLOOR), (4000, FLOOR), (4000, 3400), (-3000, 3400)), col((58, 44, 62)))
        for k in range(-20, 40): cc.drawLine(k * 120, FLOOR, k * 160 - 900, FLOOR + 700, skia.Paint(Color=col((120, 96, 100), 90), StrokeWidth=2, AntiAlias=True))
        sh = skia.GradientShader.MakeRadial(skia.Point(1000, FLOOR + 80), 700, [col((255, 200, 110), 150 * door), col((255, 200, 110), 0)], [0, 1])
        cc.drawRect(skia.Rect(-3000, FLOOR, 4000, FLOOR + 800), skia.Paint(Shader=sh))
    if dim > 0:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-4000, -4000, 5000, 6000), skia.Paint(Color=skia.Color(6, 4, 20, int(200 * dim))))
def hall_fg(c, t, V, a=1.0):
    """thin foreground: two marigold strands that sway (wipe the frame, never black it out)"""
    with V(1.35) as cc:
        for x0 in (-120, 1240):
            pts = chain(x0, -400, 0, 14, 110, 0, 1.5, t, 1.2, 0.3)
            for k, (x, y) in enumerate(pts): dot(cc, x, y, 9, (255, 150, 50) if k % 2 else (255, 200, 70), 0.85 * a)

def grove(c, t, V, dusk=1.0, fire=1.0):
    """Krishna's grove at dusk: rose-gold sky low right, indigo foliage (no green), thin trunks, gold fireflies"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (16, 14, 46)), (0.45, (70, 44, 110)), (0.7, (214, 120, 110)), (0.85, (255, 190, 120)), (1, (60, 30, 50))], y0=0, y1=1600)
    with V(0.2) as cc: stars(cc, W, 700, t, n=40, a=0.6); halo(cc, 1000, 1300, 700, (255, 180, 100), 0.4 * dusk)
    with V(0.5) as cc:                                                      # far trees: few, tapered, branching, close to the sky's value
        for i in range(-3, 8):
            x = i * 260 + 90 * h01(i, 3); hg = 760 + 260 * h01(i, 8); w = 10 + 14 * h01(i, 6); tc = col((70, 40, 96), 230)
            fill(cc, P((x - w, FLOOR), (x - w * 0.35, FLOOR - hg), (x + w * 0.35, FLOOR - hg), (x + w, FLOOR)), tc)
            for k in range(2):
                sd = 1 if (i + k) % 2 else -1; y0 = FLOOR - hg * (0.55 + 0.2 * k)
                cc.drawLine(x, y0, x + sd * 110, y0 - 120, skia.Paint(Color=tc, StrokeWidth=w * 0.5, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
                fill(cc, oval(x + sd * 120, y0 - 140, 90, 50), col((52, 32, 84)))
            for k in range(3): fill(cc, oval(x + 40 * math.sin(i + k), FLOOR - hg - 40 * k, 130 - 25 * k, 70), col((44, 28, 76)))
    with V(0.8) as cc:
        for x in (-60, 1150):
            fill(cc, P((x - 40, FLOOR + 10), (x - 30, 200), (x + 30, 200), (x + 40, FLOOR + 10)), col((30, 18, 48)))
            for k in range(5): fill(cc, oval(x + 60 * math.sin(k * 2.1), 220 - k * 70 + 20 * math.sin(t * 0.6 + k), 200, 90), col((34, 22, 62)))
        for k in range(18):                                                  # hanging blossoms (warm, not green)
            x = -200 + k * 90; dot(cc, x, 300 + 80 * h01(k, 5) + 10 * math.sin(t + k), 4, (255, 170, 150), 0.6)
    with V(1.0) as cc:
        fill(cc, P((-3000, FLOOR), (4000, FLOOR), (4000, 3400), (-3000, 3400)), col((26, 16, 40)))
        cc.drawLine(-3000, FLOOR, 4000, FLOOR, skia.Paint(Color=col((255, 190, 130), 100), StrokeWidth=3))
        for k in range(40):
            x = -600 + k * 60; hgt = 30 + 40 * h01(k, 6); fill(cc, P((x - 8, FLOOR + 4), (x + 4 * math.sin(t + k), FLOOR - hgt), (x + 8, FLOOR + 4)), col((30, 18, 46)))
        for i in range(16):
            x = 100 + h01(i, 31) * 900 + 40 * math.sin(t * 0.5 + i); y = 500 + h01(i, 47) * 900 + 30 * math.sin(t * 0.7 + i * 2)
            glow(cc, x, y, 4, GOLDW, fire * (0.3 + 0.5 * abs(math.sin(t * 1.4 + i))))
def grove_fg(c, t, V):
    with V(1.4) as cc:
        for x0 in (-60, 1180):
            pts = chain(x0, -300, 0, 10, 120, 0, 3, t, 1.0, 0.4); cc.drawPath(ribbon(pts, 10, 6), skia.Paint(Color=col((20, 12, 34)), AntiAlias=True))
            for k, (x, y) in enumerate(pts[2::2]): fill(cc, oval(x + 14, y, 16, 8), col((20, 12, 34)))

def glow_void(c, t, V, a=1.0, gold=1.0):
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 8, 34)), (0.5, (40, 30, 90)), (1, (14, 10, 36))], y0=0, y1=1920)
    with V(0.3) as cc:
        halo(cc, 540, 960, 760, (120, 90, 210), 0.35 * a); halo(cc, 540, 1000, 420, GOLDW, 0.32 * gold * a)
        for i in range(40):
            x = h01(i, 3) * 1400 - 160; y = (h01(i, 9) * 2200 - t * (20 + 30 * h01(i, 2))) % 2200 - 140
            dot(cc, x, y, 1.6 + 2 * h01(i, 4), GOLDW, 0.25 + 0.35 * abs(math.sin(t * 1.3 + i)))
    with V(0.7) as cc:
        for k in range(3):
            r = 300 + 160 * k + 30 * math.sin(t * 0.8 + k); cc.drawCircle(540, 980, r, rim_paint(2, col((200, 170, 255), 40 * a)))

#!/usr/bin/env python3
"""s903 - "Krishna Didn't Kill Ashwatthama. He Did Something Worse." on the p25 kit (spec docs/SPEC_s903.md, 12 Dec 2026).
First story-format Short: a character, a crime, a curse. Pattern: build_s902.py / build_s901_v4.py (sets, puppets, then build(ep)
with one block per script line; every cut and action comes from word lookups, so a new timeline.json re-times the film).
New here: the Ashwatthama puppet (warrior / wanderer / young) on the p25 skeleton, the jewel that becomes the wound, 13 sets,
six match cuts on a round glow (wound->moon, jewel->torch, lamp->dawn sun, blade->streak, streak->womb, palm jewel->wound).
Krishna is the approved old-look cast (p25_cast) and his mouth never opens (jaw is never set).
run:  .venv/bin/python tools/build_s903.py episodes/s903 [--fps 60] [--stills auto] [--check] [--strip t0,t1] [--contact]"""
import math, sys
from pathlib import Path
import numpy as np, skia, cv2
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
from p25 import _rr, _stroke_path
from p25_sets import puppet, joint, at_world, walk, walk_bob, head_extra, veil, turban, cap
FL = 1500
WARM = (255, 214, 160); COOL = (190, 214, 255); MOON = (205, 215, 255); EMBER = (255, 86, 46); JEWEL = (160, 210, 255)
GREY = (176, 186, 204); STORM = (170, 200, 255); RED = (255, 70, 50)
def stroke(rgb, a, w): return skia.Paint(Color=col(rgb, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap)
def mix(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))
def clamp(u, a=0.0, b=1.0): return max(a, min(b, u))
def camfor(ox, oy, sx, sy, z, p=1.0):
    """camera (x, y, z) that puts world point (ox, oy) of layer p at screen (sx, sy) with zoom z"""
    zz = z ** p; return (540 + (ox - 540 - (sx - 540) / zz) / p, 960 + (oy - 960 - (sy - 960) / zz) / p, z)
def scr(ox, oy, cam, p=1.0):
    x, y, z = cam[:3]; zz = z ** p; return (540 + zz * (ox - 540 - (x - 540) * p), 960 + zz * (oy - 960 - (y - 960) * p))

# ================================================================== the idea-object: jewel (before) and wound (after)
def jewel_fx(cc, x, y, r, t, a=1.0, spark=0.7, flare=0.0):
    if a <= 0.01: return
    halo(cc, x, y, r * (8 + 6 * flare), (140, 196, 255), (0.8 + 0.2 * flare) * a)
    d = P((x, y - r * 1.25), (x + r * 0.9, y), (x, y + r * 1.25), (x - r * 0.9, y))
    cc.drawPath(d, skia.Paint(Color=col((150, 210, 255), 255 * a), AntiAlias=True))
    cc.drawPath(P((x, y - r * 1.25), (x + r * 0.9, y), (x, y)), skia.Paint(Color=col((235, 248, 255), 255 * a), AntiAlias=True))
    glow(cc, x, y, r * 0.7, (240, 250, 255), a)
    sparkle(cc, x + r * 0.2, y - r * 0.3, r * (3.2 + 1.4 * math.sin(t * 3.1) + 5 * flare), (236, 246, 255), (spark + flare) * a, rot=t * 35)
def wound_fx(cc, x, y, r, t, a=1.0, hot=0.0):
    """the ember wound: dull red, pulses slowly (period about 2.9 s); hot adds a flare (winces)"""
    if a <= 0.01: return
    k = 0.7 + 0.3 * math.sin(t * 2.17) + 0.5 * hot
    halo(cc, x, y, r * 7.5 * (0.85 + 0.15 * k + 0.25 * hot), EMBER, 0.62 * a * min(1.0, k))
    cc.drawOval(skia.Rect(x - r * 1.2, y - r * 0.9, x + r * 1.2, y + r * 0.9), skia.Paint(Color=col((120, 26, 20), 255 * a), AntiAlias=True))
    cc.drawOval(skia.Rect(x - r * 0.75, y - r * 0.5, x + r * 0.75, y + r * 0.5), skia.Paint(Color=col((230, 70, 40), 255 * a * min(1.0, k)), AntiAlias=True))
    glow(cc, x, y, r * 0.42 * k, (255, 176, 110), a * min(1.0, k))

# ================================================================== Ashwatthama: the p25 traveller skeleton, his own look
def ash_human(c, rig, pose, t=0.0, seed=9, st="warrior"):
    """same joint chain as p25.human (so p25_sets.joint works). st: warrior (armour, long hair, jewel) | wanderer (hood, robe,
    staff, wound) | young (no beard, soft). Extra pose keys: prop ('sword' | 'staff' | None) prop_ang (world deg), staff_len,
    jewel (0..1 brightness), flare, wound (0..1), hot, teeth (0..1), catch (catch-light 0..1)"""
    g = pose.get; root = g("root", 0.0); tor = g("torso", 0.0); trail = g("trail", 0.0); fl = g("flutter", 5.0); down = -(root + tor) + trail
    wan = st == "wanderer"; young = st == "young"
    def hand(k):
        rig.add(c, oval(0, 12, 13, 18))
        if k == "fist": rig.add(c, oval(3, 22, 17, 15)); return
        spread = {"open": 15, "reach": 9, "pinch": 4}.get(k, 5); curl = {"relax": 10, "reach": -4, "pinch": 34}.get(k, 0)
        for i in range(4):
            c.save(); c.translate(-9 + i * 6, 24); c.rotate(-(i - 1.5) * spread + curl); rig.add(c, taper(30 if i in (1, 2) else 24, 7, 4.5)); c.restore()
        c.save(); c.translate(13, 10); c.rotate({"open": -58, "pinch": 8}.get(k, -32)); rig.add(c, taper(22, 8, 5.5)); c.restore()
    def arm(sd):
        c.save(); c.translate(8 if sd == "f" else -6, -186); a = g("sh_" + sd, 8.0); c.rotate(a)
        rig.add(c, taper(116, 38, 27))
        if st == "warrior" and sd == "f":
            rig.later(c, lambda cc: cc.drawArc(skia.Rect(-26, -14, 26, 40), 200, 140, False, stroke((214, 160, 96), 210, 3.2)))     # shoulder guard
        c.translate(0, 116); b = g("el_" + sd, -12.0); c.rotate(b); rig.add(c, taper(106, 27, 19))
        if st == "warrior": rig.later(c, lambda cc: [cc.drawLine(-12, y, 12, y + 2, stroke((214, 160, 96), 170, 2.4)) for y in (66, 78, 90)])  # bracer
        c.translate(0, 108); w = g("wr_" + sd, 0.0); c.rotate(w); hand(g("hand_" + sd, "relax"))
        pr = g("prop") if sd == "f" else None
        if pr:
            c.save(); c.rotate(-(root + tor + a + b + w)); c.rotate(g("prop_ang", 0.0))
            if pr == "sword":
                c.translate(4, 22); rig.add(c, P((-20, -4), (20, -4), (20, 6), (-20, 6))); rig.add(c, P((-6, -30), (6, -30), (6, 0), (-6, 0)))
                rig.add(c, P((-7, 6), (7, 6), (6, 236), (0, 262), (-6, 236)))
                rig.later(c, lambda cc: cc.drawLine(2, 14, 1, 244, stroke((220, 230, 255), 150 + 60 * g("glint", 0.0), 2.2)))
            elif pr == "staff":
                L = g("staff_len", 300.0); rig.add(c, P((-6, -150), (6, -150), (7, L), (-7, L))); rig.add(c, oval(0, -150, 11, 10))
            c.restore()
        c.restore()
    def leg(sd):
        c.save(); c.translate(10 if sd == "f" else -8, 6); c.rotate(g("hip_" + sd, 0.0))
        rig.add(c, taper(150, 54, 40)); c.translate(0, 150); c.rotate(g("kn_" + sd, 0.0)); rig.add(c, taper(150, 40, 26))
        c.translate(0, 152); c.rotate(g("ft_" + sd, 0.0)); rig.add(c, P((-15, -13), (10, -15), (50, 5), (54, 13), (46, 18), (-15, 18)))
        c.restore()
    hf, hb = math.radians(g("hip_f", 0.0)), math.radians(g("hip_b", 0.0))
    kfx, kfy = 10 - 140 * math.sin(hf), 6 + 140 * math.cos(hf); kbx, kby = -8 - 140 * math.sin(hb), 6 + 140 * math.cos(hb)
    c.save(); c.rotate(root)
    c.save(); c.rotate(tor); arm("b"); c.restore()
    leg("b")
    c.save(); c.translate(-34, -6); rig.add(c, ribbon(chain(0, 0, down, 6, 32 if not wan else 38, 0, fl, t, 5.0), 40, 12)); c.restore()   # sash tail / rag
    c.save(); c.rotate(tor)
    rig.add(c, P((-50, 12), (52, 12), (62, -110), (54, -198), (-44, -200), (-60, -110)))
    rig.add(c, oval(4, -190, 52, 27))
    if wan or g("shawl", False):                                                              # shawl hangs off the back shoulder
        c.save(); c.translate(-36, -194); rig.add(c, ribbon(chain(0, 0, down + 8, 8, 34, 0, fl * 1.3, t + 0.4, 3.6), 70, 22)); c.restore()
    if st == "warrior":
        def armour(cc):
            for k in range(4):
                q = skia.Path(); y = -170 + k * 26; q.moveTo(-30 + 3 * k, y); q.quadTo(14, y + 12, 54 - 2 * k, y - 4); cc.drawPath(q, stroke((214, 160, 96), 150 - 20 * k, 2.6))
            q = skia.Path(); q.moveTo(50, -186); q.cubicTo(60, -150, 60, -110, 50, -70); cc.drawPath(q, stroke((230, 180, 110), 190, 3.0))
            cc.drawCircle(28, -128, 7, stroke((230, 180, 110), 200, 2.6)); cc.drawLine(-52, -14, 58, -14, stroke((214, 160, 96), 200, 4))
        rig.later(c, armour)
    # ---- head
    c.save(); c.translate(4, -204); c.rotate(g("neck", 0.0))
    rig.add(c, P((-17, 8), (17, 8), (15, -26), (-15, -26)))
    hp = skia.Path(); hp.addCircle(0, -66, 55)
    hp.addPath(P((30, -112), (46, -96), (52, -80), (70, -62), (54, -55), (58, -47), (30, -43), (-6, -43), (0, -100))); rig.add(c, hp)
    c.save(); c.translate(-8, -42)
    rig.add(c, P((-6, -6), (38, -2), (63, 0), (60, 12), (50, 28), (22, 34), (-4, 22)))
    if g("beard", not young): rig.add(c, P((24, 22), (58, 14), (56, 40), (44, 54), (28, 50)))              # short beard
    c.restore()
    hd = -(root + tor + g("neck", 0.0)) + trail
    if st == "plain": rig.add(c, oval(-24, -112, 24, 20))
    elif not wan:
        rig.add(c, oval(-28, -116, 28, 24))                                                     # top-knot
        for k, (x0, w0, n) in enumerate(((-46, 24 if not young else 16, 9 if not young else 6), (-30, 20 if not young else 13, 8 if not young else 5))):   # long hair down the back
            rig.add(c, ribbon(chain(x0, -100 + 10 * k, hd + 4 + 3 * k, n, 30, 0, fl * 1.5, t + 0.25 * k, 4.6), w0, 7))
    else:
        hood = skia.Path(); hood.moveTo(50, -114); hood.cubicTo(36, -156, -44, -164, -70, -112); hood.cubicTo(-88, -74, -92, -10, -106, 60)
        hood.lineTo(-34, 60); hood.cubicTo(-26, 20, -20, -30, -16, -66); hood.cubicTo(-8, -100, 20, -120, 50, -114); hood.close(); rig.add(c, hood)
        c.save(); c.translate(-96, 40); rig.add(c, ribbon(chain(0, 0, hd + 6, 5, 34, 0, fl * 1.8, t + 0.1, 4.0), 56, 18)); c.restore()   # hood tail in the wind
        def hood_edge(cc):
            m = cc.getTotalMatrix(); kk = math.sqrt(abs(m.getScaleX() * m.getScaleY() - m.getSkewX() * m.getSkewY())) or 1.0; f = kk ** -0.6
            e = skia.Path(); e.moveTo(50, -114); e.cubicTo(20, -120, -8, -100, -16, -66); e.cubicTo(-20, -30, -26, 20, -34, 60); cc.drawPath(e, stroke(g("rimc", WARM), 150, 3.0 * f))
            q = skia.Path(); q.moveTo(30, -140); q.cubicTo(-10, -146, -52, -124, -66, -70); cc.drawPath(q, stroke(g("rimc", WARM), 55, 2.2 * f))
        rig.later(c, hood_edge)
        if g("strands", 0.0) > 0:
            for k, (sx_, sy_) in enumerate(((-84, -96), (-98, -40), (-62, -128))):
                c.save(); c.translate(sx_, sy_); rig.add(c, ribbon(chain(0, 0, hd + 30 + 10 * k, 5, 16, 6, fl * 2.4, t * 1.6 + k, 7.0), 7, 2)); c.restore()
    op = g("eye", 1.0) * (1 - blink(t, seed)); look = g("look", (0, 0)); br = g("brow", 0.0); sm = g("smile", 0.0); te = g("teeth", 0.0)
    def face(cc):
        m = cc.getTotalMatrix(); kk = math.sqrt(abs(m.getScaleX() * m.getScaleY() - m.getSkewX() * m.getSkewY())) or 1.0; f = kk ** -0.6
        fc = g("facec", (255, 226, 190))
        if op < 0.15:
            lid = skia.Path(); lid.moveTo(16, -72); lid.quadTo(31, -66 + 4 * (1 - op / 0.15) * g("squeeze", 0.0), 48, -72)
            cc.drawPath(lid, stroke(fc, 235, 3.5 * f))
        else:
            e = skia.Path(); e.moveTo(14, -72); e.quadTo(31, -72 - 15 * op, 50, -72); e.quadTo(31, -72 + 10 * op, 14, -72)
            cc.drawPath(e, skia.Paint(Color=skia.Color(250, 246, 236), AntiAlias=True))
            cc.save(); cc.clipPath(e, doAntiAlias=True); cc.drawCircle(34 + look[0], -72 + look[1], 6.4, skia.Paint(Color=INK, AntiAlias=True))
            if g("catch", 0.0) > 0: cc.drawCircle(36 + look[0], -75 + look[1], g("catch_r", 2.0), skia.Paint(Color=col(g("catchc", (255, 255, 255)), 255 * g("catch", 0.0)), AntiAlias=True))
            cc.restore()
        b = skia.Path(); b.moveTo(12, -90 - 5 * br); b.quadTo(28, -95 - 2 * br, 44, -91 + 5 * br); cc.drawPath(b, stroke(fc, 220, 4.4 * f))
        mo = skia.Path(); mo.moveTo(34, -45); mo.quadTo(46, -45 + 9 * sm, 58, -48 - 5 * sm); cc.drawPath(mo, stroke(fc, 170, 2.6 * f))
        if te > 0.05: cc.drawLine(40, -46, 56, -47, stroke((250, 246, 236), 255 * te, 3.4 * f))
        if g("tear", 0.0) > 0:
            ph = (t * 0.6) % 1.0; dot(cc, 36, -60 + 50 * ph, 3.2, (220, 240, 255), g("tear", 0.0) * (1 - ph))
        bt = g("beat", 0.0)
        if bt > 0.01: halo(cc, 36, -88, 60, EMBER, 0.45 * bt); halo(cc, 44, -58, 48, EMBER, 0.3 * bt)
        jw, wd = g("jewel", 0.0), g("wound", 0.0)
        if jw > 0.01: jewel_fx(cc, 32, -104, 8.5, t, jw, 0.7, g("flare", 0.0))
        if wd > 0.01: wound_fx(cc, 32, -104, 8.5, t, wd, g("hot", 0.0))
    rig.later(c, face)
    c.restore(); c.restore()                                                                    # head, torso
    if wan:                                                                                     # long ragged robe over the thighs
        sw = 10 * math.sin(t * 2.2) + trail * 0.4
        hem = [(kfx + 44, kfy + 60), ((kfx + kbx) / 2 + sw + 20, max(kfy, kby) + 88), ((kfx + kbx) / 2 + sw - 20, max(kfy, kby) + 70), (kbx - 44, kby + 64)]
        rig.add(c, P((-60, -40), (60, -40), *hem))
    else:
        sw = 8 * math.sin(t * 5)
        rig.add(c, P((-54, -18), (56, -18), (kfx * 0.86 + 36, kfy * 0.86), ((kfx + kbx) / 2 * 0.86 + sw, max(kfy, kby) * 0.86 + 34), (kbx * 0.86 - 34, kby * 0.86)))
    leg("f")
    c.save(); c.rotate(tor); arm("f"); c.restore()
    c.restore()

def A_joint(pose, what):
    """figure-space point on the Ashwatthama rig: 'jewel', 'eye', 'mouth' or anything p25_sets.joint knows"""
    if what not in ("jewel", "eye", "mouth"): return joint(pose, what)
    g = pose.get; m = skia.Matrix(); m.preRotate(g("root", 0.0)); m.preRotate(g("torso", 0.0)); m.preTranslate(4, -204); m.preRotate(g("neck", 0.0))
    p = m.mapXY(*{"jewel": (32, -104), "eye": (32, -72), "mouth": (46, -46)}[what]); return p.x(), p.y()
def ash(cc, pose, x, y, s, t, st="warrior", flip=1.0, rim=WARM, light=(4, -3), seed=9, ink=None, rw=4.4):
    rig = Rig(); pose = dict(pose); pose.setdefault("rimc", rim)
    cc.save(); cc.translate(x, y); cc.scale(s * flip, s); ash_human(cc, rig, pose, t, seed, st); cc.restore()
    rig.draw(cc, rim=col(rim), rw=rw, light=light, ink=ink or INK)
def ashw(pose, x, y, s, flip, what): return at_world(x, y, s, flip, A_joint(pose, what))
def ik(pose, sd, tx, ty, bend=1.0):
    """two-link arm solve in figure space: sets sh_/el_ so the wrist reaches (tx, ty); bend=+1 elbow down/back"""
    a0 = math.radians(pose.get("root", 0.0) + pose.get("torso", 0.0)); sx, sy = (8 if sd == "f" else -6), -186
    lx, ly = sx * math.cos(a0) - sy * math.sin(a0), sx * math.sin(a0) + sy * math.cos(a0)
    vx, vy = tx - lx, ty - ly; vx, vy = vx * math.cos(-a0) - vy * math.sin(-a0), vx * math.sin(-a0) + vy * math.cos(-a0)
    L1, L2 = 116.0, 108.0; d = min(max(math.hypot(vx, vy), 30.0), (L1 + L2) * 0.995)
    base = math.atan2(-vx, vy); al = math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1)); be = math.acos(clamp((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2), -1, 1))
    pose["sh_" + sd] = math.degrees(base + bend * al); pose["el_" + sd] = -bend * math.degrees(math.pi - be); return pose
def walk_ph(t, t0, rate): return (t - t0) * rate
def stride_speed(s, amp, rate): return 2 * rate * 600 * math.sin(math.radians(24 * amp)) * s

# ================================================================== props and small creatures
def flame(cc, x, y, s, t, a=1.0, seed=0, rgb=(255, 170, 70), halo_a=0.55):
    """torch / lamp flame: teardrop that licks, warm halo"""
    if a <= 0.01 or s <= 0.01: return
    fl = 1 + 0.12 * math.sin(t * 17 + seed * 3.1) + 0.08 * math.sin(t * 29 + seed); sw = 5 * math.sin(t * 9 + seed * 1.7)
    halo(cc, x, y - 18 * s, 110 * s * fl, rgb, halo_a * a)
    for k, (cl, w) in enumerate(((rgb, 1.0), ((255, 226, 150), 0.62), ((255, 250, 225), 0.3))):
        h = 62 * s * fl * w; ww = 20 * s * w
        p = skia.Path(); p.moveTo(x - ww, y); p.cubicTo(x - ww, y - h * 0.5, x + sw * s * 0.5, y - h * 0.8, x + sw * s, y - h); p.cubicTo(x + ww * 0.6, y - h * 0.6, x + ww, y - h * 0.3, x + ww, y)
        p.cubicTo(x + ww, y + ww * 0.7, x - ww, y + ww * 0.7, x - ww, y); cc.drawPath(p, skia.Paint(Color=col(cl, 255 * a), AntiAlias=True))
def smoke(cc, x, y, t, t0, a=1.0, h=360, w=10, seed=0):
    """a thin rising smoke thread that starts at t0 (grows, never pops)"""
    u = clamp((t - t0) / 1.2)
    if u <= 0 or a <= 0.01: return
    n = 9; pts = [(x + 26 * math.sin(t * 1.4 + k * 0.7 + seed) * k / n + 6 * k * math.sin(seed), y - h * u * k / n) for k in range(n + 1)]
    cc.drawPath(ribbon(pts, w * 0.5, w * 1.8), skia.Paint(Color=col((190, 196, 214), 110 * a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3)))
def diya(cc, x, y, s, t, lit=1.0, seed=0, t_out=None):
    """small clay oil lamp; lit 0..1 (flame shrinks out), smoke after t_out"""
    fill(cc, P((x - 46 * s, y - 20 * s), (x + 46 * s, y - 20 * s), (x + 30 * s, y + 8 * s), (x - 30 * s, y + 8 * s)), col((24, 16, 18)))
    cc.drawLine(x - 44 * s, y - 20 * s, x + 44 * s, y - 20 * s, stroke((255, 190, 120), 200 * (0.3 + 0.7 * lit), 3))
    fill(cc, P((x + 30 * s, y - 22 * s), (x + 58 * s, y - 30 * s), (x + 40 * s, y - 14 * s)), col((24, 16, 18)))
    flame(cc, x + 46 * s, y - 28 * s, 0.75 * s * (0.15 + 0.85 * lit), t, lit, seed)
    if t_out is not None:
        if lit < 1: e = (1 - lit) * (1 - clamp((t - t_out - 0.4) / 1.6)); glow(cc, x + 46 * s, y - 26 * s, 7 * s, (255, 110, 50), e); halo(cc, x + 46 * s, y - 26 * s, 40 * s, (255, 90, 40), 0.5 * e)
        smoke(cc, x + 46 * s, y - 34 * s, t, t_out, 0.9, 300 * s, 8 * s, seed)
def wheel(c, x, y, R, t, spin=0.0, broken=True, rim=WARM, light=(4, -3), ang=0.0, w=1.0):
    rig = Rig(); c.save(); c.translate(x, y); c.rotate(ang + spin)
    ring = skia.Path(); ring.addCircle(0, 0, R); rig.add(c, _stroke_path(ring, 34 * w)); rig.add(c, oval(0, 0, R * 0.16, R * 0.16))
    for k in range(10):
        if broken and k in (3, 7): continue
        c.save(); c.rotate(k * 36); rig.add(c, P((-9 * w, 0), (9 * w, 0), (6 * w, R), (-6 * w, R))); c.restore()
    if broken: c.save(); c.rotate(3 * 36); rig.add(c, P((-9, 0), (9, 0), (4, R * 0.45), (-14, R * 0.5))); c.restore()
    c.restore(); rig.draw(c, rim=col(rim), rw=4.0, light=light)
def crow(c, x, y, s, t, flap=0.0, flip=1.0, rim=WARM, perch=1.0):
    """root at the feet. flap 0 folded .. 1 full beat"""
    rig = Rig(); c.save(); c.translate(x, y); c.scale(s * flip, s)
    rig.add(c, oval(0, -42, 36, 20)); rig.add(c, oval(32, -62, 15, 14)); rig.add(c, P((44, -66), (70, -60), (44, -56)))
    rig.add(c, P((-28, -44), (-74, -30), (-70, -50)))
    for sd in (0, 1):
        c.save(); c.translate(0, -50); a = (-70 + 120 * (0.5 + 0.5 * math.sin(t * 22 + sd * 0.3))) * flap + (1 - flap) * 6; c.rotate(-a if sd else -a * 0.8)
        rig.add(c, P((-10, 0), (10, 0), (-40, -90 if flap > 0.05 else -10), (-70, -70 if flap > 0.05 else -6))); c.restore()
    if perch > 0.5: rig.add(c, P((-4, -24), (2, -24), (4, 0), (-2, 0)))
    rig.later(c, lambda cc: dot(cc, 34, -66, 2.4, (255, 200, 120)))
    c.restore(); rig.draw(c, rim=col(rim), rw=3.4, light=(3, -3))
def big_hand(c, x, y, s, ang, t, kind="open", rim=WARM, curl=0.0, light=(4, -3), ink=None, flip=1.0):
    """a large hand insert, wrist at (x, y), fingers toward +y rotated by ang (deg). kind open | pinch | cup | abhaya"""
    rig = Rig(); c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * flip, s)
    rig.add(c, P((-70, -560), (70, -560), (44, 0), (-44, 0)))                                  # tapered forearm (elbow off frame)
    rig.later(c, lambda cc: (cc.drawLine(-48, -26, 48, -26, stroke((40, 30, 30), 255, 16)), cc.drawLine(-48, -26, 48, -26, stroke((230, 180, 110), 220, 3)), cc.drawLine(-48, -40, 48, -40, stroke((230, 180, 110), 150, 2))))
    pal = skia.Path(); pal.addRRect(skia.RRect.MakeRectXY(skia.Rect(-58, -10, 58, 110), 40, 40)); rig.add(c, pal)
    spread = {"open": 9, "abhaya": 4, "cup": 3, "pinch": 3}[kind]
    for i in range(4):
        c.save(); c.translate(-40 + i * 27, 100); c.rotate(-(i - 1.5) * spread)
        L1 = (52, 62, 60, 46)[i]; cu = curl + {"cup": 30, "pinch": 50}.get(kind, 0)
        rig.add(c, taper(L1, 25, 21)); c.translate(0, L1); c.rotate(-cu); rig.add(c, taper(L1 * 0.8, 21, 15)); c.restore()
    c.save(); c.translate(52, 30); c.rotate({"open": -62, "abhaya": -30, "cup": -12, "pinch": 22}[kind] - curl * 0.4); rig.add(c, taper(56, 30, 22)); c.translate(0, 56); c.rotate(-20); rig.add(c, taper(40, 22, 15)); c.restore()
    rig.later(c, lambda cc: [cc.drawLine(-30 + 18 * k, 60, -20 + 18 * k, 92, stroke(rim, 50, 2)) for k in range(3)])
    c.restore(); rig.draw(c, rim=col(rim), rw=4.4, light=light, ink=ink or INK)
def top_dim(c, V, a):
    if a <= 0.01: return
    with V(0.0) as cc:
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 820)], [col((6, 4, 14), 225 * a), col((6, 4, 14), 0)], [0.45, 1]); cc.drawRect(skia.Rect(-200, -200, 1300, 820), skia.Paint(Shader=sh))
def ash_drift(cc, t, n=40, rgb=(200, 190, 200), wind=1.0, seed=3, a=1.0, y0=0, y1=1920, size=1.0):
    """blowing ash: deterministic per particle (no re-seeding per frame)"""
    for i in range(n):
        sp = (120 + 160 * h01(i, seed)) * wind; x = (h01(i, seed + 1) * 2000 + t * sp) % 2000 - 460
        y = y0 + h01(i, seed + 2) * (y1 - y0) + 40 * math.sin(t * (0.8 + h01(i, seed + 3)) + i) - 30 * ((t * 0.2 + h01(i, 5)) % 1)
        r = (1.6 + 3.2 * h01(i, seed + 4)) * size; cc.drawCircle(x, y, r, skia.Paint(Color=col(rgb, 255 * a * (0.35 + 0.5 * h01(i, seed + 6))), AntiAlias=True))
def grass_row(cc, x0, x1, y, t, hmin, hmax, rgb, step=26, wind=1.0, seed=1, w=7):
    p = skia.Path()
    for i in range(int((x1 - x0) / step)):
        x = x0 + i * step + 10 * h01(i, seed); hh = hmin + (hmax - hmin) * h01(i, seed + 1); bend = (14 + 10 * math.sin(t * 1.7 + i * 0.6)) * wind
        p.moveTo(x - w, y + 2); p.quadTo(x + bend * 0.3, y - hh * 0.6, x + bend, y - hh); p.quadTo(x + bend * 0.3 + 2, y - hh * 0.55, x + w, y + 2); p.close()
    cc.drawPath(p, skia.Paint(Color=col(rgb), AntiAlias=True))

# ================================================================== sets (every set in parallax layers: sky, far, subject, foreground)
def hills(cc, y, amp, seed, rgb, x0=-2500, x1=3600, step=120, edge=None, ea=90):
    p = skia.Path(); p.moveTo(x0, 4000); xs = range(int(x0), int(x1), step)
    for i, x in enumerate(xs): p.lineTo(x, y - amp * (0.5 * math.sin(x * 0.0021 + seed) + 0.3 * math.sin(x * 0.0057 + seed * 2) + 0.2 * h01(i, seed)))
    p.lineTo(x1, 4000); p.close(); fill(cc, p, col(rgb))
    if edge:
        q = skia.Path(); first = True
        for i, x in enumerate(xs):
            yy = y - amp * (0.5 * math.sin(x * 0.0021 + seed) + 0.3 * math.sin(x * 0.0057 + seed * 2) + 0.2 * h01(i, seed))
            (q.moveTo if first else q.lineTo)(x, yy); first = False
        cc.drawPath(q, stroke(edge, ea, 3))
def dead_tree(cc, x, y, s, t, wind=1.0, rgb=(16, 14, 34)):
    """a crooked dead tree: bent trunk, uneven forked branches, no symmetry"""
    tr = [(x, y), (x + 14 * s, y - 120 * s), (x - 10 * s, y - 230 * s), (x + 26 * s, y - 330 * s), (x + 8 * s, y - 420 * s)]
    fill(cc, ribbon(tr, 30 * s, 9 * s), col(rgb))
    def br(x0, y0, a, L, w, d):
        sw = 1.5 * math.sin(t * 1.1 + x0 * 0.01) * wind; a2 = math.radians(a + sw); x1, y1 = x0 + math.sin(a2) * L, y0 - math.cos(a2) * L
        mx, my = (x0 + x1) / 2 + 10 * s * math.cos(a2), (y0 + y1) / 2 + 6 * s
        fill(cc, ribbon([(x0, y0), (mx, my), (x1, y1)], w, w * 0.35), col(rgb))
        if d > 0: br(x1, y1, a - 28 - 9 * d, L * 0.6, w * 0.5, d - 1); br(x1, y1, a + 21 + 5 * d, L * 0.48, w * 0.45, d - 1 if d > 1 else 0) if d % 2 == 0 else None
    br(*tr[1], -62, 110 * s, 13 * s, 2); br(*tr[2], 48, 140 * s, 12 * s, 2); br(*tr[3], -30, 95 * s, 10 * s, 1); br(*tr[4], 18, 80 * s, 8 * s, 1); br(*tr[2], -88, 70 * s, 8 * s, 0)

def moor(c, t, V, moon=(560, 690, 330), wind=1.0, dark=0.0, moon_a=1.0, stars_a=1.0, ground=True, fg=True):
    """A: the moor at night, a huge rose-pale moon, blowing ash"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (6, 8, 24)), (0.45, (22, 24, 58)), (0.72, (52, 40, 74)), (1, (14, 12, 28))], y0=0, y1=1920)
    with V(0.1) as cc: stars(cc, W, H, t, n=70, a=0.7 * stars_a)
    with V(0.3) as cc:
        mx, my, mr = moon
        if moon_a > 0.01:
            halo(cc, mx, my, mr * 2.6, (220, 180, 200), 0.3 * moon_a)
            sh = skia.GradientShader.MakeRadial(skia.Point(mx - mr * 0.3, my - mr * 0.3), mr * 1.3, [col((240, 222, 214), 255 * moon_a), col((204, 166, 172), 255 * moon_a)], [0, 1])
            cc.drawCircle(mx, my, mr, skia.Paint(Shader=sh, AntiAlias=True))
            for k, (dx, dy, rr) in enumerate(((-0.3, -0.2, 0.18), (0.25, 0.1, 0.12), (0.05, 0.42, 0.1), (-0.4, 0.3, 0.07), (0.38, -0.35, 0.08))):
                cc.drawCircle(mx + dx * mr, my + dy * mr, rr * mr, skia.Paint(Color=col((206, 172, 178), 150 * moon_a), AntiAlias=True))
            for k in range(3):                                                       # thin clouds drifting across the face
                y = my - mr * 0.5 + k * mr * 0.45; x = mx - 900 + ((t * (18 + 8 * k) + k * 400) % 1800)
                cc.drawOval(skia.Rect(x - 380, y - 18, x + 380, y + 18), skia.Paint(Color=col((30, 28, 62), 150), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    with V(0.45) as cc: hills(cc, 1260, 120, 1.3, (26, 24, 52), edge=(170, 170, 230), ea=60)
    with V(0.7) as cc:
        hills(cc, 1400, 70, 4.1, (16, 14, 34), edge=(190, 190, 240), ea=70)
        for k, x in enumerate((-260, 140, 1280)):                                    # standing stones
            hh = 160 + 60 * k % 90; fill(cc, P((x - 40, 1440), (x - 30, 1440 - hh), (x + 6, 1440 - hh - 20), (x + 36, 1440 - hh + 10), (x + 44, 1440)), col((16, 14, 34)))
            cc.drawLine(x - 30, 1440 - hh, x + 6, 1440 - hh - 20, stroke(MOON, 90, 3))
        dead_tree(cc, 900, 1430, 1.0, t, wind)
    if ground:
        with V(1.0) as cc:
            fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((10, 9, 20))); cc.drawLine(-4000, FL, 9000, FL, stroke((150, 150, 210), 110, 3))
            grass_row(cc, -1500, 3600, FL + 2, t, 20, 70, (10, 9, 20), 34, wind, 2)
            ash_drift(cc, t, 26, (190, 180, 196), wind, 3, 0.7, 300, 1700)
    if fg:
        with V(1.4) as cc:
            ash_drift(cc, t, 14, (220, 200, 210), wind * 1.4, 9, 0.5, 0, 1920, 1.8)
            grass_row(cc, -1200, 2600, 2080, t, 120, 260, (5, 5, 12), 70, wind * 1.6, 5, 10)
    if dark > 0:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-4000, -4000, 6000, 6000), skia.Paint(Color=skia.Color(4, 4, 12, int(255 * dark))))

def battlefield(c, t, V, t_crow=None, sag=1.0, fg=True):
    """B: the battlefield at dusk: smoke columns, fallen banners, a broken chariot wheel, crows on poles"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (34, 20, 46)), (0.42, (120, 56, 60)), (0.66, (226, 120, 70)), (0.8, (250, 170, 100)), (1, (50, 24, 30))], y0=0, y1=1800)
    with V(0.12) as cc: halo(cc, 300, 1220, 520, (255, 150, 80), 0.5); disc(cc, 300, 1230, 110, (255, 196, 120), halo=2.4, a=0.85)
    with V(0.35) as cc:
        hills(cc, 1300, 90, 2.2, (70, 34, 44))
        for k, x in enumerate((-200, 380, 820, 1300)):
            pts = [(x + 60 * math.sin(t * 0.4 + j * 0.5 + k) * j / 10 + 22 * j, 1300 - j * 110) for j in range(11)]
            cc.drawPath(ribbon(pts, 40, 220), skia.Paint(Color=col((60, 34, 44), 120), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))
    with V(0.65) as cc:
        hills(cc, 1420, 40, 5.0, (40, 20, 30), edge=(255, 170, 110), ea=90)
        for k, (x, a) in enumerate(((-120, 14), (240, -8), (700, 22), (1180, -16))):        # fallen banners on leaning poles
            cc.save(); cc.translate(x, 1430); cc.rotate(a); fill(cc, P((-5, 0), (5, 0), (3, -560), (-3, -560)), col((40, 20, 30)))
            fl = 1 - 0.7 * sag; pts = chain(0, -550, 92, 6, 34, 9 + 6 * sag, 12 * fl, t, 2.2, 0.8)
            cc.drawPath(ribbon(pts, 60, 30, False), skia.Paint(Color=col((40, 20, 30)), AntiAlias=True)); cc.drawPath(ribbon(pts, 60, 30, False), stroke((255, 160, 100), 70, 2)); cc.restore()
        for k, x in enumerate((420, 980)):
            fill(cc, P((x - 4, 1430), (x + 4, 1430), (x + 3, 1020), (x - 3, 1020)), col((40, 20, 30))); crow(cc, x, 1020, 0.6, t + k, 0.0, -1 if k else 1, (255, 170, 110))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((22, 12, 18))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 170, 110), 120, 3))
        for k in range(12):
            x = -400 + k * 190 + 40 * h01(k, 3); cc.save(); cc.translate(x, FL + 6); cc.rotate(-30 + 60 * h01(k, 5)); fill(cc, P((-3, 0), (3, 0), (2, -150 - 80 * h01(k, 9)), (-2, -150 - 80 * h01(k, 9))), col((22, 12, 18))); cc.restore()
        ash_drift(cc, t, 20, (255, 170, 120), 0.5, 13, 0.55, 500, 1600)
    if fg:
        with V(1.45) as cc:
            for k, x in enumerate((-180, 1260)):
                cc.save(); cc.translate(x, 2200); cc.rotate(18 if k else -22); fill(cc, P((-8, 0), (8, 0), (5, -1500), (-5, -1500)), col((8, 4, 8))); fill(cc, P((-14, -1500), (14, -1500), (0, -1580)), col((8, 4, 8))); cc.restore()

def camp(c, t, V, lamps=(1, 1, 1, 1, 1), red=0.0, torch_a=1.0, fg=True, track_tents=True):
    """C: the Pandava camp at night: rows of tents, torches on poles, five oil lamps before one tent (world x 1500..1900)"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, mix((20, 18, 50), (40, 6, 10), red)), (0.5, mix((40, 34, 80), (90, 20, 20), red)), (0.8, mix((60, 34, 46), (140, 40, 20), red)), (1, (16, 10, 18))], y0=0, y1=1800)
    with V(0.12) as cc: stars(cc, W, H, t, n=60, a=0.7 * (1 - red))
    with V(0.4) as cc:
        for i in range(-6, 14):
            x = i * 170 + 40 * h01(i, 4); hh = 130 + 40 * h01(i, 6); fill(cc, P((x - 90, 1330), (x, 1330 - hh), (x + 90, 1330)), col((30, 22, 46)))
            dot(cc, x, 1318, 3, (255, 170, 80), 0.5 + 0.3 * math.sin(t * 3 + i))
        fill(cc, P((-3000, 1330), (5000, 1330), (5000, 3000), (-3000, 3000)), col((24, 16, 34)))
    with V(0.7) as cc:
        for i in range(-4, 10):
            x = i * 330 + 60 * h01(i, 7); hh = 300 + 60 * h01(i, 8)
            fill(cc, P((x - 170, 1440), (x - 20, 1440 - hh), (x + 20, 1440 - hh), (x + 170, 1440)), col((22, 16, 34))); cc.drawLine(x - 170, 1440, x - 20, 1440 - hh, stroke((255, 170, 90), 70, 3))
            if i % 2 == 0:
                px = x + 210; fill(cc, P((px - 5, 1440), (px + 5, 1440), (px + 3, 1130), (px - 3, 1130)), col((22, 16, 34))); flame(cc, px, 1130, 0.7, t, torch_a, i, (255, 150, 60) if red < 0.5 else (255, 80, 40))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((40, 26, 34))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 170, 90), 110, 3))
        for k, x in enumerate((-500, 700, 1700, 2900, 4100)):                            # near tents (one per 1200 px of walk)
            tent = P((x - 420, FL), (x - 60, FL - 760), (x + 60, FL - 760), (x + 420, FL))
            sh = skia.GradientShader.MakeLinear([skia.Point(x - 400, 0), skia.Point(x + 400, 0)], [col((60, 36, 40)), col((110, 64, 50)), col((48, 30, 38))], [0, 0.5, 1])
            cc.drawPath(tent, skia.Paint(Shader=sh, AntiAlias=True)); cc.drawPath(tent, stroke((255, 180, 110), 130, 3))
            if k != 2: fill(cc, P((x - 70, FL), (x, FL - 330), (x + 70, FL)), col((14, 8, 14)))
            for sd in (-1, 1): cc.drawLine(x + sd * 60, FL - 760, x + sd * 640, FL + 8, stroke((14, 8, 14), 255, 3))
            px = x + 520; fill(cc, P((px - 7, FL), (px + 7, FL), (px + 5, FL - 620), (px - 5, FL - 620)), col((14, 8, 14))); flame(cc, px, FL - 620, 1.0, t, torch_a, k + 20, (255, 150, 60) if red < 0.5 else (255, 80, 40))
        if lamps: [diya(cc, 1500 + k * 100, FL + 30, 0.9, t, lamps[k], k) for k in range(5)]
    if fg:
        with V(1.45) as cc:
            for x in (-260, 1400): cc.drawLine(x, -400, x + 140, 2400, stroke((6, 4, 8), 255, 9))
    if red > 0:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-4000, -4000, 6000, 6000), skia.Paint(Color=col((120, 10, 0), 60 * red), BlendMode=skia.BlendMode.kPlus))

def tent_inside(c, t, V, glow_a=1.0, breathe=1.0, out=0.0):
    """C, close: the glowing cloth of one tent from outside; sleeping forms under cloth show as soft shadows"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (8, 6, 20)), (1, (22, 12, 20))], y0=0, y1=1920)
    with V(0.6) as cc:
        for k in range(3): flame(cc, -120 + k * 700, 640, 0.8, t, 0.6, k)
    with V(1.0) as cc:
        cloth = P((-700, 1760), (380, 140), (700, 140), (1780, 1760))
        a = glow_a * (1 - out)
        sh = skia.GradientShader.MakeRadial(skia.Point(560, 1150), 900, [col((255, 176, 96), 255 * a), col((190, 96, 50), 255 * (0.25 + 0.75 * a)), col((50, 24, 26))], [0, 0.55, 1])
        cc.drawPath(cloth, skia.Paint(Shader=sh, AntiAlias=True))
        for k in range(1, 8): cc.drawLine(380 + k * 40, 140, -700 + k * 310, 1760, stroke((120, 60, 40), 90, 4))   # seams
        cc.drawPath(cloth, stroke((255, 190, 120), 150, 4)); cc.drawLine(300, 140, 780, 140, stroke((20, 10, 14), 255, 18))
        for k, (x, y, s) in enumerate(((300, 1290, 1.0), (640, 1330, 0.92), (930, 1300, 1.04))):
            b = 1 + 0.045 * breathe * math.sin(t * 1.3 + k * 2.1)
            cc.save(); cc.translate(x, y); cc.scale(1, b)
            p = skia.Path(); p.moveTo(-250 * s, 60); p.cubicTo(-240 * s, -60, -120 * s, -70, -40 * s, -54); p.cubicTo(40 * s, -110, 160 * s, -90, 200 * s, -40)
            p.cubicTo(240 * s, -10, 250 * s, 40, 250 * s, 60); p.close()
            cc.drawPath(p, skia.Paint(Color=col((60, 24, 20), 225 * (0.4 + 0.6 * a)), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
            cc.drawCircle(-200 * s, -40, 46 * s, skia.Paint(Color=col((60, 24, 20), 225 * (0.4 + 0.6 * a)), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5)))
            cc.restore()
        fill(cc, P((-400, 1720), (1500, 1720), (1500, 3000), (-400, 3000)), col((16, 10, 18)))

def dawn_camp(c, t, V, sun=(560, 1080, 120)):
    """D: grey dawn in the camp: cold sky, a pale sun in the mist, the five lamps now smoke threads"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (40, 46, 66)), (0.45, (110, 116, 136)), (0.7, (150, 150, 160)), (1, (50, 52, 64))], y0=0, y1=1800)
    with V(0.2) as cc:
        sx, sy, sr = sun; halo(cc, sx, sy, sr * 3.2, (220, 220, 236), 0.4); cc.drawCircle(sx, sy, sr, skia.Paint(Color=col((232, 232, 240), 235), AntiAlias=True))
        for k in range(4):
            y = 980 + k * 90; x = -400 + ((t * 14 + k * 300) % 1600)
            cc.drawOval(skia.Rect(x - 700, y - 30, x + 700, y + 30), skia.Paint(Color=col((150, 154, 170), 120), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
    with V(0.5) as cc:
        for i in range(-5, 10):
            x = i * 260 + 30 * h01(i, 4); hh = 220 + 60 * h01(i, 6); fill(cc, P((x - 130, 1400), (x, 1400 - hh), (x + 130, 1400)), col((84, 88, 104)))
        fill(cc, P((-3000, 1400), (5000, 1400), (5000, 3000), (-3000, 3000)), col((70, 74, 90)))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((40, 42, 54))); cc.drawLine(-4000, FL, 9000, FL, stroke((210, 214, 230), 110, 3))
        tent = P((-200, FL), (150, FL - 820), (260, FL - 820), (620, FL)); fill(cc, tent, col((60, 62, 78))); cc.drawPath(tent, stroke((200, 206, 226), 90, 3))
    with V(1.4) as cc:
        for k in range(6):
            y = 1500 + k * 120; x = -600 + ((t * (40 + 10 * k) + k * 500) % 2200)
            cc.drawOval(skia.Rect(x - 600, y - 50, x + 600, y + 50), skia.Paint(Color=col((170, 174, 190), 60), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30)))

def riverbank(c, t, V, wind=1.0, dust=0.0, low=False, storm=0.0, fg=True):
    """E: riverbank by a sage's hut: hazy morning, reeds and tall grass, water glints, chariot dust behind.
    storm > 0 turns it into H: the curse ground (storm light, the same bank seen low)"""
    sky = [(0, mix((70, 60, 96), (12, 18, 40), storm)), (0.4, mix((190, 130, 100), (40, 60, 100), storm)), (0.62, mix((240, 186, 120), (90, 120, 160), storm)), (1, mix((80, 60, 60), (14, 18, 34), storm))]
    with V(0.0) as cc: gradient_rect(cc, W, H, sky, y0=0, y1=1800)
    with V(0.1) as cc:
        if storm > 0:
            for k in range(5):
                x = -300 + k * 380 + 40 * math.sin(t * 0.3 + k); y = 300 + 160 * h01(k, 3)
                fl = 0.45 + 0.55 * max(0.0, math.sin(t * 0.9 + k * 1.7)) ** 8
                cc.drawOval(skia.Rect(x - 420, y - 160, x + 420, y + 160), skia.Paint(Color=col(mix((30, 40, 70), (130, 160, 220), fl * 0.5), 230 * storm), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
            halo(cc, 760, 420, 700, STORM, 0.3 * storm * (0.6 + 0.4 * max(0.0, math.sin(t * 0.9 + 1.7)) ** 8))
        else: halo(cc, 780, 1100, 500, (255, 210, 140), 0.5); disc(cc, 780, 1100, 90, (255, 236, 190), halo=2.0, a=0.7)
    with V(0.35) as cc:
        hills(cc, 1240, 60, 3.3, mix((120, 80, 80), (24, 30, 50), storm))
        for i in range(-4, 12):
            x = i * 150 + 50 * h01(i, 2); fill(cc, oval(x, 1200 - 60 * h01(i, 3), 90, 60 + 30 * h01(i, 4)), col(mix((110, 74, 76), (20, 26, 46), storm)))
        hx = 1080; fill(cc, P((hx - 120, 1250), (hx - 120, 1150), (hx + 120, 1150), (hx + 120, 1250)), col(mix((80, 50, 56), (16, 20, 36), storm)))   # the sage's hut
        fill(cc, P((hx - 160, 1160), (hx, 1040), (hx + 160, 1160)), col(mix((80, 50, 56), (16, 20, 36), storm))); dot(cc, hx - 40, 1210, 5, (255, 200, 120), 0.7)
        if dust > 0:
            for k in range(6):
                x = -200 + k * 300 + 200 * math.sin(t * 0.5 + k); cc.drawOval(skia.Rect(x - 300, 1080, x + 300, 1260), skia.Paint(Color=col((230, 190, 140), 120 * dust), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
    with V(0.6) as cc:
        wc = mix((150, 130, 140), (40, 56, 90), storm); fill(cc, P((-3000, 1290), (5000, 1290), (5000, 3000), (-3000, 3000)), col(mix((90, 80, 100), (16, 22, 40), storm)))
        for k in range(26):
            x = -400 + (k * 97 + t * 30 * (1 + k % 3)) % 2000; y = 1300 + (k % 5) * 26
            cc.drawLine(x, y, x + 40 + 30 * (k % 3), y, stroke(wc, 160 + 60 * math.sin(t * 3 + k), 3))
            if k % 4 == 0: sparkle(cc, x + 20, y, 10 + 6 * math.sin(t * 4 + k), (255, 240, 210), 0.5)
    with V(1.0) as cc:
        gnd = mix((40, 30, 32), (10, 12, 22), storm)
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col(gnd)); cc.drawLine(-4000, FL, 9000, FL, stroke(mix((255, 210, 150), STORM, storm), 120, 3))
        grass_row(cc, -2000, 4600, FL + 4, t, 40, 150, gnd, 30, wind, 7, 8)
    if fg:
        with V(1.4) as cc:
            gnd2 = mix((14, 10, 12), (4, 6, 12), storm)
            for i in range(-12, 30):
                x = i * 80 + 30 * h01(i, 4); hh = 300 + 300 * h01(i, 6); bend = (30 + 20 * math.sin(t * 1.4 + i * 0.5)) * wind
                p = skia.Path(); p.moveTo(x - 7, 2300); p.quadTo(x + bend * 0.2, 2300 - hh * 0.6, x + bend, 2300 - hh); p.quadTo(x + bend * 0.2 + 2, 2300 - hh * 0.55, x + 7, 2300); p.close(); fill(cc, p, col(gnd2))
                if i % 3 == 0: fill(cc, oval(x + bend, 2300 - hh - 20, 8, 30), col(gnd2))

def streak(cc, t, x, y, ang, L, a=1.0):
    """the weapon in flight: white-gold head, long tapering tail along -ang"""
    if a <= 0.01: return
    r = math.radians(ang); pts = [(x - math.cos(r) * L * k / 10 + 10 * math.sin(t * 30 + k) * k / 10, y - math.sin(r) * L * k / 10) for k in range(11)]
    cc.drawPath(ribbon(pts, 34, 2), skia.Paint(Color=col((255, 220, 140), 160 * a), AntiAlias=True, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
    cc.drawPath(ribbon(pts, 12, 1), skia.Paint(Color=col((255, 250, 230), 255 * a), AntiAlias=True))
    halo(cc, x, y, 220, (255, 220, 150), 0.9 * a); glow(cc, x, y, 16, (255, 255, 240), a); sparkle(cc, x, y, 90, (255, 250, 230), a, rot=t * 90)
def sky_set(c, t, V, glow_xy=None):
    """F: storm sky the weapon crosses; clouds in three depths with lit edges"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 10, 30)), (0.5, (34, 30, 70)), (1, (70, 46, 70))], y0=0, y1=1920)
    with V(0.12) as cc: stars(cc, W, H, t, n=50, a=0.6)
    for p, n, yb, rgb, ea in ((0.35, 7, 700, (36, 32, 70), 80), (0.65, 6, 1150, (26, 22, 52), 110), (1.0, 5, 1600, (16, 14, 36), 140)):
        with V(p) as cc:
            for k in range(n):
                x = -800 + k * 620 * (1.3 - p * 0.3) + 120 * h01(k, int(p * 10)); y = yb + 200 * h01(k, 3 + int(p * 10))
                cl = skia.Path(); cl.addOval(skia.Rect(x - 260, y - 90, x + 20, y + 80))
                for j in range(1, 4): o = skia.Path(); o.addOval(skia.Rect(x - 260 + j * 150, y - 90 - 60 * (j % 2), x + 20 + j * 150, y + 80)); cl = skia.Op(cl, o, skia.kUnion_PathOp)
                fill(cc, cl, col(rgb)); cc.drawPath(cl, stroke((255, 220, 160) if glow_xy else (170, 170, 230), ea, 3))
    if glow_xy:
        with V(1.0) as cc: halo(cc, glow_xy[0], glow_xy[1], 600, (255, 210, 140), 0.25)

def room(c, t, V, flash=0.0, gold=0.0, fg=True):
    """G: the inner room: lamp niche, curtain, a window on the right where the weapon's light comes from"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (30, 16, 24)), (0.5, (70, 36, 36)), (1, (24, 12, 18))], y0=0, y1=1920)
    with V(0.55) as cc:
        fill(cc, P((-3000, 200), (5000, 200), (5000, FL), (-3000, FL)), col(mix((86, 46, 40), (200, 190, 210), flash * 0.5)))
        for k in range(-3, 8): cc.drawLine(k * 260, 200, k * 260, FL, stroke((50, 24, 24), 140, 6))
        nx = 160; niche = skia.Path(); niche.addRRect(skia.RRect.MakeRectXY(skia.Rect(nx - 90, 760, nx + 90, 1020), 90, 90)); fill(cc, niche, col((30, 14, 18)))
        diya(cc, nx - 20, 1000, 0.8, t, 1.0, 4); cc.drawPath(niche, stroke((255, 190, 120), 120, 4))
        wx = 940; win = skia.Path(); win.addRRect(skia.RRect.MakeRectXY(skia.Rect(wx - 150, 500, wx + 150, 1080), 150, 150))
        fill(cc, win, col(mix((20, 26, 60), (240, 244, 255), flash)))
        for x in (wx - 50, wx + 50): cc.drawLine(x, 500, x, 1080, stroke((30, 14, 18), 255, 10))
        cc.drawPath(win, stroke((255, 200, 140), 140, 5))
        if flash > 0.02: light_rays(cc, wx, 700, 300, 1400, (240, 240, 255), a=0.35 * flash, n=5, t=t, tilt=-0.6)
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((30, 16, 20))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 190, 130), 100, 3))
        if gold > 0: halo(cc, 540, 1100, 700, (255, 200, 110), 0.3 * gold)
    if fg:
        with V(1.35) as cc:                                                         # curtain on the left, swaying
            for k in range(4):
                x0 = -260 + k * 70; pts = chain(x0, -300, 0, 10, 240, 0, 1.6, t + k * 0.4, 0.9, 0.3)
                fill(cc, ribbon(pts, 60, 90), col((40, 14, 20))); cc.drawPath(ribbon(pts, 60, 90), stroke((255, 170, 110), 50, 2))
    if flash > 0.01:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-4000, -4000, 6000, 6000), skia.Paint(Color=col((200, 210, 255), 70 * flash), BlendMode=skia.BlendMode.kPlus))

def time_hill(c, t, V, t0, rate=1.2, season=True, wheel_on=1.0):
    """I: one hill line; sun and moon wheel across the sky in arcs, the season colour turns each pass"""
    ph = (t - t0) * rate                                                         # passes
    pal = [((40, 60, 110), (250, 190, 110)), ((40, 70, 80), (120, 170, 150)), ((60, 64, 96), (210, 214, 230)), ((70, 40, 70), (240, 150, 120))]
    k = int(math.floor(ph)) % 4; u = ph - math.floor(ph); a0, b0 = pal[k]; a1, b1 = pal[(k + 1) % 4]; e = E(u)
    top, low = mix(a0, a1, e), mix(b0, b1, e)
    day = max(0.0, math.sin(math.pi * u)) if wheel_on > 0 else 0.6
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, mix((8, 10, 26), top, day)), (0.6, mix((30, 30, 60), low, day)), (1, (20, 16, 26))], y0=0, y1=1800)
    with V(0.15) as cc:
        stars(cc, W, H, t, n=50, a=0.8 * (1 - day))
        if wheel_on > 0:
            cx, cy, R = 540, 1380, 600
            for kk in range(3): cc.drawArc(skia.Rect(cx - R + kk * 40, cy - R + kk * 40, cx + R - kk * 40, cy + R - kk * 40), 180, 180, False, stroke((255, 230, 180), 26 * wheel_on, 6))
            ang = math.pi * u; sx, sy = cx - R * math.cos(ang), cy - R * math.sin(ang)
            disc(cc, sx, sy, 70, (255, 226, 160), halo=2.6, a=wheel_on * day ** 0.3)
            ang2 = ang + math.pi * 0.0; mx, my = cx + R * math.cos(ang2), cy - R * abs(math.sin(ang2 + 0.6)) * 0.9
            disc(cc, mx, my, 46, (220, 226, 255), halo=2.2, a=wheel_on * (1 - day) ** 0.5)
    with V(0.45) as cc: hills(cc, 1330, 90, 6.2, mix((30, 26, 50), mix(low, (20, 20, 30), 0.7), day))
    with V(1.0) as cc:
        hills(cc, FL + 20, 30, 0.7, (14, 12, 22), edge=mix((160, 160, 220), low, day), ea=130)
        grass_row(cc, -2000, 4600, FL + 8, t, 14, 50, (14, 12, 22), 40, 0.8, 4)

def village(c, t, V, door=0.0):
    """J: the village well at dusk; houses with warm doorways; one door that shuts (door 0 open .. 1 shut)"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (40, 30, 70)), (0.5, (150, 90, 90)), (0.75, (230, 150, 100)), (1, (50, 30, 34))], y0=0, y1=1800)
    with V(0.3) as cc:
        hills(cc, 1300, 50, 9.0, (90, 56, 70))
        for i in range(-3, 9): x = i * 230; fill(cc, P((x - 80, 1300), (x - 80, 1180), (x, 1120), (x + 80, 1180), (x + 80, 1300)), col((80, 50, 62)))
    with V(0.7) as cc:
        for k, x in enumerate((-200, 1180)):
            fill(cc, P((x - 220, 1460), (x - 220, 1040), (x, 900), (x + 220, 1040), (x + 220, 1460)), col((40, 24, 34))); cc.drawLine(x - 220, 1040, x, 900, stroke((255, 190, 130), 100, 3))
            fill(cc, _rr(skia.Rect(x - 50, 1200, x + 50, 1460), 40), col((255, 180, 100))); halo(cc, x, 1320, 200, (255, 170, 80), 0.35)
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((26, 16, 22))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 190, 130), 110, 3))
        hx = 960; house = P((hx - 260, FL), (hx - 260, 900), (hx, 740), (hx + 260, 900), (hx + 260, FL)); fill(cc, house, col((34, 20, 28))); cc.drawPath(house, stroke((255, 190, 130), 120, 3))
        dr = skia.Rect(hx - 90, 1130, hx + 90, FL); lit = 1 - door
        fill(cc, _rr(dr, 30), col(mix((40, 24, 30), (255, 186, 110), lit)))
        if lit > 0.02: halo(cc, hx, 1310, 260, (255, 170, 80), 0.5 * lit)
        dw = 180 * E(door); fill(cc, P((hx - 90, 1130), (hx - 90 + dw, 1130 + 6 * (1 - door)), (hx - 90 + dw, FL), (hx - 90, FL)), col((24, 14, 20)))
        if door > 0.02: cc.drawLine(hx - 90 + dw, 1130, hx - 90 + dw, FL, stroke((255, 190, 130), 160 * (1 - door * 0.6), 3))
        wx = 360                                                                       # the well
        fill(cc, P((wx - 170, FL), (wx - 170, FL - 150), (wx + 170, FL - 150), (wx + 170, FL)), col((30, 18, 26))); fill(cc, oval(wx, FL - 150, 170, 26), col((40, 24, 32)))
        cc.drawLine(wx - 170, FL - 150, wx + 170, FL - 150, stroke((255, 190, 130), 140, 3))
        for sd in (-1, 1): fill(cc, P((wx + sd * 150 - 7, FL - 150), (wx + sd * 150 + 7, FL - 150), (wx + sd * 150 + 7, FL - 470), (wx + sd * 150 - 7, FL - 470)), col((30, 18, 26)))
        cc.drawLine(wx - 170, FL - 470, wx + 170, FL - 470, stroke((30, 18, 26), 255, 14)); fill(cc, oval(wx, FL - 470, 30, 30), col((30, 18, 26)))
        sw = 6 * math.sin(t * 1.3); cc.drawLine(wx, FL - 470, wx + sw, FL - 300, stroke((60, 40, 40), 255, 3)); fill(cc, P((wx + sw - 24, FL - 300), (wx + sw + 24, FL - 300), (wx + sw + 18, FL - 250), (wx + sw - 18, FL - 250)), col((30, 18, 26)))

def road_today(c, t, V, t_lights=None):
    """K: today: the wanderer on a ridge; far below a temple spire and one thin line of tiny moving headlights"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 12, 34)), (0.5, (40, 40, 80)), (0.75, (110, 70, 90)), (1, (20, 16, 30))], y0=0, y1=1800)
    with V(0.1) as cc: stars(cc, W, H, t, n=80, a=0.8); disc(cc, 820, 420, 40, (230, 230, 255), halo=3.0, a=0.8)
    with V(0.3) as cc:
        hills(cc, 1180, 100, 7.7, (34, 30, 60))
        fill(cc, P((-3000, 1240), (5000, 1240), (5000, 3000), (-3000, 3000)), col((24, 20, 42)))
        tx = 300; fill(cc, P((tx - 40, 1240), (tx - 26, 1120), (tx - 8, 1060), (tx, 1010), (tx + 8, 1060), (tx + 26, 1120), (tx + 40, 1240)), col((14, 12, 26)))   # temple spire
        dot(cc, tx, 1000, 3, (255, 200, 110), 0.8 + 0.2 * math.sin(t * 3)); dot(cc, tx + 50, 1230, 2, (255, 190, 110), 0.7)
        road = lambda u: (-400 + 1900 * u, 1300 + 40 * math.sin(u * 6.0) + 30 * u)
        q = skia.Path(); q.moveTo(*road(0))
        for k in range(1, 41): q.lineTo(*road(k / 40))
        cc.drawPath(q, stroke((60, 54, 80), 200, 6))
        if t_lights is not None:
            g = ramp(t, t_lights - 0.6, 0.8)
            for k in range(14):
                u = ((t - t_lights) * 0.06 + k / 14 + 0.5 * (k % 2)) % 1.0; x, y = road(u if k % 2 == 0 else 1 - u)
                rgb = (255, 250, 220) if k % 2 == 0 else (255, 70, 60); dot(cc, x, y - 2, 2.2, rgb, g * 0.9)
    with V(1.0) as cc:
        p = skia.Path(); p.moveTo(-3000, 4000); p.lineTo(-3000, FL)
        for x in range(-3000, 5000, 100): p.lineTo(x, FL - 120 * math.exp(-((x - 700) / 1200) ** 2) + 10 * math.sin(x * 0.01))
        p.lineTo(5000, 4000); p.close(); fill(cc, p, col((12, 10, 22)))
        q = skia.Path(); q.moveTo(-3000, FL)
        for x in range(-3000, 5000, 100): q.lineTo(x, FL - 120 * math.exp(-((x - 700) / 1200) ** 2) + 10 * math.sin(x * 0.01))
        cc.drawPath(q, stroke((170, 160, 220), 120, 3)); grass_row(cc, -1500, 3000, FL - 60, t, 10, 40, (12, 10, 22), 50, 1.0, 9)
def ridge_y(x): return FL - 120 * math.exp(-((x - 700) / 1200) ** 2) + 10 * math.sin(x * 0.01)

def gates(c, t, V, fl=(0, 0, 0), dim=0.0):
    """L: a rock wall with three dark doorways; each can flare red. Door centres x 180, 540, 900 (world), tops at y 820"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (30, 16, 26)), (0.5, (70, 30, 34)), (1, (30, 16, 22))], y0=0, y1=1920)
    with V(0.3) as cc: ash_drift(cc, t, 30, (255, 120, 80), 0.25, 21, 0.5, 0, 1800)
    with V(0.75) as cc:
        wall = skia.Path(); wall.addRect(skia.Rect(-2600, -2000, 3800, FL + 20))
        doors = []
        for k, x in enumerate((-180, 180, 540, 900, 1260)):
            d = skia.Path(); d.moveTo(x - 110, FL); d.lineTo(x - 110, 1000); d.cubicTo(x - 110, 860, x - 40, 820, x, 820); d.cubicTo(x + 40, 820, x + 110, 860, x + 110, 1000); d.lineTo(x + 110, FL); d.close(); doors.append((x, d))
        for k, (x, d) in enumerate(doors):
            j = k - 1; f = fl[j] if 0 <= j < 3 else 0.0
            fill(cc, d, col(mix((8, 4, 8), (255, 70, 40), 0.85 * f)))
            if f > 0.01: halo(cc, x, 1150, 380 * (0.6 + 0.4 * f), RED, 0.7 * f); light_rays(cc, x, 900, 140, 700, (255, 90, 50), a=0.3 * f, n=4, t=t)
            wall.addPath(d)
        wall.setFillType(skia.PathFillType.kEvenOdd)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 200), skia.Point(0, FL)], [col((78, 50, 50)), col((104, 64, 58))], [0, 1]); cc.drawPath(wall, skia.Paint(Shader=sh, AntiAlias=True))
        for k in range(30):
            x = -600 + k * 90 + 40 * h01(k, 2); y = 620 + 800 * h01(k, 3); cc.drawLine(x, y, x + 60 * h01(k, 4) - 20, y + 40 + 60 * h01(k, 5), stroke((110, 70, 64), 90, 3))
        for k, (x, d) in enumerate(doors):
            j = k - 1; f = fl[j] if 0 <= j < 3 else 0.0; cc.drawPath(d, stroke(mix((140, 90, 80), (255, 150, 100), f), 120 + 120 * f, 4))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((62, 36, 40))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 140, 100), 110, 3))
        for k, x in enumerate((180, 540, 900)):
            f = fl[k]
            if f > 0.01: halo(cc, x * 0.75 + 540 * 0.25, FL + 60, 300, RED, 0.35 * f)
    if dim > 0:
        with V(0.0) as cc: cc.drawRect(skia.Rect(-4000, -4000, 6000, 6000), skia.Paint(Color=skia.Color(6, 3, 8, int(255 * dim))))

def youth(c, t, V, warm=1.0):
    """the young prince's world (shot 20-21): gold evening, palace domes far off, floating motes (an added set)"""
    with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (60, 40, 90)), (0.45, (200, 120, 90)), (0.7, (255, 190, 120)), (1, (70, 40, 40))], y0=0, y1=1800)
    with V(0.15) as cc: halo(cc, 820, 1000, 600, (255, 210, 140), 0.55 * warm)
    with V(0.35) as cc:
        for k, (x, r) in enumerate(((120, 90), (360, 140), (620, 100), (900, 160), (1180, 90))):
            fill(cc, P((x - r, 1320), (x - r, 1160), (x + r, 1160), (x + r, 1320)), col((120, 66, 70)))
            fill(cc, oval(x, 1160, r * 0.8, r * 0.9), col((120, 66, 70))); fill(cc, P((x - 6, 1160 - r * 0.9), (x, 1160 - r * 1.4), (x + 6, 1160 - r * 0.9)), col((120, 66, 70)))
        fill(cc, P((-3000, 1320), (5000, 1320), (5000, 3000), (-3000, 3000)), col((100, 56, 60)))
    with V(0.6) as cc:
        for i in range(24):
            x = h01(i, 3) * 1600 - 260 + 30 * math.sin(t * 0.4 + i); y = (h01(i, 9) * 1900 - t * (14 + 20 * h01(i, 2))) % 1900
            dot(cc, x, y, 2 + 2.5 * h01(i, 4), (255, 220, 150), 0.3 + 0.4 * abs(math.sin(t * 1.1 + i)))
    with V(1.0) as cc:
        fill(cc, P((-4000, FL), (9000, FL), (9000, 4000), (-4000, 4000)), col((50, 28, 30))); cc.drawLine(-4000, FL, 9000, FL, stroke((255, 210, 150), 120, 3))

def horse(c, x, y, s, t, ph, rim=WARM, flip=1.0):
    """galloping horse, root at the belly; ph = gallop phase (cycles)"""
    rig = Rig(); c.save(); c.translate(x, y); c.scale(s * flip, s); a = 2 * math.pi * ph
    rig.add(c, oval(0, 0, 150, 62)); rig.add(c, P((100, -30), (150, -120), (200, -150), (236, -120), (200, -96), (150, -20)))
    rig.add(c, oval(214, -134, 40, 26)); rig.add(c, P((200, -160), (212, -186), (220, -156)))
    rig.add(c, ribbon(chain(-140, -20, 70, 6, 26, 6, 14, t, 9.0), 30, 8))
    for k, (lx, off) in enumerate(((100, 0.0), (80, 0.25), (-100, 0.5), (-120, 0.75))):
        u = math.sin(a + off * 2 * math.pi); c.save(); c.translate(lx, 30); c.rotate(-34 * u); rig.add(c, taper(96, 44, 26)); c.translate(0, 96); c.rotate(40 * max(0.0, math.sin(a + off * 2 * math.pi + 1.3)) + 6); rig.add(c, taper(96, 24, 15)); rig.add(c, oval(0, 92, 12, 9)); c.restore()
    for k in range(4): rig.later(c, lambda cc, k=k: cc.drawLine(150 + k * 14, -112 + k * 10, 120 + k * 14, -60 + k * 10, stroke(rim, 80, 3)))
    c.restore(); rig.draw(c, rim=col(rim), rw=4.0, light=(4, -3))
def chariot(c, x, t, s=1.0, rim=WARM, spin=0.0):
    """root: the axle at (x, FL - 260 s); the car, a pole forward to the horses"""
    R = 260 * s; y = FL - R; rig = Rig()
    rig.add(c, P((x - 240 * s, y - 40 * s), (x + 200 * s, y - 40 * s), (x + 230 * s, y - 300 * s), (x + 180 * s, y - 300 * s), (x + 150 * s, y - 90 * s), (x - 240 * s, y - 90 * s)))
    rig.add(c, P((x + 180 * s, y - 50 * s), (x + 640 * s, y - 200 * s), (x + 640 * s, y - 180 * s), (x + 180 * s, y - 30 * s)))
    rig.add(c, ribbon(chain(x - 120 * s, y - 300 * s, 260, 6, 40 * s, 0, 14, t, 6.0), 40 * s, 12 * s))
    c.save(); c.translate(x - 110 * s, y - 300 * s); rig.add(c, P((-5, 0), (5, 0), (5, -380 * s), (-5, -380 * s))); c.restore()
    rig.draw(c, rim=col(rim), rw=4.0, light=(4, -3))
    wheel(c, x, y, R, t, spin, False, rim, (4, -3), 0.0, 0.8)

# ================================================================== the film
WOMAN = dict(beard=False, shawl=False)
def silhouette(cc, pose, x, y, s, t, st, flip, color, blur=0.0, seed=9):
    """the puppet as a flat shadow (for shadows cast on tent cloth)"""
    rig = Rig(); cc.save(); cc.translate(x, y); cc.scale(s * flip, s); ash_human(cc, rig, pose, t, seed, st); cc.restore()
    pt = skia.Paint(Color=color, AntiAlias=True)
    if blur: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    for path, m in rig.parts: cc.save(); cc.setMatrix(m); cc.drawPath(path, pt); cc.restore()
def person(cc, pose, x, y, s, t, flip=1.0, rim=WARM, light=(4, -3), gear=None, sx=1.0, seed=22, st="plain"):
    """extras on the Ashwatthama body (no gold ornaments): gear = veil | turban | cap | None"""
    rig = Rig(); pose = dict(pose); pose.setdefault("rimc", rim); cc.save(); cc.translate(x, y); cc.scale(s * flip * sx, s); ash_human(cc, rig, pose, t, seed, st)
    if gear: head_extra(pose, gear)(cc, rig)
    cc.restore(); rig.draw(cc, rim=col(rim), rw=4.4, light=light)
def woman(cc, pose, x, s, t, flip=1.0, rim=WARM, light=(4, -3), dy=0.0, seed=22):
    p = dict(WOMAN); p.update(pose); y = FL - 312 * s + dy; person(cc, p, x, y, s, t, flip, rim, light, veil, 0.92, seed); return p, y
KNEEL = dict(torso=30, hip_f=-92, kn_f=118, hip_b=-6, kn_b=96, ft_b=40)

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]

    # ---- l01  Krishna didn't kill Ashwatthama. / He did something worse.
    T2 = at("l01", 4); T3 = at("l02"); t_ash = at("l01", 3); t_worse = at("l01", 7)
    HX, HY, HS = 470, 1760, 3.4
    t_kill = at("l01", 2); BEATS = (0.55, 0.55 + 0.22, 1.55, 1.55 + 0.22)
    def hook_pose(tau):
        op = ramp(tau, 0.2, max(0.3, t_kill - 0.2), "out") if tau >= 0 else 1 - ramp(tau, -2.5, 1.1)
        sn = ramp(tau, t_ash - 0.04, 0.16, "back") if tau >= 0 else 0.0; k = math.sin(tau * 0.9)
        beat = sum(pulse(tau, b, 0.07, 0.42) * (1.0 if i % 2 == 0 else 0.6) for i, b in enumerate(BEATS)) if tau >= 0 else 0.0
        return dict(torso=18, neck=-12 - 5 * ramp(tau, t_ash, 0.5) + 1.5 * k, eye=lerp(op, 1.15 * op, sn), look=(1 + 7 * sn, 1 - 3 * sn), catch=op, catchc=(255, 90, 60), catch_r=2.8,
                    brow=-0.4 + 1.4 * sn, sh_f=-30, el_f=-40, hand_f="fist", prop=None, sh_b=10, wound=1.0, hot=ramp(tau, T2 - 0.4, 0.4, "in") + 0.35 * beat, beat=beat,
                    flutter=15, trail=14 + 4 * math.sin(tau * 2.3), squeeze=0.4, strands=1.0, facec=(255, 236, 210))
    def ash_stream(cc, tau, near):
        """glowing ash streaming right to left in front of the face; near=True: a few big soft flecks passing close to the lens"""
        n = 5 if near else 22
        for i in range(n):
            sp = (900 if near else 420) * (0.7 + 0.6 * h01(i, 41 + near)); x = 1500 - ((h01(i, 43 + near) * 2400 + tau * sp) % 2400)
            y = 150 + 1150 * h01(i, 47 + near) + 50 * math.sin(tau * 1.3 + i); r = (14 + 16 * h01(i, 49)) if near else (2 + 3 * h01(i, 51))
            cc.drawCircle(x, y, r, skia.Paint(Color=col((255, 150 + 60 * h01(i, 53), 90), (110 if near else 230) * (0.5 + 0.5 * math.sin(tau * 3 + i))), AntiAlias=True,
                                              MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * (0.9 if near else 0.6)), BlendMode=skia.BlendMode.kPlus))
    def hook(c, t, V):
        moor(c, t, V, moon=(-400, 300, 200), moon_a=0.0, wind=1.3)
        with V(1.0) as cc:
            halo(cc, 0, 600, 1100, (120, 130, 220), 0.4); halo(cc, 1100, 500, 900, (150, 170, 255), 0.3)
            ash(cc, hook_pose(t), HX, HY, HS, t, "wanderer", 1.0, (214, 228, 255), (5, -3), ink=col((50, 48, 74)), rw=6.0)
        with V(1.2) as cc: ash_stream(cc, t, False)
        with V(1.6) as cc: ash_stream(cc, t, True)
    J1 = ashw(hook_pose(0), HX, HY, HS, 1, "jewel"); WS = (560, 760); J1e = ashw(hook_pose(T2), HX, HY, HS, 1, "jewel")
    hand = lambda tau: (9 * math.sin(tau * 1.7 + 0.4) + 5 * math.sin(tau * 3.1), 7 * math.sin(tau * 2.1 + 1.1) + 4 * math.sin(tau * 3.7))     # handheld, same function in the loop
    hook_keys = [(0, camfor(J1[0], J1[1], *WS, 1.3)), (T2 - 0.42, camfor(J1[0], J1[1], *WS, 1.6), "lin"), (T2, camfor(J1e[0], J1e[1], *WS, 5.0), "in")]
    F.shot("1 hook", 0, hook, hook_keys, track=hand, amb="amb_night")
    sfx(0.05, "wind_gust", 0.3); sfx(t_ash, "heartbeat", 0.5); sfx(T2 - 0.4, "riser", 0.3, dur=0.4)
    # whip-out: the wound becomes the moon (same screen place and size), a tiny figure walks under it
    MOONW = (561.8, 688.5, 330)
    def worse(c, t, V):
        moor(c, t, V, moon=MOONW, wind=1.0)
        with V(1.0) as cc:
            ph = walk_ph(t, T2, 0.5); s = 0.34; x = 300 + stride_speed(s, 0.6, 0.5) * (t - T2)
            p = dict(walk(ph, 0.6)); p.update(torso=22, neck=-10, sh_f=-24, el_f=-30, hand_f="fist", prop="staff", staff_len=300, wound=1.0, flutter=8)
            ash(cc, p, x, FL - 312 * s + walk_bob(ph, 0.5) * s, s, t, "wanderer", 1.0, (200, 210, 255), (-4, -3))
    c0 = camfor(MOONW[0], MOONW[1], *WS, 1.8, 0.3)
    F.shot("2 worse", T2, worse, keys(T2, (T2, c0), (t_worse + 0.15, (540, 1000, 0.78), "out"), (T3, (552, 1006, 0.76), "lin")), amb="amb_night")
    sfx(T2, "whoosh_deep", 0.4); sfx(t_worse, "boom_sub", 0.3)

    # ---- l02  The war was over. / His side had lost.
    T4 = at("l02", 4); T5 = at("l03"); t_over = at("l02", 3); t_lost = at("l02", 7)
    WX, WY, WR, WA = 620, 1240, 380, 12
    perch = (WX + WR * math.sin(math.radians(WA)) * 0.0 - 30, WY - WR - 14)
    def over(c, t, V):
        battlefield(c, t, V, sag=ramp(t, T3, T4 - T3))
        with V(1.0) as cc:
            wheel(cc, WX, WY, WR, t, 0.0, True, (255, 180, 120), (-4, -3), WA)
            u = clamp((t - (t_over - 1.1)) / 1.1); e = E(u, "out")
            bx = lerp(-260, perch[0], e); by = lerp(380, perch[1], e) - 220 * math.sin(math.pi * u) * (1 - u)
            land = pulse(t, t_over, 0.06, 0.4)
            crow(cc, bx, by + 10 * land, 0.9, t, 1.0 - ramp(t, t_over - 0.05, 0.25), 1.0, (255, 180, 120), 1.0 if u >= 1 else 0.0)
    F.shot("3 war over", T3, over, keys(T3, (T3, (430, 1060, 1.02)), (T4, (640, 1040, 1.06), "lin")), amb="amb_night")
    sfx(t_over, "cloth_rustle", 0.35); sfx(t_over + 0.05, "tick", 0.3)
    KX, KS = 470, 1.6
    def lost_pose(t):
        u = ramp(t, t_lost - 0.02, 0.24, "back"); f = ramp(t, t_lost - 0.15, 0.2)
        p = dict(KNEEL); p.update(torso=lerp(30, 10, u), neck=lerp(42, -6, u) + 2 * math.sin(t * 1.3), sh_f=-34, el_f=-46, hand_f="fist", prop="sword", prop_ang=-6,
                                  sh_b=lerp(-10, -20, u), el_b=lerp(-60, -70, u), hand_b="fist" if f > 0.5 else "open", brow=lerp(-0.7, 1.0, u), eye=lerp(0.5, 1.25, u), look=(3, lerp(5, -1, u)),
                                  teeth=u, jewel=lerp(0.75, 1.0, u), flare=pulse(t, t_lost + 0.05, 0.08, 0.7), trail=4, flutter=6)
        return p
    KY = FL - 312 * KS + 150 * KS
    def lost(c, t, V):
        battlefield(c, t, V, sag=1.0)
        with V(1.0) as cc: ash(cc, lost_pose(t), KX, KY, KS, t, "warrior", 1.0, (255, 196, 140), (-4, -3))
    J4 = ashw(lost_pose(T5), KX, KY, KS, 1, "jewel"); TS = (600, 700)
    F.shot("4 had lost", T4, lost, keys(T4, (T4, (600, 1080, 1.18)), (t_lost, (590, 1020, 1.32), "inout"), (T5 - 0.38, camfor(J4[0], J4[1], *TS, 1.7), "inout"), (T5, camfor(J4[0], J4[1], *TS, 3.6), "in")),
           shake=[(t_lost + 0.02, 26, 0.45)], amb="amb_night")
    sfx(t_lost, "hand_clench", 0.4); sfx(t_lost + 0.05, "drum_low", 0.4); sfx(t_lost + 0.05, "glint", 0.36)

    # ---- l03  So that night, he walked into the enemy camp... / while they slept.
    T6 = at("l03", 9); T7 = at("l04"); t_slept = at("l03", 11)
    CS = 1.3; RATE = 0.8; SP = stride_speed(CS, 0.8, RATE); X5 = -330
    xh = lambda t: X5 + SP * (t - T5)
    TORCH = (20, FL - 620 - 22)
    def walk_pose(t):
        ph = walk_ph(t, T5, RATE); p = dict(walk(ph, 0.8))
        p.update(torso=14, neck=-4 + 2 * math.sin(t * 1.1), sh_f=8 + 6 * math.sin(2 * math.pi * ph), el_f=-24, hand_f="fist", prop="sword", prop_ang=-52, glint=0.5 + 0.5 * math.sin(t * 3),
                 brow=1.0, eye=0.85, look=(3, 1), jewel=1.0, trail=6, flutter=6)
        return p, ph
    def walked(c, t, V):
        camp(c, t, V)
        with V(1.0) as cc:
            p, ph = walk_pose(t); x = xh(t); y = FL - 312 * CS + walk_bob(ph, 0.8) * CS
            cc.save()
            tents = skia.Path()
            for tx in (-500, 700, 1700, 2900): tents.addPath(P((tx - 420, FL), (tx - 60, FL - 760), (tx + 60, FL - 760), (tx + 420, FL)))
            cc.clipPath(tents, doAntiAlias=True)
            silhouette(cc, p, x - 260 + 0.25 * (x - X5), y - 160, CS * 1.35, t, "warrior", 1.0, col((14, 6, 10), 150), 6)
            cc.restore()
            ash(cc, p, x, y, CS, t, "warrior", 1.0, (255, 196, 140), (4, -3))
    c5 = camfor(TORCH[0], TORCH[1], *TS, 3.4)
    F.shot("5 walked in", T5, walked, keys(T5, (T5, c5), (T5 + 0.9, (X5 + 220, 1080, 1.12), "inout"), (T6, (X5 + 260, 1060, 1.12), "lin")),
           track=lambda t: (SP * (t - T5) * ramp(t, T5, 0.9), 0), amb="amb_night")
    for k in range(int((T6 - T5) * RATE * 2)): sfx(T5 + 0.3 + k / (RATE * 2), "footstep_dirt", 0.26, pan=0.15 * (-1) ** k)
    def slept(c, t, V):
        tent_inside(c, t, V)
        with V(1.0) as cc:
            u = ramp(t, t_slept - 0.7, 1.0, "inout"); p, ph = walk_pose(T6); p.update(sh_f=lerp(10, -150, u), el_f=lerp(-20, -10, u), prop_ang=lerp(-52, 170, u), neck=0)
            cc.save(); cc.clipPath(P((-700, 1760), (380, 140), (700, 140), (1780, 1760)), doAntiAlias=True)
            silhouette(cc, p, lerp(60, 330, u), lerp(2350, 1180, u), lerp(1.6, 1.85, u), t, "warrior", 1.0, col((30, 10, 8), 225), 4)
            cc.restore()
    F.shot("6 slept", T6, slept, keys(T6, (T6, (560, 1060, 1.0)), (T7, (600, 1080, 1.12), "inout")), tin="cut", amb="amb_night")
    sfx(t_slept, "cloth_rustle", 0.3); sfx(t_slept, "boom_sub", 0.26)

    # ---- l04  By morning, the five sons of Draupadi / were dead.
    T8 = at("l04", 7); T9 = at("l05"); t_dead = at("l04", 8)
    TO = [lerp(at("l04", 2), at("l04", 6) + 0.04, k / 4) for k in range(5)]
    def lamp_lit(t): return tuple(1 - ramp(t, TO[k], 0.32) for k in range(5))
    def lamps(c, t, V):
        camp(c, t, V, lamps=None, fg=False)
        with V(1.0) as cc:
            L = lamp_lit(t)
            for k in range(5): diya(cc, 1500 + k * 100, FL + 30, 0.9, t, L[k], k, TO[k])
    lamp_x = lambda k: 1500 + k * 100 + 46 * 0.9; LY = FL + 30 - 28 * 0.9
    SUNS = (560, 820)
    F.shot("7 five lamps", T7, lamps, keys(T7, (T7, camfor(lamp_x(0) - 40, LY, 470, 1180, 3.0)), (TO[4] + 0.1, camfor(lamp_x(4), LY, 620, 1150, 3.2), "inout"), (T8, camfor(lamp_x(4), LY, *SUNS, 4.2), "in")),
           amb="amb_night")
    for k in range(5): sfx(TO[k], "swish_soft", 0.32)
    DX = 800; DS = 1.45
    def dead_pose(t):
        u = ramp(t, T8 + 0.05, 0.7); sh = ramp(t, t_dead, 0.4) * math.sin(t * 19) * 3.2
        p = dict(KNEEL); p.update(torso=24 + 10 * u + sh, neck=lerp(-6, 24, u), brow=-1.0, eye=lerp(0.8, 0.15, u), look=(3, 5), hand_f="open", hand_b="open", hip_f=-90, kn_f=116)
        hx, hy = joint(p, "head"); ik(p, "f", lerp(30, hx + 22, u), lerp(-40, hy + 30, u)); ik(p, "b", lerp(10, hx + 6, u), lerp(-30, hy + 40, u))
        return p
    def dead(c, t, V):
        sun = scr_to_layer(SUNS, cd0, 0.2)
        dawn_camp(c, t, V, sun=(sun[0], sun[1], 120))
        with V(1.0) as cc:
            for k in range(5): diya(cc, 120 + k * 90, FL + 20, 0.8, t, 0.0, k, T8 - 2.0)
            woman(cc, dead_pose(t), DX, DS, t, -1.0, (210, 214, 236), (-4, -3), 150 * DS)
    cd0 = (560, 1040, 1.3)
    F.shot("8 were dead", T8, dead, keys(T8, (T8, cd0), (T9, (560, 1110, 1.34), "inout")), drift=0.5, amb="amb_night")
    sfx(t_dead, "breath_sigh", 0.4)

    # ---- l05  The Pandavas hunted him down. / Cornered, he picked up a blade of grass...
    T10 = at("l05", 5); T10b = at("l05", 9); T11 = at("l06"); t_grass = at("l05", 12)
    VC = 980.0; CX0 = -200.0; cx9 = lambda t: CX0 + VC * (t - T9)
    def hunted(c, t, V):
        riverbank(c, t, V, wind=1.6, dust=1.0)
        with V(1.0) as cc:
            x = cx9(t); ph = (t - T9) * 2.6
            for k in range(8):                                                                  # dust kicked up behind the wheel
                age = ((t - T9) * 2.0 + k / 8) % 1.0; dx = x - 200 - 500 * age
                cc.drawCircle(dx, FL - 60 - 160 * age, 60 + 160 * age, skia.Paint(Color=col((220, 180, 130), 120 * (1 - age)), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30)))
            horse(cc, x + 560, FL - 250, 1.05, t, ph + 0.3, (255, 210, 150))
            puppet(cc, "arjuna", dict(torso=-6, neck=-4, sh_f=-80, el_f=-30, hand_f="fist", sh_b=-60, el_b=-60, brow=0.8, eye=1.1, look=(4, 0), hip_f=-6, hip_b=8, trail=24, flutter=12), x - 40, FL - 300 - 312 * 0.95, 0.95, t, 5, 1.0, (255, 210, 150), 4.4)
            chariot(cc, x, t, 1.0, (255, 210, 150), -(cx9(t) / (260 * 0.8)) * 57.3)
            horse(cc, x + 640, FL - 236, 1.12, t, ph, (255, 220, 160))
    F.shot("9 hunted", T9, hunted, keys(T9, (T9, (cx9(T9) + 360, 1120, 0.84)), (T10, (cx9(T9) + 400, 1100, 0.88), "lin")), tin=("whip", 1, 0),
           track=lambda t: (VC * (t - T9) * 0.92, 0), amb="amb_night")
    sfx(T9, "drum_low", 0.45, dur=round(T10 - T9, 2)); sfx(T9 + 0.2, "wind_gust", 0.36)
    AX = 560; AS = 1.55; AY = FL - 312 * AS
    def corner_pose(t):
        u = ramp(t, T10, 1.0); hv = math.sin(t * 7.0) * (1 - 0.3 * u); dart = nz(t * 2.2, 4)
        jerk = pulse(t, T10 + 0.35, 0.08, 0.3) - pulse(t, T10 + 0.95, 0.08, 0.3)
        p = dict(walk(lerp(0.0, -0.75, u), 0.5)); p.update(torso=-6 + 3 * hv, neck=-4 + 14 * jerk + 2 * hv, sh_f=-24 + 4 * hv, el_f=-50, hand_f="open", sh_b=-30 + 4 * hv, el_b=-40, hand_b="open",
                                                            brow=-0.8, eye=1.3, look=(3 + 4 * dart, -2 * jerk), jewel=1.0, flutter=9, trail=-10, teeth=0.4)
        return p
    def cornered(c, t, V):
        riverbank(c, t, V, wind=1.2, dust=0.5)
        with V(1.0) as cc:
            u = ramp(t, T10, 1.0); ash(cc, corner_pose(t), AX + 140 * u, AY - 6 * abs(math.sin(t * 7)), AS, t, "warrior", -1.0, (255, 214, 160), (4, -3))
    F.shot("10 cornered", T10, cornered, keys(T10, (T10, (640, 980, 1.18)), (T10 + 0.3, (660, 960, 1.42), "out"), (T10b, (680, 950, 1.48), "lin")), shake=[(T10 + 0.32, 14, 0.3)], amb="amb_night")
    sfx(T10 + 0.3, "drum_low", 0.34); sfx(T10, "breath_sigh", 0.4)
    GX, GY = 560, FL - 10
    def pluck(t):
        u = ramp(t, T10b, t_grass - 0.1 - T10b); v = ramp(t, t_grass - 0.05, 0.3, "back"); w = ramp(t, t_grass + 0.25, 0.6)
        return u, v, w
    def grass(c, t, V):
        riverbank(c, t, V, wind=0.6, fg=False)
        with V(1.0) as cc:
            grass_row(cc, 200, 1000, GY + 30, t, 120, 260, (30, 22, 24), 22, 0.5, 11, 6)
            u, v, w = pluck(t); hx = lerp(-120, GX - 190, u) - 60 * w; hy = lerp(820, GY - 300, u) - 280 * w
            if t >= t_grass - 0.05:                                                             # the blade comes up with the hand
                bx, by = hx + 196, hy + 90; p = skia.Path(); p.moveTo(bx - 5, by + 220 * (1 - 0.2 * w)); p.quadTo(bx + 30, by + 60, bx + 14, by - 10); p.quadTo(bx + 34, by + 60, bx + 5, by + 220 * (1 - 0.2 * w)); p.close()
                fill(cc, p, col((60, 80, 40))); cc.drawPath(p, stroke((220, 255, 180), 230, 3)); halo(cc, bx + 14, by + 60, 90, (220, 255, 170), 0.25)
                for k in range(4): dot(cc, bx + 8 * math.sin(k * 2), by + 230 + (t - t_grass) * 300 * (1 + k * 0.3), 3, (120, 90, 70), max(0.0, 1 - (t - t_grass) * 2))
            else:
                p = skia.Path(); bx, by = GX + 36, GY + 30; p.moveTo(bx - 5, by); p.quadTo(bx + 20, by - 160, bx + 4, by - 250); p.quadTo(bx + 26, by - 160, bx + 5, by); p.close()
                fill(cc, p, col((60, 80, 40))); cc.drawPath(p, stroke((220, 255, 180), 140 + 100 * u, 3))
            big_hand(cc, hx, hy, 1.5, -45 - 8 * w, t, "pinch" if v > 0.5 else "open", (255, 214, 160), curl=30 * v)
    F.shot("10b blade", T10b, grass, keys(T10b, (T10b, camfor(560, FL, 540, 1300, 1.0)), (T10b + 0.28, camfor(560, FL, 540, 1320, 1.5), "out"), (T11, camfor(560, FL - 40, 540, 1320, 1.6), "lin")), tin=("whip", 0, 1), amb="amb_night")
    sfx(t_grass, "cloth_rustle", 0.3); sfx(t_grass + 0.05, "tick", 0.3)

    # ---- l06  and turned it into a weapon of the gods.
    t_weapon = at("l06", 5); T12 = at("l07"); BS = 2.3; BX0, BY0 = 360, FL + 80
    def weapon_pose(t):
        g = ramp(t, t_weapon, 0.2, "back")
        p = dict(torso=-4, neck=-10 + 4 * g, brow=lerp(0.6, 1.0, g), eye=lerp(1.05, 1.4, g), look=(4, -6), teeth=lerp(0.3, 1.0, g), jewel=1.0, flare=0.6 * pulse(t, t_weapon, 0.08, 0.6),
                 hand_f="fist", sh_b=10, el_b=-20, flutter=10, trail=-6)
        hx, hy = A_joint(p, "head"); ik(p, "f", hx + 70, hy + 150 - 20 * g); return p
    def blade_tip(t):
        p = weapon_pose(t); hx, hy = ashw(p, BX0, BY0, BS, 1, "hand_f"); return hx + 30, hy - 300
    def weapon(c, t, V):
        riverbank(c, t, V, wind=1.0, storm=0.5 * ramp(t, t_weapon, 0.4), fg=False)
        g = ramp(t, t_weapon, 0.25)
        with V(1.0) as cc:
            p = weapon_pose(t); hx, hy = ashw(p, BX0, BY0, BS, 1, "hand_f")
            ash(cc, p, BX0, BY0, BS, t, "warrior", 1.0, mix((200, 214, 255), (255, 236, 180), g), (0, 5))
            tx, ty = hx + 30, hy - 300; climb = ramp(t, T11 + 0.2, t_weapon - T11 - 0.2, "in")
            pb = skia.Path(); pb.moveTo(hx - 6, hy + 10); pb.quadTo(hx + 40, hy - 200, tx, ty); pb.quadTo(hx + 50, hy - 200, hx + 6, hy + 10); pb.close()
            fill(cc, pb, col(mix((40, 50, 30), (255, 240, 200), g))); cc.drawPath(pb, stroke((220, 255, 180), 200, 3))
            for k in range(8):
                q = k / 7
                if q <= climb: glow(cc, lerp(hx, tx, q * q * 0.2 + q * 0.8), lerp(hy, ty, q), 8 + 6 * g, (255, 236, 170), 0.7 + 0.3 * g)
            cy = lerp(hy, ty, climb); halo(cc, lerp(hx, tx, climb), cy, 70 + 40 * g, (255, 220, 140), 0.5 + 0.2 * g)
            if g > 0:
                halo(cc, tx, ty, 170 * g, (255, 236, 180), 0.85 * g); sparkle(cc, tx, ty, 130 * g, (255, 250, 230), g, rot=t * 80)
    F.shot("11 weapon", T11, weapon, keys(T11, (T11, (540, 900, 1.0)), (t_weapon - 0.05, (550, 840, 1.1), "inout"), (t_weapon + 0.15, (560, 780, 1.3), "out"), (T12, (562, 776, 1.34), "lin")),
           shake=[(t_weapon, 30, 0.5)], flash=(t_weapon, (255, 236, 190)), amb="amb_night")
    sfx(T11 + 0.2, "riser", 0.34, dur=round(t_weapon - T11 - 0.2, 2)); sfx(t_weapon, "boom_sub", 0.4); sfx(t_weapon, "shimmer", 0.36)
    BT = blade_tip(T12); cam11 = (562, 776, 1.34); BTS = scr(BT[0], BT[1], cam11)

    # ---- l07  Then he aimed it at a child / still in the womb.
    T13 = at("l07", 7); T14 = at("l08"); t_aim = at("l07", 2); t_rel = t_aim + 0.25; t_womb = at("l07", 10)
    SX0, SY0 = 300, 1500; SS = 1.0
    def throw_pose(t):
        u = ramp(t, T12, t_aim - T12); r = ramp(t, t_rel - 0.12, 0.2, "out")
        p = dict(torso=lerp(-6, -14, u) + 18 * r, neck=-8, sh_f=lerp(-150, -200, u) + 150 * r, el_f=lerp(-10, -40, u) + 40 * r, hand_f="fist" if r < 0.5 else "open", sh_b=lerp(-40, -70, u), el_b=-30, hand_b="open",
                 hip_f=-20, kn_f=20, hip_b=20, kn_b=6, brow=1.0, eye=1.2, look=(4, -4), teeth=1.0, jewel=1.0, flutter=10)
        return p
    def streak_pos(t):
        hx, hy = ashw(throw_pose(min(t, t_rel)), SX0, SY0, SS, 1, "hand_f")
        if t < t_rel: return hx, hy - 60, -60
        u = t - t_rel; return hx + 1500 * u + 500 * u * u, hy - 60 - 700 * u + 260 * u * u, -60 + 40 * clamp(u / 1.2)
    def throw(c, t, V):
        sp = streak_pos(t); sky_set(c, t, V, glow_xy=sp[:2])
        with V(1.0) as cc:
            fill(cc, P((-2000, SY0 + 300), (900, SY0 + 300), (1300, 2600), (-2000, 2600)), col((10, 8, 22)))
            ash(cc, throw_pose(t), SX0, SY0 - 312 * SS + 312, SS, t, "warrior", 1.0, (255, 230, 180), (4, -3))
            streak(cc, t, sp[0], sp[1], sp[2] if t >= t_rel else -80, 40 + 900 * clamp((t - t_rel) / 0.4), 1.0)
    sp_a = streak_pos(T12)
    c12 = camfor(sp_a[0], sp_a[1], BTS[0], BTS[1], 1.0)
    def track12(t):
        if t < t_rel: return (0.0, 0.0)
        sp = streak_pos(t); k = ramp(t, t_rel, 0.35, "in"); return ((sp[0] - sp_a[0]) * 0.9 * k, (sp[1] - sp_a[1]) * 0.9 * k)
    F.shot("12 aimed", T12, throw, keys(T12, (T12, c12), (t_aim, (c12[0] - 30, c12[1] + 20, 0.9), "inout"), (T13, (c12[0] + 40, c12[1], 0.86), "inout")), track=track12, amb="amb_night")
    sfx(t_rel, "swish_long", 0.45); sfx(t_rel + 0.1, "whoosh_deep", 0.4)
    def end12(): sp = streak_pos(T13); tr = track12(T13); cam = (c12[0] + 40 + tr[0], c12[1] + tr[1], 0.86); return scr(sp[0], sp[1], cam)
    QS = end12()
    UX, US = 560, 1.6
    def uttara_pose(t, look_up=0.0):
        p = dict(WOMAN, torso=-4, neck=lerp(26, -8, look_up), brow=lerp(-0.2, 0.4, look_up), eye=lerp(0.7, 1.3, look_up), look=(3, lerp(5, -3, look_up)), hip_f=-6, hip_b=6, hand_f="open", hand_b="open")
        ik(p, "f", 64, -70); ik(p, "b", 52, -40); return p
    def womb_at(p, x, y, s, flip): bx, by = at_world(x, y, s * 0.92, flip, (40, -86)); return bx, by
    def womb_light(cc, x, y, t, s, flick=0.0, gold=0.0):
        k = 1 + flick * (0.5 * math.sin(t * 40) + 0.3 * math.sin(t * 23))
        rgb = mix((255, 170, 110), (255, 214, 110), gold); halo(cc, x, y, 130 * s * k, rgb, 0.75 * k); glow(cc, x, y, 12 * s, (255, 236, 200), min(1.0, k))
        cc.save(); cc.translate(x, y); cc.scale(s, s); q = skia.Path(); q.moveTo(10, -16); q.cubicTo(-22, -20, -24, 18, 2, 18); q.cubicTo(18, 18, 18, 2, 6, 0)
        cc.drawPath(q, stroke((255, 240, 210), 200 * min(1.0, k), 4)); cc.restore()
    def womb(c, t, V):
        fl = pulse(t, t_womb - 0.5, 0.5, 0.8); room(c, t, V, flash=fl)
        with V(1.0) as cc:
            lu = ramp(t, T13 + 0.2, 0.6); p = uttara_pose(t, lu); y = FL - 312 * US
            person(cc, p, UX, y, US, t, 1.0, mix((255, 200, 150), (230, 236, 255), fl), (4, -3), veil, 0.92)
            wx, wy = womb_at(p, UX, y, US, 1.0); womb_light(cc, wx, wy, t, 1.2, flick=pulse(t, t_womb, 0.06, 0.9))
    p13 = uttara_pose(T13, 0.0); WB = womb_at(p13, UX, FL - 312 * US, US, 1.0)
    F.shot("13 womb", T13, womb, keys(T13, (T13, camfor(WB[0], WB[1], QS[0], QS[1], 1.05)), (T14, camfor(WB[0], WB[1], 560, 1000, 1.3), "inout")), amb="amb_palace")
    sfx(t_womb - 0.4, "riser", 0.3, dur=0.4); sfx(t_womb, "heartbeat", 0.5)

    # ---- l08  Krishna promised the child would live. / Then he turned to Ashwatthama.
    T15 = at("l08", 6); T16 = at("l09"); t_live = at("l08", 5); t_turn = at("l08", 8)
    KRX, KRS = 1000, 1.55
    def promise(c, t, V):
        g = ramp(t, t_live, 0.6); room(c, t, V, gold=0.4 + 0.6 * g)
        with V(1.0) as cc:
            p = uttara_pose(t, 0.7 + 0.3 * g); p.update(smile=g * 0.6, brow=lerp(0.2, -0.3, g)); y = FL - 312 * US
            person(cc, p, UX - 90, y, US, t, 1.0, (255, 214, 160), (4, -3), veil, 0.92)
            wx, wy = womb_at(p, UX - 90, y, US, 1.0); womb_light(cc, wx, wy, t, 1.2, flick=0.6 * (1 - g), gold=g)
            e = ramp(t, T14, 0.9, "out"); kx = lerp(KRX + 260, KRX, e); ky = FL - 312 * KRS
            pk = dict(torso=-4, neck=8 + 2 * math.sin(t * 1.2), sh_f=lerp(-60, -150, e), el_f=lerp(-40, -20, e), wr_f=lerp(0, 30, e), hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2, smile=0.5 * g, look=(-1, 5), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, kx, ky, KRS, t, 5, -1.0, (255, 220, 160), 4.4)
            hx, hy = at_world(kx, ky, KRS, -1.0, joint(pk, "hand_f")); halo(cc, hx, hy, 160 + 60 * g, (255, 214, 130), 0.4 + 0.3 * g)
    F.shot("14 promised", T14, promise, keys(T14, (T14, (700, 1120, 0.98)), (T15, (720, 1000, 1.04), "inout")), tin="dip", amb="amb_palace")
    sfx(T14 + 0.2, "bell_soft", 0.34); sfx(t_live, "bloom_pad", 0.4); sfx(t_live, "chime_cloud", 0.3)
    KX2, KS2 = 640, 2.4
    def turn_pose(t):
        u = ramp(t, t_turn - 0.1, 0.45, "inout"); return dict(torso=lerp(12, -6, u), neck=lerp(16, 0, u) + 1.5 * math.sin(t * 0.9), sh_f=lerp(6, 14, u), el_f=-20, sh_b=10, el_b=-24,
                                                         eye=lerp(1.0, 0.5, u), brow=lerp(-0.3, 1.0, u), look=(-4, lerp(5, 0, u)), hip_f=-4, hip_b=6, crown="peacock", trail=10, flutter=8)
    def turned(c, t, V):
        riverbank(c, t, V, wind=1.4, storm=1.0)
        with V(1.0) as cc: puppet(cc, "krishna", turn_pose(t), KX2, FL - 312 * KS2 + 260, KS2, t, 5, -1.0, (200, 220, 255), 4.4, (-4, -3))
    KH = at_world(KX2, FL - 312 * KS2 + 260, KS2, -1.0, joint(turn_pose(T16), "head"))
    F.shot("15 turned", T15, turned, keys(T15, (T15, camfor(KH[0], KH[1], 600, 860, 1.25)), (t_turn + 0.4, camfor(KH[0], KH[1], 560, 780, 1.5), "inout"), (T16, camfor(KH[0], KH[1], 556, 776, 1.54), "lin")), drift=0.4, amb="amb_night")
    sfx(t_turn, "boom_sub", 0.4)

    # ---- l09  For three thousand years, / you will wander this earth. / Alone. / With no one to speak to.
    T17 = at("l09", 3); T18 = at("l09", 7); T19 = at("l09", 11); T20 = at("l10"); t_three = at("l09", 1); t_speak = at("l09", 14)
    def three(c, t, V):
        riverbank(c, t, V, wind=1.6, storm=1.0)
        with V(1.0) as cc:
            u = ramp(t, t_three - 0.35, 0.4, "back")
            pk = dict(torso=lerp(4, -8, u), neck=lerp(4, -4, u), sh_f=lerp(10, -96, u), el_f=lerp(-30, 0, u), wr_f=0, hand_f="reach", sh_b=lerp(10, 30, u), el_b=-20,
                      eye=0.55, brow=1.0, look=(-4, 0), hip_f=-14, kn_f=8, hip_b=14, crown="peacock", trail=14, flutter=12)
            puppet(cc, "krishna", pk, 640, FL - 312 * 1.9, 1.9, t, 5, -1.0, (200, 220, 255), 4.4, (-4, -3))
            hx, hy = at_world(640, FL - 312 * 1.9, 1.9, -1.0, joint(pk, "hand_f", 40)); p = pulse(t, t_three, 0.08, 0.6); halo(cc, hx, hy, 160 * p, STORM, 0.7 * p)
    F.shot("16 three", T16, three, keys(T16, (T16, (560, 1170, 0.84, -3)), (t_three + 0.1, (580, 1150, 0.9, -3), "out"), (T17, (586, 1146, 0.92, -3), "lin")),
           tin=("whip", -1, 0), shake=[(t_three, 16, 0.35)], flash=(t_three, (210, 225, 255)), amb="amb_night")
    sfx(t_three, "boom_sub", 0.5); sfx(t_three, "drum_low", 0.4)
    def wander(c, t, V):
        time_hill(c, t, V, T17, rate=1.4)
        with V(1.0) as cc:
            s = 0.95; ph = walk_ph(t, T17, 0.5); x = 330 + stride_speed(s, 0.5, 0.5) * (t - T17); b = ramp(t, T17, T18 - T17)
            p = dict(walk(ph, 0.5)); p.update(torso=lerp(16, 34, b), neck=lerp(-8, -20, b), sh_f=-20, el_f=-34, hand_f="fist", prop="staff", staff_len=lerp(300, 270, b), wound=1.0, flutter=7, brow=-0.6, eye=0.7)
            ash(cc, p, x, FL - 312 * s + walk_bob(ph, 0.5) * s + 10 * b, s, t, "wanderer", 1.0, (230, 220, 255), (-4, -3))
    F.shot("17 wander", T17, wander, keys(T17, (T17, (540, 1000, 1.0)), (T18, (546, 1000, 1.0), "lin")), drift=0.0, amb="amb_night")
    sfx(T17, "whoosh_deep", 0.3)
    def alone(c, t, V):
        time_hill(c, T18, V, T18, rate=0.0, wheel_on=0.0)
        with V(1.0) as cc:
            p = dict(torso=30, neck=-18, sh_f=-20, el_f=-34, hand_f="fist", prop="staff", staff_len=270, wound=1.0, flutter=3, brow=-0.8, eye=0.6)
            ash(cc, p, 560, FL - 312 * 0.16 + 4, 0.16, t, "wanderer", 1.0, (230, 220, 255), (-4, -3))
    F.shot("18 alone", T18, alone, keys(T18, (T18, (560, 700, 0.62)), (T19, (560, 700, 0.6), "lin")), drift=0.0, amb="amb_night")
    def speak(c, t, V):
        door = ramp(t, t_speak - 0.2, 0.35, "in"); village(c, t, V, door)
        with V(1.0) as cc:
            for k, (vx, vs, gear, sd) in enumerate(((720, 1.0, turban, 31), (840, 0.92, veil, 32), (610, 0.86, cap, 33))):
                tt = T19 + 0.25 + 0.3 * k; u = ramp(t, tt, 0.28, "inout"); fl = math.cos(math.pi * u); fl = math.copysign(max(0.12, abs(fl)), fl)
                pv = dict(torso=4 - 6 * u, neck=6, sh_f=8, el_f=-20, sh_b=-6, beard=k == 0, brow=0.6 * u, eye=1.0, look=(3, 2), hip_f=-6 * u, hip_b=6 * u)
                person(cc, pv, vx + 40 * u, FL - 312 * vs, vs, t, -fl, (255, 200, 150), (4, -3), gear, 1.0, sd)
            r = ramp(t, T19, 0.5); lw = ramp(t, t_speak + 0.2, 1.0)
            p = dict(torso=24, neck=-14, sh_f=lerp(-20, -96, r) + 70 * lw, el_f=lerp(-30, -10, r) - 20 * lw, wr_f=-20, hand_f="open" if lw < 0.6 else "relax", sh_b=-10, el_b=-30, prop=None,
                     wound=1.0, brow=lerp(0.0, -1.0, lw), eye=lerp(1.1, 0.6, lw), look=(4, lerp(-1, 4, lw)), flutter=5)
            ash(cc, p, 90, FL - 312 * 1.0, 1.0, t, "wanderer", 1.0, (255, 200, 150), (4, -3))
    F.shot("19 no one", T19, speak, keys(T19, (T19, (520, 1060, 1.1)), (T20, (520, 1040, 1.0), "inout")), shake=[(t_speak, 10, 0.3)], amb="amb_palace")
    sfx(t_speak, "sit_thump", 0.45)

    # ---- l10  He was born with a jewel in his forehead. / It kept away weapons, disease, and hunger.
    T21 = at("l10", 9); T22 = at("l11"); t_jewel = at("l10", 5); tw_, td_, th_ = at("l10", 12) + 0.05, at("l10", 13) + 0.05, at("l10", 15) + 0.05
    def young_pose(t, base=None):
        p = dict(torso=-2, neck=-6 + 2 * math.sin(t * 0.8), eye=1.15, look=(4, -3), catch=1.0, brow=-0.3, smile=0.35, jewel=1.0, flare=0.5 * pulse(t, t_jewel, 0.1, 0.8),
                 sh_f=10, el_f=-20, sh_b=12, el_b=-20, flutter=6, trail=4)
        if base: p.update(base)
        return p
    YX, YY, YS = 470, 1760, 3.4
    def born(c, t, V):
        youth(c, t, V)
        with V(1.0) as cc: ash(cc, young_pose(t), YX, YY, YS, t, "young", 1.0, (255, 220, 170), (4, -3))
    J20 = ashw(young_pose(T20), YX, YY, YS, 1, "jewel")
    F.shot("20 born", T20, born, keys(T20, (T20, camfor(J20[0] - 40, J20[1], 520, 720, 1.5)), (T21, camfor(J20[0] + 40, J20[1], 600, 700, 1.66), "inout")), tin="dip", amb="amb_palace")
    sfx(t_jewel, "shimmer", 0.4); sfx(t_jewel, "glint", 0.36)
    MX, MS = 400, 1.45; MY = FL - 312 * MS
    def gifts(c, t, V):
        youth(c, t, V)
        with V(1.0) as cc:
            hb = ramp(t, th_ - 0.5, 0.4)
            p = young_pose(t, dict(flare=0.8 * max(pulse(t, tw_, 0.08, 0.5), pulse(t, td_, 0.08, 0.5), pulse(t, th_, 0.08, 0.5)), look=(4, 0), smile=0.2 + 0.4 * hb,
                                   brow=0.3 * pulse(t, tw_, 0.1, 0.6) - 0.2, hand_f="open", hip_f=-6, hip_b=6, catch=0.0))
            cx_, cy_ = ashw(p, MX, MY, MS, 1, "chest"); ik(p, "f", 96, lerp(-60, -120, hb))
            ash(cc, p, MX, MY, MS, t, "young", 1.0, (255, 220, 170), (4, -3))
            bub = pulse(t, tw_, 0.06, 0.6)                                                     # the bubble of light
            cc.drawCircle(cx_ + 20, cy_ + 80, 470, stroke((200, 230, 255), 40 + 200 * bub, 3 + 6 * bub)); halo(cc, cx_ + 300, cy_, 260 * bub, (200, 230, 255), 0.6 * bub)
            hx_ = cx_ + 470 + 20                                                                  # arrow from the right, shatters on the bubble
            if t < tw_: ax = lerp(1500, hx_, clamp((t - (tw_ - 0.45)) / 0.45)); cc.save(); cc.translate(ax, cy_ - 40); cc.drawLine(0, 0, 220, 0, stroke((30, 20, 20), 255, 7)); fill(cc, P((-30, 0), (0, -12), (0, 12)), col((30, 20, 20))); cc.drawLine(-28, 0, 220, 0, stroke((255, 220, 170), 120, 2)); cc.restore()
            else:
                for k in range(7):
                    u = t - tw_; vx = 300 + 500 * h01(k, 3); vy = -300 + 600 * h01(k, 5); cc.save(); cc.translate(hx_ + vx * u, cy_ - 40 + vy * u + 900 * u * u); cc.rotate(u * 700 * (h01(k, 7) - 0.5))
                    cc.drawLine(0, 0, 50, 0, stroke((30, 20, 20), 255 * max(0.0, 1 - u * 1.2), 6)); cc.restore()
            m_in = ramp(t, tw_ + 0.2, td_ - tw_ - 0.2, "out"); m_out = ramp(t, td_, 0.7, "inout"); ma = (1 - m_out) * m_in
            if ma > 0.01:                                                                         # dark mist curls in, then back
                for k in range(4):
                    reach = lerp(1300, 760, m_in) + 500 * m_out
                    pts = chain(reach + 40 * k, cy_ - 160 + 110 * k, 90 + 10 * k, 8, 60, 14 + 4 * math.sin(t * 2 + k), 8, t, 3.0)
                    cc.drawPath(ribbon(pts, 80, 20), skia.Paint(Color=col((30, 20, 40), 200 * ma), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
            if hb > 0.01:                                                                         # the bowl fills with warm light
                bx, by = ashw(p, MX, MY, MS, 1, "hand_f"); by -= 10; f = ramp(t, th_, 0.5)
                cc.drawArc(skia.Rect(bx - 80, by - 50, bx + 80, by + 50), 0, 180, True, skia.Paint(Color=col((40, 24, 24), 255 * hb), AntiAlias=True))
                cc.drawArc(skia.Rect(bx - 80, by - 50, bx + 80, by + 50), 0, 180, False, stroke((255, 220, 160), 200 * hb, 3))
                fill(cc, oval(bx, by, 74, 12), col((255, 210, 120), 255 * f)); halo(cc, bx, by - 10, 180 * f, (255, 200, 110), 0.7 * f)
    J21 = ashw(young_pose(T21), MX, MY, MS, 1, "head")
    def punch(tb, z): return [(tb - 0.05, (J21[0] + 120, J21[1] + 260, z), "inout"), (tb + 0.12, (J21[0] + 150, J21[1] + 200, z + 0.14), "out")]
    F.shot("21 kept away", T21, gifts, keys(T21, (T21, (J21[0] + 120, J21[1] + 300, 1.0)), *punch(tw_, 1.02), *punch(td_, 1.12), *punch(th_, 1.24), (T22, (J21[0] + 160, J21[1] + 190, 1.4), "lin")),
           shake=[(tw_, 14, 0.3)], amb="amb_palace")
    sfx(tw_, "arrow_thunk", 0.4); sfx(td_, "whoosh_deep", 0.3); sfx(th_, "chime_cloud", 0.36)

    # ---- l11  That night, he had to give it up.
    T23 = at("l12"); t_reach = at("l11", 3); t_off = at("l11", 6) - 0.1; t_up = at("l11", 7)
    GX2, GY2, GS = 300, 1900, 2.6
    def give_pose(t):
        r = ramp(t, T22 + 0.2, t_reach - T22 - 0.2); o = ramp(t, t_reach + 0.1, t_off - t_reach - 0.1)
        p = dict(torso=4, neck=lerp(-6, 6, o), eye=lerp(1.0, 0.1, o), squeeze=1.0, brow=lerp(0.2, -1.0, o), look=(4, -4), teeth=0.6 * o, sh_b=10, el_b=-20, hand_f="pinch",
                 jewel=1.0 if t < t_reach + 0.1 else 0.0, wound=ramp(t, t_reach + 0.1, 0.8), flutter=5)
        jx, jy = A_joint(p, "jewel"); ik(p, "f", lerp(60, jx + 20, r) + 60 * o, lerp(-60, jy + 10, r) - 10 * o); return p
    def palm_xy(t): e = ramp(t, T22 + 0.3, 1.0, "out"); return lerp(1700, 1240, e), GY2 - 470
    PANG = 132
    def palm_c(px, py): a = math.radians(PANG); lx, ly = 0, 60 * 1.25; return px + lx * math.cos(a) - ly * math.sin(a), py + lx * math.sin(a) + ly * math.cos(a)
    def jewel_xy(t):
        p = give_pose(t)
        if t < t_reach + 0.1: return ashw(p, GX2, GY2, GS, 1, "jewel")
        hx, hy = ashw(p, GX2, GY2, GS, 1, "hand_f")
        if t < t_off: return hx + 14, hy - 10
        p2 = give_pose(t_off); h2 = ashw(p2, GX2, GY2, GS, 1, "hand_f"); cx, cy = palm_c(*palm_xy(t_up)); u = ramp(t, t_off, t_up - t_off, "inout")
        return lerp(h2[0] + 14, cx, u), lerp(h2[1] - 10, cy - 30, u) - 160 * math.sin(math.pi * u)
    def give(c, t, V):
        riverbank(c, t, V, wind=0.8, storm=1.0)
        with V(1.0) as cc:
            p = give_pose(t); dim = ramp(t, t_off, 0.8)
            ash(cc, p, GX2, GY2, GS, t, "warrior", 1.0, mix((200, 220, 255), (110, 110, 140), dim), (4, -3))
            px, py = palm_xy(t); big_hand(cc, px, py, 1.25, PANG, t, "open", (210, 220, 255), curl=10 * pulse(t, t_up, 0.1, 0.5))
            if t >= t_reach + 0.1:
                jx, jy = jewel_xy(t); jewel_fx(cc, jx, jy, 8.5 * GS * 0.9, t, 1.0, 0.7, 0.4 * pulse(t, t_up, 0.08, 0.6))
                if t > t_off: halo(cc, jx, jy, 300, (140, 196, 255), 0.25)
    JE = jewel_xy(T23)
    J0 = ashw(give_pose(T22), GX2, GY2, GS, 1, "jewel")
    zj = 1.45 * 3.4 / (GS * 0.9)
    F.shot("22 give it up", T22, give, keys(T22, (T22, camfor(J0[0], J0[1], 420, 820, 1.25)), (t_off, camfor(J0[0] + 60, J0[1], 460, 800, 1.3), "inout"),
           (t_up + 0.05, camfor(JE[0], JE[1], WS[0], WS[1], 1.15), "inout"), (T23, camfor(JE[0], JE[1], WS[0], WS[1], zj), "in")), tin="dip", amb="amb_night")
    sfx(t_reach + 0.1, "glint", 0.4); sfx(t_off, "breath_sigh", 0.4); sfx(t_up, "chime_cloud", 0.36)

    # ---- l12  Believers say the wound never healed... / and that he is still walking, even today.
    T24 = at("l12", 6); T25 = at("l13"); t_never = at("l12", 4); t_today = at("l12", 13)
    def wound(c, t, V):
        moor(c, t, V, moon=(-400, 300, 200), moon_a=0.0, wind=1.0)
        with V(1.0) as cc:
            halo(cc, 0, 600, 1100, (120, 130, 220), 0.4); w = pulse(t, t_never, 0.08, 0.9)
            p = hook_pose(-5.0); p.update(eye=lerp(0.9, 0.0, w), brow=lerp(-0.6, -1.0, w), neck=-12 + 8 * w, hot=0.6 * w, teeth=w, look=(4, 2), catch=0.0)
            ash(cc, p, HX, HY, HS, t, "wanderer", 1.0, (190, 204, 255), (-4, -3), ink=col((34, 32, 52)))
    F.shot("23 wound", T23, wound, keys(T23, (T23, camfor(J1[0], J1[1], *WS, 1.42)), (T24, camfor(J1[0], J1[1], *WS, 1.62), "inout")), shake=[(t_never, 10, 0.3)], amb="amb_night")
    sfx(t_never, "heartbeat", 0.5)
    RS_ = 0.42; RR = 0.45; RX0 = 380; rx = lambda t: RX0 + stride_speed(RS_, 0.5, RR) * (t - T24)
    def today(c, t, V):
        road_today(c, t, V, t_today)
        with V(1.0) as cc:
            ph = walk_ph(t, T24, RR); x = rx(t); p = dict(walk(ph, 0.5)); p.update(torso=28, neck=-16, sh_f=-24, el_f=-34, hand_f="fist", prop="staff", staff_len=280, wound=1.0, flutter=6)
            ash(cc, p, x, ridge_y(x) - 312 * RS_ + walk_bob(ph, 0.5) * RS_, RS_, t, "wanderer", 1.0, (200, 200, 255), (-4, -3))
    F.shot("24 even today", T24, today, keys(T24, (T24, (560, 1180, 1.1)), (T25, (660, 1180, 1.1), "lin")), amb="amb_night")
    pass  # no car sound in the kit

    # ---- l13  He wasn't born a monster. / One night of rage did this.
    T26 = at("l13", 5); T27 = at("l14"); t_born = at("l13", 2); t_rage = at("l13", 8); t_did = at("l13", 9)
    CX_, CY_, CS_ = 430, 1820, 2.5
    def monster(c, t, V):
        u = ramp(t, t_born, at("l13", 4) + 0.3 - t_born)
        youth(c, t, V); 
        if u > 0: moor(c, t, V, moon=(-400, 300, 200), moon_a=0.0, wind=1.0, dark=0.0) if u >= 1 else None
        with V(1.0) as cc:
            if 0 < u < 1:
                cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * u))))
                moor(c, t, V, moon=(-400, 300, 200), moon_a=0.0, wind=1.0); cc.restore()
            py_ = young_pose(t, dict(look=(4, 0), smile=0.3, catch=1.0)); pw = dict(hook_pose(-5.0), eye=0.7, look=(4, 3), brow=-0.8, catch=0.0)
            if u < 1:
                cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * (1 - u))))); ash(cc, py_, CX_, CY_, CS_, t, "young", 1.0, (255, 220, 170), (4, -3)); cc.restore()
            if u > 0:
                cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * u)))); ash(cc, pw, CX_, CY_, CS_, t, "wanderer", 1.0, (190, 204, 255), (-4, -3), ink=col((34, 32, 52))); cc.restore()
    J25 = ashw(young_pose(T25), CX_, CY_, CS_, 1, "jewel")
    F.shot("25 not a monster", T25, monster, keys(T25, (T25, camfor(J25[0], J25[1], 560, 640, 1.2)), (T26, camfor(J25[0], J25[1], 560, 640, 1.22), "lin")), drift=0.2, amb="amb_night")
    sfx(t_born, "bloom_pad", 0.3)
    RX_, RS2 = 420, 1.5
    def rage(c, t, V):
        g = ramp(t, t_rage - 0.25, 0.3, "back"); d = ramp(t, t_did, 0.45)
        camp(c, t, V, lamps=None, red=1.0)
        with V(1.0) as cc:
            p = dict(torso=lerp(4, -10, g), neck=-6, sh_f=lerp(-30, -170, g), el_f=lerp(-60, -10, g), hand_f="fist", prop="sword", prop_ang=lerp(-40, 170, g), sh_b=-30, el_b=-60, hand_b="fist",
                     brow=1.0, eye=1.3, teeth=1.0, jewel=1.0, flare=pulse(t, t_rage, 0.08, 0.5), hip_f=-24, kn_f=14, hip_b=20, kn_b=4, look=(4, -2), flutter=10)
            if d < 1:
                cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * (1 - d))))); ash(cc, p, RX_, FL - 312 * RS2, RS2, t, "warrior", 1.0, (255, 120, 90), (4, -3)); cc.restore()
            if d > 0:
                l = ramp(t, t_did, T27 - t_did); pw = dict(torso=lerp(22, 34, l), neck=lerp(-10, 14, l), sh_f=-24, el_f=-34, hand_f="fist", prop="staff", staff_len=300, wound=1.0, brow=-0.9, eye=lerp(0.8, 0.2, l), look=(3, 5), flutter=6)
                cc.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * d)))); ash(cc, pw, RX_, FL - 312 * RS2, RS2, t, "wanderer", 1.0, (200, 190, 230), (-4, -3)); cc.restore()
    F.shot("26 rage", T26, rage, keys(T26, (T26, (560, 980, 1.08)), (t_rage, (570, 940, 1.16), "inout"), (T27, (560, 900, 1.26), "inout")), shake=[(t_rage, 28, 0.45)], flash=(t_rage, (255, 60, 40)), amb="amb_night")
    sfx(t_rage, "boom_sub", 0.4); sfx(t_rage, "whoosh_deep", 0.4)

    # ---- l14  Krishna names three gates to hell: lust, anger, and greed.   (the source card sits over this living picture)
    T28 = at("l15"); tg = [at("l14", 6), at("l14", 7), at("l14", 9)]
    GSZ = 1.0; GR = 0.5; GA = 0.55; GV = stride_speed(GSZ, GA, GR); GX0 = -40
    def gate_walk(c, t, V):
        fl = tuple(pulse(t, tg[k], 0.12, 1.6) * 0.8 + 0.25 * ramp(t, tg[k], 0.3) for k in range(3))
        gates(c, t, V, fl, dim=0.0)
        with V(1.0) as cc:
            ph = walk_ph(t, T27, GR); x = GX0 + GV * (t - T27); p = dict(walk(ph, GA)); p.update(torso=26, neck=-14, sh_f=-24, el_f=-34, hand_f="fist", prop="staff", staff_len=300, wound=1.0, brow=-0.8, eye=0.7, flutter=5)
            ash(cc, p, x, FL - 312 * GSZ + walk_bob(ph, GA) * GSZ, GSZ, t, "wanderer", 1.0, (255, 150, 120), (4, -3))
        top_dim(c, V, 0.8 * ramp(t, T27, 0.6))
    F.shot("27 three gates", T27, gate_walk, keys(T27, (T27, (500, 1080, 1.12)), (T28, (540, 1020, 0.86), "inout")), drift=0.5, amb="amb_night")
    for k in range(3): sfx(tg[k], "whoosh_deep", 0.36); sfx(tg[k], "drum_low", 0.34)

    # ---- l15  So no... Krishna didn't kill him.   the loop: replay the hook at t - D so the last frame equals the first
    k0 = hook_keys[0][1]; k1 = hook_keys[1][1]; vz = (k1[2] - k0[2]) / (T2 - 0.42)
    kpre = camfor(J1[0], J1[1], *WS, k0[2] - vz * 1.0)
    F.shot("28 loop", T28, lambda c, t, V: hook(c, t - D, V), keys(T28, (T28, camfor(J1[0], J1[1], 520, 900, 1.05)), (D - 1.0, kpre, "inout"), (D, k0, "lin")), track=lambda t: hand(t - D), amb="amb_night")
    return F

def contact(film, out, cols=8, tile_w=300):
    """one labelled mid-shot still per shot (shot name + script line), at most 2400 px wide"""
    frame, Wp, Hp = make_renderer(film, 30, 0.5); th = int(tile_w * H / W); n = len(film.shots); rows = (n + cols - 1) // cols
    tl = json.loads((film.ep / "timeline.json").read_text())["lines"]; S = np.zeros((rows * th, cols * tile_w, 3), np.uint8)
    for i, sh in enumerate(film.shots):
        t = (sh["t0"] + film.end(i)) / 2; im = cv2.resize(frame(t, i), (tile_w, th), interpolation=cv2.INTER_AREA)
        ln = next((l["id"] for l in tl if l["start"] - 0.3 <= t <= l["end"] + 0.3), "-")
        cv2.rectangle(im, (0, 0), (tile_w, 26), (0, 0, 0), -1); cv2.putText(im, f"{sh['name'][:20]}  {ln}  {t:.1f}s", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
        S[(i // cols) * th:(i // cols + 1) * th, (i % cols) * tile_w:(i % cols + 1) * tile_w] = im
    cv2.imwrite(str(out), cv2.cvtColor(S, cv2.COLOR_RGB2BGR)); print("contact ->", out, S.shape)

def scr_to_layer(sp, cam, p):
    """inverse of scr(): world point on layer p that shows at screen sp for camera cam"""
    x, y, z = cam[:3]; zz = z ** p; return (540 + (sp[0] - 540) / zz + (x - 540) * p, 960 + (sp[1] - 960) / zz + (y - 960) * p)

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); CONTACT = True
    else: CONTACT = False
    if CONTACT:
        f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

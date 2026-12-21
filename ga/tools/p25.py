#!/usr/bin/env python3
"""p25.py - reusable 2.5D shadow-puppet kit for BhagavadGita Chronicles (written 11 Dec 2026 for s901 v4).
What it adds over well25.py (v3), because Dinesh said "animation is good but make it more noticeable":
  * real parallax: every scene draws through V(p) layers (p<1 far, 1 subject plane, >1 foreground)
  * a camera with timed keys, eases, roll, handheld drift, impact shake, whip transitions and true motion blur
  * a jointed human with hands, jaw, blinking eye, brow, cloth / shawl / hair that hang with gravity and lag
  * a lit edge on every puppet (thick rim on the light side) so silhouettes pop off dark sets
  * ribbons (snake, trunks, tails, creepers), smear trails for fast action, cached static art
  * a two-process renderer, contact sheets, motion strips and an automatic picture check (dead black, motion)
A film is a list of shots made with Film.shot(); see tools/build_s901_v4.py for the pattern to copy."""
import json, math, sys, argparse, subprocess, os
from pathlib import Path
import numpy as np, cv2, skia
sys.path.insert(0, str(Path(__file__).parent))
from well25 import (col, P, fill, glow, dot, disc, gradient_rect, oval, _stroke_path, _rr, honeycomb, drop, bee, stars, embers,
                    lerp, rim_paint, INK, RIM, RIM_COOL, GOLD, AMBER, CYAN, WHITE, GREEN)
W, H = 1080, 1920
RS = [1.0]          # render scale, set by make_renderer: keeps rims the same thickness on screen at any zoom

# ------------------------------------------------------------------ time helpers
def E(u, k="inout"):
    u = min(max(u, 0.0), 1.0)
    if k == "inout": return u * u * u * (u * (6 * u - 15) + 10)
    if k == "out": return 1 - (1 - u) ** 3
    if k == "in": return u ** 3
    if k == "back": s = 1.70158; u -= 1; return u * u * ((s + 1) * u + s) + 1          # overshoot then settle
    if k == "spring": return 1 - math.exp(-6 * u) * math.cos(11 * u)
    return u
def ramp(t, t0, dur, k="inout"): return E((t - t0) / max(1e-4, dur), k)
def pulse(t, t0, up=0.08, down=0.4):
    """0 -> 1 fast at t0 then back to 0: for hits, flares, jolts"""
    if t < t0: return 0.0
    return E((t - t0) / up, "out") if t < t0 + up else max(0.0, 1 - E((t - t0 - up) / down, "out"))
def kf(t, keys):
    """keys: [(time, value or tuple, ease-into-this-key)] -> interpolated value"""
    if t <= keys[0][0]: return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            u = E((t - a[0]) / max(1e-4, b[0] - a[0]), b[2] if len(b) > 2 else "inout")
            if isinstance(a[1], (tuple, list)): return tuple(lerp(x, y, u) for x, y in zip(a[1], b[1]))
            return lerp(a[1], b[1], u)
    return keys[-1][1]
def h01(i, seed=0):
    x = math.sin(i * 127.1 + seed * 311.7) * 43758.5453; return x - math.floor(x)
def nz(t, seed=0):
    """smooth value noise in -1..1"""
    i = math.floor(t); u = t - i; u = u * u * (3 - 2 * u)
    return lerp(h01(i, seed), h01(i + 1, seed), u) * 2 - 1
def blink(t, seed=0):
    per = 2.4 + 1.8 * h01(seed, 7); ph = (t + seed * 1.37) % per
    return 1.0 if ph < 0.10 else (0.5 if ph < 0.15 else 0.0)

# ------------------------------------------------------------------ drawing helpers
def taper(L, w0, w1):
    p = skia.Path(); p.addCircle(0, 0, w0 / 2); p.addCircle(0, L, w1 / 2); p.addPath(P((-w0 / 2, 0), (w0 / 2, 0), (w1 / 2, L), (-w1 / 2, L))); return p
def ribbon(pts, w0, w1=None, round_tip=True):
    """a tapered band along a list of points (snake, trunk, tail, creeper, cloth)"""
    w1 = w0 if w1 is None else w1; n = len(pts); L, R = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1.0
        w = lerp(w0, w1, i / (n - 1)) / 2; L.append((x - dy / d * w, y + dx / d * w)); R.append((x + dy / d * w, y - dx / d * w))
    p = P(*(L + R[::-1]))
    p.addCircle(pts[0][0], pts[0][1], w0 / 2)
    if round_tip: p.addCircle(pts[-1][0], pts[-1][1], w1 / 2)
    return p
def chain(x, y, ang0, n, seg, bend, wave=0.0, t=0.0, freq=3.0, lag=0.7):
    """points of a hanging / trailing strip: starts at (x, y) heading ang0 (deg, 0 = down), bends, ripples with time"""
    pts = [(x, y)]; a = ang0
    for i in range(n):
        a += bend + wave * math.sin(t * freq - i * lag) * (i + 1) / n
        x -= math.sin(math.radians(a)) * seg; y += math.cos(math.radians(a)) * seg; pts.append((x, y))
    return pts
def cached(store, key, w, h, fn):
    """draw static art once into an image; fn(canvas)"""
    if key not in store:
        s = skia.Surface(int(w), int(h)); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); fn(c); store[key] = s.makeImageSnapshot()
    return store[key]
def light_rays(c, x, y, spread, length, rgb, a=0.25, n=5, t=0.0, tilt=0.0):
    """soft god-rays fanning down from (x, y)"""
    for i in range(n):
        u = (i + 0.5) / n - 0.5; fl = 0.75 + 0.25 * math.sin(t * 0.9 + i * 1.9)
        x1 = x + u * spread * 2 + tilt * length; wtop, wbot = spread * 0.10, spread * 0.42
        sh = skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x1, y + length)], [col(rgb, 255 * a * fl), col(rgb, 0)], [0, 1])
        c.drawPath(P((x + u * spread * 0.5 - wtop, y), (x + u * spread * 0.5 + wtop, y), (x1 + wbot, y + length), (x1 - wbot, y + length)),
                   skia.Paint(Shader=sh, AntiAlias=True, BlendMode=skia.BlendMode.kPlus))
def halo(c, x, y, r, rgb, a=1.0):
    """big soft additive light: makes the idea-object the hottest thing in frame"""
    for k, al in ((1.0, 0.30), (0.55, 0.38), (0.25, 0.55)):
        c.drawCircle(x, y, r * k, skia.Paint(Color=col(rgb, 255 * al * a), AntiAlias=True, BlendMode=skia.BlendMode.kPlus,
                                              MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * k * 0.5)))
def sparkle(c, x, y, r, rgb=WHITE, a=1.0, rot=0.0):
    if a <= 0.02: return
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(2):
        c.rotate(90 * k); c.drawPath(P((-r, 0), (0, -r * 0.12), (r, 0), (0, r * 0.12)), skia.Paint(Color=col(rgb, 255 * a), AntiAlias=True, BlendMode=skia.BlendMode.kPlus))
    c.restore(); glow(c, x, y, r * 0.22, rgb, a)
def smear(c, fn, t, n=3, dt=1 / 70, a=0.28):
    """ghost trail for fast action: fn(c, time) drawn at earlier times, faint, then the real one"""
    for i in range(n, 0, -1):
        c.saveLayer(None, skia.Paint(Color=skia.Color(255, 255, 255, int(255 * a * (1 - (i - 1) / n))))); fn(c, t - i * dt); c.restore()
    fn(c, t)

class Rig:
    """collects puppet parts; draws one continuous rim, a thick lit edge on the light side, then the ink"""
    def __init__(s): s.parts = []; s.after = []
    def add(s, c, path): s.parts.append((path, c.getTotalMatrix()))
    def later(s, c, fn): s.after.append((fn, c.getTotalMatrix()))
    def draw(s, c, rim=RIM, rw=4.0, ink=INK, light=(3.5, -3), lit=None):
        base = c.getTotalMatrix(); k = math.sqrt(abs(base.getScaleX() * base.getScaleY() - base.getSkewX() * base.getSkewY())) or 1.0
        k = RS[0] * (k / RS[0]) ** 0.45                               # rims grow only a little when the camera pushes in
        for path, m in s.parts:
            c.save(); c.setMatrix(m); d = math.sqrt(abs(m.getScaleX() * m.getScaleY() - m.getSkewX() * m.getSkewY())) or 1.0
            c.drawPath(path, rim_paint(rw * k / d, rim)); c.restore()
        if light:
            for path, m in s.parts:
                mm = skia.Matrix.Translate(light[0] * k, light[1] * k); mm.preConcat(m)
                c.save(); c.setMatrix(mm); fill(c, path, lit or rim); c.restore()
        for path, m in s.parts:
            c.save(); c.setMatrix(m); fill(c, path, ink); c.restore()
        for fn, m in s.after:
            c.save(); c.setMatrix(m); fn(c); c.restore()

# ------------------------------------------------------------------ the human puppet
def human(c, rig, pose, kind="traveller", t=0.0, seed=0):
    """root at the hip, facing right, about 620 px tall at scale 1. Angles in degrees, 0 = hanging straight down,
    negative = forward. pose keys: root torso neck jaw eye look(x,y) brow(-1 sad .. 1 angry) smile sh_/el_/wr_/hand_ f|b
    hip_/kn_/ft_ f|b trail (cloth blown back, deg) flutter. Loose cloth, shawl and hair always hang toward the ground."""
    if kind in ("arjuna", "krishna"):                       # the old puppets3 look on this rig: see tools/p25_cast.py
        from p25_cast import cast_human; return cast_human(c, rig, pose, kind, t, seed)
    g = pose.get; root = g("root", 0.0); tor = g("torso", 0.0); thin = 0.84 if kind == "vidura" else 1.0
    trail = g("trail", 0.0); fl = g("flutter", 5.0); down = -(root + tor) + trail          # local angle that points at the ground
    def hand(k):
        rig.add(c, oval(0, 12, 13, 18))
        if k == "fist": rig.add(c, oval(3, 22, 17, 15)); return
        spread = {"open": 15, "reach": 9}.get(k, 5); curl = {"relax": 10, "reach": -4}.get(k, 0)
        for i in range(4):
            c.save(); c.translate(-9 + i * 6, 24); c.rotate(-(i - 1.5) * spread + curl); rig.add(c, taper(30 if i in (1, 2) else 24, 7, 4.5)); c.restore()
        c.save(); c.translate(13, 10); c.rotate(-58 if k == "open" else -32); rig.add(c, taper(22, 8, 5.5)); c.restore()
    def arm(sd):
        c.save(); c.translate(8 if sd == "f" else -6, -186); a = g("sh_" + sd, 8.0); c.rotate(a)
        rig.add(c, taper(116, 38 * thin, 27 * thin))
        if kind == "traveller" and sd == "f": rig.later(c, lambda cc: dot(cc, 0, 36, 4.5, GOLD))
        c.translate(0, 116); b = g("el_" + sd, -12.0); c.rotate(b); rig.add(c, taper(106, 27 * thin, 19 * thin))
        c.translate(0, 108); w = g("wr_" + sd, 0.0); c.rotate(w)
        if sd == "f" and kind != "vidura": rig.later(c, lambda cc: dot(cc, 0, -8, 4, AMBER))
        hand(g("hand_" + sd, "relax"))
        if kind == "vidura" and sd == "b":           # the staff stays upright whatever the arm does
            c.rotate(-(root + tor + a + b + w)); rig.add(c, P((-6, -330), (6, -330), (6, 300), (-6, 300)))
            rig.later(c, lambda cc: (dot(cc, 0, -338, 9, GOLD), dot(cc, 0, -300, 4, CYAN)))
        c.restore()
    def leg(sd):
        c.save(); c.translate(10 if sd == "f" else -8, 6); c.rotate(g("hip_" + sd, 0.0))
        rig.add(c, taper(150, 54 * thin, 40 * thin)); c.translate(0, 150); c.rotate(g("kn_" + sd, 0.0)); rig.add(c, taper(150, 40 * thin, 26 * thin))
        c.translate(0, 152); c.rotate(g("ft_" + sd, 0.0)); rig.add(c, P((-15, -13), (10, -15), (50, 5), (54, 13), (46, 18), (-15, 18)))
        if kind == "traveller" and sd == "f": rig.later(c, lambda cc: dot(cc, 0, -12, 4.5, AMBER))
        c.restore()
    c.save(); c.rotate(root)
    c.save(); c.rotate(tor); arm("b"); c.restore()
    if kind != "vidura": leg("b")
    # loose cloth behind the body: sash tail from the waist
    if kind == "traveller":
        c.save(); c.translate(-34, -6); rig.add(c, ribbon(chain(0, 0, down, 6, 30, 0, fl, t, 5.0), 40, 12)); c.restore()
    c.save(); c.rotate(tor)
    if kind == "king": rig.add(c, P((-60, 10), (60, 10), (68, -118), (52, -204), (-46, -204), (-66, -118)))
    else: rig.add(c, P((-48 * thin, 12), (50 * thin, 12), (60 * thin, -110), (50 * thin, -198), (-42 * thin, -200), (-58 * thin, -110)))
    rig.add(c, oval(4, -190, 50 * thin, 26))
    # shawl over the back shoulder, hanging toward the ground
    if kind in ("traveller", "vidura") and g("shawl", True):
        c.save(); c.translate(-30, -192); rig.add(c, ribbon(chain(0, 0, down + 8, 7, 32, 0, fl * 1.2, t + 0.4, 4.2), 56, 16)); c.restore()
    # head
    c.save(); c.translate(4, -204); c.rotate(g("neck", 0.0))
    rig.add(c, P((-17, 8), (17, 8), (15, -26), (-15, -26)))
    hp = skia.Path(); hp.addCircle(0, -66, 55)
    hp.addPath(P((30, -112), (46, -96), (52, -80), (70, -62), (54, -55), (58, -47), (30, -43), (-6, -43), (0, -100))); rig.add(c, hp)
    jaw = g("jaw", 0.0)
    c.save(); c.translate(-8, -42); c.rotate(jaw)
    rig.add(c, P((-6, -6), (38, -2), (63, 0), (60, 12), (50, 28), (22, 34), (-4, 22)))
    if kind == "traveller" and g("beard", True): rig.add(c, P((30, 24), (54, 16), (52, 44), (34, 50)))          # short beard
    elif kind == "vidura": rig.add(c, ribbon(chain(38, 22, -(root + tor + g("neck", 0.0) + jaw) + 4, 5, 26, 0, 4, t, 3), 44, 8))
    elif kind == "king": rig.add(c, ribbon(chain(38, 22, -(root + tor + g("neck", 0.0) + jaw) + 2, 6, 28, 0, 3, t, 2), 52, 10))
    c.restore()
    hd = -(root + tor + g("neck", 0.0)) + trail
    if kind == "traveller":
        rig.add(c, oval(-30, -112, 26, 22))                                                                    # top-knot
        rig.add(c, ribbon(chain(-44, -104, hd + 6, 5, 26, 0, fl * 1.6, t + 0.2, 6.0), 26, 6))                   # loose hair
        rig.later(c, lambda cc: dot(cc, -12, -40, 5.5, GOLD))                                                  # earring
        cr = g("crown", None)                                                                                  # pose crown="prince" | "peacock" (Krishna)
        if cr:
            rig.add(c, P((-40, -104), (46, -104), (42, -132), (30, -118), (20, -148), (6, -122), (-6, -150), (-18, -122), (-30, -140), (-40, -120)))
            rig.later(c, lambda cc: [dot(cc, x, -110, 5, GOLD if k % 2 == 0 else CYAN) for k, x in enumerate((-28, -10, 8, 26))])
        if cr == "peacock":
            fp = chain(-4, -140, 180 + 16 + 4 * math.sin(t * 2), 3, 30, -6, 3, t, 3)
            rig.add(c, ribbon(fp, 8, 44)); fx, fy = fp[-1]
            rig.later(c, lambda cc: (glow(cc, fx, fy, 16, (90, 230, 190)), dot(cc, fx, fy, 6, (60, 110, 255))))
    elif kind == "vidura":
        rig.add(c, P((-52, -92), (-30, -128), (26, -132), (56, -104), (48, -92), (-48, -84)))                   # turban
        rig.add(c, ribbon(chain(-46, -100, hd, 4, 26, 0, fl, t, 4), 30, 10))
        rig.later(c, lambda cc: dot(cc, 40, -108, 6, CYAN))
    elif kind == "king":
        rig.add(c, P((-46, -98), (48, -98), (44, -134), (33, -114), (22, -154), (9, -120), (-2, -168), (-13, -120), (-26, -154), (-35, -114), (-46, -134)))
        def crown_dots(cc):
            for k, x in enumerate((-32, -15, 2, 19, 34)): dot(cc, x, -106, 5.5, GOLD if k % 2 == 0 else CYAN)
            dot(cc, -2, -166, 7, AMBER)
        rig.later(c, crown_dots)
    op = 0.0 if kind == "king" else g("eye", 1.0) * (1 - blink(t, seed)); look = g("look", (0, 0)); br = g("brow", 0.0); sm = g("smile", 0.0)
    def face(cc):
        if op < 0.15:
            lid = skia.Path(); lid.moveTo(16, -72); lid.quadTo(31, -66, 48, -72)
            cc.drawPath(lid, skia.Paint(Color=RIM, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.5, StrokeCap=skia.Paint.kRound_Cap))
        else:
            e = skia.Path(); e.moveTo(14, -72); e.quadTo(31, -72 - 15 * op, 50, -72); e.quadTo(31, -72 + 10 * op, 14, -72)
            cc.drawPath(e, skia.Paint(Color=skia.Color(250, 246, 236), AntiAlias=True))
            cc.save(); cc.clipPath(e, doAntiAlias=True); cc.drawCircle(34 + look[0], -72 + look[1], 6.2, skia.Paint(Color=INK, AntiAlias=True)); cc.restore()
        b = skia.Path(); b.moveTo(14, -92 - 4 * br); b.lineTo(42, -92 + 4 * br)
        cc.drawPath(b, skia.Paint(Color=RIM, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.5, StrokeCap=skia.Paint.kRound_Cap))
        if jaw < 3:
            m = skia.Path(); m.moveTo(36, -45); m.quadTo(46, -45 + 9 * sm, 58, -48 - 5 * sm)
            cc.drawPath(m, skia.Paint(Color=RIM, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6, StrokeCap=skia.Paint.kRound_Cap))
    rig.later(c, face)
    c.restore()
    def orn(cc):
        for k in range(7):
            a = math.radians(-160 + k * 22); dot(cc, 6 + 31 * math.cos(a), -148 + 24 * math.sin(a), 5, CYAN if k % 3 == 0 else GOLD)
        for k in range(5): dot(cc, -32 + k * 17, 2, 4.4, AMBER)
    rig.later(c, orn)
    c.restore()
    if kind == "vidura":                                                                                       # long robe with a swaying hem
        hs = 10 * math.sin(t * 1.3) + trail * 0.5
        rig.add(c, P((-44, -16), (44, -16), (62 - hs, 300), (-60 - hs, 300))); rig.add(c, P((10 - hs, 296), (70 - hs, 296), (84 - hs, 314), (10 - hs, 314)))
    else:
        leg("f")
        if kind == "traveller":                                                                               # dhoti follows the thighs
            hf, hb = math.radians(g("hip_f", 0.0)), math.radians(g("hip_b", 0.0))
            kfx, kfy = 10 - 120 * math.sin(hf), 6 + 120 * math.cos(hf); kbx, kby = -8 - 120 * math.sin(hb), 6 + 120 * math.cos(hb)
            sw = 8 * math.sin(t * 5)
            rig.add(c, P((-54, -18), (56, -18), (kfx + 36, kfy), ((kfx + kbx) / 2 + sw, max(kfy, kby) + 34), (kbx - 34, kby)))
        elif kind == "king": rig.add(c, P((-64, -12), (64, -12), (150, 30), (150, 80), (-72, 120)))
    c.save(); c.rotate(tor); arm("f"); c.restore()
    c.restore()

# ------------------------------------------------------------------ camera, layers, film
class View:
    """V(p) -> canvas layer with parallax p. cam = (x, y, zoom, roll)."""
    def __init__(s, c, cam, scale): s.c = c; s.cam = cam; s.scale = scale; s.p = 1.0
    def __call__(s, p=1.0): s.p = p; return s
    def __enter__(s):
        x, y, z, r = s.cam; p = s.p; c = s.c; c.save()
        c.translate(W * s.scale / 2, H * s.scale / 2); c.rotate(r); zz = (z ** p) * s.scale; c.scale(zz, zz)
        c.translate(-(540 + (x - 540) * p), -(960 + (y - 960) * p)); return c
    def __exit__(s, *a): s.c.restore()
class Film:
    def __init__(s, ep):
        s.ep = Path(ep); tl = json.loads((s.ep / "timeline.json").read_text()); s.D = tl["duration"]; s.shots = []
        s.words = {l["id"]: [w["start"] for w in l["words"]] for l in tl["lines"]}; s.ends = {l["id"]: l["end"] for l in tl["lines"]}
    def at(s, line, word=0, lead=0.06): return max(0.0, s.words[line][word] - lead)
    def shot(s, name, t0, draw, keys, tin="cut", shake=(), track=None, flash=None, drift=1.0, amb=None):
        """keys: [(seconds after t0, (x, y, zoom[, roll]), ease)]; tin: 'cut' | ('whip', dx, dy) | 'dip';
        shake: [(abs time, amplitude px, seconds)]; flash: (abs time, rgb); track: fn(t) -> (dx, dy) added to the camera"""
        s.shots.append(dict(name=name, t0=t0, draw=draw, keys=[(t0 + k[0], tuple(k[1]) + ((0.0,) if len(k[1]) == 3 else ()), k[2] if len(k) > 2 else "inout") for k in keys],
                            tin=tin, shake=shake, track=track, flash=flash, drift=drift, amb=amb))
    def index(s, t): return max(i for i, sh in enumerate(s.shots) if sh["t0"] <= t + 1e-6)
    def end(s, i): return s.shots[i + 1]["t0"] if i + 1 < len(s.shots) else s.D
    def cam(s, i, t):
        sh = s.shots[i]; x, y, z, r = kf(t, sh["keys"]); d = sh["drift"] * max(0.0, min(1.0, t / 0.5, (s.D - t) / 0.5))   # no drift at the loop point
        x += 7 * d * nz(t * 0.45, 11) / z; y += 7 * d * nz(t * 0.5, 23) / z; r += 0.22 * d * nz(t * 0.35, 37)
        if sh["track"]: dx, dy = sh["track"](t); x += dx; y += dy
        for (ts, amp, dur) in sh["shake"]:
            if ts <= t < ts + dur:
                e = amp * math.exp(-5 * (t - ts) / dur) / z; x += e * math.sin((t - ts) * 53); y += e * math.cos((t - ts) * 67)
        tin = sh["tin"]
        if isinstance(tin, tuple) and t < sh["t0"] + 0.22:                       # whip in: arrive from the opposite side
            u = 1 - E((t - sh["t0"]) / 0.22, "out"); x -= tin[1] * 900 * u / z; y -= tin[2] * 900 * u / z
        if i + 1 < len(s.shots):
            nx = s.shots[i + 1]; tn = nx["tin"]
            if isinstance(tn, tuple) and t > nx["t0"] - 0.14:                    # whip out: leave toward the next shot
                u = E((t - (nx["t0"] - 0.14)) / 0.14, "in"); x += tn[1] * 700 * u / z; y += tn[2] * 700 * u / z
        return (x, y, z, r)

def make_renderer(film, fps=30, scale=1.0):
    Wp, Hp = int(W * scale), int(H * scale); RS[0] = scale
    yy, xx = np.mgrid[0:Hp, 0:Wp]
    vig = (1 - 0.5 * (((xx - Wp / 2) / (Wp / 2)) ** 2 * 0.55 + ((yy - Hp / 2) / (Hp / 2)) ** 2 * 0.45)).clip(0.5, 1)
    vig = np.repeat((vig * 255).astype(np.uint8)[..., None], 3, 2)
    rng = np.random.default_rng(1); gr = [rng.integers(-5, 6, (Hp, Wp, 1), dtype=np.int16) for _ in range(4)]
    gp = [np.repeat(np.clip(g, 0, 9).astype(np.uint8), 3, 2) for g in gr]; gn = [np.repeat(np.clip(-g, 0, 9).astype(np.uint8), 3, 2) for g in gr]
    surf = skia.Surface(Wp, Hp); dt = 1.0 / fps
    def frame(t, idx=0):
        i = film.index(t); sh = film.shots[i]; cam = film.cam(i, t); c = surf.getCanvas(); c.clear(skia.Color(4, 5, 10))
        sh["draw"](c, t, View(c, cam, scale))
        img = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        img = np.ascontiguousarray(img)
        # camera motion blur from the real camera velocity (inside this shot)
        t2 = min(t + dt, film.end(i) - 1e-4); c2 = film.cam(i, t2) if t2 > t else cam
        vx, vy = -(c2[0] - cam[0]) * cam[2] * scale, -(c2[1] - cam[1]) * cam[2] * scale; L = min(math.hypot(vx, vy) * 0.5, 120 * scale)
        if L >= 5:
            sm = 2 if L > 36 else 1; n = max(3, int(L / sm) | 1); k = np.zeros((n, n), np.float32); h = n // 2; a = math.atan2(vy, vx)
            cv2.line(k, (int(round(h - h * math.cos(a))), int(round(h - h * math.sin(a)))), (int(round(h + h * math.cos(a))), int(round(h + h * math.sin(a)))), 1.0, 1)
            k /= k.sum()
            if sm == 2: img = cv2.resize(cv2.filter2D(cv2.resize(img, (Wp // 2, Hp // 2), interpolation=cv2.INTER_AREA), -1, k), (Wp, Hp), interpolation=cv2.INTER_LINEAR)
            else: img = cv2.filter2D(img, -1, k)
        zr = c2[2] / cam[2] - 1.0
        if abs(zr) > 0.014:                                                      # zoom blur on fast push / pull
            acc = img.astype(np.uint16) * 2
            for f in (0.5, 1.0):
                M = cv2.getRotationMatrix2D((Wp / 2, Hp / 2), 0, 1 + zr * f * 0.8); acc += cv2.warpAffine(img, M, (Wp, Hp), borderMode=cv2.BORDER_REPLICATE)
            img = (acc // 4).astype(np.uint8)
        small = cv2.resize(img, (Wp // 4, Hp // 4), interpolation=cv2.INTER_AREA)
        hi = cv2.GaussianBlur(cv2.subtract(small, (140, 140, 140, 0)), (0, 0), 7 * scale)
        img = cv2.add(img, cv2.resize(hi, (Wp, Hp), interpolation=cv2.INTER_LINEAR))
        fa = 0.0; rgb = (255, 240, 200)
        if sh["flash"] and sh["flash"][0] <= t: fa = max(0.0, 1 - (t - sh["flash"][0]) / 0.22) ** 2 * 0.38; rgb = sh["flash"][1]
        if sh["tin"] == "dip": img = cv2.convertScaleAbs(img, alpha=E((t - sh["t0"]) / 0.3, "out"))
        if fa > 0.01: img = cv2.addWeighted(img, 1.0, np.full_like(img, rgb), fa, 0)
        img = cv2.multiply(img, vig, scale=1 / 255.0); img = cv2.subtract(cv2.add(img, gp[idx % 4]), gn[idx % 4])
        return img
    return frame, Wp, Hp

def sheet(film, times, out, scale=0.5, cols=6, tile_w=270, label=True):
    frame, Wp, Hp = make_renderer(film, 30, scale); th = int(tile_w * H / W); rows = (len(times) + cols - 1) // cols
    S = np.zeros((rows * th, cols * tile_w, 3), np.uint8)
    for n, t in enumerate(times):
        im = cv2.resize(frame(t, n), (tile_w, th), interpolation=cv2.INTER_AREA)
        if label: cv2.putText(im, f"{film.shots[film.index(t)]['name'][:16]} {t:.1f}", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
        S[(n // cols) * th:(n // cols + 1) * th, (n % cols) * tile_w:(n % cols + 1) * tile_w] = im
    cv2.imwrite(str(out), cv2.cvtColor(S, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88]); print("sheet ->", out)

def render(film, out, fps=30, scale=1.0, part=None):
    frame, Wp, Hp = make_renderer(film, fps, scale); N = int(round(film.D * fps)); f0, f1 = 0, N
    if part: i, n = part; f0, f1 = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{Wp}x{Hp}", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(frame(f / fps, f).tobytes())
        if (f - f0) % 300 == 0: print(f"part {part} frame {f}/{f1}", flush=True)
    p.stdin.close(); p.wait()

def check(film, fps=10, scale=0.25):
    """automatic picture check: per shot, share of near-black pixels in the picture area (dead space) and motion energy.
    FAIL lines mean: fill the frame or add movement before anyone watches it."""
    frame, Wp, Hp = make_renderer(film, fps, scale); bad = 0; rows = []
    for i, sh in enumerate(film.shots):
        t0, t1 = sh["t0"], film.end(i); ts = np.arange(t0 + 0.05, t1 - 0.02, 1.0 / fps); prev = None; dark = []; mot = []
        for n, t in enumerate(ts):
            g = cv2.cvtColor(frame(float(t), n), cv2.COLOR_RGB2GRAY)[: int(Hp * 0.74)]
            dark.append(float((g < 22).mean()));
            if prev is not None: mot.append(float(cv2.absdiff(g, prev).mean()))
            prev = g
        d = float(np.mean(dark)); m = float(np.mean(mot)) if mot else 0.0; ok = (d < 0.45 and m > 1.2) or sh["name"] == "card"          # the source card is dimmed on purpose
        bad += not ok; rows.append(dict(shot=sh["name"], t0=round(t0, 2), dur=round(t1 - t0, 2), dark=round(d, 2), motion=round(m, 2), ok=bool(ok)))
        print(f"{'ok  ' if ok else 'FAIL'} {sh['name']:<16} {t0:6.2f}s  {t1 - t0:4.1f}s  dark {d:4.2f}  motion {m:5.2f}")
    print("shots:", len(film.shots), " longest:", max(r["dur"] for r in rows), " failing:", bad); return rows

def cues(film):
    """sound cue sheet straight from the film: one ambience per location, a swish on every whip, a hit on every shake,
    a glint on every flash, plus whatever the film added by hand in film.sfx. Feed the result to tools/sfx.py."""
    C = [dict(t=0.0, sound="bed", gain=0.26, dur=film.D, fade_in=0.4, fade_out=0.6)]; cur = None
    for i, sh in enumerate(film.shots):
        if sh["amb"] and cur and cur["sound"] == sh["amb"]: cur["dur"] = round(film.end(i) - cur["t"], 2)
        elif sh["amb"]: cur = dict(t=round(sh["t0"], 2), sound=sh["amb"], gain=0.36, dur=round(film.end(i) - sh["t0"], 2), fade=0.25); C.append(cur)
        else: cur = None
        if isinstance(sh["tin"], tuple): C.append(dict(t=round(max(0, sh["t0"] - 0.12), 2), sound="swish_soft", gain=0.42, pan=0.3 * sh["tin"][1]))
        for (ts, amp, dur) in sh["shake"]:
            if amp >= 30: C.append(dict(t=round(ts, 2), sound="boom_sub", gain=0.36)); C.append(dict(t=round(ts, 2), sound="drum_low", gain=0.4))
            elif amp >= 12: C.append(dict(t=round(ts, 2), sound="drum_low", gain=round(0.16 + amp / 110, 2)))
        if sh["flash"]: C.append(dict(t=round(sh["flash"][0], 2), sound="glint", gain=0.42)); C.append(dict(t=round(sh["flash"][0], 2), sound="shimmer", gain=0.3))
    return sorted(C + list(getattr(film, "sfx", [])), key=lambda c: c["t"])

def cli(build):
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--fps", type=int, default=30); ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--stills", default=""); ap.add_argument("--out", default=""); ap.add_argument("--part", default=""); ap.add_argument("--check", action="store_true"); ap.add_argument("--cues", action="store_true")
    ap.add_argument("--jobs", type=int, default=2); ap.add_argument("--strip", default="", help="t0,t1: every frame between, to hunt glitches")
    a = ap.parse_args(); film = build(a.ep)
    if a.cues: json.dump(cues(film), open(Path(a.ep) / "sfx_cues.json", "w"), indent=1); print("cues ->", len(cues(film))); return
    if a.check: json.dump(check(film), open(Path(a.ep) / "picture_check.json", "w"), indent=1); return
    if a.strip:
        t0, t1 = map(float, a.strip.split(",")); n = int((t1 - t0) * a.fps); sheet(film, [t0 + k / a.fps for k in range(n)], a.out or "/tmp/strip.jpg", 0.5, 8, 200); return
    if a.stills:
        if a.stills == "auto": ts = [lerp(sh["t0"], film.end(i), u) for i, sh in enumerate(film.shots) for u in (0.12, 0.6)]
        else: ts = [float(x) for x in a.stills.split(",")]
        sheet(film, ts, a.out or "/tmp/sheet.jpg", a.scale if a.scale < 1 else 0.5); return
    out = a.out or str(Path(a.ep) / "picture3.mp4")
    if a.part: i, n = map(int, a.part.split("/")); render(film, out, a.fps, a.scale, (i, n)); return
    parts = [f"{out}.part{i}.mp4" for i in range(a.jobs)]
    ps = [subprocess.Popen([sys.executable, sys.argv[0], a.ep, "--fps", str(a.fps), "--scale", str(a.scale), "--part", f"{i}/{a.jobs}", "--out", parts[i]]) for i in range(a.jobs)]
    if any(p.wait() for p in ps): sys.exit("a render part failed")
    lst = out + ".txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    for p in parts + [lst]: os.remove(p)
    json.dump([{"name": s["name"], "t0": round(s["t0"], 3)} for s in film.shots], open(Path(a.ep) / "shots_v4.json", "w"), indent=1); print("picture ->", out)

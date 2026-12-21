#!/usr/bin/env python3
"""p25_cast.py - the OLD Arjuna and Krishna look (engine3 puppets3.py shadow puppets) rebuilt on the p25 rig (11 Dec 2026).
Dinesh: "old look, new animation". Shapes (profile head, crowns, feather, bun, curls, earring, small sparkle jewels) are the
puppets3.py geometry, copied as path data; the rig (joints, pose keys, hands, cloth / shawl / hair lag, lit rim) is p25's.
Called from p25.human(kind="arjuna" | "krishna"); takes exactly the same pose keys as the other p25 kinds, plus
  shawl (bool), garland (bool, Krishna default on), flute (bool, Krishna default on: tucked in the sash), twinkle (0..1)."""
import math, re
import skia
from well25 import col, P, fill, glow, dot, oval, lerp, INK, RIM

K = 3.3                      # puppets3 head units -> p25 px (head about 1/6.3 of standing height)
HX, HY = 2.0, -62.0          # where the old head group's origin sits in p25 head space (above the neck joint)
LOOKS = {"arjuna": dict(j1=(255, 122, 92), j2=(255, 193, 90)), "krishna": dict(j1=(127, 216, 255), j2=(255, 211, 106))}

def svgpath(d):
    """tiny parser for the absolute M/L/C/Q/Z path data that puppets3 writes"""
    p = skia.Path(); tok = re.findall(r"[MLCQZ]|-?\d*\.?\d+", d); i = 0; cmd = None
    def n(k):
        nonlocal i; v = [float(x) for x in tok[i:i + k]]; i += k; return v
    while i < len(tok):
        if tok[i] in "MLCQZ": cmd = tok[i]; i += 1
        if cmd == "M": p.moveTo(*n(2)); cmd = "L"
        elif cmd == "L": p.lineTo(*n(2))
        elif cmd == "C": p.cubicTo(*n(6))
        elif cmd == "Q": p.quadTo(*n(4))
        elif cmd == "Z": p.close()
    return p

# ---- path data copied from puppets3.figure(...).ink (head group, old head units, origin = head centre)
FACE = ("M-9.00 11.00C-10.43 8.67 -13.03 4.33 -13.60 1.00C-14.17 -2.33 -14.00 -6.17 -12.40 -9.00C-10.80 -11.83 -7.23 -15.07 -4.00 -16.00"
        "C-0.77 -16.93 4.30 -15.77 7.00 -14.60C9.70 -13.43 11.10 -10.57 12.20 -9.00C13.30 -7.43 13.51 -5.74 13.60 -5.20C13.69 -4.66 12.86 -3.96 13.10 -3.60"
        "C13.34 -3.25 18.32 1.60 18.40 1.90C18.48 2.20 15.21 3.47 15.00 3.70C14.79 3.93 15.28 5.06 15.20 5.30C15.12 5.54 14.02 6.47 14.00 6.60"
        "C13.98 6.73 14.93 7.65 14.90 7.90C14.88 8.15 13.73 9.25 13.70 9.60C13.67 9.95 14.83 11.52 14.52 12.12C14.21 12.71 12.84 14.49 11.00 14.70"
        "C9.16 14.91 5.33 13.27 3.50 13.40C1.67 13.53 0.71 15.37 0.00 15.50C-0.71 15.63 -3.50 15.75 -5.00 15.00C-6.50 14.25 -7.57 13.33 -9.00 11.00Z")
EAR = "M-1.50 -2.50C-0.80 -3.08 1.18 -2.50 1.80 -1.50C2.42 -0.50 2.58 2.33 2.20 3.50C1.82 4.67 0.27 5.75 -0.50 5.50C-1.27 5.25 -2.23 3.33 -2.40 2.00C-2.57 0.67 -2.20 -1.92 -1.50 -2.50Z"
HAIR_A = "M-11.00 -9.00C-12.33 -10.17 -16.50 -4.00 -17.00 -1.00C-17.50 2.00 -14.00 9.00 -14.00 9.00C-14.00 9.00 -9.50 9.00 -9.00 6.00C-8.50 3.00 -9.67 -7.83 -11.00 -9.00Z"
CROWN_A = ("M-10.50 -8.00L-9.50 -15.00L-6.00 -21.00L-3.50 -14.50L1.50 -25.00L6.00 -14.50L9.00 -21.00L11.50 -14.00L12.00 -9.00"
           "C12.00 -9.00 4.75 -10.67 1.00 -10.50C-2.75 -10.33 -10.50 -8.00 -10.50 -8.00Z")
CROWN_K = ("M-10.50 -8.50L-9.00 -16.50L-5.50 -13.00L-2.50 -21.50L1.50 -14.50L5.00 -21.00L8.00 -13.50L11.50 -17.00L11.80 -9.50"
           "C11.80 -9.50 5.72 -11.17 2.00 -11.00C-1.72 -10.83 -10.50 -8.50 -10.50 -8.50Z")
VANE = ("M0.00 -2.00C1.53 -2.00 4.00 -5.83 4.60 -8.00C5.20 -10.17 4.37 -13.25 3.60 -15.00C2.83 -16.75 1.20 -18.50 0.00 -18.50"
        "C-1.20 -18.50 -2.83 -16.75 -3.60 -15.00C-4.37 -13.25 -5.20 -10.17 -4.60 -8.00C-4.00 -5.83 -1.53 -2.00 0.00 -2.00Z")
CURLS = ((-12.2, -5.0, 4.6), (-13.6, 1.5, 4.4), (-12.6, 7.5, 4.0), (-9.4, 11.2, 3.6), (-6.0, 12.6, 3.0))
JAW_CUT = skia.Rect(1.0, 7.2, 40.0, 40.0)                         # below the lips: the piece that opens on speech
_CACHE = {}
def _parts():
    if not _CACHE:
        face = svgpath(FACE); jr = skia.Path(); jr.addRect(JAW_CUT)
        _CACHE.update(face_up=skia.Op(face, jr, skia.kDifference_PathOp), jaw=skia.Op(face, jr, skia.kIntersect_PathOp), ear=svgpath(EAR),
                      hair_a=svgpath(HAIR_A), crown_a=svgpath(CROWN_A), crown_k=svgpath(CROWN_K), vane=svgpath(VANE))
    return _CACHE

def jewel(cc, x, y, rgb, tw=0.0, r=1.9):
    """a small bright sparkle point (30-40% of the old p25 dot); tw > 0 makes it twinkle into a star"""
    glow(cc, x, y, r * 1.3, rgb, 0.7, core=False); cc.drawCircle(x, y, r, skia.Paint(Color=col((255, 250, 235)), AntiAlias=True))
    cc.drawCircle(x, y, r * 0.75, skia.Paint(Color=col(rgb), AntiAlias=True))
    if tw > 0.05:
        a = tw; L = 4 + 10 * tw
        for k in range(2):
            cc.save(); cc.translate(x, y); cc.rotate(45 + 90 * k)
            cc.drawPath(P((-L, 0), (0, -L * 0.13), (L, 0), (0, L * 0.13)), skia.Paint(Color=col((255, 248, 225), 255 * a), AntiAlias=True, BlendMode=skia.BlendMode.kPlus)); cc.restore()
def twk(t, i, amt=1.0):
    return amt * max(0.0, math.sin(t * 1.9 + i * 2.37)) ** 10

def cast_human(c, rig, pose, kind, t=0.0, seed=0):
    from p25 import taper, ribbon, chain, blink
    g = pose.get; L = LOOKS[kind]; J1, J2 = L["j1"], L["j2"]; kr = kind == "krishna"; pp = _parts(); tw = g("twinkle", 1.0)
    root = g("root", 0.0); tor = g("torso", 0.0); trail = g("trail", 0.0); fl = g("flutter", 5.0); down = -(root + tor) + trail
    def hand(k):
        rig.add(c, oval(0, 11, 11, 16))
        if k == "fist": rig.add(c, oval(3, 20, 14, 13)); return
        spread = {"open": 15, "reach": 9}.get(k, 5); curl = {"relax": 10, "reach": -4}.get(k, 0)
        for i in range(4):
            c.save(); c.translate(-7.5 + i * 5, 22); c.rotate(-(i - 1.5) * spread + curl); rig.add(c, taper(28 if i in (1, 2) else 22, 6, 3.8)); c.restore()
        c.save(); c.translate(11, 9); c.rotate(-58 if k == "open" else -32); rig.add(c, taper(20, 7, 4.5)); c.restore()
    def arm(sd):
        c.save(); c.translate(8 if sd == "f" else -6, -186); a = g("sh_" + sd, 8.0); c.rotate(a)
        rig.add(c, taper(116, 23, 16)); rig.later(c, lambda cc, i=(0 if sd == "f" else 1): (jewel(cc, -6, 34, J2), jewel(cc, 6, 34, J1, twk(t, 3 + i, tw))))   # armlet
        c.translate(0, 116); b = g("el_" + sd, -12.0); c.rotate(b); rig.add(c, taper(106, 16, 11))
        c.translate(0, 108); w = g("wr_" + sd, 0.0); c.rotate(w); rig.later(c, lambda cc: jewel(cc, 0, -6, J2, r=1.7))              # bangle
        hand(g("hand_" + sd, "relax")); c.restore()
    def leg(sd):
        c.save(); c.translate(10 if sd == "f" else -8, 6); c.rotate(g("hip_" + sd, 0.0))
        rig.add(c, taper(150, 36, 25)); c.translate(0, 150); c.rotate(g("kn_" + sd, 0.0)); rig.add(c, taper(150, 25, 15))
        c.translate(0, 152); c.rotate(g("ft_" + sd, 0.0)); rig.add(c, P((-12, -11), (8, -13), (44, 3), (48, 10), (41, 15), (-12, 15)))
        rig.later(c, lambda cc: jewel(cc, 0, -12, J2, r=1.6)); c.restore()                                                        # anklet
    c.save(); c.rotate(root)
    c.save(); c.rotate(tor); arm("b"); c.restore()
    leg("b")
    c.save(); c.translate(-26, -8); rig.add(c, ribbon(chain(0, 0, down, 6, 28, 0, fl, t, 5.0), 26, 8)); c.restore()                 # sash tail
    c.save(); c.rotate(tor)
    body = skia.Path(); body.moveTo(-31, 14); body.lineTo(33, 14); body.lineTo(28, -40); body.cubicTo(33, -84, 47, -118, 42, -160)
    body.cubicTo(38, -188, 22, -203, 4, -206); body.cubicTo(-16, -206, -33, -196, -35, -174); body.cubicTo(-33, -130, -24, -84, -25, -40); body.close(); rig.add(c, body)
    rig.add(c, oval(2, -190, 30, 17))
    if g("shawl", not kr):                                                                    # uttariya over the back shoulder
        c.save(); c.translate(-24, -192); rig.add(c, ribbon(chain(0, 0, down + 8, 7, 30, 0, fl * 1.2, t + 0.4, 4.2), 34, 10)); c.restore()
    # ---- head: the puppets3 profile, crown and hair
    c.save(); c.translate(4, -204); c.rotate(g("neck", 0.0))
    rig.add(c, P((-9, 8), (10, 8), (11, -26), (-6, -26)))
    hd = -(root + tor + g("neck", 0.0)) + trail
    if kr:                                                                                    # shoulder-length curls that swing
        for k, x0 in enumerate((-40, -30)):
            c.save(); c.translate(x0, -44); rig.add(c, ribbon(chain(0, 0, hd + 4, 4, 13, 0, fl * 1.4, t + 0.3 * k, 5.0), 17, 8)); c.restore()
    else:
        c.save(); c.translate(-40, -70); rig.add(c, ribbon(chain(0, 0, hd + 6, 3, 13, 0, fl * 1.6, t + 0.2, 6.0), 12, 4)); c.restore()   # lock under the bun
    if kr:                                                                                    # peacock feather: thin stem, broad vane, clear eye
        sw = 5 * math.sin(t * 1.7 + 0.5) + 0.35 * trail + 3 * nzs(t)
        c.save(); c.translate(HX, HY); c.scale(K, K); c.translate(-3.0, -18.5); c.rotate(-22 + sw)
        stem = skia.Path(); stem.moveTo(-0.55, 0); stem.lineTo(0.55, 0); stem.lineTo(0.35, -9.5); stem.lineTo(-0.35, -9.5); stem.close(); rig.add(c, stem)
        c.translate(0, -8.0); c.scale(1.25, 1.25); rig.add(c, pp["vane"])
        def feather(cc):
            st = skia.Paint(Color=col((150, 230, 200), 150), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=0.28, StrokeCap=skia.Paint.kRound_Cap)
            for k in range(6):
                y = -3.4 - k * 2.3; w = 2.6 + 1.4 * math.sin(math.pi * (k + 0.6) / 6.5); cc.drawLine(0, y + 0.3, -w, y - 1.6, st); cc.drawLine(0, y + 0.3, w, y - 1.6, st)
            cc.drawLine(0, -2, 0, -16.5, st)
            glow(cc, 0, -11.2, 3.2, (90, 200, 255), 0.55, core=False)
            cc.drawOval(skia.Rect(-3.1, -15.0, 3.1, -7.4), skia.Paint(Color=col((255, 211, 106)), AntiAlias=True))
            cc.drawOval(skia.Rect(-2.15, -13.9, 2.15, -8.5), skia.Paint(Color=col((40, 170, 150)), AntiAlias=True))
            cc.drawOval(skia.Rect(-1.45, -13.0, 1.45, -9.3), skia.Paint(Color=col((50, 110, 255)), AntiAlias=True))
            cc.drawCircle(0, -11.0, 0.7, skia.Paint(Color=col((6, 8, 30)), AntiAlias=True))
        rig.later(c, feather); c.restore()
    c.save(); c.translate(HX, HY); c.scale(K, K)
    if kr:
        for (x, y, r) in CURLS: rig.add(c, oval(x, y, r, r))
    else:
        rig.add(c, oval(-13.5, -7.0, 5.5, 5.5)); rig.add(c, pp["hair_a"])                        # bun + hair at the nape
    rig.add(c, pp["face_up"]); rig.add(c, pp["ear"])
    jaw = g("jaw", 0.0)
    c.save(); c.translate(1.0, 5.2); c.rotate(jaw * 0.75); c.translate(-1.0, -5.2); rig.add(c, pp["jaw"]); c.restore()
    rig.add(c, pp["crown_k"] if kr else pp["crown_a"])
    op = g("eye", 1.0) * (1 - blink(t, seed)); look = g("look", (0, 0)); br = g("brow", 0.0); sm = g("smile", 0.0)
    def face(cc):
        u = 1.0 / K
        if op < 0.15:
            lid = skia.Path(); lid.moveTo(5.4, -2.5); lid.quadTo(8.4, -1.2, 11.5, -2.7)
            cc.drawPath(lid, skia.Paint(Color=RIM, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0 * u, StrokeCap=skia.Paint.kRound_Cap))
        else:
            e = skia.Path(); e.moveTo(5.3, -2.5); e.quadTo(8.4, -2.65 - 2.7 * op, 11.6, -2.85); e.quadTo(8.8, -2.65 + 2.1 * op, 5.3, -2.5)
            cc.drawPath(e, skia.Paint(Color=skia.Color(255, 243, 214), AntiAlias=True))
            cc.save(); cc.clipPath(e, doAntiAlias=True); cc.drawCircle(9.4 + look[0] * 0.16, -2.75 + look[1] * 0.14, 1.15, skia.Paint(Color=INK, AntiAlias=True)); cc.restore()
        b = skia.Path(); b.moveTo(5.2, -5.6 - 0.9 * br); b.quadTo(8.6, -7.3, 11.7, -6.1 + 0.9 * br)
        cc.drawPath(b, skia.Paint(Color=col(J2, 235), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.4 * u, StrokeCap=skia.Paint.kRound_Cap))
        if jaw < 3:
            m = skia.Path(); m.moveTo(11.0, 6.5 - 1.0 * sm); m.quadTo(12.6, 7.2 + 0.3 * sm, 14.6, 6.8)
            cc.drawPath(m, skia.Paint(Color=col(J2, 200), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2 * u, StrokeCap=skia.Paint.kRound_Cap))
        # crown jewels: on the points and along the band
        if kr: pts = [(-9.0, -14.8, J2), (-2.5, -19.2, J1), (5.0, -18.8, J1), (11.3, -15.2, J2)] + [(x, -11.6, J2) for x in (-6.0, -1.0, 4.0, 9.0)]
        else:  pts = [(-6.0, -19.0, J1), (1.5, -22.6, J2), (9.0, -19.0, J1), (1.5, -17.6, J2), (-4.0, -11.4, J1), (6.0, -11.4, J1)]
        cc.save(); cc.scale(u, u)
        for k, (x, y, rgb) in enumerate(pts): jewel(cc, x * K, y * K, rgb, twk(t, k + seed, tw) if k in (1, 2) else 0.0, r=1.8)
        # earring: thin drop with a gold bead
        cc.drawLine(0.2 * K, 4.6 * K, 0.2 * K, 10.0 * K, skia.Paint(Color=col((20, 14, 20)), StrokeWidth=3, AntiAlias=True))
        cc.drawCircle(0.2 * K, 11.1 * K, 2.4 * K * 0.8, skia.Paint(Color=col((10, 9, 16)), AntiAlias=True)); jewel(cc, 0.2 * K, 11.1 * K, J2, twk(t, 7 + seed, tw), r=2.4)
        cc.restore()
    rig.later(c, face)
    c.restore(); c.restore()                                                                  # head scale, neck
    def orn(cc):                                                                              # necklace, waist chain: small points
        for k in range(6):
            u = k / 5; x = lerp(lerp(-6, 6, u), lerp(6, 30, u), u); y = lerp(lerp(-194, -150, u), lerp(-150, -178, u), u)
            jewel(cc, x, y, J1 if k % 2 else J2, twk(t, k * 3 + seed, tw) if k == 3 else 0.0, r=1.9)
        for k in range(5): jewel(cc, -20 + k * 11, -4 + 1.5 * math.sin(k), J2 if k % 2 else J1, twk(t, 11 + k + seed, tw) if k == 2 else 0.0, r=1.7)
    rig.later(c, orn)
    if kr and g("garland", True):                                                             # vanamala: long bead loop that hangs and lags
        gp = chain(26, -170, -(root + tor) * 0.7 + 4 + trail * 0.4, 9, 20, -1.6, 2.5, t, 2.2, 0.5)
        rig.add(c, ribbon(gp, 7, 9))
        rig.later(c, lambda cc: [jewel(cc, x, y, (255, 120, 140) if k % 2 else J2, 0.0, r=1.5) for k, (x, y) in enumerate(gp[1::2])])
    if kr and g("flute", True):                                                               # flute tucked in the sash
        c.save(); c.translate(-14, -30); c.rotate(-28); rig.add(c, P((-3.5, -52), (3.5, -52), (3.5, 52), (-3.5, 52))); rig.later(c, lambda cc: [jewel(cc, 0, y, J2, r=1.3) for y in (-42, 42)]); c.restore()
    c.restore()                                                                               # torso
    leg("f")
    hf, hb = math.radians(g("hip_f", 0.0)), math.radians(g("hip_b", 0.0))
    kfx, kfy = 10 - 120 * math.sin(hf), 6 + 120 * math.cos(hf); kbx, kby = -8 - 120 * math.sin(hb), 6 + 120 * math.cos(hb); sw2 = 6 * math.sin(t * 5)
    rig.add(c, P((-36, -20), (38, -20), (kfx + 24, kfy), ((kfx + kbx) / 2 + sw2, max(kfy, kby) + 26), (kbx - 22, kby)))         # dhoti over the thighs
    c.save(); c.rotate(tor); arm("f"); c.restore()
    c.restore()

def nzs(t):
    return math.sin(t * 0.73) * math.sin(t * 1.31 + 1.0)

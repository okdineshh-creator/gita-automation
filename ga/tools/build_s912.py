#!/usr/bin/env python3
"""s912 - "His mother told him the truth before the war. Only to save his enemies." (Kunti and Karna, Udyoga Parva) on the kit.
New here: Karna at his river prayer to the sun, the woman's shadow on the water, the basket on the night river, the empty throne,
five lamps for five sons. Krishna speaks only the verse; Kunti's offer is paraphrased from the epic.
run:  .venv/bin/python tools/build_s912.py episodes/s912 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s908 import lying_pose
from build_s903 import contact

KR = SUNG                                                       # Karna: the sun's gold
KU = (220, 200, 255)                                           # Kunti: pale violet
DR = (255, 90, 70)                                             # Duryodhana
PAN = ((200, 220, 255), (255, 150, 110), (255, 206, 120), (170, 255, 190), (150, 220, 255))
def karna_pray(t, up=1.0):
    return dict(torso=-4, neck=lerp(0, -14, up) + 1.0 * math.sin(t * 0.8), sh_f=lerp(-20, -160, up), el_f=lerp(-40, -20, up), hand_f="open", sh_b=lerp(-10, -150, up), el_b=lerp(-30, -30, up),
                hand_b="open", hip_f=-6, kn_f=4, hip_b=6, kn_b=4, eye=lerp(1.0, 0.3, up), brow=-0.2, look=(4, -4))
def kunti(cc, x, s, t, flip=-1.0, reach=0.0, dy=0.0, a_rim=KU):
    p = dict(torso=4, neck=8 + 1.0 * math.sin(t * 0.9), eye=0.7, brow=0.3, look=(3, 0), hip_f=-6, hip_b=6, sh_f=lerp(-10, -70, reach), el_f=lerp(-40, -10, reach), hand_f="open", sh_b=-10, el_b=-60)
    return woman(cc, p, x, s, t, flip, a_rim, dy=dy)
def basket(cc, x, y, s, t, a=1.0, glow_a=1.0):
    bob = 6 * s * math.sin(t * 1.6); y = y + bob
    pth = skia.Path(); pth.moveTo(x - 90 * s, y - 20 * s); pth.quadTo(x, y + 70 * s, x + 90 * s, y - 20 * s); pth.close()
    cc.drawPath(pth, skia.Paint(Color=col((20, 14, 10), 255 * a), AntiAlias=True)); cc.drawPath(pth, stroke((255, 214, 160), 200 * a, 3))
    for k in range(5): cc.drawLine(x - 70 * s + 35 * k * s, y - 14 * s, x - 60 * s + 30 * k * s, y + 30 * s, stroke((255, 214, 160), 90 * a, 2))
    halo(cc, x, y - 30 * s, 140 * s, SUNG, 0.6 * glow_a * a); glow(cc, x, y - 26 * s, 8 * s, (255, 250, 220), glow_a * a)
def throne(cc, x, y, s, a=1.0, lit=1.0):
    ink = skia.Paint(Color=col((16, 10, 14), 255 * a), AntiAlias=True)
    cc.drawPath(P((x - 120 * s, y), (x - 120 * s, y - 420 * s), (x - 60 * s, y - 480 * s), (x + 60 * s, y - 480 * s), (x + 120 * s, y - 420 * s), (x + 120 * s, y)), ink)
    cc.drawRect(skia.Rect.MakeLTRB(x - 170 * s, y - 200 * s, x + 170 * s, y - 150 * s), ink)
    for pth in (P((x - 120 * s, y), (x - 120 * s, y - 420 * s), (x - 60 * s, y - 480 * s), (x + 60 * s, y - 480 * s), (x + 120 * s, y - 420 * s), (x + 120 * s, y)),):
        cc.drawPath(pth, stroke(GOLD, 220 * a * lit, 4))
    halo(cc, x, y - 300 * s, 400 * s, GOLD, 0.45 * a * lit); glow(cc, x, y - 470 * s, 6 * s, (255, 250, 220), a * lit)
def lamps(cc, xs, y, t, lit, rgb):
    for k, x in enumerate(xs):
        diya(cc, x, y, 1.7, t, lit[k], k); halo(cc, x, y - 40, 120, rgb[k], 0.35 * lit[k])

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    KX, KS = 640, 1.7

    # ---- l01  His mother told him the truth before the war. / Only to save his enemies.
    t_mo = at("l01", 1); t_tr = at("l01", 5); T1b = at("l01", 9); t_en = at("l01", 13); T2 = at("l02")
    def hook(c, t, V):
        riverbank(c, t, V, wind=0.6, fg=False)
        with V(0.5) as cc: sun_disc(cc, 780, 1050, 110, t, 0.9, SUNG)
        with V(1.0) as cc:
            hero(cc, karna_pray(t, 1.0), KX, FL - 312 * KS + 80, KS, t, 1.0, KR)
            kunti(cc, 180, 1.3, t, 1.0, ramp(t, t_tr - 0.3, 0.6) if t >= 0 else 0.0)
            if t > t_tr - 0.1: halo(cc, 260, FL - 600, 300, KU, 0.4 * ramp(t, t_tr, 0.4))
        with V(1.3) as cc: ash_drift(cc, t, 12, (255, 220, 170), 0.3, 7, 0.4, 0, 1920, 1.0)
    k0 = (500, 1000, 0.95)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_tr, (460, 980, 1.05), "inout"), (T1b, (460, 980, 1.08), "lin")], track=sway, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_tr, "chime_cloud", 0.4); sfx(T1b - 0.35, "riser", 0.3, dur=0.35)
    def enemies(c, t, V):
        battlefield(c, t, V, sag=0.6); cover(c, V, (40, 0, 0), 0.3 * ramp(t, t_en, 0.3))
        with V(1.0) as cc:
            for k, x in enumerate((140, 340, 540, 740, 940)):
                u = ramp(t, T1b + 0.1 * k, 0.4, "back"); s = 1.2
                p = dict(torso=-2, neck=-4, sh_f=-30, el_f=-30, hand_f="fist", hip_f=-10, kn_f=8, hip_b=10, kn_b=6, eye=1.0, brow=0.7, look=(0, 0))
                hero(cc, p, x, FL - 312 * s + (1 - u) * 600, s, t, 1.0 if x < 540 else -1.0, PAN[k])
            if t > t_en: halo(cc, 540, FL - 500, 700, (255, 60, 50), 0.4 * pulse(t, t_en, 0.05, 0.7))
    F.shot("1b enemies", T1b, enemies, keys(T1b, (T1b, (540, 1150, 0.9)), *punch(t_en, 1.05, 540, 1050), (T2, (540, 1050, 1.08), "lin")), shake=[(t_en, 28, 0.45)], tin="cut", amb="amb_battlefield")
    for k in range(5): sfx(T1b + 0.1 * k, "sit_thump", 0.3)
    sfx(t_en, "drum_low", 0.55); sfx(t_en, "boom_sub", 0.4)

    # ---- l02  Karna was praying by the river / when a woman's shadow fell on the water.
    t_pr = at("l02", 2); t_sh = at("l02", 9); t_wa = at("l02", 13); T3 = at("l03")
    def praying(c, t, V):
        riverbank(c, t, V, wind=0.5, fg=False)
        with V(0.5) as cc: sun_disc(cc, 780, 1050, 110, t, 0.9, SUNG)
        with V(1.0) as cc:
            hero(cc, karna_pray(t, ramp(t, T2, 0.8)), KX, FL - 312 * KS + 80, KS, t, 1.0, KR)
            u = ramp(t, t_sh - 0.2, max(0.5, t_wa - t_sh)); sx = lerp(-400, 380, u)
            cc.drawOval(skia.Rect.MakeLTRB(sx - 260, FL - 30, sx + 260, FL + 70), skia.Paint(Color=col((4, 2, 10), 200 * min(1, u * 3)), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    F.shot("2 praying", T2, praying, keys(T2, (T2, (620, 880, 1.0)), (t_sh, (560, 1200, 1.1), "inout"), (T3, (520, 1300, 1.15), "inout")), tin="dip", amb="amb_forest")
    sfx(t_pr, "bell_soft", 0.35); sfx(t_sh, "whoosh_deep", 0.35)

    # ---- l03  Kunti. The mother of the Pandavas.
    t_ku = at("l03", 0); t_pa = at("l03", 5); T4 = at("l04")
    def kuntishot(c, t, V):
        riverbank(c, t, V, wind=0.5, fg=False)
        with V(1.0) as cc:
            kunti(cc, 540, 1.9, t, 1.0, 0.0); halo(cc, 540, FL - 900, 400, KU, 0.45 * ramp(t, t_ku, 0.4))
            if t > t_pa:
                for k in range(5): glow(cc, 300 + 120 * k, 560, 8, PAN[k], ramp(t, t_pa + 0.08 * k, 0.3)); halo(cc, 300 + 120 * k, 560, 70, PAN[k], 0.5 * ramp(t, t_pa + 0.08 * k, 0.3))
    F.shot("3 kunti", T3, kuntishot, keys(T3, (T3, (540, 850, 1.3)), *punch(t_ku + 0.1, 1.2, 540, 800), (T4, (540, 780, 1.05), "inout")), shake=[(t_ku + 0.1, 16, 0.3)], tin="cut", amb="amb_palace")
    sfx(t_ku, "drum_low", 0.45); sfx(t_pa, "chime_cloud", 0.35)

    # ---- l04  She told him what she had hidden all his life.
    t_hid = at("l04", 6); t_life = at("l04", 9); T5 = at("l05")
    def hidden(c, t, V):
        riverbank(c, t, V, wind=0.4, storm=0.3, fg=False)
        with V(1.0) as cc:
            hero(cc, karna_pray(t, 0.0), 760, FL - 312 * 1.6 + 80, 1.6, t, -1.0, KR)
            kunti(cc, 330, 1.5, t, 1.0, ramp(t, T4, 0.6))
            hx, hy = 520, FL - 600; u = ramp(t, t_hid, 0.6); halo(cc, hx, hy, 300 * u, SUNG, 0.6 * u); glow(cc, hx, hy, 10 * u, (255, 250, 220), u)
    F.shot("4 hidden", T4, hidden, keys(T4, (T4, (560, 1000, 1.0)), (t_hid, (540, 950, 1.1), "inout"), (T5, (540, 940, 1.15), "lin")), tin="dip", amb="amb_night")
    sfx(t_hid, "shimmer", 0.4); sfx(t_life, "bell_soft", 0.3)

    # ---- l05  He was her first son. / Born before her marriage. / Set afloat in a basket.
    t_first = at("l05", 3); T5b = at("l05", 5); t_set = at("l05", 9); t_bas = at("l05", 13); T6 = at("l06")
    def firstson(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 8, 24)), (1, (40, 24, 36))], y0=0, y1=1920)
        with V(1.0) as cc:
            p = dict(torso=10, neck=26, eye=0.4, brow=0.3, look=(3, 3), hip_f=-6, hip_b=6, sh_f=30, el_f=-110, hand_f="open", sh_b=20, el_b=-100)
            woman(cc, p, 540, 1.7, t, 1.0, KU)
            halo(cc, 600, FL - 680, 260, SUNG, 0.7 * ramp(t, t_first - 0.2, 0.4)); glow(cc, 600, FL - 680, 12, (255, 250, 220), ramp(t, t_first - 0.2, 0.4))
    F.shot("5 first son", T5, firstson, keys(T5, (T5, (560, 900, 1.15)), *punch(t_first, 1.25, 590, 820), (T5b, (590, 820, 1.3), "lin")), tin="dip", amb="amb_palace")
    sfx(t_first, "chime_cloud", 0.45)
    def afloat(c, t, V):
        riverbank(c, t, V, wind=0.4, storm=0.8, fg=False)
        with V(1.0) as cc:
            u = ramp(t, t_set - 0.3, max(1.0, T6 - t_set + 0.3), "lin"); basket(cc, lerp(300, 900, u), 1380, 1.8, t, 1.0, 0.8)
    F.shot("5b afloat", T5b, afloat, keys(T5b, (T5b, (420, 1300, 1.7)), (t_bas, (700, 1320, 1.75), "inout"), (T6, (820, 1320, 1.75), "lin")), tin="dip", amb="amb_night")
    sfx(t_set, "swish_soft", 0.35); sfx(t_bas, "bell_soft", 0.3)

    # ---- l06  The Pandavas were his brothers. / Come home, she said, and be king.
    t_bro = at("l06", 4); T6b = at("l06", 5); t_king = at("l06", 11); T7 = at("l07")
    def brothers(c, t, V):
        riverbank(c, t, V, wind=0.4, fg=False)
        with V(1.0) as cc:
            hero(cc, karna_pray(t, 0.0), 540, FL - 312 * 1.3 + 60, 1.3, t, 1.0, KR)
            for k, x in enumerate((120, 260, 820, 960, 1100)):
                u = ramp(t, t_bro - 0.4 + 0.08 * k, 0.4); halo(cc, x, FL - 400, 160, PAN[k], 0.4 * u)
                silhouette(cc, dict(torso=0, neck=4, hip_f=-6, hip_b=6), x, FL - 312 * 1.0 + 30, 1.0, t, "warrior", 1.0 if x < 540 else -1.0, col((10, 8, 12), 255 * u), 0)
    F.shot("6 brothers", T6, brothers, keys(T6, (T6, (540, 1100, 1.1)), (t_bro, (540, 1150, 0.9), "inout"), (T6b, (540, 1150, 0.92), "lin")), tin="cut", amb="amb_forest")
    sfx(t_bro, "chime_cloud", 0.35)
    def king(c, t, V):
        riverbank(c, t, V, wind=0.4, fg=False)
        with V(1.0) as cc:
            kunti(cc, 300, 1.6, t, 1.0, ramp(t, T6b, 0.6)); hero(cc, karna_pray(t, 0.0), 800, FL - 312 * 1.6 + 80, 1.6, t, -1.0, KR)
            u = ramp(t, t_king - 0.2, 0.5); cx, cy = 790, FL - 312 * 1.6 - 380
            cc.drawPath(P((cx - 70, cy), (cx - 70, cy - 60), (cx - 35, cy - 25), (cx, cy - 80), (cx + 35, cy - 25), (cx + 70, cy - 60), (cx + 70, cy)), stroke(GOLD, 255 * u, 5)); halo(cc, cx, cy - 30, 200, GOLD, 0.6 * u)
    F.shot("6b king", T6b, king, keys(T6b, (T6b, (520, 1000, 1.0)), *punch(t_king, 1.2, 760, 800), (T7, (760, 800, 1.25), "lin")), tin=("whip", 1, 0), amb="amb_palace")
    sfx(t_king, "shimmer", 0.5); sfx(t_king, "drum_low", 0.35)

    # ---- l07  He could have had the throne. / He said no.
    t_thr = at("l07", 5); T7b = at("l07", 6); t_no = at("l07", 8); T8 = at("l08")
    def thronesh(c, t, V):
        room(c, t, V, gold=0.6)
        with V(1.0) as cc: throne(cc, 540, FL, 1.4, 1.0, 1.0 - 0.8 * ramp(t, t_no, 0.25))
    F.shot("7 throne", T7, thronesh, keys(T7, (T7, (540, 1100, 0.95)), (t_thr, (540, 1000, 1.1), "inout"), (T7b, (540, 990, 1.12), "lin")), tin="dip", amb="amb_palace")
    sfx(t_thr, "bloom_pad", 0.35)
    def saidno(c, t, V):
        riverbank(c, t, V, wind=0.6, storm=0.5, fg=False)
        with V(1.0) as cc:
            p = karna_pray(t, 0.0); p.update(brow=0.8, look=(-5, 0), eye=1.0, hand_f="fist"); hero(cc, p, 600, FL - 312 * 1.9 + 80, 1.9, t, -1.0, KR)
    HN = ashw(karna_pray(0, 0.0), 600, FL - 312 * 1.9 + 80, 1.9, -1, "head")
    F.shot("7b no", T7b, saidno, keys(T7b, (T7b, camfor(HN[0], HN[1], 540, 800, 1.2)), *punch(t_no, 1.5, HN[0], HN[1] + 60), (T8, (HN[0], HN[1] + 60, 1.55), "lin")), shake=[(t_no, 30, 0.45)], tin="cut", amb="amb_night")
    sfx(t_no, "drum_low", 0.6); sfx(t_no, "boom_sub", 0.45)

    # ---- l08  Duryodhana had stood by him when nobody else did.
    t_du = at("l08", 0); t_stood = at("l08", 2); t_nob = at("l08", 6); T9 = at("l09")
    def loyal(c, t, V):
        camp(c, t, V)
        with V(1.0) as cc:
            p = dict(torso=-2, neck=-4, sh_f=-30, el_f=-30, hand_f="fist", hip_f=-10, kn_f=8, hip_b=10, kn_b=6, eye=1.0, brow=0.4, look=(4, 0))
            hero(cc, p, 640, FL - 312 * 1.6, 1.6, t, -1.0, KR)
            q = dict(p); q.update(look=(4, -1), smile=0.3); ik(q, "f", 260 * ramp(t, t_stood - 0.2, 0.5), -260)
            hero(cc, q, 360, FL - 312 * 1.6, 1.6, t, 1.0, DR)
            if t > t_nob: cover(c, V, (4, 4, 10), 0.0)
    F.shot("8 loyal", T8, loyal, keys(T8, (T8, (500, 1000, 1.1)), (t_stood, (500, 950, 1.0), "inout"), (T9, (500, 940, 1.02), "lin")), tin="dip", amb="amb_night")
    sfx(t_du, "drum_low", 0.35); sfx(t_stood, "hand_clench", 0.4)

    # ---- l09  But he gave her one gift.
    t_gift = at("l09", 5); T10 = at("l10")
    def gift(c, t, V):
        riverbank(c, t, V, wind=0.4, fg=False)
        with V(1.0) as cc:
            kunti(cc, 330, 1.5, t, 1.0, 0.6); p = karna_pray(t, 0.0); ik(p, "f", 200, -200); hero(cc, p, 760, FL - 312 * 1.5 + 80, 1.5, t, -1.0, KR)
            u = ramp(t, t_gift - 0.2, 0.4); halo(cc, 545, FL - 560, 260, GOLD, 0.7 * u); glow(cc, 545, FL - 560, 12, (255, 250, 220), u)
    F.shot("9 gift", T9, gift, keys(T9, (T9, (540, 1000, 1.0)), *punch(t_gift, 1.3, 545, 950), (T10, (545, 950, 1.35), "lin")), tin="cut", amb="amb_palace")
    sfx(t_gift, "chime_cloud", 0.5)

    # ---- l10  He would not kill four of her sons. / Only Arjuna. / Either way, she would still have five.
    t_four = at("l10", 4); T10b = at("l10", 8); t_arj = at("l10", 9); t_five = at("l10", 16); T11 = at("l11")
    XS = (180, 360, 540, 720, 900)
    def four(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (10, 8, 20)), (1, (30, 18, 26))], y0=0, y1=1920)
        with V(1.0) as cc:
            lit = [ramp(t, t_four - 0.3 + 0.12 * k, 0.3) if k != 2 else 0.0 for k in range(5)]
            lamps(cc, XS, 1100, t, lit, PAN)
            if t > T10b: halo(cc, XS[2], 1060, 260, (255, 60, 50), 0.6 * ramp(t, t_arj - 0.2, 0.3)); glow(cc, XS[2], 1060, 10, (255, 120, 90), ramp(t, t_arj - 0.2, 0.3))
            if t > T10b + 0.6:
                u = ramp(t, t_five - 0.6, 0.6); lamps(cc, (XS[2],), 1300, t, [u], [KR])
    F.shot("10 four", T10, four, keys(T10, (T10, (540, 1150, 1.2)), (t_four, (540, 1150, 1.12), "inout"), *punch(t_arj, 1.2, 540, 1080), (t_five - 0.6, (540, 1200, 1.1), "inout"), (T11, (540, 1210, 1.08), "lin")),
           shake=[(t_arj, 22, 0.4)], tin="dip", amb="amb_night")
    for k in range(4): sfx(t_four - 0.3 + 0.12 * k, "bell_soft", 0.25)
    sfx(t_arj, "drum_low", 0.5); sfx(t_five, "chime_cloud", 0.45)

    # ---- l11  He kept that promise. / And he lost everything.
    t_kept = at("l11", 3); t_lost = at("l11", 6); t_ev = at("l11", 7); T12 = at("l12")
    def lost(c, t, V):
        battlefield(c, t, V, sag=0.9); cover(c, V, (20, 4, 8), 0.4 * ramp(t, t_lost, 0.5))
        with V(0.5) as cc: sun_disc(cc, 540, lerp(900, 1350, ramp(t, t_lost - 0.3, 1.2)), 110, t, 0.8, SUNG, 0.5)
        with V(1.0) as cc:
            wheel(cc, 300, FL - 180, 200, t, 0.0, True, KR, ang=20)
            if t < t_lost: hero(cc, karna_pray(t, 0.0), 700, FL - 312 * 1.5, 1.5, t, -1.0, KR)
            else: hero(cc, lying_pose(t, 0.7, 0.0), 680, FL - 30 * 1.5, 1.5, t, -1.0, KR)
    F.shot("11 lost", T11, lost, keys(T11, (T11, (560, 1050, 1.0)), *punch(t_lost, 1.15, 620, 1250), (T12, (620, 1250, 1.2), "lin")), shake=[(t_lost, 28, 0.45)], flash=(t_lost, (255, 220, 200)), tin="dip", amb="amb_battlefield")
    sfx(t_kept, "bell_soft", 0.35); sfx(t_lost, "boom_sub", 0.55); sfx(t_ev, "wind_gust", 0.4)

    # ---- l12  Krishna says: your right is to the action, never to its fruits.
    t_act = at("l12", 7); t_fr = at("l12", 11); T13 = at("l13"); KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_act - 0.2, 0.6); halo(cc, KRX - 220, 860, 300, SUNG, 0.5 * g); halo(cc, KRX + 260, 900, 300, (200, 210, 255), 0.4 * ramp(t, t_fr - 0.2, 0.5))
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.3, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("12 krishna", T12, krishna, keys(T12, (T12, (600, 900, 1.15)), (t_act, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_act, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (520, 1050, 0.9)), (D - 1.0, (505, 1010, 0.94), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_forest")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

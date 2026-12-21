#!/usr/bin/env python3
"""s033 "Only ₹500 for the envelope" re-edit on the p25 kit (spec docs/SPEC_s033_p25.md, 11 Dec 2026).
Script, voice, timeline and captions are the approved ones in episodes/s033; ONLY the picture and sound cues are new.
Cast = the old puppets3 look (p25 human kinds "arjuna" / "krishna"); sets and props live in tools/p25_sets.py.
Lesson (Gita 9.26): an offering is measured by its devotion, not its price. Idea-object: the leaf of light (emerald-lime).
run:  .venv/bin/python tools/build_s033_p25.py episodes/s033 [--fps 60 --out episodes/s033/picture_p25.mp4] [--stills ..] [--check] [--cues]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from p25 import *
from p25_sets import *

def fig(cc, kind, pose, x, floor, s, t, flip=1.0, seed=3, light=(4, -3), rim=(255, 214, 160), rw=4.4):
    puppet(cc, kind, pose, x, floor - 312 * s, s, t, seed, flip, rim, rw, light)
def jw(pose, x, floor, s, flip=1.0, what="hand_f", along=20.0):
    return at_world(x, floor - 312 * s, s, flip, joint(pose, what, along))
def tflip(u):
    """a shadow-puppet turn: narrows, flips, widens (never a 1-px sliver)"""
    c = math.cos(math.pi * min(1.0, max(0.0, u))); return math.copysign(max(0.4, abs(c)), c if c != 0 else -1)
A0 = dict(hip_f=-5, hip_b=6, sh_b=12, el_b=-22, flutter=5)
def A(**k): d = dict(A0); d.update(k); return d

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    VERSE = [(w, w + 0.24) for l in ("l04", "l05") for w in F.words[l]]
    def jawk(t): return 9.0 * abs(math.sin(t * 9.5)) if any(a <= t < b for a, b in VERSE) else 0.0      # Krishna speaks only the verse lines

    # ---- 1  l01 "Only five hundred rupees?"  hook: his open palm + the leaf, face above it
    t_five, t_hund = at("l01", 1), at("l01", 2); t_sk = at("l01", 6)
    def hook_pose(t):
        u = E((t + 0.9) / 1.8)
        return A(sh_f=lerp(14, -34, u), el_f=lerp(-34, -74, u), hand_f="open", brow=-0.85, look=(4, 6), neck=9, smile=-0.3)
    HX, HF, HS = 380, 1500, 1.3
    def hook(c, t, V):
        wedding_hall(c, t, V, door=0.55)
        with V(1.0) as cc:
            p = hook_pose(t); fig(cc, "arjuna", p, HX, HF, HS, t); hx, hy = jw(p, HX, HF, HS)
            fl = 1 - 0.55 * pulse(t, t_five, 0.04, 0.16) - 0.55 * pulse(t, t_hund, 0.04, 0.16) + 0.08 * math.sin(t * 23)
            leaf(cc, hx + 4, hy - 34, 0.95, t, glo=fl)
        hall_fg(c, t, V)
    hp = hook_pose(1.0); h0 = jw(hp, HX, HF, HS, along=0); hd = jw(hp, HX, HF, HS, what="head")
    CX, CY = (h0[0] + hd[0]) / 2 + 20, (h0[1] + hd[1]) / 2 + 30
    F.shot("1 hook palm", 0, hook, [(0, (CX, CY + 20, 2.6)), (t_sk, (CX + 10, CY, 2.85), "lin")], amb="amb_palace")
    sfx(0.02, "shimmer", 0.3); sfx(t_five, "glint", 0.28); sfx(t_hund, "glint", 0.28)

    # ---- 2  l01 "So you skipped the wedding?"  fist snaps shut, light cut to a slit, he turns away (left)
    t2 = at("l02")
    def skipped(c, t, V):
        wedding_hall(c, t, V, door=0.95)
        def draw(cc, tt):
            s = ramp(tt, t_sk + 0.06, 0.09, "out"); turn = ramp(tt, t_sk + 0.28, 0.32)
            p = A(sh_f=lerp(-34, -10, s), el_f=lerp(-74, -100, s), hand_f="fist" if s > 0.5 else "open", brow=lerp(-0.85, 0.3, s), look=(4, 6) if turn < 0.5 else (6, 2),
                  neck=lerp(9, 16, turn), torso=8 * turn, trail=-10 * turn)
            fl = tflip(turn)
            fig(cc, "arjuna", p, 430, 1500, 1.25, tt, fl); hx, hy = jw(p, 430, 1500, 1.25, fl, along=12)
            if s < 0.5: leaf(cc, hx, hy - 30, 0.9, tt, glo=1 - s)
            else:
                a = max(0.0, 1 - ramp(tt, t_sk + 0.5, 0.6)); halo(cc, hx, hy - 4, 30, LEAF, 0.6 * a)                 # the light, cut to a slit
                cc.drawLine(hx - 14 * fl, hy - 4, hx + 10 * fl, hy - 6, skia.Paint(Color=col((210, 255, 170), 255 * a), StrokeWidth=3, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
        with V(1.0) as cc:
            if t_sk + 0.02 < t < t_sk + 0.22 or t_sk + 0.36 < t < t_sk + 0.52: smear(cc, draw, t, 3, 1 / 60, 0.3)
            else: draw(cc, t)
        hall_fg(c, t, V)
    F.shot("2 skipped", t_sk, skipped, [(0, (520, 1000, 1.75)), (0.6, (500, 1010, 1.62), "out"), (t2 - t_sk, (470, 1020, 1.5), "inout")], tin=("whip", -1, 0), shake=[(t_sk + 0.12, 16, 0.25)], amb="amb_palace")
    sfx(t_sk + 0.1, "hand_clench", 0.55); sfx(t_sk + 0.3, "cloth_rustle", 0.36)

    # ---- 3  l02 "Your cousins bring a mixer-grinder"  the uncle's huge gold box pops up
    t_mg = at("l02", 4); t3 = at("l02", 5)
    def mixer(c, t, V):
        wedding_hall(c, t, V, door=0.8)
        with V(1.0) as cc:
            pop = ramp(t, t_mg - 0.04, 0.34, "lin"); chest = E(ramp(t, t_mg, 0.4), "back")
            p = dict(sh_f=lerp(10, -52, min(1, pop * 2)), el_f=lerp(-20, -48, min(1, pop * 2)), sh_b=lerp(8, -48, min(1, pop * 2)), el_b=-46, hand_f="open", hand_b="open",
                     torso=-6 - 9 * chest, neck=-6 * chest, eye=1.0, look=(2, -2), smile=0.9 * chest, hip_f=-4, hip_b=6)
            guest(cc, "uncle", p, 470, 1500, t)
            gift(cc, "box", 720, 1360 - 150 * E(pop, "out"), 1.0, t, pop=pop)
        hall_fg(c, t, V)
    F.shot("3 mixer-grinder", t2, mixer, [(0, (560, 1080, 1.15)), (t_mg - t2, (580, 1060, 1.2), "inout"), (t_mg + 0.15 - t2, (600, 1040, 1.42), "out"), (t3 - t2, (600, 1040, 1.36), "inout")],
           shake=[(t_mg + 0.1, 14, 0.3)], amb="amb_palace")
    sfx(t_mg - 0.05, "swish_soft", 0.4); sfx(t_mg + 0.08, "chime_cloud", 0.26)

    # ---- 4  l02 "and a silver set."  the aunt's silver stack fans up piece by piece, last on "set"
    t_set = at("l02", 8); t4 = at("l02", 9)
    PCS = [lerp(t3 + 0.2, t_set, k / 5) for k in range(6)]
    def silver(c, t, V):
        wedding_hall(c, t, V, door=0.8)
        with V(1.0) as cc:
            fill(cc, _table(), col((40, 26, 40))); cc.drawPath(_table(), rim_paint(3, col((255, 214, 160), 200)))
            gift(cc, "silver", 380, 1330, 0.95, t, fan=[ramp(t, x - 0.05, 0.22, "lin") for x in PCS])
            g = ramp(t, t3, 0.5); p = dict(sh_f=lerp(14, -86, g), el_f=lerp(-20, -40, g), hand_f="open", sh_b=-10, el_b=-30, look=(-4, -2), smile=0.6, torso=-4)
            guest(cc, "aunt", p, 700, 1500, t, flip=-1)
        hall_fg(c, t, V)
    F.shot("4 silver set", t3, silver, [(0, (500, 1060, 1.25)), (t_set - t3, (470, 1000, 1.35), "inout"), (t4 - t3, (470, 990, 1.33), "inout")], tin=("whip", 1, 0), shake=[(t_set, 10, 0.2)], amb="amb_palace")
    for x in PCS: sfx(x + 0.1, "glint", 0.2, freq_hz=5200.0)

    # ---- 5  l02 "Yours fits in one hand,"  insert: his hand opens, the leaf tiny beside the gold glow
    t_one = at("l02", 12); t5 = at("l02", 14)
    IP = A(sh_f=-34, el_f=-74); IH = jw(IP, 380, 1500, 1.3, along=0)
    def onehand(c, t, V):
        wedding_hall(c, t, V, door=0.5)
        with V(0.75) as cc: gift(cc, "box", IH[0] + 330, IH[1] + 240, 1.3, t, pop=1.0)
        with V(1.0) as cc:
            o = ramp(t, t_one - 0.05, 0.2, "out"); p = A(sh_f=-34, el_f=-74, hand_f="open" if o > 0.5 else "fist", brow=-0.6, look=(4, 6))
            fig(cc, "arjuna", p, 380, 1500, 1.3, t); hx, hy = jw(p, 380, 1500, 1.3)
            leaf(cc, hx + 2, hy - 30, lerp(0.15, 0.55, o), t, glo=lerp(0.2, 0.7, o))
    F.shot("5 one hand", t4, onehand, [(0, (IH[0] + 60, IH[1] - 20, 2.0)), (t_one + 0.25 - t4, (IH[0] + 70, IH[1] - 30, 3.1), "out"), (t5 - t4, (IH[0] + 70, IH[1] - 30, 3.2), "lin")], amb="amb_palace")
    sfx(t_one, "glint", 0.3)

    # ---- 6  l02 "so you hide it."  among bright gifts: the hand goes behind his back, his light goes out, he shrinks
    t_hide = at("l02", 16); t6 = at("l03")
    def hide(c, t, V):
        wedding_hall(c, t, V, door=0.9)
        with V(1.0) as cc:
            gift(cc, "silver", 160, 1500, 0.8, t); gift(cc, "box", 900, 1500, 0.9, t)
            h = ramp(t, t_hide - 0.1, 0.4); sl = ramp(t, t_hide + 0.1, 0.6)
            p = A(sh_f=lerp(-34, 46, h), el_f=lerp(-74, -40, h), hand_f="fist" if h > 0.4 else "open", torso=10 * sl, neck=lerp(4, 20, sl), brow=-1.0, look=(2, 6), eye=lerp(1, 0.7, sl), smile=-0.4)
            fig(cc, "arjuna", p, 520, 1500, 1.2, t, light=(4, -3)); hx, hy = jw(p, 520, 1500, 1.2)
            leaf(cc, hx, hy - 28, 0.55, t, glo=0.6, a=1 - ramp(t, t_hide - 0.05, 0.25))
    F.shot("6 hide it", t5, hide, [(0, (540, 1080, 1.6)), (t6 - t5, (540, 1060, 1.12), "inout")], amb="amb_palace")
    sfx(t_hide, "cloth_rustle", 0.45); sfx(t_hide + 0.2, "breath_sigh", 0.3)

    # ---- 7  l03 "Now hear what Krishna himself said he accepts."  grove at dusk: feather first, tilt down, his eye opens
    t_kr = at("l03", 3); t_acc = at("l03", 7); t7 = at("l04")
    KX, KF, KS = 700, 1500, 1.3
    def kpose(t, rise=0.0, **k):
        g = math.sin(t * 1.7)
        d = dict(torso=2, neck=3 + 2 * g, sh_f=lerp(12, -58, rise), el_f=lerp(-22, -96, rise), wr_f=-8 * rise, hand_f="open", sh_b=10, el_b=-26, hip_f=-4, hip_b=6, flutter=4, look=(1, 1))
        d.update(k); return d
    def krishna_at(cc, p, t, x=KX, s=KS): fig(cc, "krishna", p, x, KF, s, t, -1, seed=11, light=(4, -3), rim=(255, 226, 170))
    kh = jw(kpose(0), KX, KF, KS, -1, "head")
    def reveal(c, t, V):
        grove(c, t, V)
        with V(1.0) as cc: krishna_at(cc, kpose(t, ramp(t, t_acc, 0.6), eye=ramp(t, t_kr, 0.25), smile=0.3, jaw=jawk(t)), t)
        grove_fg(c, t, V)
    F.shot("7 krishna", t6, reveal, [(0, (kh[0] - 10, kh[1] - 170, 2.5)), (t_kr - t6, (kh[0] - 20, kh[1] + 10, 2.3), "inout"), (t7 - t6, (kh[0] + 10, kh[1] + 160, 1.6), "inout")], tin="dip", amb="amb_forest")
    sfx(t6 + 0.05, "bell_soft", 0.3); sfx(t_kr, "chime_cloud", 0.3); sfx(t_acc, "bloom_pad", 0.26)

    # ---- 8a l04 "Whoever offers me, with devotion,"  Krishna speaks, palm raised; it glows on "devotion"
    t_dev = at("l04", 4); W4 = [at("l04", i) for i in (6, 8, 10, 12)]; t8b = at("l04", 5)
    def offers(c, t, V):
        grove(c, t, V)
        with V(1.0) as cc:
            krishna_at(cc, kpose(t, 1.0, smile=0.5, jaw=jawk(t)), t); hx, hy = jw(kpose(t, 1.0), KX, KF, KS, -1, along=30)
            halo(cc, hx, hy, 90, GOLDW, 0.25 + 0.5 * pulse(t, t_dev, 0.15, 0.7)); sparkle(cc, hx, hy - 20, 60 * pulse(t, t_dev, 0.12, 0.6), (255, 240, 200), 1.0, t * 50)
        grove_fg(c, t, V)
    F.shot("8a with devotion", t7, offers, [(0, (KX - 120, 1020, 1.45)), (t8b - t7, (KX - 140, 960, 1.7), "inout")], amb="amb_forest")
    sfx(t_dev, "shimmer", 0.3)

    # ---- 8b l04 "a leaf, a flower, a fruit, or water"  four small lights land on his palm, each from a new side
    t9 = at("l05"); KH = jw(kpose(0, 1.0), KX, KF, KS, -1, along=30)
    SIDES = [(-520, -80), (60, -620), (520, 40), (-380, 520)]
    def four(c, t, V):
        grove(c, t, V, fire=0.6)
        with V(1.0) as cc:
            krishna_at(cc, kpose(t, 1.0, smile=0.5, jaw=jawk(t), look=(3, -2)), t); hx, hy = jw(kpose(t, 1.0), KX, KF, KS, -1, along=30)
            for k, w in enumerate(W4):
                u = ramp(t, w - 0.42, 0.42, "out")
                if u <= 0: continue
                a = 2 * math.pi * (k / 4 + 0.12 * (t - w)) if t > w else 0
                tx, ty = hx + (28 * math.cos(a + k * 1.57) if t > w else 0), hy - 60 + (18 * math.sin(a + k * 1.57) if t > w else 0)
                sx, sy = hx + SIDES[k][0], hy + SIDES[k][1]; x, y = lerp(sx, tx, u), lerp(sy, ty, u) - 90 * math.sin(math.pi * u) * (1 if k != 1 else 0)
                if u < 1: cc.drawLine(x, y, lerp(x, sx, 0.12), lerp(y, sy, 0.12), skia.Paint(Color=col(GOLDW, 120), StrokeWidth=4, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
                offering(cc, k, x, y, 0.9 + 0.5 * pulse(t, w, 0.06, 0.3), t)
        grove_fg(c, t, V)
    K8 = [(0, (KH[0], KH[1] - 20, 2.0))]
    for k, w in enumerate(W4): K8 += [(w - t8b, K8[-1][1], "lin"), (w - t8b + 0.18, (KH[0] + 6 * k, KH[1] - 30 - 4 * k, 2.27 + 0.25 * k), "out")]
    F.shot("8b four lights", t8b, four, K8 + [(t9 - t8b, (KH[0] + 20, KH[1] - 40, 3.1), "inout")],
           shake=[(w, 10, 0.22) for w in W4], amb="amb_forest")
    for k, w in enumerate(W4): sfx(w, "glint", 0.36, freq_hz=4200.0 + 600 * k); sfx(w, "drum_low", 0.22, freq_hz=96.0 - 6 * k)

    # ---- 9  l05 "that offering, made with devotion by a pure heart,"  Arjuna full, hands forward; chest glow; a still breath
    t_ph = at("l05", 7); t_ac = at("l05", 10); t10 = t_ac - 0.56; t11 = at("l06", 1)
    def pure(c, t, V):
        grove(c, t, V)
        with V(1.0) as cc:
            f = ramp(t, t9 + 0.1, 1.6); st = ramp(t, t_ph + 0.3, 0.4)
            p = A(sh_f=lerp(14, -40, f), el_f=lerp(-20, -56, f), sh_b=lerp(12, -30, f), el_b=lerp(-22, -60, f), hand_f="open", hand_b="open", look=(4, -1), eye=1.0, brow=-0.3,
                  neck=lerp(8, 0, f), flutter=5 * (1 - st), smile=0.3 * f)
            tt = min(t, t_ph + 0.3 + 0.02 * (t - t_ph)) if t > t_ph + 0.3 else t                                  # near-still breath
            fig(cc, "arjuna", p, 360, 1500, 1.3, tt, light=(4, -3)); hx, hy = jw(p, 360, 1500, 1.3); cx, cy = jw(p, 360, 1500, 1.3, what="chest")
            g = ramp(t, t_ph - 0.1, 0.5); halo(cc, cx, cy, 160 * g, (255, 220, 160), 0.7 * g); glow(cc, cx, cy, 10 * g, (255, 240, 200), g)
            leaf(cc, hx, hy - 30, 0.7, tt, glo=0.7 + 0.3 * g)
        grove_fg(c, t, V)
    F.shot("9 pure heart", t9, pure, [(0, (520, 1080, 1.15)), (t_ph + 0.3 - t9, (500, 1040, 1.32), "inout"), (t10 - t9, (500, 1036, 1.34), "lin")], drift=0.6, amb="amb_forest")
    sfx(t_ph, "bloom_pad", 0.3); sfx(t_ph + 0.3, "breath_sigh", 0.22)

    # ---- 10 l05 "I accept."  the two hands: Krishna's palm meets the leaf exactly on "accept"
    AX, AS = 330, 1.3; AP = A(sh_f=-46, el_f=-50, hand_f="open", look=(5, -3), eye=1.0, smile=0.4); AH = jw(AP, AX, 1500, AS); LF = (AH[0] + 6, AH[1] - 30)
    def kp10(t): r = ramp(t, t10, t_ac - t10, "out"); return kpose(t, 1.0, sh_f=lerp(-80, -62, r), el_f=lerp(-30, -14, r), wr_f=lerp(-10, -30, r), smile=0.35 + 0.6 * ramp(t, t_ac + 0.1, 0.4), jaw=jawk(t), look=(-4, 3))
    kl = joint(kp10(t_ac), "hand_f", 28); KX10 = LF[0] + 22 + kl[0] * KS
    KHd = jw(kp10(t_ac), KX10, KF, KS, -1, "head"); C10 = ((LF[0] + KHd[0]) / 2, (LF[1] + KHd[1]) / 2 + 30)
    def accept(c, t, V):
        grove(c, t, V, fire=1.0)
        with V(1.0) as cc:
            fig(cc, "arjuna", AP, AX, 1500, AS, t)
            krishna_at(cc, kp10(t), t, x=KX10)
            fl = pulse(t, t_ac, 0.06, 0.9); leaf(cc, LF[0], LF[1], 0.75 + 0.35 * fl, t, glo=1.0 + 0.55 * fl, spark=fl)
            for i in range(8):
                u = ramp(t, t_ac, 0.9); a = i * 0.785 + t
                if 0 < u < 1: sparkle(cc, LF[0] + 260 * u * math.cos(a), LF[1] + 260 * u * math.sin(a), 22 * (1 - u), (230, 255, 210), 1 - u, t * 80)
        grove_fg(c, t, V)
    F.shot("10 I accept", t10, accept, [(0, (C10[0] - 20, C10[1] + 20, 1.6)), (t_ac - t10, (C10[0], C10[1], 1.8), "in"), (t_ac + 0.08 - t10, (C10[0], C10[1], 2.15), "out"), (t11 - t10, (C10[0], C10[1], 2.05), "inout")],
           shake=[(t_ac, 30, 0.45)], flash=(t_ac, (220, 255, 200)), amb="amb_forest")
    sfx(t_ac, "chime_cloud", 0.4); sfx(t_ac, "bloom_pad", 0.34)

    # ---- 11 l06 "A leaf. Water. No price in that list."  the gifts again: the tags fall away, the gold dims
    t_wat = at("l06", 2); t_np = at("l06", 3); t12 = at("l06", 8)
    def noprice(c, t, V):
        dm = 1 - 0.5 * ramp(t, t_np + 0.1, 0.6); wedding_hall(c, t, V, door=0.7, crowd=dm)
        with V(1.0) as cc:
            d = ramp(t, t_np, 0.9, "in"); gift(cc, "box", 300, 1500, 1.0, t, dim=dm, tags=d, tag_a=1 - ramp(t, t_np + 0.6, 0.4)); gift(cc, "silver", 790, 1500, 0.9, t, dim=dm, tags=d, tag_a=1 - ramp(t, t_np + 0.6, 0.4))
        hall_fg(c, t, V, 0.7)
    F.shot("11 no price", t11, noprice, [(0, (300, 1250, 1.7)), (t_wat - 0.1 - t11, (320, 1250, 1.75), "lin"), (t_wat + 0.2 - t11, (780, 1200, 1.7), "inout"), (t_np - 0.15 - t11, (560, 1220, 1.22), "inout"), (t12 - t11, (550, 1240, 1.15), "lin")],
           tin=("whip", 1, 0), shake=[(t_np + 0.1, 14, 0.3)], amb="amb_palace")
    sfx(t_wat - 0.05, "swish_long", 0.32); sfx(t_np + 0.4, "sit_thump", 0.36); sfx(t_np + 0.5, "sit_thump", 0.3)

    # ---- 12 l06 "Only devotion."  the leaf alone in the glow
    t_dv = at("l06", 9); t13 = at("l07")
    def only(c, t, V):
        glow_void(c, t, V)
        with V(1.0) as cc:
            sw = E(ramp(t, t_dv - 0.1, 0.5), "back"); leaf(cc, 540, 980, 3.6 + 1.2 * sw, t, glo=0.55 + 0.25 * sw, rot=-18, spark=pulse(t, t_dv, 0.08, 0.8))
    F.shot("12 only devotion", t12, only, [(0, (540, 990, 1.0)), (t13 - t12, (540, 980, 1.35), "inout")], amb="amb_cosmic")
    sfx(t_dv, "shimmer", 0.36)

    # ---- 13 l07 "That verse is about offerings to God. I carry it to weddings too."  outside the hall door: he turns toward it
    t_wd = at("l07", 11); t14 = at("l07", 13)
    def outside(c, t, V):
        wedding_hall(c, t, V, outside=True, door=0.75 + 0.25 * ramp(t, t_wd, 0.6))
        with V(1.0) as cc:
            tu = ramp(t, t_wd - 0.05, 0.4); fl = -tflip(tu)
            p = A(sh_f=lerp(8, -26, tu), el_f=lerp(-12, -60, tu), hand_f="open" if tu > 0.5 else "relax", neck=lerp(14, 2, tu), brow=lerp(-0.7, 0.1, tu), look=(3, 3), trail=6 * math.sin(math.pi * tu))
            fig(cc, "arjuna", p, 400, 1500, 1.15, t, fl); hx, hy = jw(p, 400, 1500, 1.15, fl)
            leaf(cc, hx, hy - 26, 0.55, t, glo=0.35 + 0.5 * tu)
    F.shot("13 to weddings", t13, outside, [(0, (430, 1080, 1.2)), (t_wd - t13, (520, 1060, 1.3), "inout"), (t14 - t13, (560, 1040, 1.36), "inout")], tin="dip", amb="amb_night")
    sfx(t_wd, "cloth_rustle", 0.4); sfx(t_wd + 0.2, "glint", 0.26)

    # ---- 14 l07 "Hold your small gift out with both hands."  both hands lift the leaf; it lights his face
    t_bh = at("l07", 19); t15 = at("l07", 21)
    BP = lambda u: A(sh_f=lerp(10, -52, u), el_f=lerp(-30, -62, u), sh_b=lerp(10, -48, u), el_b=lerp(-30, -66, u), hand_f="open", hand_b="open", neck=lerp(10, -2, u), look=(4, lerp(5, -1, u)), smile=0.6 * u, brow=0.2)
    BH = jw(BP(1), 430, 1500, 1.3, what="head")
    def both(c, t, V):
        wedding_hall(c, t, V, outside=True, door=1.0)
        with V(1.0) as cc:
            u = ramp(t, t_bh - 0.1, 0.45, "back"); p = BP(u); fig(cc, "arjuna", p, 430, 1500, 1.3, t); hx, hy = jw(p, 430, 1500, 1.3); hd_ = jw(p, 430, 1500, 1.3, what="head")
            halo(cc, hd_[0] + 20, hd_[1] + 10, 120, LEAF, 0.35 * u); leaf(cc, hx - 6, hy - 34, 0.75, t, glo=0.6 + 0.6 * u)
    F.shot("14 both hands", t14, both, [(0, (BH[0] + 60, BH[1] + 140, 1.6)), (t15 - t14, (BH[0] + 60, BH[1] + 110, 2.0), "inout")], amb="amb_night")
    sfx(t_bh, "shimmer", 0.3)

    # ---- 15 l07 "Walk in, head up."  he walks left to right into the hall; chin lifts; guests turn to look
    t_hu = at("l07", 23); t16 = at("l08", 0, 0.3)
    def wx(t): return lerp(110, 450, (t - t15) / (t16 - t15))
    def walk_in(c, t, V, end=False):
        wedding_hall(c, t, V, door=1.0)
        with V(1.0) as cc:
            tg = ramp(t, t_hu - 0.25, 0.3); fg = tflip(tg)
            guest(cc, "uncle", dict(sh_f=-10, el_f=-30, smile=0.7 * tg, look=(-2, 0)), 1000, 1500, t, flip=fg)
            guest(cc, "aunt", dict(sh_f=-20, el_f=-50, hand_f="open", smile=0.8 * tg), 820, 1500, t, flip=fg)
            ph = (t - t15) * 1.6; w = walk(ph); x = wx(t); u = ramp(t, t_hu - 0.05, 0.35, "back")
            p = A(**w); p.update(sh_f=-46, el_f=-56, sh_b=-42, el_b=-62, hand_f="open", hand_b="open", neck=lerp(10, -10, u), look=(4, lerp(2, -3, u)), smile=0.6 + 0.3 * u, root=-2 - 3 * u)
            fig(cc, "arjuna", p, x, 1500 + walk_bob(ph), 1.2, t); hx, hy = jw(p, x, 1500 + walk_bob(ph), 1.2)
            leaf(cc, hx - 4, hy - 30, 0.7, t, glo=1.0 + 0.3 * u)
        hall_fg(c, t, V)
    F.shot("15 head up", t15, walk_in, [(0, (360, 1040, 1.35)), (t_hu - t15, (520, 1030, 1.35), "lin"), (t_hu + 0.18 - t15, (640, 1010, 1.25), "out"), (t16 - t15, (700, 1020, 1.22), "lin")],
           shake=[(t_hu + 0.12, 12, 0.25)], amb="amb_palace")
    for k in range(4): sfx(t15 + 0.3 + k * 0.62, "footstep_stone", 0.3)
    sfx(t_hu, "swish_soft", 0.4); sfx(t_hu + 0.1, "chime_cloud", 0.3)

    # ---- 16 l08 the verse card over the living, dimmed hall: he gives the leaf; the hands meet on "show up"
    t_nw = at("l08", 8); t_su = at("l08", 14); t_loop = D - 1.4
    UP = lambda r: dict(sh_f=lerp(-10, -58, r), el_f=lerp(-30, -40, r), hand_f="open", smile=0.4 + 0.5 * r, look=(-3, 2))
    def AP16(w, r): p = A(**w); p.update(sh_f=lerp(-46, -60, r), el_f=lerp(-56, -36, r), sh_b=-40, el_b=-60, hand_f="open", hand_b="open", neck=-6, smile=0.8, look=(4, 0)); return p
    CXE = 430; ah = jw(AP16(walk(0, 0), 1), CXE, 1500, 1.2, along=30); G = GUESTS["uncle"]; uj = joint(dict(G["pose"], **UP(1)), "hand_f", 30)
    UX = ah[0] + 10 + uj[0] * G["s"] * G["sx"]
    def card(c, t, V):
        wedding_hall(c, t, V, door=0.9)
        with V(1.0) as cc:
            tn = ramp(t, t_nw - 0.1, 0.4)
            guest(cc, "aunt", dict(sh_f=-20, el_f=-50, hand_f="open", smile=0.8 * tn, look=(-3, 0)), 1190, 1500, t, flip=tflip(tn))
            guest(cc, "cousin", dict(sh_f=-30, el_f=-60, hand_f="open", smile=0.6), 110, 1500, t)
            r = ramp(t, t_su - 0.9, 0.9); guest(cc, "uncle", UP(r), UX, 1500, t, flip=-1)
            k = ramp(t, t16, t_su - 0.6 - t16); amp = 1 - ramp(t, t_su - 1.0, 0.5); ph = t * 1.6; w = walk(ph, amp)
            x = lerp(330, CXE, k); p = AP16(w, r)
            fig(cc, "arjuna", p, x, 1500, 1.2, t); hx, hy = jw(p, x, 1500, 1.2)
            m = pulse(t, t_su, 0.08, 0.9); leaf(cc, hx, hy - 30, 0.7 + 0.2 * m, t, glo=1.0 + 0.8 * m, spark=m)
            for i in range(6): sparkle(cc, 200 + 140 * i, 1100 - 60 * (i % 2), 26 * pulse(t, t_nw + 0.08 * i, 0.1, 0.6), (255, 236, 190), 0.8, t * 40)
        with V(0.0) as cc:
            sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1150)], [skia.Color(6, 4, 16, 235), skia.Color(6, 4, 16, 40)], [0, 1]); cc.drawRect(skia.Rect(-3000, -3000, 4000, 5000), skia.Paint(Shader=sh))
    F.shot("card", t16, card, [(0, (560, 1090, 1.12)), (t_loop - t16, (660, 1060, 0.92), "inout")], tin="dip", drift=0.5, amb="amb_palace")
    sfx(t_nw, "glint", 0.3); sfx(t_su, "chime_cloud", 0.4); sfx(t_su, "bloom_pad", 0.3)

    # ---- 17 loop: the hook again, so the last frame is the first frame
    F.shot("loop", t_loop, lambda c, t, V: hook(c, t - D, V), [(0, (CX - 120, CY + 40, 1.9)), (1.4, (CX, CY + 20, 2.6), "inout")], tin=("whip", 1, 0), amb="amb_palace")
    return F

def _table():
    return P((200, 1330), (560, 1330), (548, 1350), (520, 1350), (510, 1500), (490, 1500), (480, 1350), (280, 1350), (270, 1500), (250, 1500), (240, 1350), (212, 1350))

if __name__ == "__main__": cli(build)

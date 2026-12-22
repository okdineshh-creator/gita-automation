#!/usr/bin/env python3
"""s911 - "Four brothers lay dead by a lake. The fifth could bring back only one." (the Yaksha's questions, Vana Parva) on the kit.
New here: the forest lake (still water, moon in it, mist), the crane on the dead branch that speaks as the voice, brothers lying
at the water's edge, the question marks of light, Dharma's figure in the mist. Krishna is only the verse; nobody's dialogue is invented
beyond the Yaksha's warning and Yudhishthira's famous answer, both paraphrased from the epic.
run:  .venv/bin/python tools/build_s911.py episodes/s911 [--contact] [--cues] [--fps 30 --jobs 2 --out ...]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_s907 import *          # noqa: F401,F403  (forest + s906 props + s905 kit)
from build_s908 import lying_pose
from build_s903 import contact

YR = (200, 220, 255)                                           # Yudhishthira's rim: calm silver-blue
BROS = ((255, 150, 110), (255, 206, 120), (170, 255, 190), (150, 220, 255))   # Bhima, Arjuna, Nakula, Sahadeva
LAKE_Y = 1300
def lake(c, t, V, night=0.5, ripple=0.0, gold=0.0):
    """the forest lake: forest behind, wide still water with the moon in it, reeds, low mist"""
    forest(c, t, V, night=night)
    with V(0.7) as cc:
        fill(cc, P((-900, LAKE_Y), (2000, LAKE_Y), (2000, FL + 10), (-900, FL + 10)), col(mix((40, 60, 80), (12, 20, 40), night)))
        mx = 560; halo(cc, mx, LAKE_Y + 90, 260, mix((255, 240, 200), (200, 220, 255), night), 0.35 + 0.3 * gold)
        for k in range(30):
            x = -600 + (k * 113 + 17 * math.sin(t * 0.7 + k)) % 2200; y = LAKE_Y + 12 + (k % 7) * 26; w = 30 + 50 * h01(k, 5)
            cc.drawLine(x, y, x + w, y, stroke(mix((180, 210, 255), GOLD, gold), 90 + 60 * math.sin(t * 2 + k), 3))
        if ripple > 0:
            for k in range(3):
                r = (t * 160 + k * 120) % 360; cc.drawOval(skia.Rect(mx - r, LAKE_Y + 120 - r * 0.18, mx + r, LAKE_Y + 120 + r * 0.18), stroke((220, 235, 255), 200 * ripple * (1 - r / 360), 3))
        cc.drawLine(-900, LAKE_Y, 2000, LAKE_Y, stroke((200, 220, 255), 90, 3))
    with V(1.0) as cc:
        for k in range(18):
            x = -300 + k * 100 + 40 * h01(k, 7); hh = 120 + 140 * h01(k, 8); b = 14 * math.sin(t * 1.2 + k)
            cc.drawLine(x, FL + 30, x + b, FL - hh, stroke((10, 12, 14), 255, 6))
        for k in range(4):
            fx = (h01(k, 51) * 2000 + t * 30) % 2000 - 400; cc.drawCircle(fx, LAKE_Y + 40, 220, skia.Paint(Color=col((210, 220, 235), 26), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70)))
def crane(cc, x, y, s, t, a=1.0, speak=0.0, rim=(230, 236, 255)):
    """a tall white-rimmed crane on one leg; speak glows its eye and opens the beak"""
    ink = skia.Paint(Color=col((12, 12, 18), 255 * a), AntiAlias=True)
    body = oval(x, y, 70 * s, 40 * s); cc.drawPath(body, ink); cc.drawPath(body, stroke(rim, 200 * a, 3))
    nk = [(x + 50 * s, y - 20 * s), (x + 80 * s, y - 90 * s + 4 * s * math.sin(t * 1.3)), (x + 70 * s, y - 160 * s)]
    pth = skia.Path(); pth.moveTo(*nk[0]); pth.quadTo(nk[1][0], nk[1][1], nk[2][0], nk[2][1]); cc.drawPath(pth, stroke((12, 12, 18), 255 * a, 14 * s)); cc.drawPath(pth, stroke(rim, 160 * a, 2.5))
    hx, hy = nk[2]; cc.drawCircle(hx, hy, 16 * s, ink); cc.drawCircle(hx, hy, 16 * s, stroke(rim, 200 * a, 2.5))
    op = 10 * s * speak; cc.drawPath(P((hx + 12 * s, hy - 4 * s), (hx + 90 * s, hy - op * 0.3), (hx + 12 * s, hy + 4 * s)), ink)
    cc.drawPath(P((hx + 12 * s, hy + 2 * s), (hx + 84 * s, hy + op), (hx + 12 * s, hy + 6 * s)), ink)
    glow(cc, hx + 4 * s, hy - 3 * s, 3 * s, (255, 220, 150) if speak > 0.1 else (230, 236, 255), a); halo(cc, hx, hy, 80 * s, GOLD, 0.6 * speak * a)
    cc.drawPath(P((x - 60 * s, y - 10 * s), (x - 140 * s, y + 20 * s), (x - 50 * s, y + 20 * s)), ink)                  # tail
    cc.drawLine(x, y + 36 * s, x - 4 * s, y + 200 * s, stroke((12, 12, 18), 255 * a, 5 * s)); cc.drawLine(x, y + 36 * s, x - 4 * s, y + 200 * s, stroke(rim, 120 * a, 1.5))
def branch(cc, x, y, rgb=(14, 12, 16)):
    cc.drawLine(x - 300, y + 30, x + 260, y - 10, stroke(rgb, 255, 22)); cc.drawLine(x + 100, y, x + 200, y - 120, stroke(rgb, 255, 12))
def brother_dead(cc, k, x, s, t, rim=None, rise=0.0):
    p = lying_pose(t, 0.6, 0.0); p.update(eye=0.0)
    if rise > 0: p = dict(KNEEL); p.update(neck=lerp(40, 0, rise), eye=rise, look=(3, -1), sh_f=-20, el_f=-30, hand_f="open"); hero(cc, p, x, FL - 312 * s + 150 * s, s, t, 1.0, rim or BROS[k]); return
    hero(cc, p, x, FL - 26 * s, s, t, 1.0 if k % 2 else -1.0, rim or mix(BROS[k], (90, 90, 110), 0.5))
def yud(t, kneel=0.0, look=(4, -2)):
    p = dict(torso=-2, neck=-2 + 1.2 * math.sin(t * 0.8), sh_f=-20, el_f=-40, hand_f="open", sh_b=-10, el_b=-30, hip_f=-10, kn_f=8, hip_b=10, kn_b=6, eye=1.0, brow=-0.1, look=look)
    if kneel > 0: p.update(KNEEL)
    return p

def build(ep):
    F = Film(ep); at = F.at; D = F.D; F.sfx = []
    def sfx(t, sound, gain=0.4, **k): F.sfx.append(dict(t=round(max(0.0, t), 2), sound=sound, gain=gain, **k))
    def keys(t0, *ks): return [(k[0] - t0, k[1], k[2] if len(k) > 2 else "inout") for k in ks]
    def punch(tp, z, x=540, y=960, d=0.18): return [(tp - 0.02, (x, y, z * 0.94), "inout"), (tp + d, (x, y, z), "out")]
    BXS = (170, 420, 680, 930)

    # ---- l01  Four brothers lay dead by a lake. / The fifth could bring back only one.
    t_four = at("l01", 0); t_dead = at("l01", 3); T1b = at("l01", 7); t_one = at("l01", 13); T2 = at("l02")
    def hook(c, t, V):
        lake(c, t, V, night=0.6)
        with V(1.0) as cc:
            for k, x in enumerate(BXS): brother_dead(cc, k, x, 0.75, t)
            if t > t_dead - 0.1: halo(cc, 540, FL - 40, 600, (255, 60, 50), 0.25 * ramp(t, t_dead, 0.4))
        with V(1.3) as cc: ash_drift(cc, t, 12, (200, 210, 230), 0.3, 7, 0.5, 0, 1920, 1.0)
    k0 = (550, 1330, 1.4)
    sway = lambda tau: (5 * math.sin(tau * 1.3 + 0.3), 4 * math.sin(tau * 1.9 + 1.0))
    F.shot("1 hook", 0, hook, [(0, k0), (t_dead, (550, 1380, 1.55), "inout"), (T1b, (550, 1390, 1.6), "lin")], track=sway, amb="amb_forest")
    sfx(0.05, "heartbeat", 0.5); sfx(t_dead, "drum_low", 0.5); sfx(T1b - 0.35, "riser", 0.3, dur=0.35)
    def fifth(c, t, V):
        lake(c, t, V, night=0.6)
        with V(1.0) as cc:
            for k, x in enumerate(BXS): brother_dead(cc, k, x, 0.75, t)
            hero(cc, yud(t), 540, FL - 312 * 1.5 + 30, 1.5, t, 1.0, YR)
            if t > t_one - 0.1: glow(cc, 680, FL - 60, 18, (255, 240, 200), ramp(t, t_one, 0.3)); halo(cc, 680, FL - 60, 260, GOLD, 0.6 * ramp(t, t_one, 0.3))
    F.shot("1b fifth", T1b, fifth, keys(T1b, (T1b, (540, 900, 1.15)), (t_one - 0.3, (560, 1050, 0.95), "inout"), *punch(t_one, 1.05, 620, 1150), (T2, (620, 1150, 1.08), "lin")),
           shake=[(t_one, 20, 0.35)], tin="cut", amb="amb_forest")
    sfx(T1b, "whoosh_deep", 0.35); sfx(t_one, "chime_cloud", 0.45)

    # ---- l02  The Pandavas were thirsty in the forest. / One by one, they went to drink.
    t_th = at("l02", 3); T2b = at("l02", 7); t_dr = at("l02", 13); T3 = at("l03")
    def thirsty(c, t, V):
        forest(c, t, V, night=0.1)
        with V(1.0) as cc:
            for k, x in enumerate((180, 400, 620, 840, 1020)):
                p = dict(KNEEL) if k < 4 else dict(torso=6, neck=10, hip_f=-6, hip_b=6)
                p.update(neck=30, torso=36 if k < 4 else 10, eye=0.5, look=(2, 3), sh_f=-10, el_f=-40, hand_f="open")
                hero(cc, p, x, FL - 312 * 0.9 + (150 * 0.9 if k < 4 else 0), 0.9, t, 1.0 if k % 2 else -1.0, BROS[k] if k < 4 else YR)
            sun_disc(cc, 760, 420, 90, t, 0.8, SUNG)
    F.shot("2 thirsty", T2, thirsty, keys(T2, (T2, (600, 1050, 1.0)), (T2b, (600, 1100, 1.1), "inout")), tin="dip", amb="amb_forest")
    sfx(t_th, "breath_sigh", 0.4)
    def onebyone(c, t, V):
        lake(c, t, V, night=0.3)
        with V(1.0) as cc:
            for k in range(4):
                t0 = T2b + k * 0.5; u = ramp(t, t0, 1.2, "lin")
                if t < t0: continue
                p = dict(walk((t - t0) * 0.9, 0.8)); p.update(eye=1.0, look=(4, 0))
                hero(cc, p, lerp(-100, 700 - 90 * k, u), FL - 312 * 1.0 + walk_bob((t - t0) * 0.9, 0.8), 1.0, t, 1.0, BROS[k])
    F.shot("2b one by one", T2b, onebyone, keys(T2b, (T2b, (400, 1150, 0.95)), (T3, (600, 1150, 1.0), "inout")), tin=("whip", 1, 0), amb="amb_forest")
    for k in range(4): sfx(T2b + k * 0.5 + 0.2, "footstep_dirt", 0.3)
    sfx(t_dr, "chime_cloud", 0.25)

    # ---- l03  A voice warned each of them: / answer my questions first.
    t_voice = at("l03", 1); t_ans = at("l03", 6); t_q = at("l03", 8); T4 = at("l04")
    CX, CY, CS = 640, 820, 1.9
    def voice(c, t, V):
        lake(c, t, V, night=0.5, ripple=ramp(t, t_voice, 0.4))
        with V(1.0) as cc:
            branch(cc, CX, CY + 200 * CS); sp = 0.5 + 0.5 * math.sin(t * 9) if t_voice < t < T4 - 0.2 else 0.0
            crane(cc, CX, CY, CS, t, 1.0, sp)
            if t > t_q:
                for k in range(3): glow(cc, CX - 300 + 160 * k, CY - 300 - 40 * math.sin(t * 2 + k), 10, GOLD, ramp(t, t_q + 0.15 * k, 0.3)); halo(cc, CX - 300 + 160 * k, CY - 300, 90, GOLD, 0.4 * ramp(t, t_q + 0.15 * k, 0.3))
    F.shot("3 voice", T3, voice, keys(T3, (T3, (600, 1000, 0.95)), (t_voice, (700, 800, 1.15), "inout"), (T4, (700, 760, 1.2), "lin")), tin="dip", amb="amb_cosmic")
    sfx(t_voice, "bell_soft", 0.45); sfx(t_q, "shimmer", 0.4)

    # ---- l04  Each brother drank anyway. / Each one fell dead.
    t_drank = at("l04", 2); T4b = at("l04", 4); t_fell = at("l04", 6); T5 = at("l05")
    def drank(c, t, V):
        lake(c, t, V, night=0.5, ripple=ramp(t, t_drank, 0.3))
        with V(1.0) as cc:
            p = dict(KNEEL); p.update(torso=50, neck=30, eye=0.6, look=(3, 3), sh_f=40, el_f=-20, hand_f="open"); hero(cc, p, 460, FL - 312 * 1.5 + 150 * 1.5, 1.5, t, 1.0, BROS[0])
    F.shot("4 drank", T4, drank, keys(T4, (T4, (560, 1200, 1.2)), (T4b, (560, 1250, 1.3), "inout")), tin="cut", amb="amb_forest")
    sfx(t_drank, "cloth_rustle", 0.35)
    def fell(c, t, V):
        lake(c, t, V, night=0.65)
        with V(1.0) as cc:
            for k, x in enumerate(BXS):
                tf = T4b + 0.25 * k
                if t > tf: brother_dead(cc, k, x, 0.75, t)
                else:
                    p = dict(KNEEL); p.update(torso=40, neck=30, eye=0.6, look=(3, 3)); hero(cc, p, x, FL - 312 * 0.75 + 150 * 0.75, 0.75, t, 1.0, BROS[k])
                if tf < t < tf + 0.4: halo(cc, x, FL - 60, 200, (255, 60, 50), 0.5 * pulse(t, tf, 0.03, 0.35))
    F.shot("4b fell", T4b, fell, keys(T4b, (T4b, (540, 1250, 1.0)), *punch(t_fell, 1.1, 540, 1300), (T5, (540, 1300, 1.12), "lin")), shake=[(t_fell, 24, 0.4)], amb="amb_forest")
    for k in range(4): sfx(T4b + 0.25 * k, "sit_thump", 0.4)
    sfx(t_fell, "drum_low", 0.45)

    # ---- l05  Then Yudhishthira came. / He did not drink. / He answered.
    t_came = at("l05", 2); t_not = at("l05", 5); t_answ = at("l05", 8); T6 = at("l06")
    def came(c, t, V):
        lake(c, t, V, night=0.55)
        with V(1.0) as cc:
            for k, x in enumerate(BXS): brother_dead(cc, k, x, 0.6, t)
            u = ramp(t, T5, max(0.6, t_came - T5 + 0.4), "out"); p = dict(walk((t - T5) * 0.8, 0.7 * (1 - u))) if u < 1 else yud(t, look=(5, -4))
            p.update(eye=1.0, brow=-0.1)
            hero(cc, p, lerp(-100, 300, u), FL - 312 * 1.6, 1.6, t, 1.0, YR)
            branch(cc, 900, 700); crane(cc, 900, 520, 1.0, t, 1.0, 0.5 + 0.5 * math.sin(t * 9) if t > t_answ else 0.0)
            if t > t_answ: halo(cc, 300, FL - 800, 300, YR, 0.4 * ramp(t, t_answ, 0.4))
    F.shot("5 came", T5, came, keys(T5, (T5, (400, 1100, 1.0)), (t_not, (420, 1000, 1.05), "inout"), (t_answ, (560, 900, 1.0), "inout"), (T6, (560, 880, 1.02), "lin")), tin="dip", amb="amb_forest")
    sfx(T5 + 0.2, "footstep_dirt", 0.35); sfx(T5 + 0.8, "footstep_dirt", 0.3); sfx(t_answ, "bell_soft", 0.4)

    # ---- l06  What is the greatest wonder? / Every day people die, / yet the living think they never will.
    t_won = at("l06", 4); T6b = at("l06", 5); t_die = at("l06", 8); t_liv = at("l06", 11); t_nev = at("l06", 14); T7 = at("l07")
    def wonder(c, t, V):
        sky_set(c, t, V, glow_xy=(540, 900))
        with V(1.0) as cc:
            u = ramp(t, T6, 0.6); glow(cc, 540, 900, 40 * u, GOLD, u); halo(cc, 540, 900, 500, GOLD, 0.5 * u * (0.8 + 0.2 * math.sin(t * 3)))
            sparkle(cc, 540, 900, 200 * u, (255, 250, 230), u, rot=t * 40)
    F.shot("6 wonder", T6, wonder, keys(T6, (T6, (540, 1000, 0.9)), *punch(t_won, 1.15, 540, 900), (T6b, (540, 900, 1.2), "lin")), tin="cut", amb="amb_cosmic")
    sfx(T6, "shimmer", 0.4); sfx(t_won, "chime_cloud", 0.4)
    def diyas(c, t, V):
        with V(0.0) as cc: gradient_rect(cc, W, H, [(0, (8, 8, 20)), (1, (26, 16, 24))], y0=0, y1=1920)
        with V(1.0) as cc:
            for k in range(24):
                x = 120 + (k % 6) * 170; y = 700 + (k // 6) * 220
                out = t_die + 0.06 * k
                diya(cc, x, y, 0.8, t, 1.0, k, out if k % 3 != 0 else None)
            if t > t_nev: halo(cc, 540, 1000, 700, GOLD, 0.3 * ramp(t, t_nev, 0.5))
    F.shot("6b lamps", T6b, diyas, keys(T6b, (T6b, (540, 1000, 1.1)), (t_liv, (540, 1050, 0.95), "inout"), (T7, (540, 1050, 0.92), "lin")), tin="dip", amb="amb_night")
    sfx(t_die, "wind_gust", 0.4); sfx(t_nev, "bell_soft", 0.35)

    # ---- l07  Pleased, the voice offered him one brother's life.
    t_pl = at("l07", 0); t_off = at("l07", 3); t_life = at("l07", 7); T8 = at("l08")
    def offered(c, t, V):
        lake(c, t, V, night=0.5, gold=ramp(t, t_pl, 0.6))
        with V(1.0) as cc:
            branch(cc, CX, CY + 200 * CS); crane(cc, CX, CY, CS, t, 1.0, 0.5 + 0.5 * math.sin(t * 9) if t < t_life else 0.2)
            if t > t_life: glow(cc, CX - 200, CY + 400, 14, (255, 240, 200), ramp(t, t_life, 0.3)); halo(cc, CX - 200, CY + 400, 240, GOLD, 0.6 * ramp(t, t_life, 0.3))
    F.shot("7 offered", T7, offered, keys(T7, (T7, (700, 900, 1.1)), (t_off, (640, 900, 1.0), "inout"), *punch(t_life, 1.1, 560, 1050), (T8, (560, 1050, 1.12), "lin")), tin="dip", amb="amb_cosmic")
    sfx(t_pl, "chime_cloud", 0.35); sfx(t_life, "shimmer", 0.45)

    # ---- l08  Not Bhima, the strongest. / Not Arjuna, the archer.
    t_bh = at("l08", 1); T8b = at("l08", 4); t_ar = at("l08", 5); T9 = at("l09")
    def notbhima(c, t, V):
        lake(c, t, V, night=0.6); cover(c, V, (4, 4, 14), 0.3)
        with V(1.0) as cc:
            p = lying_pose(t, 0.6, 0.0); hero(cc, p, 540, FL - 30 * 1.4, 1.4, t, 1.0, BROS[0])
            halo(cc, 540, FL - 120, 500, BROS[0], 0.35 * ramp(t, t_bh, 0.4))
    F.shot("8 bhima", T8, notbhima, keys(T8, (T8, (540, 1250, 1.2)), (T8b, (560, 1300, 1.3), "inout")), tin="cut", amb="amb_night")
    sfx(t_bh, "drum_low", 0.4)
    def notarjuna(c, t, V):
        lake(c, t, V, night=0.6); cover(c, V, (4, 4, 14), 0.3)
        with V(1.0) as cc:
            p = lying_pose(t, 0.6, 0.0); hero(cc, p, 540, FL - 30 * 1.4, 1.4, t, -1.0, BROS[1])
            cc.drawArc(skia.Rect.MakeLTRB(200, FL - 160, 900, FL + 60), 190, 160, False, stroke((14, 10, 14), 255, 12)); cc.drawArc(skia.Rect.MakeLTRB(200, FL - 160, 900, FL + 60), 190, 160, False, stroke(BROS[1], 150, 2))
            halo(cc, 540, FL - 120, 500, BROS[1], 0.35 * ramp(t, t_ar, 0.4))
    F.shot("8b arjuna", T8b, notarjuna, keys(T8b, (T8b, (540, 1250, 1.2)), (T9, (520, 1300, 1.3), "inout")), tin=("whip", -1, 0), amb="amb_night")
    sfx(t_ar, "drum_low", 0.4)

    # ---- l09  He chose Nakula.
    t_nak = at("l09", 2); T10 = at("l10")
    def chose(c, t, V):
        lake(c, t, V, night=0.55)
        with V(1.0) as cc:
            p = lying_pose(t, 0.6, 0.0); hero(cc, p, 600, FL - 30 * 1.3, 1.3, t, 1.0, BROS[2])
            q = yud(t); q.update(sh_f=lerp(-20, -80, ramp(t, T9, 0.5)), el_f=-10, hand_f="open"); hero(cc, q, 220, FL - 312 * 1.4, 1.4, t, 1.0, YR)
            halo(cc, 600, FL - 120, 600, BROS[2], 0.55 * ramp(t, t_nak, 0.3)); glow(cc, 600, FL - 120, 16, (240, 255, 240), ramp(t, t_nak, 0.3))
    F.shot("9 nakula", T9, chose, keys(T9, (T9, (420, 1100, 1.0)), *punch(t_nak, 1.15, 560, 1150), (T10, (560, 1150, 1.2), "lin")), shake=[(t_nak, 26, 0.4)], flash=(t_nak, (230, 255, 230)), tin="cut", amb="amb_cosmic")
    sfx(t_nak, "boom_sub", 0.5); sfx(t_nak, "shimmer", 0.45)

    # ---- l10  His father had two wives. / Kunti still had a son alive. / So Madri needed one too.
    t_two = at("l10", 3); t_kun = at("l10", 5); t_al = at("l10", 10); t_mad = at("l10", 12); T11 = at("l11")
    def wives(c, t, V):
        room(c, t, V, gold=0.4)
        with V(1.0) as cc:
            ka = ramp(t, t_kun - 0.2, 0.4); ma = ramp(t, t_mad - 0.2, 0.4)
            p = dict(torso=0, neck=6, eye=0.8, look=(3, 0), hip_f=-6, hip_b=6, sh_f=-10, el_f=-30, hand_f="open")
            woman(cc, p, 330, 1.35, t, 1.0, (255, 206, 120))
            woman(cc, dict(p, look=(-3, 0)), 760, 1.35, t, -1.0, (170, 255, 190))
            halo(cc, 330, 900, 360, GOLD, 0.5 * ka); hero(cc, yud(t), 330 + 60, FL - 312 * 0.55, 0.55, t, 1.0, YR) if ka > 0.1 else None
            halo(cc, 760, 900, 360, (170, 255, 190), 0.5 * ma)
            if ma > 0.1: hero(cc, yud(t), 760 - 60, FL - 312 * 0.55, 0.55, t, -1.0, BROS[2])
    F.shot("10 wives", T10, wives, keys(T10, (T10, (540, 1000, 0.95)), (t_kun, (380, 1050, 1.1), "inout"), (t_mad, (720, 1050, 1.1), "inout"), (T11, (720, 1050, 1.12), "lin")), tin="dip", amb="amb_palace")
    sfx(t_two, "bell_soft", 0.35); sfx(t_al, "chime_cloud", 0.35); sfx(t_mad, "chime_cloud", 0.4)

    # ---- l11  The voice was Dharma, his own father, testing him. / And all four rose.
    t_dh = at("l11", 3); t_fa = at("l11", 6); T11b = at("l11", 9); t_rose = at("l11", 12); T12 = at("l12")
    def dharma(c, t, V):
        lake(c, t, V, night=0.4, gold=0.6)
        with V(1.0) as cc:
            u = ramp(t, t_dh - 0.3, 0.8)
            crane(cc, 700, 760, 1.4, t, 1.0 - u, 0.0); branch(cc, 700, 1040)
            p = dict(torso=-2, neck=4, sh_f=-40, el_f=-40, hand_f="open", sh_b=-20, el_b=-30, hip_f=-6, hip_b=6, eye=0.8, brow=-0.3, look=(-3, 2), beard=True, smile=0.3)
            halo(cc, 640, 700, 600, GOLD, 0.45 * u); priest(cc, 640, FL - 312 * 1.9 - 120, 1.9, t, -1.0, (255, 236, 190), 0.2, 0.6 * u) if u > 0.05 else None
    F.shot("11 dharma", T11, dharma, keys(T11, (T11, (700, 900, 1.05)), (t_fa, (640, 900, 0.95), "inout"), (T11b, (640, 900, 0.95), "lin")), flash=(t_dh, (255, 236, 200)), tin="dip", amb="amb_palace")
    sfx(t_dh, "shimmer", 0.5); sfx(t_dh, "boom_sub", 0.35); sfx(t_fa, "bell_soft", 0.4)
    def rose(c, t, V):
        lake(c, t, V, night=0.3, gold=0.5)
        with V(1.0) as cc:
            for k, x in enumerate(BXS):
                r = ramp(t, t_rose - 0.3 + 0.12 * k, 0.6); brother_dead(cc, k, x, 0.75, t, None, r)
                if r > 0: halo(cc, x, FL - 200, 220, BROS[k], 0.5 * r)
    F.shot("11b rose", T11b, rose, keys(T11b, (T11b, (540, 1280, 1.1)), *punch(t_rose, 1.0, 540, 1200), (T12, (540, 1180, 1.02), "lin")), shake=[(t_rose, 18, 0.35)], tin="cut", amb="amb_forest")
    sfx(t_rose, "riser", 0.35, dur=0.5); sfx(t_rose + 0.4, "shimmer", 0.45)

    # ---- l12  Krishna says: the wise see the same in everyone.
    t_wise = at("l12", 3); t_same = at("l12", 6); T13 = at("l13"); KRX, KRS = 600, 2.1
    def krishna(c, t, V):
        sky_set(c, t, V, glow_xy=(KRX, 520))
        with V(1.0) as cc:
            g = ramp(t, t_same - 0.2, 0.6)
            for k in range(5): a = k / 5 * 6.28 + t * 0.4; halo(cc, KRX + 360 * math.cos(a), 900 + 200 * math.sin(a), 120, GOLD, 0.4 * g)
            pk = dict(torso=-2, neck=4 + 1.5 * math.sin(t * 1.1), sh_f=lerp(-60, -120, ramp(t, T12 + 0.2, 0.8)), el_f=-20, wr_f=20, hand_f="open", sh_b=12, el_b=-20, eye=0.9, brow=-0.2,
                      smile=0.4, look=(-2, 3), hip_f=-4, hip_b=6, crown="peacock")
            puppet(cc, "krishna", pk, KRX, FL - 312 * KRS + 330, KRS, t, 5, -1.0, (255, 226, 170), 4.4)
    F.shot("12 krishna", T12, krishna, keys(T12, (T12, (600, 900, 1.15)), (t_wise, (600, 860, 1.0), "inout"), (T13, (600, 860, 0.98), "lin")), tin="dip", amb="amb_palace")
    sfx(T12, "bell_soft", 0.35); sfx(t_same, "chime_cloud", 0.4)

    # ---- l13  loop
    F.shot("13 loop", T13, lambda c, t, V: hook(c, t - D, V), keys(T13, (T13, (550, 1250, 1.15)), (D - 1.0, (550, 1300, 1.32), "inout"), (D, k0, "lin")),
           track=lambda t: sway(t - D), tin="dip", amb="amb_forest")
    sfx(T13, "heartbeat", 0.45)
    return F

if __name__ == "__main__":
    if "--contact" in sys.argv:
        sys.argv.remove("--contact"); f = build(sys.argv[1]); contact(f, Path(sys.argv[1]) / "contact.png")
    else: cli(build)

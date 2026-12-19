#!/usr/bin/env python3
"""Short s046 (ENGLISH): "One episode, but you're already on six?" -> Gita 3.39 (wisdom is covered by this constant
enemy of the wise, in the form of desire, insatiable as a flame).
Idea-object: A FIRE ON THE GROUND (fx spark shape "flame", never in the hand), fed by small lights Arjuna drops into it.
One step bigger for each light: knee-high in frame 1, waist, chest, his height, taller than him, and on "satisfied" the
tallest of all (flare + bloom). At the end he closes his hand, feeds it nothing, and it sinks back to a small steady flame.
The episode count / lunch is the narrator's modern illustration, not a Mahabharata event. No screen is drawn.
Sets: forest_clearing (opening + loop), bedchamber, palace_night, cosmic. Screen direction: Arjuna left, flame right
(mirrored once in the bedchamber replay). Every cut hangs on (line, word) so it survives the real voice timeline."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s046"
FEET = 1425; HEAD = 262
FC, BED, PAL, CO = 1460, 1470, 1470, 1450            # floors: forest_clearing bedchamber palace_night cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0,"speech":False, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
KL = lambda **k: {"character":"krishna","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
TIRED = {"brow":-0.6,"smile":-0.8,"nod":18,"lean":4}; HEADUP = {"smile":0.8,"nod":-6,"brow":0.2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
HOLD = {"arm_near":[64,40],"hn":2}                  # fist forward at chest height, the little light inside
OPENH = {"arm_near":[62,36],"hn":1}                 # hand opens over the fire: the light falls
REACH = {"arm_near":[100,10],"hn":1}                # already reaching for the next light
LOW = {"arm_near":[8,10],"hn":1}                    # hand down at the side
FISTUP = {"arm_near":[38,92],"hn":0}                # fingers closed at the chest
PALM = {"arm_near":[38,92],"hn":1}
KPALM = {"arm_near":[80,16],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
FLAMEC = (1.0, 0.62, 0.22); LIGHT = (1.0, 0.96, 0.80); EMBER = (1.0, 0.72, 0.30); COOL = (0.80, 0.93, 1.0)
H0, H1, H2, H3, H4, H5 = 80, 130, 200, 300, 420, 520   # flame heights in world px (a standing Arjuna is 304)
def flame(x, h, z, floor, gain=1.0, gkeys=None, fl=0.8, t_in=None):
    """the fire on the ground: spark shape flame, base on the floor. size solved so its height is h world px at zoom z."""
    sp = {"shape":"flame","size":round(h * z ** 0.45 / 1.93),"color":FLAMEC,"trail":0.03,"flutter":fl,"gain":gain,
          "path":[[0,x,floor + 2],[9,x,floor + 2]]}
    if gkeys: sp["gkeys"] = gkeys
    if t_in: sp["t_in"] = t_in
    return sp
def glow(x, h, floor, size=None, base=0.22, gain=1.0, **k):
    """a soft warm halo on the fire body: keeps it the first thing the eye lands on, even when its base is off-frame"""
    return dict({"world":[x, floor - h * 0.40],"size":size or round(h * 2.0),"base":base,"peak":0.05,"period":3.0,"color":FLAMEC,"gain":gain}, **k)
def embers(x, h, floor, n=3, size=34):
    out = []
    for i in range(n):
        out.append({"world":[round(x + (-1) ** i * (14 + 9 * i), 1), round(floor - h * (0.45 + 0.2 * i), 1)],"size":size + 8 * (i % 2),"base":0.55,"peak":0.7,
                    "period":0.7 + 0.13 * i,"phase":i * 0.31,"color":EMBER,"gain":1.5})
    return out
def held(on, size=62, gain=1.7, dx=6, dy=-10):
    """the little light in the hand (an 'episode'), with halo"""
    g = {"who":"arjuna","joint":"hand","dx":dx,"dy":dy,"size":size,"base":0.9,"peak":0.35,"period":1.4,"color":LIGHT,"gain":gain,"on":list(on)}
    return [g, dict(g, size=round(size * 2.6), base=0.30, peak=0.08, gain=1.0)]
def fall(x0, y0, x1, y1, t0, dur=0.34, n=4, size=44, gain=1.9):
    """the light falling into the fire: a few quick blips on an eased drop"""
    out = []
    for i in range(n):
        u = (i + 0.5) / n; v = u * u
        out.append({"world":[round(x0 + (x1 - x0) * v, 1), round(y0 + (y1 - y0) * v, 1)],"size":size,"base":0.9,"peak":0.2,"period":1.0,
                    "color":LIGHT,"gain":gain,"on":[round(t0 + dur * u - 0.1, 3), round(t0 + dur * u + 0.3, 3)]})
    return out
def mote(x, y, size=66, on=None, gain=1.5, phase=0.0, period=1.5, at_=()):
    """a next light (the next episode), waiting in the air"""
    g = {"world":[x, y],"size":size,"base":0.7,"peak":0.5,"period":period,"phase":phase,"color":LIGHT,"gain":gain}
    if on: g["on"] = list(on)
    if at_: g["at"] = list(at_); g["flash"] = 0.5
    return [g, dict(g, size=round(size * 2.4), base=0.22, peak=0.06, gain=1.0)]
def crown(who, **k): return dict({"who":who,"joint":"crown","size":100,"base":0.16,"peak":0.6,"period":2.6,"color":COOL}, **k)
def ecam(cx, cy, z0, z1, anchor=960, cx1=None, cy1=None, e="inout"):
    return [[0,cx,cy,z0,anchor,"lin"],[1,cx if cx1 is None else cx1,cy if cy1 is None else cy1,z1,anchor,e]]

# ============ 1-2: HOOK (forest_clearing): a light into the little fire, it jumps; his hand is already reaching ============
# set geometry: forest_clearing sun at x~500 (keep the fire right of it, on dark ground); palace_night moon at x~540 (fire off it)
GN = {"FC":1.9, "BED":1.35, "PAL":1.3, "CO":1.4}
AX, FX_ = 520, 660
shot("drop", 0, "forest_clearing",
     [A(x=AX, pose="stand", adjust=dict(WORRY, **HOLD), actions=[["pose",0.85,0.3,OPENH,"soft"],["pose",1.5,0.55,REACH,"soft"]] + BLINK(1.2))],
     cam=ecam(600, FC - 150, 3.2, 3.45),
     fx={"glints":held([-1, 0.95]) + fall(AX + 80, FC - 130, FX_, FC - 60, 0.92) + embers(FX_, H0, FC, 2, 30)
                  + mote(FX_ + 25, FC - 235, 62, on=[1.3, 99], at_=[1.4]) + mote(FX_ + 80, FC - 205, 54, on=[1.5, 99], phase=0.4)
                  + [dict(glow(FX_, H0, FC, 260, 0.34), at=[1.1], flash=0.5)],
         "spark":flame(FX_, H0, 3.3, FC, GN["FC"], [[0,0.9],[1.1,0.9],[1.4,1.5],[2.6,1.0]])}, size="medium")
shot("six", at("l01",4), "forest_clearing",
     [A(x=560, pose="stand", adjust=dict(SAD, **REACH), actions=[["pose",0.4,0.6,{"nod":17,"brow":1.6},"soft"]] + BLINK(1.3))],
     cam=ecam(585, FC - 232, 5.6, 6.0, anchor=860),
     fx={"glints":mote(FX_ - 30, FC - 262, 100, phase=0.2, gain=1.9, period=1.1) + mote(FX_ + 10, FC - 215, 70, phase=0.7)
                  + embers(FX_, H1, FC, 3, 40),
         "spark":flame(FX_, H1, 5.8, FC, 1.3)}, size="closeup")
# ============ 3-5: bedchamber, "one with lunch ... three o'clock ... lunch is cold" ============
BX, BF = 330, 480
shot("with lunch", at("l02",0), "bedchamber",
     [A(x=BX, pose="stand", adjust=dict(WORRY, **HOLD), actions=[["pose",0.9,0.3,OPENH,"soft"],["pose",1.6,0.5,LOW,"soft"]] + BLINK(1.8))],
     cam=ecam(440, BED, 2.2, 2.3, anchor=FEET + 60),
     fx={"glints":held([-1, 1.05]) + fall(BX + 80, BED - 130, BF, BED - 60, 1.02) + embers(BF, H1, BED, 2, 34) + [glow(BF, H1, BED, 300, 0.3)],
         "spark":flame(BF, H1, 2.25, BED, GN["BED"], [[0,0.9],[1.2,0.9],[1.5,1.5],[2.8,1.0]])}, size="full")
shot("three oclock", at("l02",5), "bedchamber",
     [A(x=BX, pose="stand", adjust=dict(TIRED, **LOW), actions=BLINK(0.5) + [["pose",1.0,0.7,{"nod":21,"brow":-1.2},"soft"]] + BLINK(1.9))],
     cam=ecam(395, BED - 190, 3.6, 3.85),
     fx={"glints":embers(BF, H2, BED, 3, 38) + [glow(BF, H2, BED, 420, 0.3)],
         "spark":flame(BF, H2, 3.7, BED, GN["BED"])}, size="medium")
shot("lunch cold", at("l02",9), "bedchamber",
     [A(x=BX, pose="stand", adjust=dict(SAD, **HOLD), actions=[["pose",0.9,0.3,OPENH,"soft"],["pose",1.4,0.4,REACH,"soft"]])],
     cam=ecam(400, BED - 160, 5.0, 5.4),
     fx={"glints":held([-1, 0.95], 70) + fall(BX + 78, BED - 130, BF, BED - 100, 0.92) + mote(BF + 60, BED - 230, 70, on=[1.2, 99], at_=[1.3]) + embers(BF, H2, BED, 2, 40),
         "spark":flame(BF, H2, 5.2, BED, GN["BED"] - 0.1, [[0,0.9],[1.0,0.9],[1.3,1.5],[2.4,1.0]])}, size="insert")
# ============ 6-7: just one more (forest_clearing wide, palace_night medium) ============
shot("just one more", at("l03",0), "forest_clearing",
     [A(x=430, pose="stand", adjust=dict(WORRY, **REACH), actions=[["walk",0.0,1.4,{"from":400,"to":440}]] + BLINK(1.6))],
     cam=ecam(560, FC, 2.3, 2.45, anchor=FEET + 60),
     fx={"glints":mote(700, FC - 300, 80, phase=0.1) + mote(770, FC - 250, 66, phase=0.6) + embers(680, H2, FC, 3, 40),
         "spark":flame(680, H2, 2.35, FC, GN["FC"])}, size="wide")
shot("and then", at("l03",3), "palace_night",
     [A(x=520, pose="stand", adjust=dict(TENSE, **HOLD), actions=[["pose",0.7,0.3,OPENH,"soft"],["pose",1.3,0.5,REACH,"soft"]])],
     cam=ecam(650, PAL - 190, 3.0, 3.25),
     fx={"glints":held([-1, 0.75]) + fall(520 + 80, PAL - 130, 750, PAL - 80, 0.72) + mote(810, PAL - 290, 70, on=[1.2, 99], at_=[1.3]) + embers(750, H3, PAL, 3, 40),
         "spark":flame(750, H3, 3.1, PAL, GN["PAL"], [[0,0.9],[0.9,0.9],[1.15,1.5],[2.4,1.0]])}, size="medium")
# ============ 8-9: Krishna compared this kind of wanting to a fire ============
shot("krishna compared", at("l04",0), "palace_night",
     [A(x=500, pose="stand", adjust=dict(WORRY, **LOW), actions=BLINK(1.2)),
      KL(x=880, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.4,0.8,{},"soft"]] + BLINK(1.9))],
     cam=ecam(690, PAL, 2.2, 2.26, anchor=FEET + 60),
     fx={"glints":[crown("krishna", size=90, base=0.14)] + embers(720, H3, PAL, 3, 40),
         "spark":flame(720, H3, 2.23, PAL, GN["PAL"])}, size="wide")
shot("wanting fire", at("l04",5), "palace_night",
     [A(x=540, pose="stand", adjust=dict(TENSE, **LOW), actions=BLINK(0.9) + [["pose",0.5,0.8,{"nod":12},"soft"]])],
     cam=ecam(650, PAL - 190, 3.0, 3.2),
     fx={"glints":embers(740, H4, PAL, 3, 44),
         "spark":flame(740, H4, 3.1, PAL, GN["PAL"] - 0.1, [[0,0.8],[0.8,1.2],[1.6,1.0]])}, size="insert")
# ============ 10-11: cosmic. "Kaunteya, wisdom is covered by this constant enemy of the wise" ============
shot("kaunteya", at("l05",0), "cosmic",
     [K(x=640, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(1.0) + [["pose",0.4,0.6,{"nod":3},"soft"]])],
     cam=ecam(560, CO - 195, 3.0, 3.2),
     fx={"glints":[crown("krishna", at=[0.2])] + embers(430, H4, CO, 3, 44),
         "spark":flame(430, H4, 3.1, CO, GN["CO"])}, size="medium")
shot("enemy of the wise", at("l06",0), "cosmic",
     [A(x=330, pose="stand", adjust=dict(TENSE, **LOW), actions=[["pose",0.6,0.7,{"nod":14,"brow":2.0},"soft"]] + BLINK(1.4))],
     cam=ecam(490, CO, 2.25, 2.4, anchor=FEET + 60),
     fx={"glints":embers(570, H4, CO, 3, 44),
         "spark":flame(570, H4, 2.3, CO, GN["CO"])}, size="wide")
# ============ 12: "It takes the form of desire" (bedchamber face close-up, the fire only a hot edge at the right) ============
shot("form of desire", at("l07",0), "bedchamber",
     [A(x=400, pose="stand", adjust=dict(TENSE, **REACH), actions=[["pose",0.5,0.8,{"nod":6,"brow":3.4},"soft"]] + BLINK(1.6))],
     cam=ecam(450, BED - 232, 5.8, 6.2, anchor=860),
     fx={"glints":embers(595, H4, BED, 3, 48),
         "spark":flame(595, H4, 6.0, BED, 1.1)}, size="closeup")
# ============ 13-15: "and like fire, it is never satisfied" (Krishna, breath, then the BIG MOMENT on "satisfied") ============
shot("like fire", at("l08",0), "cosmic",
     [K(x=420, face=1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(1.1) + [["pose",0.3,0.6,{"nod":3},"soft"]])],
     cam=ecam(540, CO - 195, 3.0, 3.2),
     fx={"glints":[crown("krishna", size=90, base=0.14)] + embers(640, H4, CO, 3, 44),
         "spark":flame(640, H4, 3.1, CO, GN["CO"])}, size="medium")
shot("is never", at("l08",3), "palace_night",
     [A(x=470, pose="stand", adjust=dict(TENSE, **LOW), actions=BLINK(0.5))],
     cam=[[0,640,PAL,2.2,FEET + 60,"lin"],[1,642,PAL,2.24,FEET + 60,"lin"]],
     fx={"glints":embers(780, H4, PAL, 3, 44),
         "spark":flame(780, H4, 2.2, PAL, GN["PAL"], [[0,0.95],[0.8,0.78]])}, size="full")
shot("satisfied", at("l08",6), "cosmic",
     [A(x=300, pose="stand", adjust=dict(WORRY, **LOW), actions=[["pose",0.3,0.6,{"nod":16,"brow":2.2},"soft"]])],
     cam=ecam(470, CO, 2.2, 2.28, anchor=FEET + 60),
     fx={"glints":embers(560, H5, CO, 4, 52),
         "spark":flame(560, H5, 2.25, CO, 1.0, [[0,1.1],[0.18,2.5],[1.4,1.6]])}, size="wide",
     after=[["bloom",0.05,1.8,740,900,700,0.30]])
# ============ 16-17: narrator's honesty line + reading ============
shot("never watch", at("l09",4), "forest_clearing",
     [A(x=420, pose="stand", adjust=dict(CALM, **LOW), actions=BLINK(0.9) + [["walk",0.0,1.6,{"from":400,"to":432}]])],
     cam=ecam(560, FC, 2.2, 2.3, anchor=FEET + 60),
     fx={"glints":embers(700, H4, FC, 3, 44),
         "spark":flame(700, H4, 2.25, FC, GN["FC"] - 0.2)}, size="full")
shot("wanting itself", at("l10",0), "cosmic",
     [A(x=520, pose="stand", adjust=dict(WORRY, **LOW), actions=[["pose",0.5,0.8,{"nod":9,"brow":0.4},"soft"]] + BLINK(1.2))],
     cam=ecam(545, CO - 232, 5.6, 5.9, anchor=860),
     fx={"glints":embers(690, H4, CO, 3, 48),
         "spark":flame(690, H4, 5.7, CO, 1.1)}, size="closeup")
# ============ 18-20: "My reading: each yes you feed it makes it taller" (bedchamber, mirrored: Arjuna right, fire left) ============
MX, MF = 640, 500
shot("my reading", at("l11",0), "bedchamber",
     [A(x=MX, face=-1, pose="stand", adjust=dict(CALM, **HOLD), actions=BLINK(1.0) + [["pose",0.5,0.5,{"nod":4},"soft"]])],
     cam=ecam(570, BED - 190, 3.2, 3.4),
     fx={"glints":held([-1, 99], 62) + embers(MF, H2, BED, 3, 38) + [glow(MF, H2, BED, 420, 0.3)],
         "spark":flame(MF, H2, 3.3, BED, GN["BED"])}, size="medium")
shot("each yes", at("l11",2), "bedchamber",
     [A(x=MX, face=-1, pose="stand", adjust=dict(CALM, **HOLD), actions=[["pose",0.55,0.3,OPENH,"soft"]])],
     cam=ecam(555, BED - 170, 5.0, 5.3),
     fx={"glints":held([-1, 0.6], 70) + fall(MX - 78, BED - 130, MF + 10, BED - 150, 0.55) + embers(MF, H3, BED, 3, 44),
         "spark":flame(MF, H3, 5.1, BED, GN["BED"] - 0.1, [[0,0.9],[0.55,0.9],[0.85,1.7],[2.0,1.05]])}, size="insert")
shot("makes it taller", at("l11",7), "bedchamber",
     [A(x=720, face=-1, pose="stand", adjust=dict(WORRY, **REACH), actions=[["walk",0.0,1.4,{"from":735,"to":715}]] + BLINK(1.3))],
     cam=ecam(560, BED, 2.2, 2.35, anchor=FEET + 60),
     fx={"glints":embers(470, H4, BED, 3, 46),
         "spark":flame(470, H4, 2.25, BED, GN["BED"] + 0.1, [[0,1.0],[1.2,1.35]])}, size="wide")
# ============ 21-22: "When the next one counts down, close your hand" ============
shot("next counts down", at("l12",0), "forest_clearing",
     [A(x=440, pose="stand", adjust=dict(TENSE, **REACH), actions=BLINK(0.4) + [["pose",1.4,0.6,dict(HOLD, brow=1.4),"soft"]])],
     cam=ecam(580, FC - 170, 2.6, 2.75),
     fx={"glints":mote(560, FC - 255, 74, at_=[0.3, 0.95, 1.6], gain=1.8, period=3.0) + embers(720, H4, FC, 3, 44),
         "spark":flame(720, H4, 2.65, FC, GN["FC"] - 0.2)}, size="medium")
shot("close your hand", at("l12",6), "forest_clearing",
     [A(x=440, pose="stand", adjust=dict(CALM, **OPENH), actions=[["pose",0.35,0.5,FISTUP,"soft"],["pose",1.0,0.6,{"nod":4,"smile":0.6},"soft"]] + BLINK(1.3))],
     cam=ecam(520, FC - 150, 5.6, 5.9),
     fx={"glints":held([-1, 0.75], 74) + embers(660, H4, FC, 2, 46),
         "spark":flame(660, H4, 5.7, FC, 1.2)}, size="insert")
# ============ 23-25: "Feed it nothing." / "It sinks back to a small, steady flame." ============
shot("feed nothing", at("l13",0), "palace_night",
     [A(x=560, face=-1, pose="stand", adjust=dict(CALM, **FISTUP), actions=[["pose",0.5,0.9,{"nod":-2,"smile":0.8},"soft"]] + BLINK(1.0))],
     cam=ecam(535, PAL - 232, 5.4, 5.7, anchor=860),
     fx={"glints":embers(420, H4, PAL, 3, 46),
         "spark":flame(420, H4, 5.5, PAL, 1.0, [[0,1.0],[1.5,0.2]])}, size="closeup")
shot("sinks back", at("l14",0), "forest_clearing",
     [A(x=470, pose="stand", adjust=dict(HEADUP, **FISTUP), actions=BLINK(1.2))],
     cam=ecam(560, FC, 2.6, 2.7, anchor=FEET + 40),
     fx={"glints":embers(650, H0, FC, 2, 30),
         "spark":flame(650, H0, 2.65, FC, GN["FC"], [[0,0.3],[1.0,1.0]])}, size="wide")
shot("small steady", at("l14",5), "forest_clearing",
     [A(x=560, pose="stand", adjust=dict(CALM, **FISTUP), actions=[["pose",0.5,0.7,{"nod":-3,"smile":0.9},"soft"]] + BLINK(1.2))],
     cam=ecam(605, FC - 150, 3.8, 4.0),
     fx={"glints":embers(645, H0, FC, 2, 34),
         "spark":flame(645, H0, 3.9, FC, GN["FC"])}, size="medium")
# ============ verse card (plain dark, >= 7.5 s) + loop ============
shot("card", at("l15",0,0.3), "cosmic",
     [A(x=540, pose="stand", adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET + 170,"lin"],[1,540,CO,1.62,FEET + 170,"inout"]], verse_card="l15",
     fx={"spark":flame(650, H0, 1.55, CO, 1.0)},
     after=[["bloom",0.0,3.2,540,1100,520,0.12]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,600,FC - 150,3.45,960,"lin"],[0.9,600,FC - 150,3.2,960,"inout"],[1,600,FC - 150,3.2,960,"lin"]],
              "glints":held([-1, 99]) + embers(FX_, H0, FC, 2, 30),
              "spark":flame(FX_, H0, 3.3, FC, GN["FC"])}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

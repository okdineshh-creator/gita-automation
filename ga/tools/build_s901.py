#!/usr/bin/env python3
"""Short s901 (ENGLISH, practice for Dinesh 11 Dec 2026): Vidura's parable of the man in the well (Mahabharata, Stri Parva 5-6).
Own script (open-loop chain), own staging: grieving Dhritarashtra at night, an unnamed traveller (dhrishtadyumna puppet) as the man.
Idea-object: the HONEY (hot gold drop + glowing comb). Snake = green eyes + coil of light; elephant = six pale faces and twelve
white feet round the well's mouth; mice = one white, one dark light gnawing the creeper; creeper = green leaf-lights.
UPSIDE DOWN: the engine has no inverted pose, so every shot named "FLIP ..." is staged upright and flipped vertically after render
(tools/flip_s901.py). In those shots everything is placed in PRE-FLIP coordinates: the snake is drawn ABOVE his head (it ends up
below), the elephant and comb BELOW his feet (they end up above), honey drops travel UP to his mouth (they end up falling)."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s901"
HEAD = 262; FEET = 1425
PN, FC, CO = 1470, 1460, 1450
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
MAN = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}
KG = lambda **k: {"character":"dhritarashtra","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
HONEY = (1.0, 0.78, 0.25); HONEYW = (1.0, 0.92, 0.6); SNAKE = (0.55, 1.0, 0.45); PALE = (0.85, 0.88, 1.0)
LEAF = (0.45, 0.9, 0.45); WHITE = (1.0, 1.0, 1.0); DARKM = (0.40, 0.46, 0.70); STONE = (0.55, 0.62, 0.80); EYE = (1.0, 0.55, 0.2)
def g(x, y, size, col, base=0.8, peak=0.3, period=2.0, **k): return dict({"world":[round(x,1),round(y,1)],"size":round(size*2.6),"base":base,"peak":peak,"period":period,"color":col}, **k)
# ---------- the hanging man (pre-flip: standing in the air, arms up; feet at HY) ----------
HX, HY = 540, 900
HANG_ARMS = {"arm_near":[172,6],"hn":1,"arm_far":[168,8]}
def hanging(adjust=None, acts=None):
    return [MAN(x=HX, y=HY, pose="stand", adjust=dict(adjust or WORRY, **HANG_ARMS), actions=(acts or []) + [["pose",0.3,1.2,{"lean":3},"soft"],["pose",1.5,1.2,{"lean":-3},"soft"]])]
def creeper(n=9, x=HX + 4, y0=HY - 8, y1=HY + 190, sway=10, on=None):
    out = [g(x + sway * math.sin(i * 1.3), y0 + (y1 - y0) * i / (n - 1), 34 - i, LEAF, base=0.75, peak=0.2, period=2.4, phase=i * 0.2, gain=1.6) for i in range(n)]
    for k in (2, 5): out.append(g(x - 30 + 60 * (k % 2), y0 + 40 * k, 26, LEAF, base=0.6))
    if on: [o.update(on=on) for o in out]
    return out
def walls(cx=HX, y0=300, y1=1250, dx=330, n=7):
    out = []
    for side in (-1, 1):
        for i in range(n):
            out.append(g(cx + side * (dx + 18 * (i % 2)), y0 + (y1 - y0) * i / (n - 1), 120, STONE, base=0.12, peak=0.03, period=4.0))
    return out
def snake(cx=HX, cy=HY - 470, s=1.0, at_=None):     # pre-flip ABOVE his head
    out = [g(cx - 42 * s, cy, 46 * s, SNAKE, base=1.0, peak=0.4, period=1.8, gain=3.0), g(cx + 42 * s, cy, 46 * s, SNAKE, base=1.0, peak=0.4, period=1.8, gain=3.0)]
    for i in range(16):                               # the coil: a ring of dull scales
        a = i / 16 * 2 * math.pi
        out.append(g(cx + 150 * s * math.cos(a), cy - 30 * s + 70 * s * math.sin(a), 40 * s, (0.4, 0.7, 0.35), base=0.35, peak=0.1, period=3.0, phase=i * 0.1))
    out.append(g(cx, cy, 300 * s, SNAKE, base=0.18, peak=0.05, period=3.0))
    if at_ is not None: out[0].update(at=[at_], flash=0.8); out[1].update(at=[at_], flash=0.8)
    return out
def elephant(cx=540, cy=968, t_faces=None, t_feet=None):   # pre-flip BELOW his feet: round the well's mouth (the disc)
    out = []
    for i in range(6):                                # six pale faces = six pairs of eyes on the rim
        a = math.radians(20 + i * 28)
        x, y = cx + 150 * math.cos(a), cy + 150 * math.sin(a)
        e = [g(x - 10, y, 9, PALE, base=1.0, peak=0.2, period=2.6, gain=2.2), g(x + 10, y, 9, PALE, base=1.0, peak=0.2, period=2.6, gain=2.2),
             g(x, y, 40, PALE, base=0.22, peak=0.05, period=3.0)]
        if t_faces is not None: [q.update(on=[round(t_faces + i * 0.12, 2), 99]) for q in e]
        out += e
    for i in range(12):                               # twelve feet on the outer ring
        a = math.radians(i * 30)
        f = g(cx + 200 * math.cos(a), cy + 200 * math.sin(a), 11, WHITE, base=1.0, peak=0.2, period=2.0, phase=i * 0.15, gain=2.0)
        if t_feet is not None: f.update(on=[round(t_feet + i * 0.06, 2), 99])
        out.append(f)
    return out
def comb(x=612, y=1010, size=34, **k):    # the honeycomb (pre-flip below the feet = at the top)
    return [g(x, y, size, HONEY, base=0.9, peak=0.3, period=1.6, gain=2.6, **k), g(x, y, size * 3, HONEY, base=0.25, peak=0.08, period=2.4)]
def drops(t0, n=3, gap=1.1, x=612, y0=1000, x1=576, y1=646, size=26):
    """honey drops travelling (pre-flip) UP from the comb to his mouth -> they fall after the flip"""
    path = [[0, x, y0]]; gk = [[0, 0.0]]
    for i in range(n):
        t = t0 + i * gap
        path += [[t, x, y0], [t + 0.7, x1, y1, {"ease":"in"}], [t + 0.71, x, y0]]
        gk += [[t, 0.0], [t + 0.05, 1.8], [t + 0.68, 2.4], [t + 0.72, 0.0]]
    return {"size":size,"color":HONEYW,"flutter":0.15,"trail":0.35,"path":path,"gkeys":gk}
def mice(x=HX + 4, y=HY + 70, s=1.0):
    return [g(x - 22 * s, y, 30 * s, WHITE, base=1.0, peak=0.7, period=0.35, gain=2.4), g(x + 22 * s, y + 6, 30 * s, DARKM, base=1.0, peak=0.7, period=0.35, phase=0.17, gain=2.0)]
def eyes(pairs, col=EYE, t0=None, dt=0.12):
    out = []
    for i, (x, y) in enumerate(pairs):
        for dx in (-12, 12):
            e = g(x + dx * 1.6, y, 30, col, base=1.0, peak=0.5, period=1.1, phase=i * 0.3, gain=3.0)
            if t0 is not None: e["on"] = [round(t0 + i * dt, 2), 99]
            out.append(e)
    return out
def tears(): return [{"who":"dhritarashtra","joint":"crown","dx":18,"dy":70,"size":20,"base":0.6,"peak":0.6,"period":1.3,"color":PALE}]
def lamps(t_off, n=100, x0=150, x1=930, y0=PN-330, rows=4):
    out = []; per = n // rows
    for r in range(rows):
        for i in range(per):
            k = r * per + i
            out.append(g(x0 + (x1 - x0) * (i + 0.5 * (r % 2)) / per, y0 + r * 40, 14, HONEY, base=0.9, peak=0.3, period=1.5, phase=k * 0.07, on=[-1, round(t_off + (k * 0.037) % 1.6, 2)]))
    return out
ST = lambda x, fl: ["stool", x, fl - 58, 74]; KX = 520
HANG_CAM = lambda z=2.6, wy=760, sy=960, dz=0.12: [[0,HX,wy,z,sy,"lin"],[1,HX,wy,z+dz,sy,"inout"]]

# ============ l01-l02 HOOK (FLIP, cosmic dark): hanging over the snake; honey ============
shot("FLIP hang", 0, "cosmic", hanging(), cam=HANG_CAM(2.4, 740),
     fx={"glints":walls() + creeper() + snake(at_=0.4) + comb(), "spark":drops(0.5, n=2, gap=1.4)}, size="full")
shot("FLIP snake eyes", at("l01",8), "cosmic", hanging(TENSE), cam=[[0,HX,HY-470,3.6,960,"lin"],[1,HX,HY-470,4.0,960,"inout"]],
     fx={"glints":snake(at_=0.15) + walls()}, size="insert")
shot("FLIP more honey", at("l02",0), "cosmic", hanging(HAPPY, BLINK(1.2)), cam=[[0,560,660,4.6,960,"lin"],[1,560,660,5.0,960,"inout"]],
     fx={"glints":creeper(n=5), "spark":drops(0.2, n=2, gap=1.0, size=34)}, size="closeup")
# ============ l03 Vidura and the king who lost a hundred sons (palace_night, upright) ============
shot("king", at("l03",0), "palace_night",
     [KG(x=KX, support="stool", pose="sit", face=-1, adjust=SAD, actions=[["pose",0.4,0.8,{"nod":18},"soft"]] + BLINK(1.0))],
     cam=[[0,KX,PN-200,3.0,980,"lin"],[1,KX,PN-205,3.3,980,"inout"]], before=[ST(KX, PN)], size="medium",
     fx={"glints":tears() + [g(KX - 220, PN - 120, 60, HONEY, base=0.7, peak=0.4, period=1.2, gain=2.0)]})
shot("hundred sons", at("l03",5), "palace_night",
     [KG(x=KX, support="stool", pose="sit", face=-1, adjust=SAD)],
     cam=[[0,540,PN,2.2,FEET+20,"lin"],[1,540,PN-6,2.3,FEET+20,"inout"]], before=[ST(KX, PN)], size="wide",
     fx={"glints":lamps(0.5)})
# ============ l04 the man running from wild beasts (forest_clearing, upright) ============
shot("running", at("l04",0), "forest_clearing",
     [MAN(x=300, pose="stand", adjust=TENSE, actions=[["walk",0.0,2.0,{"from":260,"to":720}]])],
     cam=[[0,380,FC,2.3,FEET+10,"lin"],[1,640,FC,2.3,FEET+10,"inout"]],
     fx={"glints":eyes([(150,FC-260),(820,FC-300),(560,FC-420),(980,FC-200)], t0=0.2, dt=0.25)}, after=[["grass",1.5,3,1545,-300,1400,9,2.0]], size="wide")
shot("beasts", at("l04",5), "forest_clearing",
     [MAN(x=520, pose="stand", adjust=dict(TENSE, eye=1.0), actions=BLINK(0.4))],
     cam=[[0,520,FC-HEAD+30,5.4,860,"lin"],[1,520,FC-HEAD+30,5.9,860,"inout"]], size="closeup",
     fx={"glints":eyes([(420,FC-420),(640,FC-380),(380,FC-300),(660,FC-480)], t0=0.1, dt=0.18)})
# ============ l05 he falls into the hidden well ============
FALL = rel("l05",0,"l05",3)
shot("fell", at("l05",0), "forest_clearing",
     [MAN(x=300, pose="stand", adjust=TENSE, actions=[["walk",0.0,FALL,{"from":300,"to":540}],["kneel",FALL,0.35,{},"soft"]])],
     cam=[[0,420,FC,2.4,FEET+10,"lin"],[1,540,FC,2.6,FEET+10,"in"]],
     fx={"glints":[g(560 + 70 * math.cos(i / 10 * 6.283), FC - 6 + 14 * math.sin(i / 10 * 6.283), 30, LEAF, base=0.7, peak=0.2, period=2.0) for i in range(10)]}, size="wide")
shot("FLIP falling", at("l05",5), "cosmic", hanging(TENSE),
     cam=[[0,HX,HY-900,2.6,960,"lin"],[0.35,HX,760,2.6,960,"whip_in"],[1,HX,760,2.75,960,"inout"]],
     fx={"blur_q":1,"glints":walls(y0=-200) + creeper()}, size="full")
# ============ l06 caught, upside down ============
shot("FLIP caught", at("l06",0), "cosmic", hanging(TENSE, BLINK(0.9)), cam=[[0,HX,HY+40,4.6,960,"lin"],[1,HX,HY+40,5.0,960,"inout"]],
     fx={"glints":creeper(n=7, y1=HY + 200)}, size="medium")
# ============ l07 below: the snake ============
shot("FLIP snake", at("l07",0), "cosmic", hanging(TENSE), cam=[[0,HX,700,2.0,960,"lin"],[1,HX,690,2.15,960,"inout"]],
     fx={"glints":walls() + creeper() + snake(s=1.3, at_=rel("l07",0,"l07",3))}, size="wide")
# ============ l08 above: six faces, twelve feet ============
shot("FLIP elephant", at("l08",0), "cosmic", hanging(WORRY), cam=[[0,HX,900,2.5,960,"lin"],[1,HX,905,2.7,960,"inout"]],
     fx={"glints":creeper() + elephant(t_faces=rel("l08",0,"l08",3), t_feet=rel("l08",0,"l08",6))}, size="wide")
# ============ l09 white and black mice chew the creeper ============
shot("FLIP mice", at("l09",0), "cosmic", hanging(WORRY), cam=[[0,HX,HY+70,5.4,960,"lin"],[1,HX,HY+70,5.9,960,"inout"]],
     fx={"glints":creeper(n=9) + mice(s=1.3)}, size="insert")
# ============ l10-l11 honey drips into his mouth; he keeps wanting more ============
shot("FLIP drips", at("l10",0), "cosmic", hanging(CALM), cam=[[0,HX+30,HY-40,3.0,960,"lin"],[1,HX+30,HY-40,3.3,960,"inout"]],
     fx={"glints":creeper() + comb(size=40), "spark":drops(0.2, n=2, gap=1.2, size=36)}, size="medium")
shot("FLIP drinking", at("l11",0), "cosmic", hanging(HAPPY, BLINK(0.8)), cam=[[0,560,660,4.9,960,"lin"],[1,560,660,5.3,960,"inout"]],
     fx={"spark":drops(0.1, n=2, gap=0.9, size=36)}, size="closeup", after=[["bloom",0.8,0.8,560,700,300,0.18]])
shot("FLIP wanting more", at("l11",3), "cosmic", hanging(HAPPY), cam=[[0,HX,760,2.0,960,"lin"],[1,HX,760,1.9,960,"inout"]],
     fx={"glints":walls() + creeper() + snake(s=1.1) + elephant() + mice() + comb(size=38), "spark":drops(0.2, n=2, gap=1.0)}, size="wide")
# ============ l12 Vidura's meaning: the well is our body; the snake, time (big moment: the wheel of time) ============
shot("body", at("l12",0), "palace_night",
     [KG(x=KX, support="stool", pose="sit", face=-1, adjust=dict(SAD, eye=1.0), actions=[["pose",0.6,0.8,{"nod":6,"brow":1.6},"soft"]] + BLINK(1.4))],
     cam=[[0,KX,PN-HEAD+60,4.6,900,"lin"],[1,KX,PN-HEAD+60,5.0,900,"inout"]], before=[ST(KX, PN)], size="closeup", fx={"glints":tears()})
TIME = rel("l12",7,"l12",9)
shot("the snake time", at("l12",7), "cosmic", [],
     cam=[[0,540,CO-450,2.0,960,"lin"],[1,540,CO-450,2.3,960,"inout"]],
     fx={"glints":snake(cx=540, cy=CO-700, s=1.3, at_=TIME) + [g(540 + 210 * math.cos(i / 22 * 6.283), CO - 450 + 210 * math.sin(i / 22 * 6.283), 16, (0.45,0.8,0.4), base=0.8, peak=0.2, period=2.0, phase=i * 0.09, on=[round(TIME + i * 0.02, 2), 99]) for i in range(22)]},
     after=[["bloom",TIME,1.2,540,960,620,0.22]], size="wide")
shot("the year", at("l13",0), "cosmic", [],
     cam=[[0,540,CO-450,1.6,960,"lin"],[1,540,CO-450,1.75,960,"inout"]],
     fx={"glints":[g(540 + 270 * math.cos(i / 12 * 6.283 - 1.571), CO - 450 + 270 * math.sin(i / 12 * 6.283 - 1.571), 14, WHITE, base=1.0, gain=2.0, on=[round(0.2 + i * 0.08, 2), 99]) for i in range(12)] +
                  [g(540 + 150 * math.cos(i / 6 * 6.283 - 1.571), CO - 450 + 150 * math.sin(i / 6 * 6.283 - 1.571), 16, PALE, base=1.0, gain=2.0, on=[round(0.1 + i * 0.1, 2), 99]) for i in range(6)]}, size="wide")
DN = rel("l13",5,"l13",5)
shot("days nights", at("l13",5), "palace_night", [KG(x=KX, support="stool", pose="sit", face=-1, adjust=SAD)],
     cam=[[0,560,PN-420,2.6,960,"lin"],[1,560,PN-430,2.8,960,"inout"]], before=[ST(KX, PN)],
     fx={"glints":[g(300 + i * 45, PN - 640, 16, WHITE if i % 2 == 0 else DARKM, base=1.0, peak=0.3, period=1.0, on=[round(i * 0.11, 2), 99]) for i in range(11)]}, size="medium")
# ============ l14 and the honey? every small pleasure we chase ============
shot("FLIP honey q", at("l14",0), "cosmic", hanging(HAPPY), cam=[[0,600,1000,5.0,960,"lin"],[1,600,1000,5.6,960,"inout"]],
     fx={"glints":comb(size=44)}, size="insert", after=[["bloom",0.3,1.0,540,960,380,0.2]])
shot("we chase", at("l14",3), "forest_clearing",
     [MAN(x=300, pose="stand", adjust=dict(HAPPY, arm_near=[80,20], hn=1), actions=[["walk",0.0,2.2,{"from":280,"to":620}]])],
     cam=[[0,400,FC,2.3,FEET+10,"lin"],[1,620,FC,2.3,FEET+10,"inout"]],
     fx={"spark":{"size":40,"color":HONEY,"flutter":0.4,"trail":0.3,"path":[[0,560,FC-300],[2.4,900,FC-330,{"ease":"inout","arc":30}]],"gkeys":[[0,1.6],[2.4,1.8]]}},
     after=[["grass",1.5,3,1545,-300,1400,9,2.0]], size="wide")
# ============ l15 source card (plain dark, >= 7.5 s), then loop ============
shot("card", at("l15",0,0.3), "cosmic", [],
     cam=[[0,540,CO,1.5,1595,"lin"],[1,540,CO,1.62,1595,"inout"]], verse_card="l15",
     fx={"spark":{"size":26,"color":HONEY,"flutter":1.2,"trail":0.4,"gain":0.9,"path":[[0,480,1150],[7.5,600,1100,{"ease":"inout"}]]}})
S.append({"name":"FLIP loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["FLIP loop"] = {"cam":[[0,HX,740,2.52,960,"lin"],[0.9,HX,740,2.4,960,"inout"],[1,HX,740,2.4,960,"lin"]],
                   "glints":walls() + creeper() + snake() + comb()}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

#!/usr/bin/env python3
"""Short s042 (ENGLISH): why does God bless him, but never you? -> Gita 9.29 (the same am I to all beings; none hateful, none
dear; those who worship me with devotion are in me, and I in them).
Idea-object: a RAIN OF LIGHT, soft gold drops falling straight down on every figure (columns of glints whose twinkle phase
runs downward, so a bright drop travels down each column). From Arjuna's side the other man's fall looks heavier; on "same"
a high wide shows the two falls exactly alike; on "in them" the rain pours into Arjuna's lifted face and palm and his chest
flares. The other warrior is unnamed: modern illustration, not a Mahabharata event.
Structure copied from build_s039.py (helpers) and build_s036.py (palace_night staging). Every cut hangs on a word time."""
import json, sys, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s042"
FEET = 1425; HEAD = 262
PN, FA, GA, CO = 1470, 1450, 1470, 1450            # floors: palace_night forest_ashram gold_army cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}     # the other warrior (unnamed)
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
UP = {"smile":0.4,"nod":-9,"brow":0.6,"lean":-2}; LIFT = {"smile":1.0,"nod":-10,"brow":0.2,"lean":-2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
PALM = {"arm_near":[38,92],"hn":1}; KPALM = {"arm_near":[80,16],"hn":1}; CUP = {"arm_near":[70,70],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.80, 0.42); WARM = (1.0, 0.88, 0.60); COOL = (0.80, 0.93, 1.0)

def rain(x, floor, heavy=0.5, half=70, size=9, gain=1.4, seed=0, on=None, top=560, step=14, color=GOLD, face_gap=True):
    """a fall of gold drops over the figure standing at world x on `floor`. heavy 0..1: columns, drop rate, size, gain.
    Inner columns stop on the head (the rain lands on him); outer ones run to the ground."""
    R = random.Random(seed); n = 2 + round(heavy * 6); per = 1.2 - 0.75 * heavy; speed = 640.0
    sz = round(size * 1.9 * (0.95 + 0.35 * heavy)); gn = 1.7 * gain * (0.95 + 0.35 * heavy)
    out = []
    for i in range(n):
        dx = -half + 2 * half * (i + 0.5) / n + R.uniform(-6, 6)
        off = R.random(); y0 = floor - top; y1 = floor - (305 if (face_gap and abs(dx) < 22) else 12)
        y = y0
        while y <= y1:
            u = (y - y0) / max(1.0, y1 - y0)
            g = {"world":[round(x + dx, 1), round(y, 1)],"size":sz,"base":0.28,"peak":1.0,"period":round(per, 3),
                 "phase":round(off - (y - y0) / (speed * per), 4),"color":color,"gain":round(gn * (0.7 + 0.3 * min(1.0, u * 2.5)), 3)}
            if on: g["on"] = list(on)
            out.append(g); y += step
        h = {"world":[round(x + dx, 1), round((y0 + y1) / 2, 1)],"size":round(90 + 120 * heavy),"base":0.10 + 0.08 * heavy,"peak":0.0,
             "period":1e4,"color":color}
        if on: h["on"] = list(on)
        out.append(h)
    return out
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
def heart(who="arjuna", size=60, base=0.6, **k):
    return [dict({"who":who,"joint":"heart","size":size,"base":base,"peak":0.4,"period":1.8,"color":WARM,"gain":1.6}, **k),
            dict({"who":who,"joint":"heart","size":size * 3,"base":base * 0.3,"peak":0.1,"period":1.8,"color":WARM}, **k)]
def palm(who="arjuna", size=50, **k):
    return [dict({"who":who,"joint":"hand","dx":4,"dy":-12,"size":size,"base":0.9,"peak":0.4,"period":1.6,"color":GOLD,"gain":1.8}, **k),
            dict({"who":who,"joint":"hand","dx":4,"dy":-12,"size":size * 2.2,"base":0.25,"peak":0.1,"period":1.6,"color":GOLD}, **k)]
def fxs(gl, sp=None, **k):
    d = {"glints":gl, **k}
    if sp: d["spark"] = sp
    return d

# ============ HOOK (palace_night): two falls; his is thin, the other man's looks heavy ============
AX, OX = 440, 650
def open_cast(t_up=0.15):
    return [A(x=AX, pose="stand", speech=False, adjust=dict(WORRY),
              actions=[["pose",t_up,0.35,UP,"soft"],["pose",t_up + 0.9,0.35,{"nod":6,"brow":1.4,"smile":-0.5},"soft"]] + BLINK(1.9)),
            G(x=OX, face=-1, pose="stand", adjust=dict(HAPPY), actions=BLINK(1.2))]
OPEN_CAM = [[0,545,PN-215,3.1,960,"lin"],[1,545,PN-215,3.3,960,"inout"]]
OPEN_GL = rain(AX, PN, heavy=0.1, half=40, seed=1) + rain(OX, PN, heavy=0.95, half=78, seed=2)
shot("two falls", 0, "palace_night", open_cast(), cam=OPEN_CAM, fx=fxs(OPEN_GL), size="medium")
shot("him", at("l01",4), "palace_night",
     [G(x=OX, face=-1, pose="stand", adjust=dict(HAPPY), actions=[["pose",0.2,0.5,{"nod":-6,"smile":1.0},"soft"]] + BLINK(0.9))],
     cam=[[0,OX-10,PN-HEAD+10,5.4,820,"lin"],[1,OX-10,PN-HEAD+10,5.8,820,"inout"]],
     fx=fxs(rain(OX, PN, heavy=1.0, half=80, size=7, seed=3)), size="closeup")
shot("never you", at("l01",6), "palace_night",
     [A(x=AX, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.1,0.4,UP,"soft"],["pose",0.9,0.5,SAD,"soft"]] + BLINK(1.5))],
     cam=[[0,AX+10,PN-HEAD+8,6.4,800,"lin"],[1,AX+10,PN-HEAD+8,6.0,800,"out"]],
     fx=fxs(rain(AX, PN, heavy=0.1, half=40, size=7, seed=4)), size="closeup")
# ============ his life looks easy; yours feels like a test ============
shot("easy", at("l02",0), "palace_night",
     [G(x=OX, face=-1, pose="stand", adjust=dict(HAPPY, **CUP), actions=BLINK(0.8))],
     cam=[[0,OX-60,PN-200,7.0,1000,"lin"],[1,OX-58,PN-202,7.4,1000,"inout"]],
     fx=fxs(palm("dhrishtadyumna", size=64) + rain(OX - 50, PN + 60, heavy=1.0, half=50, size=6, seed=5, top=500, face_gap=False)), size="insert")
shot("test", at("l02",4), "palace_night",
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **PALM), actions=[["pose",0.4,0.5,{"nod":14,"brow":1.4},"soft"]] + BLINK(1.3))],
     cam=[[0,500,PN,2.5,FEET,"lin"],[1,490,PN-8,2.6,FEET,"inout"]],
     fx=fxs(rain(480, PN, heavy=0.15, half=45, size=10, seed=6) + palm(size=34)), size="full")
# ============ his house, his job, his luck: his fall gets heavier on each word ============
H2, H3 = rel("l03",0,"l03",2), rel("l03",0,"l03",4)
shot("house job luck", at("l03",0), "palace_night",
     [G(x=560, pose="stand", adjust=dict(HAPPY), actions=[["pose",H2,0.4,{"nod":-5},"soft"],["pose",H3,0.4,{"nod":-8,"smile":1.0},"soft"]] + BLINK(0.6))],
     cam=[[0,560,PN-215,3.7,960,"lin"],[1,560,PN-220,4.0,960,"inout"]],
     fx=fxs(rain(560, PN, heavy=0.45, half=60, seed=7) + rain(560, PN, heavy=0.7, half=74, seed=8, on=[H2, 99])
            + rain(560, PN, heavy=1.0, half=88, seed=9, on=[H3, 99])), size="medium")
# ============ forest_ashram: easy to think God picked a side ============
shot("picked side", at("l04",0), "forest_ashram",
     [A(x=380, pose="stand", speech=False, adjust=dict(TENSE), actions=[["walk",0.0,1.4,{"from":380,"to":470}]] + BLINK(1.6))],
     cam=[[0,470,FA,2.3,FEET,"lin"],[1,500,FA-8,2.4,FEET,"inout"]],
     fx=fxs(rain(470, FA, heavy=0.15, half=45, size=12, seed=10) + rain(690, FA, heavy=0.9, half=70, size=12, seed=11)), size="wide")
shot("picked", at("l04",4), "forest_ashram",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(TENSE), actions=[["pose",0.2,0.4,UP,"soft"]] + BLINK(0.9))],
     cam=[[0,490,FA-HEAD+6,6.2,780,"lin"],[1,490,FA-HEAD+6,6.6,780,"inout"]],
     fx=fxs(rain(500, FA, heavy=0.15, half=40, size=7, seed=12)), size="closeup")
# ============ Krishna answered that in one sentence about himself ============
shot("krishna", at("l05",0), "forest_ashram",
     [K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,0.9,{"from":700,"to":640}],["open_palms",1.0,0.6,{},"soft"]] + BLINK(1.7))],
     cam=[[0,620,FA,2.6,FEET,"lin"],[1,610,FA-8,2.7,FEET,"inout"]],
     fx=fxs([crown("krishna")] + rain(640, FA, heavy=0.5, half=60, size=10, seed=13)), size="full")
shot("sentence", at("l05",5), "forest_ashram",
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.3,0.5,{"nod":0,"brow":0.4},"soft"]] + BLINK(0.8))],
     cam=[[0,500,FA-215,3.6,980,"lin"],[1,505,FA-218,3.8,980,"inout"]],
     fx=fxs(rain(470, FA, heavy=0.2, half=46, seed=14)), size="medium")
# ============ "I am the same to all beings": the high wide shows both falls exactly alike ============
shot("i am", at("l06",0), "forest_ashram",
     [K(x=600, face=-1, pose="stand", adjust=CALM, actions=BLINK(0.8))],
     cam=[[0,596,FA-HEAD+6,6.0,800,"lin"],[1,596,FA-HEAD+6,6.4,800,"inout"]],
     fx=fxs([crown("krishna", size=90, base=0.22)] + rain(600, FA, heavy=0.5, half=50, size=7, seed=15)), size="closeup")
SM = rel("l06",3,"l06",3)
SAME = dict(heavy=0.6, half=66, size=13, gain=1.5)
shot("same", at("l06",3), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(UP), actions=BLINK(0.9)),
      G(x=650, face=-1, pose="stand", adjust=dict(CALM), actions=BLINK(1.3))],
     cam=[[0,540,PN-60,2.2,1060,"lin"],[1,540,PN-60,2.3,1060,"inout"]],
     fx=fxs(rain(430, PN, seed=16, **SAME) + rain(650, PN, seed=16, **SAME)
            + [{"world":[540, PN-470],"size":120,"base":0.15,"peak":0.0,"period":1e4,"color":GOLD,"at":[SM + 0.05],"flash":1.0,"gain":1.4}]),
     size="wide", after=[["bloom",SM + 0.05,1.2,540,1150,620,0.22]])
# ============ gold_army: no one is hateful to me, and no one is dear ============
shot("no one hateful", at("l07",0), "gold_army",
     [A(x=470, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.5,0.5,{"nod":-4,"brow":0.6},"soft"]] + BLINK(1.2))],
     cam=[[0,480,GA-210,3.5,1000,"lin"],[1,482,GA-212,3.7,1000,"inout"]],
     fx=fxs(rain(470, GA, heavy=0.6, half=66, seed=17, color=WARM)), size="medium")
shot("no one dear", at("l07",6), "gold_army",
     [K(x=600, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.0))],
     cam=[[0,580,GA,2.4,FEET+30,"lin"],[1,585,GA-8,2.5,FEET+30,"inout"]],
     fx=fxs([crown("krishna")] + rain(600, GA, heavy=0.6, half=66, size=11, seed=18, color=WARM)), size="full")
# ============ forest_ashram: those who worship me with devotion are in me ============
NM = 0.3
shot("worship", at("l08",0), "forest_ashram",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM), actions=[["namaste",NM,0.9,{},"soft"]] + BLINK(1.8))],
     cam=[[0,520,FA,2.5,FEET,"lin"],[1,520,FA-6,2.6,FEET,"inout"]],
     fx=fxs(rain(520, FA, heavy=0.6, half=66, size=11, seed=19) + rain(520, FA, heavy=0.4, half=50, size=11, seed=20, on=[NM + 0.8, 99])), size="full")
shot("devotion", at("l08",5), "forest_ashram",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM), actions=[["namaste",-1.0,0.1,{},"soft"]])],
     cam=[[0,530,FA-170,6.8,960,"lin"],[1,530,FA-172,7.0,960,"lin"]],
     fx=fxs(heart(size=56, base=0.7) + rain(520, FA, heavy=0.6, half=60, size=6, seed=21)), size="insert")
# ============ cosmic: BIG MOMENT "and I am also in them" -- the rain pours into his lifted face and palm ============
TH = rel("l09",0,"l09",5)
shot("in them", at("l09",0), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.2,0.6,dict(LIFT, **PALM),"soft"]] + BLINK(TH + 0.9))],
     cam=[[0,545,CO-215,3.3,960,"lin"],[1,545,CO-215,3.55,960,"inout"]],
     fx={"glints": rain(540, CO, heavy=0.6, half=70, seed=22) + rain(540, CO, heavy=1.0, half=90, size=11, seed=23, on=[TH - 0.6, 99])
                   + heart(size=40, base=0.4, at=[TH + 0.05], flash=1.0),
         "spark":{"size":30,"color":WARM,"trail":0.1,"flutter":0,"t_in":0.01,
                  "path":[[0,{"who":"arjuna","joint":"heart"}],[9,{"who":"arjuna","joint":"heart"}]],
                  "gkeys":[[0.0,0.2],[TH,0.3],[TH + 0.35,2.6],[TH + 1.3,1.2]]}},
     size="medium", after=[["bloom",TH + 0.05,1.6,540,1000,560,0.28]])
# ============ so nobody is left out; the door is devotion ============
shot("nobody", at("l10",0), "cosmic",
     [G(x=430, pose="stand", adjust=dict(CALM), actions=BLINK(1.0)),
      A(x=660, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.4,0.5,{"smile":1.0,"nod":-3},"soft"]] + BLINK(1.4))],
     cam=[[0,545,CO,2.3,FEET,"lin"],[1,545,CO-8,2.4,FEET,"inout"]],
     fx=fxs(rain(430, CO, seed=24, **SAME) + rain(660, CO, seed=24, **SAME)), size="wide")
shot("door", at("l10",5), "palace_night",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",0.5,0.5,{"smile":1.0,"nod":-4},"soft"]] + BLINK(1.1))],
     cam=[[0,495,PN-200,3.8,1000,"lin"],[1,495,PN-203,4.1,1000,"inout"]],
     fx=fxs(palm(size=46) + heart(size=44, base=0.5) + rain(500, PN, heavy=0.6, half=66, seed=25)), size="medium")
# ============ gold_army: not a promise of an easy life ============
shot("not easy", at("l11",0), "gold_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM), actions=[["walk",0.0,2.0,{"from":360,"to":480}]] + BLINK(1.4))],
     cam=[[0,470,GA,2.3,FEET+30,"lin"],[1,510,GA-8,2.4,FEET+30,"inout"]],
     fx=fxs(rain(480, GA, heavy=0.45, half=60, size=12, seed=26, color=WARM)), size="wide")
shot("easy life", at("l11",7), "gold_army",
     [A(x=480, face=-1, pose="stand", speech=False, adjust={"brow":0.8,"smile":0.3}, actions=[["pose",0.3,0.4,{"nod":-2},"soft"]] + BLINK(0.7))],
     cam=[[0,470,GA-HEAD+8,6.2,800,"lin"],[1,470,GA-HEAD+8,5.8,800,"out"]],
     fx=fxs(rain(480, GA, heavy=0.45, half=44, size=7, seed=27, color=WARM) + heart(size=30, base=0.4)), size="closeup")
# ============ palace_night: turn to him with devotion, and he is in you (resolved: steady, quiet) ============
shot("turn", at("l12",0), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.3,0.7,dict(LIFT, **PALM),"soft"]] + BLINK(1.6))],
     cam=[[0,560,PN-120,2.8,1080,"lin"],[1,556,PN-125,2.95,1080,"inout"]],
     fx=fxs(rain(560, PN, heavy=0.55, half=64, size=11, seed=28) + heart(size=40, base=0.5)), size="full")
shot("in you", at("l12",5), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(LIFT), actions=BLINK(0.8))],
     cam=[[0,548,PN-HEAD+20,5.6,760,"lin"],[1,548,PN-HEAD+20,6.0,760,"inout"]],
     fx=fxs(rain(560, PN, heavy=0.45, half=46, size=7, seed=29) + heart(size=36, base=0.6)), size="closeup")
# ============ verse card (plain dark) + loop ============
shot("card", at("l12",9,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l13",
     fx={"spark":{"size":22,"color":WARM,"flutter":0,"trail":0.5,"gain":0.8,"path":[[0,540,1000,{"ease":"lin"}],[7.5,540,1180,{"ease":"inout"}]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,545,PN-215,3.3,960,"lin"],[0.9,545,PN-215,3.1,960,"inout"],[1,545,PN-215,3.1,960,"lin"]], "glints":OPEN_GL}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

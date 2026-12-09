#!/usr/bin/env python3
"""Short s035 (ENGLISH) shot plan: two hours stuck, but you still won't ask? -> Gita 2.7 (Arjuna: teach me) + 4.34
(learn by bowing, asking, serving; the wise will teach you).
Idea-object: a KNOT OF LIGHT (cyan-white tangled strands) in Arjuna's hands. It pulls tighter each time he hides it;
on "teach me" the first strands slip loose; on "will teach you" the knot opens into one straight line of light.
The elder behind him (drona, unnamed) is a modern illustration, not a Mahabharata event. Office link = narrator's reading.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s035"
FEET = 1425; HEAD = 262
GA, BF, FA, CO = 1470, 1462, 1450, 1450            # floors: gold_army battlefield forest_ashram cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SHAME = {"brow":1.6,"smile":-0.6,"nod":16,"lean":4}; HEADUP = {"smile":0.8,"nod":-6,"brow":0.2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
HOLD = {"arm_near":[38,92],"hn":1}                  # knot held at the chest, turned over in the hand
TWIST = {"arm_near":[44,84],"hn":2}                 # twisting it tighter
FIST = {"arm_near":[28,36],"hn":0}                  # hidden at the hip
OFFER = {"arm_near":[84,14],"arm_far":[84,14],"hn":1,"hf":1}     # both hands held out
KPALM = {"arm_near":[80,16],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
KC = (0.62, 0.94, 1.0); KC2 = (0.85, 0.98, 1.0); GOLD = (1.0, 0.80, 0.42); COOL = (0.80, 0.93, 1.0)
OFFS = [(-22,-8),(14,-20),(26,4),(-6,14),(4,-2),(-18,-26),(20,22),(-28,12)]
def knot(size=60, spread=1.0, gain=1.7, halo=2.5, who="arjuna", dx=4, dy=-12, offs=None, gone=None):
    """tangled strands of light (8 small glints) + halo; gone = {strand index: shot-relative time it slips away}"""
    out = []
    for i, (ox, oy) in enumerate(OFFS):
        g = {"who":who,"joint":"hand","dx":dx + ox*spread*size/60,"dy":dy + oy*spread*size/60,"size":round(size*0.75),
             "base":1.0,"peak":0.5,"period":1.3 + 0.17*i,"phase":i*0.21,"color":KC if i % 2 else KC2,"gain":gain}
        if gone and i in gone: g["on"] = [-1, gone[i]]
        out.append(g)
    out.append({"who":who,"joint":"hand","dx":dx,"dy":dy,"size":round(size*halo),"base":0.42,"peak":0.10,"period":2.4,"color":KC,"gain":1.0})
    return out
def line(size=60, n=9, length=220, who="arjuna", dx=4, dy=-12, on=None, gain=1.8, step=0.0):
    """the knot opened: one straight line of light (n glints in a row); step = stagger of their 'on' times"""
    out = []
    for i in range(n):
        g = {"who":who,"joint":"hand","dx":dx - length/2 + i*length/(n-1),"dy":dy,"size":round(size*0.7),
             "base":1.05,"peak":0.35,"period":2.0,"phase":i*0.08,"color":KC2,"gain":gain}
        if on is not None: g["on"] = [on + i*step, 99]
        out.append(g)
    h = {"who":who,"joint":"hand","dx":dx,"dy":dy,"size":round(size*3.0),"base":0.42,"peak":0.1,"period":2.4,"color":KC,"gain":1.0}
    if on is not None: h["on"] = [on, 99]
    return out + [h]
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
def army(xs, y, size=80, base=0.22, **k):
    return [dict({"world":[x, y + (i % 3)*18],"size":size,"base":base,"peak":0.10,"period":3.0,"phase":i*0.27,"color":GOLD}, **k) for i, x in enumerate(xs)]

# ============ HOOK (gold_army ranks): Arjuna twists the knot tighter; the elder stands behind ============
OPEN_CAST = lambda: [A(x=520, pose="stand", speech=False, adjust=dict(WORRY, **HOLD),
                       actions=[["pose",0.5,0.5,dict(TENSE, **TWIST),"soft"],["pose",1.3,0.5,dict(WORRY, **HOLD),"soft"]] + BLINK(1.0))]
OPEN_CAM = [[0,530,GA-190,4.8,1180,"lin"],[1,528,GA-190,5.1,1180,"inout"]]
OPEN_FX = lambda: {"glints":knot(78, 1.0) + army([700, 790], GA - 170, 70, base=0.16)}
shot("knot", 0, "gold_army", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), size="medium")
shot("wont ask", at("l01",3), "gold_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(TENSE, **TWIST), actions=[["pose",0.3,0.5,{"nod":14,"brow":2.4},"soft"]] + BLINK(0.9))],
     cam=[[0,500,GA-HEAD+4,6.5,800,"lin"],[1,500,GA-HEAD+4,6.0,800,"out"]],
     fx={"glints":knot(46, 0.7, gain=1.4)}, size="closeup")
# ============ the answer is one desk away (the elder two steps behind); asking feels like losing ============
shot("answer", at("l02",0), "gold_army",
     [G("drona", x=330, pose="stand", adjust=CALM, actions=BLINK(1.0)),
      A(x=590, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",0.6,0.5,dict(TENSE, **TWIST),"soft"]])],
     cam=[[0,470,GA,2.15,1600,"lin"],[1,480,GA-10,2.25,1600,"inout"]],
     fx={"glints":knot(66, 0.9, halo=3.2) + [crown("drona", size=80, base=0.12)] + army([140, 760, 880, 960], GA - 140, 80, base=0.18)}, size="wide")
shot("one desk", at("l02",3), "gold_army",
     [G("drona", x=520, pose="stand", adjust=dict(CALM, nod=4), actions=[["pose",0.4,0.6,{"smile":0.8,"nod":-2},"soft"]] + BLINK(1.4))],
     cam=[[0,560,GA-210,2.8,960,"lin"],[1,550,GA-212,3.0,960,"inout"]],
     fx={"glints":[crown("drona", size=120, base=0.22)]}, size="medium")
shot("asking", at("l02",6), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(TENSE, **TWIST), actions=[["pose",0.6,0.5,dict(SHAME, **TWIST),"soft"]])],
     cam=[[0,500,GA-190,7.2,1250,"lin"],[1,504,GA-192,7.6,1250,"inout"]],
     fx={"glints":knot(58, 0.55, gain=1.9)}, size="insert")
shot("losing", at("l02",9), "gold_army",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **FIST), actions=[["walk",0.0,0.9,{"from":520,"to":470}]] + BLINK(0.5))],
     cam=[[0,490,GA-170,3.2,960,"lin"],[1,480,GA-172,3.0,960,"out"]],
     fx={"glints":knot(44, 0.45, gain=1.3)}, size="medium")
# ============ battlefield: the greatest warrior of his age ============
shot("now hear", at("l03",0), "battlefield",
     [A(x=480, pose="stand", speech=False, adjust=dict(SAD, **FIST), actions=BLINK(1.0))],
     cam=[[0,500,BF,2.2,1600,"lin"],[1,490,BF-10,2.3,1600,"inout"]],
     fx={"glints":knot(60, 0.5, halo=3.4, gain=1.6), "wind":{"gain":0.06}}, size="wide")
shot("warrior", at("l03",3), "battlefield",
     [A(x=540, pose="stand", speech=False, adjust=dict(SAD, **HOLD), actions=[["pose",0.6,0.6,{"nod":10},"soft"]])],
     cam=[[0,540,BF-60,2.6,1500,"lin"],[1,540,BF-80,2.8,1500,"inout"]],
     fx={"glints":knot(56, 0.6) + [crown("arjuna", size=90, base=0.12)]}, size="full")
# ============ Arjuna (2.7) to Krishna ============
shot("my heart", at("l04",0), "battlefield",
     [A(x=430, pose="stand", adjust=dict(SAD, **HOLD), actions=BLINK(1.2)),
      K(x=680, face=-1, pose="stand", speech=False, adjust=CALM, actions=BLINK(1.8))],
     cam=[[0,555,BF,2.3,1580,"lin"],[1,555,BF-10,2.4,1580,"inout"]],
     fx={"glints":knot(54, 0.6) + [crown("krishna", size=90, base=0.12)]}, size="full")
shot("my mind", at("l04",7), "battlefield",
     [A(x=480, pose="stand", adjust=dict(TENSE, **TWIST), actions=[["pose",0.5,0.6,{"brow":2.6,"nod":12},"soft"]] + BLINK(1.4))],
     cam=[[0,482,BF-HEAD+20,5.4,840,"lin"],[1,482,BF-HEAD+20,5.9,840,"inout"]],
     fx={"glints":knot(50, 0.5, gain=1.5)}, size="closeup")
shot("tell me", at("l05",0), "battlefield",
     [A(x=470, pose="stand", adjust=dict(WORRY, **HOLD), actions=[["pose",0.4,0.6,{"nod":2,"brow":1.4},"soft"]]),
      K(x=640, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,560,BF-205,2.5,940,"lin"],[1,550,BF-205,2.7,940,"inout"]],
     fx={"glints":knot(56, 0.6) + [crown("krishna", size=90, base=0.14)]}, size="medium")
shot("disciple", at("l05",7), "battlefield",
     [A(x=440, pose="kneel", adjust=dict(SAD, nod=16), actions=[["pose",0.4,0.8,{"nod":22,"lean":5},"soft"]]),
      K(x=650, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM))],
     cam=[[0,550,BF,2.4,1560,"lin"],[1,550,BF-10,2.5,1560,"inout"]],
     fx={"glints":[crown("krishna", size=110, base=0.2)]
                 + [{"world":[480 + ox*0.7, BF - 150 + oy*0.7],"size":34,"base":0.85,"peak":0.5,"period":1.3+0.17*i,"color":KC2,"gain":1.6} for i,(ox,oy) in enumerate(OFFS)]
                 + [{"world":[480, BF - 150],"size":160,"base":0.3,"peak":0.1,"period":2.4,"color":KC}]}, size="full")
TM = rel("l05",11,"l05",11)
shot("teach me", at("l05",11), "battlefield",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, **OFFER), actions=[["pose",TM+0.3,0.6,{"brow":0.4,"nod":4},"soft"]])],
     cam=[[0,535,BF-205,4.6,1250,"lin"],[1,540,BF-205,5.0,1250,"inout"]],
     fx={"glints":knot(60, 0.8, gone={0:TM+0.3, 5:TM+0.6}) + line(60, n=3, length=60, dx=-110, on=TM+0.35, step=0.15)}, size="insert")
# ============ said in grief, before two armies; Krishna answered ============
shot("grief", at("l06",0), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=dict(SAD, **OFFER), actions=BLINK(0.8)),
      K(x=650, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,520,BF,2.1,1600,"lin"],[1,535,BF-10,2.2,1600,"inout"]],
     fx={"glints":knot(66, 0.8, halo=3.2, gone={0:-1, 5:-1}) + army([120, 200, 880, 960], BF - 140, 80, base=0.18)}, size="wide")
shot("two armies", at("l06",5), "battlefield",
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(SAD, **OFFER))],
     cam=[[0,540,BF,2.0,1620,"lin"],[1,540,BF-10,1.9,1620,"inout"]],
     fx={"glints":knot(70, 0.8, halo=3.4, gone={0:-1, 5:-1}) + army([80, 160, 240, 840, 920, 1000], BF - 120, 70, base=0.16)}, size="wide")
shot("answered", at("l06",8), "battlefield",
     [K(x=560, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.3,0.7,{},"soft"]] + BLINK(0.9))],
     cam=[[0,560,BF-HEAD+30,4.4,880,"lin"],[1,560,BF-HEAD+30,4.8,880,"inout"]],
     fx={"glints":[crown("krishna", size=120, base=0.2, at=[0.4])]}, size="closeup")
# ============ forest_ashram: Krishna 4.34a; learn by bowing, asking, serving ============
shot("bowing", at("l07",0), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, **HOLD), actions=[["pose",0.3,0.7,{"nod":24,"lean":5},"soft"]]),
      K(x=660, face=-1, pose="stand", adjust=dict(CALM, **KPALM))],
     cam=[[0,545,FA,2.3,1580,"lin"],[1,540,FA-10,2.4,1580,"inout"]],
     fx={"glints":knot(56, 0.8, gone={0:-1, 5:-1}) + [crown("krishna", size=90, base=0.14)]}, size="full")
AS = rel("l07",4,"l07",5)
shot("by asking", at("l07",4), "forest_ashram",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, **OFFER), actions=[["pose",AS,0.5,dict(CALM, nod=2),"soft"]] + BLINK(0.2))],
     cam=[[0,520,FA-205,3.0,940,"lin"],[1,525,FA-205,3.2,940,"inout"]],
     fx={"glints":knot(56, 0.9, gone={0:-1, 5:-1, 2:AS+0.1, 7:AS+0.3}) + line(56, n=5, length=110, dx=-95, on=AS+0.15, step=0.12)}, size="medium")
shot("serving", at("l07",6), "forest_ashram",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["walk",0.0,1.2,{"from":360,"to":450}]]),
      K(x=680, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,480,FA,2.1,1600,"lin"],[1,520,FA-10,2.2,1600,"inout"]],
     fx={"glints":knot(66, 1.0, halo=3.2, gone={0:-1, 5:-1, 2:-1, 7:-1}) + line(66, n=5, length=130, dx=-110)}, size="wide")
# ============ 4.34b: the wise, who see the truth, will teach you (BIG MOMENT on "teach") ============
shot("the wise", at("l08",0), "forest_ashram",
     [K(x=600, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.0))],
     cam=[[0,600,FA-30,2.6,1500,"lin"],[1,595,FA-40,2.8,1500,"inout"]],
     fx={"glints":[crown("krishna", size=130, base=0.24)]}, size="full")
shot("the truth", at("l08",2), "cosmic",
     [K(x=560, face=-1, pose="stand", adjust={"smile":0.4}, actions=BLINK(1.2))],
     cam=[[0,560,CO-HEAD+30,5.2,860,"lin"],[1,560,CO-HEAD+30,5.6,860,"inout"]],
     fx={"glints":[crown("krishna", size=120, base=0.2)]}, size="closeup")
TE = rel("l08",6,"l08",7)                                              # "teach", shot-relative
shot("teach you", at("l08",6), "cosmic",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["pose",TE+0.3,0.6,{"smile":1.0,"nod":-4},"soft"]]),
      K(x=650, face=-1, pose="stand", adjust={"smile":0.3}, actions=[["pose",TE-0.4,0.4,{"arm_near":[88,10],"hn":1},"soft"],["pose",TE,0.4,{"smile":0.85},"soft"]])],
     cam=[[0,545,CO-205,2.6,940,"lin"],[1,545,CO-205,2.6,940,"lin"]],
     fx={"glints":knot(60, 0.9, gone={0:-1, 5:-1, 2:-1, 7:-1, 1:TE, 3:TE+0.12, 4:TE+0.24, 6:TE+0.36})
                 + line(60, n=9, length=220, on=TE, step=0.07, gain=2.0) + [crown("krishna", size=90, base=0.12)],
         "spark":{"size":26,"color":KC,"trail":0.5,"flutter":0.3,"t_in":TE-0.05,"t_out":TE+1.4,
                  "path":[[TE-0.05,{"who":"arjuna","joint":"hand","dx":-106,"dy":-12}],[TE+0.6,{"who":"arjuna","joint":"hand","dx":114,"dy":-12}]],
                  "gkeys":[[TE-0.05,0.0],[TE+0.25,2.0],[TE+1.2,0.9]]}},
     size="medium", after=[["bloom",TE,1.6,540,1000,520,0.28]])
# ============ the line of light; carried to work (narrator's reading) ============
shot("about wisdom", at("l09",0), "forest_ashram",
     [A(x=500, pose="stand", speech=False, adjust=dict(HAPPY, **HOLD), actions=BLINK(0.6) + [["pose",1.0,0.6,{"smile":1.0,"nod":-6},"soft"]])],
     cam=[[0,508,FA-HEAD+20,5.0,840,"lin"],[1,508,FA-HEAD+20,5.5,840,"inout"]],
     fx={"glints":line(48, n=9, length=170)}, size="closeup")
shot("carry it", at("l09",5), "gold_army",
     [A(x=330, pose="stand", speech=False, adjust=dict(HEADUP, **HOLD), actions=[["walk",0.0,1.6,{"from":330,"to":460}]]),
      G("drona", x=700, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,480,GA,2.1,1600,"lin"],[1,540,GA-10,2.2,1600,"inout"]],
     fx={"glints":line(70, n=9, length=220, gain=2.0) + [crown("drona", size=80, base=0.12)] + army([140, 900, 980], GA - 140, 70, base=0.16)}, size="wide")
shot("not losing", at("l10",0), "gold_army",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["pose",0.5,0.6,{"smile":0.9,"nod":-2},"soft"]]),
      G("drona", x=660, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=[["pose",0.8,0.6,{"smile":1.0},"soft"]])],
     cam=[[0,560,GA-205,2.6,960,"lin"],[1,565,GA-205,2.8,960,"inout"]],
     fx={"glints":line(60, n=9, length=200) + [crown("drona", size=90, base=0.14)]}, size="medium")
shot("walk over", at("l10",4), "gold_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(HEADUP, **HOLD), actions=[["walk",0.0,0.9,{"from":380,"to":470}]]),
      G("drona", x=650, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,520,GA,2.3,1580,"lin"],[1,540,GA-10,2.4,1580,"inout"]],
     fx={"glints":line(66, n=9, length=210, gain=2.0)}, size="full")
# ============ verse card (plain dark) + loop ============
shot("card", at("l10",6,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l11",
     fx={"spark":{"size":22,"color":KC,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,528,GA-190,5.1,1180,"lin"],[0.9,530,GA-190,4.8,1180,"inout"],[1,530,GA-190,4.8,1180,"lin"]],
              "glints":knot(78, 1.0) + army([700, 790], GA - 170, 70, base=0.16)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

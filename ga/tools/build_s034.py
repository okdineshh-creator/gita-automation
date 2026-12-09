#!/usr/bin/env python3
"""Short s034 (ENGLISH) shot plan: back from Goa, but sadder than before you left? -> Gita 5.22
(delights born of contact are wombs of pain; they have a beginning and an end; the wise do not rejoice in them).
Idea-object: a BURNING FUSE in Arjuna's hand: a short line of amber light with a bright spitting head that eats it from
the far tip down to his fingers. Each new fuse is shorter. On "end" (the big moment, ~53%) one flares and goes out;
at the end he lets one burn out on an OPEN palm and his face stays the same.
Trips/beaches are the narrator's illustration (modern illustration, not a Mahabharata event); the friend is unnamed.
Shot layout copied from build_s033.py (helpers, cameras). Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s034"
FEET = 1425; HEAD = 262
FC, SEA, DW, CO = 1460, 1460, 1458, 1450            # floors: forest_clearing seaside_army dwaraka cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
LAUGH = {"smile":1.0,"nod":-7,"brow":0.5}; STEADY = {"smile":0.45,"nod":2,"brow":0.0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
HOLD = {"arm_near":[44,84],"hn":2}                  # hand out at chest height, fingers pinching the fuse
OPENH = {"arm_near":[44,84],"hn":1}                 # the same hand, open palm up
LOW = {"arm_near":[26,30],"hn":0}                   # hand dropped to the hip
KPALM = {"arm_near":[80,16],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
BODY = (1.0, 0.58, 0.22); HEADC = (1.0, 0.86, 0.55); EMBER = (1.0, 0.36, 0.14); COOL = (0.80, 0.93, 1.0); GOLD = (1.0, 0.80, 0.42)
def fuse(t0, t1, L=60, n=14, who="arjuna", hx=4, hy=-10, d=(0.6, -0.8), size=13, head=11, lit=None, ember=True, flare=1.6, body=1.0):
    """the burning fuse: n amber dots from the fingers out along d (world px), a spitting head that runs from the tip
    (t0) down to the fingers (t1) and each dot switches off as the head passes; lit = shot-relative time it is lit.
    Returns (glints, spark)."""
    g = []
    for i in range(1, n + 1):
        f = i / n; tb = t0 + (t1 - t0) * (1 - f) + 0.2
        g.append({"who":who,"joint":"hand","dx":round(hx + d[0]*L*f, 1),"dy":round(hy + d[1]*L*f, 1),"size":round(size*1.6),"base":body,"peak":0.0,"gain":1.4,
                  "color":BODY,"on":[(lit - 0.1) if lit is not None else -1, tb]})
    if ember: g.append({"who":who,"joint":"hand","dx":hx,"dy":hy,"size":size + 4,"base":0.45,"peak":0.25,"period":1.6,"color":EMBER,"on":[t1, t1 + 1.6]})
    k0 = {"who":who,"joint":"hand","dx":round(hx + d[0]*L, 1),"dy":round(hy + d[1]*L, 1),"ease":"lin"}
    k1 = {"who":who,"joint":"hand","dx":hx,"dy":hy,"ease":"lin"}
    sp = {"size":head,"color":HEADC,"trail":0.14,"flutter":1.4,"pulse":0.4,"gain":1.0,"path":[[t0, k0],[t1, k1]],
          "gkeys":[[t1 - 0.25, 1.0],[t1 - 0.02, flare],[t1 + 0.3, 0.0]]}
    if lit is not None: sp["t_in"] = max(0.01, lit); sp["gkeys"] = [[lit, 0.0],[lit + 0.12, 2.0],[lit + 0.5, 1.0]] + sp["gkeys"]
    return g, sp
def F(t0, t1, extra=(), after=None, **k):
    g, sp = fuse(t0, t1, **k); return {"glints": g + list(extra), "spark": sp}
def ember(who="arjuna", size=20, base=0.4, **k):
    return dict({"who":who,"joint":"hand","dx":4,"dy":-10,"size":size,"base":base,"peak":0.2,"period":1.8,"color":EMBER}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
def lamp(x, y, size=300, **k): return dict({"world":[x, y],"size":size,"base":0.22,"peak":0.06,"period":4.0,"color":GOLD}, **k)

# ============ HOOK (forest_clearing): laughing, the fuse head eats down into his fingers; it dies, the smile drops ============
OUT1 = rel("l01",0,"l01",4) - 0.25 + 0.06                               # out just before "sadder"
OPEN_CAST = lambda drop: [A(x=380, pose="stand", speech=False, adjust=dict(LAUGH, **HOLD),
                            actions=BLINK(0.6) + ([["pose",drop,0.45,dict(SAD, **HOLD),"soft"]] if drop else []))]
OPEN_CAM = [[0,422,FC-228,5.3,920,"lin"],[1,420,FC-228,5.6,920,"inout"]]
shot("fuse", 0, "forest_clearing", OPEN_CAST(OUT1 + 0.05), cam=OPEN_CAM, fx=F(-0.6, OUT1, L=62, size=15, head=12), size="medium")
shot("sadder", at("l01",4), "forest_clearing",
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, **LOW), actions=[["pose",0.3,0.6,{"nod":18,"brow":-1.4},"soft"]] + BLINK(1.0))],
     cam=[[0,380,FC-HEAD+4,6.5,800,"lin"],[1,380,FC-HEAD+4,6.0,800,"out"]],
     fx={"spark":{"size":9,"color":EMBER,"trail":0.5,"flutter":5,"gain":0.6,"t_out":1.4,"path":[[0,415,FC-150],[1.6,425,FC-300,{"ease":"out"}]]},
         "glints":[lamp(620, FC - 330, 240, base=0.16)]}, size="closeup")
# ============ three days of beaches and laughing (seaside_army); then the room goes quiet (dwaraka) ============
T3 = rel("l02",0,"l02",6)
shot("three days", at("l02",0), "seaside_army",
     [A(x=330, pose="stand", speech=False, adjust=dict(LAUGH, **HOLD), actions=[["walk",0.0,2.0,{"from":330,"to":450}]]),
      G("dhrishtadyumna", x=640, face=-1, pose="stand", adjust=HAPPY, actions=[["pose",0.5,0.5,{"nod":-8},"soft"]])],
     cam=[[0,470,SEA,2.0,1500,"lin"],[1,510,SEA-10,2.1,1500,"inout"]],
     fx=F(0.0, 6.0, L=95, n=14, size=20, head=20), size="wide")
shot("laughing", at("l02",3), "seaside_army",
     [A(x=450, pose="stand", speech=False, adjust=dict(LAUGH, **HOLD), actions=[["pose",0.4,0.4,{"nod":-10},"soft"],["pose",1.0,0.4,{"nod":-4},"soft"]]),
      G("dhrishtadyumna", x=640, face=-1, pose="stand", adjust=LAUGH, actions=[["pose",0.3,0.4,{"nod":-9},"soft"]])],
     cam=[[0,545,SEA-205,2.5,960,"lin"],[1,550,SEA-205,2.7,960,"inout"]],
     fx=F(-0.8, 3.2, L=70, n=14, size=15, head=14), size="medium")
EN5 = rel("l02",6,"l02",8) + 0.05
shot("then", at("l02",6), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(HAPPY, **HOLD), actions=[["pose",EN5,0.4,dict(SAD, **HOLD),"soft"]])],
     cam=[[0,430,SEA-200,7.2,1000,"lin"],[1,432,SEA-200,7.6,1000,"inout"]],
     fx=F(-0.5, EN5, L=40, n=12, size=12, head=9), size="insert")
shot("room quiet", at("l02",8), "dwaraka",
     [A(x=330, pose="stand", speech=False, adjust=dict(SAD, **LOW), actions=BLINK(0.6) + [["pose",0.9,0.5,{"nod":16},"soft"]])],
     cam=[[0,420,DW,1.7,FEET,"lin"],[1,410,DW-10,1.8,FEET,"inout"]],
     fx={"glints":[ember(size=30, base=0.5), lamp(760, DW - 320, 320, base=0.16)]}, size="full")
# ============ so you book the next trip (a new, shorter fuse is lit); that one ends too ============
LT7 = 0.5
shot("book", at("l03",2), "dwaraka",
     [A(x=330, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",LT7 + 0.1,0.5,dict(HAPPY, **HOLD),"soft"]])],
     cam=[[0,380,DW-215,3.0,930,"lin"],[1,385,DW-218,3.25,930,"inout"]],
     fx=F(LT7, LT7 + 4.0, L=48, n=12, size=14, head=13, lit=LT7, extra=[lamp(760, DW - 300, 260, base=0.16)]), size="medium")
EN8 = rel("l03",6,"l03",9) + 0.05
shot("ends too", at("l03",6), "dwaraka",
     [A(x=300, pose="stand", speech=False, adjust=dict(HAPPY, **HOLD), actions=[["pose",EN8,0.4,dict(SAD, **HOLD),"soft"]])],
     cam=[[0,372,DW-200,7.0,1000,"lin"],[1,369,DW-200,6.6,1000,"out"]],
     fx=F(-0.2, EN8, L=45, n=12, size=14, head=11), size="insert")
# ============ Krishna names two things (forest_clearing, Krishna screen-right) ============
shot("krishna named", at("l04",0), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(SAD, **LOW), actions=BLINK(0.9)),
      K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,0.9,{"from":700,"to":640}]] + BLINK(1.4))],
     cam=[[0,500,FC,1.6,FEET,"lin"],[1,505,FC-10,1.72,FEET,"inout"]],
     fx={"glints":[ember(size=34, base=0.55), crown("krishna", size=90, base=0.14)]}, size="full")
TW = [rel("l04",2,"l04",w) for w in (2, 3)]
shot("two things", at("l04",2), "forest_clearing",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(1.0))],
     cam=[[0,560,FC-HEAD+50,3.4,900,"lin"],[1,565,FC-HEAD+50,3.7,900,"inout"]],
     fx={"glints":[{"who":"krishna","joint":"hand","dx":-14,"dy":-30,"size":80,"base":0.8,"peak":0.2,"period":2.2,"color":HEADC,"at":[TW[0]],"flash":0.6,"on":[TW[0], 99]},
                   {"who":"krishna","joint":"hand","dx":-14,"dy":24,"size":64,"base":0.6,"peak":0.2,"period":2.2,"phase":0.4,"color":EMBER,"at":[TW[1]],"flash":0.6,"on":[TW[1], 99]},
                   crown("krishna", size=90, base=0.12)]}, size="medium")
LT11 = 0.25
shot("senses", at("l04",6), "forest_clearing",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, **HOLD))],
     cam=[[0,432,FC-198,6.4,1000,"lin"],[1,434,FC-198,6.9,1000,"inout"]],
     fx=F(LT11, LT11 + 5.5, L=55, n=14, size=12, head=10, lit=LT11), size="insert")
# ============ Krishna: son of Kunti, the delights born of contact are wombs of pain ============
shot("son of kunti", at("l05",0), "forest_clearing",
     [K(x=600, face=-1, pose="stand", adjust=CALM, actions=BLINK(1.2))],
     cam=[[0,590,FC-HEAD+4,5.6,820,"lin"],[1,590,FC-HEAD+4,6.0,820,"inout"]],
     fx={"glints":[crown("krishna", size=80, base=0.2), lamp(470, FC - 330, 220, base=0.14)]}, size="closeup")
CT = rel("l05",4,"l05",7) - 0.05                                        # lit on "contact"
shot("born of contact", at("l05",4), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",CT + 0.1,0.4,dict(HAPPY, **HOLD),"soft"]]),
      K(x=600, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,470,FC-200,2.6,950,"lin"],[1,460,FC-205,2.85,950,"inout"]],
     fx=F(CT, CT + 4.0, L=60, n=14, size=14, head=13, lit=CT, extra=[crown("krishna", size=80, base=0.12)]), size="medium")
shot("wombs of pain", at("l05",11), "forest_clearing",
     [A(x=380, pose="stand", speech=False, adjust=dict(TENSE, **HOLD), actions=[["pose",0.2,0.5,{"brow":2.4,"eye":1.0,"nod":8},"soft"]] + BLINK(0.6))],
     cam=[[0,388,FC-HEAD+40,4.8,880,"lin"],[1,390,FC-HEAD+40,5.2,880,"inout"]],
     fx=F(-1.2, 1.2, L=55, n=14, size=13, head=11), size="closeup")
# ============ BIG MOMENT (cosmic): "a beginning..." lit, the hold, "...and an end": it flares and dies ============
LT15 = 0.15; END = rel("l06",0,"l06",6) + 0.02
shot("beginning", at("l06",0), "cosmic",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **HOLD), actions=[["pose",END + 0.2,0.6,dict(STEADY, **HOLD),"soft"]])],
     cam=[[0,530,CO-205,3.2,940,"lin"],[1,530,CO-205,3.2,940,"lin"]],
     fx=F(LT15, END, L=60, n=16, size=14, head=13, lit=LT15, flare=2.6), size="medium",
     after=[["bloom",END - 0.05,1.4,520,1000,500,0.26]])
shot("the wise", at("l06",7), "cosmic",
     [K(x=560, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.4,0.8,{},"soft"]] + BLINK(1.6))],
     cam=[[0,550,CO,2.1,1480,"lin"],[1,550,CO-10,2.3,1480,"inout"]],
     fx={"glints":[crown("krishna", size=120, base=0.3)]}, size="full")
# ============ a beginning and an end; every trip has both (seaside_army) ============
LT17 = rel("l07",0,"l07",1) - 0.05
shot("a beginning", at("l07",0), "seaside_army",
     [A(x=760, face=-1, pose="stand", speech=False, adjust=dict(CALM, **HOLD), actions=BLINK(0.4))],
     cam=[[0,720,SEA-215,3.0,940,"lin"],[1,716,SEA-212,2.8,940,"out"]],
     fx=F(LT17, LT17 + 3.0, L=45, n=12, size=14, head=12, lit=LT17, d=(-0.8, -0.6), hx=-4), size="medium")
EN18 = rel("l07",3,"l07",4) + 0.03
shot("an end", at("l07",3), "seaside_army",
     [A(x=760, face=-1, pose="stand", speech=False, adjust=dict(CALM, **HOLD))],
     cam=[[0,712,SEA-198,7.2,1000,"lin"],[1,710,SEA-198,7.6,1000,"inout"]],
     fx=F(-0.6, EN18, L=26, n=10, size=12, head=9, d=(-0.8, -0.6), hx=-4), size="insert")
shot("every trip", at("l07",5), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, **HOLD), actions=[["walk",0.0,1.6,{"from":380,"to":470}]]),
      G("dhrishtadyumna", x=650, face=-1, pose="stand", adjust=dict(HAPPY, **HOLD))],
     cam=[[0,510,SEA,1.95,1500,"lin"],[1,530,SEA-10,2.05,1500,"inout"]],
     fx={"glints": fuse(-1.0, 2.2, L=90, n=12, size=18, head=18)[0] + fuse(-0.5, 3.0, L=90, n=12, who="dhrishtadyumna", d=(-0.8, -0.6), hx=-4, size=16)[0],
         "spark": fuse(-1.0, 2.2, L=90, n=12, size=18, head=18)[1]}, size="wide")
# ============ my reading, not a rule against trips; enjoy them; just don't rest your joy there (dwaraka) ============
LT20 = 0.3
shot("my reading", at("l08",0), "dwaraka",
     [A(x=330, pose="stand", speech=False, adjust=dict(CALM, **HOLD), actions=BLINK(1.2))],
     cam=[[0,400,DW,1.75,FEET,"lin"],[1,420,DW-10,1.85,FEET,"inout"]],
     fx=F(LT20, LT20 + 6.0, L=75, n=14, size=17, head=17, lit=LT20, extra=[lamp(760, DW - 320, 300, base=0.15)]), size="full")
shot("enjoy them", at("l08",8), "dwaraka",
     [A(x=330, pose="stand", speech=False, adjust=dict(LAUGH, **HOLD), actions=[["pose",0.3,0.4,{"nod":-9},"soft"]]),
      G("dhrishtadyumna", x=530, face=-1, pose="stand", adjust=LAUGH)],
     cam=[[0,430,DW-205,2.5,960,"lin"],[1,425,DW-205,2.7,960,"inout"]],
     fx=F(-2.0, 2.5, L=62, n=14, size=15, head=14), size="medium")
EN22 = rel("l08",10,"l08",12) + 0.25
shot("open hand", at("l08",10), "dwaraka",
     [A(x=300, pose="stand", speech=False, adjust=dict(STEADY, **OPENH))],
     cam=[[0,368,DW-200,7.0,1000,"lin"],[1,369,DW-200,7.4,1000,"inout"]],
     fx=F(-0.2, EN22, L=45, n=12, size=14, head=11), size="insert")
shot("steady", at("l08",13), "dwaraka",
     [A(x=330, pose="stand", speech=False, adjust=dict(STEADY, **OPENH), actions=BLINK(0.5))],
     cam=[[0,334,DW-HEAD+4,6.2,800,"lin"],[1,334,DW-HEAD+4,6.5,800,"inout"]],
     fx={"glints":[lamp(470, DW - 300, 260, base=0.2), ember(size=40, base=0.35, dy=-60)]}, size="closeup")
# ============ verse card (plain dark) + loop ============
shot("card", at("l09",0,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":{"size":20,"color":HEADC,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,600,900],[7.5,500,1150,{"ease":"inout"}]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = dict(F(-0.2, 3.0, L=62, size=15, head=12), cam=[[0,420,FC-228,5.6,920,"lin"],[0.9,422,FC-228,5.3,920,"inout"],[1,422,FC-228,5.3,920,"lin"]])
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

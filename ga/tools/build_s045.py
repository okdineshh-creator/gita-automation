#!/usr/bin/env python3
"""Short s045 (ENGLISH): ten years in your job, and still ashamed? -> Gita 18.46 (he from whom all beings come, by whom all
this is pervaded: by worshipping him through his own work, a person reaches perfection).
Idea-object: GOLD DUST ON THE HANDS (a cluster of fine hot white-gold motes + halo on Arjuna's palm). He wipes it off and
hides the hand behind his back; it comes back each time he works. On "pervaded" the same dust fills the sky; on
"perfection" it flares in his open palms; at the end he opens his hands and the dust fills the sky above the ranks.
The cousin's question and the warriors with chest-lights are modern illustration, not a Mahabharata event (unnamed).
Sets: gold_army (opening + loop), dwaraka, forest_ashram, cosmic. Structure copied from build_s039.py / build_s037.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s045"
FEET = 1425; HEAD = 262
GA, DW, FA, CO = 1470, 1458, 1450, 1450            # floors: gold_army dwaraka forest_ashram cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SHAME = {"brow":1.4,"smile":-0.7,"nod":16,"lean":3}; PROUD = {"smile":0.9,"nod":-6,"brow":0.2,"lean":-2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
PALM = {"arm_near":[38,92],"hn":1}; SIDE = {"arm_near":[6,10],"hn":1}; BACK = {"arm_near":[-40,-20],"hn":0}
KPALM = {"arm_near":[80,16],"hn":1}; ASK = {"arm_near":[60,40],"hn":1}; CHEST = {"arm_near":[-10,150],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
DUST = (1.0, 0.90, 0.62); DUSTW = (1.0, 0.96, 0.84); COOLW = (0.82, 0.90, 1.0); COOL = (0.80, 0.93, 1.0)
HAND = {"who":"arjuna","joint":"hand","dx":4,"dy":-12}
def dust(src=HAND, r=16, n=12, size=6, col=DUST, gain=3.2, on=None, at_=(), halo=4.5, base=0.85):
    """the gold dust: n fine hot motes in a disc of radius r (world px) round src + one soft halo"""
    r = r * 1.8; size = size * 3.0; out = []
    for i in range(n):
        a = i * 2.39996; rr = r * math.sqrt((i + 0.5) / n); ox, oy = rr * math.cos(a), rr * math.sin(a)
        g = dict(src)
        if "world" in g: g["world"] = [round(g["world"][0] + ox, 1), round(g["world"][1] + oy, 1)]
        else: g["dx"] = round(g.get("dx", 0) + ox, 1); g["dy"] = round(g.get("dy", 0) + oy, 1)
        g.update(size=size, base=base, peak=0.6, period=0.7 + 0.09 * (i % 5), phase=i * 0.17, color=col, gain=gain)
        out.append(g)
    h = dict(src); h.update(size=round(r * halo), base=0.4, peak=0.1, period=2.0, color=col); out.append(h)
    h2 = dict(src); h2.update(size=round(r * 2.2), base=0.7, peak=0.2, period=1.4, color=DUSTW, gain=1.6); out.append(h2)
    for g in out:
        if on: g["on"] = list(on)
        if at_: g["at"] = list(at_); g["flash"] = 0.9
    return out
def sky(x0, x1, y0, y1, n=40, t0=0.0, dt=0.03, size=7, col=DUST, gain=2.0):
    """the same dust filling the whole sky, popping in from t0"""
    out = []
    for i in range(n):
        u = (i * 0.618034) % 1.0; v = (i * 0.414214 + 0.13) % 1.0
        out.append({"world":[round(x0 + (x1 - x0) * u, 1), round(y0 + (y1 - y0) * v, 1)],"size":2 * size + (i % 3) * 4,"base":0.9,"peak":0.6,
                    "period":0.8 + 0.1 * (i % 6),"phase":i * 0.21,"color":col,"gain":gain,"on":[round(t0 + i * dt, 3), 99]})
    for j in range(4):
        out.append({"world":[round(x0 + (x1 - x0) * (j + 0.5) / 4, 1), round((y0 + y1) / 2, 1)],"size":round((x1 - x0) / 3),"base":0.12,
                    "peak":0.05,"period":3.0,"color":col,"on":[round(t0 + n * dt * 0.5, 3), 99]})
    return out
def chest(who, size=44, off=None):
    size = round(size * 2.2)
    """a warrior's big chest-light: cool white, about half the dust's brightness"""
    g = [{"who":who,"joint":"heart","size":size,"base":0.55,"peak":0.15,"period":2.4,"color":COOLW,"gain":1.2},
         {"who":who,"joint":"heart","size":size * 3,"base":0.14,"peak":0.05,"period":2.4,"color":COOLW}]
    if off: [x.update(on=[-1, off]) for x in g]
    return g
def crown(who, **k): return dict({"who":who,"joint":"crown","size":100,"base":0.16,"peak":0.6,"period":2.6,"color":COOL}, **k)

# ============ HOOK (gold_army): he looks at the gold dust on his hands, wipes it on his side, hides the hand ============
WP = rel("l01",0,"l01",4)                                           # wipe on "job"
OPEN_CAST = lambda: [A(x=330, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **CHEST),
                       actions=[["pose",0.2,0.5,{"nod":16},"soft"],["pose",WP,0.3,SIDE,"soft"],["pose",WP+0.45,0.3,BACK,"soft"]])]
OPEN_CAM = [[0,318,GA-215,5.8,960,"lin"],[1,320,GA-215,6.2,960,"inout"]]
shot("gold hands", 0, "gold_army", OPEN_CAST(), cam=OPEN_CAM,
     fx={"glints":dust(r=18, size=7, on=[-1, WP + 0.25]) + dust({"who":"arjuna","joint":"hand"}, r=10, n=7, size=5, on=[WP + 0.25, 99], base=0.5)}, size="medium")
shot("still ashamed", at("l01",5), "gold_army",
     [A(x=330, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **CHEST), actions=BLINK(0.3) + [["pose",0.6,0.5,{"nod":19,"brow":1.8},"soft"]])],
     cam=[[0,318,GA-HEAD+30,5.8,860,"lin"],[1,318,GA-HEAD+30,6.2,860,"inout"]],
     fx={"glints":dust(r=12, n=9, size=5)}, size="closeup")
# ============ dwaraka: a cousin asks; he changes the subject ============
shot("cousin", at("l02",0), "dwaraka",
     [A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **BACK), actions=BLINK(1.0)),
      G("dhrishtadyumna", x=620, face=-1, pose="stand", adjust=dict(HAPPY, **ASK), actions=[["walk",0.0,0.8,{"from":660,"to":620}]])],
     cam=[[0,520,DW,2.3,FEET,"lin"],[1,520,DW-8,2.4,FEET,"inout"]],
     fx={"glints":dust(r=16, n=10, size=8, halo=5)}, size="full")
shot("what do you do", at("l02",4), "dwaraka",
     [A(x=440, pose="stand", speech=False, adjust=dict(TENSE, **BACK)),
      G("dhrishtadyumna", x=600, face=-1, pose="stand", adjust=dict(HAPPY, **KPALM), actions=[["pose",0.3,0.4,{"nod":-4,"brow":0.8},"soft"]] + BLINK(0.9))],
     cam=[[0,520,DW-210,3.3,980,"lin"],[1,526,DW-212,3.5,980,"inout"]],
     fx={"glints":dust(r=14, n=10, size=6)}, size="medium")
shot("change subject", at("l03",0), "dwaraka",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **BACK), actions=[["walk",0.0,1.4,{"from":520,"to":400}]])],
     cam=[[0,470,DW,2.2,FEET,"lin"],[1,420,DW-8,2.3,FEET,"inout"]],
     fx={"glints":dust(r=18, n=10, size=9, halo=5)}, size="wide")
shot("behind back", at("l03",4), "dwaraka",
     [A(x=440, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **BACK), actions=[["pose",0.6,0.4,{"arm_near":[-46,-30]},"soft"]])],
     cam=[[0,490,DW-150,5.6,960,"lin"],[1,494,DW-150,6.0,960,"inout"]],
     fx={"glints":dust(r=13, n=12, size=5)}, size="insert")
# ============ gold_army: everyone else has a shinier title (the warriors' chest-lights) ============
shot("everyone else", at("l04",0), "gold_army",
     [G("duryodhana", x=230, pose="stand", adjust={"nod":-4}), G("drona", x=370, pose="stand", adjust={"nod":-3}),
      A(x=520, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **BACK), actions=BLINK(1.2))],
     cam=[[0,380,GA,2.2,FEET+20,"lin"],[1,395,GA-8,2.3,FEET+20,"inout"]],
     fx={"glints":chest("duryodhana", 40) + chest("drona", 40) + dust(r=18, n=10, size=9, halo=5)}, size="wide")
shot("shinier title", at("l04",6), "gold_army",
     [G("bhishma", x=300, pose="stand", adjust={"nod":-5,"smile":0.4}), A(x=440, face=-1, pose="stand", speech=False, adjust=dict(SAD, **BACK))],
     cam=[[0,340,GA-200,3.6,960,"lin"],[1,345,GA-202,3.9,960,"inout"]],
     fx={"glints":chest("bhishma", 52) + dust(r=14, n=10, size=6)}, size="medium")
# ============ dwaraka: you hide your work, like dust on your hands ============
HD = rel("l05",0,"l05",2)
shot("hide your work", at("l05",0), "dwaraka",
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, **PALM), actions=[["pose",HD,0.3,SIDE,"soft"],["pose",HD+0.4,0.3,BACK,"soft"]] + BLINK(0.4))],
     cam=[[0,470,DW-205,3.3,960,"lin"],[1,466,DW-205,3.5,960,"inout"]],
     fx={"glints":dust(r=18, n=12, size=7, on=[-1, HD + 0.2]) + dust(r=9, n=6, size=5, on=[HD + 0.6, 99], base=0.5)}, size="medium")
HN = rel("l05",5,"l05",9)
shot("dust on hands", at("l05",5), "dwaraka",
     [A(x=480, pose="stand", speech=False, adjust=dict(SHAME, **PALM), actions=[["pose",0.4,0.6,{"nod":18},"soft"]])],
     cam=[[0,500,DW-220,6.6,960,"lin"],[1,500,DW-220,7.0,960,"inout"]],
     fx={"glints":dust(r=10, n=6, size=5, base=0.5, on=[-1, HN]) + dust(r=17, n=14, size=6, on=[HN - 0.1, 99], at_=[HN])}, size="insert")
# ============ forest_ashram / cosmic: Krishna's verse ============
shot("krishna saw", at("l06",0), "forest_ashram",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(1.2) + [["pose",0.6,0.5,{"nod":4},"soft"]])],
     cam=[[0,590,FA-200,3.2,960,"lin"],[1,594,FA-204,3.45,960,"inout"]],
     fx={"glints":[crown("krishna")] + dust({"who":"krishna","joint":"hand","dx":-4,"dy":-20}, r=14, n=10, size=6)}, size="medium")
shot("all beings", at("l07",0), "cosmic",
     [K(x=540, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.5))],
     cam=[[0,540,CO-120,2.6,1080,"lin"],[1,540,CO-126,2.75,1080,"inout"]],
     fx={"glints":[crown("krishna", at=[0.3])] + sky(380, 700, CO-520, CO-360, n=16, t0=0.6, dt=0.08, size=6)}, size="full")
PV = rel("l08",0,"l08",5)
shot("pervaded", at("l08",0), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust={"nod":-12,"smile":0.4,"brow":0.6}, actions=[["pose",PV,0.6,{"nod":-16,"smile":0.8},"soft"]])],
     cam=[[0,540,CO,2.2,FEET+30,"lin"],[1,540,CO-10,2.3,FEET+30,"inout"]],
     fx={"glints":sky(300, 780, CO-640, CO-340, n=56, t0=0.0, dt=PV / 56, size=7) + dust(r=12, n=8, size=8)},
     size="wide", after=[["bloom",PV,1.2,540,500,600,0.16]])
shot("worshipping", at("l09",0), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",0.5,0.6,{"nod":10},"soft"]] + BLINK(1.4)),
      K(x=660, face=-1, pose="stand", adjust=dict(CALM, **KPALM))],
     cam=[[0,545,FA,2.3,FEET,"lin"],[1,545,FA-8,2.4,FEET,"inout"]],
     fx={"glints":dust(r=20, n=12, size=9, halo=5) + [crown("krishna", size=80, base=0.12)]}, size="full")
shot("own work", at("l09",3), "forest_ashram",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=BLINK(0.5) + [["pose",0.8,0.6,{"nod":12,"smile":0.5},"soft"]])],
     cam=[[0,480,FA-HEAD+40,5.4,860,"lin"],[1,480,FA-HEAD+40,5.8,860,"inout"]],
     fx={"glints":dust(r=14, n=12, size=6)}, size="closeup")
shot("a person", at("l10",0), "forest_ashram",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=[[0,520,FA-200,9.0,960,"lin"],[1,520,FA-200,9.3,960,"inout"]],
     fx={"glints":dust(r=13, n=12, size=5)}, size="insert")
# BIG MOMENT "perfection": the dust in his palm flares
shot("perfection", at("l10",3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",0.3,0.6,{"smile":1.0,"nod":-4},"soft"]] + BLINK(1.4))],
     cam=[[0,560,CO-200,3.3,960,"lin"],[1,560,CO-200,3.55,960,"inout"]],
     fx={"glints":dust(r=22, n=16, size=8, at_=[0.06]) + sky(400, 720, CO-560, CO-420, n=14, t0=0.3, dt=0.05, size=6),
         "spark":{"size":30,"color":DUSTW,"trail":0.1,"flutter":0.3,"t_in":0.0,"path":[[0,HAND],[9,HAND]],
                  "gkeys":[[0.0,0.0],[0.25,2.6],[1.3,1.0]]}},
     size="medium", after=[["bloom",0.05,1.6,560,1000,560,0.28]])
# ============ his own work; fits your nature; never change jobs; worship ============
shot("his own", at("l11",0), "dwaraka",
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **CHEST), actions=BLINK(0.6))],
     cam=[[0,470,DW-HEAD+30,5.6,860,"lin"],[1,470,DW-HEAD+30,6.0,860,"inout"]],
     fx={"glints":dust(r=12, n=10, size=5)}, size="closeup")
OFFC = rel("l11",3,"l11",5)
shot("not grander", at("l11",3), "gold_army",
     [G("bhishma", x=300, pose="stand", adjust={"nod":-4}), A(x=470, face=-1, pose="stand", speech=False, adjust=dict(PROUD, **PALM))],
     cam=[[0,390,GA,2.4,FEET+20,"lin"],[1,385,GA-8,2.5,FEET+20,"inout"]],
     fx={"glints":chest("bhishma", 40) + dust(r=18, n=12, size=9, halo=5)}, size="full")
shot("in the gita", at("l12",0), "forest_ashram",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["walk",0.0,2.4,{"from":360,"to":520}]])],
     cam=[[0,450,FA,2.2,FEET,"lin"],[1,510,FA-8,2.3,FEET,"inout"]],
     fx={"glints":dust(r=20, n=12, size=10, halo=5)}, size="wide")
shot("your nature", at("l12",6), "forest_ashram",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=[["pose",0.4,0.5,{"nod":6},"soft"],["pose",0.9,0.4,{"nod":-2},"soft"]])],
     cam=[[0,500,FA-200,3.6,960,"lin"],[1,504,FA-200,3.9,960,"inout"]],
     fx={"glints":dust(r=16, n=12, size=7)}, size="medium")
shot("never change", at("l13",0), "dwaraka",
     [K(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **ASK), actions=BLINK(0.7) + [["pose",1.1,0.5,{"nod":5},"soft"]])],
     cam=[[0,530,DW-HEAD+40,5.2,860,"lin"],[1,530,DW-HEAD+40,5.5,860,"inout"]],
     fx={"glints":[crown("krishna", size=80, base=0.14)] + dust({"who":"krishna","joint":"hand","dx":-4,"dy":-20}, r=12, n=9, size=5)}, size="closeup")
WS = rel("l14",0,"l14",7)
shot("worship", at("l14",0), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.3,1.0,{},"soft"],["pose",WS,0.6,{"nod":6,"smile":0.9},"soft"]])],
     cam=[[0,540,CO-200,3.4,980,"lin"],[1,540,CO-200,3.7,980,"inout"]],
     fx={"glints":dust({"who":"arjuna","joint":"heart","dx":12,"dy":-6}, r=16, n=12, size=7, at_=[WS])}, size="medium")
# ============ next time: head up, hands open, the dust fills the sky above the ranks ============
shot("next time", at("l15",0), "dwaraka",
     [A(x=430, pose="stand", speech=False, adjust=dict(PROUD, **BACK), actions=[["pose",0.2,0.4,PALM,"soft"]]),
      G("dhrishtadyumna", x=630, face=-1, pose="stand", adjust=dict(HAPPY, **ASK))],
     cam=[[0,530,DW,2.35,FEET,"lin"],[1,525,DW-8,2.45,FEET,"inout"]],
     fx={"glints":dust(r=18, n=12, size=9, halo=5)}, size="full")
shot("head up", at("l15",3), "gold_army",
     [A(x=300, pose="stand", speech=False, adjust=dict(PROUD, **PALM), actions=[["open_palms",0.2,0.8,{},"soft"]])],
     cam=[[0,330,GA-40,2.3,1300,"lin"],[1,330,GA-50,2.4,1300,"inout"]],
     fx={"glints":sky(100, 560, GA-720, GA-420, n=44, t0=0.2, dt=0.025, size=8) + dust(r=16, n=10, size=8)}, size="wide")
# ============ verse card (plain dark, >= 7.5 s) + loop ============
shot("card", at("l15",7,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l16",
     fx={"spark":{"size":22,"color":DUST,"flutter":1.5,"trail":0.4,"gain":0.8,"path":[[0,480,1150],[7.5,600,1100,{"ease":"inout"}]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,320,GA-215,6.2,960,"lin"],[0.9,318,GA-215,5.8,960,"inout"],[1,318,GA-215,5.8,960,"lin"]],
              "glints":dust(r=18, size=7)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

#!/usr/bin/env python3
"""Short s039 (ENGLISH): lost two percent, so you can't smile all day? -> Gita 2.48 (fixed in yoga, do your work, give up
attachment, stay even in success and in failure: that evenness is called yoga).
Idea-object: a CHART-LINE OF LIGHT (a row of glints joined into a jagged line, green-gold when it climbs, red when it
crashes, drawn on by a white pen-spark). In the first half Arjuna's chin and shoulders rise and drop with it; from
"stay even" on the line still jumps but he stands level, and on "evenness" one flat steady line flares at his chest.
Trading is the narrator's example (said in l04/l09); not a Mahabharata event. Structure copied from build_s033.py.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s039"
FEET = 1425; HEAD = 262
DW, SA, GA, CO = 1458, 1460, 1470, 1450            # floors: dwaraka seaside_army gold_army cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
UP = {"smile":1.0,"nod":-8,"brow":0.3,"lean":-2}; DOWN = {"brow":1.8,"smile":-0.8,"nod":18,"lean":5}
LEVEL = {"smile":0.6,"nod":0,"brow":0.0,"lean":0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
PALM = {"arm_near":[38,92],"hn":1}; FISTUP = {"arm_near":[38,92],"hn":0}
JAB = {"arm_near":[76,-6],"hn":0}                    # a sharp hand thrown at the guest (the snap)
LAMP = {"arm_near":[60,70],"hn":1}; KPALM = {"arm_near":[80,16],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GREEN = (0.70, 1.0, 0.36); RED = (1.0, 0.26, 0.20); GOLD = (1.0, 0.80, 0.42); COOL = (0.80, 0.93, 1.0); LEVELC = (1.0, 0.95, 0.80)
def chart(x0, y0, w, h, ys, ts, size=9, gain=2.3, n=40, halo=0.0, pen=True):
    """the chart-line: vertices (x0 + w*i/(k-1), y0 - h*ys[i]) drawn on at shot-relative times ts[i] (ts[0] < 0 = already drawn).
    Returns (glints, spark-or-None). Segment colour: climbing green-gold, falling red."""
    size = round(size * 1.6); k = len(ys); P = [(x0 + w * i / (k - 1), y0 - h * ys[i]) for i in range(k)]
    out = []; per = max(2, n // (k - 1))
    for i in range(k - 1):
        (xa, ya), (xb, yb) = P[i], P[i + 1]; col = GREEN if yb <= ya else RED
        for j in range(per + (1 if i == k - 2 else 0)):
            u = j / per; t = ts[i] + (ts[i + 1] - ts[i]) * u
            out.append({"world":[round(xa + (xb - xa) * u, 1), round(ya + (yb - ya) * u, 1)],"size":size,"base":0.95,"peak":0.0,
                        "period":1e4,"color":col,"gain":gain,"on":[round(t, 3), 99]})
        if halo:
            out.append({"world":[round((xa + xb) / 2, 1), round((ya + yb) / 2, 1)],"size":round(size * halo),"base":0.16,"peak":0.0,
                        "period":1e4,"color":col,"on":[round(ts[i + 1], 3), 99]})
    sp = None
    if pen and ts[-1] > 0:
        sp = {"size":max(10, size * 1.3),"color":LEVELC,"trail":0.25,"flutter":0,"gain":0.9,"t_out":ts[-1] + 0.35,
              "path":[[max(0.0, t), x, y, {"ease":"lin","flutter":0}] for t, (x, y) in zip(ts, P)]}
    return out, sp
def level(who="arjuna", half=48, step=6, size=9, on=None, flash=(), gain=1.6, dy=4):
    """the flat steady line of light across his chest"""
    out = []
    for dx in range(-half, half + 1, step):
        g = {"who":who,"joint":"heart","dx":dx,"dy":dy,"size":size,"base":0.95,"peak":0.5,"period":1e4,"color":LEVELC,"gain":gain}
        if on: g["on"] = list(on)
        if flash: g["at"] = list(flash); g["flash"] = 0.9
        out.append(g)
    h = {"who":who,"joint":"heart","dx":0,"dy":dy,"size":half * 3,"base":0.22,"peak":0.3,"period":1e4,"color":LEVELC}
    if on: h["on"] = list(on)
    if flash: h["at"] = list(flash); h["flash"] = 0.9
    return out + [h]
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
def lamp(who, size=110, **k):
    return dict({"who":who,"joint":"hand","dx":6,"dy":-24,"size":size,"base":0.28,"peak":0.12,"period":3.0,"color":GOLD}, **k)
def fxs(gl, sp=None, **k):
    d = {"glints":gl, **k}
    if sp: d["spark"] = sp
    return d

# ============ HOOK (dwaraka, day court): the chart-line spikes and crashes twice; his chin rides it ============
H1 = [0.0, 0.45, 0.75, 1.3, 1.75]
def open_cast():
    return [A(x=492, face=-1, pose="stand", speech=False, adjust=dict(WORRY),
              actions=[["pose",0.12,0.28,UP,"soft"],["pose",0.5,0.24,DOWN,"soft"],["pose",0.98,0.28,UP,"soft"],["pose",1.5,0.24,DOWN,"soft"]] + BLINK(2.0))]
OPEN_CAM = [[0,446,DW-226,5.2,900,"lin"],[1,448,DW-226,5.5,900,"inout"]]
open_gl, open_sp = chart(372, DW - 186, 74, 46, [0.25, 0.95, 0.1, 0.85, 0.0], H1, size=11, halo=4.0)
shot("chart", 0, "dwaraka", open_cast(), cam=OPEN_CAM, fx=fxs(open_gl, open_sp), size="medium")
shot("cant smile", at("l01",5), "dwaraka",
     [A(x=476, face=-1, pose="stand", speech=False, adjust=dict(SAD), actions=BLINK(0.5) + [["pose",0.9,0.6,{"nod":17,"brow":1.4},"soft"]])],
     cam=[[0,462,DW-HEAD+6,6.6,780,"lin"],[1,462,DW-HEAD+6,6.1,780,"out"]],
     fx=fxs(*chart(412, DW - 214, 30, 46, [0.0, 0.8, 0.0], [-1, -0.5, 0.45], size=10, halo=5.0, pen=False)), size="closeup")
# ============ green by morning: genius ============
G1 = [0.0, 0.3, 0.55, 0.85, 1.1, 1.45]
shot("green", at("l02",0), "dwaraka",
     [A(x=430, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["walk",0.0,1.4,{"from":490,"to":525}],["pose",0.6,0.5,UP,"soft"]])],
     cam=[[0,530,DW,2.3,FEET,"lin"],[1,540,DW-8,2.4,FEET,"inout"]],
     fx=fxs(*chart(612, DW - 140, 120, 130, [0.0, 0.35, 0.25, 0.62, 0.5, 1.0], G1, size=22, halo=4.5)), size="wide")
shot("genius", at("l02",5), "dwaraka",
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(UP, **PALM), actions=BLINK(1.2) + [["pose",0.4,0.5,{"smile":1.0,"nod":-10},"soft"]])],
     cam=[[0,520,DW-215,3.5,1000,"lin"],[1,522,DW-218,3.8,1000,"inout"]],
     fx=fxs(chart(402, DW - 230, 42, 60, [0.0, 0.5, 0.35, 1.0], [-1, -0.8, -0.6, -0.3], size=12, halo=4.5, pen=False)[0]
            + [{"world":[444, DW - 290],"size":60,"base":0.7,"peak":0.5,"period":1.6,"color":GREEN,"gain":1.3}]), size="medium")
# ============ red by lunch: the crash, and he snaps at a guest ============
R1 = [-1, -0.6, 0.15, 0.55, 0.95]
shot("red lunch", at("l03",0), "dwaraka",
     [A(x=492, face=-1, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.35,0.3,DOWN,"soft"]] + BLINK(1.3))],
     cam=[[0,466,DW-205,7.2,1000,"lin"],[1,464,DW-203,7.6,1000,"inout"]],
     fx=fxs(*chart(412, DW - 222, 36, 54, [0.9, 1.0, 0.45, 0.6, 0.0], R1, size=9, halo=5.0)), size="insert")
JB = rel("l03",3,"l03",5)
shot("snap", at("l03",3), "dwaraka",
     [A(x=450, pose="stand", speech=False, adjust=dict(TENSE), actions=[["pose",JB - 0.1,0.25,JAB,"soft"],["pose",JB + 1.0,0.4,{"arm_near":[28,36]},"soft"]]),
      G("dhrishtadyumna", x=650, face=-1, pose="stand", adjust={"brow":1.2}, actions=[["walk",JB + 0.1,0.8,{"from":650,"to":690}]])],
     cam=[[0,550,DW,1.9,FEET,"lin"],[1,560,DW-8,2.0,FEET,"inout"]],
     fx=fxs([{"who":"arjuna","joint":"heart","size":70,"base":0.7,"peak":0.4,"period":1.2,"color":RED,"gain":1.3},
             {"who":"arjuna","joint":"heart","size":200,"base":0.22,"peak":0.1,"period":1.2,"color":RED}]
            + chart(378, DW - 300, 54, 40, [1.0, 0.7, 0.8, 0.0], [-1, -1, -1, -1], size=10, halo=4, pen=False)[0]), size="full")
# ============ seaside: trading is my example; the verse is about any work ============
shot("trading", at("l04",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM), actions=[["walk",0.0,2.0,{"from":370,"to":470}]] + BLINK(1.6))],
     cam=[[0,470,SA,2.2,FEET,"lin"],[1,510,SA-8,2.3,FEET,"inout"]],
     fx=fxs(*chart(520, SA - 20, 110, 90, [0.3, 0.9, 0.1, 0.7, 0.2, 0.6], [0.1, 0.45, 0.8, 1.2, 1.55, 1.9], size=13, halo=4.5)), size="wide")
shot("any work", at("l04",5), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",0.5,0.5,{"nod":6},"soft"],["pose",1.1,0.4,{"nod":0},"soft"]]),
      G("dhrishtadyumna", x=640, face=-1, pose="stand", adjust=LAMP, actions=[["walk",0.0,1.8,{"from":680,"to":620}]])],
     cam=[[0,540,SA,1.8,FEET,"lin"],[1,530,SA-8,1.9,FEET,"inout"]],
     fx=fxs(chart(410, SA - 205, 50, 34, [0.5, 1.0, 0.0, 0.6], [-1, -1, -1, -1], size=11, halo=4, pen=False)[0] + [lamp("dhrishtadyumna")]), size="full")
# ============ Krishna gave one word for staying level, win or loss ============
shot("krishna gave", at("l05",0), "seaside_army",
     [K(x=620, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,0.9,{"from":680,"to":620}],["open_palms",1.0,0.6,{},"soft"]] + BLINK(1.7))],
     cam=[[0,610,SA-215,2.8,900,"lin"],[1,600,SA-220,3.0,900,"inout"]],
     fx={"glints":[crown("krishna")],
         "spark":{"size":38,"color":LEVELC,"trail":0.6,"flutter":0,"gain":1.0,"t_in":0.5,
                  "path":[[0.5,520,SA-200,{"ease":"lin"}],[1.4,580,SA-200,{"ease":"inout","flutter":0}],[9,580,SA-200,{"flutter":0}]]}}, size="medium")
WN, LS = rel("l05",5,"l05",7), rel("l05",5,"l05",9)
shot("win or loss", at("l05",5), "seaside_army",
     [A(x=462, pose="stand", speech=False, adjust=dict(LEVEL), actions=BLINK(0.6))],
     cam=[[0,522,SA-205,6.4,960,"lin"],[1,520,SA-205,6.0,960,"out"]],
     fx=fxs(*chart(440, SA - 190, 66, 50, [0.4, 0.4, 1.0, 0.4, -0.3], [-1, 0.4, WN, LS - 0.2, LS + 0.25], size=10, halo=5)), size="insert")
# ============ gold_army: Krishna's lines (the line keeps jumping; he learns to stand level) ============
shot("dhananjaya", at("l06",0), "gold_army",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.5,0.4,{"nod":2,"brow":0.6},"soft"]] + BLINK(0.9)),
      K(x=650, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]])],
     cam=[[0,540,GA,1.95,FEET+40,"lin"],[1,540,GA-10,2.1,FEET+40,"inout"]],
     fx=fxs(*chart(400, GA - 190, 64, 50, [0.5, 0.9, 0.1, 0.8, 0.2], [0.1, 0.35, 0.65, 0.95, 1.2], size=12, halo=4.5)), size="full")
shot("fixed in yoga", at("l06",1), "gold_army",
     [K(x=620, face=-1, pose="stand", adjust=CALM, actions=BLINK(0.8))],
     cam=[[0,616,GA-HEAD+6,6.2,800,"lin"],[1,616,GA-HEAD+6,6.6,800,"inout"]],
     fx=fxs([crown("krishna", size=90, base=0.2)] + level("krishna", size=14, gain=2.0, half=36)), size="closeup")
shot("do your work", at("l06",4), "gold_army",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM), actions=[["walk",0.1,0.9,{"from":455,"to":480}],["pose",0.4,0.4,{"nod":-2,"brow":-0.4},"soft"]])],
     cam=[[0,520,GA-210,3.6,980,"lin"],[1,530,GA-212,3.8,980,"inout"]],
     fx=fxs(*chart(445, GA - 185, 60, 50, [0.2, 0.8, 0.0, 0.9], [0.0, 0.3, 0.6, 0.9], size=11, halo=4.5)), size="medium")
OP = 0.45
shot("attachment", at("l07",0), "gold_army",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **FISTUP), actions=[["pose",OP,0.35,PALM,"soft"]])],
     cam=[[0,530,GA-200,7.0,1000,"lin"],[1,526,GA-202,7.4,1000,"inout"]],
     fx={"glints":[{"who":"arjuna","joint":"hand","dx":4,"dy":-12,"size":56,"base":0.95,"peak":0.3,"period":1.3,"color":RED,"gain":2.0,"on":[-1, OP + 0.35]},
                   {"who":"arjuna","joint":"hand","dx":4,"dy":-12,"size":110,"base":0.25,"peak":0.1,"period":1.3,"color":RED,"on":[-1, OP + 0.35]}],
         "spark":{"size":22,"color":GREEN,"trail":0.4,"flutter":1.0,"t_in":OP + 0.25,
                  "path":[[OP + 0.25,{"who":"arjuna","joint":"hand","dx":4,"dy":-12}],[OP + 1.2,470,GA - 120,{"ease":"out","arc":20}],[9,470,GA - 120]]}}, size="insert")
SC = rel("l07",3,"l07",6)
shot("stay even", at("l07",3), "gold_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(LEVEL), actions=BLINK(1.0))],
     cam=[[0,530,GA,2.3,FEET+30,"lin"],[1,525,GA-6,2.4,FEET+30,"inout"]],
     fx=fxs(*chart(490, GA - 15, 150, 100, [0.2, 0.0, 0.45, 0.3, 1.0], [0.1, 0.4, SC - 0.3, SC - 0.1, SC + 0.35], size=16, halo=4.5)), size="wide")
FL = rel("l07",7,"l07",9)
shot("failure", at("l07",7), "gold_army",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(LEVEL), actions=BLINK(0.9))],
     cam=[[0,470,GA-215,4.6,960,"lin"],[1,470,GA-215,4.6,960,"lin"]],
     fx=fxs(*chart(468, GA - 175, 64, 70, [1.0, 0.85, 0.0], [-1, -1, FL + 0.25], size=11, halo=5)
            ), size="medium")
# ============ cosmic: BIG MOMENT "evenness" -- one flat steady line flares at his chest ============
EV = rel("l08",1,"l08",1)
shot("evenness", at("l08",1), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(LEVEL), actions=[["pose",EV + 0.25,0.6,{"smile":1.0,"nod":-2},"soft"]] + BLINK(1.6))],
     cam=[[0,540,CO-200,3.2,960,"lin"],[1,540,CO-200,3.45,960,"inout"]],
     fx={"glints":level(size=10, flash=[EV + 0.05], gain=1.8),
         "spark":{"size":26,"color":LEVELC,"trail":0.1,"flutter":0,"t_in":0.01,
                  "path":[[0,{"who":"arjuna","joint":"heart","dy":4}],[9,{"who":"arjuna","joint":"heart","dy":4}]],
                  "gkeys":[[0.0,0.0],[0.35,2.4],[1.2,1.1]]}},
     size="medium", after=[["bloom",0.05,1.6,540,1000,520,0.28]])
shot("evenness2", at("l09",0), "cosmic",
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(0.5) + [["pose",0.6,0.5,{"smile":1.0,"nod":-3},"soft"]])],
     cam=[[0,536,CO-HEAD+20,5.6,760,"lin"],[1,536,CO-HEAD+20,6.0,760,"inout"]],
     fx=fxs(level(size=9, gain=1.5)), size="closeup")
shot("never said", at("l09",1), "cosmic",
     [K(x=600, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"],["pose",1.2,0.5,{"nod":5},"soft"]] + BLINK(0.9))],
     cam=[[0,590,CO-120,2.7,1080,"lin"],[1,592,CO-125,2.85,1080,"inout"]],
     fx=fxs([crown("krishna")] + level("krishna", size=11, gain=1.5)), size="full")
shot("money", at("l09",4), "seaside_army",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",0.5,0.5,{"smile":1.0,"nod":-3},"soft"]] + BLINK(1.0))],
     cam=[[0,505,SA-200,6.6,1000,"lin"],[1,508,SA-200,6.9,1000,"inout"]],
     fx=fxs([{"who":"arjuna","joint":"hand","dx":4,"dy":-12,"size":60,"base":0.95,"peak":0.4,"period":1.8,"color":GOLD,"gain":2.0},
             {"who":"arjuna","joint":"hand","dx":4,"dy":-12,"size":120,"base":0.25,"peak":0.1,"period":1.8,"color":GOLD}] + level(size=8, gain=1.1)), size="insert")
# ============ dwaraka again: check the chart, do your work, mood stays level ============
shot("check chart", at("l10",0), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(LEVEL), actions=BLINK(0.6) + [["pose",0.4,0.4,{"nod":3},"soft"],["pose",0.85,0.3,{"nod":0},"soft"]])],
     cam=[[0,530,SA,2.0,FEET,"lin"],[1,520,SA-8,2.1,FEET,"inout"]],
     fx=fxs(*chart(485, SA - 40, 150, 130, [0.4, 1.0, 0.1, 0.8, 0.0], [0.0, 0.25, 0.5, 0.75, 1.0], size=14, halo=4.5)), size="full")
shot("your work", at("l10",3), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM), actions=[["walk",0.0,1.7,{"from":380,"to":500}]])],
     cam=[[0,480,DW,2.2,FEET,"lin"],[1,530,DW-8,2.3,FEET,"inout"]],
     fx=fxs(level(size=13, gain=1.7, half=40) + chart(625, DW - 190, 100, 90, [0.3, 0.9, 0.2, 0.8, 0.1], [-1, -1, -1, -1, -1], size=12, halo=4, pen=False)[0]), size="wide")
# ============ verse card (plain dark) + loop ============
shot("card", at("l10",9,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l11",
     fx={"spark":{"size":22,"color":LEVELC,"flutter":0,"trail":0.5,"gain":0.8,"path":[[0,470,1150,{"ease":"lin"}],[7.5,610,1150,{"ease":"inout"}]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,448,DW-226,5.5,900,"lin"],[0.9,446,DW-226,5.2,900,"inout"],[1,446,DW-226,5.2,900,"lin"]],
              "glints":chart(372, DW - 186, 78, 46, [0.25, 0.95, 0.1, 0.85, 0.0], [-1, 9, 9, 9, 9], size=11, halo=4.0, pen=False)[0]
              + [{"world":[372, DW - 197.5],"size":50,"base":0.5,"peak":0.3,"period":1.5,"color":LEVELC}]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

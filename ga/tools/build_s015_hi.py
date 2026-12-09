#!/usr/bin/env python3
"""Short s015 shot plan: new team lead, bad example -> Gita 3.21 (what the great one does, the rest do).
Idea-object: FOOTPRINTS OF LIGHT. Every step Arjuna takes leaves a glowing print and the ranks' feet land exactly in them:
dim, crooked amber prints while he slouches in late; bright, even gold prints once he walks straight and arrives first.
Modern office pictures are illustration. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s015"
FEET = 1425; HEAD = 262
G_, D_, P_, C_ = 1460, 1470, 1470, 1460          # floors: gold_army, dwaraka, palace_night, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0,"speech":False, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
DH = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}
SJ = lambda **k: {"character":"sanjaya","scale":2.0,"speech":False, **k}
BH = lambda **k: {"character":"bhishma","scale":2.0,"speech":False, **k}
DR = lambda **k: {"character":"drona","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SLUMP = {"brow":-1.0,"smile":-0.8,"nod":17,"lean":6,"arm_near":[12,16],"hn":0}; UP = {"smile":0.7,"nod":-3,"lean":0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.86, 0.45); AMBER = (1.0, 0.52, 0.20); COOL = (0.80, 0.93, 1.0)
J = lambda who, joint="crown", dx=0, dy=0: {"who":who,"joint":joint,"dx":dx,"dy":dy}
def gl(w, col=GOLD, **k):
    d = {"world":list(w)} if isinstance(w, (list, tuple)) else dict(w)
    d.update({"size":110,"base":0.45,"peak":0.5,"period":2.2,"color":col}); d.update(k); return d
JIT = [(0,-8),(14,9),(-9,-12),(18,7),(-6,-10),(11,12),(-13,-6),(8,10)]
def prints(x0, x1, t0, dur, n, floor, good=True, size=None, follow=(), start=0.0):
    """glowing prints of a walk from x0 to x1 (shot-relative start t0, length dur); follow = shot-relative times a follower lands."""
    out = []
    for k in range(n):
        u = (k + 0.5) / n; x = x0 + (x1 - x0) * u; y = floor + 14
        if not good: x += JIT[k % 8][0]; y += abs(JIT[k % 8][1]) * 0.9
        t = t0 + dur * u
        d = gl((round(x), round(y)), GOLD if good else AMBER, size=round((size or (95 if good else 75)) * 2.2), base=0.85 if good else 0.85,
               peak=0.35 if good else 0.2, period=2.6, phase=0.13 * k)
        if t > start: d["on"] = [t, 99]
        fl = [f + dur * u for f in follow]
        if fl: d["at"] = fl; d["flash"] = 0.5
        out.append(d)
    return out
def halo(x, y, col=GOLD, **k): return gl((x, y), col, **dict({"size":260,"base":0.10,"peak":0.12,"period":3.0}, **k))

# ============ HOOK: Arjuna slumps in front, the young warrior behind copies the exact slump ============
HOOK_CAST = lambda: [A(x=520, pose="stand", adjust=dict(CALM, nod=2), actions=[["pose",0.12,0.45,SLUMP,"soft"]]),
                     DH(x=300, pose="stand", adjust=CALM, actions=[["pose",0.75,0.45,SLUMP,"soft"]])]
HOOK_FX = lambda: {"glints":[gl((530,G_+16), AMBER, size=380, base=0.9, peak=0.4, at=[0.15]),
                             gl((310,G_+16), AMBER, size=380, base=0.9, peak=0.4, at=[0.78]),
                             gl((420,G_+24), AMBER, size=260, base=0.7, peak=0.2), halo(530, G_+10, AMBER, size=520, base=0.25)]}
shot("slump", 0, "gold_army", HOOK_CAST(), cam=[[0,420,G_,2.7,1540,"lin"],[1,420,G_,2.9,1540,"inout"]], fx=HOOK_FX(), size="medium")
shot("on time", at("l01",5), "gold_army",
     [A(x=480, pose="stand", adjust=dict(TENSE, eye=1.0), actions=[["pose",0.05,0.45,{"arm_near":[62,112],"hn":1,"brow":2.6},"soft"],["pose",0.6,0.4,{"nod":4}]] + BLINK(0.8))],
     cam=[[0,488,G_-HEAD+4,5.4,820,"lin"],[1,486,G_-HEAD+4,6.0,820,"inout"]], size="closeup",
     fx={"glints":[gl(J("arjuna","crown",-70,40), AMBER, size=90, base=0.5, peak=0.4, at=[0.3])]})
shot("walks late", at("l01",8), "gold_army",
     [BH(x=600, face=-1, pose="stand", adjust=WORRY), DR(x=740, face=-1, pose="stand", adjust=WORRY, actions=[["pose",0.9,0.5,{"brow":2.0,"nod":4}]]),
      SJ(x=880, face=-1, pose="stand", adjust=WORRY),
      A(x=180, pose="stand", adjust=dict(SLUMP, eye=0.6), actions=[["walk",0.0,1.7,{"from":180,"to":440}]])],
     cam=[[0,420,G_,1.45,FEET,"lin"],[1,560,G_,1.45,FEET,"inout"]],
     fx={"glints":prints(180, 440, 0.0, 1.7, 4, G_, good=False, size=90)}, after=[["dust",1.3,9,30]])
shot("krishna said", at("l01",13), "dwaraka",
     [K(x=560, pose="stand", speech=False, actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.8,0.4,{"nod":4,"smile":0.6}]])],
     cam=[[0,560,D_-160,1.9,1000,"lin"],[0.25,560,D_-170,2.3,960,"whip_in"],[1,575,D_-190,3.2,940,"inout"]], size="medium",
     fx={"shutter":1.6,"blur_q":1,"glints":[gl(J("krishna","hand",0,-30), GOLD, size=120, base=0.6, at=[0.6]), gl(J("krishna","crown"), COOL, size=110, base=0.16, peak=0.8, period=2.6)]})
shot("feet follow", at("l01",17), "gold_army",
     [A(x=360, pose="stand", adjust=SLUMP, actions=[["walk",0.0,1.3,{"from":360,"to":540}]]),
      DH(x=180, pose="stand", adjust=SLUMP, actions=[["walk",0.45,1.3,{"from":180,"to":360}]])],
     cam=[[0,380,1440,4.2,960,"lin"],[1,470,1440,4.5,960,"inout"]], size="insert",
     fx={"glints":prints(360, 540, 0.0, 1.3, 3, G_, good=False, size=110) + prints(180, 360, -0.4, 1.3, 3, G_, good=False, size=110, follow=[0.45])})
shot("rest copy", at("l01",21), "gold_army",
     [A(x=440, pose="stand", adjust=SLUMP, actions=[["walk",0.0,1.5,{"from":440,"to":640}]]),
      DH(x=280, pose="stand", adjust=SLUMP, actions=[["walk",0.2,1.5,{"from":280,"to":470}]]),
      SJ(x=140, pose="stand", adjust=SLUMP, actions=[["walk",0.4,1.5,{"from":140,"to":320}]])],
     cam=[[0,420,G_,1.5,FEET,"lin"],[1,500,G_,1.42,FEET,"inout"]],
     fx={"glints":prints(220, 640, -0.6, 2.1, 6, G_, good=False, size=95, follow=[0.6, 1.1])}, after=[["dust",1.3,9,30]])
# ============ you think they listen; they watch ============
shot("listens", at("l02",0), "palace_night",
     [A(x=380, pose="stand", adjust=dict(WORRY, nod=2), actions=[["open_palms",0.2,0.7,{},"soft"],["pose",1.4,0.5,{"arm_near":[86,4],"hn":1},"soft"],["pose",2.2,0.5,SLUMP,"soft"]]),
      DH(x=620, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.6,0.5,{"nod":6}]] + BLINK(1.5)),
      SJ(x=780, face=-1, pose="stand", adjust=CALM, actions=[["pose",1.0,0.5,{"nod":6}]] + BLINK(2.1))],
     cam=[[0,560,P_,1.85,FEET,"lin"],[1,560,P_-20,2.05,FEET,"inout"]],
     fx={"glints":[gl((380,P_+16), AMBER, size=280, base=0.9, peak=0.25), gl((300,P_+24), AMBER, size=220, base=0.8, peak=0.2)]},
     after=[["chamber_fg",-60]])
shot("no team", at("l02",8), "palace_night",
     [DH(x=560, face=-1, pose="stand", adjust=dict(CALM, nod=10), actions=[["pose",0.2,0.5,{"nod":16,"brow":0.8},"soft"]] + BLINK(0.9))],
     cam=[[0,566,P_-HEAD+4,5.4,820,"lin"],[1,564,P_-HEAD+4,6.1,820,"inout"]], size="closeup",
     fx={"glints":[gl((520,P_-HEAD+150), AMBER, size=120, base=0.5, peak=0.3, period=1.8)]})
shot("watching", at("l02",10), "palace_night",
     [A(x=360, pose="stand", adjust=WORRY, actions=[["pose",0.2,0.6,SLUMP,"soft"]]),
      DH(x=560, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.8,0.6,SLUMP,"soft"]]),
      SJ(x=700, face=-1, pose="stand", adjust=CALM, actions=[["pose",1.4,0.6,SLUMP,"soft"]])],
     cam=[[0,560,P_-150,2.9,1000,"lin"],[1,540,P_-155,3.2,1000,"inout"]], size="medium",
     fx={"glints":[gl(J("arjuna","crown",0,-50), AMBER, size=170, base=0.75, at=[0.2]), gl(J("dhrishtadyumna","crown",0,-50), AMBER, size=160, base=0.7, on=[0.8,9]),
                   gl(J("sanjaya","crown",0,-50), AMBER, size=160, base=0.7, on=[1.4,9])]})
# ============ ten minutes late today, twenty tomorrow ============
shot("ten late", at("l03",0), "dwaraka",
     [A(x=260, pose="stand", adjust=dict(SLUMP, eye=0.5), actions=[["walk",0.0,1.8,{"from":260,"to":500}],["pose",1.85,0.3,{"eye":0.0}],["pose",2.05,0.3,{"eye":0.6}]])],
     cam=[[0,330,D_,1.75,FEET,"lin"],[1,470,D_,1.85,FEET,"inout"]],
     fx={"glints":prints(260, 500, 0.0, 1.8, 4, D_, good=False, size=100)})
shot("twenty late", at("l03",6), "gold_army",
     [A(x=800, face=-1, pose="stand", adjust=WORRY, actions=[["pose",1.0,0.6,{"brow":2.4,"nod":4},"soft"]] + BLINK(1.7)),
      DH(x=120, pose="stand", adjust=SLUMP, actions=[["walk",0.1,2.0,{"from":120,"to":420}]]),
      SJ(x=20, pose="stand", adjust=SLUMP, actions=[["walk",0.6,1.8,{"from":20,"to":260}]])],
     cam=[[0,360,G_,1.42,FEET,"lin"],[1,520,G_,1.42,FEET,"inout"]],
     fx={"glints":prints(120, 420, 0.1, 2.0, 5, G_, good=False, size=90) + prints(20, 260, 0.6, 1.8, 4, G_, good=False, size=80)},
     after=[["dust",1.3,9,30]])
# ============ Arjuna too stood at the front ============
shot("front", at("l04",0), "gold_army",
     [BH(x=380, pose="stand", adjust=CALM), DR(x=700, face=-1, pose="stand", adjust=CALM),
      A(x=540, pose="stand", adjust=dict(UP, nod=0), actions=[["pose",0.4,0.8,{"nod":-5,"smile":0.4},"soft"]] + BLINK(1.8))],
     cam=[[0,540,G_,2.3,1500,"lin"],[1,540,G_-30,2.7,1500,"inout"]], size="full",
     fx={"glints":[gl((540,G_+16), GOLD, size=340, base=0.9, peak=0.3), halo(540, G_+10, size=480, base=0.22)]})
shot("eyes", at("l04",9), "gold_army",
     [BH(x=500, face=-1, pose="stand", adjust=dict(CALM, nod=4), actions=BLINK(0.6) + [["pose",1.1,0.5,{"nod":8,"brow":0.6},"soft"]] + BLINK(1.9))],
     cam=[[0,506,G_-HEAD+4,5.6,820,"lin"],[1,505,G_-HEAD+4,6.3,820,"inout"]], size="closeup",
     fx={"glints":[gl((440,G_-HEAD+140), GOLD, size=110, base=0.4, peak=0.4, period=1.7)]})
shot("told him", at("l04",14), "dwaraka",
     [A(x=420, pose="stand", adjust=WORRY, actions=[["pose",0.5,0.5,{"nod":4,"brow":1.4},"soft"]]),
      K(x=640, face=-1, pose="stand", speech=False, actions=[["right_hand",0.2,0.6,{},"big"],["pose",0.9,0.4,{"smile":0.8}]])],
     cam=[[0,520,D_-150,2.4,1000,"lin"],[1,530,D_-160,2.7,1000,"inout"]], size="medium",
     fx={"glints":[gl(J("krishna","crown"), COOL, size=110, base=0.2, peak=0.8, at=[0.5]), gl(J("krishna","hand",0,-30), GOLD, size=100, base=0.5, on=[0.5,9])]})
# ============ Krishna: what the great one does, the rest do ============
shot("great one", at("l05",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.15,0.8,{},"soft"],["pose",1.1,0.5,{"nod":-4,"smile":0.6}]])],
     cam=[[0,470,C_,2.2,FEET+20,"lin"],[1,480,C_-20,2.45,FEET+20,"inout"]],
     fx={"glints":prints(280, 520, 0.2, 1.4, 4, C_, good=True, size=100)}, after=[["bloom",0.0,1.8,540,1100,520,0.18]])
shot("others do", at("l05",5), "gold_army",
     [A(x=300, pose="stand", adjust=UP, actions=[["namaste",0.05,0.5,{},"soft"]]),
      BH(x=470, face=-1, pose="stand", adjust=CALM, actions=[["namaste",0.45,0.5,{},"soft"]]),
      DR(x=620, face=-1, pose="stand", adjust=CALM, actions=[["namaste",0.8,0.5,{},"soft"]]),
      DH(x=770, face=-1, pose="stand", adjust=CALM, actions=[["namaste",1.15,0.5,{},"soft"]])],
     cam=[[0,520,G_,1.62,FEET,"lin"],[1,540,G_,1.72,FEET,"inout"]],
     fx={"glints":[gl(J(w,"hand",0,-10), GOLD, size=90, base=0.15, peak=0.9, period=99, at=[t], flash=0.8) for w, t in
                   (("arjuna",0.3),("bhishma",0.7),("drona",1.05),("dhrishtadyumna",1.4))] +
                  [gl((x, G_+6), GOLD, size=100, base=0.5, peak=0.2) for x in (300,470,620,770)]})
# ============ the standard he sets, the world walks behind ============
shot("standard", at("l06",0), "palace_night",
     [K(x=540, pose="stand", actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.8,0.5,{"smile":0.9,"nod":3},"soft"]] + BLINK(1.6))],
     cam=[[0,550,P_-200,2.7,940,"lin"],[1,552,P_-210,3.1,940,"inout"]], size="medium",
     fx={"glints":[gl(J("krishna","hand",0,-40), GOLD, size=160, base=0.75, peak=0.4, at=[0.55]), halo(560, P_-260)]},
     after=[["bloom",0.5,1.4,560,1000,420,0.2]])
shot("world walks", at("l06",6), "gold_army",
     [A(x=380, pose="stand", adjust=UP, actions=[["walk",0.0,1.8,{"from":380,"to":700}]]),
      DH(x=200, pose="stand", adjust=UP, actions=[["walk",0.3,1.8,{"from":200,"to":500}]]),
      SJ(x=50, pose="stand", adjust=UP, actions=[["walk",0.6,1.8,{"from":50,"to":330}]])],
     cam=[[0,400,G_,1.45,FEET,"lin"],[1,560,G_,1.45,FEET,"inout"]],
     fx={"glints":prints(380, 700, 0.0, 1.8, 5, G_, good=True, size=100) + prints(200, 380, -0.7, 1.0, 3, G_, good=True, size=100, follow=[0.9, 1.5])},
     after=[["dust",1.3,9,30]])
# ============ meaning: rules are taught by doing ============
shot("rules", at("l07",0), "dwaraka",
     [A(x=460, pose="stand", adjust=TENSE, actions=[["right_hand",0.0,0.4,{},"big"],["pose",0.55,0.4,{"brow":0.0,"eye":1.0,"nod":6,"smile":-0.3},"soft"]]),
      DH(x=660, face=-1, pose="stand", adjust=dict(WORRY, nod=10))],
     cam=[[0,540,D_-170,2.8,960,"lin"],[1,545,D_-175,3.05,960,"out"]], size="medium",
     fx={"glints":[gl(J("arjuna","hand",0,-20), AMBER, size=100, base=0.45, peak=0.4, at=[0.2])]})
shot("by doing", at("l07",2), "dwaraka",
     [A(x=380, pose="stand", adjust=UP, actions=[["walk",0.1,1.3,{"from":380,"to":560}]]),
      DH(x=200, pose="stand", adjust=UP, actions=[["walk",0.8,1.3,{"from":200,"to":380}],["pose",2.2,0.5,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,420,1450,4.2,960,"lin"],[1,440,D_-150,2.4,1000,"inout"]], size="insert",
     fx={"glints":prints(380, 560, 0.1, 1.3, 3, D_, good=True, size=120) + prints(200, 380, -0.6, 1.3, 3, D_, good=True, size=120, follow=[0.8])})
shot("first in", at("l07",8), "palace_night",
     [A(x=260, pose="stand", adjust=UP, actions=[["walk",0.0,1.4,{"from":260,"to":500}],["pose",1.5,0.5,{"smile":0.8,"nod":-2},"soft"]])],
     cam=[[0,350,P_,2.3,1480,"lin"],[1,470,P_,2.5,1480,"inout"]], size="full",
     fx={"glints":prints(260, 500, 0.0, 1.4, 4, P_, good=True, size=110)}, after=[["chamber_fg",-60]])
shot("say nothing", at("l07",13), "palace_night",
     [A(x=480, pose="stand", adjust=dict(CALM, nod=0), actions=[["pose",0.3,0.6,{"smile":1.0,"nod":4},"soft"]] + BLINK(1.2))],
     cam=[[0,488,P_-HEAD+4,5.6,820,"lin"],[1,486,P_-HEAD+4,6.3,820,"inout"]], size="closeup",
     fx={"glints":[gl((420,P_-HEAD+150), GOLD, size=120, base=0.55, peak=0.3, period=1.8)]})
shot("then watch", at("l08",0), "gold_army",
     [A(x=780, face=-1, pose="stand", adjust=UP, actions=[["pose",1.4,0.6,{"smile":1.0,"nod":-4},"soft"]]),
      DH(x=300, pose="stand", adjust=UP, actions=[["walk",0.0,1.6,{"from":300,"to":600}]]),
      SJ(x=160, pose="stand", adjust=UP, actions=[["walk",0.3,1.6,{"from":160,"to":450}]]),
      DR(x=20, pose="stand", adjust=UP, actions=[["walk",0.6,1.6,{"from":20,"to":300}]])],
     cam=[[0,400,G_,1.42,FEET,"lin"],[1,560,G_,1.42,FEET,"inout"]],
     fx={"glints":prints(300, 780, -0.8, 2.2, 6, G_, good=True, size=100, follow=[0.8, 1.2, 1.6])}, after=[["dust",1.3,9,30]])
# ============ verse card + loop ============
shot("card a", at("l08",8), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,C_,1.5,FEET+170,"lin"],[1,540,C_,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"glints":prints(220, 520, -1, 1.0, 4, C_, good=True, size=90)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l09",5), "cosmic",
     [A(x=300, pose="stand", adjust=UP, actions=[["walk",0.0,2.6,{"from":300,"to":620}]]),
      DH(x=120, pose="stand", adjust=UP, actions=[["walk",0.5,2.6,{"from":120,"to":420}]])],
     cam=[[0,380,C_,1.4,FEET+170,"lin"],[1,500,C_,1.45,FEET+170,"inout"]], verse_card="l09",
     fx={"glints":prints(300, 620, 0.0, 2.6, 5, C_, good=True, size=90) + prints(120, 300, -1, 1.0, 3, C_, good=True, size=90, follow=[1.2])})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = dict(HOOK_FX(), cam=[[0,420,G_,2.9,1540,"lin"],[0.9,420,G_,2.7,1540,"inout"],[1,420,G_,2.7,1540,"lin"]])
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

#!/usr/bin/env python3
"""Short s010 shot plan: swore "not today", did it again -> Gita 3.36-3.37 (desire is the foe that pulls you).
Idea-object: a THIN THREAD OF LIGHT tied to Arjuna's wrist (red-gold knot + dotted thread) that pulls his hand toward
a glowing thing (a phone screen, modern illustration). Krishna names it; in the last story shots Arjuna sees the thread
and holds it. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s010"
FEET = 1425; HEAD = 262
PN, DW, CO, FC, BF = 1470, 1470, 1450, 1460, 1458
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
def blink(t): return [["pose",t,0.12,{"eye":0.0}],["pose",t+0.14,0.14,{"eye":1.0}]]
GOLD = (1.0, 0.88, 0.55); COOL = (0.80, 0.93, 1.0); SCREEN = (0.50, 0.72, 1.0); RED = (1.0, 0.50, 0.30)
REACH = [62, 4]; PULL = [28, 118]; REST = [12, 8]; LOOKH = [70, 70]; ASK = [62, 112]
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def thread(n=11, ddx=10, ddy=11, base=0.95, who="arjuna", **k):
    """the dotted thread of light running from the wrist toward what pulls it (rigid with the hand)."""
    return [dict({"who":who,"joint":"hand","dx":6 + ddx * (i + 1), "dy":-6 + ddy * (i + 1),"size":34 - 2 * i,"base":min(1.2, base * 1.6) * (1 - 0.05 * i),
                  "peak":0.45,"period":1.3,"phase":i * 0.11,"color":RED}, **k) for i in range(n)]
def knot(g=None, who="arjuna", **k):
    """the knot of light on the wrist (spark)."""
    d = {"size":13,"flutter":0.6,"trail":0.12,"color":RED,"path":[[0,{"who":who,"joint":"hand","dx":4,"dy":-6}],[9,{"who":who,"joint":"hand","dx":4,"dy":-6}]]}
    if g: d["gkeys"] = g
    d.update(k); return d
STX = 640; ST = ["stool", STX, PN - 58, 74]; PH = [STX, PN - 66]     # the glowing phone on a low stool
def phone(**k): return dict({"shape":"phone","world":PH,"size":60,"base":0.7,"peak":0.6,"period":99,"flash":0.45,"color":SCREEN}, **k)

# ============ HOOK: swore not today, the hand goes out again ============
shot("swear", 0, "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=REACH, hn=1, lean=3),
        actions=[["pose",1.25,0.3,{"arm_near":PULL,"hn":2,"lean":-2,"brow":2.0},"quick"],["pose",1.6,0.4,{"nod":2},"soft"]])],
     cam=[[0,500,PN-150,2.6,1050,"lin"],[1,505,PN-150,2.9,1050,"inout"]],
     fx={"spark":knot([[0,1.0],[1.3,1.3]]), "glints":thread() + [phone(at=[0.3])]}, before=[ST], size="medium")
shot("pulled again", at("l01",5), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=PULL, hn=2, lean=-2, brow=2.0),
        actions=[["pose",0.25,0.35,{"arm_near":REACH,"hn":1,"lean":5},"quick"],["pose",0.9,0.4,{"brow":3.0,"nod":10}]])],
     cam=[[0,515,PN-170,3.8,960,"lin"],[1,525,PN-165,4.2,960,"inout"]],
     fx={"spark":knot([[0,1.0],[0.3,1.6],[1.0,1.2]]), "glints":thread(base=0.7) + [phone(at=[0.25,1.0])]}, before=[ST], size="medium")
shot("asked krishna", at("l01",10), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.6,{"arm_near":ASK,"hn":1,"brow":2.0},"soft"]]),
      K(x=700, face=-1, pose="stand", speech=False, actions=[["pose",0.9,0.6,{"nod":6,"smile":0.7},"soft"]])],
     cam=[[0,600,DW,1.35,FEET,"lin"],[1,540,DW,1.45,FEET,"inout"]],
     fx={"spark":knot([[0,0.8]]), "glints":[crown("krishna", at=[0.8])]})
shot("krishna face", at("l01",15), "dwaraka",
     [K(x=700, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.6,{"nod":5,"smile":0.9},"soft"]]+blink(0.9))],
     cam=[[0,692,DW-HEAD+4,5.4,820,"lin"],[1,690,DW-HEAD+4,6.1,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=110, base=0.2, at=[0.3])]})
# ============ 11 p.m., five minutes, morning regret ============
shot("eleven", at("l02",0), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=REST, hn=1), actions=[["pose",0.9,0.7,{"arm_near":REACH,"hn":1,"lean":4},"soft"]])],
     cam=[[0,520,PN,1.3,FEET,"lin"],[1,540,PN,1.5,FEET,"inout"]],
     fx={"spark":knot([[0,0.6],[1.5,1.1]]), "glints":thread(base=0.45) + [phone(at=[0.4,1.4])]}, before=[ST])
shot("five minutes", at("l02",4), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, arm_near=REACH, hn=1, lean=4),
        actions=[["pose",0.2,0.8,{"arm_near":[96,60],"hn":2,"lean":0,"nod":10,"smile":0.6},"soft"],["pose",1.6,0.3,{"eye":0.0}],["pose",1.95,0.3,{"eye":1.0}]])],
     cam=[[0,470,PN-HEAD+20,3.6,900,"lin"],[1,470,PN-HEAD+20,4.0,900,"inout"]], size="medium",
     fx={"spark":knot([[0,1.0]]), "glints":[phone(world=None, who="arjuna", joint="hand", dx=14, dy=-16, size=56, base=0.8, on=[0.7,9])]})
shot("morning regret", at("l02",7), "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=dict(SAD, arm_near=REST, hn=1),
        actions=[["pose",0.2,0.9,{"arm_near":[120,150],"hn":4,"nod":18,"lean":5},"soft"]])],
     cam=[[0,470,FC,1.7,FEET,"lin"],[1,475,FC-30,2.1,FEET-60,"inout"]],
     fx={"spark":knot([[0,0.5],[2.0,0.35]])})
# ============ Arjuna asked it on the battlefield ============
CH = [660, 1.0]
shot("battlefield", at("l03",0), "battlefield",
     [A(x=380, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.6,0.7,{"nod":10,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", face=-1, speech=False, actions=[["pose",0.9,0.6,{"nod":6},"soft"]])],
     cam=[[0,640,BF,1.3,FEET,"lin"],[1,500,BF,1.2,FEET,"inout"]], chariot=CH,
     fx={"spark":knot([[0,0.7]]), "glints":[crown("krishna", size=100, phase=0.3)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("walks to him", at("l03",4), "battlefield",
     [A(x=300, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.0,1.3,{"from":280,"to":430}],["pose",1.35,0.5,{"arm_near":ASK,"hn":1},"soft"]])],
     cam=[[0,330,BF,1.75,FEET,"lin"],[1,440,BF,1.85,FEET,"inout"]], chariot=CH,
     fx={"spark":knot([[0,0.8]]), "glints":thread(n=6, base=0.35)}, after=[["dust",1.3,9,36]])
shot("arjuna asks", at("l04",0), "battlefield",
     [A(x=430, pose="stand", adjust=WORRY,
        actions=[["pose",0.3,0.6,{"arm_near":ASK,"hn":1,"brow":2.0}],["pose",1.7,0.5,{"arm_near":[50,70],"nod":4}],["pose",2.5,0.5,{"arm_near":ASK,"brow":2.5}]]),
      K(x=670, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,470,BF-200,3.0,900,"lin"],[1,465,BF-215,3.4,900,"inout"]], chariot=CH, size="medium",
     fx={"spark":knot([[0,0.9]]), "glints":thread(n=6, base=0.4, ddx=16, ddy=-3)})
shot("wrong anyway", at("l04",6), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, arm_near=PULL, hn=2, lean=-4),
        actions=[["pose",0.4,0.6,{"arm_near":[40,60],"hn":2},"soft"],["pose",1.1,0.35,{"arm_near":REACH,"hn":1,"lean":4},"quick"]])],
     cam=[[0,480,PN-150,2.4,1000,"lin"],[1,510,PN-150,2.6,1000,"whip_in"]],
     fx={"spark":knot([[0,1.0],[1.1,1.6],[2.0,1.3]]), "glints":thread(base=0.7) + [phone(at=[1.1])]}, before=[ST], size="medium")
shot("as if forced", at("l04",12), "battlefield",
     [A(x=430, pose="stand", adjust=dict(TENSE, eye=1.0), actions=[["pose",0.3,0.5,{"brow":3.0,"nod":4}],["pose",1.4,0.4,{"nod":12}]]+blink(2.0))],
     cam=[[0,438,BF-HEAD+4,5.6,820,"lin"],[1,436,BF-HEAD+4,6.3,820,"inout"]], size="medium",
     fx={"glints":[{"world":[300,1100],"size":200,"base":0.06,"peak":0.3,"period":3.1,"color":GOLD}, crown("arjuna", size=60, base=0.1, peak=0.3, color=RED, dy=150, dx=60)]})
# ============ Krishna names it ============
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
shot("it is desire", at("l05",0), "cosmic",
     [K(x=540, pose="stand", actions=[["right_hand",0.15,0.6,{},"soft"],["pose",0.9,0.5,{"nod":4}]])],
     cam=[[0,560,CO-210,3.8,900,"lin"],[1,560,CO-215,4.3,900,"inout"]], size="medium",
     fx={"spark":knot(who="krishna", path=[[0,KH()],[3,KH()]], size=16, gkeys=[[0,0.4],[0.7,1.3]])}, after=[["bloom",0.0,1.4,540,1000,520,0.16]])
shot("anger", at("l05",3), "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, arm_near=[30,40], hn=1), actions=[["pose",0.15,0.3,{"hn":2,"brow":3.0,"lean":6},"quick"]])],
     cam=[[0,480,FC,1.8,FEET,"lin"],[1,480,FC-20,2.0,FEET-40,"whip_in"]],
     fx={"spark":knot([[0,0.8],[0.3,1.8],[1.3,1.4]]), "glints":thread(n=7, base=0.5, ddx=14, ddy=10)})
shot("rajas", at("l05",6), "dwaraka",
     [K(x=560, pose="stand", adjust=CALM, actions=[["pose",0.2,0.6,{"nod":5},"soft"]]+blink(1.2))],
     cam=[[0,568,DW-HEAD+4,5.2,820,"lin"],[1,570,DW-HEAD+4,5.9,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=110, base=0.2, at=[0.4])]})
shot("never full", at("l06",0), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=REACH, hn=1, lean=4), actions=[["pose",0.8,0.6,{"lean":7,"nod":12},"soft"]])],
     cam=[[0,560,PN,1.25,FEET,"lin"],[1,540,PN,1.4,FEET,"inout"]],
     fx={"spark":knot([[0,1.2]]), "glints":thread(base=0.6) + [phone(size=60, at=[0.5,1.3]), phone(world=[780,PN-180], size=50, base=0.4, on=[0.6,9]),
         phone(world=[300,PN-240], size=46, base=0.35, on=[1.1,9])]}, before=[ST])
shot("great sinner", at("l06",5), "dwaraka",
     [K(x=560, pose="stand", actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.9,0.5,{"brow":1.0,"nod":4}]])],
     cam=[[0,575,DW-200,3.4,900,"lin"],[1,580,DW-215,3.8,900,"inout"]], size="medium",
     fx={"spark":knot(who="krishna", path=[[0,KH()],[3,KH(30,-46)]], size=16, gkeys=[[0,0.6],[0.6,1.4]]), "glints":[crown("krishna", at=[0.7])]})
shot("know the enemy", at("l06",9), "forest_clearing",
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[40,30], hn=1), actions=[["pose",0.6,0.6,{"arm_near":LOOKH,"nod":14,"brow":1.5},"soft"]]),
      K(x=660, face=-1, pose="stand", actions=[["pose",0.1,0.6,{"arm_near":[84,20],"hn":1},"soft"],["pose",1.2,0.5,{"nod":6}]])],
     cam=[[0,520,FC,1.55,FEET,"lin"],[1,530,FC,1.7,FEET,"inout"]],
     fx={"spark":knot([[0,0.8],[0.7,1.4]]), "glints":thread(n=6, base=0.5, ddx=14, ddy=6) + [crown("krishna", at=[0.5])]})
# ============ it is not you ============
shot("that pull", at("l07",0), "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, arm_near=LOOKH, hn=1, nod=14), actions=[["pose",0.5,0.8,{"brow":0.5,"nod":16},"soft"]]+blink(1.2))],
     cam=[[0,500,FC-170,3.4,940,"lin"],[1,505,FC-175,3.8,940,"inout"]], size="medium",
     fx={"spark":knot([[0,1.2]]), "glints":thread(base=0.6, ddx=15, ddy=-8)})
shot("not you", at("l07",3), "dwaraka",
     [A(x=460, pose="stand", speech=False, adjust=dict(WORRY, brow=1.5), actions=[["pose",0.2,0.6,{"brow":0.3,"smile":0.6,"nod":-2},"soft"]]+blink(0.7))],
     cam=[[0,468,DW-HEAD+4,5.6,820,"lin"],[1,466,DW-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[{"world":[700,1080],"size":180,"base":0.08,"peak":0.3,"period":2.7,"color":GOLD}]})
shot("desire pulls", at("l07",6), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(WORRY, arm_near=REACH, hn=1, lean=5),
        actions=[["walk",0.3,1.4,{"from":360,"to":460}],["pose",1.8,0.6,{"nod":14,"lean":0,"arm_near":LOOKH},"soft"]])],
     cam=[[0,480,FC,1.2,FEET,"lin"],[1,520,FC,1.35,FEET,"inout"]],
     fx={"spark":knot([[0,1.0],[1.8,1.4]]), "glints":thread(n=12, base=0.55, ddx=20, ddy=-2)}, after=[["grass",1.5,3,1545,-300,1400,7,2.0]])
# ============ next time: stop, name it, hold it ============
shot("next time", at("l08",0), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=REST, hn=1), actions=[["pose",0.3,0.5,{"arm_near":REACH,"lean":4},"quick"]])],
     cam=[[0,500,PN-150,2.6,1050,"lin"],[1,500,PN-150,2.8,1050,"inout"]],
     fx={"spark":knot([[0,0.8],[0.4,1.4]]), "glints":thread() + [phone(at=[0.3])]}, before=[ST], size="medium")
shot("holds it", at("l08",5), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=REACH, hn=1, lean=4),
        actions=[["pose",0.15,0.6,{"arm_near":LOOKH,"hn":2,"lean":0,"nod":12,"brow":0.5},"soft"],["pose",1.2,0.6,{"arm_near":PULL,"smile":0.6,"nod":6},"soft"]])],
     cam=[[0,530,PN-170,4.0,960,"lin"],[1,520,PN-175,4.4,960,"inout"]], size="medium",
     fx={"spark":knot([[0,1.4],[0.8,1.8],[1.6,0.7]]), "glints":thread(base=0.6, gain=1.0) + [phone(base=0.3)]}, before=[ST])
shot("this is desire", at("l08",10), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, arm_near=PULL, hn=2), actions=[["pose",0.2,0.6,{"smile":1.0,"nod":-3},"soft"]]+blink(0.8))],
     cam=[[0,436,PN-HEAD+4,5.4,820,"lin"],[1,434,PN-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"spark":knot([[0,0.6]]), "glints":[phone(base=0.2, size=50)]}, before=[ST])
# ============ verse card + loop ============
shot("card a", at("l09",0,0.2), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO-60,2.3,1300,"lin"],[1,540,CO-60,2.45,1300,"inout"]], verse_card="l09",
     fx={"spark":knot(who="krishna", path=[[0,540,1180],[4,540,1180]], size=18, flutter=3)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l09",5), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, arm_near=PULL, hn=2), actions=[["pose",1.0,0.6,{"smile":0.9,"nod":-2},"soft"]])],
     cam=[[0,560,PN,1.3,FEET,"lin"],[1,540,PN,1.4,FEET,"inout"]], verse_card="l09",
     fx={"spark":knot([[0,0.7]]), "glints":[phone(base=0.35)]}, before=[ST])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,505,PN-150,2.75,1050,"lin"],[0.9,500,PN-150,2.6,1050,"inout"],[1,500,PN-150,2.6,1050,"lin"]], "spark":knot([[0,1.0]]), "glints":thread() + [phone()]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

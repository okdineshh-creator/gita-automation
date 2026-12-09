#!/usr/bin/env python3
"""Short s023 shot plan: "I'm just being honest" -> Gita 17.15 (four tests for speech; truth is only one).
Idea-object: WORDS AS LIGHT leaving the mouth. A jagged red dart flies from Arjuna's mouth and stays stuck (a red glint)
in the listener's chest; at the end the same truth leaves as a soft gold wisp that settles on the listener's shoulder and
lifts his head. Four small glints mark the four tests. The listener is unnamed: modern illustration, not a Mahabharata
event. No arrows/props: spark and glints only. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s023"
FEET = 1425; HEAD = 262
FA, PN, BF, CO = 1450, 1470, 1458, 1460          # floors: forest_ashram palace_night battlefield cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
L = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}   # the unnamed stung listener
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SMUG = {"smile":0.5,"nod":-6,"brow":0.6}; HURT = {"brow":2.6,"smile":-1.0,"nod":16,"lean":6}
DOWN = {"arm_near":[20,24],"hn":1}; SHRUG = {"arm_near":[55,60],"hn":2}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.88, 0.55); COOL = (0.80, 0.93, 1.0); RED = (1.0, 0.22, 0.16); WARM = (1.0, 0.76, 0.40)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
MOUTH = lambda who="arjuna", f=1, dx=0, dy=0: {"who":who,"joint":"head","dx":f*14+dx,"dy":10+dy}
HEART = lambda who="dhrishtadyumna", dx=0, dy=0: {"who":who,"joint":"heart","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
def dart(f, dist, t0, t1, hold_to=30, size=34, end=None):
    """jagged red dart: mouth -> listener's chest on a zig-zag, then stuck there."""
    end = end or HEART("dhrishtadyumna", -f*12, 0); d = t1 - t0; p = [[0, MOUTH(f=f)], [t0, MOUTH(f=f)]]
    for i, (fr, dy) in enumerate([(0.25, -34), (0.5, 26), (0.75, -20)]):
        p.append([t0 + d*fr, MOUTH(f=f, dx=f*dist*fr, dy=dy), {"ease":"lin","flutter":0}])
    p += [[t1, end, {"ease":"lin","flutter":0}], [hold_to, end, {"flutter":0.6}]]
    return {"size":size,"color":RED,"trail":0.45,"flutter":0,"path":p,"t_in":t0,"gkeys":[[t1-0.05,1.2],[t1+0.1,1.7],[t1+0.6,0.75]]}
def stuck(f=1, t=0.0, size=60, **k):
    """the red glint that stays in the listener's chest."""
    g = dict({"who":"dhrishtadyumna","joint":"heart","dx":-f*12,"dy":0,"size":size,"base":0.55,"peak":0.6,"period":1.1,"color":RED}, **k)
    if t: g["on"] = [t, 99]
    return [g, dict(g, size=size*2.4, base=0.18, peak=0.15)]
def wisp(src, dst, t0, t1, size=34):
    P = lambda p: list(p) if isinstance(p, tuple) else [p]
    return {"size":size,"color":GOLD,"trail":0.6,"flutter":2,"t_in":max(0.01,t0),
            "path":[[0]+P(src),[t0]+P(src),[t1]+P(dst)+[{"ease":"inout","arc":60,"flutter":3}],[30]+P(dst)+[{"flutter":1}]],"gkeys":[[t1,1.0],[t1+0.4,1.4]]}
def four(who, pops, side=0, lit=None, dim_at=None, size=46, color=GOLD, dy=-40):
    """four small glints over a head = the four tests of speech. pops: shot times each appears."""
    out = []
    for k in range(4):
        g = {"who":who,"joint":"crown","dx":side+(-96+64*k),"dy":dy-(8 if k in (1,2) else 0),"size":size,"base":0.6,"peak":0.4,
             "period":2.2,"phase":k*0.25,"color":color}
        if pops: g["at"] = [pops[k]]; g["flash"] = 0.6
        if dim_at is not None and k != lit: g["on"] = [pops[k] if pops else -1, dim_at]
        elif pops: g["on"] = [pops[k], 99]
        if lit == k: g["color"] = (1.0, 0.96, 0.86); g["size"] = size*1.4
        out += [g, dict(g, size=g["size"]*2.3, base=0.2, peak=0.1)]
    return out

# ============ HOOK: a red dart leaves his mouth and sticks in the listener ============
OPEN = lambda: [A(x=420, pose="stand", speech=False, adjust=SMUG, actions=[["pose",0.05,0.25,{"nod":-8,"brow":1.4}],["pose",0.75,0.5,dict(SMUG, **SHRUG),"soft"]]),
                L(x=610, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.5,0.25,HURT]])]
shot("blunt", 0, "forest_ashram", OPEN(),
     cam=[[0,515,FA-190,2.7,960,"lin"],[1,518,FA-190,2.9,960,"inout"]], size="medium",
     fx={"spark":dart(1, 175, 0.08, 0.5, size=62), "glints":stuck(1, 0.5, 120)})
shot("stung face", at("l01",6), "forest_ashram",
     [L(x=610, face=-1, pose="stand", adjust=HURT, actions=[["pose",0.3,0.14,{"eye":0.0}],["pose",0.44,0.16,{"eye":1.0}],["pose",0.8,0.6,{"nod":20,"brow":3.0},"soft"]])],
     cam=[[0,602,FA-HEAD+30,5.0,800,"lin"],[1,602,FA-HEAD+30,5.6,800,"inout"]], size="medium",
     fx={"glints":stuck(1, 0, 90)})
shot("shrug wide", at("l01",10), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=SMUG, actions=[["open_palms",0.1,0.6,{},"soft"],["pose",0.8,0.4,dict(SMUG, **DOWN),"soft"]]),
      L(x=640, face=-1, pose="stand", adjust=HURT, actions=[["pose",0.2,0.8,{"lean":9,"nod":22},"soft"]])],
     cam=[[0,520,FA,1.42,FEET,"lin"],[1,530,FA,1.32,FEET,"out"]],
     fx={"glints":stuck(1, 0, 100)})
# ============ Krishna set four conditions ============
P4 = [rel("l01",12,"l01",16) + 0.14*k for k in range(4)]
shot("four", at("l01",12), "palace_night",
     [K(x=560, pose="stand", speech=False, actions=[["right_hand",0.2,0.6,{},"big"],["pose",1.2,0.5,{"smile":0.7,"nod":4}],["pose",2.1,0.14,{"eye":0.0}],["pose",2.26,0.16,{"eye":1.0}]])],
     cam=[[0,560,PN-210,2.4,900,"lin"],[1,562,PN-225,2.8,900,"inout"]], size="medium",
     fx={"glints":four("krishna", P4, size=50)}, after=[["bloom",P4[0],1.2,560,1050,420,0.18]])
shot("only one", at("l01",20), "battlefield",
     [A(x=500, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",0.5,0.5,{"brow":2.2,"nod":-4},"soft"],["pose",1.6,0.14,{"eye":0.0}],["pose",1.76,0.16,{"eye":1.0}]])],
     cam=[[0,470,BF-230,3.2,940,"lin"],[1,490,BF-240,2.9,940,"out"]], size="medium",
     fx={"glints":four("arjuna", None, lit=1, dim_at=rel("l01",20,"l01",23), size=56)})
# ============ it was true... the one it hit went quiet ============
shot("true", at("l02",0), "palace_night",
     [A(x=640, face=-1, pose="stand", speech=False, adjust=SMUG, actions=[["pose",0.0,0.3,{"nod":-8,"brow":1.2}],["pose",0.8,0.5,dict(SMUG, **SHRUG),"soft"]]),
      L(x=430, pose="stand", adjust=CALM, actions=[["pose",0.62,0.25,HURT]])],
     cam=[[0,540,PN,1.6,FEET,"lin"],[1,540,PN-30,1.8,FEET,"inout"]],
     fx={"spark":dart(-1, 205, 0.15, 0.62, size=36, end=HEART("dhrishtadyumna", 12, 0)), "glints":stuck(-1, 0.62, 80)})
shot("hit face", at("l02",3), "palace_night",
     [L(x=430, pose="stand", adjust=HURT, actions=[["pose",0.4,0.14,{"eye":0.0}],["pose",0.56,0.16,{"eye":1.0}],["pose",0.9,0.5,{"nod":22,"smile":-1.0},"soft"]])],
     cam=[[0,438,PN-HEAD+30,6.2,820,"lin"],[1,438,PN-HEAD+30,5.6,820,"out"]], size="medium",
     fx={"glints":stuck(-1, 0, 90)})
shot("unbothered", at("l02",6), "palace_night",
     [A(x=640, face=-1, pose="stand", speech=False, adjust=SMUG, actions=[["open_palms",0.1,0.6,{},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.04,0.16,{"eye":1.0}]])],
     cam=[[0,690,PN-210,2.9,940,"lin"],[1,660,PN-215,2.7,940,"out"]], size="medium",
     fx={"spark":{"size":30,"color":RED,"trail":0.15,"flutter":2.5,"path":[[0,MOUTH(f=-1,dx=-20)],[3,MOUTH(f=-1,dx=-30,dy=-6)]],"gkeys":[[0,0.6],[0.5,1.2]]}})
# ============ still stuck inside him ============
shot("alone wide", at("l03",0), "battlefield",
     [L(x=600, face=-1, pose="stand", adjust=HURT, actions=[["walk",0.2,1.0,{"from":600,"to":520}],["pose",1.3,0.6,{"lean":8,"nod":22},"soft"]])],
     cam=[[0,560,BF,1.4,FEET,"lin"],[1,540,BF,1.5,FEET,"inout"]],
     fx={"glints":stuck(1, 0, 130)})
shot("still stuck", at("l03",3), "battlefield",
     [L(x=520, face=-1, pose="stand", adjust=HURT, actions=[["pose",0.3,0.14,{"eye":0.0}],["pose",0.46,0.16,{"eye":1.0}],["pose",0.8,0.8,{"nod":24},"soft"]])],
     cam=[[0,540,BF-170,2.6,1000,"lin"],[1,525,BF-175,2.9,1000,"inout"]], size="medium",
     fx={"glints":stuck(1, 0, 70, at=[rel("l03",3,"l03",7)], flash=0.5)})
# ============ Krishna 17.15 ============
shot("words that", at("l04",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.0,0.5,{"nod":-4,"smile":0.7}]])],
     cam=[[0,540,CO,1.5,FEET+60,"lin"],[1,540,CO,1.7,FEET+60,"inout"]],
     fx={"spark":wisp((540,1300),(540,1130),0.01,1.2), "glints":[crown("krishna", color=COOL, at=[0.5])]}, after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("no unrest", at("l04",5), "palace_night",
     [K(x=600, face=-1, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.9,0.5,{"smile":0.7,"nod":4}]])],
     cam=[[0,590,PN-200,2.5,900,"lin"],[1,585,PN-212,2.9,900,"inout"]], size="medium",
     fx={"spark":{"size":30,"color":GOLD,"trail":0.1,"flutter":1.2,"path":[[0,KH(-30,-44)],[3,KH(-30,-48)]],"gkeys":[[0,0.8],[0.8,1.3]]},
         "glints":[crown("krishna", color=COOL, at=[0.6])]})
shot("true pleasant", at("l04",8), "forest_ashram",
     [K(x=560, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.9,"nod":4},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,566,FA-HEAD+4,5.2,800,"lin"],[1,566,FA-HEAD+4,5.9,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=GOLD, size=120, base=0.24, at=[0.4])]})
shot("beneficial", at("l04",13), "battlefield",
     [K(x=400, pose="stand", actions=[["open_palms",0.1,0.7,{},"soft"]]),
      A(x=640, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",0.9,0.6,{"nod":-4,"smile":0.4,"brow":0.2},"soft"]])],
     cam=[[0,520,BF,1.55,FEET,"lin"],[1,525,BF-20,1.7,FEET,"inout"]],
     fx={"spark":wisp(KH(), HEART("arjuna",-10,0), 0.3, 1.1, size=34)})
# ============ steady study; the austerity of speech ============
shot("study", at("l05",0), "palace_night",
     [A(x=500, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.2,0.8,{},"soft"],["pose",1.4,0.14,{"eye":0.0}],["pose",1.56,0.16,{"eye":1.0}]])],
     cam=[[0,420,PN-240,3.0,940,"lin"],[1,470,PN-245,3.1,940,"inout"]], size="medium",
     fx={"spark":{"size":30,"color":GOLD,"trail":0.1,"flutter":1.5,"path":[[0,HEART("arjuna",4,-6)],[3,HEART("arjuna",4,-14)]],"gkeys":[[0,0.7],[1.0,1.3]]}})
shot("austerity", at("l05",5), "cosmic",
     [K(x=540, pose="stand", speech=False, adjust={"arm_near":[60,40],"hn":1}, actions=[["pose",0.2,0.8,{"nod":-6,"smile":0.8},"soft"]])],
     cam=[[0,540,CO-120,1.6,1060,"lin"],[1,540,CO-120,1.8,1060,"inout"]],
     fx={"spark":wisp((820,1000), KH(10,-50), 0.01, 1.2), "glints":[crown("krishna", color=COOL, at=[1.1])]}, after=[["bloom",1.0,1.0,540,1050,460,0.22]])
# ============ narrator: the four tests; truth is one ============
P6 = [rel("l06",0,"l06",w) for w in (0,3,5,7)]
shot("four tests", at("l06",0), "forest_ashram",
     [A(x=540, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",P6[1],0.5,{"nod":-6,"brow":1.4},"soft"],["pose",P6[3],0.5,{"nod":-8,"smile":0.4},"soft"]])],
     cam=[[0,540,FA-140,2.0,1000,"lin"],[1,540,FA-150,2.25,1000,"inout"]], size="medium",
     fx={"glints":four("arjuna", P6, size=62)})
shot("one of four", at("l06",9), "palace_night",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, **DOWN), actions=[["pose",0.5,0.6,{"nod":-4,"brow":2.0},"soft"],["pose",1.6,0.14,{"eye":0.0}],["pose",1.76,0.16,{"eye":1.0}]])],
     cam=[[0,640,PN-230,3.3,940,"lin"],[1,610,PN-235,3.0,940,"out"]], size="medium",
     fx={"glints":four("arjuna", None, lit=1, size=38) + [dict(g, at=[rel("l06",9,"l06",15)], flash=0.7) for g in four("arjuna", None, lit=1, size=38)[2:4]]})
# ============ don't drop the truth: let it lift, not sting ============
shot("gold wisp", at("l07",0), "forest_ashram",
     [A(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.6,dict(HAPPY, arm_near=[60,30], hn=1),"soft"]]),
      L(x=420, pose="stand", adjust=HURT, actions=[["pose",1.2,0.9,dict(HAPPY, lean=0),"soft"]])],
     cam=[[0,530,FA,1.5,FEET,"lin"],[1,530,FA-30,1.7,FEET,"inout"]],
     fx={"spark":wisp(MOUTH(f=-1), HEART("dhrishtadyumna", 24, -36), 0.15, 1.2, size=38),
         "glints":stuck(-1, 0, 80, on=[-1, 1.3])})
shot("lifts", at("l07",3), "forest_ashram",
     [L(x=420, pose="stand", adjust=dict(WORRY, nod=10), actions=[["pose",0.2,0.9,dict(HAPPY, nod=-6),"soft"],["pose",1.4,0.14,{"eye":0.0}],["pose",1.56,0.16,{"eye":1.0}]])],
     cam=[[0,428,FA-HEAD+20,5.6,820,"lin"],[1,428,FA-HEAD+10,6.2,820,"inout"]], size="medium",
     fx={"glints":[{"who":"dhrishtadyumna","joint":"heart","dx":10,"dy":-20,"size":120,"base":0.8,"peak":0.5,"period":1.8,"color":GOLD}]})
shot("gentle", at("l07",5), "battlefield",
     [A(x=480, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.7,dict(HAPPY, arm_near=[40,60], hn=1),"soft"]])],
     cam=[[0,430,BF-170,2.4,1000,"lin"],[1,460,BF-175,2.6,1000,"inout"]], size="medium",
     fx={"spark":{"size":32,"color":GOLD,"trail":0.2,"flutter":2,"path":[[0,MOUTH(f=1)],[1.2,MOUTH(f=1,dx=60,dy=-30),{"ease":"out"}],[4,MOUTH(f=1,dx=70,dy=-40)]],"gkeys":[[0,0.8],[1.0,1.3]]}})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l08",0,0.66), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"spark":{"size":26,"color":GOLD,"flutter":2,"trail":0.2,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.16]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,525,FA-190,2.9,960,"lin"],[0.9,515,FA-190,2.7,960,"inout"],[1,515,FA-190,2.7,960,"lin"]],
              "spark":dict(dart(1, 175, 0.9, 1.4, size=62), t_in=0.0, gkeys=[[0,1.2]]), "glints":[]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

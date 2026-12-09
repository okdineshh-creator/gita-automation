#!/usr/bin/env python3
"""Short s005 shot plan: one angry sentence, months of silence -> Gita 2.62-2.63 (the ladder from dwelling to ruin).
Idea-object: a CHAIN OF RED LIGHT. One link lights for each step Krishna names (dwelling, attachment, desire, anger,
delusion, memory, reason, fall); the last link breaks when he falls. Later the first link turns gold when Arjuna stops
there, and a warm phone glow carries the repair message. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s005"
FEET = 1425; HEAD = 262
FA, SP, CO, BF = 1450, 1462, 1450, 1458          # floors: forest_ashram split cosmic battlefield
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)   # word time inside a shot
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
F_ = lambda **k: {"character":"dhrishtadyumna","scale":2.0, "speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
POINT = {"arm_near":[86,4],"hn":1}; FIST = {"arm_near":[30,40],"hn":0}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); RED = (1.0, 0.28, 0.20); WARM = (1.0, 0.72, 0.34); SCREEN = (0.50, 0.72, 1.0)
LINKS = [(150 + k*111, 470 + (14 if k % 2 else -14)) for k in range(8)]
def chain(lit, new=None, t=0.0, off=None, color=RED):
    """lit: links already burning; new: link index that lights (flashes) at shot-relative t; off: {k: t_off}."""
    g = []
    for k in range(8):
        if k < lit or k == new:
            a = t if k == new else -1.0; b = (off or {}).get(k, 99)
            g.append({"world":[0,0],"screen":list(LINKS[k]),"size":95,"base":0.6,"peak":1.0,"period":99,"phase":0.5,
                      "color":color,"on":[a,b],"at":[a] if k == new else [],"flash":0.5})
    return g
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def flyer(path, **k):
    d = {"size":28,"flutter":4,"trail":0.4,"color":RED,"path":path}; d.update(k); return d
def hold(x, y=None, **k):
    p = [[0, x] if y is None else [0, x, y], [30, x] if y is None else [30, x, y]]
    return flyer(p, **dict({"flutter":2,"trail":0.08}, **k))
AH = lambda dx=0, dy=-18: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
FH = lambda dx=0, dy=0: {"who":"dhrishtadyumna","joint":"heart","dx":dx,"dy":dy}
STOOLX = 430; ST = ["stool", STOOLX, 1392, 74]; PH = [508, 1262]
def phone(**k): return dict({"shape":"phone","world":PH,"size":64,"base":0.7,"peak":0.7,"period":99,"phase":0.5,"flash":0.45,"color":WARM}, **k)
AX, FX0 = 360, 640                                 # hook staging: Arjuna pointing, friend walking away

# ============ HOOK: one angry sentence, the friend walks away ============
shot("point", 0, "forest_ashram",
     [A(x=AX, pose="stand", speech=False, adjust=dict(TENSE, **POINT), actions=[["pose",1.4,0.6,{"nod":6,"brow":2.0,"arm_near":[78,8]},"soft"]]),
      F_(x=FX0, pose="stand", adjust=SAD, actions=[["walk",0.15,2.2,{"from":FX0,"to":740}]])],
     cam=[[0,490,FA-150,1.95,1000,"lin"],[1,505,FA-155,2.15,1000,"inout"]], size="medium",
     fx={"spark":flyer([[0,AH(30,-10)],[0.7,FH(),{"ease":"out","arc":-40,"flutter":5}],[1.4,FH(10,-10)]],shape="flame",t_out=1.6),
         "glints":[crown("arjuna", color=RED, size=110, base=0.3, at=[0.2])]})
shot("walks away", at("l01",5), "forest_ashram",
     [A(x=AX, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[78,8], hn=1), actions=[["pose",0.4,0.7,{"arm_near":[20,24],"nod":12,"brow":1.0},"soft"]]),
      F_(x=740, pose="stand", adjust=SAD, actions=[["walk",0.0,1.2,{"from":740,"to":860}]])],
     cam=[[0,610,FA,1.35,FEET,"lin"],[1,600,FA,1.25,FEET,"out"]],
     fx={"glints":[{"who":"arjuna","joint":"hand","dx":20,"dy":-10,"size":90,"base":0.35,"peak":0.3,"period":1.7,"color":RED}]})
shot("silence", at("l01",8), "forest_ashram",
     [A(x=AX, pose="stand", speech=False, adjust=dict(SAD, arm_near=[20,24]), actions=[["pose",0.3,0.14,{"eye":0.0}],["pose",0.46,0.16,{"eye":1.0}]])],
     cam=[[0,AX+8,FA-HEAD+4,5.4,820,"lin"],[1,AX+6,FA-HEAD+4,5.9,820,"inout"]], size="medium",
     fx={"glints":[crown("arjuna", color=RED, size=110, base=0.25, dx=-70, dy=30)]})
shot("counted", at("l01",9), "split",
     [K(x=540, pose="stand", speech=False, adjust=CALM, actions=[["right_hand",0.15,0.6,{},"big"],["pose",1.2,0.5,{"nod":4,"smile":0.8},"soft"]])],
     cam=[[0,545,SP-170,2.6,1000,"lin"],[1,550,SP-180,2.95,1000,"inout"]], size="medium",
     fx={"glints":chain(0)+[g for k,tt in ((0,0.6),(1,0.85),(2,1.1)) for g in chain(0,k,tt,{k:1.75})]+[crown("krishna", color=COOL, at=[0.3])]})
shot("takes", at("l01",14), "forest_ashram",
     [F_(x=700, pose="stand", adjust=SAD, actions=[["pose",0.5,1.0,{"nod":18,"lean":5},"soft"],["pose",1.3,0.14,{"eye":0.0}],["pose",1.46,0.16,{"eye":1.0}]])],
     cam=[[0,700,FA-150,2.2,1120,"lin"],[1,700,FA-150,2.0,1120,"inout"]],
     fx={"spark":hold(FH(), color=GOLD, size=30, gkeys=[[0,1.1],[0.6,1.0],[2.0,0.25]])})
# ============ three seconds, three months ============
shot("snap", at("l02",0), "split",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[30,40]), actions=[["pose",0.25,0.25,dict(TENSE, **POINT),"big"],["pose",1.3,0.6,{"brow":2.0,"nod":8},"soft"]])],
     cam=[[0,470,SP-160,2.0,1000,"lin"],[0.2,475,SP-175,2.9,980,"whip_in"],[1,480,SP-180,3.15,980,"inout"]], size="medium",
     fx={"shutter":1.6,"blur_q":1,"spark":flyer([[0,AH(0,-10)],[0.3,AH(30,-10)],[1.0,1000,1180,{"ease":"out","arc":-30,"flutter":8}]],shape="flame",t_out=1.2),
         "glints":[crown("arjuna", color=RED, size=110, base=0.3, at=[0.3])]})
shot("months", at("l02",4), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(SAD, arm_near=[40,40], hn=1), actions=[["pose",0.5,1.0,{"nod":18,"lean":5},"soft"]])],
     cam=[[0,520,FA,1.5,FEET,"lin"],[1,500,FA,1.62,FEET,"inout"]], before=[ST],
     fx={"glints":[{"shape":"phone","world":[640,1436],"size":60,"base":0.3,"peak":0.4,"period":99,"phase":0.5,"color":SCREEN}]})
# ============ it builds link by link ============
shot("not sudden", at("l03",0), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.6,0.8,{"nod":2,"brow":2.0},"soft"]])],
     cam=[[0,540,CO,1.2,FEET+90,"lin"],[1,540,CO,1.35,FEET+90,"inout"]],
     fx={"glints":[{"who":"arjuna","joint":"heart","size":80,"base":0.4,"peak":0.8,"period":1.6,"color":RED,"on":[0.8,99],"at":[0.8]}]},
     after=[["bloom",0.0,1.4,540,1000,520,0.14]])
shot("link by link", at("l03",5), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(WORRY, brow=2.0), actions=[["pose",0.9,0.14,{"eye":0.0}],["pose",1.06,0.16,{"eye":1.0}]])],
     cam=[[0,546,CO-HEAD+4,6.2,840,"lin"],[1,546,CO-HEAD+4,5.4,840,"out"]], size="medium",
     fx={"glints":[g for k,tt in ((0,0.1),(1,0.45),(2,0.8)) for g in chain(0,k,tt,{k:1.8})]})
# ============ Krishna: dwelling -> attachment -> desire -> anger ============
CH = [690, 1.0]
shot("krishna speaks", at("l04",0), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.9,0.6,{"nod":10},"soft"]]),
      K(x=690, support="chariot", face=-1, pose="listen", actions=[["pose",0.3,0.6,{"nod":5,"smile":0.6},"soft"]])],
     cam=[[0,580,BF,1.45,FEET,"lin"],[1,540,BF,1.32,FEET,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=100, phase=0.3)]}, after=[["dust",1.3,7,30]])
shot("dwelling", at("l04",6), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[50,82],"hn":4,"nod":6,"brow":1.0},
        actions=[["pose",0.3,0.5,{"nod":10},"soft"],["pose",0.9,0.5,{"nod":4},"soft"],["pose",1.4,0.4,{"nod":10,"brow":2.0},"soft"]])],
     cam=[[0,480,1330,3.0,1000,"lin"],[1,486,1322,3.35,1000,"inout"]], before=[ST], size="medium",
     fx={"glints":chain(0, 0, 0.06)})
shot("attachment", at("l04",10), "battlefield",
     [K(x=690, support="chariot", face=-1, pose="stand", actions=[["open_palms",0.1,0.7,{},"soft"],["pose",1.2,0.5,{"nod":4}]])],
     cam=[[0,670,BF-50-170,2.7,1000,"lin"],[1,665,BF-50-178,3.05,1000,"inout"]], chariot=CH, size="medium",
     fx={"glints":chain(1, 1, 0.06)})
shot("wanting", at("l04",16), "split",
     [A(x=500, pose="stand", speech=False, adjust={"smile":0.6,"brow":0.6}, actions=[["pose",0.5,0.6,{"brow":2.0,"smile":-0.2,"nod":4},"soft"]])],
     cam=[[0,508,SP-HEAD+4,5.6,820,"lin"],[1,506,SP-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":chain(2, 2, 0.06)+[{"world":[760,SP-300],"size":160,"base":0.3,"peak":0.7,"period":1.8,"color":GOLD}]})
shot("anger born", at("l04",20), "forest_ashram",
     [A(x=420, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[20,24]), actions=[["pose",0.1,0.4,dict(TENSE, **FIST),"big"]])],
     cam=[[0,430,FA-150,2.1,1100,"lin"],[1,425,FA-160,2.45,1100,"inout"]],
     fx={"glints":chain(3, 3, 0.06), "spark":hold(AH(0,-6), shape="flame", size=30, gkeys=[[0,0.3],[0.4,1.3],[1.4,1.1]])})
# ============ delusion -> memory -> reason -> fall ============
shot("krishna anger", at("l05",0), "battlefield",
     [K(x=690, support="chariot", face=-1, pose="listen", actions=[["pose",0.2,0.6,{"nod":6,"smile":0.2}],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,682,BF-50-HEAD+4,5.0,800,"lin"],[1,680,BF-50-HEAD+4,5.7,800,"out"]], chariot=CH, size="medium",
     fx={"glints":chain(4, 4, rel("l05",0,"l05",2))+[crown("krishna", color=COOL, size=120, base=0.2)]})
shot("memory wavers", at("l05",3), "cosmic",
     [A(x=520, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.1,1.2,{"from":560,"to":500}],["pose",0.4,0.5,{"lean":-4,"nod":12},"soft"],["pose",1.0,0.5,{"lean":6,"brow":2.0},"soft"],["pose",1.6,0.4,{"lean":0,"nod":14}]])],
     cam=[[0,520,CO,1.55,FEET+40,"lin"],[1,525,CO,1.75,FEET+40,"inout"]],
     fx={"glints":chain(5, 5, rel("l05",3,"l05",7))}, after=[["bloom",0.0,2.0,540,1000,520,0.12]])
shot("reason destroyed", at("l05",8), "cosmic",
     [K(x=540, pose="stand", adjust={"smile":0.1}, actions=[["open_palms",0.15,0.8,{},"soft"],["pose",1.2,0.5,{"nod":6}]])],
     cam=[[0,540,CO-170,2.5,1000,"lin"],[1,540,CO-180,2.8,1000,"inout"]], size="medium",
     fx={"glints":chain(6, 6, rel("l05",8,"l05",11))}, after=[["bloom",0.0,2.0,540,1000,520,0.14]])
shot("reason gone", at("l05",12), "battlefield",
     [A(x=430, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,1.0,dict(SAD, nod=18, lean=6, arm_near=[8,10]),"soft"]])],
     cam=[[0,450,BF-175,3.0,1000,"lin"],[1,445,BF-185,2.75,1000,"inout"]], size="medium",
     fx={"glints":chain(7, 7, rel("l05",12,"l05",14))}, after=[["grass",1.5,3,1545,-300,1400,7,2.0]])
FALLX = 470
shot("falls", at("l05",16), "battlefield",
     [A(x=FALLX, pose="lie", speech=False, adjust={"eye":0.0,"brow":-1.0})],
     cam=[[0,500,1440,2.2,1150,"lin"],[1,500,1440,1.75,1150,"whip_out"]],
     fx={"glints":chain(8, None, 0, {7: rel("l05",16,"l05",17)+0.1}) + [{"world":[0,0],"screen":list(LINKS[7]),"size":120,"base":0.0,"peak":1.0,"period":99,"phase":0.5,"color":RED,"at":[rel("l05",16,"l05",17)],"flash":0.4}],
         "spark":flyer([[0,FALLX+120,1180],[0.5,FALLX+120,1180],[1.3,FALLX+90,1440,{"ease":"in","flutter":2}]],gkeys=[[0,1.2],[1.0,0.8]],t_out=1.6)},
     after=[["dust",1.3,7,30]])
# ============ what it means: you forgot they were your own ============
shot("that moment", at("l06",0), "forest_ashram",
     [A(x=420, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[62,112], hn=1), actions=[["pose",0.6,0.5,{"nod":4,"brow":3.0},"soft"]]),
      F_(x=640, face=-1, pose="stand", adjust=WORRY, actions=[["pose",0.8,0.5,{"nod":12,"brow":2.0},"soft"]])],
     cam=[[0,540,FA-165,2.35,1000,"lin"],[1,525,FA-170,2.6,1000,"inout"]], size="medium",
     fx={"glints":[crown("arjuna", color=RED, size=110, base=0.35)]})
shot("your own", at("l06",6), "split",
     [A(x=440, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",1.9,0.6,dict(WORRY, smile=-0.3),"soft"]]),
      F_(x=620, face=-1, pose="stand", adjust=HAPPY, actions=[["pose",2.0,0.6,{"smile":0.0,"nod":8},"soft"]])],
     cam=[[0,530,SP,1.75,FEET,"lin"],[1,530,SP,1.95,FEET,"inout"]],
     fx={"spark":hold(530, SP-170, color=GOLD, size=34, gkeys=[[0,1.2],[rel("l06",6,"l06",10),1.1],[rel("l06",6,"l06",11)+0.3,0.0]])})
shot("words out", at("l06",12), "forest_ashram",
     [A(x=AX, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[30,40]), actions=[["pose",0.1,0.25,POINT,"big"]]),
      F_(x=FX0, pose="stand", adjust=SAD, actions=[["walk",0.6,1.0,{"from":FX0,"to":760}]])],
     cam=[[0,520,FA,1.45,FEET,"lin"],[1,520,FA,1.55,FEET,"inout"]],
     fx={"spark":flyer([[0,AH(0,-10)],[0.25,AH(30,-10)],[0.8,FH(),{"ease":"out","arc":-40,"flutter":5}],[1.5,FH()]],shape="flame",t_out=1.4)})
# ============ next time: stop at the first link ============
shot("next time", at("l07",0), "split",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[20,24]), actions=[["right_hand",rel("l07",0,"l07",5)-0.4,0.6,{},"big"],["pose",rel("l07",0,"l07",5)+0.3,0.6,{"smile":0.6,"brow":0.0},"soft"]])],
     cam=[[0,490,SP-160,2.5,1000,"lin"],[1,492,SP-170,2.75,1000,"inout"]], size="medium",
     fx={"glints":chain(1, None, 0, {0: rel("l07",0,"l07",5)+0.05})+chain(0, 0, rel("l07",0,"l07",5), color=GOLD)})
shot("let go", at("l07",6), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[40,40],"hn":1,"nod":6,"brow":1.0},
        actions=[["pose",1.0,0.5,{"eye":0.0,"brow":0.0},"soft"],["pose",rel("l07",6,"l07",13),0.8,dict(CALM, nod=-2, eye=0.0),"soft"],["pose",2.7,0.3,{"eye":1.0}]])],
     cam=[[0,438,FA-HEAD+56,5.2,840,"lin"],[1,438,FA-HEAD+56,5.8,840,"inout"]], before=[ST], size="medium",
     fx={"glints":[{"who":"arjuna","joint":"crown","dx":-70,"dy":20,"size":110,"base":0.4,"peak":0.4,"period":1.5,"color":RED,"on":[0,rel("l07",6,"l07",13)+0.1]}]})
shot("send message", at("l07",14), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[50,82],"hn":2,"nod":4,"smile":0.3},
        actions=[["pose",rel("l07",14,"l07",20),0.5,{"smile":1.0,"nod":-2},"soft"]])],
     cam=[[0,510,1300,3.0,980,"lin"],[1,505,1290,3.4,980,"inout"]], before=[ST], size="medium",
     fx={"glints":[phone(at=[rel("l07",14,"l07",20)])], "spark":flyer([[0,PH[0]+40,PH[1]-40],[rel("l07",14,"l07",20),PH[0]+40,PH[1]-40],[rel("l07",14,"l07",20)+0.9,980,900,{"ease":"out","arc":40,"flutter":3}]],color=WARM,t_in=rel("l07",14,"l07",20),t_out=rel("l07",14,"l07",20)+0.9)})
# ============ verse card + loop ============
shot("card a", at("l08",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"glints":chain(1, color=GOLD)+[crown("krishna", color=COOL, size=110)]}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l08",5), "forest_ashram",
     [A(x=AX, pose="stand", speech=False, adjust=dict(TENSE, **POINT), actions=[["pose",rel("l08",5,"l08",8)-0.2,0.8,dict(CALM, arm_near=[20,24], hn=1, brow=0.0, eye=1.0, nod=4),"soft"]]),
      F_(x=FX0, pose="stand", adjust=SAD)],
     cam=[[0,540,FA-150,1.75,1000,"lin"],[1,525,FA-152,1.9,1000,"inout"]], verse_card="l08",
     fx={"glints":[crown("arjuna", color=RED, size=110, base=0.3, on=[0, rel("l08",5,"l08",8)+0.2])]})
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,520,FA-150,1.8,1000,"lin"],[0.9,520,FA-150,1.95,1000,"inout"],[1,520,FA-150,1.95,1000,"lin"]],
              "glints":[crown("arjuna", color=RED, size=110, base=0.3, at=[0.9])]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

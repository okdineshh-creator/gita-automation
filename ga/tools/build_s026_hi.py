#!/usr/bin/env python3
"""Short s026 shot plan: money worry on waking -> Gita 9.22 (yoga-kshema: those who worship Me thinking of no other, I carry their security).
Idea-object: the BUNDLE = a cluster of dull red glints pressing on Arjuna's shoulders (no sack, his hands and back are empty).
It grows with every worry named; it never vanishes because of prayer (honesty line); while Krishna speaks it lifts off and hangs,
light and gold, beside Krishna. Sets: forest_clearing (dawn walk), dwaraka (waking / standing), battlefield, cosmic.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s026"
FEET = 1425; HEAD = 262
FC, DW, BAT, COS = 1450, 1470, 1458, 1460          # floors: forest_clearing dwaraka battlefield cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BENT = {"brow":1.5,"nod":14,"lean":6}                                       # bent forward under the weight
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
RED = (1.0, 0.36, 0.24); DRED = (0.90, 0.26, 0.18); GOLD = (1.0, 0.86, 0.50); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34)
# bundle offsets around the shoulders/back, relative to the heart joint (facing right: back = negative dx)
BOFF = [(-50,-70),(-20,-92),(-84,-50),(-40,-40),(-92,-94),(-4,-66),(-60,-120),(-116,-66)]
def bundle(n=4, face=1, who="arjuna", size=64, t_on=None, off=None, color=RED, base=0.5, **k):
    out = []
    for i, (dx, dy) in enumerate(BOFF[:n]):
        g = {"who":who,"joint":"heart","dx":dx*face,"dy":dy,"size":2.2*size*(1.0 - 0.06*(i % 3)),"base":base*2.0,"peak":0.4,
             "period":1.7 + 0.23*i,"phase":0.17*i,"color":color if i % 2 == 0 else DRED}
        on0 = t_on[i] if t_on and i < len(t_on) else None
        if on0 is not None or off is not None: g["on"] = [on0 or 0, off if off is not None else 99]
        g.update(k); out.append(g)
    return out
def wbundle(x, y, n=5, size=64, color=RED, base=0.5, t_on=None, **k):   # world-placed bundle (lying / hanging)
    out = []
    for i, (dx, dy) in enumerate(BOFF[:n]):
        g = {"world":[x + dx + 50, y + dy + 70],"size":2.0*size,"base":base*2.0,"peak":0.4,"period":1.7 + 0.23*i,"phase":0.17*i,"color":color if i % 2 == 0 else DRED}
        if t_on and i < len(t_on) and t_on[i] is not None: g["on"] = [t_on[i], 99]
        g.update(k); out.append(g)
    return out
def halo(x, y, size=200, color=RED, **k): return dict({"world":[x,y],"size":size,"base":0.3,"peak":0.2,"period":2.0,"color":color}, **k)
def bhalo(face=1, size=230, **k): return dict({"who":"arjuna","joint":"heart","dx":-56*face,"dy":-76,"size":size,"base":0.5,"peak":0.2,"period":2.2,"color":RED}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def ember(path, **k):
    d = {"size":40,"flutter":3,"trail":0.35,"color":GOLD,"path":path}; d.update(k); return d
AC = lambda dx=0, dy=0: {"who":"arjuna","joint":"heart","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
KC = lambda dx=0, dy=0: {"who":"krishna","joint":"heart","dx":dx,"dy":dy}
CH = [660, 1.0]
LX = 470                                                     # lying Arjuna in Dwaraka
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
END5 = [l for l in tl["lines"] if l["id"] == "l05"][0]["end"]

# ============ HOOK (l01): dawn walk bent under the red bundle ============
shot("trudge", 0, "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=BENT, actions=[["walk",0.0,1.6,{"from":420,"to":500}],["pose",0.9,0.4,{"nod":16,"brow":2.0},"soft"]])],
     cam=[[0,470,FC-190,2.6,960,"lin"],[1,500,FC-195,2.85,960,"inout"]], size="medium",
     fx={"spark":ember([[0,AC(-56,-76)],[9,AC(-56,-78)]], size=90, color=RED, flutter=1, trail=0.1, gkeys=[[0,1.3],[0.8,1.7]]), "glints":bundle(4, size=78, base=0.6) + [bhalo(size=260)]})
shot("rent", at("l01",1), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust=BENT, actions=[["walk",0.0,1.4,{"from":360,"to":560}]])],
     cam=[[0,420,FC,1.0,FEET+60,"lin"],[1,540,FC,1.08,FEET+60,"inout"]],
     fx={"spark":ember([[0,AC(-56,-76)],[9,AC(-56,-78)]], size=120, color=RED, flutter=1, trail=0.1, gkeys=[[0,1.3],[0.8,1.7]]), "glints":bundle(5, size=110, base=0.6, t_on=[0,0,0,0,0.3], at=[0.3]) + [bhalo(size=360)]})
shot("medicines", at("l01",2), "forest_clearing",
     [A(x=480, pose="stand", speech=False, adjust=BENT, actions=[["pose",0.4,0.5,{"nod":18,"lean":7},"soft"]])],
     cam=[[0,440,FC-235,4.2,960,"lin"],[1,440,FC-235,4.6,960,"out"]], size="medium",
     fx={"glints":bundle(6, size=50, base=0.55, t_on=[0,0,0,0,0,0.35], at=[0.4])})
shot("eyes open", at("l01",5), "dwaraka",
     [A(x=LX, pose="lie", speech=False, adjust={"eye":0.0,"brow":1.5}, actions=[["pose",0.4,0.2,{"eye":1.0}],["pose",0.8,0.5,{"brow":2.5},"soft"]])],
     cam=[[0,420,DW-40,2.5,1150,"lin"],[1,425,DW-45,2.8,1150,"inout"]], size="medium",
     fx={"glints":wbundle(400, DW-40, n=5, size=60, t_on=[0.3,0.4,0.5,0.6,0.7]) + [halo(360, DW-30, 260, base=0.5, on=[0.3,99])]})
shot("chest", at("l01",8), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0, brow=2.5), actions=[["pose",0.3,0.5,{"nod":10},"soft"]] + BLINK(1.0))],
     cam=[[0,506,DW-HEAD+4,5.6,820,"lin"],[1,504,DW-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":bundle(5, size=46, base=0.6)})
shot("krishna took", at("l01",11), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":-3},"soft"]])],
     cam=[[0,640,BAT-150,2.3,940,"lin"],[1,650,BAT-160,2.55,940,"inout"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", size=130, base=0.25)], "spark":ember([[0,KC(-30,0)],[2.0,KC(-30,-6)]], size=46, gkeys=[[0,1.0],[0.6,1.6]])})
shot("full security", at("l01",16), "battlefield",
     [K(x=540, pose="stand", speech=False, adjust={"arm_near":[60,40],"hn":1}, actions=[["open_palms",0.1,0.7,{},"soft"],["pose",0.8,0.4,{"smile":0.8},"soft"]])],
     cam=[[0,560,BAT,1.0,FEET+60,"lin"],[1,540,BAT,1.12,FEET+60,"inout"]],
     fx={"spark":ember([[0,540,1180],[2.5,540,1170]], size=70, gkeys=[[0,1.2],[0.8,1.8]])}, after=[["bloom",0.2,2.0,540,1120,480,0.2]])
shot("which people", at("l01",23), "battlefield",
     [K(x=560, pose="stand", face=-1, speech=False, adjust=CALM, actions=[["pose",0.2,0.6,{"smile":1.0,"nod":4},"soft"]] + BLINK(0.9))],
     cam=[[0,566,BAT-HEAD+4,5.2,820,"lin"],[1,566,BAT-HEAD+4,5.9,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=110, base=0.22, at=[0.4])]})
# ============ l02: EMI on the fifth, rent on the first ... only your shoulders ============
shot("fifth", at("l02",0), "forest_clearing",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=BENT, actions=[["walk",0.0,1.8,{"from":680,"to":500}]])],
     cam=[[0,640,FC,1.45,FEET,"lin"],[1,540,FC,1.55,FEET,"inout"]],
     fx={"spark":ember([[0,AC(56,-76)],[9,AC(56,-78)]], size=90, color=RED, flutter=1, trail=0.1, gkeys=[[0,1.3],[0.8,1.7]]), "glints":bundle(6, face=-1, size=80, base=0.6, t_on=[0,0,0,0,0,0.5], at=[0.5]) + [bhalo(face=-1, size=300)]})
shot("first", at("l02",4), "forest_clearing",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=BENT, actions=[["pose",0.3,0.4,{"nod":18,"lean":8},"soft"]])],
     cam=[[0,540,FC-235,4.0,960,"lin"],[0.3,540,FC-235,4.6,960,"whip_in"],[1,540,FC-235,4.8,960,"inout"]], size="medium",
     fx={"blur_q":1,"glints":bundle(7, face=-1, size=48, base=0.6, t_on=[0,0,0,0,0,0,0.3], at=[0.3])})
shot("shoulders", at("l02",8), "forest_clearing",
     [A(x=480, pose="stand", speech=False, adjust=dict(BENT, arm_near=[40,60], hn=1), actions=[["open_palms",0.4,0.7,{},"soft"],["pose",1.3,0.5,{"nod":16},"soft"]])],
     cam=[[0,520,FC-170,2.3,930,"lin"],[1,510,FC-170,2.5,930,"inout"]], size="medium",
     fx={"spark":ember([[0,AC(-56,-76)],[9,AC(-56,-78)]], size=80, color=RED, flutter=1, trail=0.1, gkeys=[[0,1.3],[0.8,1.7]]), "glints":bundle(7, size=62, base=0.6) + [bhalo(size=260)]})
shot("yours", at("l02",13), "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.5,0.4,{"eye":0.3},"soft"]])],
     cam=[[0,476,FC-HEAD+4,5.4,820,"lin"],[1,475,FC-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":bundle(5, size=40, base=0.6)})
# ============ l03: honesty: prayer does not pay the EMI; one promise, one condition ============
shot("never said", at("l03",0), "dwaraka",
     [A(x=480, pose="namaste", speech=False, adjust=dict(WORRY, eye=0.0))],
     cam=[[0,520,DW,1.35,FEET,"lin"],[1,500,DW,1.45,FEET,"inout"]],
     fx={"spark":ember([[0,AC(-56,-76)],[9,AC(-56,-78)]], size=80, color=RED, flutter=1, trail=0.1, gkeys=[[0,1.3],[0.8,1.7]]), "glints":bundle(7, size=74, base=0.55) + [bhalo(size=300)]})
shot("emi paid", at("l03",6), "dwaraka",
     [A(x=480, pose="namaste", speech=False, adjust=dict(WORRY, eye=0.0), actions=[["pose",0.6,0.3,{"eye":1.0,"brow":2.0}],["pose",1.2,0.5,{"nod":12},"soft"]])],
     cam=[[0,430,DW-200,2.8,960,"lin"],[1,440,DW-205,3.1,960,"inout"]], size="medium",
     fx={"glints":bundle(7, size=56, base=0.55, at=[0.7])})
shot("promise", at("l03",11), "cosmic",
     [K(x=540, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.6,{},"soft"],["pose",0.8,0.4,{"smile":0.9},"soft"]])],
     cam=[[0,540,COS,1.5,FEET,"lin"],[1,540,COS,1.65,FEET,"inout"]],
     fx={"spark":ember([[0,540,1250],[0.9,KH(),{"ease":"out","arc":30}],[2.2,KH(30,-50),{"flutter":1}]], size=50, gkeys=[[0,1.0],[0.9,1.7]])},
     after=[["bloom",0.6,1.4,560,1080,420,0.2]])
shot("condition", at("l03",13), "battlefield",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.1,0.5,{"arm_near":[110,40],"hn":4,"nod":4},"soft"]])],
     cam=[[0,610,BAT-170,2.5,930,"lin"],[1,600,BAT-175,2.75,930,"inout"]], size="medium",
     fx={"spark":ember([[0,KH(-10,-40)],[2.0,KH(-10,-44)]], size=40, flutter=1, gkeys=[[0,1.5]]), "glints":[crown("krishna", size=110)]})
# ============ l04: Krishna speaks 9.22 ============
shot("those who", at("l04",0,0.9), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.8,{"smile":0.8,"nod":-3},"soft"]] + BLINK(1.4))],
     cam=[[0,652,1408-HEAD+4,5.0,800,"lin"],[1,650,1408-HEAD+4,5.8,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", size=120, base=0.2, at=[0.5])], "spark":ember([[0,560,1150],[3.0,560,1140]], size=22, flutter=2)})
shot("me alone", at("l04",6), "dwaraka",
     [A(x=480, pose="namaste", speech=False, adjust={"eye":0.0,"smile":0.4,"nod":4})],
     cam=[[0,470,DW-180,2.5,950,"lin"],[1,475,DW-185,2.75,950,"inout"]], size="medium",
     fx={"glints":bundle(7, size=56, base=0.38),
         "spark":ember([[0,AC(24,-6)],[3.0,AC(24,-8)]], size=36, flutter=1, gkeys=[[0,0.8],[1.2,1.6]])})
shot("ever joined", at("l04",14), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, nod=4), actions=[["pose",0.4,0.6,{"lean":0,"nod":0,"smile":0.6},"soft"]]),
      K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.6,0.6,{"nod":6,"smile":0.8},"soft"]])],
     cam=[[0,460,BAT,1.35,FEET,"lin"],[1,580,BAT,1.45,FEET,"inout"]], chariot=CH,
     fx={"glints":bundle(7, size=70, base=0.4) + [crown("krishna", color=GOLD, size=110)]}, after=[["dust",1.0,6,30]])
shot("lifts off", at("l04",20), "forest_clearing",
     [A(x=480, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.9,{"lean":-2,"nod":-4,"smile":0.6},"soft"]])],
     cam=[[0,520,FC,1.0,FEET+60,"lin"],[1,520,FC,1.1,FEET+60,"inout"]],
     fx={"glints":bundle(7, size=96, base=0.55, off=0.9),
         "spark":ember([[0,AC(-30,-60)],[0.8,AC(-30,-70),{"flutter":2}],[2.2,760,880,{"ease":"inout","arc":-60,"flutter":4}]], size=110, color=RED, trail=0.6,
                       gkeys=[[0,1.0],[1.2,1.5]])}, after=[["bloom",0.8,1.4,600,1000,520,0.16]])
shot("i carry", at("l04",25), "cosmic",
     [K(x=520, pose="stand", adjust=CALM, actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.8,0.5,{"smile":1.0},"soft"]])],
     cam=[[0,560,COS-170,2.3,930,"lin"],[1,570,COS-175,2.55,930,"inout"]], size="medium",
     fx={"glints":[dict(g, color=GOLD, base=0.45) for g in wbundle(720, COS-330, n=6, size=60)],
         "spark":ember([[0,720,1140],[2.0,KH(40,-60),{"ease":"inout","arc":-30,"flutter":2}],[3.0,KH(40,-62),{"flutter":1}]], size=40, gkeys=[[0,1.6]])},
     after=[["bloom",0.0,2.0,680,1080,420,0.18]])
# ============ l05: you still pay and work; the weight of security He carries ============
shot("instalments", at("l05",0), "forest_clearing",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(CALM, lean=-1), actions=[["walk",0.0,1.6,{"from":620,"to":460}]])],
     cam=[[0,560,FC-180,2.4,940,"lin"],[1,470,FC-185,2.6,940,"inout"]], size="medium",
     fx={"spark":ember([[0,AC(-16,-6)],[2.5,AC(-16,-8)]], size=36, flutter=1, gkeys=[[0,1.4]])})
shot("the work", at("l05",4), "dwaraka",
     [A(x=440, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.1,0.5,{"arm_near":[110,40],"hn":3},"soft"],["pose",0.9,0.5,{"arm_near":[62,112],"hn":1,"nod":4},"soft"],["pose",1.6,0.5,{"arm_near":[96,30],"hn":3},"soft"]])],
     cam=[[0,420,DW,1.3,FEET,"lin"],[1,470,DW,1.38,FEET,"inout"]],
     fx={"spark":ember([[0,AC(16,-6)],[2.5,AC(16,-8)]], size=44, flutter=1), "glints":wbundle(820, DW-360, n=3, size=40, color=GOLD, base=0.3)})
shot("mind rests", at("l05",8), "dwaraka",
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.5,0.6,{"eye":0.0,"smile":0.9,"nod":4},"soft"]])],
     cam=[[0,486,DW-HEAD+4,5.4,820,"lin"],[1,485,DW-HEAD+4,6.1,820,"inout"]], size="medium",
     fx={"glints":[crown("arjuna", color=GOLD, size=110, base=0.25)], "spark":ember([[0,560,1235],[2.5,560,1232]], size=20, flutter=1)})
shot("he carries", at("l05",15), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=dict(CALM, smile=1.0, nod=-3)),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.5,0.6,{"smile":1.0,"nod":4},"soft"]])],
     cam=[[0,560,BAT,1.0,FEET+60,"lin"],[1,540,BAT,1.08,FEET+60,"inout"]], chariot=CH,
     fx={"glints":[dict(g, color=GOLD, base=0.45) for g in wbundle(770, BAT-420, n=6, size=90)] + [halo(740, BAT-380, 300, color=GOLD)]},
     after=[["bloom",0.0,2.2,740,1000,460,0.16]])
# ============ verse card (one dark shot) + loop ============
shot("card", round((END5 + 0.03) * 60) / 60, "forest_clearing",
     [A(x=500, pose="stand", speech=False, adjust=dict(CALM, smile=0.8), actions=[["walk",0.2,3.0,{"from":440,"to":580}]])],
     cam=[[0,500,FC,1.3,FEET,"lin"],[1,540,FC,1.4,FEET,"inout"]], verse_card="l07",
     fx={"spark":ember([[0,AC(10,-6)],[8,AC(10,-8)]], size=30, flutter=1)})
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"spark":ember([[0,AC(-56,-76)],[9,AC(-56,-78)]], size=90, color=RED, flutter=1, trail=0.1, gkeys=[[0,1.3],[0.8,1.7]]), "cam":[[0,500,FC-195,2.85,960,"lin"],[0.9,470,FC-190,2.6,960,"inout"],[1,470,FC-190,2.6,960,"lin"]],
              "glints":bundle(4, size=78, base=0.6) + [bhalo(size=260)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

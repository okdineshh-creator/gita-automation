#!/usr/bin/env python3
"""Short s007 shot plan: a bad phase that feels endless -> Gita 2.14 (cold and heat come and go; bear them).
Idea-object: ONE ROUND LIGHT, the same light in two seasons: a cold blue moon at the window while he sits on
the bed's edge, head in hand; it warms into a sun when Krishna says it comes and goes, cools again, warms at
'morning will come'. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s007"
FEET = 1425; HEAD = 262
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
HEADIN = {"arm_near":[120,150],"hn":4,"nod":18,"lean":5,"brow":1.0}      # head sunk into his hand
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    for g in (fx or {}).get("glints", []):            # the set's own moon has parallax: put the light on it for this camera
        if "bm" in g:
            fit = {"bedchamber":(0.62,266,-30),"palace_night":(0.62,191,40)}[g.pop("bm")]
            cx = (c0[1]+c1[1])/2; cy = (c0[2]-(c0[4]-960)/c0[3] + c1[2]-(c1[4]-960)/c1[3])/2
            g["world"] = [round(fit[0]*cx+fit[1]), round(cy+fit[2])]
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); MOON = (0.62, 0.80, 1.0); SUN = (1.0, 0.74, 0.38)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def light(x, y, col=MOON, size=230, **k):
    """the round light: soft, slow, barely twinkling (moon when blue, sun when warm)"""
    return dict({"world":[x,y],"size":size,"base":0.55,"peak":0.2,"period":5.0,"color":col}, **k)
def moon(col=MOON, size=230, **k): return light(0, 0, col, size, bm="bedchamber", **k)
def sun(col=SUN, size=260, **k): return light(0, 0, col, size, screen=[543, 1088], **k)
def pmoon(col=MOON, size=220, **k): return light(0, 0, col, size, bm="palace_night", **k)
def sturn(t, size=260, a=MOON, b=SUN, end=99):
    return [sun(a, size, on=[0, t + 0.15]), sun(b, size, on=[t - 0.1, end])]
def mturn(t, size=230, a=MOON, b=SUN, end=99):
    return [moon(a, size, on=[0, t + 0.15]), moon(b, size, on=[t - 0.1, end])]
def turn(x, y, t, size=230, a=MOON, b=SUN, end=99):
    """the same light changes season at shot-relative time t"""
    return [light(x, y, a, size, on=[0, t + 0.15]), light(x, y, b, size, on=[t - 0.1, end])]
def orbit(path, col=MOON, **k):
    d = {"size":40,"flutter":1.5,"orbit":0,"trail":0.5,"color":col,"path":path}; d.update(k); return d
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
# geometry (bedchamber floor 1470; forest_ashram 1450; palace_night 1470)
BX = 820; BHY = 1225                  # Arjuna seated on the couch edge: head
MX, MY = 800, 1040                    # the moon in the bedchamber window
STOOLX = 430; ST = ["stool", STOOLX, 1392, 74]; FHY = 1250   # forest ashram stool; seated head
SKX, SKY = 760, 930                   # the light over the forest ashram
PF = 1470; PHY = PF - HEAD            # palace floor / standing head
PMX, PMY = 820, 980                   # the moon over the palace terrace
SIT = lambda **k: A(x=BX, support="stool", pose="sit", speech=False, **k)
BST = ["stool", BX, 1412, 74]     # low stool at the foot of the bed: he sits on the bed end

# ============ HOOK: a bad phase, head in hand, cold moon ============
shot("edge", 0, "bedchamber",
     [SIT(adjust=dict(HEADIN, nod=14), actions=[["pose",0.3,1.0,{"nod":20,"lean":6},"soft"]])],
     cam=[[0,750,1300,2.6,1060,"lin"],[1,745,1300,2.75,1060,"inout"]],
     fx={"glints":[moon()]}, size="medium", before=[BST])
shot("bad time", at("l01",1), "bedchamber",
     [SIT(adjust=dict(HEADIN, nod=20, lean=6), actions=[["pose",0.2,0.6,{"nod":10,"arm_near":[90,120],"hn":1},"soft"],["pose",0.7,0.14,{"eye":0.0}],["pose",0.86,0.16,{"eye":1.0}]])],
     cam=[[0,BX+6,BHY,5.8,860,"lin"],[1,BX+6,BHY,6.4,860,"inout"]],
     fx={"glints":[light(BX+150, BHY-40, size=110, base=0.35)]}, size="medium", before=[BST])
shot("never end", at("l01",7), "bedchamber",
     [SIT(adjust=dict(SAD, arm_near=[90,120], hn=1), actions=[["pose",0.4,0.9,dict(HEADIN),"soft"]])],
     cam=[[0,760,1470,1.55,FEET,"lin"],[1,720,1470,1.3,FEET,"out"]],
     fx={"glints":[moon(size=260)]}, before=[BST])
shot("krishna said", at("l01",9), "palace_night",
     [K(x=440, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.8,0.4,{"smile":0.8,"nod":4}]])],
     cam=[[0,540,PF-150,2.3,1000,"lin"],[0.3,540,PF-160,2.6,980,"whip_in"],[1,550,PF-170,2.8,980,"inout"]],
     fx={"shutter":1.6,"blur_q":1,"glints":[pmoon(size=180), crown("krishna", color=COOL, at=[0.6])]}, size="medium",
     after=[["chamber_fg",-60]])
shot("winter summer", at("l01",13), "forest_ashram",
     [A(x=480, pose="stand", speech=False, adjust={"nod":-10,"brow":1.0}, actions=[["pose",0.5,0.8,{"nod":-14,"smile":0.4},"soft"]])],
     cam=[[0,560,1450,1.35,FEET,"lin"],[1,600,1330,1.45,FEET-60,"inout"]],
     fx={"glints":sturn(0.9, size=280)}, after=[["bloom",0.9,1.9,560,1020,420,0.18]])
shot("comes goes", at("l01",16), "palace_night",
     [K(x=520, pose="stand", actions=[["pose",0.1,0.6,{"smile":1.0,"nod":-3},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.06,0.16,{"eye":1.0}]])],
     cam=[[0,522,PHY+4,5.2,820,"lin"],[1,520,PHY+4,5.8,820,"inout"]], size="medium",
     fx={"glints":turn(600, PHY-50, 0.5, size=90, end=0.95) + [light(600, PHY-50, MOON, 90, on=[0.85,9])]})
# ============ a bad week, a bad month ============
shot("bad week", at("l02",0), "bedchamber",
     [SIT(adjust=dict(SAD, arm_near=[40,40], hn=1), actions=[["pose",0.6,1.2,{"nod":16,"lean":5},"soft"]])],
     cam=[[0,620,1470,1.7,FEET,"lin"],[1,720,1470,1.8,FEET,"inout"]],
     fx={"glints":[moon(size=240)]}, before=[BST])
shot("bad month", at("l02",3), "bedchamber",
     [SIT(adjust=dict(SAD, arm_near=[40,40], hn=1), actions=[["pose",0.3,1.0,dict(HEADIN, nod=22),"soft"]])],
     cam=[[0,BX+20,BHY+40,4.4,900,"lin"],[1,BX+10,BHY+30,5.2,900,"inout"]], size="medium",
     fx={"glints":[light(BX+170, BHY-30, size=120, base=0.4)]}, before=[BST])
shot("feels like", at("l02",7), "palace_night",
     [A(x=360, pose="stand", speech=False, adjust=dict(SAD, lean=2), actions=[["walk",0.0,1.8,{"from":300,"to":480}],["pose",1.9,0.6,{"nod":16,"brow":1.0},"soft"]])],
     cam=[[0,380,PF,1.3,FEET,"lin"],[1,470,PF,1.4,FEET,"inout"]],
     fx={"glints":[pmoon(size=240)]}, after=[["chamber_fg",-60]])
# ============ Arjuna too ============
shot("arjuna grief", at("l03",0), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(SAD, arm_near=[40,40], hn=1), actions=[["pose",0.4,1.0,{"nod":18,"lean":5},"soft"]])],
     cam=[[0,580,1450,1.6,FEET,"lin"],[1,550,1450,1.75,FEET,"inout"]], before=[ST],
     fx={"glints":[sun(MOON, 220, base=0.4)]})
shot("drowning", at("l03",2), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(SAD, nod=18, lean=5, arm_near=[40,40], hn=1), actions=[["pose",0.3,0.9,dict(HEADIN, nod=22),"soft"]])],
     cam=[[0,460,1300,2.6,1000,"lin"],[1,450,1320,3.0,1020,"inout"]], before=[ST], size="medium",
     fx={"glints":[light(560, 1150, size=120, base=0.35)]})
# ============ Krishna: cold and heat come and go ============
shot("son of kunti", at("l04",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.0,0.5,{"smile":0.7,"nod":-3}]])],
     cam=[[0,540,1460,1.2,FEET+120,"lin"],[1,540,1460,1.4,FEET+120,"inout"]],
     fx={"spark":orbit([[0,540,1000],[1.2,540,1040]], size=46, trail=0.2, gkeys=[[0,0.5],[1.0,1.0]])},
     after=[["bloom",0.0,1.2,540,1000,480,0.16]])
shot("senses", at("l04",3), "palace_night",
     [K(x=560, pose="stand", adjust={"arm_near":[72,24],"hn":1,"smile":0.5}, actions=[["pose",0.5,1.0,{"arm_near":[80,30],"nod":3},"soft"]])],
     cam=[[0,600,PF-120,3.0,1000,"lin"],[1,610,PF-130,3.4,1000,"inout"]], size="medium",
     fx={"spark":orbit([[0,KH(6,-20)],[2.0,KH(8,-30),{"ease":"soft"}]], size=34, trail=0.1)}, after=[["chamber_fg",-60]])
shot("cold heat", at("l04",8), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(SAD, nod=6), actions=[["pose",0.4,0.8,{"nod":-10,"brow":1.0,"lean":0},"soft"]])],
     cam=[[0,460,1450+200,1.3,FEET,"lin"],[0.3,470,1450,1.35,FEET,"whip_in"],[1,520,1450,1.45,FEET,"inout"]],
     fx={"shutter":1.6,"blur_q":1,"glints":sturn(0.8, size=300)}, before=[ST], after=[["bloom",0.8,1.4,560,1020,420,0.2]])
shot("joy pain", at("l04",13), "palace_night",
     [K(x=520, pose="stand", actions=[["pose",0.1,0.7,{"smile":0.6,"nod":5},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,520,PHY+4,5.6,820,"lin"],[1,518,PHY+4,6.4,820,"inout"]], size="medium",
     fx={"glints":[light(440, PHY-40, SUN, 80, base=0.4)]})
shot("they come", at("l05",0), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"nod":-10,"brow":0.6}, actions=[["pose",0.2,1.0,{"nod":-6,"smile":0.3},"soft"]])],
     cam=[[0,480,1290,2.4,1000,"lin"],[1,500,1270,2.6,980,"inout"]], before=[ST], size="medium",
     fx={"spark":orbit([[0,260,1120],[1.15,720,1020,{"ease":"inout","arc":40}]], col=SUN, size=44, trail=0.6, gkeys=[[0,0.6],[0.8,1.1]])})
shot("they go", at("l05",2), "bedchamber",
     [SIT(adjust=dict(SAD, nod=10), actions=[["pose",0.6,1.0,{"nod":0,"brow":0.6,"lean":0},"soft"]])],
     cam=[[0,820,1470,1.6,FEET,"lin"],[1,780,1470,1.75,FEET,"inout"]],
     fx={"glints":mturn(0.7, size=250, a=SUN, b=MOON)}, before=[BST])
shot("bear them", at("l06",0,0.9), "cosmic",
     [K(x=540, pose="stand", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"],["right_hand",1.0,0.7,{},"big"]])],
     cam=[[0,545,PHY-10+20,3.6,900,"lin"],[1,550,PHY-10+20,4.2,900,"inout"]], size="medium",
     fx={"spark":orbit([[0,640,1020],[1.0,KH(30,-46),{"ease":"inout","arc":30}],[2.4,KH(30,-50)]], col=SUN, size=40, trail=0.3)},
     after=[["bloom",1.0,1.2,560,1050,400,0.2]])
shot("bharata", at("l06",3), "bedchamber",
     [SIT(adjust=dict(SAD, nod=8), actions=[["pose",0.2,0.9,{"nod":-2,"brow":0.0,"smile":0.4,"lean":0},"soft"]])],
     cam=[[0,BX+6,BHY,5.4,860,"lin"],[1,BX+6,BHY-6,6.0,860,"inout"]], size="medium",
     fx={"glints":[light(BX+150, BHY-40, SUN, 110, base=0.3, at=[0.6], flash=0.8)]}, before=[BST])
# ============ winter always leaves ============
shot("look at winter", at("l07",0), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=CALM, actions=[["pose",0.3,1.0,{"nod":-12,"smile":0.5},"soft"]])],
     cam=[[0,640,1450,1.2,FEET,"lin"],[1,560,1450,1.3,FEET,"inout"]], before=[ST],
     fx={"glints":[sun(MOON, 300)]})
shot("always leaves", at("l07",7), "forest_ashram",
     [A(x=500, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.4,0.8,{},"soft"],["pose",1.2,0.6,{"smile":1.0,"nod":-6},"soft"]])],
     cam=[[0,420,1450-130,2.5,1080,"lin"],[1,430,1450-150,2.75,1080,"inout"]], size="medium",
     fx={"glints":sturn(0.6, size=240)}, after=[["bloom",0.6,1.2,560,1020,380,0.2]])
# ============ a season, not you; morning will come ============
shot("a season", at("l08",0), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,1.0,{"nod":-4,"smile":0.8},"soft"],["namaste",1.0,0.6,{},"soft"]])],
     cam=[[0,420,PF-130,2.6,1060,"lin"],[1,420,PF-150,2.95,1060,"inout"]], size="medium",
     fx={"glints":[pmoon(size=200, base=0.45)]}, after=[["chamber_fg",-60]])
shot("not you", at("l08",4), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, nod=-2), actions=[["pose",0.2,0.6,{"smile":1.0}],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,524,PHY+4,5.4,820,"lin"],[1,522,PHY+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[light(600, PHY-60, size=80, base=0.4)]})
shot("tonight", at("l08",8), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":1.0,"smile":0.3}, actions=[["pose",1.2,0.6,{"eye":0.0},"soft"]])],
     cam=[[0,620,1470,1.5,FEET,"lin"],[1,580,1440,1.7,FEET-20,"inout"]],
     fx={"glints":[moon(base=0.45)]})
shot("morning", at("l08",12), "bedchamber",
     [A(x=560, support="couch", y=1383, pose="lie", speech=False, adjust={"eye":0.0,"smile":0.3},
        actions=[["pose",0.1,0.2,{"eye":1.0}],["sit_up",0.25,0.8,{},"big"],["pose",0.9,0.5,{"smile":1.0,"nod":-4}]])],
     cam=[[0,620,1360,2.2,1120,"lin"],[1,640,1340,2.4,1100,"inout"]], size="medium",
     fx={"glints":mturn(0.2, size=260)}, after=[["bloom",0.3,1.0,700,1200,460,0.24]])
# ============ verse card + loop ============
shot("card a", at("l09",0), "palace_night",
     [K(x=440, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,PF,1.5,FEET+170,"lin"],[1,540,PF,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"glints":[pmoon(SUN, 220)]}, after=[["chamber_fg",-60]])
shot("card b", at("l09",5), "bedchamber",
     [SIT(adjust=dict(CALM, nod=6), actions=[["pose",1.0,0.8,{"nod":10,"smile":0.5},"soft"]])],
     cam=[[0,700,1300,2.45,1060,"lin"],[1,720,1300,2.6,1060,"inout"]], verse_card="l09",
     fx={"glints":mturn(1.6, size=240, a=SUN, b=MOON)}, before=[BST])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,735,1300,2.5,1060,"lin"],[0.9,750,1300,2.6,1060,"inout"],[1,750,1300,2.6,1060,"lin"]], "glints":[moon()]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

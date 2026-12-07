#!/usr/bin/env python3
"""Short s011 shot plan: 100 compliments, 1 insult -> Gita 12.18-12.19 (same in praise and blame; such a one is dear to Me).
Idea-object: TWIN LIGHTS, a gold glint (praise) and a red glint (blame). In the hook the cheering ranks flash gold but a red
light flies from the sneering figure and sticks over Arjuna's head; Krishna holds both lights level; at the end the red one
comes again, stops beside him and hangs level with the gold. Modern pictures are illustration; the sneerer is never named.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s011"
FEET = 1425; HEAD = 262
G_, D_, AS, C_ = 1460, 1470, 1450, 1460          # floors: gold_army, dwaraka, forest_ashram, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
DU = lambda **k: {"character":"duryodhana","scale":2.0,"speech":False, **k}
BH = lambda **k: {"character":"bhishma","scale":2.0,"speech":False, **k}
DR = lambda **k: {"character":"drona","scale":2.0,"speech":False, **k}
DH = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}
SJ = lambda **k: {"character":"sanjaya","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SNEER = {"smile":0.8,"brow":2.6,"nod":-8}; POINT = {"arm_near":[86,4],"hn":1}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
CHEER = lambda t: [["open_palms",t,0.7,{},"soft"],["pose",t+0.8,0.5,{"smile":1.0,"nod":-6},"soft"]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.84, 0.40); RED = (1.0, 0.26, 0.18)
def gl(w, col, **k):
    d = {"world":list(w)} if isinstance(w, (list, tuple)) else dict(w)
    d.update({"size":100,"base":0.32,"peak":0.7,"period":2.0,"color":col}); d.update(k)
    d["size"] = round(d["size"]*1.6); d["base"] = min(0.75, round(d["base"]*1.5, 2)); return d
def gold(w, **k): return gl(w, GOLD, **k)
def red(w, **k): return gl(w, RED, **k)
def pair(x, y, gap=110, **k): return [gold((x-gap, y), **k), red((x+gap, y), **k)]      # the two lights hanging level
J = lambda who, joint="crown", dx=0, dy=0: {"who":who,"joint":joint,"dx":dx,"dy":dy}
def flyer(path, **k):
    d = {"size":30,"flutter":3,"trail":0.4,"color":RED,"path":path}; d.update(k); return d
def cheer_glints(whos, t0=0.3, step=0.35): return [gold(J(w,"hand",0,-10), size=70, base=0.2, peak=0.9, period=1.3, phase=0.2*i, at=[t0+step*i]) for i, w in enumerate(whos)]
STOOLX = 430; ST = ["stool", STOOLX, 1392, 74]

# ============ HOOK: cheering ranks, one sneer, only Arjuna's head drops ============
HOOK_CAST = lambda: [BH(x=250, pose="stand", adjust=HAPPY, actions=CHEER(0.1)),
                     DR(x=370, pose="stand", adjust=HAPPY, actions=CHEER(0.3)),
                     A(x=520, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",1.0,0.7,dict(SAD, nod=18),"soft"]]),
                     DU(x=760, face=-1, pose="stand", adjust=dict(SNEER, **POINT), actions=[["pose",0.5,0.5,{"nod":-12,"smile":1.0}]])]
HOOK_FX = lambda: {"spark":flyer([[0,J("duryodhana","hand",-10,-10)],[0.45,J("duryodhana","hand",-10,-10)],[1.05,J("arjuna","crown",0,-40),{"ease":"out","arc":70,"flutter":4}],[2.4,J("arjuna","crown",0,-40),{"flutter":1.5}]]),
                   "glints":cheer_glints(["bhishma","drona"], 0.25, 0.3) + [red(J("arjuna","crown",0,-40), size=110, base=0.4, on=[1.0, 9])]}
shot("cheer", 0, "gold_army", HOOK_CAST(), cam=[[0,515,G_,1.55,FEET,"lin"],[1,510,G_,1.7,FEET,"inout"]], fx=HOOK_FX())
shot("sneer", at("l01",5), "gold_army",
     [DU(x=700, face=-1, pose="stand", adjust=dict(SNEER, **POINT), actions=[["pose",0.2,0.5,{"nod":-12,"smile":1.0}],["pose",0.8,0.4,{"arm_near":[92,10]}]])],
     cam=[[0,650,G_-200,3.0,900,"lin"],[1,640,G_-205,3.3,900,"inout"]], size="medium",
     fx={"glints":[red(J("duryodhana","hand",-10,-10), size=90, base=0.45, at=[0.3]), gold((420,1130), size=160, base=0.08, peak=0.25, period=2.6)]})
shot("head drops", at("l01",8), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.1,0.6,dict(SAD, nod=16),"soft"]] + BLINK(0.75))],
     cam=[[0,488,G_-HEAD+4,5.6,820,"lin"],[1,486,G_-HEAD+4,6.2,820,"inout"]], size="closeup",
     fx={"glints":[red(J("arjuna","crown",0,-34), size=120, base=0.45, peak=0.6, period=1.4)]})
shot("red insert", at("l01",11), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(SAD, nod=16), actions=[["pose",0.5,0.6,{"nod":20,"brow":1.6},"soft"]]),
      BH(x=180, pose="stand", adjust=HAPPY, actions=CHEER(0.2)), DH(x=760, pose="stand", adjust=HAPPY, actions=CHEER(0.4))],
     cam=[[0,470,G_-250,3.6,880,"lin"],[1,475,G_-230,3.1,900,"out"]], size="medium",
     fx={"glints":[red(J("arjuna","crown",0,-34), size=140, base=0.55, peak=0.6, period=1.2)] + cheer_glints(["bhishma","dhrishtadyumna"], 0.3, 0.6)})
shot("listen", at("l01",15), "dwaraka",
     [K(x=560, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.8,0.4,{"nod":4,"smile":0.6}]])],
     cam=[[0,560,D_-160,1.9,1000,"lin"],[0.25,560,D_-170,2.3,960,"whip_in"],[1,575,D_-190,3.2,940,"inout"]], size="medium",
     fx={"shutter":1.6,"blur_q":1,"glints":pair(560, D_-HEAD-40, 120, at=[0.6])})
shot("loves", at("l01",18), "dwaraka",
     [K(x=560, pose="stand", speech=False, adjust={"smile":0.8}, actions=[["pose",0.2,0.6,{"smile":1.0,"nod":4},"soft"]] + BLINK(0.9))],
     cam=[[0,568,D_-HEAD+4,5.4,820,"lin"],[1,566,D_-HEAD+4,6.0,820,"inout"]], size="closeup",
     fx={"glints":pair(562, D_-HEAD-10, 78, size=70, base=0.4)})
# ============ everyone cheered, one sneered, it stayed till night ============
shot("cheering", at("l02",0), "gold_army",
     [BH(x=200, pose="stand", adjust=HAPPY, actions=CHEER(0.1)), DR(x=380, pose="stand", adjust=HAPPY, actions=CHEER(0.5)),
      A(x=560, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.6,0.6,{"smile":1.0,"nod":-4},"soft"]]),
      SJ(x=740, pose="stand", adjust=HAPPY, actions=CHEER(0.9)), DH(x=900, pose="stand", adjust=HAPPY, actions=CHEER(1.3))],
     cam=[[0,360,G_,1.6,FEET,"lin"],[1,740,G_,1.6,FEET,"inout"]],
     fx={"glints":cheer_glints(["bhishma","drona","sanjaya","dhrishtadyumna"], 0.3, 0.45) + [gold(J("arjuna","crown",0,-40), size=90, base=0.45)]},
     after=[["dust",1.3,9,30]])
shot("one sneered", at("l02",5), "gold_army",
     [DU(x=700, face=-1, pose="stand", adjust=SNEER, actions=[["pose",0.3,0.6,{"smile":1.0,"nod":-12,"brow":3.0},"soft"]] + BLINK(1.5))],
     cam=[[0,692,G_-HEAD+4,5.4,820,"lin"],[1,690,G_-HEAD+4,6.1,820,"inout"]], size="closeup",
     fx={"glints":[red(J("duryodhana","crown",-80,10), size=110, base=0.5, at=[0.4])]})
shot("till night", at("l02",10), "forest_ashram",
     [A(x=430, pose="lie", speech=False, adjust={"eye":1.0,"brow":1.5}, actions=BLINK(0.8) + BLINK(1.9))],
     cam=[[0,420,1420,3.0,1150,"lin"],[1,425,1415,3.3,1140,"inout"]], size="medium",
     fx={"glints":[red((300,1345), size=130, base=0.5, peak=0.5, period=1.6), gold((760,1180), size=60, base=0.08, peak=0.15)]})
# ============ Krishna: same to enemy and friend, honour and insult ============
shot("krishna same", at("l03",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.15,0.8,{},"soft"],["pose",1.0,0.5,{"nod":-4,"smile":0.6}]])],
     cam=[[0,540,C_,1.9,FEET+40,"lin"],[1,540,C_-20,2.15,FEET+40,"inout"]],
     fx={"glints":pair(540, C_-190, 150, size=110, at=[0.9])}, after=[["bloom",0.0,1.8,540,1100,520,0.18]])
shot("enemy friend", at("l03",6), "dwaraka",
     [DU(x=300, pose="stand", adjust=dict(TENSE, eye=1.0)), K(x=540, pose="stand", actions=[["open_palms",0.1,0.7,{},"soft"]]),
      DH(x=780, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,540,D_,1.55,FEET,"lin"],[1,540,D_,1.68,FEET,"inout"]],
     fx={"glints":[red(J("duryodhana","crown",0,-60), size=90), gold(J("dhrishtadyumna","crown",0,-60), size=90)]})
shot("honour insult", at("l03",9), "dwaraka",
     [K(x=540, pose="stand", adjust=CALM, actions=[["pose",0.3,0.6,{"nod":5,"smile":0.8},"soft"]] + BLINK(1.4))],
     cam=[[0,548,D_-HEAD+4,5.4,820,"lin"],[1,546,D_-HEAD+4,6.0,820,"inout"]], size="closeup",
     fx={"glints":pair(542, D_-HEAD-5, 82, size=72, base=0.4, at=[0.5])})
# ============ blame and praise alike, content ============
shot("blame praise", at("l04",0), "forest_ashram",
     [K(x=560, pose="stand", actions=[["open_palms",0.1,0.8,{},"soft"],["pose",1.0,0.5,{"smile":0.8}]])],
     cam=[[0,500,AS,2.0,FEET,"lin"],[1,575,AS,2.15,FEET,"inout"]],
     fx={"glints":pair(560, AS-170, 130, size=100, at=[0.8])})
shot("as equal", at("l04",5), "forest_ashram",
     [K(x=560, pose="stand", speech=False, adjust={"arm_near":[60,40],"hn":1,"smile":0.6})],
     cam=[[0,560,AS-170,4.2,980,"lin"],[1,560,AS-170,4.7,980,"inout"]], size="insert",
     fx={"glints":pair(560, AS-170, 115, size=110, base=0.5, peak=0.5, period=1.6)})
shot("content", at("l04",8), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(CALM, nod=6), actions=[["pose",0.2,0.5,{"eye":0.0,"nod":-2}],["pose",0.75,0.3,{"eye":1.0}]])],
     cam=[[0,470,1330,2.9,1020,"lin"],[1,465,1335,2.55,1020,"out"]], size="medium", before=[ST],
     fx={"glints":pair(STOOLX+10, 1110, 110, size=80, base=0.3)})
shot("whatever comes", at("l04",11), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.4,{"from":380,"to":560}],["pose",0.3,0.6,{"smile":1.0},"soft"]])],
     cam=[[0,420,D_,1.6,FEET,"lin"],[1,550,D_,1.7,FEET,"inout"]],
     fx={"glints":[gold(J("arjuna","crown",-70,-30), size=80), red(J("arjuna","crown",70,-30), size=80)]})
# ============ steady mind, dear to Me ============
shot("steady", at("l05",0), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.2,0.8,{},"soft"],["pose",0.9,0.4,{"eye":0.0}]])],
     cam=[[0,540,C_,2.1,FEET+20,"lin"],[1,540,C_-40,2.35,FEET+20,"inout"]],
     fx={"glints":pair(540, C_-HEAD-20, 120, size=100, base=0.45, peak=0.4, period=2.6)}, after=[["bloom",0.2,1.6,540,1100,520,0.16]])
shot("dear", at("l05",4), "forest_ashram",
     [K(x=560, pose="stand", adjust={"smile":0.8}, actions=[["pose",0.3,0.6,{"smile":1.0,"nod":5},"soft"]] + BLINK(1.4))],
     cam=[[0,568,AS-HEAD+4,5.4,820,"lin"],[1,566,AS-HEAD+4,6.1,820,"inout"]], size="closeup",
     fx={"glints":pair(562, AS-HEAD-12, 80, size=70, base=0.42)})
# ============ the narrator: not "feel nothing", weigh both the same ============
shot("didnt say", at("l06",0), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.3,0.6,{"arm_near":[40,62],"hn":4,"nod":10},"soft"]])],
     cam=[[0,480,G_-200,3.0,900,"lin"],[1,486,G_-210,3.35,900,"inout"]], size="medium",
     fx={"glints":[red(J("arjuna","crown",0,-34), size=110, base=0.45, peak=0.5, period=1.3), gold((260,1150), size=150, base=0.08, peak=0.3)]})
shot("feel nothing", at("l06",6), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, nod=10), actions=[["pose",0.4,0.4,{"eye":0.0}],["pose",1.2,0.8,{"eye":1.0,"nod":-2,"brow":0.0,"smile":0.6},"soft"]])],
     cam=[[0,488,G_-HEAD+4,5.8,820,"lin"],[1,487,G_-HEAD+4,6.4,820,"inout"]], size="closeup",
     fx={"glints":[red(J("arjuna","crown",0,-34), size=110, base=0.4, peak=0.3, period=2.2), gold(J("arjuna","crown",-90,-34), size=80, base=0.2, on=[1.2,9])]})
shot("weigh both", at("l06",11), "forest_ashram",
     [A(x=520, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.1,0.8,{},"soft"],["pose",1.2,0.6,{"smile":1.0,"nod":-3},"soft"]])],
     cam=[[0,520,AS-90,2.6,1150,"lin"],[1,520,AS-100,2.85,1150,"inout"]], size="medium",
     fx={"glints":pair(520, AS-150, 120, size=95, at=[0.9])})
# ============ praise came, fine; criticism came, fine; both come and go ============
shot("praise came", at("l07",0), "gold_army",
     [BH(x=300, pose="stand", adjust=HAPPY, actions=CHEER(0.1)),
      A(x=540, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.5,0.6,{"smile":1.0,"nod":-4},"soft"]] + BLINK(1.6))],
     cam=[[0,425,G_,2.0,FEET,"lin"],[1,440,G_,2.15,FEET,"inout"]],
     fx={"glints":cheer_glints(["bhishma"], 0.3) + [gold(J("arjuna","crown",-70,-30), size=90, at=[0.7])]})
shot("criticism", at("l07",3), "gold_army",
     [A(x=420, pose="stand", speech=False, adjust=CALM, actions=[["pose",1.1,0.5,{"nod":-3,"smile":0.8},"soft"]] + BLINK(1.7)),
      DU(x=690, face=-1, pose="stand", adjust=dict(SNEER, **POINT), actions=[["pose",0.1,0.4,{"nod":-12}]])],
     cam=[[0,560,G_-180,2.3,940,"lin"],[1,550,G_-185,2.5,940,"inout"]], size="medium",
     fx={"spark":flyer([[0,J("duryodhana","hand",-10,-10)],[0.25,J("duryodhana","hand",-10,-10)],[1.0,J("arjuna","crown",75,-30),{"ease":"out","arc":40,"flutter":3}],[2.4,J("arjuna","crown",75,-30),{"flutter":1.2}]], gkeys=[[0,1.0],[1.0,1.0],[1.6,0.55]]),
         "glints":[gold(J("arjuna","crown",-75,-30), size=85), red(J("arjuna","crown",75,-30), size=85, on=[1.0,9])]})
shot("both arrive", at("l07",8), "dwaraka",
     [A(x=300, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.6,{"from":300,"to":500}],["pose",1.7,0.5,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,380,D_,1.5,FEET,"lin"],[1,490,D_,1.58,FEET,"inout"]],
     fx={"glints":[gold(J("arjuna","crown",-70,-30), size=80, on=[0,1.5]), red(J("arjuna","crown",70,-30), size=80, on=[0,1.8]),
                   gold((380,1000), size=90, base=0.35, on=[1.6,9]), red((620,1000), size=90, base=0.35, on=[1.8,9])]})
# ============ verse card + loop ============
shot("card a", at("l08",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,C_,1.75,FEET+120,"lin"],[1,540,C_,1.9,FEET+120,"inout"]], verse_card="l08",
     fx={"glints":pair(540, C_-HEAD-30, 140, size=100, base=0.4, peak=0.4, period=2.8)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l08",5), "gold_army",
     [A(x=500, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.8,0.8,{"smile":1.0,"nod":-4},"soft"]] + BLINK(2.4)),
      DH(x=720, face=-1, pose="stand", adjust=HAPPY, actions=CHEER(1.5))],
     cam=[[0,600,G_-150,2.5,1000,"lin"],[1,600,G_-150,2.3,1000,"out"]], verse_card="l08", size="medium",
     fx={"glints":[gold(J("arjuna","crown",-75,-34), size=90, base=0.4), red(J("arjuna","crown",75,-34), size=90, base=0.4)] + cheer_glints(["dhrishtadyumna"], 1.6)})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = dict(HOOK_FX(), cam=[[0,505,G_,1.7,FEET,"lin"],[0.9,515,G_,1.55,FEET,"inout"],[1,515,G_,1.55,FEET,"lin"]])
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

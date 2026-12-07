#!/usr/bin/env python3
"""Short s001 v2 shot plan (data only): shots.json for the engine + fx.json for the premium pass.
Idea that carries the whole Short: the restless mind is a darting spark of light. It races over the bed,
slips out of Arjuna's fist like the wind, comes back to the hand with practice, and floats free when let go."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s001"
FLOOR = {"split":1462,"battlefield":1458,"dwaraka":1470,"bedchamber":1470,"palace_night":1470,"gold_army":1460,
         "seaside_army":1450,"cosmic":1460,"forest_clearing":1450,"forest_ashram":1450}
FEET = 1425          # where feet sit on screen; captions go underneath at y~1500
HEAD = 262           # head centre above the floor for a standing scale-2 figure
def at(line, word=0): return {"line": line, "word": word, "lead": 0.06}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
E = lambda **k: {"character":"ekalavya","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    """cam: [[u, focus_x, focus_y, zoom, screen_y, ease], ...]"""
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); WHITE = (1.0, 0.97, 0.90)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)

# ============ HOOK: 2 a.m., the mind will not switch off ============
BEDY = 1352   # Arjuna's head height on the couch
shot("hook awake", 0, "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":1.0,"brow":1.0},
        actions=[["pose",0.55,0.5,{"arm_near":[150,40]}],["pose",1.35,0.2,{"brow":2.0}]])],
     cam=[[0,500,BEDY,1.85,1240,"lin"],[0.07,500,BEDY,1.85,1240,"lin"],[0.7,455,BEDY,3.3,1150,"inout"],[1,450,BEDY,3.45,1150,"lin"]],
     fx={"blur_q":1,"spark":{"tbase":0.0,"flutter":16,"orbit":34,"size":40,"path":[[0,470,1270],[0.5,560,1235],[1.0,420,1250],[1.5,520,1290],[1.8,470,1260]]}}, size="medium")
shot("hook sits up", at("l01",4), "bedchamber",
     [A(x=560, support="couch", y=1383, pose="lie", speech=False, adjust={"eye":1.0,"brow":2.0,"arm_near":[150,40]},
        actions=[["sit_up",0.10,0.8,{},"big"],["pose",1.0,0.45,{"arm_near":[62,112],"hn":1,"nod":15,"brow":3.0}],["pose",1.55,0.14,{"eye":0.0}],["pose",1.72,0.14,{"eye":1.0}]])],
     cam=[[0,500,1345,2.5,1180,"lin"],[0.5,548,1300,2.9,1100,"inout"],[1,556,1292,3.2,1100,"inout"]],
     fx={"spark":{"flutter":13,"orbit":30,"size":38,"trail":0.4,"path":[[0,470,1285],[0.9,560,1190,{"arc":14}],[2.0,566,1186]]}}, size="medium")
shot("hook moon", at("l01",8), "bedchamber",
     [A(x=560, support="couch", y=1383, pose="sit_up", speech=False, adjust={"eye":1.0,"brow":3.0,"arm_near":[62,112],"hn":1,"nod":15},
        actions=[["pose",0.15,0.6,{"arm_near":[30,30],"hn":0,"nod":-14,"brow":1.0},"soft"]])],
     cam=[[0,556,1470,1.75,FEET+60,"lin"],[0.6,580,1470,1.6,FEET+60,"inout"],[1,640,1050,1.9,960,"whip_out"]],
     fx={"shutter":1.6,"blur_q":1,"spark":{"flutter":9,"orbit":22,"size":44,"path":[[0,566,1186],[0.45,572,1180,{"orbit":18}],[1.2,648,1120,{"ease":"in","flutter":3,"orbit":0,"arc":26}],[1.7,648,1090]]},
         "glints":[{"world":[648,1150],"size":190,"base":0.10,"peak":0.5,"period":3.0,"color":COOL}]}, size="medium")
shot("krishna two words", at("l01",12), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["right_hand",0.5,0.7,{},"big"],["pose",1.35,0.5,{"smile":1.0,"nod":5}],["pose",1.9,0.5,{"arm_near":[74,34],"nod":0},"soft"]])],
     cam=[[0,540,1460+330,1.95,FEET,"lin"],[0.26,540,1460,2.05,FEET,"whip_in"],[1,560,1460-120,3.0,FEET-170,"inout"]],
     fx={"shutter":1.6,"blur_q":1,"spark":{"flutter":4,"size":46,"pulse":0.5,"path":[[0,440,820],[0.75,500,1120,{"ease":"out","arc":-30,"flutter":10}],[1.45,{"who":"krishna","joint":"hand","dx":34,"dy":-34},{"ease":"inout","flutter":3,"orbit":8}],[2.6,{"who":"krishna","joint":"hand","dx":30,"dy":-44},{"flutter":2,"orbit":10}]]},
         "glints":[crown("krishna", color=COOL, at=[1.9])]},
     size="medium", after=[["bloom",0.5,2.2,540,1100,560,0.26]])
# ============ the complaint ============
CH = [660,1.0]   # chariot; its deck is the floor for Krishna (y 1408)
shot("chariot wide", at("l02",0), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=SAD, actions=[["pose",1.0,0.7,{"nod":4,"brow":1.0,"smile":0.0,"lean":0},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",1.2,0.6,{"nod":8},"soft"]])],
     cam=[[0,330,1458,1.2,FEET,"lin"],[1,560,1458,1.42,FEET,"inout"]], chariot=CH,
     fx={"spark":{"flutter":10,"orbit":26,"size":40,"path":[[0,{"who":"arjuna","joint":"crown","dy":-30}],[2.0,{"who":"arjuna","joint":"crown","dy":-36}]]},
         "glints":[crown("krishna", color=COOL, size=100, phase=0.3)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("turns to krishna", at("l02",4), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.5,0.6,{"arm_near":[42,20],"hn":1,"nod":3}],["pose",1.4,0.5,{"arm_near":[20,24],"nod":9}]]),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.9,0.5,{"nod":9}]])],
     cam=[[0,550,1458,2.05,FEET,"lin"],[1,540,1458,2.3,FEET,"inout"]], chariot=CH,
     fx={"spark":{"flutter":9,"orbit":20,"size":40,"path":[[0,{"who":"arjuna","joint":"crown","dx":-10,"dy":-30}],[2.1,{"who":"arjuna","joint":"crown","dx":16,"dy":-34}]]},
         "glints":[crown("krishna", color=COOL, phase=0.4)]}, size="medium")
shot("arjuna speaks", at("l03",0), "battlefield",
     [A(x=420, pose="stand", adjust=WORRY,
        actions=[["pose",0.45,0.6,{"arm_near":[62,112],"hn":1,"brow":2.0}],["pose",1.5,0.5,{"arm_near":[50,70],"nod":4}],["pose",2.15,0.45,{"arm_near":[62,112],"brow":3.0,"nod":10}]]),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,440,1458-222,3.9,880,"lin"],[1,436,1458-226,4.5,880,"inout"]], chariot=CH,
     fx={"spark":{"flutter":12,"orbit":22,"size":34,"path":[[0,{"who":"arjuna","joint":"crown","dx":-4,"dy":-24}],[2.8,{"who":"arjuna","joint":"crown","dx":10,"dy":-28}]]}}, size="medium")
shot("krishna listens", at("l03",6), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.2,0.14,{"eye":0.0}],["pose",0.36,0.16,{"eye":1.0}],["pose",0.45,0.5,{"nod":10,"smile":0.5}]])],
     cam=[[0,652,1408-HEAD+4,5.4,800,"lin"],[1,650,1408-HEAD+4,6.2,800,"out"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=110, at=[0.55], base=0.2)]}, size="medium")
shot("reach for the wind", at("l03",8), "gold_army",
     [A(x=420, pose="stand", adjust={"arm_near":[78,6],"hn":1,"brow":1.0,"nod":4},
        actions=[["pose",1.02,0.2,{"arm_near":[88,10],"hn":2},"quick"],["pose",1.55,0.5,{"arm_near":[70,4],"hn":1,"nod":10,"brow":2.0}]])],
     cam=[[0,515,1250,4.6,920,"lin"],[0.45,535,1250,5.4,920,"inout"],[1,600,1225,4.7,920,"inout"]],
     fx={"wind":{"t_in":0.9,"n":10,"gain":0.2},"spark":{"flutter":6,"size":40,"path":[[0,{"who":"arjuna","joint":"hand","dx":42,"dy":-10}],[0.95,{"who":"arjuna","joint":"hand","dx":30,"dy":-6},{"flutter":4}],[1.25,640,1205,{"ease":"out","arc":22,"flutter":10}],[2.3,800,1120,{"ease":"in","flutter":16}]]}},
     size="medium", after=[["dust",1.3,11,46]])
shot("wind wide", at("l03",13), "gold_army",
     [A(x=420, pose="stand", adjust={"arm_near":[70,4],"hn":1,"nod":10,"brow":2.0},
        actions=[["pose",0.35,0.9,{"arm_near":[12,18],"hn":0,"nod":14,"brow":-1.0,"smile":-1.0,"lean":3},"soft"]])],
     cam=[[0,470,1460,2.3,FEET,"lin"],[0.2,500,1460,1.4,FEET,"whip_in"],[1,560,1460,1.1,FEET,"inout"]],
     fx={"blur_q":1,"wind":{"n":16,"gain":0.22,"y0":0.12,"y1":0.66},"spark":{"flutter":22,"size":38,"trail":0.5,"path":[[0,560,1150],[1.2,820,900,{"arc":60}],[2.9,1040,700,{"ease":"in","arc":40}]]},
         "glints":[{"world":[250,1080],"size":260,"base":0.08,"peak":0.4,"period":3.1,"color":GOLD}]},
     after=[["dust",1.3,11,60],["dust",1.1,23,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
# ============ krishna answers ============
shot("yes arjuna", at("l04",0), "split",
     [K(x=700, face=-1, pose="stand", actions=[["pose",0.1,0.35,{"nod":13}],["pose",0.55,0.45,{"nod":2,"smile":0.5}],["pose",1.5,0.5,{"arm_near":[34,40],"hn":1}]])],
     cam=[[0,692,1462-HEAD+4,5.2,800,"lin"],[1,690,1462-HEAD+4,6.0,800,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.3])]}, size="medium")
shot("hard to stop", at("l04",5), "split",
     [A(x=440, pose="listen", speech=False, adjust=SAD, actions=[["pose",0.5,0.8,{"nod":0,"brow":1.0,"smile":0.0,"lean":0},"soft"]]),
      K(x=700, face=-1, pose="stand", adjust={"arm_near":[34,40],"hn":1}, actions=[["open_palms",0.35,0.8,{},"soft"],["pose",1.9,0.6,{"nod":7}]])],
     cam=[[0,505,1462,1.85,FEET,"lin"],[1,615,1462,2.0,FEET,"inout"]],
     fx={"spark":{"flutter":12,"size":40,"path":[[0,860,950],[1.4,585,1120,{"arc":-30}],[3.0,560,1150,{"flutter":8}]]}}, size="medium")
shot("but", at("l05",0), "seaside_army",
     [K(x=560, pose="stand", actions=[["right_hand",0.45,0.7,{},"big"],["pose",1.7,0.5,{"nod":5,"smile":0.6}]])],
     cam=[[0,572,1450-190,2.05,900,"lin"],[0.7,578,1450-205,2.6,900,"inout"],[1,580,1450-207,2.68,900,"lin"]],
     fx={"spark":{"flutter":10,"size":44,"pulse":0.8,"path":[[0,820,980],[1.2,{"who":"krishna","joint":"hand","dx":30,"dy":-36},{"ease":"out","arc":40,"flutter":3}],[2.4,{"who":"krishna","joint":"hand","dx":30,"dy":-40},{"flutter":1.5}]]},
         "glints":[crown("krishna", color=COOL, at=[0.75])]},
     size="medium", before=[["focus",1.5]])
shot("abhyas archer", at("l05",6), "forest_clearing",
     [E(x=380, pose="bow_aim", speech=False, actions=[["draw_bow",0.08,0.8,{},"soft"]])],
     cam=[[0,440,1450-170,2.2,930,"lin"],[1,452,1450-175,2.5,930,"inout"]],
     fx={"glints":[{"who":"ekalavya","joint":"hand","dx":44,"dy":-2,"size":110,"base":0.3,"peak":1.0,"at":[0.6],"flash":0.45,"color":WHITE}]},
     before=[["target_tree",855,1450,1.0]], size="medium")
shot("vairagya palm", at("l05",8), "seaside_army",
     [K(x=560, pose="stand", adjust={"arm_near":[72,24],"hn":1,"smile":0.6}, actions=[["pose",0.5,0.9,{"arm_near":[78,30]},"soft"]])],
     cam=[[0,668,1232,5.2,900,"lin"],[1,674,1212,5.9,900,"inout"]],
     fx={"spark":{"flutter":2.5,"size":40,"pulse":0.6,"path":[[0,{"who":"krishna","joint":"hand","dx":6,"dy":-16}],[1.8,{"who":"krishna","joint":"hand","dx":10,"dy":-52},{"ease":"soft"}]]}}, size="medium")
# ============ what it means ============
STOOLX = 430
shot("runs and returns", at("l06",0), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[52,34],"hn":1,"smile":0.3},
        actions=[["pose",0.75,0.3,{"brow":1.5,"nod":-4}],["pose",1.9,0.6,{"arm_near":[74,20]},"soft"],["pose",2.95,0.5,{"arm_near":[52,34],"brow":0.0,"smile":0.7}]])],
     cam=[[0,500,1450,1.55,FEET,"lin"],[0.42,640,1450,1.45,FEET,"inout"],[1,520,1450,1.7,FEET,"inout"]],
     fx={"spark":{"flutter":4,"size":44,"path":[[0,535,1290],[0.7,537,1286,{"flutter":3}],[1.35,900,1150,{"ease":"out","arc":50,"flutter":18}],[2.1,880,1170,{"flutter":14}],[3.1,548,1282,{"ease":"inout","arc":40,"flutter":3}],[3.5,540,1288]]}},
     before=[["stool",STOOLX,1392,74]])
shot("again", at("l06",8), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[52,34],"hn":1,"smile":0.7},
        actions=[["pose",0.45,0.3,{"nod":-8}],["pose",1.15,0.5,{"arm_near":[66,50]},"soft"],["pose",1.9,0.5,{"arm_near":[52,34],"nod":2,"smile":1.0}]])],
     cam=[[0,470,1290,2.5,900,"lin"],[1,482,1280,2.85,900,"inout"]],
     fx={"spark":{"flutter":3,"size":44,"path":[[0,540,1288],[0.35,538,1286],[0.95,560,1060,{"ease":"out","arc":-30,"flutter":16}],[2.0,546,1280,{"ease":"inout","arc":20,"flutter":3}],[2.7,540,1286,{"flutter":2}]]}},
     before=[["stool",STOOLX,1392,74]], size="medium")
shot("clinging fist", at("l07",0), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust={"arm_near":[72,62],"hn":2,"brow":3.0,"nod":10},
        actions=[["pose",0.6,0.5,{"arm_near":[76,68]}],["pose",1.2,0.5,{"arm_near":[72,62]}]])],
     cam=[[0,590,1225,5.2,900,"lin"],[1,596,1218,6.2,900,"inout"]],
     fx={"spark":{"flutter":1.2,"size":40,"pulse":1.6,"trail":0.1,"path":[[0,{"who":"arjuna","joint":"hand","dx":0,"dy":0}],[2.0,{"who":"arjuna","joint":"hand","dx":0,"dy":0}]]}}, size="medium", after=[["chamber_fg",-60]])
shot("clinging face", at("l07",5), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[72,62], hn=2),
        actions=[["pose",0.25,0.2,{}],["pose",0.6,0.2,{}],["pose",0.95,0.3,{"nod":14}]])],
     cam=[[0,530,1470-HEAD+4,5.6,800,"lin"],[1,528,1470-HEAD+4,6.3,800,"inout"]],
     fx={"spark":{"flutter":1.2,"size":36,"pulse":1.6,"trail":0.1,"path":[[0,{"who":"arjuna","joint":"hand"}],[2.0,{"who":"arjuna","joint":"hand"}]]}}, size="medium")
shot("let go", at("l07",8), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[72,62], hn=2),
        actions=[["open_palms",0.15,0.8,{},"soft"],["pose",0.3,0.9,{"brow":0.0,"nod":-6,"smile":1.0,"lean":0,"eye":1.0},"soft"]])],
     cam=[[0,540,1470,2.0,FEET,"lin"],[1,540,1470-60,2.2,FEET,"inout"]],
     fx={"spark":{"flutter":3,"size":52,"pulse":0.8,"gain":1.25,"path":[[0,{"who":"arjuna","joint":"hand"}],[0.4,{"who":"arjuna","joint":"hand","dy":-14}],[1.9,575,925,{"ease":"inout","arc":-10,"flutter":5}]]}}, size="medium", after=[["chamber_fg",-60]])
# ============ the open question ============
shot("what if", at("l08",0), "battlefield",
     [A(x=430, pose="stand", adjust=WORRY, actions=[["walk",0.0,1.5,{"from":300,"to":430}],["open_palms",1.6,0.7,{},"big"],["pose",2.45,0.4,{"nod":3,"brow":2.0}]]),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,420,1458,1.38,FEET,"lin"],[1,560,1458,1.62,FEET,"inout"]], chariot=CH,
     fx={"spark":{"flutter":10,"orbit":18,"size":40,"path":[[0,{"who":"arjuna","joint":"crown","dx":-30,"dy":-22}],[2.9,{"who":"arjuna","joint":"crown","dx":-16,"dy":-28}]]},
         "glints":[crown("krishna", color=COOL, phase=0.2)]},
     after=[["embers",1.25,3,20,560,1400],["grass",1.5,3,1545,-300,1400,5,2.0]])
shot("krishna smiles", at("l08",7), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.3,1.0,{"smile":1.0,"nod":3},"soft"],["pose",1.5,0.14,{"eye":0.0}],["pose",1.66,0.16,{"eye":1.0}]])],
     cam=[[0,652,1408-HEAD+4,5.2,800,"lin"],[1,650,1408-HEAD+4,6.4,800,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.9, 2.2])]}, size="medium", before=[["focus",0.9]])
# ============ verse card + loop ============
shot("card a", at("l09",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.5,1.0,{},"soft"]])],
     cam=[[0,540,1460,1.5,FEET+170,"lin"],[1,540,1460,1.6,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":{"flutter":4,"orbit":40,"size":40,"path":[[0,540,1180],[3.0,540,1170]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l09",5), "cosmic",
     [K(x=540, pose="namaste", speech=False, actions=[["pose",0.5,0.8,{"smile":1.0}],["pose",2.2,0.9,{"nod":8}]])],
     cam=[[0,540,1460,1.6,FEET+170,"lin"],[1,540,1460,1.78,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":{"flutter":4,"orbit":40,"size":40,"path":[[0,540,1170],[4.4,540,1160],[5.6,300,700,{"ease":"in","arc":30}]]}},
     after=[["bloom",0.0,3.5,540,1100,560,0.2]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"blur_q":1,"cam":[[0,520,BEDY,1.7,1240,"lin"],[0.9,500,BEDY,1.85,1240,"inout"],[1,500,BEDY,1.85,1240,"lin"]],
              "spark":{"tbase":-1.4,"flutter":16,"orbit":34,"size":40,"t_in":0.2,"path":[[0,470,1270],[1.4,470,1270]]}}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

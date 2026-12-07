#!/usr/bin/env python3
"""Short s001 shot plan (data only). Each shot is built and checked on its own, then joined."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s001"
FLOOR = {"split":1462,"battlefield":1458,"dwaraka":1470,"bedchamber":1470,"palace_night":1470,"gold_army":1460,
         "seaside_army":1450,"cosmic":1460,"forest_clearing":1450,"forest_ashram":1450}
FEET = ga_env.FEET
def cam(set_, cx, z, cx2=None, z2=None, base=None, feet=FEET):
    fl = FLOOR[set_] if base is None else base
    cx2 = cx if cx2 is None else cx2; z2 = z*1.07 if z2 is None else z2
    return [[cx, round(fl-(feet-960)/z,1), z],[cx2, round(fl-(feet-960)/z2,1), z2]]
def at(line, word=0): return {"line": line, "word": word, "lead": 0.06}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
E = lambda **k: {"character":"ekalavya","scale":2.0, **k}
S = []
def shot(name, when, set_, camera, cast, **k): S.append({"name":name,"at":when,"set":set_,"camera":camera,"cast":cast, **k})
BED = dict(base=1386, feet=1575)

# --- hook: awake at night (viewer's 2 a.m.) ---
shot("hook lie awake", 0, "bedchamber", cam("bedchamber",548,1.85,556,2.0,**BED),
     [A(x=560, support="couch", pose="lie", speech=False,
        actions=[["pose",0.45,0.4,{"arm_near":[150,40],"brow":0.8}],["pose",1.4,0.5,{"arm_near":[60,20],"nod":-6}]])], size="medium")
shot("hook sits up", at("l01",4), "bedchamber", cam("bedchamber",545,2.0,552,2.16,**BED),
     [A(x=560, support="couch", y=1383, pose="lie", speech=False, actions=[["sit_up",0.75,0.8,{},"big"],["pose",1.6,0.5,{"nod":12,"brow":0.9}]])], size="medium")
shot("krishna two words", at("l01",8), "cosmic", cam("cosmic",545,2.25,545,2.5),
     [K(x=540, pose="stand", speech=False, actions=[["right_hand",0.9,0.7,{},"big"],["pose",2.2,0.5,{"smile":1.0,"nod":4}]])], size="medium",
     before=[["focus",2.4]], after=[["bloom",0.3,3.2,540,1080,560,0.30]])
# --- the complaint ---
shot("field wide", at("l02",0), "battlefield", cam("battlefield",548,1.6,566,1.7),
     [A(x=430, pose="stand", speech=False, actions=[["walk",0.0,2.6,{"from":350,"to":455}],["pose",2.7,0.5,{"nod":8}]]), K(x=700, face=-1, pose="stand", speech=False)],
     after=[["dust",1.3,7,34]])
shot("arjuna speaks", at("l03",0), "battlefield", cam("battlefield",566,2.05,572,2.2),
     [A(x=455, pose="stand", actions=[["open_palms",0.45,0.7,{},"big"],["pose",2.1,0.6,{"nod":8,"brow":0.9}]]),
      K(x=700, face=-1, pose="listen", speech=False)], size="medium", after=[["embers",1.25,3,22,560,1400]])
shot("fist of wind", at("l03",8), "gold_army", cam("gold_army",476,2.7,480,2.8),
     [A(x=450, pose="stand", actions=[["right_hand",0.6,0.7,{},"big"]])], size="medium",
     before=[["focus",2.6]], after=[["dust",1.3,11,40]])
shot("fist closes", at("l03",11), "gold_army", cam("gold_army",500,3.05,506,3.2),
     [A(x=450, pose="right_hand", adjust={"nod":6}, actions=[["pose",0.5,0.45,{"hn":1,"nod":10}],["pose",1.5,0.6,{"hn":0,"arm_near":[20,20],"nod":14,"brow":1.0}]])], size="medium",
     after=[["dust",1.3,11,40]])
# --- krishna answers ---
shot("krishna agrees", at("l04",0), "gold_army", cam("gold_army",676,2.5,668,2.66),
     [K(x=690, face=-1, pose="stand", actions=[["pose",0.45,0.45,{"nod":10}],["pose",1.2,0.5,{"nod":0}],["open_palms",1.9,0.8,{},"soft"]])], size="medium")
shot("two shot", at("l04",5), "split", cam("split",568,2.0,568,2.14),
     [A(x=440, pose="listen", speech=False, actions=[["pose",1.4,0.6,{"nod":10}]]), K(x=700, face=-1, pose="stand", actions=[["pose",0.6,0.6,{"nod":6,"smile":0.6}]])], size="medium")
shot("two things", at("l05",0), "battlefield", cam("battlefield",684,2.45,680,2.6),
     [K(x=690, face=-1, pose="stand", actions=[["right_hand",0.7,0.7,{},"big"],["pose",2.6,0.5,{"nod":5}]])], size="medium",
     before=[["focus",2.4]], after=[["embers",1.25,5,18,690,1400]])
shot("abhyas archer", at("l05",6), "forest_clearing", cam("forest_clearing",575,1.85,590,1.95),
     [E(x=380, pose="bow_aim", speech=False, actions=[["draw_bow",0.12,0.8,{},"soft"]])],
     before=[["target_tree",855,1450,1.0]])
shot("vairagya", at("l05",9), "cosmic", cam("cosmic",545,2.42,545,2.5),
     [K(x=540, pose="stand", actions=[["open_palms",0.08,0.8,{},"soft"]])], size="medium",
     after=[["bloom",0.0,2.2,540,1080,600,0.34]])
# --- what it means ---
shot("arrow flies", at("l06",0), "forest_clearing", cam("forest_clearing",610,1.62,640,1.72),
     [E(x=380, pose="bow_drawn", speech=False, actions=[["release_bow",0.85,0.22,{},"quick"]])],
     before=[["target_tree",855,1450,1.0]], after=[["arrow_flight",0.9,0.45,[470,1230],[840,1250]]])
shot("again", at("l06",8), "forest_ashram", cam("forest_ashram",515,2.35,524,2.52),
     [E(x=500, pose="bow_aim", speech=False, actions=[["draw_bow",0.25,1.0,{},"soft"]])], size="medium")
shot("let go wide", at("l07",0), "palace_night", cam("palace_night",535,2.05,535,2.22),
     [A(x=520, pose="stand", speech=False, actions=[["pose",0.3,0.6,{"arm_near":[70,60],"hn":1,"nod":8}],["open_palms",2.1,0.9,{},"soft"]])],
     after=[["chamber_fg",-60]])
shot("let go close", at("l07",8), "palace_night", cam("palace_night",528,2.6,528,2.8),
     [A(x=520, pose="open_palms", speech=False, actions=[["pose",0.35,0.8,{"nod":-8,"eye":0.0}]])], size="medium", before=[["focus",1.2]])
# --- the open question ---
shot("what if", at("l08",0), "split", cam("split",474,2.5,482,2.7),
     [A(x=450, pose="stand", actions=[["pose",0.45,0.5,{"nod":12,"brow":1.0}],["open_palms",1.5,0.7,{},"big"]])], size="medium")
shot("krishna smiles", at("l08",7), "gold_army", cam("gold_army",686,2.78,683,2.9),
     [K(x=690, face=-1, pose="stand", speech=False, actions=[["pose",0.25,0.7,{"smile":1.0,"nod":4}]])], size="medium", before=[["focus",1.0]])
# --- verse card + loop ---
shot("card a", at("l09",0), "cosmic", cam("cosmic",540,1.62,540,1.7),
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.6,1.0,{},"soft"]])], verse_card="l09",
     after=[["bloom",0.0,4.2,540,1100,520,0.22]])
shot("card b", at("l09",5), "cosmic", cam("cosmic",540,1.7,540,1.78),
     [K(x=540, pose="namaste", speech=False, actions=[["pose",0.5,0.8,{"smile":1.0}]])], verse_card="l09")
shot("card c", at("l09",8), "cosmic", cam("cosmic",540,1.78,540,1.88),
     [K(x=540, pose="namaste", speech=False, adjust={"smile":1.0}, actions=[["pose",0.6,0.9,{"nod":8}]])], verse_card="l09",
     after=[["bloom",0.0,3.5,540,1100,560,0.2]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})   # snapped to a frame
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")

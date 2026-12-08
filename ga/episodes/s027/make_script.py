# Generates script.json for s027; caps given as (english_chunk, hindi_word_index)
import json, re, sys
ILL = "modern illustration, not a Mahabharata event (the viewer's five unfinished projects)"
def toks(t):
    return [w for w in t.replace("…","… ").split() if not re.fullmatch(r"[\W_]+", w)]
L = [
 dict(id="l01", who="N", text="पाँच काम शुरू किए, पूरा एक भी नहीं? कृष्ण ने ऐसी बुद्धि का नाम रखा था: बहुत शाखाओं वाली।",
  en="Five things started, not one finished? Krishna had a name for that kind of mind: many-branched.",
  source=ILL+"; the name 'many-branched' is the word of Gita 2.41",
  tts="[curious] पाँच काम शुरू किए, पूरा एक भी नहीं? [warmly] कृष्ण ने ऐसी बुद्धि का नाम रखा था: बहुत शाखाओं वाली।",
  cap=[("Five things started,",0),("not one finished?",4),("Krishna had a name",8),("for that kind of mind:",10),("many-branched.",16)]),
 dict(id="l02", who="N", text="कोर्स, साइड बिज़नेस, जिम, ब्लॉग, नया आइडिया… सब बीस प्रतिशत पर अटके हैं।",
  en="A course, a side business, the gym, a blog, a new idea… all stuck at twenty percent.",
  source=ILL,
  tts="[sighs] कोर्स, साइड बिज़नेस, जिम, ब्लॉग, नया आइडिया… [frustrated] सब बीस प्रतिशत पर अटके हैं।",
  cap=[("A course, a side business,",0),("the gym, a blog,",3),("a new idea…",5),("all stuck at twenty percent.",7)]),
 dict(id="l03", who="N", text="युद्ध से ठीक पहले, कृष्ण ने अर्जुन को बुद्धि के बारे में ये बताया।",
  en="Right before the battle, Krishna told Arjuna this about the mind.",
  source="narrator link to Gita 2.41 (said on the battlefield, in Krishna's teaching on buddhi)",
  tts="[calm] युद्ध से ठीक पहले, कृष्ण ने अर्जुन को बुद्धि के बारे में ये बताया।",
  cap=[("Right before the battle,",0),("Krishna told Arjuna",4),("this about the mind.",8)]),
 dict(id="l04", who="krishna", text="कुरुनंदन, पक्के इरादे वाली बुद्धि एक ही होती है।",
  en="Joy of the Kurus, a resolved mind is only one.",
  source="Gita 2.41a (paraphrase)",
  tts="[calm] कुरुनंदन, पक्के इरादे वाली बुद्धि एक ही होती है।",
  cap=[("Joy of the Kurus,",0),("a mind that is resolved",1),("is only one.",5)]),
 dict(id="l05", who="krishna", text="पर जिनका इरादा पक्का नहीं, उनकी सोच बहुत शाखाओं वाली और अंतहीन होती है।",
  en="But those whose resolve is not firm, their thoughts are many-branched and endless.",
  source="Gita 2.41b (paraphrase)",
  tts="[gentle laugh] पर जिनका इरादा पक्का नहीं, [warmly] उनकी सोच बहुत शाखाओं वाली और अंतहीन होती है।",
  cap=[("But for the irresolute,",0),("thoughts are many-branched",5),("and endless.",10)]),
 dict(id="l06", who="N", text="शाखाएँ जितनी ज़्यादा, हर शाखा उतनी पतली। बाक़ी चार फेंको मत, बस रुकने दो। आज एक चुनो… और उसे पूरा करो।",
  en="The more branches, the thinner each one. Don't throw the other four away, just let them wait. Today pick one… and finish it.",
  source="narrator's plain reading of 2.41 (Krishna speaks of a resolved mind; the five projects are the narrator's example)",
  tts="[reassuring] शाखाएँ जितनी ज़्यादा, हर शाखा उतनी पतली। बाक़ी चार फेंको मत, बस रुकने दो। [determined] आज एक चुनो… और उसे पूरा करो।",
  cap=[("The more branches,",0),("the thinner each one.",3),("Don't throw the other four,",7),("just let them wait.",11),("Today, pick one…",14),("and finish it.",17)]),
 dict(id="l07", who="N", text="गीता, अध्याय दो, श्लोक इकतालीस। पाँच शुरू किए हैं? पहले एक पूरा करो।",
  en="Gita, chapter two, verse forty-one. Started five? Finish one first.",
  tts="[calm] गीता, अध्याय दो, श्लोक इकतालीस। [playful] पाँच शुरू किए हैं? पहले एक पूरा करो।",
  cap=[("​",0),("Started five?",5),("Finish one first.",9)],
  verse_card=dict(ref_en="Bhagavad Gita 2.41", sa="व्यवसायात्मिका बुद्धिरेकेह कुरुनन्दन ।\nबहुशाखा ह्यनन्ताश्च बुद्धयोऽव्यवसायिनाम् ॥",
   en="The determinate reason is but one-pointed, O joy of the Kurus; many-branched and endless are the thoughts of the irresolute.")),
]
for l in L:
    t=toks(l["text"]); idx=[c[1] for c in l["cap"]]
    print(l["id"], len(t), list(enumerate(t)) if "-v" in sys.argv else "", idx)
    assert idx==sorted(idx) and len(set(idx))==len(idx) and idx[-1]<len(t), l["id"]
    l["cap"]=[list(c) for c in l["cap"]]
d=dict(id="s027",fps=60,word_aligned_captions=True,title="Five things started. Not one finished?",
 caption_keywords=["Five","finished","many-branched","twenty","percent","resolved","one","endless","thinner","wait","pick","finish"],
 lines=L, sound=dict(cues=[]))
json.dump(d,open("script.json","w"),ensure_ascii=False,indent=1)

# Generates script.json for s021; caps given as (english_chunk, hindi_anchor) where anchor is a token index
# or a Hindi word (first match at/after the previous chunk's index).
import json, re, sys, os
ILL = "modern illustration, not a Mahabharata event (the viewer who never takes a day off)"
def toks(t):
    return [w for w in t.replace("…","… ").split() if not re.fullmatch(r"[\W_]+", w)]
L = [
 dict(id="l01", who="N", text="एक दिन छुट्टी ले लो तो लगता है सब बिखर जाएगा? कृष्ण ने वो एक वाक्य बताया था जो इंसान ख़ुद से कहता रहता है।",
  en="Take one day off and it feels like everything will fall apart? Krishna quoted the one sentence a person keeps telling himself.",
  source=ILL+"; the sentence itself is from Gita 3.27",
  tts="[curious] एक दिन छुट्टी ले लो तो लगता है सब बिखर जाएगा? [warmly] कृष्ण ने वो एक वाक्य बताया था जो इंसान ख़ुद से कहता रहता है।",
  cap=[("Take one day off",0),("and it feels like",5),("it all falls apart?",8),("Krishna quoted",11),("the one sentence",13),("a person keeps",18),("telling himself.",20)]),
 dict(id="l02", who="N", text="दो साल से एक भी छुट्टी नहीं… क्योंकि मेरे बिना यहाँ कुछ नहीं चलेगा।",
  en="Not a single day off in two years… because nothing here will move without me.",
  source=ILL,
  tts="[sighs] दो साल से एक भी छुट्टी नहीं… [frustrated] क्योंकि मेरे बिना यहाँ कुछ नहीं चलेगा।",
  cap=[("Two years,",0),("not one day off…",3),("because without me",7),("nothing here will move.",10)]),
 dict(id="l03", who="krishna", text="सारे कर्म हर तरह से प्रकृति के गुणों से ही होते हैं। पर अहंकार से भ्रमित इंसान मान बैठता है: करने वाला मैं हूँ।",
  en="All actions are done in every way by the qualities of nature. But a person deluded by ego believes: I am the doer.",
  source="Gita 3.27 (paraphrase)",
  tts="[calm] सारे कर्म हर तरह से प्रकृति के गुणों से ही होते हैं। [gentle laugh] पर अहंकार से भ्रमित इंसान मान बैठता है: करने वाला मैं हूँ।",
  cap=[("All actions,",0),("in every way,",2),("by nature's qualities",5),("alone are done.",9),("But one deluded by ego",12),("believes:",17),("I am the doer.",20)]),
 dict(id="l04", who="N", text="यही है वो वाक्य: करने वाला मैं हूँ। और कृष्ण ने इसे तारीफ़ नहीं, भ्रम कहा।",
  en="That is the sentence: I am the doer. And Krishna did not call it praise. He called it delusion.",
  source="narrator naming the sentence from Gita 3.27 (vimudhatma = deluded)",
  tts="[playful] यही है वो वाक्य: करने वाला मैं हूँ। [calm] और कृष्ण ने इसे तारीफ़ नहीं, भ्रम कहा।",
  cap=[("That's the sentence:",0),("I am the doer.",4),("And Krishna",8),("did not call it praise.",10),("He called it delusion.",14)]),
 dict(id="l05", who="N", text="मतलब ये नहीं कि काम छोड़ दो। काम पूरे मन से करो… बस ये मत मानो कि सारा पहिया तुम्हीं घुमा रहे हो।",
  en="That doesn't mean quit working. Work with your whole heart… just don't believe you alone are turning the whole wheel.",
  source="narrator's honesty line: 3.27 is not a call to stop working (Krishna urges action elsewhere, e.g. 3.8)",
  tts="[reassuring] मतलब ये नहीं कि काम छोड़ दो। [warmly] काम पूरे मन से करो… बस ये मत मानो कि सारा पहिया तुम्हीं घुमा रहे हो।",
  cap=[("That doesn't mean",0),("quit working.",4),("Work with your whole heart…",7),("just don't believe",12),("that the whole wheel",17),("is turned by you alone.",19)],
  gap=1.0),
 dict(id="l06", who="N", text="गीता, अध्याय तीन, श्लोक सत्ताईस। एक दिन की छुट्टी ले लो… पहिया चलता रहेगा।",
  en="Gita, chapter three, verse twenty-seven. Take one day off… the wheel will keep turning.",
  tts="[calm] गीता, अध्याय तीन, श्लोक सत्ताईस। [warmly] एक दिन की छुट्टी ले लो… पहिया चलता रहेगा।",
  cap=[("​",0),("Take one day off…",5),("the wheel keeps turning.",11)],
  verse_card=dict(ref_en="Bhagavad Gita 3.27",
   sa="प्रकृतेः क्रियमाणानि गुणैः कर्माणि सर्वशः ।\nअहङ्कारविमूढात्मा कर्ताहमिति मन्यते ॥",
   en="All actions are wrought by the qualities of nature only. The self, deluded by egoism, thinketh: \"I am the doer.\"")),
]
for l in L:
    t=toks(l["text"]); idx=[c[1] for c in l["cap"]]
    print(l["id"], len(t), list(enumerate(t)) if "-v" in sys.argv else "", idx)
    assert idx==sorted(idx) and len(set(idx))==len(idx) and idx[-1]<len(t), l["id"]
    l["cap"]=[list(c) for c in l["cap"]]
d=dict(id="s021",fps=60,word_aligned_captions=True,title="Feel like it all falls apart without you?",
 caption_keywords=["day off","doer","ego","nature","wheel","praise","delusion","whole heart","two years","sentence"],
 lines=L, sound=dict(cues=[]))
json.dump(d,open("script.json","w"),ensure_ascii=False,indent=1)

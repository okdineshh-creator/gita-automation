import json, re
from pathlib import Path
EP = Path(__file__).parent
def toks(t): return [w for w in t.replace("…","… ").split() if re.sub(r"[\W_]+","",w)]
L = [
 ("l01","N","इंटरव्यू से पहले हाथ काँप रहे हैं? महान धनुर्धर अर्जुन के हाथ से तो धनुष ही छूट गया था।",
  "Hands shaking before the interview? The great archer Arjuna's bow slipped right out of his hand.",
  "modern illustration (the viewer's interview), drawn from Gita 1.29-1.30",
  [["Hands shaking","इंटरव्यू"],["before the interview?","पहले"],["The great archer Arjuna…","महान"],["his bow","हाथ"],["slipped right out of his hand.","धनुष"]],
  "[curious] इंटरव्यू से पहले हाथ काँप रहे हैं? [warmly] महान धनुर्धर अर्जुन के हाथ से तो धनुष ही छूट गया था।"),
 ("l02","N","उसके सामने उसके अपने ही खड़े थे। उसने कृष्ण से कहा —",
  "His own family stood in front of him. He told Krishna:",
  "narrator; context of Gita 1.26-1.28 (grief at facing his own kin)",
  [["His own family","उसके"],["stood in front of him.","अपने"],["He told Krishna:","उसने"]],
  "[softly] उसके सामने उसके अपने ही खड़े थे। उसने कृष्ण से कहा —"),
 ("l03","arjuna","कृष्ण… मेरे हाथ-पैर ढीले पड़ रहे हैं, मुँह सूख रहा है, शरीर काँप रहा है।",
  "Krishna… my limbs are giving way, my mouth is dry, my body is trembling.",
  "Gita 1.29 (paraphrase)",
  [["Krishna…","कृष्ण…"],["my limbs give way,","मेरे"],["my mouth is dry,","मुँह"],["my body trembles.","शरीर"]],
  "[anxious] कृष्ण… मेरे हाथ-पैर ढीले पड़ रहे हैं, [worried] मुँह सूख रहा है, शरीर काँप रहा है।"),
 ("l04","arjuna","गांडीव हाथ से फिसल रहा है… मैं खड़ा भी नहीं रह पा रहा, मन चकरा रहा है।",
  "Gandiva is slipping from my hand… I can't even stand, my mind is spinning.",
  "Gita 1.30 (paraphrase)",
  [["Gandiva","गांडीव"],["is slipping from my hand…","हाथ"],["I can't even stand,","मैं"],["my mind is spinning.","मन"]],
  "[anxious] गांडीव हाथ से फिसल रहा है… [whispers] मैं खड़ा भी नहीं रह पा रहा, मन चकरा रहा है।"),
 ("l05","N","सूखा मुँह, काँपते हाथ… सबसे बड़े धनुर्धर ने भी यही महसूस किया।",
  "Dry mouth, shaking hands… the greatest archer felt all of it too.",
  "narrator, linking 1.29-1.30 to the viewer",
  [["Dry mouth,","सूखा"],["shaking hands…","काँपते"],["the greatest archer","सबसे"],["felt it too.","भी"]],
  "[calm] सूखा मुँह, काँपते हाथ… [warmly] सबसे बड़े धनुर्धर ने भी यही महसूस किया।"),
 ("l06","krishna","पार्थ, इस कमज़ोरी के आगे मत झुको, ये तुम्हें शोभा नहीं देती।",
  "Partha, do not yield to this weakness; it does not suit you.",
  "Gita 2.3a (paraphrase)",
  [["Partha,","पार्थ,"],["do not yield","इस"],["to this weakness;","मत"],["it does not suit you.","ये"]],
  "[calm] पार्थ, इस कमज़ोरी के आगे मत झुको, [warmly] ये तुम्हें शोभा नहीं देती।"),
 ("l07","krishna","दिल की इस छोटी कमज़ोरी को छोड़ो… और खड़े हो जाओ, परंतप!",
  "Shake off this small weakness of the heart… and stand up, Parantapa!",
  "Gita 2.3b (paraphrase)",
  [["Shake off","दिल"],["this small weakness of the heart…","छोटी"],["and stand up,","और"],["Parantapa!","परंतप!"]],
  "[warmly] दिल की इस छोटी कमज़ोरी को छोड़ो… [determined] और खड़े हो जाओ, परंतप!"),
 ("l08","N","काँपना ठीक है, झुकना नहीं। गहरी साँस लो, उठो… और अंदर जाओ।",
  "Shaking is fine. Giving in is not. Take a deep breath, stand up… and walk in.",
  "narrator's plain reading of 2.3",
  [["Shaking is fine.","काँपना"],["Giving in is not.","झुकना"],["Take a deep breath,","गहरी"],["stand up…","उठो…"],["and walk in.","और"]],
  "[reassuring] काँपना ठीक है, झुकना नहीं। [calm] गहरी साँस लो, उठो… [determined] और अंदर जाओ।"),
 ("l09","N","गीता, अध्याय दो, श्लोक तीन। हाथ फिर काँपें… तो याद रखना, अर्जुन के भी काँपे थे।",
  "Gita, chapter two, verse three. If your hands shake again… remember, Arjuna's shook too.",
  "verse card + loop line",
  [["​","गीता,"],["If your hands shake again…","हाथ"],["remember,","तो"],["Arjuna's shook too.","अर्जुन"]],
  "[calm] गीता, अध्याय दो, श्लोक तीन। [warmly] हाथ फिर काँपें… तो याद रखना, अर्जुन के भी काँपे थे।"),
]
lines = []
for lid, who, text, en, src, cap, tts in L:
    tk = toks(text); c = []; p = 0
    for e, w in cap:
        i = tk.index(w, p); c.append([e, i]); p = i + 1 if i >= p else p
    d = {"id":lid,"who":who,"text":text,"en":en,"source":src,"cap":c,"tts":tts}
    lines.append(d)
lines[-1]["verse_card"] = {"ref_en":"Bhagavad Gita 2.3",
  "sa":"क्लैब्यं मा स्म गमः पार्थ नैतत्त्वय्युपपद्यते ।\nक्षुद्रं हृदयदौर्बल्यं त्यक्त्वोत्तिष्ठ परन्तप ॥",
  "en":"Yield not to impotence, O Partha! it doth not befit thee. Shake off this paltry faint-heartedness! Stand up, Parantapa!"}
s = {"id":"s008","fps":60,"word_aligned_captions":True,"title":"Hands shaking before the big interview?",
     "caption_keywords":["shaking","interview","bow","slipped","dry","trembling","weakness","stand","breath","Gandiva"],"lines":lines}
(EP/"script.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
for l in lines: print(l["id"], [x[1] for x in l["cap"]], len(toks(l["text"])))

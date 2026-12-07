import json, re
from pathlib import Path
EP = Path(__file__).parent
def toks(t): return [w for w in t.replace("…","… ").split() if re.sub(r"[\W_]+","",w)]
L = [
 ("l01","N","परफ़ेक्ट प्लान के इंतज़ार में तीन साल निकल गए? कृष्ण ने कहा था — हर आग के साथ धुआँ आता ही है।",
  "Three years gone waiting for the perfect plan? Krishna said: every fire comes with smoke.",
  "modern illustration (the viewer's endless planning), promise drawn from Gita 18.48",
  [["Waiting for the perfect plan…","परफ़ेक्ट"],["three years gone?","तीन"],["Krishna said:","कृष्ण"],["every fire","हर"],["comes with smoke.","साथ"]],
  "[curious] परफ़ेक्ट प्लान के इंतज़ार में तीन साल निकल गए? [warmly] कृष्ण ने कहा था — हर आग के साथ धुआँ आता ही है।"),
 ("l02","N","पहले सही वक़्त आए, सब तैयार हो… फिर शुरू करेंगे।",
  "First the right time, everything ready… then we'll start.",
  "narrator; the viewer's waiting",
  [["First the right time,","पहले"],["everything ready…","सब"],["then we'll start.","फिर"]],
  "[sighs] पहले सही वक़्त आए, सब तैयार हो… फिर शुरू करेंगे।"),
 ("l03","N","पर वो दिन आता ही नहीं। कृष्ण ने अर्जुन को यही समझाया।",
  "But that day never comes. Krishna told Arjuna exactly this.",
  "narrator; context of Gita 18.48 (Krishna to Arjuna)",
  [["But that day","पर"],["never comes.","आता"],["Krishna told Arjuna","कृष्ण"],["exactly this.","यही"]],
  "[softly] पर वो दिन आता ही नहीं। कृष्ण ने अर्जुन को यही समझाया।"),
 ("l04","krishna","कुंतीपुत्र, जो काम स्वभाव से तुम्हारा है, उसमें कमी हो तब भी उसे मत छोड़ो।",
  "Son of Kunti, the work that is yours by nature, even with flaws, do not abandon it.",
  "Gita 18.48a (paraphrase)",
  [["Son of Kunti,","कुंतीपुत्र,"],["the work that is yours","जो"],["by nature,","स्वभाव"],["even with flaws,","उसमें"],["do not abandon it.","उसे"]],
  "[calm] कुंतीपुत्र, जो काम स्वभाव से तुम्हारा है, [warmly] उसमें कमी हो तब भी उसे मत छोड़ो।"),
 ("l05","krishna","हर शुरुआत कमी से ढकी होती है… जैसे आग धुएँ से।",
  "Every beginning is clouded by flaws… as fire by smoke.",
  "Gita 18.48b (paraphrase)",
  [["Every beginning","हर"],["is clouded by flaws…","कमी"],["as fire","जैसे"],["by smoke.","धुएँ"]],
  "[gentle laugh] हर शुरुआत कमी से ढकी होती है… [calm] जैसे आग धुएँ से।"),
 ("l06","N","धुआँ मतलब — शुरू में गलतियाँ होंगी, काम कच्चा लगेगा।",
  "Smoke means: at first there will be mistakes, the work will feel rough.",
  "narrator's plain reading of 18.48",
  [["Smoke means:","धुआँ"],["at first, mistakes.","शुरू"],["the work will feel rough.","काम"]],
  "[playful] धुआँ मतलब — शुरू में गलतियाँ होंगी, काम कच्चा लगेगा।"),
 ("l07","N","पर धुएँ के डर से जो आग ही नहीं जलाता… उसे रोशनी कभी नहीं मिलती।",
  "But whoever never lights the fire, afraid of the smoke… never gets the light.",
  "narrator's plain reading of 18.48",
  [["But whoever,","पर"],["afraid of the smoke,","धुएँ"],["never lights the fire…","आग"],["never gets the light.","उसे"]],
  "[determined] पर धुएँ के डर से जो आग ही नहीं जलाता… उसे रोशनी कभी नहीं मिलती।"),
 ("l08","N","तो आज जलाओ, कच्चा ही सही। अपना रास्ता शुरू करो… धुआँ छँटेगा, और आग दिखेगी।",
  "So light it today, rough as it is. Start on your own path… the smoke will clear, and the fire will show.",
  "narrator's plain reading of 18.48",
  [["So light it today,","तो"],["rough as it is.","कच्चा"],["Start on your own path…","अपना"],["the smoke will clear,","धुआँ"],["and the fire will show.","और"]],
  "[excited] तो आज जलाओ, कच्चा ही सही। [reassuring] अपना रास्ता शुरू करो… धुआँ छँटेगा, और आग दिखेगी।"),
 ("l09","N","गीता, अध्याय अठारह, श्लोक अड़तालीस। प्लान बाद में बनता रहेगा… पहले आग जलाओ।",
  "Gita, chapter eighteen, verse forty-eight. The plan can keep growing later… first, light the fire.",
  "verse card + loop line",
  [["​","गीता,"],["The plan can keep growing later…","प्लान"],["first, light the fire.","पहले"]],
  "[calm] गीता, अध्याय अठारह, श्लोक अड़तालीस। [warmly] प्लान बाद में बनता रहेगा… पहले आग जलाओ।"),
]
lines = []
for lid, who, text, en, src, cap, tts in L:
    tk = toks(text); c = []; p = 0
    for e, w in cap:
        i = tk.index(w, p); c.append([e, i]); p = i + 1
    lines.append({"id":lid,"who":who,"text":text,"en":en,"source":src,"cap":c,"tts":tts})
lines[-1]["verse_card"] = {"ref_en":"Bhagavad Gita 18.48",
  "sa":"सहजं कर्म कौन्तेय सदोषमपि न त्यजेत् ।\nसर्वारम्भा हि दोषेण धूमेनाग्निरिवावृताः ॥",
  "en":"Congenital duty, O son of Kunti, though defective, ought not to be abandoned. All undertakings indeed are clouded by defects as fire by smoke."}
s = {"id":"s009","fps":60,"word_aligned_captions":True,"title":"Still waiting for the perfect plan?",
     "caption_keywords":["perfect","plan","fire","smoke","flaws","start","today","light","rough","abandon"],"lines":lines,"sound":{"cues":[]}}
(EP/"script.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
for l in lines: print(l["id"], [x[1] for x in l["cap"]], len(toks(l["text"])))

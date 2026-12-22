"""cut the recorded take onto the 120 BPM grid on real word edges; studio-mic chain; word times for the captions; energy envelope for the picture"""
import json, numpy as np, soundfile as sf, subprocess
from scipy import signal
SR=48000; T=48.0
# (source in, source out, film time, level dB, [(word, source start)...])
PH=[(.45,2.72,0.0,-15.6,[("I'll",1.14),("start",1.50),("tomorrow",1.88)]),(2.92,5.42,2.31,-15.6,[("We",3.74),("both",4.02),("know",4.38),("that's",4.60),("a",4.87),("lie",4.95)]),
(5.70,6.54,5.0,-13.9,[("Now",5.75),("look",6.02)]),(6.87,7.78,6.2,-13.9,[("One",6.93),("paper",7.23)]),(7.98,9.36,7.36,-14.8,[("Fold",8.04),("it",8.42),("once",8.65),("a",8.93),("day",9.02)]),
(9.81,10.55,8.97,-14.8,[("Day",9.87),("one",10.13)]),(10.81,11.38,9.94,-15.6,[("Nothing",10.87)]),(11.65,12.33,10.46,-14.8,[("Day",11.71),("two",11.95)]),(12.63,13.24,11.37,-15.6,[("Nothing",12.69)]),(13.49,14.26,11.96,-14.8,[("Day",13.55),("three",13.80)]),
(14.52,16.38,12.90,-13.4,[("BRO!",14.57),("Nothing",15.14),("is",15.48),("happening!",15.60)]),(16.56,17.50,14.78,-15.0,[("Day",16.62),("seven",16.90)]),(17.68,18.48,15.68,-15.4,[("A",17.76),("book.",17.90)]),(18.56,19.28,16.50,-15.2,[("Wow.",18.64)]),
(19.48,21.44,17.50,-15.4,[("This",19.55),("is",19.92),("where",20.04),("everyone",20.27),("quits",20.70)]),(21.52,22.70,20.0,-12.6,[("DO",21.59),("NOT",21.79),("QUIT!",22.17)]),(22.88,23.66,21.48,-13.0,[("Day",22.95),("ten",23.21)]),(23.82,24.70,22.34,-13.0,[("A",23.88),("coffee",23.97),("cup",24.34)]),
(24.81,26.10,23.40,-13.2,[("Day",24.88),("fourteen",25.18)]),(26.20,27.44,24.62,-13.6,[("That's",26.27),("my",26.58),("FRIDGE?!",26.78)]),(27.54,28.37,25.94,-13.0,[("Day",27.61),("twenty",27.88)]),(28.375,29.56,26.80,-13.0,[("Bye",28.41),("bye,",28.71),("city!",28.98)]),
(29.60,30.88,27.98,-12.6,[("Day",29.67),("twenty",29.93),("seven",30.29)]),(30.94,32.64,29.22,-13.0,[("Higher",31.02),("than",31.34),("Mount",31.49),("EVEREST!",31.78)]),(32.72,33.66,30.96,-13.9,[("Day",32.79),("thirty",33.07)]),(33.84,34.72,31.92,-14.0,[("Whoa...",33.95)]),(34.83,36.14,32.84,-13.6,[("we're",34.91),("in",35.15),("SPACE",35.33)]),
(36.23,37.24,34.48,-14.6,[("Day",36.30),("forty",36.54),("one",36.87)]),(37.32,38.58,35.70,-14.8,[("Just",37.40),("past",37.69),("half",37.97),("way?!",38.19)]),(38.74,39.86,37.50,-18.6,[("One",38.80),("more",39.07),("day...",39.34)]),(39.965,40.645,39.49,-12.0,[("BOOM!",40.02)]),(40.645,41.80,40.20,-12.8,[("That's",40.68),("the",40.97),("MOON!",41.09)]),
(41.84,42.98,42.0,-13.6,[("Same",41.92),("paper.",42.37)]),(43.10,44.10,43.45,-13.6,[("Same",43.17),("YOU.",43.61)]),(44.33,45.50,44.90,-13.8,[("You",44.41),("just",44.54),("kept",44.79),("going.",45.04)]),(45.68,47.06,46.58,-14.6,[("So",45.76),("next",45.95),("time",46.19),("you",46.49),("say...",46.64)])]
if __name__=='__main__':
    subprocess.run("ffmpeg -v error -y -i voice.mp3 -ar 48000 -ac 1 /tmp/voice_raw.wav",shell=True)
    ch="highpass=f=68,afftdn=nr=8:nf=-52,equalizer=f=125:t=q:w=.9:g=3.2,equalizer=f=310:t=q:w=1.1:g=-2.6,equalizer=f=900:t=q:w=1.4:g=-1.2,equalizer=f=4200:t=q:w=1.1:g=3.0,highshelf=f=10500:g=3.6,deesser=i=.45:f=.42,acompressor=threshold=-24dB:ratio=3:attack=6:release=130:makeup=4,acompressor=threshold=-12dB:ratio=2:attack=1:release=60:makeup=1"
    subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/voice_raw.wav","-af",ch,"-c:a","pcm_f32le","/tmp/vo_wet.wav"],check=True); x,_=sf.read('/tmp/vo_wet.wav'); x=np.tanh(x*1.35)/1.18; o=np.zeros(int(T*SR)+SR); W=[]
    for a,b,t,lv,ws in PH:
        s=x[int(a*SR):int(b*SR)].copy(); n=int(.014*SR); m=int(.035*SR); s[:n]*=np.linspace(0,1,n)**2; s[-m:]*=np.linspace(1,0,m)**2; r=20*np.log10(np.sqrt((s[np.abs(s)>.02]**2).mean())+1e-9); s*=10**(np.clip(lv-r,-9,11)/20); i=int(t*SR); o[i:i+len(s)]+=s
        for j,(w,q) in enumerate(ws): W.append([round(q-a+t,3),round((ws[j+1][1] if j+1<len(ws) else b-.05)-a+t,3),w,j==0])
    y=o[:int(T*SR)]; sf.write('vo.wav',np.clip(y,-1,1).astype(np.float32),SR,subtype='FLOAT'); json.dump(W,open('words.json','w')); print(' '.join(f"{a:.2f}:{c}" for a,b,c,_ in W))
    n=SR//30; e=np.array([np.sqrt((y[i*n:(i+1)*n]**2).mean()) for i in range(int(T*30))]); e=np.clip(e/.17,0,1)**.7; e=signal.lfilter([.6,.4],[1],e); np.save('env.npy',e.astype(np.float32))

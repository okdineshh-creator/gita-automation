"""voice against music for every line (aim for 6 dB or more). run inside the episode folder after score.py"""
import numpy as np, soundfile as sf, json, cv2
from syn import *
Z=np.load('/tmp/stems.npz'); vo=Z['vo'].mean(1); mu=sum(Z[k] for k in ('drum','bass','mus','lead','sfx','amb')).mean(1)*.8; y,_=sf.read('mix.wav'); W=json.load(open('words.json'))
b=lambda x: lp(hp(x,350),4200); vb,mb=b(vo),b(mu); r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
P=[]; c=[W[0]]
for w in W[1:]:
    if w[3]: P.append(c); c=[]
    c.append(w)
P.append(c)
for p in P: i,j=int(p[0][0]*SR),int(p[-1][1]*SR); print('%5.2f %-34s voice/music %5.1f dB   mix %.1f'%(p[0][0],' '.join(w[2] for w in p)[:34],r(vb[i:j])-r(mb[i:j]),r(y[i:j].mean(1))))
print('short-term level each second:',' '.join('%.0f'%r(y[int(i*SR):int((i+1)*SR)].mean(1)) for i in range(48)))
print('stems rms by section'); 
for a,c in ((0,1.5),(1.5,5),(5,9),(9,13),(13,14.5),(14.5,17.5),(17.5,20),(20,21.5),(21.5,23.5),(23.5,24.5),(24.5,25.5),(26,28),(28,31),(31,34.5),(34.5,37.5),(37.5,39.5),(39.5,42),(42,46.5),(46.5,48)): i,j=int(a*SR),int(c*SR); print('%5.1f-%4.1f '%(a,c),' '.join('%s %.0f'%(k,r(Z[k][i:j].mean(1))) for k in ('drum','bass','mus','lead','sfx','amb','vo')))
f,t,S=signal.stft(y.mean(1),SR,nperseg=2048,noverlap=1024); S=20*np.log10(np.abs(S)+1e-7); fi=np.geomspace(30,18000,300); I=np.stack([np.interp(fi,f,S[:,k]) for k in range(0,S.shape[1],2)],1)[::-1]; I=np.clip((I+95)/75,0,1); I=cv2.applyColorMap((I*255).astype(np.uint8),cv2.COLORMAP_INFERNO); I=cv2.resize(I,(1920,300))
for k in range(0,48,2): cv2.line(I,(k*40,290),(k*40,300),(255,255,255),1); cv2.putText(I,str(k),(k*40+2,296),0,.35,(255,255,255),1)
cv2.imwrite('/tmp/spec.png',I)

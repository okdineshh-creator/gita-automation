"""Find the real word edges in a recorded take. python voice_map.py voice.mp3 map.png  -> prints speech blocks (s), draws an 8 s per row spectrogram with 0.5 s marks.
Cut voices on these silences. The word times from ElevenLabs can be 0.1 to 0.3 s late and will chop words."""
import sys,subprocess,numpy as np,cv2
from scipy import signal
SR=48000; v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); h=240; d=20*np.log10(np.sqrt((v[:len(v)//h*h].reshape(-1,h)**2).mean(1))+1e-6); on=d>-46; seg=[]; i=0
while i<len(on):
    if on[i]:
        j=i
        while j<len(on) and (on[j] or on[j:j+12].any()): j+=1
        seg.append((i*h/SR,j*h/SR)); i=j
    i+=1
print('length %.2f s, %d speech blocks:'%(len(v)/SR,len(seg)),' '.join('%.2f-%.2f'%s for s in seg)); I=[]
for a in np.arange(0,len(v)/SR,8.):
    f,t,S=signal.stft(np.pad(v,(0,SR*9))[int(a*SR):int((a+8)*SR)],SR,nperseg=1536,noverlap=1300); S=20*np.log10(np.abs(S)+1e-7); fi=np.geomspace(80,9000,170); J=np.stack([np.interp(fi,f,S[:,k]) for k in range(S.shape[1])],1)[::-1]; J=cv2.resize(cv2.applyColorMap((np.clip((J+85)/60,0,1)*255).astype(np.uint8),cv2.COLORMAP_INFERNO),(2000,170))
    for x in np.arange(a,a+8,.5): X=int((x-a)/8*2000); cv2.line(J,(X,160),(X,170),(255,255,255),1); cv2.putText(J,'%g'%x,(X+2,168),0,.36,(255,255,255),1)
    I.append(J)
cv2.imwrite(sys.argv[2],np.vstack(I))

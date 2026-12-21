"""render one slice of the film: chunk.py i n W H spp f0 f1 out.mp4"""
import sys,subprocess,time; i,n,W,H,S,f0,f1=map(int,sys.argv[1:8]); out=sys.argv[8]
from film import render,scene_at
F=[f for f in range(f0,f1) if scene_at(f/30)]; a,b=len(F)*i//n,len(F)*(i+1)//n; F=F[a:b]; T=time.time()
if F:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','13','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in F: t=time.time(); x=render(f/30,W,H,S); p.stdin.write(x.tobytes()); print('FRAME',f,round(time.time()-t,1),flush=True)
    p.stdin.close(); assert p.wait()==0
print('DONE',len(F),round(time.time()-T,1))

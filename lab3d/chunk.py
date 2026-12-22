"""render one slice of the film. chunk.py i n W H spp ranges - out.mp4   (ranges like 0-525,705-840). Every scene runs in its own fresh process."""
import sys,subprocess,time,os
CO=dict(S_Bed=6.2,S_Paper=7.4,S_Book=6.4,S_Field=3.4,S_Cup=6.2,S_Fridge=7.8,S_City=3.,S_Everest=2.9,S_Space=2.8,S_Half=2.7,S_Whisper=2.6,S_Boom=5.4,S_OnMoon=2.4,S_Loop=2.6)
SC=[('S_Bed',0,5),('S_Paper',5,14.5),('S_Book',14.5,17.5),('S_Field',17.5,21.5),('S_Cup',21.5,23.5),('S_Fridge',23.5,26),('S_City',26,28),('S_Everest',28,31),('S_Space',31,34.5),('S_Half',34.5,37.5),('S_Whisper',37.5,39.5),('S_Boom',39.5,42),('S_OnMoon',42,46.5),('S_Loop',46.5,48)]
name=lambda f:next(n for n,a,b in SC if a<=f/30<b-1e-6)
def seg(W,H,S,a,b,out):
    from film import render
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','12','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b+1): t=time.time(); p.stdin.write(render(f/30,W,H,S).tobytes()); print('FRAME',f,round(time.time()-t,1),flush=True)
    p.stdin.close(); assert p.wait()==0
def slice_(i,n,rg):
    F=[f for r in rg.split(',') for f in range(*map(int,r.split('-')))]; w=[CO[name(f)] for f in F]; tot=sum(w); acc=0; G=[]
    for f,q in zip(F,w):      # contiguous slices of equal cost, not equal length
        if int(min(n-1,acc*n/tot))==i: G.append(f)
        acc+=q
    B=[]
    for f in G:
        if B and f==B[-1][1]+1 and name(f)==name(B[-1][0]): B[-1][1]=f
        else: B.append([f,f])
    return B
if __name__=='__main__':
    if sys.argv[1]=='seg': seg(*map(int,sys.argv[2:7]),sys.argv[7]); sys.exit()
    i,n,W,H,S=map(int,sys.argv[1:6]); rg,out=sys.argv[6],sys.argv[8]; rg=rg if '-' in rg else f'{rg}-{sys.argv[7]}'; T=time.time(); L=[]; N=0
    for k,(a,b) in enumerate(slice_(i,n,rg)):
        o=f'{out[:-4]}_{k}.mp4'; r=subprocess.run([sys.executable,os.path.abspath(__file__),'seg',str(W),str(H),str(S),str(a),str(b),o]); assert r.returncode==0,(a,b); L.append(o); N+=b-a+1
    if L:
        open(out+'.txt','w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in L)); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',out+'.txt','-c','copy',out],check=True); [os.remove(o) for o in L+[out+'.txt']]
    print('DONE',N,round(time.time()-T,1))

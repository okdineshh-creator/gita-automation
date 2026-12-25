"""cloud: word times for a scene with several voices and real pauses. python scene_time.py EPISODE VO_FOLDER"""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); d=os.path.abspath(sys.argv[1]); C=json.load(open(d+'/cast.json'))
import make; make.TEMPO=float(os.environ.get('TEMPO','1.0')); make.PA.update({',':.30,'.':.52,'?':.62,'!':.45,'…':.80}); make.CAP=.45; make.TAIL=2.0
import re,numpy as np,soundfile as sf
def voice(d):
    title,S_=make.script(d); out=[]; W=[]; t=.35; gb=0; est=[]
    for cid,text,ws in S_:
        r=make.chunk(d,cid,ws,text)
        if r is None:
            est.append(cid); st=[]; x=0.
            for h,b,g in ws: st.append(x); x+=.18+.055*len(h)+make.PA.get(h[-1],0)
            y=np.zeros(int(x*make.SR),np.float32); en=[s+.3 for s in st]
        else:
            y,st,en=r; a=np.sqrt((y[abs(y)>.01]**2).mean()); y=(y*np.clip(.085/a,.4,2.6)).astype(np.float32)
        out.append((t,y)); W+=[dict(c=cid,i=i,w=h,r=b,g=gb+g,t0=round(t+st[i],3),t1=round(t+en[i],3)) for i,(h,b,g) in enumerate(ws)]; gb+=ws[-1][2]+1; t+=len(y)/make.SR+C[cid]['pause']
    dur=t+make.TAIL-.6; v=np.zeros(int(dur*make.SR),np.float32)
    for a,y in out: i=int(a*make.SR); n=min(len(y),len(v)-i); v[i:i+n]+=y[:n]
    v=np.tanh(v*1.1)/1.1; h=make.SR//50; m=len(v)//h; e=np.sqrt((v[:m*h].reshape(m,h)**2).mean(1)); e=np.clip(e/(np.percentile(e[e>1e-4],92) if (e>1e-4).any() else 1),0,1); e=np.convolve(e,[.25,.5,.25],'same'); sf.write(d+'/voice.wav',v,make.SR); json.dump(dict(dur=round(dur,3),ef=50,env=[round(float(x),3) for x in e],words=W),open(d+'/timeline.json','w'),ensure_ascii=False); print('length',round(dur,1),'s; guessed',est or 'none')
make.voice=voice
if __name__=='__main__':
    if len(sys.argv)>2: sys.argv=[sys.argv[0],d,sys.argv[2]]; exec(compile(open(H+'/voice_cloud.py').read(),'vc','exec'))
    else: voice(d)

"""MAKE one episode. Folder layout:  episodes/ep02/script.txt , vo/c1.wav c2.wav ... , shots.py
  python make.py EP words            checks script.txt (Hindi words and caption words must match one to one)
  python make.py EP split REC.wav    cuts one long recording into vo/c1.wav, c2.wav ... at the longest silences
  python make.py EP voice            vo/*.wav -> voice.wav + timeline.json (word times); no recording yet = guessed times
  python make.py EP sound            music and effects -> mix.wav
  python make.py EP film [--jobs n]  draws, joins, checks -> EP/final.mp4 and EP/check.jpg
script.txt:   title: ...    then for every chunk:  [c1]  /  one line of Hindi  /  one line of captions, | starts a new caption line
Pauses follow the punctuation of the Hindi: , short   । ? ! normal   … long"""
import sys,os,json,re,subprocess,numpy as np
H_=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(H_); SR=48000; PA={',':.17,'।':.30,'?':.34,'!':.28,'…':.46}; CAP=.30; TEMPO=float(os.environ.get('TEMPO','1.04')); GAPS=.38; TAIL=1.0
def script(d):
    C=[]; title=''; cur=None
    for l in open(d+'/script.txt'):
        l=l.strip()
        if l.lower().startswith('title:'): title=l[6:].strip()
        elif re.fullmatch(r'\[c\d+\]',l): cur=dict(id=l[1:-1],rows=[]); C.append(cur)
        elif l and cur is not None and not l.startswith('#'): cur['rows'].append(l)
    out=[]
    for c in C:
        assert len(c['rows'])==2,(c['id'],'needs exactly two lines: Hindi, captions'); h=c['rows'][0].split(); r=[(w,g) for g,l in enumerate(c['rows'][1].split('|')) for w in l.split()]
        assert len(h)==len(r),(c['id'],f'{len(h)} Hindi words but {len(r)} caption words',list(zip(h,[x[0] for x in r]))[-6:]); out.append((c['id'],c['rows'][0],[(a,b,g) for a,(b,g) in zip(h,r)]))
    return title,out
def rd(p): import soundfile as sf; a,s=sf.read(p,dtype='float32'); a=a if a.ndim==1 else a.mean(1); return a if s==SR else np.interp(np.arange(int(len(a)*SR/s))*s/SR,np.arange(len(a)),a).astype('float32')
def sil(a,h=.01,thr=-36,mn=.10):
    n=int(SR*h); m=len(a)//n; e=20*np.log10(np.sqrt((a[:m*n].reshape(m,n)**2).mean(1))+1e-9); act=e>np.percentile(e,97)+thr+4; act=np.convolve(act,np.ones(3),'same')>0; g=[]; s=None
    for i,v in enumerate(list(act)+[True]):
        if not v and s is None: s=i
        elif v and s is not None:
            if (i-s)*h>=mn or s==0 or i==m: g.append((s*h,i*h))
            s=None
    return g
_M=None
def align(wav,text):
    """exact word times: whisper's attention run on the TRUE text"""
    global _M
    from faster_whisper import WhisperModel; from faster_whisper.tokenizer import Tokenizer; import faster_whisper.audio as fa
    if _M is None: p=ROOT+'/models/wturbo'; _M=WhisperModel(p if os.path.exists(p) else 'large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=int(os.environ.get('THREADS','4')),download_root=ROOT+'/models')
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); f=_M.feature_extractor(a); n=f.shape[-1]; enc=_M.encode(fa.pad_or_trim(f[:,:3000])); tk=Tokenizer(_M.hf_tokenizer,_M.model.is_multilingual,task='transcribe',language='hi'); al=_M.find_alignment(tk,[tk.encode(' '+text)],enc,min(n,3000)); al=al[0] if al and isinstance(al[0],list) else al; W=[]
    for w in al:
        if w['word'].startswith(' ') or not W: W.append([w['word'].strip(),float(w['start']),float(w['end'])])
        else: W[-1][0]+=w['word']; W[-1][2]=float(w['end'])
    return [w for w in W if w[0].strip()]
def tempo(a,k): return a if abs(k-1)<.004 else np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={k}','-f','f32le','-'],input=a.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32)
def chunk(d,cid,ws,text):
    p=f'{d}/vo/{cid}.wav'
    if not os.path.exists(p): return None
    a=rd(p); cp=p[:-4]+'.align.json'
    if os.path.exists(cp) and os.path.getmtime(cp)>os.path.getmtime(p): W=json.load(open(cp))
    else: W=align(p,text); json.dump(W,open(cp,'w'),ensure_ascii=False)
    if len(W)!=len(ws): raise SystemExit(f'{cid}: the recording does not match the text ({len(W)} words found, {len(ws)} written). Fix the text or record {cid} again.')
    st=[w[1] for w in W]; en=[w[2] for w in W]; D=len(a)/SR; G=sil(a); lead=G[0][1] if G and G[0][0]==0 else 0.; tail=G[-1][0] if G and G[-1][1]>=D-.03 else D; inner=[(x,y) for x,y in G if x>0 and y<D-.03 and y-x>=.10]; st[0]=max(lead,0); before={}
    for x,y in inner:
        i=min(range(1,len(st)),key=lambda k:abs(st[k]-y)+(0 if st[k]<=y+.05 else .25)) if len(st)>1 else 0
        if i and abs(st[i]-y)<.75 and i not in before: st[i]=y; en[i-1]=x; before[i]=(x,y)
    for i in range(1,len(st)): st[i]=max(st[i],st[i-1]+.04); en[i-1]=min(max(en[i-1],st[i-1]+.05),st[i])
    en[-1]=tail; segs=[]; cur=max(0,lead-.03)
    for i,(x,y) in sorted(before.items(),key=lambda q:q[1]): pu=PA.get(ws[i-1][0][-1]); L=y-x; new=min(L,CAP) if pu is None else pu; segs.append((cur,x+.02,new-.05)); cur=y-.03
    segs.append((cur,min(D,tail+.05),0.)); out=[]; mp=[]; pos=0
    for s,e,g in segs: q=a[int(s*SR):int(e*SR)].copy(); f=min(len(q)//2,int(.008*SR)); q[:f]*=np.linspace(0,1,f); q[-f:]*=np.linspace(1,0,f); mp.append((s,e,pos/SR)); out+=[q,np.zeros(int(max(0,g)*SR),np.float32)]; pos+=len(q)+int(max(0,g)*SR)
    def T(t):
        for s,e,p0 in mp:
            if t<s: return p0
            if t<=e: return p0+t-s
        return mp[-1][2]+mp[-1][1]-mp[-1][0]
    return tempo(np.concatenate(out),TEMPO),[T(v)/TEMPO for v in st],[T(v)/TEMPO for v in en]
def voice(d):
    import soundfile as sf; title,C=script(d); out=[]; W=[]; t=.05; gb=0; est=[]
    for cid,text,ws in C:
        t+=GAPS if W else 0; r=chunk(d,cid,ws,text)
        if r is None:
            est.append(cid); st=[]; x=0.
            for h,b,g in ws: st.append(x); x+=.15+.045*len(h)+PA.get(h[-1],0)
            y=np.zeros(int(x*SR),np.float32); en=[s+.3 for s in st]
        else: y,st,en=r
        out.append((t,y)); W+=[dict(c=cid,i=i,w=h,r=b,g=gb+g,t0=round(t+st[i],3),t1=round(t+en[i],3)) for i,(h,b,g) in enumerate(ws)]; gb+=ws[-1][2]+1; t+=len(y)/SR
    dur=t+TAIL; v=np.zeros(int(dur*SR),np.float32)
    for a,y in out: i=int(a*SR); n=min(len(y),len(v)-i); v[i:i+n]+=y[:n]
    h=SR//50; m=len(v)//h; e=np.sqrt((v[:m*h].reshape(m,h)**2).mean(1)); e=np.clip(e/(np.percentile(e[e>1e-4],92) if (e>1e-4).any() else 1),0,1); e=np.convolve(e,[.25,.5,.25],'same'); sf.write(d+'/voice.wav',v,SR); json.dump(dict(dur=round(dur,3),ef=50,env=[round(float(x),3) for x in e],words=W),open(d+'/timeline.json','w'),ensure_ascii=False); print('length',round(dur,1),'s; guessed chunks:',est or 'none')
    for cid,_,ws in C: q=[w for w in W if w['c']==cid]; print(cid,' '.join(f"{w['i']}:{w['r']}@{w['t0']:.1f}" for w in q))
def split(d,rec):
    import soundfile as sf; _,C=script(d); a=rd(rec); G=[g for g in sil(a,mn=.3) if g[0]>0 and g[1]<len(a)/SR-.05]; G=sorted(sorted(G,key=lambda g:g[0]-g[1])[:len(C)-1]); cut=[0]+[(x+y)/2 for x,y in G]+[len(a)/SR]; os.makedirs(d+'/vo',exist_ok=True); assert len(cut)==len(C)+1,'not enough pauses: leave two silent seconds between the parts'
    for c,x,y in zip(C,cut,cut[1:]): sf.write(f'{d}/vo/{c[0]}.wav',a[int(x*SR):int(y*SR)],SR); print(c[0],round(y-x,1),'s')
def film(d,av):
    py=sys.executable; subprocess.check_call([py,d+'/shots.py','film']+av); T=json.load(open(d+'/timeline.json')); subprocess.check_call(['ffmpeg','-nostats','-v','error','-y','-i',d+'/silent.mp4','-i',d+'/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v','14M','-maxrate','22M','-bufsize','28M','-pix_fmt','yuv420p','-g','60','-c:a','aac','-b:a','320k','-movflags','+faststart','-t',str(T['dur']-.03),d+'/final.mp4'])
    n=20; subprocess.check_call(['ffmpeg','-nostats','-v','error','-y','-i',d+'/final.mp4','-vf',f"fps={n/T['dur']:.4f},scale=216:-2,tile=10x2",'-frames:v','1',d+'/check.jpg']); print('DONE',d+'/final.mp4',round(os.path.getsize(d+'/final.mp4')/1e6),'MB. Look at',d+'/check.jpg')
if __name__=='__main__':
    d=os.path.abspath(sys.argv[1]); c=sys.argv[2]
    if c=='words': t,C=script(d); print(t,'|',sum(len(w) for _,_,w in C),'words, about',round(sum(len(w) for _,_,w in C)/2.35),'s')
    elif c=='voice': voice(d)
    elif c=='split': split(d,sys.argv[3])
    elif c=='sound': subprocess.check_call([sys.executable,H_+'/autoscore.py',d])
    elif c=='film': film(d,sys.argv[3:])

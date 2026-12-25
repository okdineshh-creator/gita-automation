"""AUTOSCORE: writes the music and sound effects of an episode by itself, from its shot list (cues.json) and word times.
   python autoscore.py EPISODE_FOLDER   -> mix.wav (voice + music + effects, -14 LUFS). Nothing is sampled: every sound is made here."""
import sys,os,json,subprocess,re; HERE_A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE_A)
from syn import *; import soundfile as sf
DIR=os.path.abspath(sys.argv[1]); TL=json.load(open(DIR+'/timeline.json')); CU=json.load(open(DIR+'/cues.json')); DUR=TL['dur']; X=int((DUR+7)*SR)
KS=('drum','bass','mus','lead','sfx','amb'); D={k:np.zeros((X,2)) for k in KS}; H={k:np.zeros((X,2)) for k in KS}; R_={k:np.zeros((X,2)) for k in KS}; DL=np.zeros((X,2)); KT=[]
def put(b,y,t,g=1.,pan=0.,hall=0.,room=0.,dly=0.):
    y=np.asarray(y,float)
    if y.ndim==1: a=(pan+1)*.785398; y=np.stack([y*np.cos(a),y*np.sin(a)],1)*1.25
    elif pan: y=y*np.array([1-max(0,pan),1+min(0,pan)])
    i=int(round(t*SR))
    if i<0: y=y[-i:]; i=0
    y=y[:X-i]*g; D[b][i:i+len(y)]+=y
    if hall: H[b][i:i+len(y)]+=y*hall
    if room: R_[b][i:i+len(y)]+=y*room
    if dly: DL[i:i+len(y)]+=y*dly
def end(b,y,t,**k): put(b,y,t-len(y)/SR,**k)
def kk(t,v=1.): put('drum',kick(v),t,.80); KT.append((t,v))
def slam(t,g=1.,hall=.15): put('sfx',boom(1.,2.6,41),t,.80*g,0,hall); put('drum',taiko(1.),t,.85*g,0,.3); put('sfx',crash(1.),t,.34*g,0,.2)
def fwoosh(t,g=1.,pan=0.,d=.7): put('sfx',whoosh(d,180,1500,.22,1.,pan-.2,pan+.2,.8),t-.05,.50*g,0,.1); put('sfx',lp(noise(int(d*1.6*SR)),700)*np.exp(-tt(d*1.6)*3.2),t,.22*g,pan,.1)
def clank(t,g=1.,pan=0.,f=1450): put('sfx',clink(1.,f),t,.55*g,pan,.15,.2); put('sfx',clink(.8,f*1.37),t+.012,.35*g,-pan,.15,.2); put('sfx',thud(.8,120),t,.40*g,pan)
def fire(t0,t1,g=1.,pan=0.):
    d=t1-t0; n=int(d*SR); t=np.arange(n)/SR; cr=np.zeros(n); k=rng.integers(0,n,int(26*d)); cr[k]=rng.standard_normal(len(k))*rng.random(len(k))*3; y=lp(noise(n),420)*.55*(1+.4*np.sin(t*7.3))+bp(cr,2600,.7)*5.5+hp(bp(noise(n),1200,.6),500)*.10; put('amb',np.tanh(y)*adsr(d,min(.25,d/3),r=min(.4,d/3)),t0,.42*g,pan,.05,.1)
def drone(t0,t1,ms,g=.4,fc=420,a=.6): d=t1-t0; put('mus',pad(ms,d,min(a,d/3),min(.7,d/3),fc),t0,g,0,.25)
def tanpura(t0,t1,root=50,g=.20):
    t=t0; i=0
    while t<t1: put('mus',pluck((root+7,root+12,root+12,root)[i%4],2.6,.34,1.5,jaw=1.),t,g,(-.3,.1,.3,-.1)[i%4],.30); t+=.62; i+=1
TB={'keh':('ge','','na','ti','na','','ge','na'),'run':('ge','ti','na','ti','ge','na','ti','na')}
def tab(t0,t1,st,pat='keh',g=.40):
    t=t0; i=0
    while t<t1-1e-6:
        k=TB[pat][i%8]
        if k: put('drum',tabla(k,.9 if i%8==0 else .7),t,g,-.15 if k=='ge' else .25,.05,.16)
        t+=st; i+=1
def riff(t0,t1,st,ms,kind='san',g=.42,hall=.18,dly=.14,oct_=0):
    t=t0; i=0
    while t<t1-1e-6:
        m=ms[i%len(ms)]
        if m is not None: m+=oct_; ac=1.12 if i%4==0 else .88; y=santoor(m,1.1) if kind=='san' else sitar(m,.8,-1 if i%8==0 else 0) if kind=='sit' else bell(m,1.6) if kind=='bel' else pluck(m,.45,.30,.25); put('lead' if kind!='piz' else 'mus',y,t,g*ac,.22 if i%2 else -.12,hall,.05,dly)
        t+=st; i+=1
def dholrun(t0,t1,st,g=.42,v0=.75,acc=(0,3,6)):
    t=t0; i=0
    while t<t1-1e-6: lo=i%8 in acc; put('drum',dhol(v0*(1.15 if lo else .75),lo),t,g,-.22 if lo else .3,.05,.14); t+=st; i+=1
def bassrun(t0,t1,st,ms,g=.5):
    t=t0; i=0
    while t<t1-1e-6:
        if ms[i%len(ms)] is not None: put('bass',b808(ms[i%len(ms)],st*1.7,1.,2.6),t,g)
        t+=st; i+=1
GOLD=(74,78,81,83,81,78,74,69)
# ---------------------------------------------------------------- moods -> music
KIND=dict(heaven='gold',gold='gold',palace='gold',war='war',red='war',dusk='war',run='run',chase='run',day='run',cave='dark',blue='dark',dark='dark',night='night',city='night',room='night',sea='calm',kailash='calm',forest='calm',mathura='calm',green='calm',calm='calm',cosmos='holy',violet='holy',holy='holy',sad='sad',none='none')
ST=.2586/2
def seg(k,a,b):
    d=b-a
    if d<.3 or k=='none': return
    if k=='gold': riff(a,b,ST*2,GOLD,'san',.42); riff(a,b,ST*4,(62,69,66,69),'sit',.24); tab(a,b,ST*2,'keh',.38); put('mus',pad([50,57,62,66],d,.05,.3,1500),a,.24,0,.2); bassrun(a,b,ST*8,(38,45),.34)
    elif k=='war':
        st=.1172; dholrun(a,b,st,.44,.9,(0,3,6)); drone(a,b,[26,38,45],.46,440,.3); t=a; i=0
        while t<b-.05: put('mus',strings((50,51,50,53,50,51,48,51)[i%8],.15,1.,2300),t,.22*(1.2 if i%4==0 else .85),0,.16,.05); t+=st*1.25; i+=1
        t=a
        while t<b-.1: put('drum',taiko(.9,56),t,.45,0,.25); t+=st*8
    elif k=='run':
        s_=.0987; dholrun(a,b,s_,.40,.85,(0,3,6)); tab(a,b,s_,'run',.28); riff(a,b,s_*2,(62,65,67,69,67,65,62,60,62,62,69,72,69,67,65,64),'sit',.32,.1,.1); bassrun(a,b,s_*4,(38,38,41,36),.50); t=a
        while t<b-.05: kk(t,.85); t+=s_*4
    elif k=='dark':
        drone(a,b,[26,38,39],.46,330,.5); put('amb',wind(d,1.,220,.3),a,.42); t=a+.2
        while t<b-.6: put('drum',lp(heart(.9),160),t,.62); t+=1.12
        for q in np.arange(a+.6,b-.3,1.7): m=float(rng.integers(86,92)); put('sfx',bloop(.8,float(mf(m))*.6,float(mf(m))*1.1),q,.14,rng.uniform(-.7,.7),1.2,0,.3)
    elif k=='night': put('amb',crickets(d)*adsr(d,min(.4,d/3),r=min(.5,d/3))[:,None],a,.36); put('mus',pad([50,57,62,66,69],d,min(.8,d/3),min(.9,d/3),1200),a,.36,0,.4); [put('lead',bell((86,81,78,74,81)[i%5],2.2),q,.20,.3*np.sin(i*2),.6,0,.25) for i,q in enumerate(np.arange(a+.1,b-.3,ST*8))]
    elif k=='calm': tanpura(a,b,50,.22); put('mus',pad([50,57,62,66],d,min(.6,d/3),min(.8,d/3),1300),a,.32,0,.4); riff(a,b,ST*4,(74,None,78,81,None,78,76,None),'san',.26,.35,.2)
    elif k=='holy': tanpura(a,b,50,.24); put('mus',pad([50,57,62,66,69],d,min(.3,d/3),min(.8,d/3),1500),a,.36,0,.45); put('mus',choir([50,57,62,66],d,min(.7,d/3),min(.7,d/3),1.,1),a,.20,0,.6); put('sfx',glitter(min(2.4,d),1.,92,110,26,(0,2,4,7,9,11)),a,.40,0,.6); (put('lead',flute([(a+.05,74,.36),(a+.42,78,.30),(a+.74,81,1.05),(a+1.95,83,.26),(a+2.22,81,.9)],1.),a+.05,.34,.05,.55,0,.22) if d>3.2 else None)
    elif k=='sad': tanpura(a,b,50,.18); put('mus',pad([50,53,57,62],d,min(.8,d/3),min(1.,d/3),1100),a,.38,0,.5); (put('lead',flute([(a+.2,69,.7),(a+1.0,65,.6),(a+1.7,64,.5),(a+2.3,62,1.4)],.9),a+.2,.32,-.1,.7,0,.2) if d>3.8 else None)
S_=[]; 
for q in CU:
    k=KIND.get(q.get('mood') or 'gold','gold'); 
    if S_ and S_[-1][0]==k: S_[-1][2]=min(q['b'],DUR)
    else: S_.append([k,max(0,q['a']),min(q['b'],DUR)])
for i,(k,a,b) in enumerate(S_):
    seg(k,a,b-(.10 if i+1<len(S_) else .5))
    if i: put('sfx',crash(.5,1.4),a,.18,0,.2); end('sfx',suck(.30),a,g=.30); (end('sfx',riser(.7,.8,50,74),a,g=.20) if k in('war','run','gold') else None)
put('sfx',boom(.5,1.4,50),0,.40); put('sfx',clink(1.,2100),.02,.35,-.3,.3)
for i,q in enumerate(CU):
    if i and q['b']-q['a']>.7: put('sfx',whoosh(.42,300,2400,.55,1.,-.7 if i%2 else .7,.7 if i%2 else -.7),q['a']-.22,.24)
    if q.get('hit'):
        k=KIND.get(q.get('mood') or 'gold','gold')
        if k in('war','run','dark'): slam(q['hit'],.75); end('sfx',riser(.8,.9,44,68),q['hit']-.03,g=.22)
        else: put('drum',taiko(.9),q['hit'],.6,0,.3); put('sfx',bell(74,2.4),q['hit'],.32,0,.6); put('sfx',glitter(1.,1.,92,108,18,(0,2,4,7,9,11)),q['hit'],.40,0,.5)
if os.path.exists(DIR+'/extra.py'): exec(open(DIR+'/extra.py').read())      # optional: more sounds for this episode, same functions
import numba as nb
if 1:
    vo,_=sf.read(DIR+'/voice.wav'); vo=np.concatenate([vo,np.zeros(X-len(vo))]) if len(vo)<X else vo[:X]; a=np.sqrt(signal.fftconvolve(vo**2,np.ones(1200)/1200,'same').clip(0))
    @nb.njit
    def fol(x,at,re):
        y=np.empty_like(x); s=0.
        for i in range(len(x)): c=at if x[i]>s else re; s+=c*(x[i]-s); y[i]=s
        return y
    e=np.clip(a/(np.percentile(a[a>.01],85)*.75),0,1)**.6; e=np.roll(e,-1400); e=fol(e,1/(.018*SR),1/(.22*SR)); kd=np.zeros(X)
    for t,v in KT: i=int(t*SR); n=int(.30*SR); u=np.arange(n)/SR; m=min(n,X-i); kd[i:i+m]=np.maximum(kd[i:i+m],(v*np.minimum(1,u/.004)*np.exp(-np.maximum(0,u-.03)/.075))[:m])
    Rm=mkir(.45,.004,7000,seed=4); Hl=mkir(2.4,.022,8500,seed=5)
    DUCK=dict(drum=.50,bass=.36,mus=.66,lead=.66,sfx=.50,amb=.55); SC=dict(drum=0,bass=.5,mus=.35,lead=.15,sfx=.05,amb=.1); GN=dict(drum=.72,bass=.70,mus=.92,lead=.86,sfx=.82,amb=.9)
    dd=np.zeros((X,2))
    for k,(dt,fb,pn) in enumerate(((.375,.42,-1),(.75,.28,1),(1.125,.16,-1))): i=int(dt*SR); q=lp(DL[:X-i],3800-500*k)*fb; dd[i:]+=q*np.array([1.25 if pn<0 else .45,1.25 if pn>0 else .45])
    D['lead']+=hp(dd,300); mus=np.zeros((X,2)); ST={}
    for k in KS:
        y=D[k]+conv(H[k],Hl)*.60+conv(R_[k],Rm)*.75; g=(1-DUCK[k]*e)*(1-SC[k]*kd); y=y*g[:,None]*GN[k]
        m=bp(y,2300 if k in('mus','lead') else 1500,.55); y=y-m*((.55 if k in('mus','lead') else .42)*e)[:,None]      # leave room for the voice
        ST[k]=y; mus+=y
    v=hp(vo,75); v=v+bp(v,3600,.8)*.16-bp(v,320,.9)*.10; lv=20*np.log10(np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'))+1e-6); gr=np.where(lv>-22,-(lv+22)*(1-1/2.6),0); v=v*10**(fol(-gr,1/(.006*SR),1/(.12*SR))*-1/20); v*=.17/np.sqrt((v[np.abs(v)>.01]**2).mean()); V=np.stack([v,v],1)+conv(np.stack([v,np.roll(v,300)],1),Rm)*.05
    y=V*1.16+mus*float(os.environ.get('MG','.56')); y=hp(y,28)
    def lim(x,c=.84,la=.004,rl=.09):
        p=np.abs(x).max(1); n=int(la*SR); from_=signal.lfilter; w=np.lib.stride_tricks.sliding_window_view(np.concatenate([p,np.zeros(n)]),n+1).max(1); g=np.minimum(1,c/np.maximum(w,1e-6)); g=1-fol(1-g,1/(.0012*SR),1/(rl*SR)); return x*g[:,None]
    y=lim(y*float(os.environ.get('DR','.94'))); y=y[:int(DUR*SR)]; f=int(.012*SR); y[-f:]*=np.linspace(1,.0,f)[:,None]; sf.write(DIR+'/mix.wav',y.astype(np.float32),SR,subtype='PCM_24')
    b=lambda x: lp(hp(x,350),4200); vb,mb=b(V.mean(1)*1.16),b(mus.mean(1)*.56); r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); ws=TL['words']; G={}
    for w in ws: G.setdefault(w['g'],[]).append(w)
    low=[]
    for g_,q in G.items(): i,j=int(q[0]['t0']*SR),int(q[-1]['t1']*SR); s_=r(vb[i:j])-r(mb[i:j]); low.append((round(s_,1),round(q[0]['t0'],1),' '.join(w['r'] for w in q)))
    print('voice over music, weakest lines:',sorted(low)[:14]); print('median',np.median([l[0] for l in low]))

    e_=subprocess.run(['ffmpeg','-nostats','-i',DIR+'/mix.wav','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; print('loudness',re.findall(r'I:\s+(-?[\d.]+) LUFS',e_)[-1],'LUFS, peak',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e_)[-1])

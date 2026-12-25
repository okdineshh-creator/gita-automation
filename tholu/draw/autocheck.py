"""AUTOCHECK: finds puppet mistakes by itself, no pictures looked at. python autocheck.py EPISODE [final.mp4]
From the real joints of every puppet it reports: a hand or weapon over a face, a weapon through its own body, elbows and heads bent too far,
faces cut by the frame or under a caption or name plate, puppets standing in each other, weapons cut off, sudden jumps. For a finished film also: black, frozen, flashes, sound level."""
import sys,os,math,re,subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); d=os.path.abspath(sys.argv[1]); f=d+'/shots.py'
import film as _f, extra as X, kit as K, skia as S; from cast import Actor,Modern
LOG=[]; NOW=[0.,0]
def rot(x,y,a): a=math.radians(a); return x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)
def spy(c,cam,Z,A,x,y,sc=1.,p=None,**kw):
    if NOW[1]<0: return
    q={**Actor.BASE,**(p or {})}; k=cam.k(Z)*sc*A.scale; px,py=cam.to(x,y,Z); fl=1 if q['flip']>=0 else -1
    W=lambda u,v:(px+fl*u*k,py+v*k)
    def arm(sx,u,fa,ha): e=rot(0,150,-u); h=rot(0,136,-(u+fa)); g=rot(0,42,-(u+fa+ha)); pts=[(sx,-292),(sx+e[0],-292+e[1]),(sx+e[0]+h[0],-292+e[1]+h[1]),(sx+e[0]+h[0]+g[0],-292+e[1]+h[1]+g[1])]; return [W(*rot(a,b,q['lean'])) for a,b in pts]
    bw=.94 if isinstance(A,Modern) else dict(lean=1.,hero=1.1,brute=1.34,woman=.84,child=.8)[A.build]; hc=rot(24,-128,q['head']); hc=rot(2+hc[0],-330+hc[1],q['lean']); LOG.append(dict(t=NOW[0],shot=NOW[1],who=A.head,A=A,k=k,flip=q['flip'],q=q,head=W(*hc),hr=104*k,body=W(*rot(0,-160,q['lean'])),near=arm(98*bw,q['ua1'],q['fa1'],q['ha1']),far=arm(-98*bw,q['ua2'],q['fa2'],q['ha2']),prop=SPR.get('p')))
SPR={}
_h=X._hold0
def hspy(p,k,spr,sc=1.,tilt=0.,dy=14): SPR['p']=(spr,sc,tilt,dy); return _h(p,k,spr,sc,tilt,dy)
for m in list(sys.modules.values()):
    if getattr(m,'shot_actor',None) is _f.shot_actor and m is not _f: m.shot_actor=spy
X._hold0=hspy; X.hold=hspy
if os.environ.get('SELFTEST'): K.PROP['sword']=lambda:(X.sp_sword(),1.05,'grip'); X.grip=lambda p,spr,ps:hspy(p,1,spr,ps,80,20)
SRC=open(f).read(); SRC=SRC+('def scene' if 'scene(' in SRC else ''); g={'__file__':f,'__name__':'z'}; exec(compile(re.sub(r'(soft_cuts|smooth)\(E\); ?E\.go\(\)','',open(f).read()),f,'exec'),g); E=g['E']; T=E.T
for m in (g,): m['shot_actor']=spy
B={}
def bad(kind,s,t,msg): B.setdefault((s,kind,msg),[]).append(t)
nd=S.NoDrawCanvas(1080,1920) if hasattr(S,'NoDrawCanvas') else S.Surface(108,192).getCanvas()
def seg_pt(a,b,c): L=(b[0]-a[0])**2+(b[1]-a[1])**2; u=max(0,min(1,((c[0]-a[0])*(b[0]-a[0])+(c[1]-a[1])*(b[1]-a[1]))/(L or 1))); return math.hypot(a[0]+u*(b[0]-a[0])-c[0],a[1]+u*(b[1]-a[1])-c[1])
prev={}
for i,(a,b,fn) in enumerate(E.SHOTS):
    b=min(b,E.D); n=max(6,int((b-a)*10)); NOW[1]=i
    for j in range(n):
        t=a+(b-a)*(j+.5)/n; NOW[0]=t; LOG.clear(); SPR.clear(); 
        try: fn(nd,K.Cam(1080,1920),t,t-a,(t-a)/(b-a))
        except TypeError: fn(nd,_f.Cam(1080,1920),t,t-a,(t-a)/(b-a))
        P=[dict(q) for q in LOG]; cap=any(w['t0']-.04<=t<=w['t1']+.5 for w in T.w)
        for m,q in enumerate(P):
            me=q['who']; hx,hy=q['head']; r=q['hr']
            if abs(q['flip'])<.5: continue
            if hx-r*.8<0 or hx+r*.8>1080 or hy-r<0: bad('FACE CUT BY FRAME',i,t,me)
            if cap and hy+r*.55>1500-86 and hy-r*.6<1525: bad('FACE UNDER CAPTION',i,t,me)
            for w0,w1,txt,tx,ty,tz,*_ in E.TAGS:
                if w0<=t<w1 and abs(ty-hy)<r*.7+tz*.6: bad('NAME PLATE ON FACE',i,t,me)
            for nm,arm in(('near',q['near']),('far',q['far'])):
                if nm=='near' and math.hypot(arm[3][0]-hx,(arm[3][1]-hy)*.85)<r*.62: bad('OWN HAND OVER FACE',i,t,me)
            u,fa=q['q']['ua1'],q['q']['fa1']; u2,fa2=q['q']['ua2'],q['q']['fa2']
            for nm,v in(('near elbow',fa),('far elbow',fa2)):
                if v<-34 or v>150: bad('ELBOW BENT WRONG',i,t,f'{me} {nm} {v:.0f}')
            if not -26<q['q']['head']<24: bad('HEAD BENT TOO FAR',i,t,f"{me} {q['q']['head']:.0f}")
            for o in P[:m]+P[m+1:]:
                if o is q: continue
                for nm in('near','far'):
                    if nm=='far' and m<P.index(o): continue
                    if math.hypot(q[nm][3][0]-o['head'][0],q[nm][3][1]-o['head'][1])<o['hr']*.95: bad("HAND ON SOMEONE'S FACE",i,t,f"{me} on {o['who']}")
                if m<P.index(o) and math.hypot(q['body'][0]-o['body'][0],q['body'][1]-o['body'][1])<150*max(q['k'],o['k']): bad('STANDING IN EACH OTHER',i,t,f"{me} and {o['who']}")
            if q['prop'] and q['q'].get('prop1') and q['q'].get('hand1')=='fist':
                spr,ps,tl,dy=q['prop']; rc=spr.r; fl=1 if q['flip']>=0 else -1; h=q['near'][2]
                e0,e1=[(h[0]+fl*rot(0,yy*ps,tl)[0]*q['k'],h[1]+rot(0,yy*ps,tl)[1]*q['k']) for yy in(rc.top()+20,rc.bottom()-20)]
                for o in P:
                    if seg_pt(e0,e1,o['head'])<o['hr']*.62: bad('WEAPON OVER FACE',i,t,f"{me}'s over {o['who']}")
                if seg_pt(e0,e1,q['body'])<34*q['k']: bad('WEAPON THROUGH OWN BODY',i,t,me)
                kk=q['k']; 
                if (h[1]-min(e0[1],e1[1]))+(q['body'][1]+160*kk-h[1])>(1236 if 'def scene' in SRC and 'scene(' in SRC else 876)*kk: bad('WEAPON TIP CUT OFF',i,t,me)
            key=(i,m); 
            if key in prev and j: 
                dt=t-prev[key][0]; v=max(math.hypot(x[0]-y[0],x[1]-y[1]) for x,y in((q['near'][3],prev[key][1]),(q['head'],prev[key][2])))/max(dt,1e-3)
                if v>4200 and not q['q'].get('wow',0)>.05: bad('SUDDEN JUMP',i,t,f'{me} {v:.0f}px/s')
            prev[key]=(t,q['near'][3],q['head'])
rows=[(s,k,m,min(v),max(v),len(v)) for (s,k,m),v in B.items() if len(v)>=2]
w=lambda t:next((f"{x['c']} \"{x['r']}\"" for x in reversed(T.w) if x['t0']<=t),'start')
for s,k,m,t0,t1,n in sorted(rows): print(f'shot {s+1:2d} | {t0:5.1f}-{t1:5.1f}s | {k}: {m} | near {w(t0)}')
print(len(E.SHOTS),'shots checked;',len(rows),'problems')
if len(sys.argv)>2:
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',sys.argv[2],'-af','loudnorm=print_format=summary','-vf','blackdetect=d=0.08,freezedetect=n=-60dB:d=0.6','-f','null','-'],capture_output=True,text=True).stderr
    for l in o.splitlines():
        if re.search('black_start|freeze_start|Input Integrated|Input True',l): print('film |',l.split('] ')[-1].strip())
    y=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[2],'-vf','scale=16:28,format=gray','-f','rawvideo','-'],capture_output=True).stdout; import numpy as np
    m=np.frombuffer(y,np.uint8).reshape(-1,448).mean(1); q=np.abs(np.diff(m)); fps=len(m)/E.D; [print(f'film | flash or hard cut at {i/fps:.1f}s') for i in np.where(q>28)[0]]

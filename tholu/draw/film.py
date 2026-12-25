"""FILM: shots on word times, light, burn, captions, parallel render. A film module defines W,H,FPS,D,SHOTS and calls main()."""
import sys, json, subprocess, time, multiprocessing as mp
from sets import *
# ------------------------------------------------------------------ time from words
class Words:
    """timeline.json: {"dur":s,"words":[{"c":chunk,"i":index,"w":hindi,"r":roman,"g":group,"t0":s,"t1":s}]}"""
    def __init__(s,path):
        d=json.load(open(path)); s.dur=d['dur']; s.w=d['words']; s.ix={(w['c'],w['i']):w for w in s.w}; s.env=np.array(d.get('env',[0.])); s.ef=d.get('ef',50)
    def at(s,c,i): return s.ix[(c,i)]['t0']
    def end(s,c,i): return s.ix[(c,i)]['t1']
    def talk(s,t):
        k=int(t*s.ef); return float(s.env[k]) if 0<=k<len(s.env) else 0.
# ------------------------------------------------------------------ actors with light
def shot_actor(c,cam,Z,A,x,y,sc=1.,rot=0.,rim=('#ffd9a0',.9,-1,-1),sh=.4,mul=None,hz=None,blur=0,burn=None,pad=(620,880,640,640),alpha=1.,extra=None,p=None,**pose):
    pose={**(p or {}),**pose}
    """draw a puppet with rim light, soft shadow, optional haze, focus blur or burning. returns nothing; burn=(u,seed) eats it to ash"""
    k=cam.k(Z)*sc*A.scale; px,py=cam.to(x,y,Z); r=math.radians(rot+cam.roll); L,T,R,B=(v*k for v in pad)
    cs=[(-L,-T),(R,-T),(R,B),(-L,B)]; cs=[(px+a*math.cos(r)-b*math.sin(r),py+a*math.sin(r)+b*math.cos(r)) for a,b in cs]
    x0,x1=max(-60,min(a for a,_ in cs)),min(cam.W+60,max(a for a,_ in cs)); y0,y1=max(-60,min(b for _,b in cs)),min(cam.H+60,max(b for _,b in cs))
    if x1-x0<4 or y1-y0<4: return
    x0,y0=math.floor(x0),math.floor(y0); w,h=int(math.ceil(x1-x0)),int(math.ceil(y1-y0)); su=S.Surface.MakeRasterN32Premul(w,h); q=su.getCanvas(); q.clear(0); q.translate(px-x0,py-y0); q.rotate(rot+cam.roll); q.scale(k/A.scale,k/A.scale); A.draw(q,0,0,**pose)
    if extra: extra(q)
    im=su.makeImageSnapshot()
    if burn: im=burnt(im,*burn,c=c,x0=x0,y0=y0)
    if sh:
        p=S.Paint(ColorFilter=S.ColorFilters.Blend(rgb('#000000'),S.BlendMode.kSrcIn),ImageFilter=S.ImageFilters.Blur(7*k+2,7*k+2)); p.setAlphaf(sh*alpha); c.drawImage(im,x0+16*k,y0+20*k,SAMP,p)
    if rim:
        p=S.Paint(ColorFilter=S.ColorFilters.Blend(rgb(rim[0]),S.BlendMode.kSrcIn)); p.setAlphaf(rim[1]*alpha); d=max(1.4,4.2*k); c.drawImage(im,x0+rim[2]*d,y0+rim[3]*d,SAMP,p)
    p=S.Paint();
    if hz or mul: p=haze(hz[0] if hz else '#000000',hz[1] if hz else 0,mul or (1,1,1))
    if blur: p.setImageFilter(S.ImageFilters.Blur(blur,blur))
    p.setAlphaf(alpha); c.drawImage(im,x0,y0,SAMP,p)
@functools.lru_cache(None)
def burn_noise(seed,h,w):
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32)
    for g,wt in ((7,.5),(17,.28),(43,.15),(110,.07)): a+=wt*cv2.resize(r.random((g,max(2,int(g*w/h)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    return (a-a.min())/(a.max()-a.min())
def burnt(im,u,seed=1,src=(.5,.42),mode='fire',c=None,x0=0,y0=0):
    """fire eats the hide outwards from src (fractions of the actor image)"""
    a=np.array(im.toarray(colorType=S.ColorType.kBGRA_8888_ColorType)).astype(np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    al=a[...,3:4]/255; a[...,:3]*=al   # toarray gives unpremultiplied
    n=burn_noise(seed,h,w); d=np.hypot((xx/w-src[0])*w/h,yy/h-src[1])/.62; f=d*.68+n*.42; e=u*1.32-f   # e>0 : burnt
    gone=np.clip(e/.012,0,1)[...,None]; hot=np.exp(-((e+.012)/.022)**2)[...,None]; char=np.clip((e+.13)/.13,0,1)[...,None]
    if mode=='dust':
        a[...,:3]+=(np.clip(1-np.abs(e+.05)/.06,0,1)[...,None]*al)*np.array([70,130,170],np.float32)*.55; a*=1-np.clip(e/.05+.5,0,1)[...,None]; a[...,:3]=np.minimum(a[...,:3],np.maximum(a[...,3:4],0)); return S.Image.fromarray(np.clip(a,0,255).astype(np.uint8).copy(order='C'),colorType=S.ColorType.kBGRA_8888_ColorType,alphaType=S.AlphaType.kPremul_AlphaType)
    a[...,:3]*=1-.86*char; a[...,:3]+=hot*al*np.array([60,170,255],np.float32)*1.15; a[...,:3]+=(np.clip(1-np.abs(e+.055)/.05,0,1)[...,None]*al)*np.array([10,60,190],np.float32)*.8; a*=1-gone
    a[...,:3]=np.minimum(a[...,:3],np.maximum(a[...,3:4],0)); return S.Image.fromarray(np.clip(a,0,255).astype(np.uint8).copy(order='C'),colorType=S.ColorType.kBGRA_8888_ColorType,alphaType=S.AlphaType.kPremul_AlphaType)
def plane(c,cam,Z,x,y,s,sc=1.,rot=0,paint=None,sy=None):
    cam.push(c,Z); c.translate(x,y)
    if rot: c.rotate(rot)
    c.scale(sc,sc if sy is None else sy); put(c,s,paint); c.restore()
def stars(c,cam,t,n=90,seed=0,y1=.62,a=1.,par=.08):
    g=rng('st',seed,n)
    for i in range(n):
        x,y,r,ph=g.random(4); px=(x*1.2-.1)*cam.W-cam.x*par; py=(y*y1)*cam.H-cam.y*par; tw=.45+.55*math.sin(t*(1.4+3*ph)+ph*30); s=1.2+2.8*r**3
        c.drawCircle(px,py,s*3.4,P('#ffe9b0',.20*tw*a,blend='Plus')); c.drawCircle(px,py,s,P('#fff6da',(.4+.6*tw)*a))
# ------------------------------------------------------------------ finishing
@functools.lru_cache(8)
def vig_mask(W,H,cx,cy,r,s,col):
    yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32); d=np.hypot((xx/(W/4)-cx)*1.05,(yy/(H/4)-cy)*H/W*.62)/r; m=1-s*np.clip(d-.28,0,1)**1.35; t=np.array(tup(col)[::-1],np.float32)/255
    m=np.clip(m,0,1)[...,None]; o=m+(1-m)*t*.55; return cv2.resize((o*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
@functools.lru_cache(4)
def grain_tile(W,H,k): r=np.random.default_rng(k); return np.clip(r.normal(0,1,(H,W)),-3,3)
@functools.lru_cache(4)
def grains(W,H,amt):
    out=[]
    for k in range(5): g=cv2.GaussianBlur(np.random.default_rng(k).normal(0,1,(H,W)).astype(np.float32),(0,0),.7); g=g/g.std()*amt; out.append((np.dstack([np.clip(g,0,30).astype(np.uint8)]*3),np.dstack([np.clip(-g,0,30).astype(np.uint8)]*3)))
    return out
@functools.lru_cache(64)
def grade_lut(exp,con,warm,lift):
    x=np.arange(256)/255.; o=[]
    for g in (1-.10*warm,1.,1+.08*warm): y=np.clip(x*exp*g,0,4); y=np.where(y<.72,y,.72+.28*np.tanh((y-.72)/.28)); y=np.clip(y,0,1); y=y+(y*y*(3-2*y)-y)*con; o.append(np.clip(lift+(1-lift)*y,0,1)*255)
    return np.dstack(o).astype(np.uint8)
def finish(im,p,fi):
    H,W=im.shape[:2]
    if p.get('zoomblur'):
        z=p['zoomblur']; acc=im.astype(np.float32); n=5
        for i in range(1,n+1): s=1+z*i/n; M=np.float32([[s,0,W/2*(1-s)],[0,s,H/2*(1-s)]]); acc+=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        im=(acc/(n+1)).astype(np.uint8)
    if p.get('mb'):
        dx,dy=int(abs(p['mb'][0])),int(abs(p['mb'][1]))
        if dx>2: im=cv2.blur(im,(dx|1,1))
        if dy>2: im=cv2.blur(im,(1,dy|1))
    b=p.get('bloom',.7)
    if b:
        q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); hi=cv2.subtract(q,(150,150,150,0)); g1=cv2.GaussianBlur(hi,(0,0),5); g2=cv2.resize(cv2.GaussianBlur(cv2.resize(hi,(W//16,H//16),interpolation=cv2.INTER_AREA),(0,0),7),(W//4,H//4),interpolation=cv2.INTER_LINEAR)
        im=cv2.add(im,cv2.resize(cv2.addWeighted(g1,.55*b,g2,.80*b,0),(W,H),interpolation=cv2.INTER_LINEAR))
    if p.get('ab'): a=int(p['ab']); ch=list(cv2.split(im)); ch[0]=np.roll(ch[0],a,1); ch[2]=np.roll(ch[2],-a,1); im=cv2.merge(ch)
    im=cv2.LUT(im,grade_lut(round(p.get('exp',1.),2),round(p.get('con',.22),2),round(p.get('warm',.0),2),round(p.get('lift',0.),3)))
    v=p.get('vig',(.5,.46,.9,.62,'#120812')); im=cv2.multiply(im,vig_mask(W,H,*v),scale=1/255)
    f=p.get('flash',0.)
    if f>0: col=tup(p.get('flashc','#fff4d8'))[::-1]; im=cv2.addWeighted(im,1-f,np.full_like(im,col),f,0)
    f=p.get('fade',0.)
    if f>0: im=cv2.convertScaleAbs(im,alpha=1-f)
    g=grains(W,H,p.get('grain',3.2))[fi%5]; ox=(fi*37)%64; return cv2.subtract(cv2.add(im,np.roll(g[0],ox,1)),np.roll(g[1],ox,1))
# ------------------------------------------------------------------ captions: roman Hindi, spoken word lights up
class Caps:
    def __init__(s,words,y,size=66,font='Baloo2-XB.ttf',hot='#ffc93c',maxw=940,big=()):
        s.y,s.size,s.font,s.hot,s.maxw,s.big=y,size,font,hot,maxw,set(big); G={}
        for w in words.w: G.setdefault(w['g'],[]).append(w)
        s.g=[G[k] for k in sorted(G)]; s.sp=[(g[0]['t0']-.04,(s.g[i+1][0]['t0']-.04 if i+1<len(s.g) else 1e9)) for i,g in enumerate(s.g)]
        s.sp=[(a if i else 0.,min(b,g[-1]['t1']+.55)) for i,((a,b),g) in enumerate(zip(s.sp,s.g))]
    def draw(s,c,W,t,y=None):
        for (a,b),g in zip(s.sp,s.g):
            if not a<=t<b: continue
            u=clamp((t-a)/.13) if a>0 else 1.; words=[w['r'] for w in g]; z=[s.size*(1.36 if w.strip('.,!?…"').isupper() and len(w.strip('.,!?…'))>2 else 1.) for w in words]; sp_=s.size*.26; tot=sum(width(w,s.font,round(q)) for w,q in zip(words,z))+sp_*(len(words)-1); k=min(1.,s.maxw/tot); x=W/2-tot*k/2; Y=(y or s.y)+(1-e_out(u))*22
            for w,q,wd in zip(words,z,g):
                q=round(q*k,1); on=wd['t0']-.03<=t; now=on and t<wd['t1']+.06; bigw=q>s.size*k*1.1; col=s.hot if (now or bigw) else '#ffffff'; pop=1+.13*math.exp(-max(0,t-wd['t0'])/.07) if on else 1.; wd_=width(w,s.font,round(q))
                with at(c,x+wd_/2,Y-q*.3,0,pop): text(c,w,0,q*.3+5,s.font,round(q),'#000000',9,'#000000',a=.35*u); text(c,w,0,q*.3,s.font,round(q),col,7,'#1a0a06',a=u*(1. if on else .82))
                x+=wd_+sp_*k
# ------------------------------------------------------------------ render
def frame(F,t,fi,raw=False):
    """one finished BGR frame"""
    W,H=F.W,F.H; su=S.Surface.MakeRasterN32Premul(W,H); c=su.getCanvas(); c.clear(rgb('#000000')); cam=Cam(W,H); sh=next((s for s in F.SHOTS if s[0]<=t<s[1]),F.SHOTS[-1]); lt,u=t-sh[0],(t-sh[0])/(sh[1]-sh[0]); p=dict(sh[2](c,cam,t,lt,u) or {})
    im=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3].copy(); im=finish(im,p,fi)
    if raw: return im
    a=np.dstack([im,np.full((H,W),255,np.uint8)]).copy(order='C'); so=S.Surface(a,colorType=S.ColorType.kBGRA_8888_ColorType); oc=so.getCanvas(); F.overlay(oc,t,sh,p); so.flushAndSubmit() if hasattr(so,'flushAndSubmit') else None; return a[...,:3]
def seg(F,a,b,path,scale,crf):
    W,H=int(F.W*scale)//2*2,int(F.H*scale)//2*2; tmp=path[:-4]+'.part.mp4'; cv2.setNumThreads(1)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F.FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium' if scale==1 else 'veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g',str(F.FPS*2),'-threads','1',tmp],stdin=subprocess.PIPE)
    for fi in range(a,b):
        im=frame(F,fi/F.FPS,fi)
        if scale!=1: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
        ff.stdin.write(cv2.cvtColor(im,cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close(); assert ff.wait()==0; os.replace(tmp,path)
FILM=None
def _seg(*a): return seg(FILM,*a)
def main(F):
    global FILM; FILM=F
    """film.py stills OUT.jpg t1 t2 ... | strip OUT.jpg t0 t1 n | render OUT.mp4 [--jobs n] [--scale s] [--from s --to s] [--crf n] [--audio wav] | contact OUT.jpg [step]"""
    a=sys.argv[1:]; opt=lambda k,d,f=float: f(a[a.index(k)+1]) if k in a else d
    if a[0] in('stills','strip','contact'):
        ts=[float(x) for x in a[2:]] if a[0]=='stills' else list(np.linspace(float(a[2]),float(a[3]),int(a[4]))) if a[0]=='strip' else list(np.arange(.2,F.D,float(a[2]) if len(a)>2 else 2.))
        n=len(ts); cols=min(n,5 if a[0]=='stills' else 8 if a[0]=='strip' else 10); s=.42 if a[0]=='stills' else .25 if a[0]=='strip' else .18
        if F.W>F.H: cols=min(n,3 if a[0]=='stills' else 4 if a[0]=='strip' else 6); s=.36 if a[0]=='stills' else .26 if a[0]=='strip' else .17
        w,h=int(F.W*s),int(F.H*s); R=-(-n//cols); O=np.zeros((R*(h+4),cols*(w+4),3),np.uint8); tm=time.time()
        for i,t in enumerate(ts):
            im=cv2.resize(frame(F,min(t,F.D-1e-3),int(t*F.FPS)),(w,h),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.2f}',(6,h-8),cv2.FONT_HERSHEY_SIMPLEX,.42,(0,255,255),1,cv2.LINE_AA); y,x=i//cols*(h+4),i%cols*(w+4); O[y:y+h,x:x+w]=im
        cv2.imwrite(a[1],O,[cv2.IMWRITE_JPEG_QUALITY,90]); print(a[1],O.shape,'avg s/frame',round((time.time()-tm)/n,2)); return
    out=a[1]; J=opt('--jobs',2,int); sc=opt('--scale',1.); f0,f1=int(opt('--from',0.)*F.FPS),int(round(opt('--to',F.D)*F.FPS)); N=max(J,round((f1-f0)/(F.FPS*opt('--part',8.)))); cutp=[f0+(f1-f0)*i//N for i in range(N+1)]; d=out+'.parts'; os.makedirs(d,exist_ok=True); tm=time.time()
    jobs=[(cutp[i],cutp[i+1],f'{d}/{i:04d}.mp4') for i in range(N)]; todo=[j for j in jobs if not os.path.exists(j[2]) or '--fresh' in a]
    with mp.get_context('fork').Pool(J,maxtasksperchild=4) as pool:
        r=[pool.apply_async(_seg,(x,y,p,sc,opt('--crf',17,int))) for x,y,p in todo]
        for i,q in enumerate(r): q.get(); print(f'{i+1}/{len(r)} parts, {time.time()-tm:.0f}s',flush=True)
    open(d+'/l.txt','w').write(''.join(f"file '{os.path.abspath(j[2])}'\n" for j in jobs)); au=opt('--audio',None,str)
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt']+(['-i',au] if au else [])+['-c:v','copy']+(['-map','0:v','-map','1:a','-c:a','aac','-b:a','320k','-ar','48000','-shortest'] if au else [])+['-movflags','+faststart',out]); print('DONE',out,round(time.time()-tm),'s')

"""final.py picture.mp4 mix.wav out.mp4 [W H] : edit moves (whips, punches, flashes), day counter, captions, verse, sound"""
import sys,os,subprocess,json,math,numpy as np,cv2
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine','fonts')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
pic,aud,out=sys.argv[1:4]; W,H=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (1080,1920); CRF=sys.argv[6] if len(sys.argv)>6 else '17'; ONLY=[float(x) for x in sys.argv[7:]]; S=W/1080; FPS=30; NF=1440
import numba as nb
_R=np.random.RandomState(5); GR=[]
def _gf(): n=_R.randn(H//2+8,W//2+8).astype(np.float32); return cv2.resize(cv2.GaussianBlur(n,(0,0),.7),(W+16,H+16))*1.6
@nb.njit(parallel=True,fastmath=True,cache=True)
def _dv(x,g,oy,ox,st,seed,o):
    h,w,_=x.shape; gh,gw=g.shape
    for i in nb.prange(h):
        s=(seed*7919+i*104729)&0x7fffffff
        for j in range(w):
            a=x[i,j,0]/257.; b=x[i,j,1]/257.; c=x[i,j,2]/257.; l=(a+b+c)/765.; n=g[(i+oy)%gh,(j+ox)%gw]*st*255*(1-.55*l); s=(s*1103515245+12345)&0x7fffffff; d=(s>>12)/524288.
            for k,v in ((0,a),(1,b),(2,c)): q=v+n+d; o[i,j,k]=0 if q<0 else (255 if q>255 else np.uint8(q))
def develop(x16,f):
    """16-bit master -> 8-bit with film grain and dither (no banding in the skies)"""
    if not GR: GR.extend(_gf() for _ in range(9))
    o=np.empty(x16.shape,np.uint8); R=np.random.RandomState(f*7+3); _dv(x16,GR[f%9],R.randint(0,H),R.randint(0,W),.0125,f+1,o); return o
cl=lambda x,a=0.,b=1.: max(a,min(b,x)); ss=lambda u:(lambda v:v*v*(3-2*v))(cl(u)); eo=lambda u,p=3:1-(1-cl(u))**p; ei=lambda u,p=3:cl(u)**p; F_={}
def font(n,s):
    k=(n,int(s)); F_[k]=F_.get(k) or ImageFont.truetype(f'{FD}/{n}.ttf',int(s)); return F_[k]
GOLD=((255,236,170),(255,186,60)); WHITE=((255,255,255),(236,232,246)); RED=((255,190,120),(255,72,40)); SOFT=((250,240,220),(230,214,196))
def sprite(txt,size,col=WHITE,fn='b800',sw=None,track=0,glow=0):
    """text -> premultiplied float RGBA, gradient fill, dark outline, soft shadow"""
    size=size*S; f=font(fn,size); sw=max(1,int(round((size*.105 if sw is None else sw*S)))); pad=int(size*.45)+sw; x0,y0,x1,y1=f.getbbox('Hg',stroke_width=0); wd=sum(f.getlength(c)+track*S for c in txt)-track*S if track else f.getlength(txt); w=int(wd)+2*pad; h=int(y1-y0)+2*pad; m=Image.new('L',(w,h),0); o=Image.new('L',(w,h),0); dm,do=ImageDraw.Draw(m),ImageDraw.Draw(o); x=pad
    for c in (txt if track else [txt]): dm.text((x,pad-y0),c,font=f,fill=255); do.text((x,pad-y0),c,font=f,fill=255,stroke_width=sw,stroke_fill=255); x+=f.getlength(c)+track*S
    m=np.asarray(m,np.float32)/255; o=np.asarray(o,np.float32)/255; sh=cv2.GaussianBlur(np.roll(o,int(size*.06),0),(0,0),max(1,size*.075))*.62; g=np.clip((np.arange(h)-pad)/(h-2*pad),0,1)[:,None,None]; a,b=np.array(col[0],np.float32)/255,np.array(col[1],np.float32)/255; rgb=(a*(1-g)+b*g)*m[...,None]+np.array((.045,.02,.07),np.float32)*(o-m).clip(0)[...,None]; al=np.maximum(o,sh*(1-o)+o); im=np.dstack([rgb,al]).astype(np.float32)
    if glow: gl=cv2.GaussianBlur(m,(0,0),size*.16)*glow; im[...,:3]+=gl[...,None]*b*.8*(1-m[...,None])
    return im
_sp={}
def sp(*a,**k): q=(a,tuple(sorted(k.items()))); _sp[q]=_sp[q] if q in _sp else sprite(*a,**k); return _sp[q]
def width(txt,size,fn='b800'): return font(fn,size*S).getlength(txt)/S
def blit(fr,im,cx,cy,sc=1.,rot=0.,op=1.):
    """draw sprite centred at (cx,cy) in 1080x1920 units"""
    if op<=.004: return
    cx*=S; cy*=S; h,w=im.shape[:2]; R=int(math.hypot(w,h)*sc/2)+3 if rot else 0; hw,hh=(R,R) if rot else (int(w*sc/2)+2,int(h*sc/2)+2); x0,y0=int(cx)-hw,int(cy)-hh; bw,bh=2*hw+1,2*hh+1; c,s=math.cos(rot)*sc,math.sin(rot)*sc; M=np.float32([[c,-s,cx-x0-c*w/2+s*h/2],[s,c,cy-y0-s*w/2-c*h/2]]); q=cv2.warpAffine(im,M,(bw,bh),flags=cv2.INTER_AREA if sc<.7 else cv2.INTER_LINEAR); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+bw),min(H,y0+bh)
    if X1<=X0 or Y1<=Y0: return
    q=q[Y0-y0:Y1-y0,X0-x0:X1-x0]*op; r=fr[Y0:Y1,X0:X1].astype(np.float32)/255; r=r*(1-q[...,3:4])+q[...,:3]; fr[Y0:Y1,X0:X1]=(np.clip(r,0,1)*255+.5).astype(np.uint8)
# ---------------------------------------------------------------- captions
WD=json.load(open('words.json')); PHR=[]
for a,b,w,first in WD:
    if first or (PHR and PHR[-1] and PHR[-1][-1][2]=='BRO!'): PHR.append([])
    PHR[-1].append((a,b,w))
def plan(p,i):
    t0=p[0][0]; nx=PHR[i+1][0][0] if i+1<len(PHR) else 48.; end=min(p[-1][1]+.30,nx-.03); txt=' '.join(w for *_,w in p); day=p[0][2]=='Day'
    st='day' if day else 'slam' if 'QUIT!' in txt else 'boom' if 'BOOM' in txt else 'hush' if 'more' in txt else 'norm'; return dict(t0=t0,end=end,words=p,st=st)
CAP=[plan(p,i) for i,p in enumerate(PHR)]
def lay(ws,size,maxw=850):
    """break into lines; returns [(word index, cx, line)]"""
    L=[[]]; x=0; sp_=size*.27
    for i,(a,b,w) in enumerate(ws):
        z=size*(1.28 if w.isupper() and len(w)>1 and w!="I'll" else 1); wd=width(w,z)
        if L[-1] and x+sp_+wd>maxw: L.append([]); x=0
        L[-1].append((i,wd,z)); x+=wd+(sp_ if len(L[-1])>1 else 0)
    if len(L)>1 and len(L[-1])==1 and len(L[-2])>2: L[-1].insert(0,L[-2].pop())
    o=[]
    for k,l in enumerate(L):
        tot=sum(q[1] for q in l)+sp_*(len(l)-1); x=540-tot/2
        for i,wd,z in l: o.append((i,x+wd/2,k,z)); x+=wd+sp_
    return o,len(L)
def captions(fr,t):
    for c in CAP:
        if not(c['t0']-.04<=t<c['end']) or c['st']=='day': continue
        ws=c['words']; out_=ss((c['end']-t)/.10)
        if c['st']=='slam':
            for k,(a,b,w) in enumerate(ws):
                u=t-a+.03
                if u<0: continue
                q=1+1.5*math.exp(-u*17); sh=14*math.exp(-u*9); y=228+k*182; blit(fr,sp(w,190 if k<2 else 218,RED if k==2 else WHITE,'lil',glow=.5),540+sh*math.sin(u*71),y+sh*math.cos(u*83),q,(.04,-.035,.02)[k]*(1+math.exp(-u*8)),min(1,u*14)*out_)
            continue
        if c['st']=='boom': u=t-ws[0][0]+.03; q=.55+.55*eo(u/.12,2)+.10*u; sh=22*math.exp(-u*7); blit(fr,sp('BOOM!',262,GOLD,'lil',glow=.7),540+sh*math.sin(u*77),1290+sh*math.cos(u*91),q,-.05,min(1,u*20)*(1-ss((u-.55)/.12))); continue
        if c['st']=='hush':
            for (i,x,l,z) in lay(ws,84)[0]: a,b,w=ws[i]; u=t-a; blit(fr,sp(w,84,SOFT,'b700',sw=5),x,1420-6*eo(u/.8),1,0,.92*ss(u/.30)*out_)
            continue
        big=len(ws)==1; size=150 if big else 104 if len(ws)<4 else 94; P,n=lay(ws,size); CY=1110 if 34.5<=c['t0']<37.5 else 1085 if 42.<=c['t0']<46.5 else 1408; 
        for (i,x,l,z) in P:
            a,b,w=ws[i]; u=t-a+.035
            if u<0: continue
            em=w.isupper() and len(w)>1; act=t<b; col=RED if w in('BRO!','FRIDGE?!') else GOLD if (act or em) else WHITE; sc=1-.42*math.exp(-u*21)+.16*math.exp(-u*10)*math.sin(min(3.14,u*24)); y=CY+(l-(n-1)/2)*size*1.12; shk=7*math.exp(-u*8) if em else 0
            blit(fr,sp(w,z,col,glow=.35 if em else 0),x+shk*math.sin(u*80),y+10*math.exp(-u*20),sc*(1+.04*(act and not em)),(-.02 if em else 0)*(1+math.exp(-u*9)),min(1,.25+u*18)*out_)
# ---------------------------------------------------------------- day counter + true thickness of a 0.1 mm sheet
DAYS=((9.03,1,14.8),(10.52,2,0),(12.02,3,0),(14.84,7,17.44),(21.52,10,0),(23.47,14,0),(26.01,20,0),(28.03,27,0),(31.03,30,0),(34.55,41,38.7),(39.53,42,41.9))
def thick(n):
    mm=.1*2**n
    if mm<1: return '%.1f mm'%mm
    if mm<100: return '%.0f mm'%mm if mm>=10 else '%.1f mm'%mm
    if mm<1000: return '%.0f cm'%(mm/10)
    m=mm/1000
    if m<10: return '%.1f m'%m
    if m<1000: return '%.0f m'%m
    k=m/1000; return ('%.0f km'%k if k<1000 else '{:,.0f} km'.format(k))
def badge(fr,num,label,op=1.,punch=1.,jig=0.,lab=1.):
    y=236; wn=width(num,170,'lil'); wd=width('DAY',74,'b800')+16; x=540-(wd+18+wn)/2; blit(fr,sp('DAY',74,WHITE,'b800',track=6),x+wd/2,y+20,1,0,op); blit(fr,sp(num,170,GOLD,'lil',glow=.45),x+wd+18+wn/2,y+jig,punch,0,op); blit(fr,sp(label,62,SOFT,'b700'),540,y+128,lab,0,.96*op)
def counter(fr,t):
    if t<2.5 or t>46.6:      # open on the ending, then rewind 42 days to a boy in bed
        v=42 if t>46.6 else 42*(1-ss((t-.13)/.89)); n=int(round(v)); u=t-1.0; badge(fr,str(n),thick(n),ss((t-46.8)/.4) if t>46.6 else ss((2.45-t)/.18),1+.40*math.exp(-u*11) if 0<=u<1 else 1,7*math.sin(t*190) if .13<t<1. else 0); return
    cur=None
    for i,(a,n,_) in enumerate(DAYS):
        if t>=a-.30: cur=i
    if cur is None: return
    a,n,_=DAYS[cur]; off=next((d[2] for d in DAYS[cur:] if d[2]),99); op=ss((off-t)/.14); prev=DAYS[cur-1][1] if cur else 0
    grp={0:9.03,3:14.84,4:21.52,10:39.53}; start=max((v for k,v in grp.items() if k<=cur),default=9.03)
    if cur in grp and t<a-.02: 
        if cur in(0,4,10): return
        if t>DAYS[cur-1][2]>0: return
    u=t-a; run=ss((t-a+.30)/.30); val=n if u>=0 else prev+(n-prev)*run; shown=int(round(val)); pin=ss((t-start+.02)/.10) if cur in grp and cur!=3 else 1.; punch=1+.55*math.exp(-max(0,u)*11) if u>=0 else 1.0; jig=0 if u>=0 else 7*math.sin(t*190)
    if cur==3 and u<0: return
    v=val if u<0 else n; badge(fr,str(shown),thick(int(round(v))),op*pin,punch,jig,1+.18*math.exp(-max(0,u)*9)*(u>=0))
VERSE=(("\u2026the mind is hard to curb and restless;",46,'b700',SOFT),("but it may be curbed by",46,'b700',SOFT),("constant practice\u2026",66,'b800',GOLD),("BHAGAVAD GITA  6.35",34,'b700',WHITE))
def verse(fr,t):
    if not 43.05<t<46.5: return
    for k,((s,z,f,c),y) in enumerate(zip(VERSE,(190,250,325,398))): u=t-43.1-.14*k; blit(fr,sp(s,z,c,f,sw=5,track=5 if k==3 else 0,glow=.3 if k==2 else 0),540,y+16*(1-eo(u/.5)),1,0,ss(u/.35)*ss((46.45-t)/.2))
# ---------------------------------------------------------------- edit moves
UP=(23.5,26.,28.,31.,34.5); ZOOM=(5.,42.); PUNCH=((9.51,.02),(11.01,.02),(12.51,.02),(12.96,.06),(20.03,.12),(20.46,.05),(21.5,.10),(24.5,.05),(26.,.05),(28.,.04),(35.56,.05),(39.53,.16)); DROP=((21.5,24.45),(26.,30.95))
def warp(a,sc=1.,dx=0.,dy=0.,rot=0.): c,s=math.cos(rot)*sc,math.sin(rot)*sc; M=np.float32([[c,-s,W/2-c*W/2+s*H/2+dx*W],[s,c,H/2-s*W/2-c*H/2+dy*H]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def vblur(a,n): return a if n<3 else cv2.blur(a,(1,int(n)|1))
def hblur(a,n): return a if n<3 else cv2.blur(a,(int(n)|1,1))
def rblur(a,k,n=17):
    o=np.zeros_like(a,np.float32)
    for i in range(n): o+=warp(a,1+k*i/(n-1)).astype(np.float32)
    return (o/n).astype(np.uint8)
def edit(a,f):
    t=f/FPS; sc=1.; 
    for p,k in PUNCH:
        u=t-p
        if -1e-6<=u<.6: sc+=k*math.exp(-u*9)
    for p,q in DROP:
        if p<=t<q: sc+=.013*math.exp(-((t-p)%.5)*9)
    if sc>1.0005: a=warp(a,sc)
    for c in UP:      # one long rocket ride: every cut is a whip straight up
        k=f-round(c*FPS)
        if -5<=k<0: u=ei((k+6)/6,2.2); a=vblur(warp(a,1+.05*u,0,.42*u),H*.16*u)
        elif 0<=k<7: u=1-eo((k+1)/7.5,2.6); a=vblur(warp(a,1+.05*u,0,-.40*u),H*.15*u)
    for c in ZOOM:
        k=f-round(c*FPS)
        if -5<=k<0: u=ei((k+6)/6,2); a=rblur(a,.30*u)
        elif 0<=k<6: u=1-eo((k+1)/6.5,2.4); a=rblur(warp(a,1+.10*u),.22*u)
    k=f-435     # 14.5 whip sideways
    if -4<=k<0: u=ei((k+5)/5,2); a=hblur(warp(a,1.02,-.35*u),W*.22*u)
    elif 0<=k<6: u=1-eo((k+1)/6.5,2.4); a=hblur(warp(a,1.02,.32*u),W*.20*u)
    k=f-525     # 17.5 the light goes out
    if -4<=k<0: a=cv2.convertScaleAbs(a,alpha=1-.24*(k+4))
    elif 0<=k<7: a=cv2.convertScaleAbs(a,alpha=.10+.90*ss((k+1)/7))
    if f in(1187,1188):      # two ink-and-gold impact frames
        g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),(0,0),max(.6,2.2*S)); m=np.clip((g.astype(np.float32)-(118 if f==1187 else 128))/26,0,1)[...,None]; m=m if f==1187 else 1-m; a=(np.array((255,214,128),np.float32)*m+np.array((22,6,34),np.float32)*(1-m)).astype(np.uint8); return a
    for c,n,col in ((20.03,5,(255,225,190)),(21.5,6,(255,236,190)),(39.53,8,(255,244,214)),(42.,9,(255,240,214))):
        k=f-round(c*FPS)
        if 0<=k<n: g=(1-k/n)**1.6*(.92 if c!=42. else .75); a=cv2.addWeighted(a,1-g,np.full_like(a,col,np.uint8),g,0)
    k=f-1184    # breath in before the hit
    if -6<=k<1: a=cv2.convertScaleAbs(a,alpha=1-.10*(k+7)/7)
    return a
def draw(a,f):
    t=f/FPS; a=np.ascontiguousarray(edit(a,f)); verse(a,t); counter(a,t); captions(a,t); return a
if __name__=='__main__':
    pw,ph=[int(x) for x in subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',pic],capture_output=True,text=True).stdout.strip().split(',')[:2]]
    if ONLY:
        I=[]
        for t in ONLY: r=subprocess.run(['ffmpeg','-v','error','-ss','%.4f'%(round(t*30)/30-.004 if t>.01 else 0),'-i',pic,'-frames:v','1','-vf',f'scale={W}:{H}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb48le','-'],capture_output=True).stdout; I.append(draw(develop(np.frombuffer(r,np.uint16).reshape(H,W,3),round(t*30)),round(t*30)))
        cv2.imwrite(out,np.hstack(I)[...,::-1]); sys.exit()
    vf=[] if (pw,ph)==(W,H) else ['-vf',f'scale={W}:{H}:flags=lanczos']
    r=subprocess.Popen(['ffmpeg','-v','error','-i',pic,*vf,'-f','rawvideo','-pix_fmt','rgb48le','-'],stdout=subprocess.PIPE); tmp=out.replace('.mp4','_part.mp4')
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',aud,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf',CRF,'-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-ar','48000','-t','48','-movflags','+faststart',tmp],stdin=subprocess.PIPE); n=0
    while True:
        b=r.stdout.read(W*H*6)
        if len(b)<W*H*6: break
        p.stdin.write(draw(develop(np.frombuffer(b,np.uint16).reshape(H,W,3),n),n).tobytes()); n+=1
    p.stdin.close(); assert p.wait()==0; import os; os.replace(tmp,out); print('frames',n)

"""HDR finish: fog-free EXR -> bloom, light rays, painted outline, grain, tone curve"""
import numpy as np, cv2, OpenEXR, os
DEEP=bool(os.environ.get('DEEP'))
def load(p):
    rgb=idv=None
    for q in OpenEXR.File(p).parts:
        for n,c in q.channels.items():
            a=c.pixels
            if 'Combined' in n: rgb=a[...,:3]
            elif 'Mask' in n: idv=a if a.ndim==2 else a[...,0]
    return np.nan_to_num(rgb.astype(np.float32),nan=0,posinf=20,neginf=0),np.zeros(rgb.shape[:2],np.float32) if idv is None else idv.astype(np.float32)
def bloom(a,th=.9,st=.55,sc=1.):
    b=np.maximum(a-th,0); b=np.minimum(b,14); h,w=a.shape[:2]; out=np.zeros_like(a); s=cv2.resize(b,(w//2,h//2),interpolation=cv2.INTER_AREA); W=[.42,.30,.24,.20,.17,.15]
    for i in range(6): s=cv2.GaussianBlur(s,(0,0),2.2*sc); out+=W[i]*cv2.resize(s,(w,h),interpolation=cv2.INTER_LINEAR); s=cv2.resize(s,(max(2,s.shape[1]//2),max(2,s.shape[0]//2)),interpolation=cv2.INTER_AREA)
    return a+st*out
def rays(a,c,st=.5,th=1.2,dec=.965,n=48,L=.55):
    """god rays from a bright point c=(x,y) in 0..1"""
    h,w=a.shape[:2]; s=cv2.resize(np.clip(a-th,0,6),(w//4,h//4),interpolation=cv2.INTER_AREA); H,Wd=s.shape[:2]; yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32); cx,cy=c[0]*Wd,c[1]*H; acc=np.zeros_like(s); k=1.; tot=0
    for i in range(n): f=1-L*i/n; acc+=k*cv2.remap(s,cx+(xx-cx)*f,cy+(yy-cy)*f,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); tot+=k; k*=dec
    return a+st*cv2.resize(cv2.GaussianBlur(acc/tot,(0,0),1.5),(w,h),interpolation=cv2.INTER_CUBIC)
def outline(a,idv,col=(1.,.80,.48),st=.8,px=1.6):
    if idv.max()<=0: return a
    s=a.shape[0]/1920; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)); d=cv2.dilate(idv,k)-cv2.erode(idv,k); d=np.clip((d-.05)*8,0,1); d=cv2.GaussianBlur(d,(0,0),max(.4,px*s)); d=np.clip(d*1.35,0,1)[...,None]
    return a+(np.array(col,np.float32)*st)*d
_g={}
def tone(a,exp=1.,sat=1.08,con=1.06):
    a=a*exp; l=(a@np.array([.2126,.7152,.0722],np.float32))[...,None]; a=np.maximum(l+(a-l)*sat,0); x=a*.8; x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); pk=np.clip((l-1.2)/7,0,1); x=x*(1-pk*.55)+pk*.55*np.minimum(1,x+pk*.4); x=np.clip(x,0,1)**(1/2.2); return np.clip((x-.5)*con+.5,0,1)
def grain(x,fr,st=.022):
    R=np.random.RandomState(fr*7+3); h,w=x.shape[:2]; n=R.randn(h//2,w//2).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),.7),(w,h))*1.6; l=x.mean(-1); return np.clip(x+(n*st*(1-.55*l))[...,None],0,1)
def vig(x,st=.34):
    h,w=x.shape[:2]
    if (h,w) not in _g: yy,xx=np.mgrid[0:h,0:w].astype(np.float32); d=np.sqrt(((xx/w-.5)*1.15)**2+((yy/h-.5)*1.05)**2); _g[(h,w)]=np.clip((d-.32)/.55,0,1)[...,None]**1.6
    return x*(1-st*_g[(h,w)])
def finish(rgb,idv,fr=0,exp=1.,bl=.55,th=.9,ray=None,line=.8,lcol=(1.,.80,.48),sat=1.08,gr=.011,vg=.34):
    a=outline(rgb,idv,lcol,line) if line else rgb
    if ray: a=rays(a,**ray)
    a=bloom(a,th,bl,a.shape[0]/1920*1.); x=vig(tone(a,exp,sat),vg)
    if DEEP: return (np.clip(x,0,1)*65535+.5).astype(np.uint16)      # clean 16-bit master; grain goes on in final.py
    return (grain(x,fr,gr)*255+.5).astype(np.uint8)

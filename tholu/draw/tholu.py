"""THOLU: backlit leather-puppet engine for BhagavadGita Chronicles (2.5D, CPU, skia + OpenCV).
Every shape is a piece of dyed leather: ink outline, punched holes that let the lamp through, mottled skin.
Pieces are drawn once as sprites, then moved like real jointed puppets on depth planes in front of a real camera."""
import sys, math, os, functools, zlib
if sys.platform=='darwin' and 'DYLD_FALLBACK_LIBRARY_PATH' not in os.environ and sys.argv and sys.argv[0].endswith('.py'):   # Hindi letters need brew's fribidi: start again with its folder known
    os.environ['DYLD_FALLBACK_LIBRARY_PATH']='/opt/homebrew/lib:/usr/local/lib'; os.execv(sys.executable,[sys.executable]+sys.argv)
import numpy as np, cv2, skia as S
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); FONTS=HERE+'/fonts/'
INK='#1a0d0a'; HOLE='#ffeebb'; CREAM='#f7e2b0'; RED='#b3201f'; VERM='#d9431f'; OCHRE='#dd9427'; GOLD='#f2b233'; GREEN='#3d7d3b'; INDIGO='#22397c'; PEACOCK='#1c6f8d'; BROWN='#6b3a1f'
SAMP=S.SamplingOptions(S.FilterMode.kLinear,S.MipmapMode.kLinear)
tau=math.tau
# ------------------------------------------------------------------ colour and maths
def rgb(h,a=1.0):
    if isinstance(h,int): return S.ColorSetA(h,int(S.ColorGetA(h)*a))
    if not isinstance(h,str): h='#%02x%02x%02x'%tuple(int(max(0,min(255,v))) for v in h)
    h=h.lstrip('#'); return S.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(max(0,min(1,a))*255))
def tup(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def mix(a,b,t): a,b=tup(a),tup(b); return '#%02x%02x%02x'%tuple(int(round(x+(y-x)*max(0,min(1,t)))) for x,y in zip(a,b))
def clamp(x,a=0.,b=1.): return a if x<a else b if x>b else x
def lerp(a,b,t): return a+(b-a)*t
def ss(a,b,x): u=clamp((x-a)/(b-a if b!=a else 1e-9)); return u*u*(3-2*u)
def e_io(u): return u*u*u*(u*(6*u-15)+10)
def e_out(u): return 1-(1-u)**3
def e_in(u): return u**3
def e_back(u,s=1.7): u-=1; return u*u*((s+1)*u+s)+1
def e_spring(u,f=2.2,d=5.): return 1-math.exp(-d*u)*math.cos(tau*f*u)*(1-u)
EASE=dict(io=e_io,out=e_out,inn=e_in,back=e_back,lin=lambda u:u,spring=e_spring,hold=lambda u:0.)
def kf(t,keys,ease='io'):
    """keys: [(time,value or tuple[,ease into it]),...]"""
    if t<=keys[0][0]: return keys[0][1]
    for a,b in zip(keys,keys[1:]):
        if t<b[0]:
            u=EASE[b[2] if len(b)>2 else ease]((t-a[0])/max(1e-6,b[0]-a[0])); A,B=a[1],b[1]
            return tuple(lerp(x,y,u) for x,y in zip(A,B)) if isinstance(A,(tuple,list)) else lerp(A,B,u)
    return keys[-1][1]
@functools.lru_cache(None)
def _nz(seed): return np.random.default_rng(seed).uniform(-1,1,4096)
def nz(t,seed=0):
    a=_nz(seed); i=math.floor(t); f=t-i; f=f*f*(3-2*f); return a[i&4095]*(1-f)+a[(i+1)&4095]*f
def fbm(t,seed=0): return nz(t,seed)*.6+nz(t*2.1,seed+1)*.3+nz(t*4.3,seed+2)*.15
def pulse(t,t0,tau_=.18): return 0. if t<t0 else (t-t0)/tau_*math.exp(1-(t-t0)/tau_)
def rng(*k): return np.random.default_rng(zlib.crc32(repr(k).encode()))
# ------------------------------------------------------------------ paint helpers
def P(col=None,a=1.,w=None,blur=0,cap=True,blend=None,shader=None):
    p=S.Paint(AntiAlias=True)
    if col is not None: p.setColor(rgb(col,a))
    if w is not None: p.setStyle(S.Paint.kStroke_Style); p.setStrokeWidth(w)
    if w is not None and cap: p.setStrokeCap(S.Paint.kRound_Cap); p.setStrokeJoin(S.Paint.kRound_Join)
    if blur: p.setMaskFilter(S.MaskFilter.MakeBlur(S.kNormal_BlurStyle,blur))
    if blend: p.setBlendMode(getattr(S.BlendMode,'k'+blend))
    if shader: p.setShader(shader)
    return p
def lin(p0,p1,cols,pos=None): return S.GradientShader.MakeLinear([S.Point(*p0),S.Point(*p1)],[c if isinstance(c,int) else rgb(c) for c in cols],pos)
def rad(c,r,cols,pos=None): return S.GradientShader.MakeRadial(S.Point(*c),r,[c_ if isinstance(c_,int) else rgb(c_) for c_ in cols],pos)
# ------------------------------------------------------------------ paths
def sp(pts,closed=True,k=.5):
    """smooth curve through points; a point (x,y,1) is a sharp corner"""
    p=S.Path(); n=len(pts); p.moveTo(pts[0][0],pts[0][1]); m=n if closed else n-1
    def tan(i):
        q=pts[i%n]
        if len(q)>2 and q[2]: return (0,0)
        if not closed and i in(0,n-1): return (0,0)
        a,b=pts[(i-1)%n],pts[(i+1)%n]; return ((b[0]-a[0])*k/3*1.05,(b[1]-a[1])*k/3*1.05)
    for i in range(m):
        a,b=pts[i],pts[(i+1)%n]; d=math.hypot(b[0]-a[0],b[1]-a[1]); ta,tb=tan(i),tan(i+1)
        def cl(v): l=math.hypot(*v); mx=d*.45; return v if l<=mx or l==0 else (v[0]*mx/l,v[1]*mx/l)
        ta,tb=cl((ta[0]*2,ta[1]*2)),cl((tb[0]*2,tb[1]*2)); p.cubicTo(a[0]+ta[0],a[1]+ta[1],b[0]-tb[0],b[1]-tb[1],b[0],b[1])
    if closed: p.close()
    return p
def circ(x,y,r): p=S.Path(); p.addCircle(x,y,r); return p
def oval(x,y,rx,ry): p=S.Path(); p.addOval(S.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)); return p
def rrect(x0,y0,x1,y1,r): p=S.Path(); p.addRoundRect(S.Rect.MakeLTRB(x0,y0,x1,y1),r,r); return p
def poly(pts,closed=True):
    p=S.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if closed: p.close()
    return p
def join(*ps):
    o=ps[0]
    for q in ps[1:]: o=S.Op(o,q,S.PathOp.kUnion_PathOp)
    return o
def cut(a,b): return S.Op(a,b,S.PathOp.kDifference_PathOp)
def inset(path,d):
    o=S.Path(); q=S.Paint(Style=S.Paint.kStroke_Style,StrokeWidth=2*d,StrokeJoin=S.Paint.kRound_Join); q.getFillPath(path,o); return S.Op(path,o,S.PathOp.kDifference_PathOp)
def along(path,gap,off=0.):
    m=S.PathMeasure(path,False); out=[]
    while True:
        L=m.getLength()
        if L>gap*1.5:
            n=max(3,round(L/gap)); g=L/n
            for i in range(n):
                q,t=m.getPosTan((i+off)%n*g); out.append((q.x(),q.y(),math.degrees(math.atan2(t.y(),t.x()))))
        if not m.nextContour(): break
    return out
# ------------------------------------------------------------------ leather
@functools.lru_cache(None)
def mottle(seed=3,n=768):
    r=np.random.default_rng(seed); a=np.zeros((n,n),np.float32)
    for o,(g,w) in enumerate(((6,.30),(14,.26),(34,.20),(90,.14),(240,.10))):
        q=r.uniform(-1,1,(g,g)).astype(np.float32); q=np.pad(q,((0,1),(0,1)),mode='wrap'); a+=w*cv2.resize(q,(n,n),interpolation=cv2.INTER_CUBIC)
    v=np.clip(232+a*62+r.normal(0,3.5,(n,n)),120,255).astype(np.uint8); im=np.dstack([v,np.clip(v*.985,0,255).astype(np.uint8),np.clip(v*.95,0,255).astype(np.uint8),np.full_like(v,255)])
    return S.Image.fromarray(im.copy(order='C'),colorType=S.ColorType.kRGBA_8888_ColorType)
@functools.lru_cache(None)
def mshader(k=1.0): return mottle().makeShader(S.TileMode.kMirror,S.TileMode.kMirror,SAMP,S.Matrix.Scale(k,k))
def hole(c,x,y,r,ring=True,col=HOLE):
    if ring: c.drawCircle(x,y,r*1.55,P(INK,.75))
    c.drawCircle(x,y,r,P(col))
def dots(c,path,ins,gap,r,ring=True,col=HOLE,every=1):
    q=inset(path,ins) if ins>0 else path
    for i,(x,y,_) in enumerate(along(q,gap)):
        if i%every==0: hole(c,x,y,r,ring,col)
def rosette(c,x,y,r,cols=(RED,GOLD,GREEN),n=10,rot=0.,holes=True):
    """layered flower medallion, the signature ornament"""
    k=len(cols)
    for j,col in enumerate(cols):
        R=r*(1-.30*j); rr=R*math.sin(math.pi/n)*1.02
        for i in range(n):
            a=rot+tau*(i+.5*(j%2))/n; cx,cy=x+math.cos(a)*(R-rr),y+math.sin(a)*(R-rr); c.drawCircle(cx,cy,rr,P(col)); c.drawCircle(cx,cy,rr,P(INK,1,max(1.,r*.045)))
            if holes and j==0 and r>9: c.drawCircle(cx,cy,rr*.42,P(HOLE))
        c.drawCircle(x,y,R-rr,P(col))
    c.drawCircle(x,y,r*.24,P(HOLE if holes else GOLD)); c.drawCircle(x,y,r*.24,P(INK,1,max(1.,r*.06)))
def beads(c,pts,r,gap,col=GOLD,closed=False,ring=1.6):
    for x,y,_ in along(sp(pts,closed),gap): c.drawCircle(x,y,r,P(col)); c.drawCircle(x,y,r,P(INK,1,ring)); c.drawCircle(x-r*.25,y-r*.25,r*.32,P(HOLE))
def band(c,p0,p1,w,col,edge=GOLD,style='dots',step=None,ink=2.2):
    """decorated strap between two points"""
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L=math.hypot(dx,dy); c.save(); c.translate(*p0); c.rotate(math.degrees(math.atan2(dy,dx)))
    c.drawRect(S.Rect.MakeLTRB(0,-w/2,L,w/2),P(col)); step=step or w*.9; n=max(1,int(L/step)); s=L/n
    for i in range(n):
        x=(i+.5)*s
        if style=='dots': hole(c,x,0,w*.17,False)
        elif style=='tri': c.drawPath(poly([(x-s*.45,w*.36),(x,-w*.36),(x+s*.45,w*.36)]),P(edge));
        elif style=='chev': c.drawPath(poly([(x-s*.3,-w*.34),(x+s*.2,0),(x-s*.3,w*.34)],False),P(edge,1,w*.14))
        elif style=='bar': c.drawRect(S.Rect.MakeLTRB(x-s*.2,-w*.34,x+s*.2,w*.34),P(edge))
    for y in(-w/2,w/2): c.drawLine(0,y,L,y,P(edge,1,w*.16)); c.drawLine(0,y,L,y,P(INK,1,ink))
    c.restore()
def leather(c,path,col,ink=4.5,deco=None,dot=None,rim=None,shade=.55,light=None,tex=1.):
    """one piece of dyed hide. dot=(inset,gap,radius)  rim=(inset,width,colour)"""
    b=path.getBounds(); c.drawPath(path,P(col)); c.save(); c.clipPath(path,S.ClipOp.kIntersect,True)
    if light!=0: c.drawPaint(P(shader=rad((b.centerX()-b.width()*.12,b.centerY()-b.height()*.12),max(b.width(),b.height())*.72,[rgb(light or mix(col,'#ffe9b0',.42),.75),rgb(col,0)])))
    if deco: deco(c)
    c.drawPath(path,P(INK,shade,max(8.,min(b.width(),b.height())*.16),blur=max(3.,min(b.width(),b.height())*.06)))
    if tex: c.drawPaint(P('#ffffff',tex,blend='Multiply',shader=mshader()))
    c.restore()
    if rim: c.drawPath(inset(path,rim[0]),P(rim[2],1,rim[1])); c.drawPath(inset(path,rim[0]+rim[1]*.5),P(INK,1,1.6))
    if dot: dots(c,path,*dot)
    c.drawPath(path,P(INK,1,ink))
# ------------------------------------------------------------------ sprites
class Spr:
    __slots__=('img','r','k')
    def __init__(s,img,r,k): s.img,s.r,s.k=img,r,k
def make(x0,y0,x1,y1,k,fn):
    w,h=int(math.ceil((x1-x0)*k)),int(math.ceil((y1-y0)*k)); su=S.Surface.MakeRasterN32Premul(w,h); c=su.getCanvas(); c.clear(0); c.scale(k,k); c.translate(-x0,-y0); fn(c)
    return Spr(su.makeImageSnapshot().withDefaultMipmaps(),S.Rect.MakeXYWH(x0,y0,w/k,h/k),k)
def put(c,s,paint=None): c.drawImageRect(s.img,s.r,SAMP,paint)
class at:
    """with at(canvas,x,y,rot,sx,sy): nested puppet joints"""
    def __init__(s,c,x=0,y=0,r=0,sx=1,sy=None): s.c,s.a=c,(x,y,r,sx,sx if sy is None else sy)
    def __enter__(s):
        x,y,r,sx,sy=s.a; s.c.save(); s.c.translate(x,y)
        if r: s.c.rotate(r)
        if sx!=1 or sy!=1: s.c.scale(sx,sy)
        return s.c
    def __exit__(s,*a): s.c.restore()
def tint(col,a): return P('#ffffff') if not a else None
def haze(col,a,mul=(1,1,1)):
    """paint that sinks a layer into coloured air (a) and tints it (mul)"""
    r,g,b=[v/255 for v in tup(col)]; k=1-a; m=[mul[0]*k,0,0,0,r*a, 0,mul[1]*k,0,0,g*a, 0,0,mul[2]*k,0,b*a, 0,0,0,1,0]
    p=S.Paint(AntiAlias=True); p.setColorFilter(S.ColorFilters.Matrix(m)); return p
# ------------------------------------------------------------------ camera
class Cam:
    F=1500.
    def __init__(s,W,H,x=0,y=0,z=0,zoom=1.,roll=0.): s.W,s.H,s.x,s.y,s.z,s.zoom,s.roll=W,H,x,y,z,zoom,roll
    def k(s,Z): return s.F/max(60.,s.F+Z-s.z)*s.zoom
    def push(s,c,Z=0.):
        """enter the plane at depth Z (positive is farther away)"""
        c.save(); c.translate(s.W/2,s.H/2)
        if s.roll: c.rotate(s.roll)
        k=s.k(Z); c.scale(k,k); c.translate(-s.x,-s.y); return k
    def to(s,X,Y,Z=0.):
        k=s.k(Z); x,y=(X-s.x)*k,(Y-s.y)*k; a=math.radians(s.roll); return s.W/2+x*math.cos(a)-y*math.sin(a),s.H/2+x*math.sin(a)+y*math.cos(a)
def backdrop(c,cam,s,par=.10,z=.25,dy=0):
    """fill the frame with a sky sprite; it drifts a little against the camera"""
    k=max(cam.W/s.r.width(),cam.H/s.r.height())*max(1.09+abs(cam.roll)*.022,1.16*cam.zoom**z*(cam.F/(cam.F-cam.z*.25))); c.save(); c.translate(cam.W/2-cam.x*par,cam.H/2-cam.y*par+dy); c.rotate(cam.roll); c.scale(k,k); put(c,s); c.restore()
# ------------------------------------------------------------------ text (Devanagari shaped by raqm)
@functools.lru_cache(4096)
def text_img(s,font,size,fill='#ffffff',stroke=0,sfill=INK,glow=None):
    f=ImageFont.truetype(FONTS+font,size,layout_engine=ImageFont.Layout.RAQM); b=f.getbbox(s,stroke_width=stroke); m=stroke+6; w,h=b[2]-b[0]+2*m,b[3]-b[1]+2*m
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).text((m-b[0],m-b[1]),s,font=f,fill=tup(fill)+(255,),stroke_width=stroke,stroke_fill=tup(sfill)+(255,))
    a=np.asarray(im).astype(np.float32); a[...,:3]*=a[...,3:]/255; asc,desc=f.getmetrics()
    return S.Image.fromarray(a.astype(np.uint8).copy(order='C'),colorType=S.ColorType.kRGBA_8888_ColorType,alphaType=S.AlphaType.kPremul_AlphaType).withDefaultMipmaps(),w,h,m-b[0],m-b[1]+asc,f.getlength(s)
def text(c,s,x,y,font,size,fill='#ffffff',stroke=0,sfill=INK,align=.5,a=1.,q=2):
    im,w,h,ox,by,adv=text_img(s,font,int(size*q),fill,int(stroke*q),sfill); L=x-adv/q*align; c.drawImageRect(im,S.Rect.MakeXYWH(L-ox/q,y-by/q,w/q,h/q),SAMP,P('#ffffff',a)); return adv/q
def width(s,font,size): return text_img(s,font,int(size*2))[5]/2

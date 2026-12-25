"""English thumbnail for the sleep video, drawn at true 4K (3840x2160): python draw/thumb_en.py OUT.png [variant]"""
import sys,math
import tholu; _mk=tholu.make; tholu.make=lambda x0,y0,x1,y1,k,fn:_mk(x0,y0,x1,y1,k*2.,fn)      # every leather piece is cut at twice the size, so 4K stays sharp
import film_long as FL
from film_long import *
W4,H4=3840,2160; CAM=Cam(W4,H4,0,0,0,1.); t=5.
def layer(fn): su=S.Surface.MakeRasterN32Premul(W4,H4); q=su.getCanvas(); q.clear(0); fn(q); return su.makeImageSnapshot()
def lit(c,im,rims=(),sh=(0,40,38,.6)):
    if sh: p=S.Paint(ColorFilter=S.ColorFilters.Blend(rgb('#000000'),S.BlendMode.kSrcIn),ImageFilter=S.ImageFilters.Blur(sh[2],sh[2])); p.setAlphaf(sh[3]); c.drawImage(im,sh[0],sh[1],SAMP,p)
    for col,a,dx,dy,b in rims:
        p=S.Paint(ColorFilter=S.ColorFilters.Blend(rgb(col),S.BlendMode.kSrcIn)); p.setAlphaf(a)
        if b: p.setImageFilter(S.ImageFilters.Blur(b,b))
        c.drawImage(im,dx,dy,SAMP,p)
    c.drawImage(im,0,0,SAMP,S.Paint())
def background(c,kx,ky):
    """night on the left for the words, his light on the right"""
    c.drawPaint(P(shader=lin((0,0),(0,H4),['#060a2a','#0d1446','#141048','#0e0a2c'],[0,.45,.8,1.])))
    g=rng('thumbstars',3)
    for i in range(170):
        x,y,r,a=g.random(4); x*=W4*.62; y*=H4*.62; s=2.+6*r**4; f=clamp((math.hypot(x-kx,y-ky)-1300)/500); c.drawCircle(x,y,s*3,P('#9fb8ff',.14*f,blend='Plus')); c.drawCircle(x,y,s,P('#fff6da',(.35+.6*a)*f))
    c.drawPaint(P('#ffffff',1,shader=rad((kx,ky),2250,[rgb('#ffe9a6',1.),rgb('#ffc659',1.),rgb('#d98a34',.95),rgb('#8a4a3c',.80),rgb('#3b2358',.55),rgb('#0d1446',0)],[0,.20,.36,.56,.78,1.])))
    for i in range(24):
        b=tau*(i+.25)/24; w=.052 if i%2 else .030; R=2300; c.drawPath(poly([(kx,ky),(kx+math.cos(b-w)*R,ky+math.sin(b-w)*R),(kx+math.cos(b+w)*R,ky+math.sin(b+w)*R)]),P('#ffffff',1,shader=rad((kx,ky),R,[rgb('#fff2c0',.60),rgb('#ffd98a',.34),rgb('#ffc27a',.12),rgb('#ffc27a',0)],[0,.32,.66,1])))
def cavetop(c):
    """dark stone teeth along the top: we are inside the cave"""
    g=rng('teeth',11); pts=[(-60,-60,1)]; x=-60
    while x<W4+60: w=g.uniform(170,320); L=g.uniform(70,150)*(1. if x>2250 else .30); pts+=[(x+w*.15,8),(x+w*.5,8+L,1),(x+w*.85,12)]; x+=w
    pts+=[(W4+60,-60,1)]; leather(c,sp(pts),'#120e36',9,dot=(16,34,4.4),shade=.5)
def king(q,cx,y,s):
    """the sleeping king, head on the left under the words"""
    q.save(); q.translate(cx,y); q.scale(-s,s); put(q,slab('#4a4580',1080))
    with at(q,372,-84,-4): put(q,pillow('#8d2f3a'))
    sa=KINGOLD.sash; KINGOLD.sash=None
    with at(q,-40,-152,90,.92,.92): KINGOLD.draw(q,0,0,0,1.,eye=0,ua1=-13,fa1=0,ua2=-20,fa2=-4,th1=-2,sh1=0,ft1=-62,th2=-6,sh2=0,ft2=-62,head=-6,flip=-1,bags=0,mood=1.0,t=t)
    KINGOLD.sash=sa
    with at(q,-186,-146,0,.84,.90): put(q,bigblanket('#168a92'))
    q.restore()
def words(c,lines):
    for s,x,y,z,col in lines:
        for d,a,bl in((70,.45,34),(52,1.,0)):
            im,w,h,ox,by,adv=text_img(s,'Poppins-Black.ttf',int(z),'#0a0618',d,'#0a0618'); p=P('#ffffff',a)
            if bl: p.setImageFilter(S.ImageFilters.Blur(bl,bl))
            c.drawImageRect(im,S.Rect.MakeXYWH(x-ox,y-by+(26 if bl else 10),w,h),SAMP,p)
        im,w,h,ox,by,adv=text_img(s,'Poppins-Black.ttf',int(z),'#ffffff',0,'#ffffff'); c.saveLayer(None,None); c.drawImageRect(im,S.Rect.MakeXYWH(x-ox,y-by,w,h),SAMP,S.Paint())
        p=P(shader=lin((0,y-z*.72),(0,y),list(col))); p.setBlendMode(S.BlendMode.kSrcIn); c.drawPaint(p); c.restore()
def finish4(im):
    f=im.astype(np.float32); hi=cv2.resize(np.clip(f-150,0,255),(W4//8,H4//8),interpolation=cv2.INTER_AREA); f+=cv2.resize(cv2.GaussianBlur(hi,(0,0),14),(W4,H4))*.42
    x=np.clip(f*1.05/255,0,1); x=x+(x*x*(3-2*x)-x)*.34; g=(x@np.array([.114,.587,.299],np.float32))[...,None]; x=np.clip(g+(x-g)*1.10,0,1)
    yy,xx=np.mgrid[0:H4//8,0:W4//8].astype(np.float32); d=np.hypot((xx/(W4/8)-.56)*1.1,(yy/(H4/8)-.50)); v=cv2.resize(1-.42*np.clip((d-.42)/.42,0,1)**1.4,(W4,H4))[...,None]; x*=v
    b=cv2.GaussianBlur(x,(0,0),2.2); x=np.clip(x+(x-b)*.85,0,1); return (x*255+.5).astype(np.uint8)
def main(out,var='A'):
    kx,ky,ks=3040,1590,1.76; hx,hy=kx-20,ky-468*ks
    su=S.Surface.MakeRasterN32Premul(W4,H4); c=su.getCanvas(); background(c,hx,hy); cavetop(c)
    halo(c,CAM,0.,hx-1920,hy-1080,420,0,'#ffd86a',1.)
    pose=dict({**Actor.BASE,'ua1':25,'fa1':126,'hand1':'palm','ua2':-14,'fa2':20,'hand2':'open','mood':1.5,'head':7,'look':(.75,.55),'eye':.84,'wind':-.12,'flip':-1.,'t':t,'legs':False})
    K=layer(lambda q:KRISHNA.draw(q,kx,ky,0,ks,**pose)); lit(c,K,(('#ffe9a8',.9,0,0,16),('#fff3c8',1.,8,-8,0)),(0,0,0,0) and None)
    B=layer(lambda q:king(q,2030,2040,2.44)); lit(c,B,(('#ffd98a',1.,9,-11,0),),(0,46,40,.65))
    floor=sp([(-60,2112,1),(900,2100),(2000,2116),(3000,2098),(W4+60,2112,1),(W4+60,H4+60,1),(-60,H4+60,1)]); leather(c,floor,'#1a1540',9,dot=(18,34,5))
    a=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3].copy(); im=finish4(a); a=np.dstack([im,np.full((H4,W4),255,np.uint8)]).copy(order='C'); so=S.Surface(a,colorType=S.ColorType.kBGRA_8888_ColorType)
    words(so.getCanvas(),(("CAN\u2019T",150,600,590,('#ffffff','#e6edff')),('SLEEP?',150,1150,650,('#ffe75e','#ffb417')))); cv2.imwrite(out,a[...,:3]); print('ok',out,a.shape)
if __name__=='__main__': main(*sys.argv[1:])

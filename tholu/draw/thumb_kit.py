"""4K thumbnail pieces in the leather puppet look. Used by thumb_final.py"""
import sys,math
import tholu; _mk=tholu.make; tholu.make=lambda x0,y0,x1,y1,k,fn:_mk(x0,y0,x1,y1,k*2.,fn)
import film_long as FL
from film_long import *
from cast import sp_hand,sp_head,HEADS
W4,H4=3840,2160; CAM=Cam(W4,H4,0,0,0,1.); T0=5.
def layer(fn): su=S.Surface.MakeRasterN32Premul(W4,H4); q=su.getCanvas(); q.clear(0); fn(q); return su.makeImageSnapshot()
def lit(c,im,rims=(),sh=(0,40,38,.6),mul=None):
    if sh: p=S.Paint(ColorFilter=S.ColorFilters.Blend(rgb('#000000'),S.BlendMode.kSrcIn),ImageFilter=S.ImageFilters.Blur(sh[2],sh[2])); p.setAlphaf(sh[3]); c.drawImage(im,sh[0],sh[1],SAMP,p)
    for col,a,dx,dy,b in rims:
        p=S.Paint(ColorFilter=S.ColorFilters.Blend(rgb(col),S.BlendMode.kSrcIn)); p.setAlphaf(a)
        if b: p.setImageFilter(S.ImageFilters.Blur(b,b))
        c.drawImage(im,dx,dy,SAMP,p)
    c.drawImage(im,0,0,SAMP,haze('#000000',0,mul) if mul else S.Paint())
def nightsky(c,mx,my,mr,cols=('#050a2e','#0c1c5c','#183a8c','#1d4a9a'),hor=1250):
    c.drawPaint(P(shader=lin((0,0),(0,hor),list(cols)))); g=rng('ks',4)
    for i in range(210): x,y,r,a=g.random(4); x*=W4; y*=hor*.95; s=1.8+6*r**4; c.drawCircle(x,y,s*3.2,P('#9fb8ff',.16,blend='Plus')); c.drawCircle(x,y,s,P('#fff6da',.35+.65*a))
    if mr: [glow(c,mx,my,mr*k,'#bcd0ff',a) for k,a in((5.2,.30),(2.6,.55))]; c.save(); c.translate(mx,my); c.scale(mr/230,mr/230); put(c,moon(230)); c.restore()
def palace(c,x,y,s,a=.38,col='#12255f'): c.save(); c.translate(x,y); c.scale(s,s); put(c,city('#3f4f9a','#5a62b0','#f2b84a','#ffc14a',.95),haze(col,a,(.80,.86,1.1))); c.restore()
def lake(c,y,mx,cols=('#12306e','#0c1f52','#081640')):
    c.drawRect(S.Rect.MakeLTRB(0,y,W4,H4),P(shader=lin((0,y),(0,H4),list(cols)))); g=rng('lk',2)
    for i in range(150):
        u=g.random()**1.2; yy=y+14+u*(H4-y); w=(40+260*u)*g.uniform(.5,1.3); near=g.random()<.5; xx=mx+g.normal(0,120+260*u) if near else g.uniform(0,W4); c.drawPath(oval(xx,yy,w,3+5*u),P('#e8efff' if near else '#7fa4e8',(.55 if near else .18)*(1-u*.4)))
def flutepath(c,x0,y0,x1,y1,w=17):
    L=math.hypot(x1-x0,y1-y0); c.save(); c.translate(x0,y0); c.rotate(math.degrees(math.atan2(y1-y0,x1-x0))); leather(c,rrect(-26,-w/2,L,w/2,7),'#e0a03a',4,tex=0,shade=.3,light='#ffe9a8')
    for x in(6,L*.40,L*.80,L-14): c.drawRect(S.Rect.MakeLTRB(x-6,-w/2-2,x+6,w/2+2),P('#b3201f')); c.drawRect(S.Rect.MakeLTRB(x-6,-w/2-2,x+6,w/2+2),P(INK,1,2.4))
    for i in range(5): c.drawCircle(L*.47+i*L*.062,-1,3.2,P('#2a1207'))
    c.drawPath(sp([(L-4,0),(L+20,34),(L+6,70)],False),P(INK,1,7)); c.drawPath(sp([(L-4,0),(L+20,34),(L+6,70)],False),P('#e2557b',1,4)); rosette(c,L+6,76,14,('#e2557b',GOLD),8); c.restore()
def krishna_flute(q,x,y,s,flip=-1,eye=0.,head=5,mood=1.5):
    p=dict({**Actor.BASE,'ua1':66,'fa1':108,'ha1':-12,'hand1':'fist','ua2':88,'fa2':44,'ha2':0,'hand2':'fist','mood':mood,'head':head,'eye':eye,'wind':-.10,'flip':flip,'t':T0,'legs':False}); KRISHNA.draw(q,x,y,0,s,**p)
    with at(q,x,y,0,s*flip,s): flutepath(q,64,-404,372,-372); KRISHNA.arm(q,96,-292,66,108,-12,'fist')
def krishna_calm(q,x,y,s,flip=-1,eye=.5,head=9,**kw):
    KRISHNA.draw(q,x,y,0,s,**dict({**Actor.BASE,'ua1':25,'fa1':126,'hand1':'palm','ua2':-14,'fa2':20,'mood':1.5,'head':head,'look':(.7,.7),'eye':eye,'wind':-.12,'flip':flip,'t':T0,'legs':False},**kw))
def bigpillow(c,x,y,s,rot=0,col='#e9dcc0',trim='#c9341f',light='#fffaf0'):
    with at(c,x,y,rot,s): leather(c,sp([(-300,-20),(-270,-120),(-120,-150),(0,-140),(130,-152),(272,-118),(300,-16),(280,96),(140,122),(0,112),(-140,124),(-280,98)]),col,5.5,dot=(20,24,4),deco=lambda c:[rosette(c,-210+i*84+(j%2)*42,-92+j*62,14,(trim,GOLD),8,holes=False) for j in range(4) for i in range(6)],light=light,shade=.35); [rosette(c,sx*292,sy,24,(trim,GOLD,trim),9) for sx in(-1,1) for sy in(-104,82)]
def sleephead(q,x,y,s,rot,flip=1,who='kingold',mood=1.0):
    """a head resting on a pillow; origin = where the neck meets the shoulders"""
    act=KINGOLD if who=='kingold' else MODERN
    with at(q,x,y,rot,s*flip,s): put(q,sp_head(who)); act.face(q,{**Actor.BASE,'eye':0,'mood':mood,'bags':0,'brow':-.1})
def quilt(c,pts,col='#1f56b8',edge='#c9341f',flower=('#ffe08a','#f2b233'),step=112,ewid=44,light='#5f9cf0'):
    q=sp(pts); b=q.getBounds()
    def d(c):
        for i,x in enumerate(range(int(b.left())-60,int(b.right())+60,int(step*.62))): c.drawPath(sp([(x-50,b.top()-20),(x,b.centerY()),(x-30,b.bottom()+20)],False),P(INK,.26,8))
        for j,y in enumerate(range(int(b.top()),int(b.bottom())+40,int(step*.86))):
            for x in range(int(b.left())-step,int(b.right())+step,step): rosette(c,x+(j%2)*step/2,y,25,flower,8,holes=False)
    leather(c,q,col,11,deco=d,light=light); e=inset(q,ewid*.62); c.drawPath(e,P(edge,1,ewid)); [hole(c,x,y,7,False) for x,y,_ in along(e,46)]; c.drawPath(e,P(GOLD,.0)); c.drawPath(q,P(INK,1,11))
def words(c,lines,font='Poppins-Black.ttf',out=52,sh=.5,ocol='#060614'):
    for s,x,y,z,col in lines:
        for d,a,bl in((out+18,sh,34),(out,1.,0)):
            im,w,h,ox,by,adv=text_img(s,font,int(z),ocol,d,ocol); p=P('#ffffff',a)
            if bl: p.setImageFilter(S.ImageFilters.Blur(bl,bl))
            c.drawImageRect(im,S.Rect.MakeXYWH(x-ox,y-by+(26 if bl else 9),w,h),SAMP,p)
    for s,x,y,z,col in lines:
        im,w,h,ox,by,adv=text_img(s,font,int(z),'#ffffff',0,'#ffffff'); c.saveLayer(None,None); c.drawImageRect(im,S.Rect.MakeXYWH(x-ox,y-by,w,h),SAMP,S.Paint()); p=P(shader=lin((0,y-z*.74),(0,y+z*.05),list(col))); p.setBlendMode(S.BlendMode.kSrcIn); c.drawPaint(p); c.restore()
def finish4(im,con=.32,sat=1.10,vig=.40,cx=.55,cy=.5,exp=1.05,bloom=.42):
    f=im.astype(np.float32); hi=cv2.resize(np.clip(f-150,0,255),(W4//8,H4//8),interpolation=cv2.INTER_AREA); f+=cv2.resize(cv2.GaussianBlur(hi,(0,0),14),(W4,H4))*bloom
    x=np.clip(f*exp/255,0,1); x=x+(x*x*(3-2*x)-x)*con; g=(x@np.array([.114,.587,.299],np.float32))[...,None]; x=np.clip(g+(x-g)*sat,0,1); yy,xx=np.mgrid[0:H4//8,0:W4//8].astype(np.float32); d=np.hypot((xx/(W4/8)-cx)*1.1,(yy/(H4/8)-cy)); v=cv2.resize(1-vig*np.clip((d-.42)/.42,0,1)**1.4,(W4,H4))[...,None]; x*=v; b=cv2.GaussianBlur(x,(0,0),2.2); x=np.clip(x+(x-b)*.85,0,1); return (x*255+.5).astype(np.uint8)
def render(out,scene,lines,font='Poppins-Black.ttf',after=None,wout=52,wcol='#060614',**fin):
    su=S.Surface.MakeRasterN32Premul(W4,H4); c=su.getCanvas(); scene(c); a=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3].copy(); im=finish4(a,**fin); a=np.dstack([im,np.full((H4,W4),255,np.uint8)]).copy(order='C'); so=S.Surface(a,colorType=S.ColorType.kBGRA_8888_ColorType); q=so.getCanvas()
    if after: after(q)
    words(q,lines,font,wout,.5,wcol); cv2.imwrite(out,a[...,:3]); print('ok',out)

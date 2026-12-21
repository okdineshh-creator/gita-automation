import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sets import *
from sets import _newm
from bpy_extras.object_utils import world_to_camera_view as w2c
M4=V((.75,40,7.0)); MR=4.4
def persp(cam,p): 
    bpy.context.view_layer.update(); q=w2c(bpy.context.scene,cam.o,V(p)); return (q.x,1-q.y,q.z)
def path(t,keys):
    """smooth camera/pose keys [(t,(...)),...]"""
    if t<=keys[0][0]: return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<=b: u=ss((t-a)/(b-a)); return tuple(lerp(p,q,u) for p,q in zip(x,y))
    return keys[-1][1]
def skyline(seed,y,m,z0=-6.,s=1.,x0=-26,x1=26,win=None,dome=.35):
    R=random.Random(seed); P=[(x0,z0-14)]; x=x0; W=[]
    while x<x1:
        w=R.uniform(1.4,3.4)*s; h=z0+R.uniform(.4,2.6)*s; k=R.random()
        if k<dome:
            r=w*.42; c=x+w/2; P+=[(x,h),(c-r*1.12,h),(c-r*1.12,h+.25*s)]
            for i in range(17): a=math.pi*(1-i/16); q=r*(1+.10*math.sin(a*2) *(1 if a>1.57 else -1)); P.append((c+q*math.cos(a),h+.25*s+r*1.15*math.sin(a)**.85))
            P+=[(c+r*1.12,h+.25*s),(c+r*1.12,h),(x+w,h)]; j=len(P)-1; top=h+.25*s+r*1.15; i0=[i for i,p in enumerate(P) if abs(p[0]-c)<1e-6][-1:] 
            if i0: P[i0[0]:i0[0]+1]=[(c-.05*s,top-.02),(c-.02*s,top+.7*s),(c+.02*s,top+.7*s),(c+.05*s,top-.02)]
        elif k<dome+.25: P+=[(x,h),(x+w*.3,h),(x+w*.3,h+.5*s),(x+w*.55,h+.5*s),(x+w*.55,h),(x+w,h)]
        else: P+=[(x,h),(x+w,h)]
        for _ in range(R.randint(0,3)): W.append((x+R.uniform(.2,.8)*w,h-R.uniform(.3,1.6)*s))
        x+=w
    P.append((x1,z0-14)); noshadow(shape([P],m,.02,0,(0,y,0)))
    if win:
        for q in W: box((.16*s,.02,.24*s),win,(q[0],y-.06,q[1]))
class Room:
    """his bedroom: carved arch window, the Moon, wooden floor, half-started things lying around"""
    def __init__(s,day=False,table=True):
        fog('#1b1748',.035,1.5,(.02,1,.13),'#a0566e',10.); world('#0b0c22',.55); r='#ffcf86'; s.t0=0
        sk=sky(1400,1000,[(0,'#070a24'),(.30,'#141a52'),(.52,'#3a2470'),(.68,'#8a3568'),(.80,'#e0673c'),(1,'#ffb35e')],5,.55,'#1c1850',[(.512,.50,.21,'#ff9f6a',.42)],.9,260); s.sky=backdrop(sk,1.,90,z=14)
        s.moon=moonball(MR,M4,toon('#fff1c9','#c98a5a',(-.62,-.60,.42),.98,-.45,.80,.34,.24,mid='#eebd80',fg=False)); s.beam_m,s.beam=dyn('#ffd68a',5.)
        s.beamo=cyl(.075,24,s.beam_m,(M4.x,39,M4.z-MR-12+.25)); s.hit=ball(.55,s.beam_m,(M4.x,38.2,M4.z-MR+.15),(1,1,.35),3)
        for i,(y,z,c,q) in enumerate(((34,-7.2,'#4a2a66',1.5),(24,-5.4,'#2a1c50',1.15),(15,-3.9,'#120f30',.85))): skyline(i+3,y,toon(c,c,(0,-1,0),1.,fg=False),z,q,win=glow('#ffc065',2.4) if i else None)
        s.cl=[(cloudcard(11,'#d98a86',24,5.5,(-9.5,38,4.2),.75,.62),.22),(cloudcard(12,'#9a5a8c',24,6,(10.5,34,8.6),.7,.6),-.30),(cloudcard(13,'#6a56a0',20,4.2,(-8,30,11.2),.6,.5),.35)]; s.clx=[c.location.x for c,_ in s.cl]
        wall=ink('#1b1a3c',rim=r,rs=.8,L=(0,.6,.6),rough=.8,idv=0); trim=ink('#2a1a2c',rim=r,rs=2.2,rp=3.,L=(0,1,.3),rough=.5,idv=0); wood=ink('#2a140e',rim=r,rs=1.7,L=(0,1,.4),rough=.4,idv=0); s.wood=wood
        A=arch(.1,1.86,.72,1.92,.98); jl=(-1.72,1.05,-1.14,2.45); jr=(1.34,1.05,1.92,2.45)
        shape([rect(-3,0,3.2,3.7),A,rect(*jl),rect(*jr)],wall,.16,.012,(0,3.34,0)); A2=arch(.1,2.06,.62,1.92,1.10); shape([A2,A],trim,.05,.012,(0,3.16,0))
        for q in (jl,jr): shape([rect(*q)]+jali(*q),trim,.015,.003,(0,3.3,0)); 
        box((2.3,.34,.07),trim,(.1,3.1,.69),bev=.015)
        for x in (-2.7,2.8): box((.1,8,3.8),wall,(x,0,1.9))
        for i in range(9): box((6,.15,.18),wood,(0,3.0-i*.85,3.55),bev=.02)
        box((6,9,.05),wall,(0,0,3.72)); R=random.Random(3); F=[ink(c,rs=.12,rough=q,bump=.35,idv=0) for c,q in (('#1c0f0c',.20),('#241310',.26),('#170c0b',.17))]
        for i in range(26): box((.232,9,.06),F[i%3 if R.random()<.7 else 0],(-2.9+i*.24,-.6,-.032+R.uniform(-.0015,.0015)),(R.uniform(-.0006,.0006),R.uniform(-.004,.004),0),.004)
        # bed
        box((2.35,1.08,.16),wood,(.08,2.22,.32),bev=.02); box((2.28,1.02,.15),ink('#34305e',rim=r,rs=1.,L=(0,1,.5),rough=.9,idv=0),(.08,2.22,.455),bev=.06,seg=4); [cyl(.045,.32,wood,(x,y,.16)) for x in (-1.0,1.16) for y in (1.76,2.68)]
        hb=[(-.56,0),(.56,0),(.56,.62)]+[(.56*math.cos(a/20*math.pi),.62+.42*math.sin(a/20*math.pi)**.8) for a in range(1,20)]+[(-.56,.62)]; shape([hb,[(x*.72,.20+z*.66) for x,z in hb][::-1]],wood,.03,.01,(-1.14,2.22,.30),(math.pi/2,0,math.pi/2)); shape([[(x*.70,.20+z*.655) for x,z in hb]]+[q for q in jali(-.38,.24,.38,.80,.10,.8)],wood,.012,.002,(-1.14,2.22,.30),(math.pi/2,0,math.pi/2))
        s.pillow=ball(1,ink('#6a5f94',rim=r,rs=1.3,L=(0,1,.5),rough=.95,idv=0),(-.72,2.24,.60),(.25,.36,.105),5)
        # curtains
        cm=ink('#3a1a4e',rim='#ffb87a',rs=1.6,rp=2.2,L=(0,1,.2),rough=.9,idv=0,amb=.4); s.cur=[]
        for k,x in ((-1,-1.02),(1,1.24)): o=gridmesh(26,30,lambda u,v:np.stack([u*0,u*0,v],-1),cm); s.cur.append((o,k,x))
        # half-started life: dumbbells, books, guitar
        ir=ink('#15131f',rim=r,rs=2.,L=(0,1,.6),rough=.3,idv=0)
        for x,y,a in ((.80,1.02,.5),(1.02,.86,.9)):
            e=empty((x,y,.085)); e.rotation_euler=(0,0,a); cyl(.018,.30,ir,rot=(0,math.pi/2,0),parent=e); [cyl(.085-.012*j,.035,ir,(k*(.10+.038*j),0,0),(0,math.pi/2,0),parent=e,bev=.008) for k in (-1,1) for j in (0,1)]
        for i,(c,w,a) in enumerate((('#4a1420',.30,.1),('#14304a',.27,-.15),('#4a3414',.25,.3),('#1c3a2a',.22,.05))): box((w,.21,.045),ink(c,rim=r,rs=1.4,L=(0,1,.6),rough=.6,idv=0),(-1.06,.98,.025+i*.047),(0,0,a),.006)
        g=empty((1.72,2.72,0)); g.rotation_euler=(-.20,-.10,-.35); gm=ink('#4a200e',rim=r,rs=2.,L=(-.3,1,.5),rough=.25,idv=0); v,f,n=surf([ell((0,0,.26),(.21,.055,.20),0),ell((0,0,.55),(.16,.055,.16),.10),ell((0,-.05,.42),(.05,.06,.05),.01,None,1)],.012); me=bpy.data.meshes.new('g'); me.materials.append(gm); tomesh(me,v,f,n); obj(me,parent=g); box((.055,.03,.62),gm,(0,0,.98),bev=.008,parent=g); box((.085,.025,.17),gm,(0,.01,1.36),(-.15,0,0),.01,g)
        # low table
        s.TX,s.TY,s.TZ=-.06,.62,.335
        if table: box((1.02,.58,.05),wood,(s.TX,s.TY,s.TZ-.025),bev=.012); [box((.06,.06,.29),wood,(s.TX+a*.44,s.TY+b*.22,.145),bev=.01) for a in (-1,1) for b in (-1,1)]
        s.diya=empty((s.TX+.36,s.TY+.05,s.TZ)); lathe([(.0,.004),(.045,.006),(.072,.030),(.078,.046),(.066,.040),(.04,.020),(0,.016)],ink('#5a2412',rim=r,rs=1.6,L=(0,1,.6),rough=.6,idv=0),parent=s.diya); s.flame=ball(.016,glow('#ffb347',11.),(0,-.02,.075),(1,1,2.1),3,s.diya); s.fl=point((0,-.02,.10),2.6,'#ff9a45',.03,s.diya)
        # lantern
        s.lan=empty((-.80,1.35,3.45)); tube([(0,0,0),(0,0,-.62)],.006,ir,s.lan,poly=True); lm=glow('#ff9e3d',3.2); ball(.045,lm,(0,0,-.80),(1,1,1.4),3,s.lan)
        for a in range(8): q=a/8*6.283; tube([(0,0,-.60),(math.cos(q)*.10,math.sin(q)*.10,-.70),(math.cos(q)*.115,math.sin(q)*.115,-.84),(math.cos(q)*.05,math.sin(q)*.05,-.97)],.006,ir,s.lan)
        for z,rr in ((-.70,.10),(-.84,.115),(-.965,.05)): tube([(math.cos(a/16*6.283)*rr,math.sin(a/16*6.283)*rr,z) for a in range(16)],.007,ir,s.lan,cyc=True)
        cyl(.085,.07,ir,(0,0,-.625),r2=.02,parent=s.lan); point((0,0,-.80),2.2,'#ff9a45',.05,s.lan)
        # foreground leaves + hanging cloth
        dk=ink('#07060f',rim=r,rs=.8,L=(.3,1,.4),rough=.5,idv=0); R=random.Random(9); s.leaf=[]
        for i in range(11):
            a=lerp(-.9,1.25,i/10)+R.uniform(-.1,.1); L=R.uniform(.7,1.15); e=empty((-.70,-1.15,.62)); 
            def fn(u,v,a=a,L=L): w=(.085*np.sin(np.pi*np.clip(u,0,1)**.75))*(v*2-1); y=u*L; bend=y*y*.62; return np.stack([np.sin(a)*(y-bend*.25)+np.cos(a)*w,-.25*y*math.cos(i*2.1)+.05*np.abs(v*2-1),np.cos(a)*y-bend*.55+.02*np.abs(v*2-1)],-1)
            gridmesh(14,5,fn,dk,e); s.leaf.append((e,R.uniform(0,6)))
        cyl(.13,.62,dk,(-.70,-1.15,.31),r2=.17,bev=.02)
        s.dust=motes(130,(-1.6,-2.4,.1),(1.7,3.0,3.0),.0034,glow('#ffd9a0',4.),7); s.key=sun((-.05,-1,-.46),7.5,'#ffc98c',.8); s.fill=area((.6,-3.4,2.4),(0,1.5,.6),2.5,30,'#5c5cf0'); s.back=area((.1,2.95,2.0),(0,1.2,.5),1.3,24,'#ffc88a')
    def ambient(s,t):
        q=1+.10*math.sin(t*17)+.08*math.sin(t*29+1); s.flame.scale=(1,1,2.1*q); s.flame.location=(.004*math.sin(t*7),-.02,.075+.004*q); s.fl.data.energy=2.6*q
        for (c,v),x in zip(s.cl,s.clx): c.location.x=x+v*t
        s.lan.rotation_euler=(.045*math.sin(t*1.3),.06*math.sin(t*1.05+1),0); drift(s.dust,t,(.02,-.03,-.035),.10,(-1.6,-2.4,.1),(1.7,3.0,3.0))
        for e,p in s.leaf: e.rotation_euler=(.03*math.sin(t*.9+p),.035*math.sin(t*1.1+p*2),0)
        for o,k,x in s.cur:
            u,v=np.meshgrid(np.linspace(0,1,26),np.linspace(0,1,30),indexing='ij'); u=u.ravel(); v=v.ravel(); w=.30+.10*(1-v)*(.6+.4*math.sin(t*.8+k)); X=x+k*(u*w*(1-.55*np.exp(-((v-.42)/.10)**2)))-k*.03; Y=2.98-.045*np.sin(u*26+k+np.sin(t*.9+v*3)*.5)-(1-v)**1.5*(.10+.16*(.5+.5*math.sin(t*.75+k*2)))*(.4+.6*u); setarr(o.data,np.stack([X,Y,.06+v*3.35],-1)); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
QL=Matrix(((0,0,-1),(1,0,0),(0,-1,0))).to_quaternion()   # lying on his back, head to the left
def glowcloth(base,rim,rs,L,col,rad):
    m,g=_newm('gc'); p=g.n('BsdfPrincipled'); p.inputs['Base Color'].default_value=(*lin(base),1); p.inputs['Roughness'].default_value=.9; p.inputs['Sheen Weight'].default_value=.4; lw=g.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; geo=g.n('NewGeometry')
    vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Normal'],vm.inputs[0]); vm.inputs[1].default_value=V(L).normalized(); e=g.n('Emission'); e.inputs[0].default_value=(*lin(rim),1); g.ln(g.m('MULTIPLY',g.m('MULTIPLY',g.m('POWER',lw.outputs['Facing'],3.),g.m('ADD',g.m('MULTIPLY',vm.outputs['Value'],.7,cl=True),.25)),rs),e.inputs[1])
    ds=g.n('VectorMath',operation='DISTANCE'); g.ln(geo.outputs['Position'],ds.inputs[0]); q=g.m('DIVIDE',ds.outputs['Value'],rad); st=g.n('Value'); tc=g.n('TexCoord'); nz=g.n('TexNoise'); nz.inputs['Scale'].default_value=9; g.ln(tc.outputs['Object'],nz.inputs['Vector'])
    e2=g.n('Emission'); e2.inputs[0].default_value=(*lin(col),1); g.ln(g.m('MULTIPLY',g.m('MULTIPLY',g.m('EXPONENT',g.m('MULTIPLY',g.m('MULTIPLY',q,q),-1.)),st.outputs[0]),g.m('ADD',nz.outputs[0],.45)),e2.inputs[1]); a=g.n('AddShader'); g.ln(p.outputs[0],a.inputs[0]); g.ln(e.outputs[0],a.inputs[1]); b=g.n('AddShader'); g.ln(a.outputs[0],b.inputs[0]); g.ln(e2.outputs[0],b.inputs[1]); look_out(g,b.outputs[0],0.)
    def st_(v,c): st.outputs[0].default_value=v; ds.inputs[1].default_value=V(c)
    return m,st_
def look_out(g,sh,i): import look; look._out(g,sh,i,True)
class S_Bed:
    t0,t1=0.,5.
    def build(s):
        s.r=Room(table=True); s.b=Boy(L=(0,1,.6),rs=2.4,rim='#ffd08a',scarf='#8a2a1c'); s.bm,s.bg=glowcloth('#3d1546','#ffca86',1.6,(0,1,.6),'#7fb4ff',.30); s.bl=gridmesh(110,64,lambda u,v:np.stack([u*0,u*0,v],-1),s.bm)
        s.ph=empty((0,-.33,1.40),s.b.root); box((.074,.007,.148),ink('#08080c',rim='#ffffff',rs=.3),parent=s.ph,bev=.004); s.pm,s.pg=dyn('#9cc8ff',2.2); box((.066,.002,.138),s.pm,(0,.0045,0),parent=s.ph); s.pl=area((0,-.30,1.40),(0,0,1.40),.10,0,'#8fc0ff',parent=s.b.root); s.pl.rotation_euler=(math.radians(90),0,0); s.pl.rotation_euler=(V((0,1,0))).to_track_quat('-Z','Y').to_euler()
    def blanket(s,t,xe,cov):
        u,v=np.meshgrid(np.linspace(0,1,110),np.linspace(0,1,64),indexing='ij'); u=u.ravel(); v=v.ravel(); x=xe+(1.22-xe)*u; q=np.clip((v-.16)/.84,0,1); y=1.700+1.02*q; b=lambda c,w,h: h*np.exp(-((x-c)/w)**2); H=np.maximum.reduce([b(-.10,.34,.295),b(.22,.30,.275),b(.50,.24,.235+.012*math.sin(t*2)),b(.78,.11,.315+.02*env(t)),b(-.62,.20,.40*cov)+0*x])
        w=.205+.05*(x>.2); n=npnoise(np.stack([x,y,x*0+t*.03],-1).astype(np.float32),5.5,4,4); z=.535+H*np.exp(-((y-2.2)/w)**4*.8-((y-2.2)/w)**2*.35)+.016*n; fr=np.clip(1-v/.16,0,1); z=np.where(v<.16,z-(fr**1.4)*.36,z); y=y-.085*fr+.018*np.sin(x*17)*fr; edge=np.exp(-u/.018); z=z+.030*edge; setarr(s.bl.data,np.stack([x,y,z],-1))
    def update(s,t):
        s.r.ambient(t); cov=ss(seg(t,2.42,2.95)); drop=ss(seg(t,1.95,2.35)); xe=lerp(-.27,-.97,cov); s.blanket(t,xe,cov); br=.012*math.sin(t*2.4); yw=math.sin(3.14*clamp((t-.02)/.80)) if t<.82 else 0
        tk=talk(t) if t<2.5 else {}
        if yw>.05: tk=dict(mo=yw,jaw=yw,mw=.030)
        hy=lerp(-.40,-.20,drop); hz=lerp(1.36,1.08,drop)
        s.b.pose(loc=(.82,2.2,.625+br),quat=QL,head=(.34+.10*yw,.0,-.10),hL=(-.07,hy,hz-.02) if yw<.2 else (-.05,-.215,1.36),hR=(.045,hy+.01,hz),cL=.8,cR=.9,eL=(-1,-.2,-.6),eR=(1,-.2,-.6),fL=(-.10,.02,.06),fR=(.10,.0,.06),lid=(.18,.18) if yw>.3 else (lerp(.55,.12,drop),)*2,scarf_len=.12,scarf_dir=(0,.4,-1),t=t,**tk)
        s.ph.location=(0,lerp(-.40,-.21,drop),lerp(1.42,1.10,drop)); s.ph.rotation_euler=(lerp(.12,.0,drop),0,0); on=1-ss(seg(t,2.10,2.30)); s.pg(2.4*on); s.pl.data.energy=1.5*on; s.pl.location=s.ph.location+V((0,.02,0))
        for o in s.b.root.children_recursive: o.hide_render=cov>.55
        for o,*_ in s.r.dust: o.hide_render=t<.75
        fl=(ss(seg(t,3.05,3.18))*(.82+.18*math.sin(t*23)*math.sin(t*7))) if t>3 else 0; s.bg(1.9*fl*(1+.35*env(t)),(-.52,2.08,.86))
    def cam(s,t):
        p=(eo(clamp(t/1.05),3)); y=lerp(6.6,-2.75,p); x=lerp(.42,-.02,p); z=lerp(2.05,1.42,p); d=ss(seg(t,.6,5)); y+=.62*d; x+=.10*d; z-=.10*d; l=V((x,y,z)); f=(M4-l).normalized().lerp((V((.10,3.0,1.50-.10*d))-l).normalized(),ss(seg(t,.0,.75))).normalized()
        return dict(loc=l+hand(t,.35),tgt=l+f*4+hand(t+9,.25),lens=40,f=lerp(6,2.2,ss(seg(t,.2,.9))),focus=l+f*(lerp(30,(2.2-l.y)/max(.2,f.y),ss(seg(t,.15,.7)))))
    def post(s,t,cam): x,y,_=persp(cam,M4); return dict(ray=dict(c=(x,y),st=.30,th=.62,L=.50),exp=1.10,bl=.40,th=1.15,line=.30)
SCENES=[S_Bed]
def scene_at(t):
    for c in SCENES:
        if c.t0<=t<c.t1-1e-6: return c
    return None
_cur=[None,None,None]
def render(t,W=1080,H=1920,spp=16,path='/tmp/f.exr'):
    import post as PP; c=scene_at(t)
    if _cur[0] is not c: s=reset(spp); s.render.use_persistent_data=True; o=c(); o.build(); _cur[:]=[c,o,Cam()]
    s=bpy.context.scene; s.cycles.samples=spp; s.render.resolution_x,s.render.resolution_y=W,H; fr=int(round(t*30))+10; o,cm=_cur[1],_cur[2]; o.update(t); cm.apply(o.cam,t,fr); s.frame_set(fr); s.cycles.seed=fr; s.render.filepath=path; bpy.ops.render.render(write_still=True)
    a,i=PP.load(path); k=o.post(t,cm) if hasattr(o,'post') else {}; return PP.finish(a,i,fr,**k)
if __name__=='__main__':
    import cv2,time; W,H=int(sys.argv[1]),int(sys.argv[2]); spp=int(sys.argv[3]); out=sys.argv[4]; I=[]
    for x in sys.argv[5:]: q=time.time(); I.append(render(float(x),W,H,spp)[...,::-1]); print(x,round(time.time()-q,1),flush=True)
    cv2.imwrite(out,np.hstack(I))

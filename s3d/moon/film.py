import sys,os; sys.path[:0]=[os.getcwd(),os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine')]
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
    def __init__(s,day=False,table=True,leaf=(-.70,-1.15,.62,1.)):
        fog('#1b1748',.035,1.5,(.02,1,.13),'#a0566e',10.); world('#0b0c22',.55); r='#ffcf86'; s.t0=0
        sk=sky(1400,1000,[(0,'#070a24'),(.30,'#141a52'),(.52,'#3a2470'),(.68,'#8a3568'),(.80,'#e0673c'),(1,'#ffb35e')],5,.55,'#1c1850',[(.512,.50,.21,'#ff9f6a',.42)],.9,260); s.sky=backdrop(sk,1.,90,z=14)
        s.moon=moonball(MR,M4,toon('#fff1c9','#c98a5a',(-.62,-.60,.42),1.0,-.55,1.12,.30,.36,mid='#dba06c',fg=False)); s.beam_m,s.beam=dyn('#ffd68a',5.)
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
        s.TX,s.TY,s.TZ=.44,.62,.335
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
            a=lerp(-.9,1.25,i/10)+R.uniform(-.1,.1); L=R.uniform(.7,1.15); e=empty(leaf[:3]); e.scale=(leaf[3],abs(leaf[3]),abs(leaf[3])); 
            def fn(u,v,a=a,L=L): w=(.085*np.sin(np.pi*np.clip(u,0,1)**.75))*(v*2-1); y=u*L; bend=y*y*.62; return np.stack([np.sin(a)*(y-bend*.25)+np.cos(a)*w,-.25*y*math.cos(i*2.1)+.05*np.abs(v*2-1),np.cos(a)*y-bend*.55+.02*np.abs(v*2-1)],-1)
            gridmesh(14,5,fn,dk,e); s.leaf.append((e,R.uniform(0,6)))
        cyl(.13,leaf[2],dk,(leaf[0],leaf[1],leaf[2]/2),r2=.17,bev=.02)
        tb=Boy(res=.7,L=(0,1,.3),rs=2.6,rim='#ffe2a8',fog=False); tb.pose(**P(MOONSIT)); s.tiny=noshadow(obj(crowd_mesh(tb,ink('#120c1c',rim='#ffe2a8',rs=2.4,L=(0,1,.4),idv=0,fog=False)),None,M4+V((.30,-.42,.875)).normalized()*MR*.985,(-.05,0,.35),.62)); [bpy.data.objects.remove(o) for o in [tb.root]+list(tb.root.children_recursive)]
        s.dust=motes(130,(-1.6,-2.4,.1),(1.7,3.0,3.0),.0034,glow('#ffd9a0',4.),7); s.key=sun((-.05,-1,-.46),2.7,'#ffc98c',.8); s.fill=area((.6,-3.4,2.4),(0,1.5,.6),2.5,30,'#5c5cf0'); s.back=area((.1,2.95,2.0),(0,1.2,.5),1.3,24,'#ffc88a')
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
        w=.30-.07*np.exp(-((x+.62)/.2)**2); n=npnoise(np.stack([x,y,x*0+t*.03],-1).astype(np.float32),5.5,4,4); z=.535+H*np.exp(-((y-2.2)/w)**4*.8-((y-2.2)/w)**2*.35)+.016*n; fr=np.clip(1-v/.16,0,1); z=np.where(v<.16,z-(fr**1.4)*.36,z); y=y-.085*fr+.018*np.sin(x*17)*fr; edge=np.exp(-u/.018); z=z+.030*edge; setarr(s.bl.data,np.stack([x,y,z],-1))
    def update(s,t):
        s.r.ambient(t); cov=ss(seg(t,2.42,2.95)); drop=ss(seg(t,1.95,2.35)); xe=lerp(-.27,-.97,cov); s.blanket(t,xe,cov); br=.012*math.sin(t*2.4); yw=math.sin(3.14*clamp((t-.02)/.80)) if t<.82 else 0
        tk=talk(t) if t<2.5 else {}
        if yw>.05: tk=dict(mo=yw,jaw=yw,mw=.030)
        hy=lerp(-.40,-.20,drop); hz=lerp(1.36,1.08,drop)
        s.b.pose(loc=(.82,2.2,.605+br),quat=QL,head=(.34+.10*yw,.0,-.10),hL=(-.07,hy,hz-.02) if yw<.2 else (-.05,-.215,1.36),hR=(.045,hy+.01,hz),cL=.8,cR=.9,eL=(-1,-.2,-.6),eR=(1,-.2,-.6),fL=(-.10,.02,.06),fR=(.10,.0,.06),lid=(.18,.18) if yw>.3 else (lerp(.55,.12,drop),)*2,scarf_len=.12,scarf_dir=(0,.4,-1),t=t,**tk)
        s.ph.location=(0,lerp(-.40,-.21,drop),lerp(1.42,1.10,drop)); s.ph.rotation_euler=(lerp(.12,.0,drop),0,0); on=1-ss(seg(t,2.10,2.30)); s.pg(2.4*on); s.pl.data.energy=1.5*on; s.pl.location=s.ph.location+V((0,.02,0))
        for o in s.b.root.children_recursive: o.hide_render=cov>.55
        for o,*_ in s.r.dust: o.hide_render=t<.75
        s.r.key.data.energy=lerp(2.7,.9,ss(seg(t,2.75,3.3))); fl=(ss(seg(t,3.05,3.18))*(.82+.18*math.sin(t*23)*math.sin(t*7))) if t>3 else 0; s.bg(1.9*fl*(1+.35*env(t)),(-.52,2.08,.86))
    def cam(s,t):
        p=(eo(clamp(t/1.05),3)); y=lerp(6.6,-2.75,p); x=lerp(.42,-.02,p); z=lerp(2.05,1.42,p); d=ss(seg(t,.6,5)); y+=.62*d; x+=.10*d; z-=.10*d; q=ss(seg(t,2.80,3.42)); y+=.95*q+.22*seg(t,3.42,5.); x+=-.44*q; z-=.10*q; l=V((x,y,z)); tg=V((.10,3.0,1.31-.10*d)).lerp(V((-.36,2.4,.93)),q); f=(M4-l).normalized().lerp((tg-l).normalized(),ss(seg(t,.0,.75))).normalized()
        return dict(loc=l+hand(t,.35),tgt=l+f*4+hand(t+9,.25),lens=40,f=lerp(6,2.2,ss(seg(t,.2,.9))),focus=l+f*(lerp(30,(2.2-l.y)/max(.2,f.y),ss(seg(t,.15,.7)))))
    def post(s,t,cam): x,y,_=persp(cam,M4); return dict(ray=dict(c=(x,y),st=.20,th=.62,L=.48),exp=1.14,bl=.40,th=1.15,line=.10)
NEU=dict(loc=(0,0,0),rz=0.,pel=(0,0,.856),prot=(0,0,0),chest=(0,0,0),head=(0,0,0),hL=(-.23,-.06,.74),hR=(.23,-.06,.74),cL=.3,cR=.3,eL=(-.6,.5,-.6),eR=(.6,.5,-.6),fL=(-.09,0,.05),fR=(.09,0,.05),kL=(-.1,-1,.1),kR=(.1,-1,.1),tL=(-.15,-1,0),tR=(.15,-1,0),lid=(.8,.8),look=(0,0),brow=0.,smile=0.,scarf_len=.62,scarf_dir=(.3,1,-.2),wind=0.)
def P(base=None,**k): d=dict(base or NEU); d.update(k); return d
def mp(a,b,u):
    o={}
    for k in a: x,y=a[k],b.get(k,a[k]); o[k]=tuple(lerp(p,q,u) for p,q in zip(x,y)) if isinstance(x,tuple) else lerp(x,y,u)
    return o
def act(t,keys):
    """[(t0,dur,pose,ease)] -> blended pose; each key eases in from the one before"""
    p=dict(keys[0][2])
    for q in keys[1:]:
        if t<q[0]: break
        u=clamp((t-q[0])/q[1]); p=mp(p,q[2],(q[3] if len(q)>3 else ss)(u))
    return p
SIT=P(pel=(0,.02,.135),prot=(.16,0,0),chest=(.14,0,0),head=(.18,0,0),fL=(.15,-.26,.045),fR=(-.14,-.18,.045),kL=(-1,-.45,.30),kR=(1,-.45,.30),tL=(.8,-.5,0),tR=(-.8,-.5,0),hL=(-.24,-.26,.20),hR=(.24,-.26,.20),cL=.5,cR=.5)
LAZY=P(SIT,prot=(.42,0,0),chest=(.42,0,.05),head=(.10,.55,.35),hL=(-.02,-.52,.385),hR=(.10,-.50,.385),lid=(.25,.25),cL=.7,cR=.7,eL=(-1,.1,-.3),eR=(1,.1,-.3))
LEAN=P(SIT,prot=(.34,0,0),chest=(.24,0,0),head=(.12,0,0),hL=(-.13,-.44,.375),hR=(.15,-.42,.375),lid=(1,1),brow=.6)
REACH=P(LEAN,prot=(.46,0,0),chest=(.26,0,0),hL=(-.07,-.60,.365),hR=(.08,-.57,.365),cL=.25,cR=.25)
SHRUG=P(SIT,prot=(.05,0,0),chest=(-.06,0,.10),head=(.05,.28,-.35),hL=(-.36,-.30,.60),hR=(.36,-.28,.60),cL=.08,cR=.08,eL=(-.4,.7,-.8),eR=(.4,.7,-.8),brow=.7,lid=(.6,.6))
CHIN=P(SIT,prot=(.40,0,0),chest=(.30,0,0),head=(-.05,.20,0),hL=(-.045,-.40,.56),hR=(.12,-.50,.375),cL=.95,cR=.5,eL=(-.6,-.5,-.9),lid=(.5,.5))
UP=P(loc=(-.10,0,0),prot=(.05,0,0),chest=(-.18,0,0),head=(-.05,0,-.2),hL=(-.42,-.28,1.50),hR=(.40,-.22,1.54),cL=.1,cR=.1,eL=(-1,.2,-.3),eR=(1,.2,-.3),fL=(-.15,-.08,.05),fR=(.15,.10,.05),lid=(1,1),brow=.5,scarf_dir=(.3,1,.2))
RANT=P(UP,loc=(-.02,0,0),prot=(.26,0,0),chest=(.20,0,.25),head=(.12,0,.1),hL=(-.10,-.58,.98),hR=(.36,-.34,1.10),cL=.05,cR=.3,fL=(-.10,-.24,.05),fR=(.13,.12,.05))
RANT2=P(RANT,chest=(.10,0,-.35),hL=(-.34,-.30,1.16),hR=(.12,-.56,1.02),head=(.05,.12,-.1))
def cards(st): 
    m,g=_newm('mixcard'); return m,g
MOONSIT=P(pel=(0,.05,.13),prot=(-.16,0,0),chest=(.10,0,0),head=(-.14,0,.10),fL=(-.12,-.52,.05),fR=(.14,-.40,.05),kL=(-.2,-1,1.4),kR=(.3,-1,1.4),hL=(-.30,.30,.05),hR=(.12,-.30,.42),cL=.15,cR=.5,lid=(.8,.8),scarf_dir=(.5,1,-.15),scarf_len=.8,wind=.35)
class Sky:
    """day and night wheel outside the window"""
    def __init__(s,r):
        s.r=r; day=sky(1000,760,[(0,'#1f6fc8'),(.36,'#5fa8e4'),(.56,'#f7c9a0'),(.72,'#ff9a5c'),(1,'#f0603c')],21,.7,'#ffd9b8',None,.8); im=img('day',day); m,g=_newm('day'); m.cycles.emission_sampling='NONE'; t=g.n('TexImage'); t.image=im; e=g.n('Emission'); g.ln(t.outputs[0],e.inputs[0]); tr=g.n('BsdfTransparent'); mx=g.n('MixShader'); g.ln(tr.outputs[0],mx.inputs[1]); g.ln(e.outputs[0],mx.inputs[2]); o=g.n('OutputMaterial'); g.ln(mx.outputs[0],o.inputs[0]); s.mx=mx.inputs[0]
        s.card=noshadow(plane(80,105,m,(0,60,14),(math.pi/2,0,0))); s.sm,s.ss_=dyn('#fff3c8',0); s.sun=noshadow(ball(3.4,s.sm,(0,50,0),1,4)); r.beamo.hide_render=r.hit.hide_render=True
    def at(s,c):
        """c: 0 = Moon in the window, .5 = Sun in the window, 1 = next night"""
        r=s.r; c=c%1.; a=c*6.283; day=ss((math.cos(a+math.pi)+.25)/.75); s.mx.default_value=day; s.card.hide_render=day<.004
        q=lambda ph,y:(M4.x+34*math.sin(ph),y,-17+math.cos(ph)*(M4.z+17)); r.moon.location=q(-a,40); ph=math.pi-a; s.sun.location=q(ph,50); up=math.cos(ph)>.2; s.sun.hide_render=not up; s.ss_(4.5 if up else 0)
        k=ph if day>.5 else -a; k=max(-1.1,min(1.1,math.atan2(math.sin(k),math.cos(k)))); r.key.rotation_euler=V((-.05-1.5*math.sin(k),-1,-.46-.22*(1-math.cos(k)))).to_track_quat('-Z','Y').to_euler(); dim=abs(day-.5)*2; r.key.data.energy=lerp(2.7,5.5,day)*(.12+.88*dim)*(math.cos(k)*.8+.2); r.key.data.color=mix(lin('#ffc98c'),lin('#ffdfae'),day); r.fill.data.energy=lerp(30,58,day); r.fill.data.color=mix(lin('#5c5cf0'),lin('#b98cff'),day)
        for c_,_ in r.cl: c_.hide_render=day>.5
class Folder:
    """one real sheet that really folds: every fold halves it and doubles it"""
    F=(9.25,10.75,12.25); D=.26
    def __init__(s,loc,W=.27,H=.21,st=2.3):
        s.root=empty(loc); s.W,s.H=W,H; s.m=paper(st); s.a=gridmesh(14,3,lambda u,v:np.stack([u,v,u*0],-1),s.m,s.root); s.b=gridmesh(2,2,lambda u,v:np.stack([u,v,u*0],-1),s.m,s.root); s.th=box((1,1,1),paper(st*.8),parent=s.root); s.l=point((0,0,.10),5,'#ffb75e',.07,s.root); s.rm,s.rs=dyn('#ffdf9a',0,add=True); s.rg=ring(s.rm,(0,0,.004),w=.10,parent=s.root)
    def at(s,t,glow=1.):
        w,h=s.W,s.H; off=V((0,0,0)); k=0; u=0; axis=0; fl=0.
        for i,f in enumerate(s.F):
            if t>=f+s.D: k=i+1; w,h=(w/2,h) if i%2==0 else (w,h/2); q=1-eo((t-f-s.D)/.30); off=V((-w/2*q,0,0)) if i%2==0 else V((0,h/2*q,0)); fl=max(0,1-(t-f-s.D)/.40)
            elif t>=f: u=(t-f)/s.D; axis=i%2
        L,B=(w/2,h) if axis==0 else (h/2,w); n=14; tq=np.linspace(0,1,n); th=np.pi*np.array([ss(clamp(u*1.5-.5*x)) for x in tq]); ds=L/(n-1); px=np.concatenate([[0],np.cumsum(np.cos(th[1:])*ds)]); pz=np.concatenate([[0],np.cumsum(np.sin(th[1:])*ds)])+.0012+.0016*2**k; V_=np.repeat(np.linspace(-B/2,B/2,3)[None],n,0); PX=np.repeat(px[:,None],3,1); PZ=np.repeat(pz[:,None],3,1)
        A=np.stack([PX,V_,PZ],-1) if axis==0 else np.stack([V_,-PX,PZ],-1); C=np.array([(-L,-B/2),(-L,B/2),(0,-B/2),(0,B/2)]); C=C if axis==0 else np.stack([C[:,1],-C[:,0]],-1); z0=.0010+.0016*2**k
        for o,q in ((s.a,A.reshape(-1,3)),(s.b,np.concatenate([C,np.full((4,1),z0)],1))): setarr(o.data,q+np.array(off))
        T=.0016*2**k; s.th.scale=(w*.995,h*.995,T); s.th.location=off+V((0,0,T/2)); s.th.hide_render=k==0; s.l.data.energy=5*glow*(1+2.4*fl); s.l.location=off+V((0,0,.10)); r=.05+.85*(1-fl)**.6; s.rg.scale=(r,r,1); s.rs(5*fl**2); s.rg.hide_render=fl<=0; s.tip=s.root.location+off+(V((px[-1],0,pz[-1])) if axis==0 else V((0,-px[-1],pz[-1]))); return k,fl
class S_Paper:
    t0,t1=5.,14.5
    def build(s):
        s.r=Room(leaf=(.62,-1.05,.12,-.62)); s.sk=Sky(s.r); s.pc=V((s.r.TX-.25,s.r.TY-.02,s.r.TZ+.001)); s.f=Folder(s.pc); s.b=Boy(L=(.2,1,.55),rs=2.6,rim='#ffd08a',scarf='#b83a1c'); s.up=area((s.pc.x-.05,.45,.46),(s.r.TX-.80,.62,.95),.35,0,'#ffb35a')
        s.fly=gridmesh(12,10,lambda u,v:np.stack([(u-.5)*.27,(v-.5)*.21,u*0],-1),s.f.m); s.g0=arr(s.fly.data).copy(); s.fl=point((0,0,0),4,'#ffb75e',.08,s.fly); s.r.beamo.hide_render=False
        box((.075,.15,.009),ink('#0a0a12',rim='#cfe0ff',rs=1.2,L=(0,1,.5)),(s.r.TX+.02,s.r.TY+.18,s.r.TZ+.005),(0,0,.5),.004)
    def update(s,t):
        s.r.ambient(t); c=ss(seg(t,9.75,10.55))+ss(seg(t,11.45,12.10)); s.sk.at(c); s.r.beam(5*(1-ss(seg(t,5.0,5.7)))); s.r.beamo.hide_render=t>5.7
        land=7.15; fly=t<land; s.fly.hide_render=not fly; s.fl.hide_render=not fly
        for o in (s.f.a,s.f.b,s.f.th,s.f.l,s.f.rg): o.hide_render=fly
        if fly:
            u=seg(t,5.15,land); q=1-(1-u)**1.35; p=V((.55,2.9,2.35)).lerp(s.pc,q)+V((math.sin(u*9.2)*.34*(1-u)**.8,0,math.sin(u*18.4)*.045*(1-u))); s.fly.location=p; s.fly.rotation_euler=(math.cos(u*9.2+.4)*.50*(1-u),math.cos(u*9.2)*.85*(1-u)**.7,u*2.2*(1-u)); X=s.g0.copy(); X[:,2]=.022*(1-u)*np.sin(X[:,0]*13+t*7)+.016*(1-u)*np.sin(X[:,1]*15-t*5); setarr(s.fly.data,X); s.fly.hide_render=t<5.15; s.fl.hide_render=t<5.15; k,fl=0,0
        else: k,fl=s.f.at(t)
        s.up.data.energy=0 if fly else 5.5+9*fl; W=lambda v:(-(v[1]+.0),0) # world->local helper below
        A=[(0,1,LAZY),(5.75,.6,P(LAZY,prot=(.26,0,0),chest=(.12,0,0),head=(-.22,.05,.10),lid=(.8,.8),brow=.5)),(6.7,.5,LEAN),(7.45,.5,REACH),(8.6,.4,LEAN),(9.02,.22,REACH),(9.62,.25,LEAN),(10.02,.20,SHRUG,back),(10.50,.25,REACH),(11.12,.25,CHIN),(11.95,.22,REACH),(12.60,.25,LEAN),(12.98,.26,UP,back),(13.33,.16,RANT,back),(13.58,.16,RANT2),(13.80,.18,UP,back),(14.15,.22,RANT)]
        p=act(t,A); st=ss(seg(t,12.98,13.24)); br=.010*math.sin(t*3.2); p['loc']=(s.r.TX-.87-.10*st+p['loc'][0],s.r.TY-.02,0); p['chest']=(p['chest'][0]+br,)+tuple(p['chest'][1:])
        for a,b in zip(Folder.F,(9.5,11.,12.5)):   # the near hand carries the fold
            if a-.10<t<b+.02: tip=s.f.tip-V(p['loc']); h=(tip.y,-tip.x,tip.z+.018); g=ss(seg(t,a-.10,a)); p['hL']=tuple(lerp(x,y,g) for x,y in zip(p['hL'],h)); p['cL']=.5
        if t>13: p['chest']=(p['chest'][0]+.10*env(t),)+tuple(p['chest'][1:]); p['wind']=.5
        p['rz']=math.pi/2; s.b.pose(t=t,**p,**(talk(t) if 13<t<14.5 else {}))
    def cam(s,t):
        L,T=_split(path(t,[(5.,(.14,-2.95,1.34,.08,1.2,1.10)),(7.3,(.10,-2.20,1.16,.06,.9,.76)),(8.95,(.08,-1.72,1.02,.08,.62,.58)),(9.02,(.04,-1.80,1.02,.06,.62,.58)),(12.9,(.18,-1.94,.98,.04,.62,.59)),(13.3,(.10,-2.70,1.06,-.06,.62,.84)),(14.5,(.02,-2.90,1.10,-.10,.62,.86))]))
        k=sum((shake(t,a,.010,.3) for a in (9.5,11.,12.5)),V())+shake(t,13.02,.03,.5); return dict(loc=V(L)+hand(t,.40)+k,tgt=V(T)+hand(t+9,.25)+k*.5,lens=40,f=2.4,focus=s.fly.location if 5.3<t<7.0 else (.0,.60,.55))
    def post(s,t,cam): x,y,_=persp(cam,s.r.moon.location if s.r.key.data.energy and s.sk.sun.hide_render else s.sk.sun.location); d=s.sk.mx.default_value; return dict(ray=dict(c=(x,y),st=.22+.16*d,th=.70,L=.50),exp=1.14,bl=.42,th=1.12,line=.12)
def _split(v): return v[:3],v[3:6]
class S_Book:
    t0,t1=14.5,17.5
    def build(s):
        s.r=Room(leaf=(3,3,.1,.1)); s.sk=Sky(s.r); s.b=Boy(L=(.2,1,.55),rs=2.6,rim='#ffd08a',scarf='#b83a1c'); z=s.r.TZ; s.pc=V((s.r.TX-.10,s.r.TY-.10,z)); s.blk=box((.12,.155,.034),paper(2.3,stripes=260),s.pc+V((0,0,.017)),(0,0,.22),.0015); s.sw=Swirl(24,(.10,.13,.0008),paper(.95),.22,14.50,.42,.034,.30,5,s.pc,1.4,.0); point(s.pc+V((0,-.02,.13)),4.2,'#ffb75e',.06)
        cv=ink('#4a0f14',rim='#ffc070',rs=1.8,L=(0,1,.6),rough=.45,idv=0); pg=ink('#a8835a',rim='#ffe0b0',rs=.8,L=(0,1,.4),rough=.9,idv=0,bump=.5); e=empty(s.pc+V((.215,.03,0))); e.rotation_euler=(0,0,-.30); gd=glow('#ffb54a',.9)
        box((.165,.225,.004),cv,(0,0,.002),bev=.0015,parent=e); box((.165,.225,.004),cv,(0,0,.032),bev=.0015,parent=e); box((.156,.215,.026),pg,(.002,0,.017),parent=e); cyl(.017,.225,cv,(-.082,0,.017),(math.pi/2,0,0),parent=e); shape([rect(-.066,-.098,.066,.098),rect(-.061,-.093,.061,.093)],gd,.0003,0,(0,0,.0345),(0,0,0),e); s.star=shape([[(math.cos(a/8*3.1416)*(.036 if a%2 else .018),math.sin(a/8*3.1416)*(.036 if a%2 else .018)) for a in range(16)]],gd,.0003,0,(0,.02,.0345),(0,0,0),e)
    def update(s,t):
        s.r.ambient(t); s.sk.at(.0); w=ss(seg(t,16.60,16.80))-ei(seg(t,17.08,17.26),2)
        p=P(head=(-.12,.0,-.35),hL=(lerp(-.62,-.50,w),lerp(.16,-.34,w),lerp(1.12,1.22,w)),hR=(.12,-.17,1.00),cL=lerp(.35,.75,w),cR=.6,eL=(-1,.2,-.2),eR=(1,-.2,-.6),fL=(-.30,.10,.10),fR=(.12,.0,.06),kL=(-.6,-1,.1),lid=(0,0),scarf_dir=(-.8,.5,-.2),scarf_len=.7); p['loc']=(1.02,2.05,.640+.006*math.sin(t*2.2)); s.b.pose(t=t,quat=QL,**p); g=lerp(.10,1.,back(seg(t,14.66,15.02),1.6)); s.blk.scale=(1,1,g); s.blk.location.z=s.pc.z+.017*g; s.sw.at(t)
    def cam(s,t): u=ss(seg(t,14.3,17.7)); return dict(loc=V((lerp(.66,.40,u),lerp(-.72,-.90,u),lerp(.50,.60,u)))+hand(t,.12),tgt=V((lerp(.40,.31,u),.62,lerp(.455,.50,u)))+hand(t+9,.06),lens=lerp(50,45,u),f=lerp(1.9,1.6,u),focus=V((.36,.50,.36)).lerp(V((.0,2.0,.8)),ss(seg(t,16.35,16.70))))
    def post(s,t,cam): x,y,_=persp(cam,M4); return dict(ray=dict(c=(x,y),st=.20,th=.70,L=.5),exp=1.16,bl=.42,th=1.12,line=0)
class S_Cup:
    t0,t1=21.5,23.5
    def build(s):
        s.r=Room(leaf=(3,3,.1,.1)); s.sk=Sky(s.r); s.b=Boy(L=(.6,1,.55),rs=2.8,rim='#ffd9a0',scarf='#c8401c'); z=s.r.TZ; s.pc=V((s.r.TX-.12,s.r.TY-.08,z)); m=paper(2.5,stripes=330); s.tw=Tower(.085,.105,.0125,10,m,.035,3,s.pc); s.sw=Swirl(70,(.085,.105,.0008),m,.34,21.62,.62,.115,.42,5,s.pc,1.5,.0); s.l=point(s.pc+V((0,-.03,.17)),6,'#ffb75e',.06)
        cl=ink('#7a3014',rim='#ffd9a0',rs=1.9,L=(.7,.8,.5),rough=.5,idv=0,bump=.15); e=empty(s.pc+V((.155,.045,0))); lathe([(0,.002),(.026,.002),(.030,.010),(.029,.030),(.034,.062),(.041,.092),(.0435,.104),(.0395,.104),(.036,.088),(.030,.050),(0,.045)],cl,parent=e); cyl(.0375,.004,ink('#8a4a1c',rim='#ffd0a0',rs=.4,rough=.1,idv=0),(0,0,.092),parent=e); s.st=[]
        for i in range(5): m2,g=dyn('#ffe6c8',.16,add=True); s.st.append((gridmesh(24,3,lambda u,v:np.stack([v*.01,v*0,u],-1),m2,e),g,i*1.7))
        for i in range(3): e2=empty(s.pc+V((.30+.055*i,-.03-.05*(i%2),0))); cyl(.034,.010,ink('#c98a45',rim='#ffe0b0',rs=.9,L=(.7,.8,.5),rough=.8,idv=0,bump=.6),(0,0,.005+.0*i),bev=.003,parent=e2)
    def update(s,t):
        s.r.ambient(t); s.sk.at(lerp(.40,.45,seg(t,21.5,23.5))); h=.118*eo(seg(t,21.62,22.42),2); s.tw.grow(max(.012,h)); s.sw.at(t); s.l.data.energy=6+7*(1-seg(t,21.6,22.6)); s.l.location.z=s.pc.z+.06+h
        for o,g,p in s.st: u=np.repeat(np.linspace(0,1,24),3); v=np.tile([-1,0,1],24); w=.0065*(1+u*1.6)*np.sin(np.pi*u)**.6; setarr(o.data,np.stack([.012*math.sin(p)+.020*u*np.sin(u*7-t*2.6+p)+v*w*math.cos(p+t*.6),.012*math.cos(p)+.012*u*np.cos(u*6-t*2.1+p)+v*w*math.sin(p+t*.6),.095+u*.17],-1)); g(.12+.05*math.sin(t*2+p))
        p=act(t,[(0,1,LAZY),(21.72,.30,P(LEAN,head=(-.08,0,.05),brow=1.,lid=(1,1)),back),(22.7,.4,P(LEAN,prot=(.44,0,0),head=(.02,.12,0),lid=(1,1),brow=.8))]); p['loc']=(s.r.TX-.92,s.r.TY+.06,0); p['rz']=math.pi/2; s.b.pose(t=t,**p)
    def cam(s,t): u=ss(seg(t,21.3,23.7)); a=lerp(-.62,.26,u); c=s.pc+V((.06,0,.07)); return dict(loc=c+V((math.sin(a)*.86,-math.cos(a)*.86,lerp(.04,.16,u)))+hand(t,.12)+shake(t,21.62,.012,.5),tgt=c+V((lerp(.0,-.05,u),0,lerp(.02,.045,u))),lens=38,f=1.8,focus=c)
    def post(s,t,cam): x,y,_=persp(cam,s.sk.sun.location); return dict(ray=dict(c=(x,y),st=.46,th=.75,L=.6),exp=1.05,bl=.45,th=1.15,line=.10)
class S_Field:
    """everyone has a little light; everyone walks away from it"""
    t0,t1=17.5,21.5
    def build(s):
        fog('#1a2048',.030,3.,(.1,1,.12),'#a8566a',6.,0,7.); world('#0a0e24',.6); sk=sky(1300,1000,[(0,'#080c26'),(.36,'#1c2858'),(.60,'#5a3a78'),(.74,'#c05a60'),(.82,'#ff9a58'),(1,'#3a2450')],31,.75,'#141a40',[(.5,.70,.30,'#ffb070',.55)],1.,160); s.sky=backdrop(sk,1.,120,z=20); s.fl,s.fs=dyn('#ff3a12',0,add=True); s.red=noshadow(plane(260,300,s.fl,(0,119,10),(math.pi/2,0,0))); s.red.hide_render=True
        g=toon('#4a3a5e','#0c1026',(.0,1,.35),.55,-.1,.9,.6,.5); R=random.Random(4)
        def gr(u,v): X=(u-.5)*90; Y=-6+v*100; Z=.30*np.sin(X*.13+1)*np.cos(Y*.09)+.16*np.sin(X*.31+Y*.17)-.018*np.maximum(0,Y-30)**1.15*0; return np.stack([X,Y,Z],-1)
        gridmesh(160,170,gr,g); s.h=lambda x,y:.30*math.sin(x*.13+1)*math.cos(y*.09)+.16*math.sin(x*.31+y*.17)
        for i,(y,h,c) in enumerate(((95,15,'#6a4078'),(74,10,'#3f2f66'),(55,6,'#2a2756'))): n=np.array([(-120+j*2.4) for j in range(101)]); z=h*(.45+.55*fbm(4,101,3,40+i,5)[1]*1.6); noshadow(shape([[(-120,-20)]+list(zip(n,z-3))+[(120,-20)]],toon(c,c,(0,-1,0),1.,fg=False),.02,0,(0,y,0)))
        b=Boy(res=.62,L=(0,1,.35),rs=1.9,rim='#ffbe80',fog=True); m=ink('#0c0a18',rim='#ffbe80',rs=1.9,L=(0,1,.35),amb=.2,idv=0); s.walk=[]
        for k in range(8):
            a=k/8*6.283; w=P(prot=(.05,0,.10*math.sin(a)),chest=(.20,0,-.16*math.sin(a)),head=(.42,0,0),pel=(0,0,.826+.016*math.cos(2*a)),fL=(-.075,-.25*math.sin(a),.05+.10*max(0,math.cos(a))),fR=(.075,.25*math.sin(a),.05+.10*max(0,-math.cos(a))),hL=(-.22,.20*math.sin(a)-.05,.75),hR=(.22,-.20*math.sin(a)-.05,.75)); b.pose(t=k*.2,**w); s.walk.append(crowd_mesh(b,m))
        b.pose(**P(chest=(.16,0,0),head=(.40,0,0))); s.stand=crowd_mesh(b,m)
        for o in [b.root]+list(b.root.children_recursive): bpy.data.objects.remove(o)
        s.pp=[]; lm=[dyn('#ffc26a',0) for _ in range(12)]; s.lm=lm; k=0
        for r in range(17):
            y=2.6+r*1.9+r*r*.13
            for c in range(-7-r//2,8+r//2):
                x=(c+R.uniform(-.32,.32)+(.5 if r%2 else 0))*(1.75+r*.05); yy=y+R.uniform(-.6,.6)
                if abs(x)<.62 and r<2 or abs(x)>yy*.36+2.4: continue
                z=s.h(x,yy); st=box((.22,.28,.09+.07*R.random()),lm[k%12][0],(x,yy,z+.07),(0,0,R.uniform(0,3)),.008); plm=s.pl if hasattr(s,'pl') else setattr(s,'pl',pool('#ff9a3c',1.0,.75)[0]) or s.pl; pq=plane(2.4,2.4,plm,(0,0,.03-.07),parent=st); noshadow(pq); s.pq=getattr(s,'pq',{}); s.pq[st.name]=pq; o=obj(s.stand,None,(x+R.uniform(-.2,.2),yy-.50,z),(0,0,math.pi+R.uniform(-.3,.3)),R.uniform(.90,1.08)); s.pp.append((o,st,x,yy,R.uniform(-.55,.55),R.uniform(0,8),R.uniform(.75,1.15),17.45+1.25*R.random()**.8+.02*r,k%12)); k+=1
        s.b=Boy(L=(.1,1,.4),rs=2.4,rim='#ffc88a',scarf='#c8401c'); s.pm=paper(2.4,stripes=150); s.st=box((.20,.26,.075),s.pm,(.02,.95,s.h(0,.95)+.045),(0,0,.2),.004); s.l=point((.02,.90,.42),16,'#ffb45a',.10); s.fill=area((1.5,-3.5,3),(0,0,1),2.,12,'#6a78e0'); s.dust=motes(110,(-2.5,-2.5,.0),(2.5,6,2.6),.006,glow('#ffc98a',2.6),12)
        s.sm,s.ss_=dyn('#ffd890',0,add=True); s.wave=lathe([(1,-.2),(1,.55)],s.sm,96,loc=(.02,.95,0)); noshadow(s.wave); s.lm2,s.lz=dyn('#fff0d0',0); R=random.Random(3); s.bolt=[]
        for bx_ in (-17,14,-4,26):
            x,z=bx_,52.; p=[(x,100,z)]
            while z>4: x+=R.uniform(-3.4,3.4); z-=R.uniform(2.5,5.5); p.append((x,100,z))
            s.bolt.append(noshadow(tube(p,.16,s.lm2,poly=True)))
        s.key=sun((.15,-1,-.30),0,'#ff7a3a',1.)
    def update(s,t):
        T=20.02; re=t>=T; rad=max(0,(t-T))*46; drift(s.dust,t,(.10,-.12,.05) if not re else (.4,-1.6,.9),.10,(-2.5,-2.5,0),(2.5,6,2.6))
        for i,(m,g) in enumerate(s.lm): g(2.3)
        for o,st,x,y,dv,ph,sp,tl,k in s.pp:
            u=max(0,t-tl); q=ss(u/.45); d=max(0,u-.25)*sp*1.15; a=lerp(math.pi,dv,q); 
            if re: hit=rad>math.hypot(x,y); d=max(0,T-tl-.25)*sp*1.15; 
            o.location=(x+math.sin(dv)*d*1.0*1,y-.50-math.cos(dv)*d,s.h(x,y-.5-d)); o.rotation_euler=(0,0,a if not(re and hit) else lerp(a,math.pi+dv*.3,ss((rad-math.hypot(x,y))/16))); o.data=s.stand if (u<.2 or re) else s.walk[int((t*sp*8.6+ph))%8]
            on=1-ss((u-.15)/.5); 
            if re and hit: on=1.
            h_=on<.5 and (int(t*30+k*3)%5>0 or on<.08); st.hide_render=h_; s.pq[st.name].hide_render=h_
        f=1-.85*ss(seg(t,19.3,19.85))*(.75+.25*math.sin(t*41)); f=f if not re else 1+5*math.exp(-(t-T)*2.6); s.l.data.energy=16*f; s.st.hide_render=False; w=.2+rad; s.wave.scale=(w,w,1); s.wave.hide_render=not re or t>20.75; s.ss_(1.5*max(0,1-(t-T)/.75) if re else 0); s.red.hide_render=not re; s.fs(.95*math.exp(-(t-T)*1.5)+.22 if re else 0); s.lz(16)
        for i,b in enumerate(s.bolt): q=(0,.10,.44,.56)[i]; b.hide_render=not(re and (0<=t-T-q<.10 or .15<=t-T-q<.19))
        s.key.data.energy=0 if not re else 5.*math.exp(-(t-T)*1.3)+1.2; z=s.h(0,0)
        w1=P(chest=(.10,0,0),head=(.38,0,0),lid=(0,0)); a=clamp((t-18.95)*7.2,0,40); wk=P(prot=(.05,0,.08*math.sin(a)),chest=(.26,0,-.12*math.sin(a)),head=(.50,0,0),lid=(0,0),fL=(-.075,-.24*math.sin(a),.05+.09*max(0,math.cos(a))),fR=(.075,.24*math.sin(a),.05+.09*max(0,-math.cos(a))),hL=(-.22,.17*math.sin(a)-.06,.75),hR=(.22,-.17*math.sin(a)-.06,.75))
        stop=P(chest=(-.04,0,.25),prot=(0,0,.10),head=(-.06,0,.5),lid=(1,1),brow=.6,hL=(-.30,-.10,.78),hR=(.32,-.05,.80),cL=.8,cR=.8,scarf_dir=(.8,.75,.28),scarf_len=1.,wind=1.)
        p=act(t,[(0,1,w1),(18.75,.35,wk),(20.04,.16,stop,eo)]); rz=lerp(math.pi,.10,ss(seg(t,18.62,19.10))); rz=lerp(rz,math.pi+.22,back(seg(t,20.02,20.34),1.1)) if t>20.02 else rz; y=.22-.80*seg(t,19.0,20.04); p['loc']=(0,y,z); p['rz']=rz; s.b.pose(t=t,**p)
    def cam(s,t):
        L,T=_split(path(t,[(17.3,(.9,-4.6,4.6,.1,6.5,.2)),(19.7,(.62,-4.05,1.75,.0,2.2,.98)),(20.0,(.60,-4.00,1.70,.0,2.2,.98)),(20.32,(.34,-4.35,1.02,.0,2.8,1.50)),(20.75,(.26,-4.6,1.10,.0,3.2,1.50)),(21.5,(-.30,-5.9,3.10,.0,6.,.90))])); k=shake(t,20.03,.07,.55)+shake(t,20.46,.05,.5); return dict(loc=V(L)+hand(t,.5)+k,tgt=V(T)+hand(t+9,.3)+k*.5,lens=34,f=2.2,focus=(0,0,1.) if t>18.4 else V((0,3.5,.4)).lerp(V((0,0,1.)),ss(seg(t,17.6,18.4))))
    def post(s,t,cam):
        f=max(0,1-(t-20.02)/.16) if t>=20.02 else 0; return dict(ray=dict(c=persp(cam,(0,110,8))[:2],st=.34,th=.55,L=.55),exp=1.06+1.5*f,bl=.50,th=1.05,line=.12)
class S_Fridge:
    t0,t1=23.5,26.
    def build(s):
        fog('#0e1030',.03,2.); world('#090a1c',.5); r='#9fd0ff'; wl=ink('#1c2148',rim=r,rs=.5,L=(0,1,.4),rough=.7,idv=0); fl=[ink(c,rs=.05,rough=.16,idv=0) for c in ('#0d0f24','#232850')]
        for i in range(-6,8):
            for j in range(-6,8): box((.497,.497,.04),fl[(i+j)%2],(i*.5,j*.5,-.02),bev=.004)
        box((8,.1,4),wl,(0,2.2,2)); [box((.36,.02,.17),ink('#20264f',rim=r,rs=.5,rough=.25,idv=0,L=(.5,.2,.6)),(-2.2+i*.375+(.18 if j%2 else 0),2.14,1.12+j*.185),bev=.012) for i in range(13) for j in range(6)]
        ct=ink('#151836',rim='#ffcf8a',rs=1.2,L=(.3,.7,.6),rough=.35,idv=0); box((1.7,.62,.86),ct,(-1.45,1.85,.43),bev=.02); box((1.75,.68,.05),ct,(-1.45,1.83,.885),bev=.01)
        for x,h,q in ((-1.25,.22,.085),(-.98,.16,.07),(-1.62,.30,.06)): lathe([(0,0),(q,0),(q*1.08,h*.5),(q*.8,h*.85),(q*.82,h),(0,h*.98)],ink('#5a2412',rim='#ffcf8a',rs=1.8,L=(.6,.6,.5),rough=.5,idv=0),loc=(x,1.80,.91))
        for x in (-1.9,-.75): tube([(x,1.9,3.6),(x,1.9,2.3)],.007,ct,poly=True); lathe([(.03,.16),(.10,.10),(.19,0),(.185,-.004)],ct,loc=(x,1.9,2.14)); ball(.045,glow('#ffb45a',5.),(x,1.9,2.17),1,3); point((x,1.85,2.08),5,'#ff9e4a',.05)
        fr=ink('#3aa79a',rim='#d8fff4',rs=1.3,L=(-.5,.2,.6),rough=.22,idv=0); s.F=empty((.42,1.45,0)); box((.78,.66,1.72),ink('#2a7f78',rim='#d8fff4',rs=1.1,L=(-.5,.2,.6),rough=.3,idv=0),(0,.02,.90),bev=.07,seg=5,parent=s.F); box((.66,.05,1.54),glow('#e6f6ff',2.6),(0,-.30,.90),parent=s.F)
        for z in (.45,.78,1.10,1.36): box((.64,.10,.012),glow('#bfe6ff',1.),(0,-.335,z),parent=s.F)
        R=random.Random(6); C=('#c8321c','#e08a1e','#3f8a3a','#d8c8a0','#7a2a5a')
        for z in (.46,.79,1.11,1.37):
            x=-.26
            while x<.27: w=R.uniform(.035,.06); h=R.uniform(.10,.24); k=ink(R.choice(C),rim='#ffffff',rs=.6,L=(0,-1,.3),rough=.35,idv=0); (cyl(w,h,k,(x+w,-.36,z+h/2),bev=.01,parent=s.F) if R.random()<.6 else box((w*2,.08,h*.7),k,(x+w,-.36,z+h*.35),bev=.01,parent=s.F)); x+=2*w+.025
        s.D=empty((.39,-.33,0),s.F); box((.78,.09,1.66),fr,(-.39,-.02,.90),bev=.045,seg=4,parent=s.D); box((.03,.05,.42),ink('#d8dde8',rim='#ffffff',rs=2.,L=(-.5,-.2,.6),rough=.15,idv=0),(-.72,-.09,1.05),bev=.012,parent=s.D); [box((.05,.012,.06),glow(c,.8),(x,-.072,z),(0,a,0),.006,s.D) for c,x,z,a in (('#ffcf5a',-.45,1.35,.2),('#ff6a5a',-.30,1.22,-.3),('#7fd8ff',-.52,1.16,.1))]
        s.il=area((.42,1.05,.95),(-.1,-.6,.8),.9,40,'#cfe8ff'); m=paper(2.5,stripes=34); s.pc=V((-.30,1.02,0)); s.tw=Tower(.34,.40,.105,17,m,.045,5,s.pc); s.sw=Swirl(110,(.34,.40,.004),m,1.15,23.72,.78,1.72,.45,8,s.pc,1.4,.0); s.l=point(s.pc+V((0,-.35,.6)),30,'#ffb75e',.12); s.b=Boy(L=(.5,.8,.4),rs=2.5,rim='#ffe0b0',rim2='#a8d8ff',rs2=1.4,L2=(1,.3,.3),scarf='#c8401c'); s.fd=ball(.036,ink('#e08a1e',rim='#fff0c0',rs=1.5,rough=.4,idv=0),(0,0,0),(1.2,1,.8),3); s.dust=motes(60,(-1.4,-1.2,.1),(1.4,1.6,2.4),.004,glow('#ffe0b0',3.),3); s.fill=area((-1.8,-2.4,2.2),(0,.6,1),1.6,16,'#5a5af0')
    def update(s,t):
        h=1.72*eo(seg(t,23.74,24.52),2.2); s.tw.grow(h); s.sw.at(t); s.l.location.z=min(1.5,h*.7+.1); s.l.data.energy=30*min(1,h/.5); drift(s.dust,t,(0,0,.05),.1); s.D.rotation_euler=(0,0,-1.95+.16*math.exp(-(max(0,t-24.72))*3)*math.sin(max(0,t-24.72)*16))
        E=P(chest=(.10,0,.1),head=(.14,0,.1),hL=(-.13,-.30,.92),hR=(.05,-.24,1.30),cL=.6,cR=.9,eR=(1,-.2,-.6),lid=(.55,.55)); M=P(E,hR=(.07,-.24,1.33)); J=P(chest=(-.26,0,0),prot=(-.06,0,0),head=(-.14,0,0),hL=(-.52,-.16,1.24),hR=(.50,-.14,1.30),cL=.03,cR=.03,eL=(-1,.2,-.4),eR=(1,.2,-.4),lid=(1,1),brow=1.,fL=(-.17,-.16,.14),fR=(.15,-.02,.10),pel=(0,.02,.84),scarf_dir=(.4,-.6,1)); G=P(J,chest=(-.10,0,0),prot=(-.42,0,0),pel=(0,.18,.22),fL=(-.20,-.42,.05),fR=(.18,-.36,.05),kL=(-.4,-1,1.2),kR=(.4,-1,1.2),hL=(-.34,.34,.05),hR=(.36,.34,.05),cL=.1,cR=.1,head=(-.38,0,0),scarf_dir=(.3,1,.2))
        p=act(t,[(0,1,E),(23.9+.25,.01,E),(24.50,.16,J,eo),(24.86,.30,G,ei),(25.16,.25,P(G,pel=(0,.18,.19),chest=(-.02,0,0),head=(-.30,0,0)))]); hop=.16*math.sin(3.14*seg(t,24.50,24.92)); bk=.42*eo(seg(t,24.50,25.16)); y=.22-bk; c=math.sin(t*9)*.004*(t<24.4); p['loc']=(.12,y,hop); p['rz']=math.pi+.30-.55*ss(seg(t,24.45,24.75)); p['hR']=tuple(a+b for a,b in zip(p['hR'],(0,c,c))); s.b.pose(t=t,**p,**(talk(t) if t>24.6 else {}))
        u=max(0,t-24.52); s.fd.hide_render=t<24.5; s.fd.location=(.05-.9*u,.10-1.0*u,1.45+2.4*u-4.9*u*u*.9); s.fd.rotation_euler=(u*9,u*7,0); s.fd.hide_render=t<24.5 or s.fd.location.z<.03
    def cam(s,t):
        L,T=_split(path(t,[(23.4,(.30,-3.05,1.02,.02,.8,1.00)),(24.45,(.05,-3.15,1.05,.0,.8,1.02)),(25.0,(-.12,-3.45,1.00,-.02,.6,.74)),(26.,(-.30,-3.62,.98,-.04,.6,.58))])); k=shake(t,24.50,.035,.4)+shake(t,25.16,.02,.3); return dict(loc=V(L)+hand(t,.45)+k,tgt=V(T)+hand(t+9,.3)+k*.4,lens=38,f=2.8,focus=(0,.4,1))
    def post(s,t,cam): return dict(ray=dict(c=persp(cam,(.42,1.1,1.0))[:2],st=.26,th=.9,L=.5),exp=1.12,bl=.45,th=1.15,line=.14)
WAVE=P(chest=(-.10,0,-.10),head=(-.05,.12,.15),hL=(-.30,-.10,.86),hR=(.36,-.16,1.52),cL=.3,cR=.02,eR=(1,.2,-.3),lid=(1,1),brow=.6,fL=(-.12,-.05,.05),fR=(.12,.06,.05),scarf_dir=(.5,1,.3),wind=.9)
CROUCH=P(pel=(0,.10,.42),prot=(.35,0,0),chest=(.30,0,0),head=(-.25,0,0),hL=(-.26,-.34,.10),hR=(.27,-.30,.12),fL=(-.16,-.10,.05),fR=(.16,.02,.05),kL=(-.3,-1,.3),kR=(.3,-1,.3),lid=(1,1),brow=.7,scarf_dir=(.1,.3,-1),wind=1.)
class S_City:
    """day 20: the paper breaks out of the city"""
    t0,t1=26.,28.
    def build(s):
        fog('#8a4060',.0058,20.,(.25,1,.05),'#ff9a5a',4.,0,90.); world('#1a1440',.6); sk=sky(1200,1200,[(0,'#0c0f33'),(.30,'#2b2368'),(.46,'#8a3a78'),(.555,'#e8604a'),(.605,'#ffb860'),(.645,'#ff9458'),(.690,'#c05a5e'),(.73,'#a04c5e'),(1,'#8a4060')],41,.8,'#5a2a66',[(.60,.615,.12,'#ffd48a',.9)],1.,140,calm=.66); backdrop(sk,1.05,900,z=435,lens=24,haze=(70,48))
        im=img('win',windows_img(3)); im2=img('win2',windows_img(9,p=.55)); s.city=city(facade(im,'#0c0a20','#ff9a62',.9,2.3,(.25,.9,.2)),ink('#141028',rim='#ff9a62',rs=.8,L=(.25,.9,.3),rough=.9,idv=0),13,26,4,1,95); plane(1400,1400,ink('#0a0818',rough=.6,idv=0),(0,0,0))
        for i in range(-14,15):  # streets of moving light
            pass
        s.cars=[]; cm=glow('#ffd08a',5.,fog=True); cr=glow('#ff4a2a',4.,fog=True); R=random.Random(2); cb=box((1.1,2.6,.7),cm).data; cb2=box((1.1,2.6,.7),cr).data
        for o in list(bpy.context.scene.collection.objects)[-2:]: bpy.data.objects.remove(o)
        for i in range(260): ax=R.randint(0,1); ln_=(R.randint(-7,7)+.5)*26+R.choice((-1.6,1.6)); s.cars.append((obj(cb if i%2 else cb2,None,rot=(0,0,ax*1.5708)),ax,ln_,R.uniform(-200,200),R.choice((-1,1))*R.uniform(14,26)))
        m=paper(2.2,stripes=1.6,fog=False); s.tw=Tower(4.4,4.4,2.6,48,m,.035,6); s.sw=Swirl(120,(4.6,4.6,.06),m,13,26.,1.25,112,.55,4,(0,0,0),1.2,0.); s.b=Boy(res=.9,L=(.2,.9,.3),rs=2.7,rim='#ffc27a',scarf='#e04a1c',fog=False); s.l=point((0,0,0),5200,'#ffb45a',1.2); s.key=sun((-.3,-1,-.16),1.6,'#ff9a62',2.); s.bd=birds(16,3,ink('#120c22',rim='#ffb070',rs=1.2,idv=0),1.7); s.rm,s.rs=dyn('#ffdc96',0,add=True); s.rg=ring(s.rm,(0,0,2),w=.12)
        s.H=lambda t:lerp(6,113,eo(seg(t,25.92,27.25),2.3))
    def update(s,t):
        h=s.H(t); s.tw.grow(h); s.sw.at(t); s.l.location=(-6,-9,h-6); flap(s.bd,(-34,10,92),(22,-6,1),t-26,17)
        for o,ax,ln_,p,v in s.cars: q=(p+v*t+200)%400-200; o.location=(q,ln_,.6) if ax else (ln_,q,.6)
        u=seg(t,26.0,26.5); s.rg.scale=(4+90*eo(u),)*2+(1,); s.rs(3*(1-u)); p=act(t,[(0,1,CROUCH),(26.78,.32,WAVE,back)]); w=math.sin((t-26.95)*15)*ss(seg(t,26.95,27.1)); 
        if t>26.9: p['hR']=(p['hR'][0]+.13*w,p['hR'][1],p['hR'][2]-.03*abs(w))
        p['loc']=(0,0,h+.02); p['rz']=lerp(.35,-.25,ss(seg(t,26.6,27.2))); s.b.pose(t=t,scale=3.1,**p)
    def cam(s,t):
        h=s.H(t); x,y,dz,tz=path(t,[(25.9,(19,-66,10,8)),(26.5,(15,-46,5,3)),(27.2,(9,-27,10,-2.5)),(28.05,(4.5,-23,13,-3))]); return dict(loc=V((x,y,h+dz))+hand(t,5)+shake(t,26.02,.5,.6),tgt=V((0,1.5,h+tz))+hand(t+9,3),lens=30,f=4.,focus=(0,0,h+2))
    def post(s,t,cam): x,y,_=persp(cam,(90,880,30)); return dict(ray=dict(c=(x,y),st=.36,th=.75,L=.55),exp=1.05,bl=.55,th=1.05,line=.12)
class S_Everest:
    """day 27: above the highest place on Earth"""
    t0,t1=28.,31.
    def build(s):
        L=(.55,.62,.42); fog('#c890ac',.0100,12.,(.42,1,.10),'#ffcf98',5.,6.,26.); world('#3a3466',.7); sk=sky(1300,1100,[(0,'#122258'),(.28,'#35539e'),(.44,'#8f7cbc'),(.545,'#f09a98'),(.605,'#ffcf98'),(.645,'#ffd8a4'),(.685,'#eebcaa'),(.73,'#dca6b0'),(1,'#c890ac')],51,.8,'#f0a8a0',[(.66,.620,.12,'#fff0c0',1.3)],1.,30,calm=.67); backdrop(sk,1.05,420,z=262,lens=18,haze=(24,26))
        s.S=(-9.,27.); mt=toon('#fff0dc','#2c2a5c',L,1.0,-.10,.62,.10,.10,rim='#ffd6a0',rs=.8,rp=3.,mid='#a07aa8',bump=.55); mountains(mt,[(-9,27,26,34),(21,44,18.5,27),(-36,48,17,28),(4,66,19,30),(-20,8,12.6,13),(42,24,15,20),(27,82,21,34),(-52,84,20,36)],100,330,3,0.,45)
        P0=V((s.S[0],s.S[1],25.7)); tube([P0+V((0,0,-.6)),P0+V((0,0,1.7))],.05,ink('#1a1020',rim='#ffe0b0',rs=2,idv=0),poly=True); s.fg=gridmesh(12,6,lambda u,v:np.stack([u,u*0,v],-1),ink('#e0481c',rim='#ffd9a0',rs=1.6,idv=0,rough=.8)); s.fp=P0
        cm=toon('#fff2e2','#7a6cb0',L,1.0,-.25,.95,.7,.16,rim='#ffe6c4',rs=1.5,rp=2.6,mid='#f0b8b0'); ms=[cloudmesh(i+1,cm) for i in range(5)]; R=random.Random(8); s.cl=[]
        for i in range(120):
            y=R.uniform(-13,1)**1 if i<34 else R.uniform(-4,95); x=R.uniform(-1,1)*(16+max(0,y+8)*.75); q=R.uniform(2.2,4.4)*(1+max(0,y)*.018); z=9.7+R.uniform(-1.1,.7)-(.9 if y<-4 else 0); 
            if abs(x)<2.2 and -4<y<4: continue
            s.cl.append((obj(ms[i%5],None,(x,y,z),(0,0,R.uniform(-.6,.6)+(3.14 if i%3==0 else 0)),(q*1.25,q,q*.80)),x,R.uniform(.25,.8)))
        plane(500,500,toon('#e8b8bc','#8a78b4',(0,0,1),1.,0,1.,.06,.35),(0,100,8.4)); s.pf=[(obj(ms[i%5],None,sc=.1),i/16*6.283+R.uniform(-.15,.15),R.uniform(.7,1.2)) for i in range(16)]
        m=paper(2.0,stripes=5.,fog=False); s.tw=Tower(1.35,1.35,.8,48,m,.035,6,(0,0,0)); s.sw=Swirl(90,(1.4,1.4,.02),m,4.2,28.1,1.9,34,.6,4,(0,0,0),1.2,6.); s.b=Boy(res=.9,L=(.5,.8,.35),rs=2.7,rim='#ffe0a8',scarf='#e8481a',fog=False); s.l=point((0,0,0),420,'#ffb75e',.4); s.key=sun((-.5,-1,-.30),2.4,'#ffcf9a',2.); s.fill=area((-9,-16,40),(0,0,34),8,900,'#8f9aff'); s.bd=birds(12,5,ink('#20183c',rim='#ffd0a0',rs=1.,idv=0),.42); s.H=lambda t:path(t,[(27.9,(7.5,)),(28.75,(19.5,)),(30.35,(35.5,)),(31.,(36.6,))])[0]
    def update(s,t):
        h=s.H(t); s.tw.grow(h); s.sw.at(t); s.l.location=(-1.2,-2.0,h-1.); u,v=np.meshgrid(np.linspace(0,1,12),np.linspace(0,1,6),indexing='ij'); u,v=u.ravel(),v.ravel(); setarr(s.fg.data,np.stack([s.fp.x+u*1.5,s.fp.y+.16*u*np.sin(u*7-t*9),s.fp.z+.85+v*.78+.06*u*np.sin(u*5-t*8)],-1)); flap(s.bd,(-9,6,21),(4.6,-.6,.9),t-28,3.2)
        for o,x,v in s.cl: o.location.x=x+v*(t-28)
        q=max(0,t-28.18)
        for o,a,w in s.pf: r=1.0+4.4*w*eo(q/1.6); o.location=(math.cos(a)*r,math.sin(a)*r,10.2+1.3*w*math.sin(min(3.14,q*2.4))-q*.35); z=.55+1.15*w*eo(q/1.0); o.scale=(z,z,z); o.hide_render=q<=0
        A=P(chest=(-.14,0,0),head=(-.10,0,0),hL=(-.62,-.02,1.16),hR=(.62,-.02,1.20),cL=.05,cR=.05,eL=(-1,.3,-.3),eR=(1,.3,-.3),lid=(1,1),brow=.4,fL=(-.12,-.10,.05),fR=(.12,.10,.05),scarf_dir=(.2,1,-.3),scarf_len=.95,wind=1.); p=act(t,[(0,1,CROUCH),(28.7,.6,A,ss)]); p['hL']=(p['hL'][0],p['hL'][1],p['hL'][2]+.05*math.sin(t*3.1)); p['hR']=(p['hR'][0],p['hR'][1],p['hR'][2]-.05*math.sin(t*3.1)); p['loc']=(0,0,h+.01); p['rz']=lerp(2.75,2.35,seg(t,28,31)); s.b.pose(t=t,scale=1.15,**p)
    def cam(s,t):
        L,T=_split(path(t,[(27.9,(6.5,-17.5,13.2,-1.5,6,12.6)),(28.7,(5.6,-15.5,19.0,-1.2,6,18.8)),(30.2,(4.4,-10.5,36.6,-1.9,4,32.6)),(31.05,(3.2,-9.2,39.6,-2.2,4,33.6))])); return dict(loc=V(L)+hand(t,1.6),tgt=V(T)+hand(t+9,1.),lens=32,f=5.6,focus=(0,0,s.H(t)+.8))
    def post(s,t,cam): x,y,_=persp(cam,(66,410,42)); return dict(ray=dict(c=(x,y),st=.34,th=.95,L=.55),exp=.98,bl=.42,th=1.1,line=.12)
AWE=P(chest=(-.10,0,0),head=(-.20,0,0),hL=(-.26,-.08,.80),hR=(.27,-.08,.80),cL=.2,cR=.2,lid=(1,1),brow=.9,scarf_dir=(.4,1,.35),wind=.55,fL=(-.10,-.05,.05),fR=(.10,.05,.05))
EZ=4.1
class S_Space:
    """day 30: silence, and the whole Earth"""
    t0,t1=31.,34.5
    def build(s):
        fog(None,0); world('#04050c',.5); backdrop(cosmos(1500,1500,7),1.,900,z=80,lens=22); L=(.42,.80,.28); s.e=globe(120,(6,120,-128),L,4,1.15,'#5ab8ff',2.6,(1.0,.3,.4),hi=True,ap=11.); s.sm,s.ss_=dyn('#fff0c8',12); s.sun=noshadow(ball(5.,s.sm,(118,640,40),1,3)); s.SUN=V((118,640,40))
        m=paper(1.9,stripes=5.,fog=False); s.tw=Tower(1.35,1.35,.8,40,m,.035,6,(0,0,-32)); s.b=Boy(res=1.,L=(.55,.75,.15),rs=2.9,rim='#ffe0a8',rim2='#6fc4ff',rs2=1.5,L2=(-.2,.3,-1),scarf='#e8481a',fog=False); s.l=point((-.3,-.5,.5),26,'#ffb75e',.3); s.key=sun((-.55,-1,-.26),2.2,'#ffe0b0',1.); s.el=area((-2,3,-5),(0,0,1),5,160,'#4aa8ff'); s.st=motes(170,(-9,-2.5,-6),(9,30,12),.011,glow('#ffe9c4',5.),5); R=random.Random(4); s.pp=[]
        pm=box((.62,.62,.008),m).data; bpy.data.objects.remove(bpy.context.scene.collection.objects[-1])
        for i in range(26): a=R.uniform(0,6.28); r=R.uniform(1.7,7); q=V((math.cos(a)*r,math.sin(a)*r+2,R.uniform(-5,4.5))); (min((q-V((-1,-5.4,1.2)).lerp(V((-3.4,-8.4,2.7)),k/4)).length for k in range(5))>3.4) and s.pp.append((obj(pm,None),q,[R.uniform(-1,1) for _ in 'abc'],R.uniform(.5,1.1)))
    def update(s,t):
        u=t-31; s.tw.grow(32+.0*u); drift(s.st,t,(.0,-.05,-.10),.05); s.e.rotation_euler=(1.0,.3,EZ+.018*u)
        for o,p,w,k in s.pp: o.location=p+V((w[0]*.12,w[1]*.12,.16*k))*u; o.rotation_euler=(w[0]*2+w[1]*u*.7,w[1]*2+w[2]*u*.6,w[2]*3+w[0]*u*.5); o.scale=(k,)*3
        RE=P(AWE,hR=(.20,-.42,1.42),cR=.02,eR=(.8,.3,-.5),head=(-.26,0,.1)); p=act(t,[(0,1,P(CROUCH,wind=.3,scarf_dir=(.3,.6,.4))),(31.25,.9,AWE),(32.7,1.0,RE)]); p['loc']=(0,0,.03+.025*math.sin(u*1.3)); p['rz']=lerp(2.95,2.55,ss(u/3.5)); s.b.pose(t=t*.45,scale=1.15,**p)
    def cam(s,t):
        L,T=_split(path(t,[(30.9,(-1.0,-5.4,1.2,.3,2,-.6)),(32.4,(-2.2,-6.6,2.0,.6,4,.35)),(34.6,(-3.4,-8.4,2.7,1.0,6,.55))])); return dict(loc=V(L)+hand(t,.6),tgt=V(T)+hand(t+9,.4),lens=30,f=4.,focus=(0,0,1.1))
    def post(s,t,cam): x,y,_=persp(cam,s.SUN); return dict(ray=dict(c=(x,y),st=.55,th=1.6,L=.75),exp=1.08,bl=.60,th=1.05,line=.12)
class S_Half:
    """day 41: a line of light, and still so far"""
    t0,t1=34.5,37.5
    def build(s):
        fog(None,0); world('#04050c',.5); backdrop(cosmos(2100,2100,12,'#05050f','#24125a','#8a3a6a',-.75,1700),1.,900,z=260,lens=12); L=(-.65,-.45,.60); s.E=V((-6,18,-46)); s.er=26.; s.M=V((9,30,46)); s.mr=5.2; s.e=globe(s.er,s.E,L,4,1.25,'#5ab8ff',2.6,(.7,.2,1.2),hi=True,ap=8.); s.m=moonball(s.mr,s.M,toon('#fff1cc','#4a3a6a',L,1.05,-.45,.9,.30,.34,mid='#dba878',fg=False),3); s.u=(s.M-s.E).normalized(); s.a=s.E+s.u*s.er; s.D=(s.M-s.E).length-s.er-s.mr; q=s.u.to_track_quat('Z','Y').to_euler(); s.q=s.u.to_track_quat('Z','Y')
        m=paper(2.1,stripes=5.,fog=False); s.tw=Tower(1.1,1.1,.95,60,m,.035,6,s.a,rot=q); s.b=Boy(res=.9,L=(-.5,.6,.5),rs=2.8,rim='#ffe0a8',scarf='#e8481a',fog=False); s.l=point((0,0,0),60,'#ffb75e',.3); s.key=sun((.65,.55,-.5),1.8,'#ffe6c0',1.); s.dt=[]; dm=glow('#ffd894',3.2)
        for i in range(34): s.dt.append((ball(.10,dm,s.a+s.u*s.D*lerp(.605,.99,i/33),1,2),lerp(.605,.99,i/33)))
        s.st=motes(220,(-26,22,-30),(26,70,40),.035,glow('#ffe9c4',4.),5)
    def update(s,t):
        k=lerp(.20,.572,eo(seg(t,34.45,35.55),2.6)); k+=.006*math.exp(-max(0,t-35.55)*6)*math.sin(max(0,t-35.55)*22)*(t>35.55); s.tw.grow(s.D*k); tip=s.a+s.u*s.D*k; s.l.location=tip+V((-1.2,-1.4,.2)); s.tip=tip; pl=.5+.5*math.sin(t*5)
        for i,(o,q) in enumerate(s.dt): o.hide_render=q<k+.03 or t<35.2+i*.022; o.scale=(.65+.5*(.5+.5*math.sin(t*6-i*.55)),)*3
        p=act(t,[(0,1,P(CROUCH,wind=.8)),(35.45,.45,AWE),(36.2,.6,P(AWE,chest=(.12,0,0),head=(-.02,0,0),hL=(-.24,-.05,.72),hR=(.24,-.05,.72),lid=(.5,.5),brow=.2))]); p['loc']=tuple(tip+s.u*.02); q=s.q@Euler((0,0,2.7)).to_quaternion(); p.pop('rz'); s.b.pose(t=t,scale=1.25,quat=q,**p)
    def cam(s,t):
        x,y,z,a,b,c=path(t,[(34.4,(-9,-26,-12,0,0,3)),(35.6,(-4.5,-15,-3.0,1,3,6)),(36.4,(-3.6,-11.5,-2.6,3.0,10,13)),(37.6,(-3.0,-9.6,-3.0,3.2,10,14))]); return dict(loc=s.tip+V((x,y,z))+hand(t,1.2)+shake(t,35.55,.10,.4),tgt=s.tip+V((a,b,c)),lens=30,f=5.6,focus=s.tip+V((0,0,1)))
    def post(s,t,cam): x,y,_=persp(cam,s.M); return dict(ray=dict(c=(x,y),st=.25,th=.9,L=.5),exp=1.08,bl=.55,th=1.05,line=.10)
class S_Whisper:
    """one more day: the last fold, held up against the Moon"""
    t0,t1=37.5,39.5
    def build(s):
        fog(None,0); world('#04040a',.5); backdrop(cosmos(1500,1500,15,'#04040d','#1c1048','#6a2a5a',.5,700),1.,900,z=80,lens=24); L=(-.45,-.70,.45); s.M=V((3.2,150,17)); s.m=moonball(24,s.M,toon('#ffeec4','#5a3a5a',L,.95,-.5,1.05,.30,.34,mid='#d69a68',fg=False),3,7,110); m=paper(1.7,stripes=5.,fog=False); s.tw=Tower(1.35,1.35,.8,30,m,.035,6,(0,0,-24)); s.b=Boy(res=1.15,L=(.1,1,.25),rs=2.9,rim='#ffdf9e',scarf='#e8481a',fog=False)
        s.pm=paper(1.55,fog=False); s.pa=gridmesh(14,5,lambda u,v:np.stack([(u-.5)*.34,(v-.5)*.25,u*0],-1),s.pm); s.g0=arr(s.pa.data).copy(); s.l=point((0,0,0),7,'#ffbe68',.10); s.key=sun((-.05,-1,-.10),.9,'#ffe0b0',1.); s.st=motes(120,(-5,-4,-3),(5,9,5),.0055,glow('#ffd79a',5.),5); s.hm,s.hs_=dyn('#ffe6b0',0,add=True); s.halo=ring(s.hm,w=.014); s.halo.rotation_euler=(math.pi/2,0,0)
    def update(s,t):
        s.tw.grow(24); f=ss(seg(t,38.95,39.40)); drift(s.st,t,(0,0,.10*(1+6*f)),.05); up=ss(seg(t,37.55,38.25)); A=P(AWE,head=(-.20,0,-.10),lid=(.9,.9),wind=.18,scarf_dir=(.45,1,.1)); hz=lerp(1.02,1.645,up); hx=lerp(.16,.30,up); y=lerp(-.36,-.20,up); p=P(A,hR=(.25,-.05,.80),hL=(-hx,y,hz),cR=.3,cL=.55,eL=(-1,.1,-.5)); p['chest']=(-.12-.05*up,0,0); p['loc']=(0,0,.02); p['rz']=math.pi-.18; s.b.pose(t=t*.7,scale=1.15,**p)
        q=Euler((0,0,p['rz'])).to_matrix(); c=q@V((-hx,y-.015,hz+.150))*1.15+V((0,0,.02)); s.pa.location=c; s.pa.rotation_euler=(math.radians(74),0,p['rz']); X=s.g0.copy(); a=f*1.45; x=X[:,0]; X[:,0]=x*math.cos(a); X[:,2]=np.abs(x)*math.sin(a)+.006*np.sin(x*14+t*3)*(1-f); setarr(s.pa.data,X*1.15); s.l.location=c+V((0,-.12,.05)); s.l.data.energy=4.5*(1+5*f*f); s.halo.location=c; r=.2+1.5*f; s.halo.scale=(r,r,1); s.hs_(1.8*f*(1-seg(t,39.35,39.5)))
    def cam(s,t): u=ss(seg(t,37.3,39.7)); return dict(loc=V((lerp(.55,.30,u),lerp(-6.4,-5.3,u),lerp(1.25,1.45,u)))+hand(t,.35),tgt=V((lerp(.32,.22,u),0,lerp(1.42,1.52,u)))+hand(t+9,.2),lens=36,f=2.8,focus=(0,0,1.5))
    def post(s,t,cam):
        x,y,_=persp(cam,s.pa.location); f=ei(seg(t,39.1,39.5),2); return dict(ray=dict(c=(x,y),st=.20+.8*f,th=1.0,L=.6),exp=1.08+.7*f,bl=.38+.4*f,th=1.05,line=.10)
class S_Boom:
    """the paper hits the Moon"""
    t0,t1=39.5,42.
    def build(s):
        fog(None,0); world('#08060f',.5); backdrop(cosmos(1500,1500,19,'#07040f','#3a1050','#c0402a',.3,600,1.15),1.,900,z=140,lens=22); L=(-.55,-.60,.10); s.M=V((2.5,34,27)); s.mr=17.; s.mt=toon('#fff0c8','#6a3a4e',L,1.0,-.5,.95,.30,.34,mid='#e0a066',fg=False); s.m=moonball(s.mr,s.M,s.mt,3,7,110); s.c=V((-1.5,24.5,s.M.z-13.4)); s.n=(s.c-s.M).normalized(); s.c=s.M+s.n*s.mr*.985
        m=paper(2.6,stripes=2.4,fog=False); s.bm,s.bs=dyn('#ffd88a',4.5); base=V((-6.5,14,-46)); s.u=(s.c-base).normalized(); s.D=(s.c-base).length; s.tw=Tower(2.3,2.3,1.6,int(s.D/1.6)+2,m,.05,6,base,rot=s.u.to_track_quat('Z','Y').to_euler()); q=(-s.n).to_track_quat('Z','Y').to_euler(); nq=s.n.to_track_quat('Z','Y').to_euler()
        s.rm,s.rs=dyn('#ffe2a0',0,add=True); s.rg=[ring(s.rm,s.c+s.n*.6*(i+1)*.3,nq,w=.022+.012*i) for i in range(3)]; s.fm,s.fs=dyn('#fff2c8',0,add=True); s.fb=ball(1,s.fm,s.c,1,5); R=random.Random(11); s.pp=[]
        cs=[bm_box((.95,.68,.012),m),bm_box((.80,.80,.012),paper(1.6,'#ffb45a',fog=False))]; t1=s.n.cross(V((0,0,1))).normalized(); t2=s.n.cross(t1)
        for i in range(420): a=R.uniform(0,6.283); k=R.random()**.6; d=(s.n*R.uniform(.35,1.2)+(t1*math.cos(a)+t2*math.sin(a))*k*1.5).normalized(); s.pp.append((obj(cs[i%2],None),d,R.uniform(9,44),[R.uniform(-1,1) for _ in 'abc'],R.uniform(.5,1.25)))
        rk=toon('#ffe6b8','#5a3444',L,1.,-.2,.8,2.,.3,fg=False); rm=[ball(1,rk,sc=1,sub=2) for _ in range(3)]; s.rk=[]
        for j,b in enumerate(rm): A=arr(b.data); setarr(b.data,A*(1+.35*npnoise(A,2.2,j))[:,None]); b.data.polygons.foreach_set('use_smooth',np.zeros(len(b.data.polygons),bool)); b.hide_render=True
        for i in range(150): a=R.uniform(0,6.283); d=(s.n*R.uniform(.25,1.)+(t1*math.cos(a)+t2*math.sin(a))*R.uniform(.5,1.6)).normalized(); s.rk.append((obj(rm[i%3].data,None),d,R.uniform(5,26),[R.uniform(-1,1) for _ in 'abc'],R.uniform(.10,.55)))
        s.du=[]; s.dss=[]; Ld=V((-.45,-.55,.70))
        for j,(c1,c2,st_,k0,k1,n_) in enumerate((('#fff2c8','#ff9a48',1.25,0,.34,34),('#ffb468','#b8384e',1.05,.30,.70,52),('#e87070','#481848',.95,.62,1.0,58))):
            pm_,ps_=puffmat(c1,c2,Ld,st_,.6,1.15); s.dss.append(ps_); s.du+=[(o,R.uniform(0,6.283),lerp(k0,k1,R.random()),R.uniform(.7,1.4),R.uniform(-.4,1.)) for o in puffs(n_,pm_,3+j)]; s.t1,s.t2=t1,t2
        s.b=Boy(res=1.,L=(.2,1,.5),rs=3.,rim='#ffdf9e',scarf='#ff5a1e',fog=False,scarf_glow=.4); s.l=point((0,0,0),900,'#ffc070',.8); s.key=sun((.1,-1,-.35),2.6,'#ffd9a0',2.); s.fill=area((-6,-14,4),(0,0,1),5,420,'#7a5ad0'); s.st=motes(90,(-7,-9,-6),(7,14,14),.022,glow('#ffd79a',6.),5)
    def update(s,t):
        T=39.55; u=max(0,t-T); sl=u if u<.35 else .35+(u-.35)*.42; s.tw.grow(lerp(s.D*.45,s.D*1.0,ei(seg(t,39.42,T),2))); hit=t>=T
        kick=V(s.n)*-1*(1.5*math.exp(-u*2.2)*math.sin(min(3.14,u*9))) if hit else V(); s.m.location=s.M+kick
        for i,r in enumerate(s.rg): q=eo((sl-.05*i)/.95,2.4); w=1.+19*q*(1-.12*i); r.scale=(w,w,1); r.hide_render=not hit or q<=0 or q>=1
        s.rs(4.5*max(0,1-sl/.75)); w=.6+7.5*eo(sl/.22); s.fb.scale=(w,)*3; s.fs(3.2*max(0,1-u/.32)**2); s.fb.hide_render=not hit or u>.32; s.l.location=s.c+s.n*4; s.l.data.energy=0 if not hit else 26000*math.exp(-u*2.4)+2500
        for o,d,v,w,k in s.pp: r=v*(1-math.exp(-sl*2.3)); o.location=s.c+d*r+V((0,0,-.9*sl*sl)); o.rotation_euler=(w[0]*3+w[1]*sl*7,w[1]*3+w[2]*sl*7,w[2]*3+w[0]*sl*6); o.scale=(k,)*3; o.hide_render=not hit
        for o,d,v,w,k in s.rk: r=v*(1-math.exp(-sl*2.0)); o.location=s.c+d*r; o.rotation_euler=(w[0]*sl*6,w[1]*sl*6,w[2]*3); o.scale=(k,)*3; o.hide_render=not hit
        [q(.90*(1-.60*seg(sl,.40,1.4))) for q in s.dss]
        for o,a,k,w,h in s.du: r=1.+(3.+10.5*k)*(1-math.exp(-sl*2.7)); o.location=s.c+(s.t1*math.cos(a)+s.t2*math.sin(a))*r+s.n*(1.0+(1.2+3.4*h*(1-k*.6))*eo(sl/1.1)); z=w*(.8+2.1*eo(sl/.9))*(.75+.6*k); o.scale=(z,z*.9,z*.8); o.hide_render=not hit
        drift(s.st,t,(.3,-1.2,.2),.3,(-7,-9,-6),(7,14,14))
        J=P(chest=(-.30,0,0),prot=(-.10,0,0),head=(-.22,0,0),hL=(-.52,-.02,1.52),hR=(.52,-.02,1.56),cL=.02,cR=.02,eL=(-1,.3,-.2),eR=(1,.3,-.2),fL=(-.26,.16,.16),fR=(.20,-.18,.26),kL=(-.6,-1,-.2),kR=(.5,-1,.5),lid=(1,1),brow=1.,scarf_dir=(-.3,1,.5),scarf_len=1.,wind=1.)
        p=act(t,[(0,1,P(CROUCH,wind=1.)),(39.55,.22,J,back)]); a=sl*1.0; p['loc']=(1.2+.25*sl,-.3-1.2*sl,-2.55+3.1*eo(sl/1.1,2)); p['rz']=math.pi-.35+.9*eo(sl/1.3,2); p['prot']=(p['prot'][0]-.18*sl,.16*math.sin(sl*3),0); s.b.pose(t=t*.8,scale=1.55,**p)
    def cam(s,t):
        L,T=_split(path(t,[(39.5,(0,-12.,-.6,.6,10,3.8)),(39.75,(.1,-13.2,-1.0,.6,10,4.0)),(42.1,(.7,-16.4,-1.4,.7,10,4.2))])); k=shake(t,39.55,.75,.9); return dict(loc=V(L)+hand(t,1.)+k,tgt=V(T)+hand(t+9,.6)+k*.4,lens=27,f=5.6,focus=(1.2,-.6,0))
    def post(s,t,cam):
        x,y,_=persp(cam,s.c); u=t-39.55; f=math.exp(-u*7) if u>=0 else 0; return dict(ray=dict(c=(x,y),st=.60+.9*f,th=1.1,L=.72),exp=1.02+2.4*f,bl=.55+.5*f,th=1.05,line=.10)
def bm_box(s,m): o=box(s,m); d=o.data; bpy.data.objects.remove(o); return d
class S_OnMoon:
    """same paper, same you"""
    t0,t1=42.,46.5
    def build(s):
        fog(None,0); world('#05060f',.6); backdrop(cosmos(1500,1500,23,'#04050f','#16205a','#5a3a80',1.0,1000),1.,900,z=140,lens=20); L=(-.62,.30,.52); s.g=moonball(60,(4,8,-60.35),toon('#ffe9c0','#2c2340',L,.95,-.20,.95,.16,.30,mid='#b07f62',fg=False,rim='#ffe0a8',rs=.7,rp=5.),9,7,240)
        s.e=globe(9.5,(-7.0,92,31),(-.80,-.62,.45),4,1.45,'#6ac0ff',3.0,(.5,.2,3.4),hi=True,ap=5.); m=paper(2.0,stripes=9.,fog=False); a=V((2.55,7.5,-.5)); b=V((-5.6,90,23.5)); s.bm,s.bs=dyn('#ffdb94',3.4); pts=[a.lerp(b,i/24)+V((0,0,-3.2*math.sin(3.14*i/24))) for i in range(25)]; s.be=noshadow(tube(pts,.17,s.bm,rad=[lerp(1.,.9,i/24) for i in range(25)]))
        gh=ground(s.g); s.gh=gh; ft=ink('#8a5a48',rs=0,amb=.55,rough=1,idv=0,fog=False); rk=toon('#ffe6b8','#2c2340',(-.62,.30,.52),.9,-.2,.9,1.6,.3,fg=False); R0=random.Random(8)
        for i in range(17):
            y=-3.0+i*.27; x=lerp(1.25,-.45,ss(i/16))+(.075 if i%2 else -.075); p,n=gh(x,y); q=ball(1,ft,p+n*.002,(.030,.062,.005),2); q.rotation_mode='QUATERNION'; q.rotation_quaternion=n.to_track_quat('Z','Y'); noshadow(q)
        for i in range(70): x=R0.uniform(-5,5); y=R0.uniform(-2.6,16); r=R0.random()**3*.16+.012; p,n=gh(x,y); b=ball(1,rk,p+n*r*.25,(r*R0.uniform(.8,1.4),r,r*.7),2); b.rotation_euler=(0,0,R0.uniform(0,6)); A=arr(b.data); setarr(b.data,A*(1+.35*npnoise(A,2.,i))[:,None])
        p0,_=gh(1.05,1.75); s.stk=Tower(.80,.62,.055,13,paper(1.7,stripes=60),.05,8,p0+V((0,0,-.02))); s.stk.grow(.72); s.b=Boy(res=1.,L=(-.4,1,.45),rs=2.9,rim='#ffdf9e',rim2='#6fbcff',rs2=1.3,L2=(-1,.1,.3),scarf='#e8481a',fog=False); s.l=point((1.0,1.55,.62),14,'#ffb75e',.15); s.key=sun((.62,-.35,-.45),2.2,'#ffe2b4',1.); s.el=area((-6,9,7),(0,1,.4),4,170,'#5aa8ff'); R=random.Random(4); s.pp=[]; pm=bm_box((.26,.20,.003),paper(2.2))
        for i in range(60): s.pp.append((obj(pm,None),V((R.uniform(-3.4,3.4),R.uniform(-2.6,9),R.uniform(.2,6.5))),[R.uniform(-1,1) for _ in 'abc'],R.uniform(.45,1.1)))
        s.st=motes(120,(-4,-.8,-.2),(4,8,5),.006,glow('#ffe0b0',4.),5)
    def update(s,t):
        u=t-42; drift(s.st,t,(.02,-.02,.03),.08)
        for o,p,w,k in s.pp: z=(p.z-.16*k*u+.1)%6.5-.1; o.location=(p.x+.22*math.sin(t*.7+w[0]*5),p.y+.15*math.cos(t*.6+w[1]*5),z); o.rotation_euler=(w[0]*3+t*.5*w[1],w[1]*3+t*.6*w[2],w[2]*3+t*.3); o.scale=(k,)*3
        SM=P(MOONSIT,hR=(.30,.28,.05),cR=.15,head=(-.20,0,.15)); PK=P(MOONSIT,hR=(.10,-.42,.62),cR=.35,head=(.05,0,.05)); p=act(t,[(0,1,SM),(43.4,.7,PK),(44.95,.7,P(PK,hR=(.40,-.22,.92),cR=.04,eR=(1,.1,-.4),head=(-.24,0,.05),chest=(-.02,0,0)))]); q0,_=s.gh(-.55,1.35); p['loc']=tuple(q0+V((0,0,.005))); p['rz']=math.pi-.22; s.b.pose(t=t*.7,scale=1.,**p)
    def cam(s,t): u=ss(seg(t,41.6,46.7)); return dict(loc=V((lerp(.35,-.05,u),lerp(-3.1,-4.9,u),lerp(.55,1.25,u)))+hand(t,.4),tgt=V((lerp(-.05,-.30,u),6,lerp(1.55,2.15,u)))+hand(t+9,.25),lens=32,f=2.8,focus=(-.5,1.3,.4))
    def post(s,t,cam): x,y,_=persp(cam,(-7,92,31)); return dict(ray=dict(c=(x,y),st=.22,th=1.0,L=.5),exp=1.10,bl=.52,th=1.05,line=.10)
class S_Loop:
    """back out of the Moon, toward his window: joins the first frame"""
    t0,t1=46.5,48.
    def build(s):
        s.r=Room(); [setattr(o,'hide_render',True) for o,*_ in s.r.dust]
    def update(s,t): s.r.ambient(t-48.); [setattr(o,'hide_render',True) for o,*_ in s.r.dust]
    def cam(s,t):
        q=48.-t; y=6.6+26.7*q*(1-q/3.4); k=clamp((y-6.6)/22.4); l=V((lerp(.42,.95,k),y,lerp(2.05,9.6,k**1.25))); a=(M4-l).normalized(); b=(V(tuple(s.r.tiny.location))+V((0,0,.25))-l).normalized(); d=a.lerp(b,ss(k)).normalized(); return dict(loc=l+hand(t-48.,.35),tgt=l+d*4+hand(t-39.,.25),lens=40,f=6,focus=l+d*30)
    def post(s,t,cam): x,y,_=persp(cam,M4); return dict(ray=dict(c=(x,y),st=.20,th=.62,L=.48),exp=1.14,bl=.40,th=1.15,line=.10)
SCENES=[S_Bed,S_Paper,S_Book,S_Field,S_Cup,S_Fridge,S_City,S_Everest,S_Space,S_Half,S_Whisper,S_Boom,S_OnMoon,S_Loop]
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

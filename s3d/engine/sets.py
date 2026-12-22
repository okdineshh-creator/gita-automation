"""set pieces: toon-painted worlds, towers of glowing paper, clouds, city, peaks, planets"""
from boy import *
ENV=np.load('env.npy') if __import__('os').path.exists('env.npy') else np.zeros(3600,np.float32)      # voice loudness per frame, written by vo.py
def env(t): i=int(round(t*30)); return float(ENV[i]) if 0<=i<len(ENV) else 0.
def talk(t,a=1.,w=.031): e=clamp(env(t)*a); return dict(mo=e*.9,jaw=e*.85,mw=w+.006*e) if e>.10 else {}
def seg(t,a,b): return clamp((t-a)/(b-a))
def fog(c,k,d0=0.,sun=(0,1,0),sc=None,sp=6.,z0=0.,H=0.): FOG.update(col=lin(c) if c else (0,0,0),k=k,d0=d0,sun=tuple(sun),scol=lin(sc) if sc else (lin(c) if c else (0,0,0)),sp=sp,z0=z0,H=H)
def dyn(col,st=0.,idv=0.,add=False):
    """emission whose strength can be changed per frame (add = light-like, transparent)"""
    m,g=_newm('dyn'); e=g.n('Emission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=st; sh=e.outputs[0]
    if add: tr=g.n('BsdfTransparent'); ad=g.n('AddShader'); g.ln(sh,ad.inputs[0]); g.ln(tr.outputs[0],ad.inputs[1]); sh=ad.outputs[0]
    m.cycles.emission_sampling='NONE'; o=g.n('OutputMaterial'); g.ln(sh,o.inputs[0]); a=g.n('OutputAOV',aov_name='Mask'); a.inputs['Value'].default_value=idv
    return m,(lambda v,e=e: setattr(e.inputs[1],'default_value',v))
def _newm(k): m=bpy.data.materials.new(k); m.use_nodes=True; m.node_tree.nodes.clear(); return m,G(m)
def toon(light,dark,L,st=1.,lo=-.25,hi=.85,ns=3.,na=.25,rim=None,rs=0.,rp=4.,idv=0.,fg=True,mid=None,bump=0.):
    m,g=_newm('toon'); geo=g.n('NewGeometry'); vm=g.n('VectorMath',operation='DOT_PRODUCT'); N=geo.outputs['Normal']; tc=g.n('TexCoord')
    if bump: nb=g.n('TexNoise'); nb.inputs['Scale'].default_value=ns*6; nb.inputs['Detail'].default_value=8; g.ln(tc.outputs['Object'],nb.inputs['Vector']); b=g.n('Bump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.4/ns; g.ln(nb.outputs[0],b.inputs['Height']); N=b.outputs[0]
    g.ln(N,vm.inputs[0]); vm.inputs[1].default_value=V(L).normalized(); n=g.n('TexNoise'); n.inputs['Scale'].default_value=ns; n.inputs['Detail'].default_value=7; g.ln(tc.outputs['Object'],n.inputs['Vector'])
    v=g.m('ADD',vm.outputs['Value'],g.m('MULTIPLY',g.m('SUBTRACT',n.outputs[0],.5),na*2)); mr=g.n('MapRange',interpolation_type='SMOOTHSTEP'); g.ln(v,mr.inputs[0]); mr.inputs[1].default_value=lo; mr.inputs[2].default_value=hi
    cr=g.n('ValToRGB'); cr.color_ramp.elements[0].color=(*lin(dark),1); cr.color_ramp.elements[1].color=(*lin(light),1)
    if mid: q=cr.color_ramp.elements.new(.5); q.color=(*lin(mid),1)
    g.ln(mr.outputs[0],cr.inputs[0]); e=g.n('Emission'); g.ln(cr.outputs[0],e.inputs[0]); e.inputs[1].default_value=st; sh=e.outputs[0]
    if rs:
        lw=g.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; e2=g.n('Emission'); e2.inputs[0].default_value=(*lin(rim),1); g.ln(g.m('MULTIPLY',g.m('MULTIPLY',g.m('POWER',lw.outputs['Facing'],rp),rs),g.m('ADD',g.m('MULTIPLY',mr.outputs[0],.8),.2)),e2.inputs[1]); ad=g.n('AddShader'); g.ln(sh,ad.inputs[0]); g.ln(e2.outputs[0],ad.inputs[1]); sh=ad.outputs[0]
    import look; look._out(g,sh,idv,fg); return m
def noshadow(o): o.visible_shadow=False; o.visible_diffuse=False; return o
def backdrop(a,st=1.,y=30.,w=None,z=0.,lens=40,x=0.,haze=None):
    h=y*2*18/lens*1.55; w=h*a.shape[1]/a.shape[0]; o=dict(FOG)
    if haze: FOG.update(z0=haze[0],H=haze[1])
    m=tex_emit(img('sky',a),st,fog=bool(haze)); FOG.update(o); return noshadow(plane(w,h,m,(x,y,z),(math.pi/2,0,0)))
def arr(me): a=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); return a.reshape(-1,3)
def setarr(me,a): me.vertices.foreach_set('co',a.astype(np.float32).ravel()); me.update()
def npnoise(p,sc,seed=0,oct=4):
    R=np.random.RandomState(seed); o=np.zeros(len(p),np.float32); am=1.
    for i in range(oct):
        for _ in range(3): d=R.randn(3); d/=np.linalg.norm(d); o+=am*np.sin(p@(d*sc)+R.rand()*6.28)*np.cos(p@(np.roll(d,1)*sc*1.3)+R.rand()*6.28)/3
        am*=.52; sc*=2.03
    return o
def moonball(r,loc,m,seed=3,sub=6,n=70,parent=None):
    me=bm_(lambda b:bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1.)); a=arr(me); R=np.random.RandomState(seed); h=.008*npnoise(a,4,seed)+.004*npnoise(a,14,seed+1)
    for _ in range(n):
        c=R.randn(3); c/=np.linalg.norm(c); s=.035+.20*R.rand()**2.6; d=np.linalg.norm(a-c,axis=1)/s; h+=s*np.where(d<1,-.17*(1-np.clip(d/.92,0,1)**2.4),0)+s*.055*np.exp(-((d-1.02)/.15)**2)
    setarr(me,a*(1+h)[:,None]*r); return noshadow(obj(me,m,loc,parent=parent,smooth=True,name='moon'))
def crowd_mesh(b,m):
    """freeze the boy's current pose into one light mesh"""
    bpy.context.view_layer.update(); vs=[];fs=[];o=0
    for ob in (b.skin,b.clothes,b.fo,b.ho,b.tail,b.ring):
        me=ob.data; a=arr(me); M=np.array(ob.matrix_world); a=a@M[:3,:3].T+M[:3,3]; me.calc_loop_triangles(); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); vs.append(a); fs.append(t.reshape(-1,3)+o); o+=len(a)
    v=np.concatenate(vs); f=np.concatenate(fs); q=bpy.data.meshes.new('p'); q.vertices.add(len(v)); setarr(q,v); q.loops.add(len(f)*3); q.loops.foreach_set('vertex_index',f.ravel()); q.polygons.add(len(f)); q.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype=np.int32)); q.update(calc_edges=True); q.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); q.materials.append(m); return q
class Tower:
    """pillar of stacked glowing sheets, built from slightly crooked bundles"""
    def __init__(s,w,d,ch,n,m,jit=.05,seed=1,loc=(0,0,0),parent=None,rot=(0,0,0)):
        R=random.Random(seed); s.ch=ch; s.root=empty(loc,parent); s.root.rotation_euler=rot; s.o=[]; me=[box((w*R.uniform(.96,1.04),d*R.uniform(.96,1.04),ch*.985),m,bev=min(w,ch)*.04).data for _ in range(5)]
        for x in list(bpy.context.scene.collection.objects)[-5:]: bpy.data.objects.remove(x)
        for i in range(n): s.o.append(obj(me[i%5],None,(R.uniform(-jit,jit)*w,R.uniform(-jit,jit)*d,ch*(i+.5)),(0,0,R.uniform(-1,1)*jit*2.2),parent=s.root))
    def grow(s,h):
        for i,o in enumerate(s.o): z=i*s.ch; k=clamp((h-z)/s.ch); o.hide_render=k<=.001; o.scale=(1,1,max(k,.001)); o.location.z=z+s.ch*k*.5
class Swirl:
    """storm of glowing sheets that spirals in and lands on the pile"""
    def __init__(s,n,size,m,R0,t0,dur,H,life=.7,seed=1,loc=(0,0,0),turns=1.3,zlo=0.,parent=None,p=1.,below=.0):
        R=random.Random(seed); me=box(size,m).data; bpy.data.objects.remove(bpy.context.scene.collection.objects[-1]); s.root=empty(loc,parent); s.d=[]; s.H=H
        for i in range(n): u=(i+.5)/n; s.d.append((obj(me,None,parent=s.root),t0+dur*u**p,u,R.uniform(0,6.283),R.uniform(.6,1.4)*R0,R.uniform(.7,1.4)*life,[R.uniform(-1,1) for _ in range(3)],R.uniform(zlo,zlo+H*.6+R0*.5)))
        s.turns=turns; s.below=below
    def at(s,t,h=None):
        for o,tl,u,a,r,lf,w,z0 in s.d:
            k=(t-tl+lf)/lf; o.hide_render=not(0<k<1)
            if 0<k<1: q=1-k; A=a+q*6.283*s.turns; rr=r*q**.75; zt=(s.H*u if h is None else h); o.location=(math.cos(A)*rr,math.sin(A)*rr,lerp(z0-s.below*q,zt,ss(k)**1.3)+.12*r*math.sin(k*3.14)); o.rotation_euler=(w[0]*q*4,w[1]*q*4,A*.6*q+w[2]*q)
def ring(m,loc=(0,0,0),rot=(0,0,0),w=.03,parent=None,seg=96):
    v=[];f=[]
    for i in range(seg):
        a=i/seg*6.283; v+=[(math.cos(a)*(1-w),math.sin(a)*(1-w),0),(math.cos(a),math.sin(a),0)]; j=(i+1)%seg; f.append((2*i,2*i+1,2*j+1,2*j))
    me=bpy.data.meshes.new('r'); me.from_pydata(v,[],f); return obj(me,m,loc,rot,parent=parent,name='ring')
def gridmesh(nx,ny,fn,m,parent=None,name='grid',smooth=True):
    """fn(u,v arrays)->(...,3)"""
    u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny),indexing='ij'); P=np.asarray(fn(u.ravel(),v.ravel()),np.float32).reshape(-1,3); me=bpy.data.meshes.new(name); i=np.arange(nx*ny).reshape(nx,ny); f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    me.vertices.add(len(P)); setarr(me,P); me.loops.add(len(f)*4); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,len(f)*4,4,dtype=np.int32)); me.update(calc_edges=True); return obj(me,m,parent=parent,smooth=smooth,name=name)
def cloudmesh(seed,m,s=1.,n=11,flat=.62,step=.055):
    R=random.Random(seed); P=[]
    for i in range(n): x=R.uniform(-1.35,1.35); r=R.uniform(.28,.60)*(1.25-.55*abs(x)); P.append(ell((x,R.uniform(-.45,.45),R.uniform(-.02,.32)*(1.2-.5*abs(x))),(r,r*.9,r*flat*1.15),.16))
    P.append(ell((0,0,-.62),(3,3,.52),.12,None,1)); v,f,nn=surf(P,step); v=v+nn*(.045*npnoise(v,5.5,seed,4)+.022*npnoise(v,17,seed+2,3))[:,None]; me=bpy.data.meshes.new('cl'); me.materials.append(m); tomesh(me,v*s,f,nn)
    for p in (0,): me.normals_split_custom_set_from_vertices((nn/np.linalg.norm(nn,axis=1,keepdims=True)).astype(np.float32))
    return me
def cloudcard(seed,col,w,h,loc,st=1.,dens=.5,H=300,W=700):
    import cv2; a=fbm(H,W,2.4,seed,6,.45,.12); yy,xx=np.mgrid[0:H,0:W]; e=np.clip(1-(np.abs(xx/W-.5)*2)**3,0,1)*np.clip(1-(np.abs(yy/H-.5)*2)**2.2,0,1); al=np.clip((a*(.55+.45*e)-(.62-dens*.25))*6,0,1)*e; hi=np.clip((fbm(H,W,5,seed+5,4,.5)-.3)*1.5,.3,1.2); A=np.zeros((H,W,4),np.float32); A[...,:3]=np.array(lin(col),np.float32)*hi[...,None]; A[...,3]=al
    return noshadow(plane(w,h,tex_emit(img('cc%d'%seed,A),st,True),loc,(math.pi/2,0,0)))
def windows_img(seed=1,n=32,p=.42):
    R=np.random.RandomState(seed); S=16; a=np.zeros((n*S,n*S,3),np.float32); C=[lin(c) for c in ('#ffcf7a','#ffb04a','#ffe3ae','#9fd0ff','#ff9a5a')]
    for i in range(n):
        for j in range(n):
            if R.rand()<p*(.5+R.rand()): a[i*S+4:i*S+13,j*S+4:j*S+12]=np.array(C[R.choice(5,p=[.4,.25,.2,.08,.07])])*R.uniform(.35,1.5)
    return a
def facade(im,base='#0d0a1c',rim='#ff9a5a',rs=.5,st=2.6,L=(.3,.8,.5)):
    m,g=_newm('fac'); t=g.n('TexImage'); t.image=im; t.interpolation='Linear'; e=g.n('Emission'); g.ln(t.outputs[0],e.inputs[0]); e.inputs[1].default_value=st
    b=g.n('Emission'); b.inputs[0].default_value=(*lin(base),1); lw=g.n('LayerWeight'); geo=g.n('NewGeometry'); vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Normal'],vm.inputs[0]); vm.inputs[1].default_value=V(L).normalized(); r=g.n('Emission'); r.inputs[0].default_value=(*lin(rim),1); g.ln(g.m('MULTIPLY',g.m('MAXIMUM',vm.outputs['Value'],0.),rs*.35),r.inputs[1])
    a1=g.n('AddShader'); g.ln(e.outputs[0],a1.inputs[0]); g.ln(b.outputs[0],a1.inputs[1]); a2=g.n('AddShader'); g.ln(a1.outputs[0],a2.inputs[0]); g.ln(r.outputs[0],a2.inputs[1]); import look; look._out(g,a2.outputs[0],0.,True); return m
def city(m,mt,n=11,sp=26,seed=4,hole=1,hmax=92):
    R=random.Random(seed); V_=[];F=[];U=[];MI=[]
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            if abs(i)<hole and abs(j)<hole: continue
            for k in range(R.choice((1,1,2,3))):
                w,d=R.uniform(8,18),R.uniform(8,18); D=math.hypot(i,j); h=R.uniform(14,34)+(hmax-34)*max(0,1-D/8)*R.random()**1.4+8*R.random(); x=i*sp+R.uniform(-4,4)+(k-.5)*5*(k>0); y=j*sp+R.uniform(-4,4)
                cd=min((lambda ax,ay,bx_,by_:(lambda u:math.hypot(x-ax-(bx_-ax)*u,y-ay-(by_-ay)*u))(max(0,min(1,((x-ax)*(bx_-ax)+(y-ay)*(by_-ay))/((bx_-ax)**2+(by_-ay)**2)))))(*p,*q) for p,q in zip(((22,-80),(15,-46),(9,-27)),((15,-46),(9,-27),(0,0))))
                if cd<19: h=4.5+4*R.random()       # low roofs where the camera flies
                b=len(V_); 
                for z in (0,h):
                    for a,c in ((-1,-1),(1,-1),(1,1),(-1,1)): V_.append((x+a*w/2,y+c*d/2,z))
                ou,ov=R.randint(0,31)/32,R.randint(0,31)/32
                for a,c,l in ((0,1,w),(1,2,d),(2,3,w),(3,0,d)): F.append((b+a,b+c,b+4+c,b+4+a)); u=round(l/2.6)/32; v=round(h/3.1)/32; U+=[(ou,ov),(ou+u,ov),(ou+u,ov+v),(ou,ov+v)]; MI.append(0)
                F.append((b+4,b+5,b+6,b+7)); U+=[(0,0)]*4; MI.append(1)
                if R.random()<.4: # roof box
                    b2=len(V_); q=R.uniform(2,4)
                    for z in (h,h+q):
                        for a,c in ((-1,-1),(1,-1),(1,1),(-1,1)): V_.append((x+a*q,y+c*q,z))
                    for a,c in ((0,1),(1,2),(2,3),(3,0)): F.append((b2+a,b2+c,b2+4+c,b2+4+a)); U+=[(0,0)]*4; MI.append(1)
                    F.append((b2+4,b2+5,b2+6,b2+7)); U+=[(0,0)]*4; MI.append(1)
    me=bpy.data.meshes.new('city'); me.from_pydata(V_,[],F); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[x for q in U for x in q]); me.materials.append(m); me.materials.append(mt); me.polygons.foreach_set('material_index',MI); me.update(); return obj(me,None,name='city')
def lathe(prof,m,seg=48,**k):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=i/seg*6.283; v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
        for j in range(n-1): q=(i+1)%seg; f.append((i*n+j,q*n+j,q*n+j+1,i*n+j+1))
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); return obj(me,m,smooth=True,**k)

def shape(loops,m,ext=.05,bev=.008,loc=(0,0,0),rot=(math.pi/2,0,0),parent=None,name='shape'):
    """2D outlines with holes, extruded: carved walls, arches, lattice"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=ext; cu.bevel_depth=bev; cu.bevel_resolution=1
    for L in loops:
        sp=cu.splines.new('POLY'); sp.points.add(len(L)-1); sp.use_cyclic_u=True
        for p,q in zip(sp.points,L): p.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); o.location=loc; o.rotation_euler=rot; o.parent=parent; return o
def arch(cx,w,z0,zs,h,n=7,a=.055,N=140,pt=.72):
    """cusped (multifoil) palace arch"""
    P=[(cx-w/2,z0),(cx+w/2,z0)]
    for i in range(N+1):
        q=math.pi*i/N; k=1-a*2/w*(1-abs(math.sin(n*q/1.0)))**1.0*1.0; c=math.cos(q); r=abs(math.sin(q))**pt; P.append((cx+w/2*c*(k if 0<i<N else 1),zs+h*r*(k if 0<i<N else 1)+ (h*.10*max(0,1-abs(c)/.12)**1.5)))
    return P
def rect(x0,z0,x1,z1): return [(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
def jali(x0,z0,x1,z1,s=.115,t=.80):
    """star lattice holes"""
    H=[]; j=0; z=z0+s*.55
    while z<z1-s*.4:
        x=x0+s*.55+(s*.5 if j%2 else 0)
        while x<x1-s*.4: H.append([(x+math.cos(a/12*6.283+.26)*s*.5*t*(1 if a%2 else .62),z+math.sin(a/12*6.283+.26)*s*.5*t*(1 if a%2 else .62)) for a in range(12)]); x+=s
        z+=s*.87; j+=1
    return H
def sun(d,st,col,ang=.6): l=bpy.data.lights.new('s','SUN'); l.energy=st; l.color=lin(col); l.angle=math.radians(ang); o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); return o

def cosmos(h,w,seed=1,a='#04050f',b='#1a1450',c='#7a3a7a',ang=.9,stars=900,band=.9):
    import cv2; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); n=fbm(h,w,3,seed,6,1.,.18); u=(xx/w-.5)*math.cos(ang)*w/h+(yy/h-.5)*math.sin(ang)+(n-.5)*.34; g=np.exp(-(u/.17)**2)*band; d=np.clip((fbm(h,w,5,seed+3,6,1.,.2)-.42)*4,0,1); A=np.array(lin(a),np.float32)[None,None]*np.ones((h,w,1),np.float32)
    A=A+(np.array(lin(b),np.float32)*(g*(.4+d))[...,None]*1.3+np.array(lin(c),np.float32)*(g**2.2*d*.9)[...,None]); A*=(1-.65*g*np.clip((fbm(h,w,7,seed+8,5,1.,.1)-.5)*5,0,1))[...,None]; R=np.random.RandomState(seed+5); S=np.zeros((h,w,3),np.float32)
    for _ in range(stars):
        x,y=R.randint(2,w-3),R.randint(2,h-3)
        if R.rand()>.35+g[y,x]*.9: continue
        q=R.rand()**7*4+.25; col=np.array([(1,.95,.85),(.75,.86,1),(1,.8,.6)][R.choice(3,p=[.6,.28,.12])],np.float32); S[y,x]+=q*col; 
        if q>1.6: S[y-1:y+2,x]+=q*.3*col; S[y,x-1:x+2]+=q*.3*col
    return A+S+.35*cv2.GaussianBlur(S,(0,0),1.4)
def earthmap(seed=2,H=512,W=1024):
    import cv2; n=fbm(H,W,2.6,seed,7,1.,.10); n=(n+np.roll(n[:,::-1],0,1))*.0+n; l=np.clip((n-.53)*14,0,1)[...,None]; y=np.abs(np.linspace(-1,1,H))[:,None,None]; dry=np.clip((fbm(H,W,4,seed+2,5)-.45)*5,0,1)[...,None]; o=np.array(lin('#0a3f8f'),np.float32)*(1-.35*n[...,None])+np.array(lin('#1f8fc0'),np.float32)*np.clip((n-.44)*7,0,1)[...,None]*.6
    g=np.array(lin('#3a8a3c'),np.float32)*(1-dry)+np.array(lin('#c89a52'),np.float32)*dry; A=o*(1-l)+g*l; ice=np.clip((y-.80)*9,0,1); A=A*(1-ice)+ice*.9; c=np.clip((fbm(H,W,4,seed+7,7,.5,.22)-.50)*6.5,0,1)[...,None]*.92; return A*(1-c)+c*np.array([1,.97,.94],np.float32)
def globe(r,loc,L,seed=2,st=1.,atm='#58b8ff',ast=2.4,rot=(0,0,0),night=.03,hi=False,ap=3.2):
    m,g=_newm('earth'); m.cycles.emission_sampling='NONE'; me=bm_(lambda b:bmesh.ops.create_uvsphere(b,u_segments=128,v_segments=64,radius=r,calc_uvs=True)); t=g.n('TexImage'); t.image=img('earth',earthmap_hi(seed) if hi else earthmap(seed)); tc=g.n('TexCoord'); sx=g.n('SeparateXYZ'); g.ln(tc.outputs['Object'],sx.inputs[0]); cm=g.n('CombineXYZ'); g.ln(g.m('ADD',g.m('DIVIDE',g.m('ARCTAN2',sx.outputs[1],sx.outputs[0]),6.28319),.5),cm.inputs[0]); g.ln(g.m('ADD',g.m('DIVIDE',g.m('ARCSINE',g.m('DIVIDE',sx.outputs[2],r)),3.14159),.5),cm.inputs[1]); g.ln(cm.outputs[0],t.inputs[0])
    geo=g.n('NewGeometry'); vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Normal'],vm.inputs[0]); vm.inputs[1].default_value=V(L).normalized(); mr=g.n('MapRange',interpolation_type='SMOOTHSTEP'); g.ln(vm.outputs['Value'],mr.inputs[0]); mr.inputs[1].default_value=-.18; mr.inputs[2].default_value=.75; e=g.n('Emission'); g.ln(t.outputs[0],e.inputs[0]); g.ln(g.m('MULTIPLY',g.m('ADD',mr.outputs[0],night),st),e.inputs[1])
    
    if hi: t2_=g.n('TexImage'); t2_.image=img('cities',LIGHTS); g.ln(cm.outputs[0],t2_.inputs[0]); el=g.n('Emission'); g.ln(t2_.outputs[0],el.inputs[0]); g.ln(g.m('MULTIPLY',g.m('SUBTRACT',1.,g.m('MULTIPLY',mr.outputs[0],5.,cl=True)),2.2),el.inputs[1]); ad=g.n('AddShader'); g.ln(e.outputs[0],ad.inputs[0]); g.ln(el.outputs[0],ad.inputs[1]); e=ad
    lw=g.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; e2=g.n('Emission'); e2.inputs[0].default_value=(*lin(atm),1); g.ln(g.m('MULTIPLY',g.m('MULTIPLY',g.m('POWER',lw.outputs['Facing'],ap),g.m('ADD',mr.outputs[0],.10)),ast),e2.inputs[1]); a=g.n('AddShader'); g.ln(e.outputs[0],a.inputs[0]); g.ln(e2.outputs[0],a.inputs[1]); o=g.n('OutputMaterial'); g.ln(a.outputs[0],o.inputs[0]); q=noshadow(obj(me,m,loc,rot,smooth=True,name='earth'))
    m2,g=_newm('atm'); m2.cycles.emission_sampling='NONE'; lw=g.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; geo=g.n('NewGeometry'); vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Normal'],vm.inputs[0]); vm.inputs[1].default_value=V(L).normalized(); f=g.m('SUBTRACT',1.,lw.outputs['Facing']); e=g.n('Emission'); e.inputs[0].default_value=(*lin(atm),1); x_=g.m('DIVIDE',f,.29); fx=g.m('MULTIPLY',g.m('POWER',g.m('MINIMUM',x_,1.),2.4),g.m('EXPONENT',g.m('MULTIPLY',g.m('MAXIMUM',g.m('SUBTRACT',x_,1.),0.),-2.4))) if hi else g.m('POWER',f,2.6); g.ln(g.m('MULTIPLY',g.m('MULTIPLY',fx,g.m('ADD',g.m('MULTIPLY',vm.outputs['Value'],.8,cl=True),.12)),ast*(.75 if hi else 2.2)),e.inputs[1]); tr=g.n('BsdfTransparent'); a=g.n('AddShader'); g.ln(e.outputs[0],a.inputs[0]); g.ln(tr.outputs[0],a.inputs[1]); bf=g.n('MixShader'); g.ln(geo.outputs['Backfacing'],bf.inputs[0]); g.ln(a.outputs[0],bf.inputs[1]); t2=g.n('BsdfTransparent'); g.ln(t2.outputs[0],bf.inputs[2]); o=g.n('OutputMaterial'); g.ln(bf.outputs[0],o.inputs[0]); noshadow(ball(r*1.045,m2,loc,1,6)); return q
def pool(col,rad,st=1.,parent=None,loc=(0,0,.01)):
    """soft pool of light on the ground"""
    m,g=_newm('pool'); m.cycles.emission_sampling='NONE'; tc=g.n('TexCoord'); ln_=g.n('VectorMath',operation='LENGTH'); g.ln(tc.outputs['Object'],ln_.inputs[0]); v=g.n('Value'); v.outputs[0].default_value=st; q=g.m('DIVIDE',ln_.outputs['Value'],rad); f=g.m('MAXIMUM',g.m('SUBTRACT',g.m('EXPONENT',g.m('MULTIPLY',g.m('MULTIPLY',q,q),-3.2)),.04),0.); e=g.n('Emission'); e.inputs[0].default_value=(*lin(col),1); g.ln(g.m('MULTIPLY',f,v.outputs[0]),e.inputs[1]); tr=g.n('BsdfTransparent'); a=g.n('AddShader'); g.ln(e.outputs[0],a.inputs[0]); g.ln(tr.outputs[0],a.inputs[1]); o=g.n('OutputMaterial'); g.ln(a.outputs[0],o.inputs[0]); return m,(lambda x:setattr(v.outputs[0],'default_value',x))
def birds(n,seed,m,s=1.):
    R=random.Random(seed); o=[]
    for i in range(n): me=bpy.data.meshes.new('bd'); me.from_pydata([(0,-.35,0),(0,.30,0),(-1,0,.2),(1,0,.2)],[],[(0,1,2),(0,3,1)]); o.append((obj(me,m,sc=s*R.uniform(.7,1.2)),R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.5,.5),R.uniform(0,6)))
    return o
def flap(bs,c,v,t,sp):
    for o,a,b,z,p in bs: q=.75*math.sin(t*9+p); me=o.data; me.vertices[2].co.z=q; me.vertices[3].co.z=q; me.update(); o.location=V(c)+V(v)*t+V((a*sp,b*sp,z*sp*.5+.2*math.sin(t*2+p))); o.rotation_euler=(0,0,math.atan2(v[1],v[0])-math.pi/2)
def mountains(m,pk,ext=70,n=300,seed=3,base=0.,oy=0.):
    """pk: (x,y,height,radius)"""
    u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij'); X=u*ext; Y=v*ext+oy; Z=np.full_like(X,base-6.); f1=fbm(n,n,6,seed,6)-.5; f2=fbm(n,n,16,seed+1,6)-.5; wx=(fbm(n,n,4,seed+5,4)-.5)*9; wy=(fbm(n,n,4,seed+6,4)-.5)*9
    for i,(x,y,h,r) in enumerate(pk):
        dx,dy=X+wx*.55-x,Y+wy*.55-y; d=np.hypot(X-x,Y-y); a=np.arctan2(dy,dx); rg=1-np.abs(np.sin(a*2.5+i*1.3+f1*3.2)); rg2=1-np.abs(np.sin(a*6.+i*2.1+f2*4)); q=np.clip(1-d/r*(1.10-.26*rg-.10*rg2),0,1); z=h*(q**1.32)+(rg*.09+rg2*.045)*h*q*(1-q)*2.2; Z=np.maximum(Z,z+(f1*.16+f2*.10)*h*np.clip(q*(1-q)*3.2,0,1))
    P=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32); me=bpy.data.meshes.new('mt'); i=np.arange(n*n).reshape(n,n); f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); me.vertices.add(len(P)); setarr(me,P); me.loops.add(len(f)*4); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,len(f)*4,4,dtype=np.int32)); me.update(calc_edges=True); return obj(me,m,name='mount')

def puffmat(col='#fff0d0',dark='#8a4a5a',L=(0,-1,.4),st=1.,a=.6,pw=1.7):
    """soft-edged smoke puff: solid in the middle, fades out at the rim"""
    m,g=_newm('puff'); m.cycles.emission_sampling='NONE'; geo=g.n('NewGeometry'); vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Normal'],vm.inputs[0]); vm.inputs[1].default_value=V(L).normalized(); mr=g.n('MapRange',interpolation_type='SMOOTHSTEP'); g.ln(vm.outputs['Value'],mr.inputs[0]); mr.inputs[1].default_value=-.7; mr.inputs[2].default_value=.9
    mx=g.n('MixRGB'); g.ln(mr.outputs[0],mx.inputs[0]); mx.inputs[1].default_value=(*lin(dark),1); mx.inputs[2].default_value=(*lin(col),1); e=g.n('Emission'); g.ln(mx.outputs[0],e.inputs[0]); e.inputs[1].default_value=st
    lw=g.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; v=g.n('Value'); v.outputs[0].default_value=a; al=g.m('MULTIPLY',g.m('POWER',g.m('SUBTRACT',1.,lw.outputs['Facing']),pw),v.outputs[0],cl=True); al=g.m('MULTIPLY',al,g.m('SUBTRACT',1.,geo.outputs['Backfacing'])); tr=g.n('BsdfTransparent'); q=g.n('MixShader'); g.ln(al,q.inputs[0]); g.ln(tr.outputs[0],q.inputs[1]); g.ln(e.outputs[0],q.inputs[2]); o=g.n('OutputMaterial'); g.ln(q.outputs[0],o.inputs[0]); return m,(lambda x:setattr(v.outputs[0],'default_value',x))
def puffs(n,m,seed=1,k=4):
    B=[]
    for j in range(k): b=ball(1,m,(0,0,0),1,3); A=arr(b.data); setarr(b.data,A*(1+.42*npnoise(A,1.6,seed+j,4))[:,None]); B.append(b.data); bpy.data.objects.remove(b)
    return [noshadow(obj(B[i%k],None,rot=(i*1.7%6.28,i*2.9%6.28,i*.7%6.28))) for i in range(n)]
def ground(o):
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); b=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()); M=o.matrix_world; I=M.inverted()
    def h(x,y,z0=50):
        p,n,_,_=b.ray_cast(I@V((x,y,z0)),(I.to_3x3()@V((0,0,-1))).normalized()); return ((M@p),(M.to_3x3()@n).normalized()) if p else (V((x,y,0)),V((0,0,1)))
    return h

def earthmap_hi(seed=2,H=2048,W=4096):
    """close view of the Earth: coasts, forests, deserts, snow, swirling cloud bands"""
    import cv2; y=np.linspace(-1,1,H,dtype=np.float32)[:,None]; w1=fbm(H,W,5,seed+40,4)-.5; w2=fbm(H,W,5,seed+41,4)-.5; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); W_=lambda a,k: cv2.remap(a,xx+w1*W*k,yy+w2*H*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    n=W_(fbm(H,W,9,seed,9,1.,.10),.05); l=np.clip((n-.515)*30,0,1)[...,None]; sh=np.clip((n-.455)*11,0,1)[...,None]; dry=np.clip((W_(fbm(H,W,8,seed+2,7),.04)-.44)*5,0,1)[...,None]; tx=(fbm(H,W,60,seed+5,5)-.5)[...,None]; c_=lambda q: np.array(lin(q),np.float32)
    o=c_('#06296e')*(1-sh)+c_('#1c8fc4')*sh; g=c_('#2f7a34')*(1-dry)+c_('#c79a5a')*dry; g=g*(1+tx*1.5); mt=np.clip((W_(fbm(H,W,22,seed+9,6),.03)-.56)*9,0,1)[...,None]*l; A=o*(1-l)+g*l; A=A*(1-mt*.7)+c_('#efe6dc')*mt*.7
    c=np.clip((W_(fbm(H,W,7,seed+7,8,.45,.16),.10)-.50)*5.2,0,1); c=np.maximum(c,np.clip((W_(fbm(H,W,26,seed+17,6,.6,.1),.06)-.58)*8,0,1)*.8)[...,None]; global LIGHTS; R=np.random.RandomState(seed+3); pr=l[...,0]*np.clip((fbm(H,W,16,seed+21,5,1.,.2)-.47)*5,0,1)**1.5; N=420000; px,py=R.randint(2,W-2,N),R.randint(2,H-2,N); k=R.rand(N)<pr[py,px]; L_=np.zeros((H,W),np.float32); np.add.at(L_,(py[k],px[k]),R.rand(k.sum()).astype(np.float32)**4*3+.25); L_=L_+cv2.GaussianBlur(L_,(0,0),1.1)*1.6+cv2.GaussianBlur(L_,(0,0),5)*1.2; LIGHTS=(L_*(1-.85*c[...,0]))[...,None]*c_('#ffbe62'); s_=np.roll(c,(6,10),(0,1)); A=A*(1-.45*s_); return A*(1-c*.94)+c*.94*np.array([1,.97,.94],np.float32)

"""Gold & Ink look: near-black sculpted figures, hot rim light, glowing paper, painted skies. Blender/Cycles."""
import bpy, math, random, numpy as np
from mathutils import Vector as V, Euler, Matrix, noise
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def ramp(t,a,d): return clamp((t-a)/d) if d>0 else float(t>=a)
def ss(x): x=clamp(x); return x*x*(3-2*x)
def eo(x,p=3): return 1-(1-clamp(x))**p
def ei(x,p=3): return clamp(x)**p
def back(x,s=1.7): x=clamp(x)-1; return x*x*((s+1)*x+s)+1
def spring(x,f=2.2,d=5.): return 1-math.exp(-d*max(0,x))*math.cos(f*6.283*max(0,x)) if x>0 else 0.
def lerp(a,b,u): return a+(b-a)*u
def mix(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
def lin(h):
    if not isinstance(h,str): return h
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
FOG=dict(col=(0,0,0),k=0.,d0=0.,sun=(0,1,0),scol=(0,0,0),sp=6.,z0=0.,H=0.)
_m={}
def reset(samples=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=2; c.transparent_max_bounces=12; c.volume_bounces=0; c.caustics_reflective=False; c.caustics_refractive=False
    c.sample_clamp_indirect=3; c.sample_clamp_direct=0; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.adaptive_min_samples=6; c.blur_glossy=1.
    s.view_settings.view_transform='Raw'; s.render.use_motion_blur=True; s.render.motion_blur_shutter=.5; s.render.film_transparent=False
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(.02,.02,.05,1); bg.inputs[1].default_value=1
    vl=bpy.context.view_layer; a=vl.aovs.add(); a.name='Mask'; a.type='VALUE'
    s.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(s.render.image_settings,'media_type') else None
    s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='ZIP'
    return s
def world(c,st=1.): bg=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(*lin(c),1); bg.inputs[1].default_value=st
class G:
    """tiny node helper"""
    lit=False
    def __init__(s,m): s.mat=m; s.t=m.node_tree; s.N=s.t.nodes; s.L=s.t.links
    def n(s,t,**k):
        x=s.N.new('ShaderNode'+t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def ln(s,a,b): s.L.new(a,b)
    def m(s,op,a,b=None,c=None,cl=False):
        x=s.n('Math',operation=op,use_clamp=cl)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.ln(v,x.inputs[i])
        return x.outputs[0]
def _new(k):
    m=bpy.data.materials.new(k); m.use_nodes=True; m.node_tree.nodes.clear(); return m,G(m)
def _out(g,surf,idv,fog=True):
    o=g.n('OutputMaterial'); g.mat.cycles.emission_sampling='FRONT_BACK' if g.lit else 'NONE'
    if fog and FOG['k']>0:
        cd=g.n('CameraData'); f=g.m('SUBTRACT',1.,g.m('EXPONENT',g.m('MULTIPLY',g.m('MAXIMUM',g.m('SUBTRACT',cd.outputs['View Distance'],FOG['d0']),0.),-FOG['k']))); geo=g.n('NewGeometry')
        if FOG['H']: sx=g.n('SeparateXYZ'); g.ln(geo.outputs['Position'],sx.inputs[0]); f=g.m('MULTIPLY',f,g.m('EXPONENT',g.m('MULTIPLY',g.m('MAXIMUM',g.m('SUBTRACT',sx.outputs[2],FOG['z0']),0.),-1./FOG['H'])))
        vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Incoming'],vm.inputs[0]); vm.inputs[1].default_value=-V(FOG['sun']).normalized(); s_=g.m('POWER',g.m('MAXIMUM',vm.outputs['Value'],0.),FOG['sp'])
        mc=g.n('MixRGB'); g.ln(s_,mc.inputs[0]); mc.inputs[1].default_value=(*FOG['col'],1); mc.inputs[2].default_value=(*FOG['scol'],1)
        e=g.n('Emission'); g.ln(mc.outputs[0],e.inputs[0]); mx=g.n('MixShader'); g.ln(f,mx.inputs[0]); g.ln(surf,mx.inputs[1]); g.ln(e.outputs[0],mx.inputs[2]); surf=mx.outputs[0]
    g.ln(surf,o.inputs[0]); a=g.n('OutputAOV',aov_name='Mask'); a.inputs['Value'].default_value=idv
def ink(base='#1a0f12',rim='#ffc56b',rs=2.6,rp=5.,L=(.5,.6,.6),amb=.25,rough=.5,idv=.5,sheen=0.,bump=0.,rim2=None,rs2=0.,L2=(-1,.2,.2),fog=True,wrap=0.):
    k=('ink',str(base),str(rim),rs,rp,tuple(L),amb,rough,idv,sheen,bump,str(rim2),rs2,tuple(L2),fog,str(FOG),wrap)
    if k in _m: return _m[k]
    m,g=_new('ink'); p=g.n('BsdfPrincipled'); p.inputs['Base Color'].default_value=(*lin(base),1); p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=.35
    p.inputs['Sheen Weight'].default_value=sheen
    if bump:
        tc=g.n('TexCoord'); nz=g.n('TexNoise'); nz.inputs['Scale'].default_value=90; g.ln(tc.outputs['Object'],nz.inputs['Vector']); bp=g.n('Bump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.006; g.ln(nz.outputs[0],bp.inputs['Height']); g.ln(bp.outputs[0],p.inputs['Normal'])
    lw=g.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; geo=g.n('NewGeometry'); sh=p.outputs[0]
    for col,st,dr in ((rim,rs,L),(rim2,rs2,L2)):
        if not st or col is None: continue
        d=V(dr).normalized(); vm=g.n('VectorMath',operation='DOT_PRODUCT'); g.ln(geo.outputs['Normal'],vm.inputs[0]); vm.inputs[1].default_value=d
        fac=g.m('MULTIPLY',g.m('POWER',lw.outputs['Facing'],rp),g.m('ADD',g.m('MULTIPLY',g.m('ADD',vm.outputs['Value'],wrap),1-amb,cl=True),amb))
        e=g.n('Emission'); e.inputs[0].default_value=(*lin(col),1); g.ln(g.m('MULTIPLY',fac,st),e.inputs[1]); ad=g.n('AddShader'); g.ln(sh,ad.inputs[0]); g.ln(e.outputs[0],ad.inputs[1]); sh=ad.outputs[0]
    _out(g,sh,idv,fog); _m[k]=m; return m
def glow(col,st=1.,idv=0.,fog=False,cam_only=False):
    k=('glow',str(col),st,idv,fog,cam_only,str(FOG) if fog else '')
    if k in _m: return _m[k]
    m,g=_new('glow'); e=g.n('Emission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=st
    if cam_only: lp=g.n('LightPath'); g.ln(g.m('MULTIPLY',lp.outputs['Is Camera Ray'],st),e.inputs[1])
    _out(g,e.outputs[0],idv,fog); _m[k]=m; return m
def paper(st=2.2,col='#ffcf86',edge='#fff2cf',stripes=0.,dark=.35,idv=.0,fog=False,axis=2,soft=0.):
    """glowing handmade paper; stripes = sheets per unit along object z"""
    k=('paper',st,str(col),str(edge),stripes,dark,idv,fog,axis,soft,str(FOG) if fog else '')
    if k in _m: return _m[k]
    m,g=_new('paper'); g.lit=True; tc=g.n('TexCoord'); n1=g.n('TexNoise'); n1.inputs['Scale'].default_value=7; n1.inputs['Detail'].default_value=8; g.ln(tc.outputs['Object'],n1.inputs['Vector'])
    n2=g.n('TexNoise'); n2.inputs['Scale'].default_value=70; g.ln(tc.outputs['Object'],n2.inputs['Vector'])
    v=g.m('ADD',g.m('MULTIPLY',n1.outputs[0],.75),g.m('ADD',g.m('MULTIPLY',n2.outputs[0],.35),.32))
    if stripes:
        sx=g.n('SeparateXYZ'); g.ln(tc.outputs['Object'],sx.inputs[0]); wob=g.m('MULTIPLY',n1.outputs[0],.22); z=g.m('ADD',g.m('MULTIPLY',sx.outputs[axis],stripes),wob); fr=g.m('FRACT',z)
        s=g.m('SMOOTH_MIN',g.m('MULTIPLY',fr,4.),g.m('MULTIPLY',g.m('SUBTRACT',1.,fr),4.),.5); s=g.m('MINIMUM',s,1.); fl=g.m('FLOOR',z); wn=g.n('TexWhiteNoise',noise_dimensions='1D'); g.ln(fl,wn.inputs['W'])
        v=g.m('MULTIPLY',v,g.m('ADD',g.m('MULTIPLY',s,1-dark),dark)); v=g.m('MULTIPLY',v,g.m('ADD',g.m('MULTIPLY',wn.outputs[0],.55),.62))
    cr=g.n('ValToRGB'); cr.color_ramp.elements[0].color=(*[x*.55 for x in lin('#ff8a2a')],1); cr.color_ramp.elements[1].color=(*lin(edge),1); cr.color_ramp.elements[1].position=1.; e1=cr.color_ramp.elements.new(.5); e1.color=(*lin(col),1); g.ln(v,cr.inputs[0])
    e=g.n('Emission'); g.ln(cr.outputs[0],e.inputs[0]); g.ln(g.m('MULTIPLY',v,st),e.inputs[1]); _out(g,e.outputs[0],idv,fog); _m[k]=m; return m
def tex_emit(img,st=1.,alpha=False,fog=False):
    m,g=_new('tex'); im=g.n('TexImage'); im.image=img; im.extension='EXTEND'; e=g.n('Emission'); g.ln(im.outputs[0],e.inputs[0]); e.inputs[1].default_value=st; sh=e.outputs[0]
    lp=g.n('LightPath'); g.ln(g.m('MULTIPLY',g.m('ADD',g.m('MULTIPLY',lp.outputs['Is Camera Ray'],.75),.25),st),e.inputs[1])
    if alpha: tr=g.n('BsdfTransparent'); mx=g.n('MixShader'); g.ln(im.outputs[1],mx.inputs[0]); g.ln(tr.outputs[0],mx.inputs[1]); g.ln(sh,mx.inputs[2]); sh=mx.outputs[0]
    _out(g,sh,0.,fog); return m
def img(name,a):
    """float HxWx3/4 linear array -> image"""
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=True,float_buffer=True); b=np.ones((h,w,4),np.float32); b[...,:a.shape[2]]=a; im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(b[::-1].ravel()); im.update(); return im
def obj(data,m=None,loc=(0,0,0),rot=(0,0,0),sc=1,parent=None,smooth=False,name='o'):
    o=bpy.data.objects.new(name,data); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc
    if m and data and not data.materials: data.materials.append(m)
    if smooth: data.polygons.foreach_set('use_smooth',[True]*len(data.polygons))
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),parent=None): o=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.parent=parent; return o
import bmesh
def bm_(fn): b=bmesh.new(); fn(b); me=bpy.data.meshes.new('m'); b.to_mesh(me); b.free(); return me
def ball(r,m,loc=(0,0,0),sc=1.,sub=4,parent=None,rot=(0,0,0),name='ball'): return obj(bm_(lambda b:bmesh.ops.create_icosphere(b,subdivisions=sub,radius=r)),m,loc,rot,sc,parent,True,name)
def box(s,m,loc=(0,0,0),rot=(0,0,0),bev=.0,parent=None,seg=2,name='box'):
    def f(b):
        bmesh.ops.create_cube(b,size=1)
        for v in b.verts: v.co=V((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
        if bev: bmesh.ops.bevel(b,geom=b.edges[:],offset=min(bev,min(s)*.45),segments=seg,affect='EDGES',profile=.5)
    return obj(bm_(f),m,loc,rot,1,parent,False,name)
def plane(w,h,m,loc=(0,0,0),rot=(0,0,0),parent=None,n=1,name='plane'):
    me=bpy.data.meshes.new('p'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); return obj(me,m,loc,rot,1,parent,False,name)
def cyl(r,h,m,loc=(0,0,0),rot=(0,0,0),r2=None,parent=None,seg=48,bev=0.,name='cyl'):
    def f(b):
        bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
        if bev: bmesh.ops.bevel(b,geom=[e for e in b.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6],offset=bev,segments=3,affect='EDGES',profile=.5)
    return obj(bm_(f),m,loc,rot,1,parent,True,name)
def tube(pts,r,m,parent=None,loc=(0,0,0),rad=None,cyc=False,name='tube',poly=False):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.use_fill_caps=True; sp=cu.splines.new('POLY' if poly or len(pts)<3 else 'NURBS'); sp.points.add(len(pts)-1)
    for i,(p,q) in enumerate(zip(sp.points,pts)): p.co=(*q,1); p.radius=1 if rad is None else rad[i]
    if sp.type=='NURBS': sp.use_endpoint_u=not cyc; sp.order_u=min(4,len(pts)); sp.resolution_u=6
    sp.use_cyclic_u=cyc; o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); o.parent=parent; o.location=loc; return o
def setpts(o,pts,rad=None):
    for i,(p,q) in enumerate(zip(o.data.splines[0].points,pts)):
        p.co=(*q,1)
        if rad is not None: p.radius=rad[i]
def area(loc,target,size,energy,col='#ffffff',vis=False,parent=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=energy; l.size=size; l.shape='DISK'; l.color=lin(col); o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis; o.visible_glossy=False; o.parent=parent; return o
def point(loc,energy,col,r=.1,parent=None): l=bpy.data.lights.new('p','POINT'); l.energy=energy; l.color=lin(col); l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.parent=parent; o.visible_camera=False; o.visible_glossy=False; return o
class Cam:
    def __init__(s,lens=50):
        c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.aperture_blades=0; c.clip_start=.02; c.clip_end=5000; s.c=c; s.o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(s.o); bpy.context.scene.camera=s.o; s.o.rotation_mode='QUATERNION'
    def apply(s,fn,t,fr,fps=30):
        s.o.animation_data_clear(); prev=None
        for k in (-1,0,1):
            d=fn(t+k/fps); q=(V(d['tgt'])-V(d['loc'])).to_track_quat('-Z','Y')@Euler((0,0,d.get('roll',0))).to_quaternion()
            if prev and prev.dot(q)<0: q=-q
            prev=q; s.o.location=V(d['loc']); s.o.rotation_quaternion=q; s.o.keyframe_insert('location',frame=fr+k); s.o.keyframe_insert('rotation_quaternion',frame=fr+k)
        for fc in _curves(s.o):
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        d=fn(t); s.c.lens=d.get('lens',50); s.c.dof.aperture_fstop=d.get('f',2.8); s.c.dof.focus_distance=max(.05,(V(d.get('focus',d['tgt']))-V(d['loc'])).length)
def _curves(o):
    a=o.animation_data.action
    if hasattr(a,'fcurves'): return list(a.fcurves)
    return [f for l in a.layers for st in l.strips for b in st.channelbags for f in b.fcurves]
def hand(t,a=1.,s=0.): return V((noise.noise(V((t*.55,s,1.3)))*.05+noise.noise(V((t*1.9,s,5.1)))*.010,noise.noise(V((t*.5,s,2.2)))*.03,noise.noise(V((t*.6,s,3.7)))*.05+noise.noise(V((t*2.2,s,8.4)))*.010))*a
def shake(t,t0,amp,dur=.5): u=t-t0; return V((math.sin(u*71),math.sin(u*53+1),math.sin(u*89+2)))*amp*max(0,1-u/dur)**2 if 0<=u<dur else V()
def motes(n,lo,hi,r,m,seed=1,sub=1):
    R=random.Random(seed); me=bm_(lambda b:bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1)); me.materials.append(m); out=[]
    for i in range(n):
        p=V([R.uniform(a,b) for a,b in zip(lo,hi)]); o=obj(me,None,p,sc=r*R.uniform(.4,1.6)); out.append((o,p,R.uniform(0,9),R.uniform(.5,1.5)))
    return out
def drift(ms,t,v=(0,0,.1),w=.08,lo=None,hi=None):
    for o,p,s,k in ms:
        q=p+V(v)*t*k+V((noise.noise(V((t*.4,s,0))),noise.noise(V((t*.4,s,3))),noise.noise(V((t*.4,s,6)))))*w
        if lo is not None: q=V([a+(x-a)%(b-a) for x,a,b in zip(q,lo,hi)])
        o.location=q
# ---------------- painted skies (numpy) ----------------
def fbm(h,w,sc,seed=0,oct=5,ax=1.,warp=0.):
    import cv2; R=np.random.RandomState(seed); a=np.zeros((h,w),np.float32); am=1.; tot=0
    for i in range(oct):
        gh=max(2,int(sc*2**i)); gw=max(2,int(sc*ax*2**i*w/h)); a+=am*cv2.resize(R.rand(gh+3,gw+3).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); tot+=am; am*=.55
    a/=tot
    if warp:
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); a=cv2.remap(a,xx+warp*(fbm(h,w,3,seed+9,3)-.5)*w,yy+warp*(fbm(h,w,3,seed+17,3)-.5)*h,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return a
def sky(h,w,stops,seed=1,cloud=.5,ccol=None,glow=None,brush=.5,stars=0,ax=.35,calm=None):
    """stops: [(v0..1 from top,colour)], glow: list of (x,y,r,colour,strength) in 0..1"""
    import cv2; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); n=fbm(h,w,2.2,seed,6,ax,.10); v=np.clip(yy/h+(n-.5)*.34*cloud*(1 if calm is None else np.clip((np.abs(yy/h-calm)-.012)/.20,0,1)),0,1); P=[s[0] for s in stops]; C=np.array([lin(s[1]) for s in stops],np.float32)
    a=np.stack([np.interp(v,P,C[:,i]) for i in range(3)],-1).astype(np.float32)
    if ccol: m=np.clip((fbm(h,w,3,seed+4,6,ax,.16)-.5)*4,0,1)[...,None]*cloud*(1 if calm is None else np.clip((calm-.03-yy/h)/.10,0,1)[...,None]); a=a*(1-m*.8)+np.array(lin(ccol),np.float32)*m*.8
    for gx,gy,r,c,s in (glow or []): d=np.sqrt((xx/w-gx)**2+((yy/h-gy)*h/w)**2)/r; a+=np.array(lin(c),np.float32)*(s*np.exp(-d*d*2.2)+s*.35*np.exp(-d*1.6))[...,None]
    if brush:   # oil-paint strokes: smear along a flowing direction
        ang=fbm(h,w,2.5,seed+30,3)*5.2-1.2; acc=a.copy(); L=int(h/90*brush*2)+2; dx,dy=np.cos(ang),np.sin(ang)*.55; nz=fbm(h,w,150,seed+31,2)[...,None]*.36+.82; b=a*nz; acc[:]=0
        for i in range(-L,L+1): acc+=cv2.remap(b,(xx+dx*i*1.5).astype(np.float32),(yy+dy*i*1.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        a=acc/(2*L+1)
    if stars:
        R=np.random.RandomState(seed+3)
        for _ in range(stars): x,y=R.randint(2,w-3),R.randint(2,h-3); b=R.rand()**6*3+.15; a[y,x]+=b; a[y-1:y+2,x-1:x+2]+=b*.18
    return np.maximum(a,0)

import ctypes, numpy as np, os
from mathutils import Vector as V, Matrix, Euler
from skimage.measure import marching_cubes
_l=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sdf.so'))
_f=ctypes.POINTER(ctypes.c_float); _i=ctypes.POINTER(ctypes.c_int)
I9=(1,0,0,0,1,0,0,0,1)
def rot(e): m=Euler(e).to_matrix().transposed(); return tuple(m[i][j] for i in range(3) for j in range(3))
def ell(c,r,k=0,e=None,op=0,M=None):
    R=I9 if e is None and M is None else (rot(e) if M is None else tuple(M.transposed()[i][j] for i in range(3) for j in range(3)))
    r=(r,)*3 if isinstance(r,(int,float)) else r; return [0,op,k,*c,0,0,0,0,0,*R,*r,0]
def cap(a,b,ra,rb=None,k=0,op=0): return [1,op,k,*a,*b,ra,ra if rb is None else rb,*I9,0,0,0,0]
def bx(c,h,r=.01,k=0,e=None,op=0): return [2,op,k,*c,0,0,0,0,0,*(I9 if e is None else rot(e)),*h,r]
def field(prims,lo,hi,s):
    P=np.asarray(prims,np.float32); N=np.ceil((np.asarray(hi)-np.asarray(lo))/s).astype(np.int32)+1; o=np.asarray(lo,np.float32); out=np.empty(int(np.prod(N)),np.float32)
    _l.sdf(P.ctypes.data_as(_f),len(P),o.ctypes.data_as(_f),ctypes.c_float(s),N.ctypes.data_as(_i),out.ctypes.data_as(_f)); return out.reshape(N)
def bounds(prims,pad=.03):
    lo=np.full(3,1e9); hi=-lo
    for p in prims:
        if p[1]!=0: continue
        if p[0]==1:
            for c,r in ((p[3:6],p[9]),(p[6:9],p[10])): lo=np.minimum(lo,np.array(c)-r); hi=np.maximum(hi,np.array(c)+r)
        else: r=max(p[20:23])*(1 if p[0]==0 else 1.74); lo=np.minimum(lo,np.array(p[3:6])-r); hi=np.maximum(hi,np.array(p[3:6])+r)
    return lo-pad,hi+pad
def surf(prims,s,lohi=None):
    lo,hi=lohi or bounds(prims); d=field(prims,lo,hi,s); v,f,n,_=marching_cubes(d,0.,spacing=(s,)*3); return v+np.asarray(lo),f[:,::-1],n
def tomesh(me,v,f,n):
    me.clear_geometry(); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(len(f)*3); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.normals_split_custom_set_from_vertices(n.astype(np.float32)); me.update()

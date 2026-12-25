"""No puppet part may touch the edge of its hidden canvas (that is how Krishna's feather got cut off). Prints 'cut: 0' when all is fine."""
import sys,os,inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tholu
bad={}; mk0=tholu.make
def mk(x0,y0,x1,y1,k,fn):
    s=mk0(x0,y0,x1,y1,k,fn); a=np.array(s.img.toarray())[...,3]; e=[n for n,v in zip('top bottom left right'.split(),(a[0],a[-1],a[:,0],a[:,-1])) if (v>40).sum()>3]
    if e:
        f=[x for x in inspect.stack()[1:4]]; bad[(f[0].function,x0,y0,x1,y1)]=e
    return s
import cast,cast2,sets
for m in list(sys.modules.values()):
    if getattr(m,'make',None) is mk0: m.make=mk
from kit import ACTORS,PO,S
for m in list(sys.modules.values()):
    if getattr(m,'make',None) is mk0: m.make=mk
su=S.Surface.MakeRasterN32Premul(1400,2000); c=su.getCanvas(); n=0
for k,a in ACTORS.items():
    for pn,p in PO.items():
        q={**p}; q.pop('_d',None); a.draw(c,700,1000,**q); n+=1
for k,v in bad.items(): print('CUT',k,v)
print('checked',len(ACTORS),'puppets x',len(PO),'poses; cut:',len(bad))

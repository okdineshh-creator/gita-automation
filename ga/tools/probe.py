import sys, json, os
from pathlib import Path
sys.path.insert(0,'tools'); import ga_env
ep=Path('episodes/s001').resolve(); ga_env.setup(ep,60,1.0); ga_env.patch_layout()
import render3, shotlib, acting3, puppets3
film,_=render3.load_film(ep)
print(type(film), [k for k in vars(film)])
sh=film.shots[4]; print({k:(type(v).__name__, (v if isinstance(v,(int,float,str,tuple)) else '')) for k,v in vars(sh).items()})
cam=sh.cam if hasattr(sh,'cam') else None
for k,v in vars(sh).items():
    if 'cam' in k.lower(): cam=v; print('cam attr',k,type(v), vars(v) if hasattr(v,'__dict__') else v)
if cam is not None:
    for u in (0,0.25,0.5,0.75,1.0):
        t=sh.t0+u*(sh.t1-sh.t0); print(round(t,3), cam.at(t))
print('EASE samples'); 
for n,f in acting3.EASE.items(): print(n,[round(f(u/10),3) for u in range(11)])
print(render3.SHINE, os.environ.get('R3_SHINE'))
import inspect
print(inspect.signature(render3.Film.frame), inspect.signature(render3.Comp.frame), inspect.signature(render3.Cam.at), inspect.signature(shotlib.LinCam.at))
print('Cam init', inspect.signature(render3.Cam.__init__) if '__init__' in vars(render3.Cam) else vars(render3.Cam).keys())
print('LinCam', vars(shotlib.LinCam).keys())
print(puppets3.full({}))

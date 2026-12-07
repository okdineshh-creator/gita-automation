# Loader for the recovered compiled module; caption centre is moved up out of the YouTube UI zone (GA_CAP_Y).
import marshal as _m, os as _os, pathlib as _p
_co = _m.loads(_p.Path(__file__).with_suffix(".pyc").read_bytes()[16:])
_y = int(_os.environ.get("GA_CAP_Y", "1640"))
_co = _co.replace(co_consts=tuple(_y if (type(c) is int and c == 1640) else c for c in _co.co_consts))
exec(_co, globals())

import marshal as _m, pathlib as _p
exec(_m.loads(_p.Path(__file__).with_suffix(".pyc").read_bytes()[16:]), globals())

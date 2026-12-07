#!/usr/bin/env python3
"""Render an episode SHOT BY SHOT (one mp4 per shot, cached by content hash), check each, then join.
usage: render_shots.py <episode_dir> [--fps 60] [--scale 1] [--only 3,7] [--workers 2] [--blur 0.35]
A shot is only re-rendered when its own data or timing changed, so finished shots are reused."""
import argparse, hashlib, json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import ga_env
import numpy as np

def shot_key(spec, t0, t1, tl, fps, scale, blur):
    speech = any(c.get("speech", None) is not False for sp in spec for c in sp.get("cast", []))
    blob = json.dumps([spec, round(t0, 4), round(t1, 4), fps, scale, blur, ga_env.BAND_Y,
                       tl if speech else None], sort_keys=True, ensure_ascii=False)
    return hashlib.sha1(blob.encode()).hexdigest()[:12]

def render_one(job):
    ep, i, fps, scale, blur, out = job
    ga_env.setup(ep, fps, scale); ga_env.patch_layout()
    import render3
    film, _ = render3.load_film(Path(ep))
    sh = film.shots[i]; a = int(round(sh.t0 * fps)); b = int(round(sh.t1 * fps))
    EPS = 1e-4 / fps   # sample just inside the frame so a cut never shows one frame of the previous shot
    first = film.frame(a / fps + EPS); h, w = first.shape[:2]
    tmp = str(out) + ".tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps),
                           "-i", "-", "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                           "-threads", "1", tmp], stdin=subprocess.PIPE)
    prev = None; lum = []; diffs = []; stills = {}
    t_start = time.time()
    for n in range(a, b):
        f = first if n == a else film.frame(n / fps + EPS)
        g = f[::8, ::8].astype(np.int16)
        lum.append(float(g.mean()))
        if prev is not None: diffs.append(float(np.abs(g - prev[1]).mean()))
        outf = f
        if blur and prev is not None:   # shutter blend inside the shot only (never across a cut)
            outf = (f.astype(np.float32) * (1 - blur) + prev[0].astype(np.float32) * blur + 0.5).astype(np.uint8)
        ff.stdin.write(np.ascontiguousarray(outf).tobytes())
        prev = (f, g)
        if n in (a, (a + b) // 2, b - 1): stills[n] = f[::4, ::4].copy()
    ff.stdin.close()
    if ff.wait(): raise SystemExit(f"ffmpeg failed on shot {i}")
    os.replace(tmp, out)
    d = np.array(diffs) if diffs else np.zeros(1); med = float(np.median(d)) + 1e-6
    pops = [int(k) for k in np.where((d > 12 * med) & (d > 6.0))[0]]          # sudden jump inside a shot
    stuck = int((d < 1e-4).sum())                                             # frames with no change at all
    np.savez_compressed(str(out) + ".stills.npz", **{f"f{k}": v for k, v in stills.items()})
    return dict(i=i, name=sh.name, t0=sh.t0, t1=sh.t1, frames=b - a, sec_per_frame=round((time.time() - t_start) / max(1, b - a), 3),
                black=int(sum(l < 3.0 for l in lum)), pops=pops, still_frames=stuck, motion_med=round(med, 4))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--scale", type=float, default=1.0); ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2); ap.add_argument("--blur", type=float, default=0.35)
    a = ap.parse_args(); ep = Path(a.ep).resolve()
    ga_env.setup(ep, a.fps, a.scale); ga_env.patch_layout()
    import render3
    film, _ = render3.load_film(ep)
    specs = json.loads((ep / "shots.json").read_text(encoding="utf-8"))["shots"]
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    segdir = ep / f"shots_{a.fps}_{a.scale:g}"; segdir.mkdir(exist_ok=True)
    only = {int(x) for x in a.only.split(",") if x}
    jobs = []; outs = []
    for i, (sh, spec) in enumerate(zip(film.shots, specs)):
        sp = specs[0] if spec.get("loop") else spec
        key = shot_key([sp, spec], sh.t0, sh.t1, tl["lines"], a.fps, a.scale, a.blur)
        out = segdir / f"{i+1:02d}_{key}.mp4"; outs.append(out)
        if (only and (i + 1) not in only and out.exists()) or (not only and out.exists()): continue
        if only and (i + 1) not in only: continue
        jobs.append((str(ep), i, a.fps, a.scale, a.blur, out))
    print(f"{len(film.shots)} shots, {len(jobs)} to render, {len(film.shots)-len(jobs)} reused", flush=True)
    rep_path = segdir / "report.json"; rep = json.loads(rep_path.read_text()) if rep_path.exists() else {}
    if jobs:
        from multiprocessing import get_context
        with get_context("spawn").Pool(min(a.workers, len(jobs))) as pool:
            for r in pool.imap_unordered(render_one, jobs):
                rep[str(r["i"] + 1)] = r; rep_path.write_text(json.dumps(rep, indent=1))
                flag = "" if not (r["black"] or r["pops"]) else "  <-- CHECK"
                print(f"shot {r['i']+1:02d} {r['name'][:28]:28s} {r['frames']:4d} fr {r['sec_per_frame']}s/fr black={r['black']} pops={len(r['pops'])} still={r['still_frames']}{flag}", flush=True)
        rep_path.write_text(json.dumps(rep, indent=1))
    missing = [o for o in outs if not o.exists()]
    if missing: print("not joined:", len(missing), "shots missing"); return
    lst = segdir / "list.txt"; lst.write_text("".join(f"file '{o.name}'\n" for o in outs))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(ep / "picture3.mp4")], check=True)
    # contact sheet: start / middle / end of every shot
    from PIL import Image
    tiles = []
    for o in outs:
        z = np.load(str(o) + ".stills.npz"); tiles += [z[k] for k in sorted(z.files, key=lambda s: int(s[1:]))]
    th, tw = tiles[0].shape[:2]; cols = 9; rows = -(-len(tiles) // cols)
    sheet = Image.new("RGB", (cols * (tw + 4), rows * (th + 4)), (30, 30, 30))
    for n, t in enumerate(tiles): sheet.paste(Image.fromarray(t), ((n % cols) * (tw + 4), (n // cols) * (th + 4)))
    sheet.save(ep / "sheet_shots.jpg", quality=80)
    bad = {k: v for k, v in rep.items() if v["black"] or v["pops"]}
    print("joined ->", ep / "picture3.mp4", "| shots needing a look:", sorted(map(int, bad)) or "none")
if __name__ == "__main__": main()

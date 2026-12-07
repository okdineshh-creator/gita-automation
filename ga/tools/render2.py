#!/usr/bin/env python3
"""Render an episode shot by shot WITH the premium finish pass (fx.py). One mp4 per shot, cached by content hash, then joined.
usage: render2.py <episode_dir> [--fps 60] [--scale 1] [--only 3,7] [--workers 2] [--blend 0.2]
       render2.py <episode_dir> --stills 0.08,0.5,0.92 [--scale 0.5] [--only ..] [--debug]   -> review sheet(s), no video
Needs shots.json (engine shot data) and fx.json (camera keys, glints, spark per shot name)."""
import argparse, hashlib, json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import ga_env
import numpy as np

def load(ep, fps, scale):
    ga_env.setup(ep, fps, scale); ga_env.patch_layout()
    import render3, puppets3, fx
    film, _ = render3.load_film(Path(ep))
    FX = json.loads((Path(ep) / "fx.json").read_text(encoding="utf-8"))
    for sh in film.shots:
        s = FX.get(sh.name)
        if s and s.get("cam"): sh.cam = fx.EasedCam(sh.t0, sh.t1, s["cam"])
    return film, FX, fx, puppets3

def shot_key(spec, fxs, t0, t1, tl, fps, scale, blend, ver):
    speech = any(c.get("speech", None) is not False for sp in spec for c in sp.get("cast", []))
    blob = json.dumps([spec, fxs, round(t0, 4), round(t1, 4), fps, scale, blend, ga_env.BAND_Y, ver, tl if speech else None], sort_keys=True, ensure_ascii=False)
    return hashlib.sha1(blob.encode()).hexdigest()[:12]

def render_one(job):
    ep, i, fps, scale, blend, out = job
    film, FX, fx, puppets3 = load(ep, fps, scale)
    sh = film.shots[i]; fxs = FX.get(sh.name, {})
    a = int(round(sh.t0 * fps)); b = int(round(sh.t1 * fps)); EPS = 1e-4 / fps
    first = film.frame(a / fps + EPS); h, w = first.shape[:2]
    post = fx.Post(w, h, scale, fps)
    tmp = str(out) + ".tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps),
                           "-i", "-", "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "13",
                           "-threads", "1", tmp], stdin=subprocess.PIPE)
    prev = None; lum = []; diffs = []; stills = {}; t_start = time.time()
    for n in range(a, b):
        t = n / fps + EPS
        raw = first if n == a else film.frame(t)
        src = raw
        if blend and prev is not None:   # light shutter blend for moving limbs, inside the shot only
            src = (raw.astype(np.float32) * (1 - blend) + prev.astype(np.float32) * blend + 0.5).astype(np.uint8)
        f = post.apply(src, sh, fxs, t, puppets3)
        g = f[::8, ::8].astype(np.int16); lum.append(float(g.mean()))
        if len(lum) > 1: diffs.append(float(np.abs(g - pg).mean()))
        pg = g; prev = raw
        ff.stdin.write(np.ascontiguousarray(f).tobytes())
        if n in (a, (a + b) // 2, b - 1): stills[n] = f[::4, ::4].copy()
    ff.stdin.close()
    if ff.wait(): raise SystemExit(f"ffmpeg failed on shot {i}")
    os.replace(tmp, out)
    d = np.array(diffs) if diffs else np.zeros(1); med = float(np.median(d)) + 1e-6
    pops = [int(k) for k in np.where((d > 14 * med) & (d > 9.0))[0]]
    np.savez_compressed(str(out) + ".stills.npz", **{f"f{k}": v for k, v in stills.items()})
    return dict(i=i, name=sh.name, t0=sh.t0, t1=sh.t1, frames=b - a, sec_per_frame=round((time.time() - t_start) / max(1, b - a), 3),
                black=int(sum(l < 3.0 for l in lum)), pops=pops, still_frames=int((d < 1e-4).sum()), motion_med=round(med, 4))

def stills_mode(a, ep):
    from PIL import Image, ImageDraw
    film, FX, fx, puppets3 = load(ep, a.fps, a.scale)
    us = [float(x) for x in a.stills.split(",")]; only = {int(x) for x in a.only.split(",") if x}
    tiles = []; labels = []; post = None
    for i, sh in enumerate(film.shots):
        if only and (i + 1) not in only: continue
        fxs = FX.get(sh.name, {})
        for u in us:
            t = sh.t0 + u * (sh.t1 - sh.t0 - 1 / a.fps)
            raw = film.frame(t)
            if post is None: post = fx.Post(raw.shape[1], raw.shape[0], a.scale, a.fps)
            f = post.apply(raw, sh, fxs, t, puppets3)
            if a.debug:
                im = Image.fromarray(f); d = ImageDraw.Draw(im); cam = sh.cam.at(t)
                for act, _, _ in sh.cast_at(t):
                    for j, col in (("hand", (0, 255, 0)), ("crown", (255, 0, 255)), ("heart", (0, 255, 255))):
                        w = fx.joint_world(sh, act.who, j, t, puppets3); sx, sy = post.proj(cam, w)
                        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], outline=col, width=2)
                # world grid every 100 px
                for gx in range(0, 1100, 100):
                    sx, _ = post.proj(cam, (gx, 0)); d.line([sx, 0, sx, 14], fill=(255, 255, 0)); d.text((sx + 2, 14), str(gx), fill=(255, 255, 0))
                for gy in range(600, 1700, 100):
                    _, sy = post.proj(cam, (0, gy)); d.line([0, sy, 14, sy], fill=(255, 255, 0)); d.text((16, sy - 5), str(gy), fill=(255, 255, 0))
                f = np.array(im)
            tiles.append(f); labels.append(f"{i+1} {sh.name} @{t:.2f}")
    h, w = tiles[0].shape[:2]; cols = a.cols; rows = -(-len(tiles) // cols)
    sheet = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), (30, 30, 30)); d = ImageDraw.Draw(sheet)
    for n, tl in enumerate(tiles):
        x, y = (n % cols) * (w + 4), (n // cols) * (h + 4); sheet.paste(Image.fromarray(tl), (x, y)); d.text((x + 6, y + 6), labels[n], fill=(255, 255, 0))
    out = Path(a.out or (Path(ep) / "stills.jpg")); sheet.save(out, quality=82); print("stills ->", out, len(tiles))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--scale", type=float, default=1.0); ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2); ap.add_argument("--blend", type=float, default=0.2)
    ap.add_argument("--stills", default=""); ap.add_argument("--debug", action="store_true"); ap.add_argument("--cols", type=int, default=6); ap.add_argument("--out", default="")
    a = ap.parse_args(); ep = Path(a.ep).resolve()
    if a.stills: return stills_mode(a, ep)
    film, FX, fx, _ = load(ep, a.fps, a.scale)
    kf = ep / "shots_key.json"   # written when cuts are frozen for the voice; keeps cache keys of silent shots unchanged
    specs = json.loads((kf if kf.exists() else ep / "shots.json").read_text(encoding="utf-8"))["shots"]
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    segdir = ep / f"shots2_{a.fps}_{a.scale:g}"; segdir.mkdir(exist_ok=True)
    only = {int(x) for x in a.only.split(",") if x}; jobs = []; outs = []
    for i, (sh, spec) in enumerate(zip(film.shots, specs)):
        sp = specs[0] if spec.get("loop") else spec
        key = shot_key([sp, spec], FX.get(sh.name, {}), sh.t0, sh.t1, tl["lines"], a.fps, a.scale, a.blend, fx.VERSION)
        out = segdir / f"{i+1:02d}_{key}.mp4"; outs.append(out)
        if out.exists() or (only and (i + 1) not in only): continue
        jobs.append((str(ep), i, a.fps, a.scale, a.blend, out))
    print(f"{len(film.shots)} shots, {len(jobs)} to render, {len(film.shots)-len(jobs)} reused", flush=True)
    rep_path = segdir / "report.json"; rep = json.loads(rep_path.read_text()) if rep_path.exists() else {}
    if jobs:
        from multiprocessing import get_context
        with get_context("spawn").Pool(min(a.workers, len(jobs))) as pool:
            for r in pool.imap_unordered(render_one, jobs):
                rep[str(r["i"] + 1)] = r; rep_path.write_text(json.dumps(rep, indent=1))
                flag = "" if not (r["black"] or r["pops"]) else "  <-- CHECK"
                print(f"shot {r['i']+1:02d} {r['name'][:26]:26s} {r['frames']:4d} fr {r['sec_per_frame']}s/fr black={r['black']} pops={len(r['pops'])} still={r['still_frames']}{flag}", flush=True)
    missing = [o for o in outs if not o.exists()]
    if missing: print("not joined:", len(missing), "shots missing"); return
    lst = segdir / "list.txt"; lst.write_text("".join(f"file '{o.name}'\n" for o in outs))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(ep / "picture3.mp4")], check=True)
    bad = {k: v for k, v in rep.items() if v["black"] or v["pops"]}
    print("joined ->", ep / "picture3.mp4", "| shots needing a look:", sorted(map(int, bad)) or "none")
if __name__ == "__main__": main()

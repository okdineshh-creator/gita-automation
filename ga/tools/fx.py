"""Gita Automation premium finish pass (reusable for every Short).
Eased multi-key camera, camera-velocity motion blur, bloom, tracked glints, the 'mind spark' with a light trail, grade + grain.
Screen mapping (depth-1 layer):  sx = ((wx - cx) * z + 540) * S ,  sy = ((wy - cy) * z + 960) * S
"""
import math, hashlib
from pathlib import Path
import numpy as np, cv2

VERSION = "acefc085"   # bump by hand only when the look of EVERY shot changes (it invalidates the whole shot cache)

# ---------- easing ----------
def ease(u, kind="inout"):
    u = 0.0 if u < 0 else 1.0 if u > 1 else u
    if kind == "inout": return u * u * u * (u * (6 * u - 15) + 10)      # slow in, slow out
    if kind == "soft":  return u * u * (3 - 2 * u)
    if kind == "out":   return 1 - (1 - u) ** 3                         # arrives gently
    if kind == "in":    return u ** 3                                   # leaves gently
    if kind == "expo":  return 0.5 * (2 * u) ** 4 if u < 0.5 else 1 - 0.5 * (2 - 2 * u) ** 4
    if kind == "whip_in":  return 1 - (1 - u) ** 4                      # arriving from a whip
    if kind == "whip_out": return u ** 4                                # leaving on a whip
    return u

class EasedCam:
    """keys: [[u, focus_x, focus_y, zoom, screen_y, ease_into_this_key], ...]  (u = 0..1 of the shot).
    The world point (focus_x, focus_y) sits at screen (540, screen_y). Zoom is interpolated in log space."""
    def __init__(self, t0, t1, keys, rot=0.0):
        self.t0, self.t1 = t0, t1
        self.k = [(k[0], float(k[1]), float(k[2]), float(k[3]), float(k[4]), (k[5] if len(k) > 5 else "inout")) for k in keys]
        self.a = self._tuple(self.k[0]); self.b = self._tuple(self.k[-1])
        self.keys = [(t0 + k[0] * (t1 - t0),) + self._tuple(k) for k in self.k]
    @staticmethod
    def _tuple(k):
        return (k[1], k[2] - (k[4] - 960) / k[3], k[3], 0.0)
    def at(self, t):
        u = (t - self.t0) / max(1e-9, self.t1 - self.t0)
        k = self.k
        if u <= k[0][0]: a = b = k[0]; w = 0.0
        elif u >= k[-1][0]: a = b = k[-1]; w = 0.0
        else:
            for i in range(len(k) - 1):
                if k[i][0] <= u <= k[i + 1][0]:
                    a, b = k[i], k[i + 1]; w = ease((u - a[0]) / max(1e-9, b[0] - a[0]), b[5]); break
        fx = a[1] + (b[1] - a[1]) * w; fy = a[2] + (b[2] - a[2]) * w
        z = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * w)
        sy = a[4] + (b[4] - a[4]) * w
        return (fx, fy - (sy - 960) / z, z, 0.0)

# ---------- joint tracking (standing / walking / chariot figures) ----------
def joint_world(shot, who, joint, t, puppets3):
    for act, _, _ in shot.cast_at(t):
        if act.who != who: continue
        r = act.pose_at(t); p, x = r[0], r[1]; face = p.get("face", 1)
        J = puppets3.joints(puppets3.full(p))
        if joint == "head":   jx, jy = J["neck"][0] + 3, J["neck"][1] - 15
        elif joint == "crown": jx, jy = J["neck"][0] + 1, J["neck"][1] - 31
        elif joint == "heart": jx, jy = J["sh"][0] + 2, J["sh"][1] + 12
        elif joint == "hand":
            wx_, wy_ = J["wr_near"]; ex, ey = J["el_near"]; L = math.hypot(wx_ - ex, wy_ - ey) or 1
            jx, jy = wx_ + (wx_ - ex) / L * 7, wy_ + (wy_ - ey) / L * 7
        else: jx, jy = J[joint]
        return (x + face * jx * act.s, act.floor - act.hip_h * act.s + jy * act.s)
    return None

# ---------- sprites ----------
def _star(n=193, rays=True):
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]; r = np.hypot(x, y)
    core = np.exp(-(r / 0.07) ** 2) * 1.0 + np.exp(-(r / 0.22) ** 2) * 0.35 + np.exp(-(r / 0.55) ** 2) * 0.10
    if rays:
        h = np.exp(-(y / 0.018) ** 2) * np.exp(-np.abs(x) / 0.34); v = np.exp(-(x / 0.018) ** 2) * np.exp(-np.abs(y) / 0.26)
        d1 = np.exp(-((x - y) / 0.03) ** 2) * np.exp(-r / 0.13); d2 = np.exp(-((x + y) / 0.03) ** 2) * np.exp(-r / 0.13)
        core = core + 0.85 * h + 0.7 * v + 0.3 * (d1 + d2)
    core *= np.clip(1.2 - r, 0, 1)
    return core.astype(np.float32)
STAR = _star(); ORB = _star(rays=False)
def _flame(n=193):
    """teardrop lamp flame pointing up (tip at the top), bright core low; centred on the sprite."""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    u = np.clip((y + 0.92) / 1.5, 0, 1)                       # 0 at the tip, 1 at the base
    w = 0.40 * np.sin(np.pi * np.clip(u, 0, 1) ** 0.62) + 1e-3
    d = np.abs(x) / w
    body = np.exp(-(d / 0.85) ** 4) * (np.clip((y + 0.95) * 4, 0, 1)) * np.clip((0.62 - y) * 5, 0, 1)
    core = np.exp(-((x / 0.11) ** 2 + ((y - 0.25) / 0.22) ** 2))
    halo = np.exp(-(np.hypot(x, y - 0.15) / 0.55) ** 2) * 0.18
    return (body * 0.75 + core * 0.9 + halo).astype(np.float32)
def _phone(n=193):
    """glowing portrait phone screen (rounded rectangle) with a soft halo."""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    bx, by, r = 0.34, 0.66, 0.09
    qx, qy = np.abs(x) - bx + r, np.abs(y) - by + r
    d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
    face = np.clip(0.5 - d / 0.025, 0, 1)
    rim = np.exp(-(d / 0.03) ** 2) * 0.5
    halo = np.exp(-(np.maximum(d, 0) / 0.2) ** 2) * 0.35
    shine = np.clip(0.5 - d / 0.025, 0, 1) * np.exp(-((x + y * 0.4 + 0.2) / 0.12) ** 2) * 0.25
    return (face * 0.62 + rim + halo + shine).astype(np.float32)
FLAME = _flame(); PHONE = _phone()

def stamp(layer, sprite, sx, sy, size, inten, color):
    """additive stamp of a sprite scaled to `size` px, centred at (sx, sy)."""
    size = int(max(5, size)) | 1
    if inten <= 0.003: return
    H, W = layer.shape[:2]; h = size // 2
    x0, y0 = int(round(sx)) - h, int(round(sy)) - h; x1, y1 = x0 + size, y0 + size
    if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H: return
    sp = cv2.resize(sprite, (size, size), interpolation=cv2.INTER_AREA if size < sprite.shape[0] else cv2.INTER_LINEAR)
    cx0, cy0 = max(0, x0), max(0, y0); cx1, cy1 = min(W, x1), min(H, y1)
    part = sp[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0] * inten
    layer[cy0:cy1, cx0:cx1] += part[..., None] * np.asarray(color, np.float32)

def _noise(t, seed):
    return (math.sin(t * 7.3 + seed * 1.7) * 0.5 + math.sin(t * 12.1 + seed * 3.1) * 0.3 + math.sin(t * 19.7 + seed * 0.7) * 0.2,
            math.sin(t * 6.1 + seed * 2.3) * 0.5 + math.sin(t * 13.3 + seed * 1.1) * 0.3 + math.sin(t * 17.9 + seed * 4.3) * 0.2)

# ---------- the post pass ----------
class Post:
    def __init__(self, W, H, scale, fps):
        self.W, self.H, self.S, self.fps = W, H, scale, fps
        rng = np.random.default_rng(7)
        self.grain = (rng.standard_normal((H // 2 + 64, W // 2 + 64)).astype(np.float32))
        self.rng = rng
    def proj(self, cam, w):
        cx, cy, z = cam[0], cam[1], cam[2]
        return ((w[0] - cx) * z + 540) * self.S, ((w[1] - cy) * z + 960) * self.S
    # camera motion blur: average the frame warped along the camera path inside the shutter
    def cam_blur(self, img, camobj, t, shutter, q=0):
        c0 = camobj.at(t); W, H, S = self.W, self.H, self.S
        dt = shutter / self.fps
        ca, cb = camobj.at(max(camobj.t0, t - dt / 2)), camobj.at(min(camobj.t1 - 1e-6, t + dt / 2))
        def M(cs):
            k = cs[2] / c0[2]
            return np.float32([[k, 0, (c0[0] - cs[0]) * cs[2] * S + W / 2 * (1 - k)], [0, k, (c0[1] - cs[1]) * cs[2] * S + H / 2 * (1 - k)]])
        Ma, Mb = M(ca), M(cb)
        corner = np.float32([W, H, 1]); disp = float(np.abs(Ma @ corner - Mb @ corner).max())
        if disp < 1.4: return img, disp
        n = (int(min(15, max(3, math.ceil(disp / 2.5)))) if not q else int(min(56, max(5, math.ceil(disp / 1.3))))) | 1
        acc = np.zeros(img.shape, np.float32)
        for i in range(n):
            s = (i / (n - 1) - 0.5) * dt
            cs = camobj.at(min(camobj.t1 - 1e-6, max(camobj.t0, t + s)))
            acc += cv2.warpAffine(img, M(cs), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return (acc / n), disp
    def bloom(self, f, strength, thr=0.74):
        W, H = self.W, self.H
        sm = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        m = np.clip((sm.max(axis=2) - thr) / (1 - thr), 0, 1)[..., None]
        b = sm * m
        g = cv2.GaussianBlur(b, (0, 0), 5 * self.S + 1) * 0.55 + cv2.GaussianBlur(b, (0, 0), 22 * self.S + 1) * 0.75
        g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)
        return 1 - (1 - f) * (1 - np.clip(g * strength, 0, 1))
    def spark_pos(self, sp, shot, tr, puppets3):
        """world position of the spark at shot-relative time tr."""
        keys = sp["path"]; D = shot.t1 - shot.t0
        def pt(k):
            if isinstance(k[1], dict):
                j = joint_world(shot, k[1]["who"], k[1].get("joint", "hand"), shot.t0 + max(0.0, min(D - 1e-4, tr)), puppets3) or (540, 900)
                return (j[0] + k[1].get("dx", 0), j[1] + k[1].get("dy", 0))
            return (k[1], k[2])
        def meta(k):  # (ease, flutter, orbit)
            m = k[-1] if isinstance(k[-1], dict) else {}
            return m.get("ease", "inout"), m.get("flutter", sp.get("flutter", 6.0)), m.get("orbit", sp.get("orbit", 0.0))
        if tr <= keys[0][0]: a = b = keys[0]; w = 0.0
        elif tr >= keys[-1][0]: a = b = keys[-1]; w = 0.0
        else:
            for i in range(len(keys) - 1):
                if keys[i][0] <= tr <= keys[i + 1][0]:
                    a, b = keys[i], keys[i + 1]; w = ease((tr - a[0]) / max(1e-9, b[0] - a[0]), meta(b)[0]); break
        pa, pb = pt(a), pt(b); fa, fb = meta(a)[1], meta(b)[1]; oa, ob = meta(a)[2], meta(b)[2]
        x = pa[0] + (pb[0] - pa[0]) * w; y = pa[1] + (pb[1] - pa[1]) * w
        fl = fa + (fb - fa) * w; orb = oa + (ob - oa) * w
        T = (tr + sp["tbase"]) if "tbase" in sp else (shot.t0 + tr); nx, ny = _noise(T, sp.get("seed", 1))
        x += nx * fl + math.cos(T * 5.1) * orb; y += ny * fl * 0.8 + math.sin(T * 5.1) * orb * 0.55
        # arc: bow the travel upward a little so paths are curves, never straight lines
        arc = (meta(b).__len__() and (b[-1].get("arc", 0.0) if isinstance(b[-1], dict) else 0.0))
        y -= math.sin(w * math.pi) * arc
        return x, y
    def apply(self, raw, shot, fxs, t, puppets3):
        """raw: uint8 RGB frame from the engine. Returns uint8 RGB."""
        tr = t - shot.t0; S = self.S; cam = shot.cam.at(t)
        f = raw.astype(np.float32) / 255.0
        f, disp = self.cam_blur(f, shot.cam, t, fxs.get("shutter", 1.15), fxs.get("blur_q", 0))
        f = self.bloom(f, fxs.get("bloom", 0.20))
        layer = np.zeros_like(f)
        z = cam[2]; zs = z ** 0.55
        # tracked glints (the shining object of the shot)
        for g in fxs.get("glints", []):
            if "who" in g:
                w = joint_world(shot, g["who"], g.get("joint", "crown"), t, puppets3)
                if w is None: continue
                w = (w[0] + g.get("dx", 0), w[1] + g.get("dy", 0))
            else: w = g["world"]
            d = g.get("depth", 1.0)
            cx = 540 + (cam[0] - 540) * d if d != 1.0 else cam[0]
            sx, sy = self.proj((cx if d != 1.0 else cam[0], cam[1], z), w)
            if "screen" in g: sx, sy = g["screen"][0] * S, g["screen"][1] * S
            base = g.get("base", 0.22); peak = g.get("peak", 0.9); per = g.get("period", 2.4); ph = g.get("phase", 0.0)
            tw = max(0.0, math.sin((t / per + ph) * 2 * math.pi)) ** 6                    # eased twinkle
            for ft in g.get("at", []):                                                    # explicit flashes (shot-relative seconds)
                u = (tr - ft) / g.get("flash", 0.6)
                if 0 <= u <= 1: tw = max(tw, math.sin(u * math.pi) ** 2)
            fade = min(1.0, tr / 0.25, (shot.t1 - t) / 0.12 + 0.2)
            if "on" in g:                                                                  # visible only inside [a, b] (shot-relative), eased
                a_, b_ = g["on"]; fade *= max(0.0, min(1.0, (tr - a_) / 0.15, (b_ - tr) / 0.25))
            inten = (base + peak * tw) * fade * g.get("gain", 1.0)
            col = g.get("color", (1.0, 0.93, 0.72))
            if g.get("shape") == "phone":                                                  # a glowing phone screen; pings brighten it
                size = g.get("size", 150) * zs * S
                stamp(layer, PHONE, sx, sy, size, inten, col)
                stamp(layer, ORB, sx, sy, size * 3.2, inten * 0.30, col)
                continue
            size = g.get("size", 150) * zs * S * (0.75 + 0.5 * tw)
            stamp(layer, STAR, sx, sy, size, inten, col)
            stamp(layer, ORB, sx, sy, size * 2.6, inten * 0.22, col)
        # the mind spark with its trail of light
        sp = fxs.get("spark")
        if sp:
            col = np.float32(sp.get("color", (1.0, 0.86, 0.50)))
            life = sp.get("trail", 0.34); n = 26
            a_in = min(1.0, max(0.0, (tr - sp.get("t_in", 0.0)) / 0.18)) if sp.get("t_in", 0) > 0 else 1.0
            a_out = min(1.0, max(0.0, (sp.get("t_out", 1e9) - tr) / 0.25))
            A = a_in * a_out * sp.get("gain", 1.0)
            gk = sp.get("gkeys")                                                           # [[tr, gain], ...] eased brightness keys (dim / flare)
            if gk:
                if tr <= gk[0][0]: A *= gk[0][1]
                elif tr >= gk[-1][0]: A *= gk[-1][1]
                else:
                    for (ta, ga), (tb, gb) in zip(gk, gk[1:]):
                        if ta <= tr <= tb: A *= ga + (gb - ga) * ease((tr - ta) / max(1e-6, tb - ta), "inout"); break
            if A > 0.004:
                size0 = sp.get("size", 46) * zs * S
                prev = None
                for i in range(n, -1, -1):
                    back = life * i / n; tt = tr - back
                    if tt < 0: continue
                    wx, wy = self.spark_pos(sp, shot, tt, puppets3)
                    sx, sy = self.proj(cam, (wx, wy))
                    k = 1 - i / n
                    if i:
                        if prev is not None:   # fill gaps so fast moves draw a continuous ribbon
                            gap = math.hypot(sx - prev[0], sy - prev[1]); m = int(min(8, gap // max(2.0, size0 * 0.12)))
                            for q in range(1, m + 1):
                                u = q / (m + 1)
                                stamp(layer, ORB, prev[0] + (sx - prev[0]) * u, prev[1] + (sy - prev[1]) * u, size0 * (0.25 + 0.6 * k), 0.16 * k * k * A, col)
                        stamp(layer, ORB, sx, sy, size0 * (0.25 + 0.6 * k), 0.20 * k * k * A, col)
                    prev = (sx, sy)
                pulse = 0.85 + 0.15 * math.sin(t * 9.0) + sp.get("pulse", 0.0) * max(0.0, math.sin(t * 2 * math.pi / 1.3)) ** 4
                if sp.get("shape") == "flame":                                             # a lamp flame instead of a star
                    fl = 0.9 + 0.1 * math.sin(t * 23.0) + 0.06 * math.sin(t * 37.0)
                    stamp(layer, FLAME, sx, sy - size0 * 0.9, size0 * 3.0 * pulse * fl, 1.0 * A, (1.0, 0.80, 0.42))
                    stamp(layer, ORB, sx, sy - size0 * 0.5, size0 * 1.2, 0.9 * A, (1.0, 0.96, 0.85))
                else:
                    stamp(layer, STAR, sx, sy, size0 * 3.6 * pulse, 1.0 * A, (1.0, 0.97, 0.86))
                stamp(layer, ORB, sx, sy, size0 * 9.0, 0.30 * A * pulse, col)        # warm light it throws on the scene
                stamp(layer, ORB, sx, sy, size0 * 24.0, 0.07 * A, col)
        w = fxs.get("wind")
        if w:   # soft streaks of wind blowing across the frame
            n = w.get("n", 12); spd = w.get("speed", 1500) * S; W, H = self.W, self.H
            env = min(1.0, max(0.0, (tr - w.get("t_in", 0.0)) / 0.4)) * min(1.0, max(0.0, (w.get("t_out", 1e9) - tr) / 0.6)) * w.get("gain", 0.10)
            if env > 0.004:
                for i in range(n):
                    ph = (i * 0.6180339) % 1.0; L = int((240 + 260 * ((i * 0.37) % 1.0)) * S); th = max(3, int((5 + 6 * ph) * S)) | 1
                    y = int((w.get("y0", 0.16) + (w.get("y1", 0.70) - w.get("y0", 0.16)) * ((i * 0.7548776) % 1.0)) * H + 26 * S * math.sin(t * 1.3 + i))
                    x = int(((t * spd * (0.7 + 0.6 * ph) + ph * (W + 2 * L)) % (W + 2 * L)) - L)
                    gx = np.sin(np.linspace(0, math.pi, L)) ** 2; gy = np.exp(-np.linspace(-2.2, 2.2, th) ** 2)
                    x0, x1 = max(0, x), min(W, x + L); y0, y1 = max(0, y), min(H, y + th)
                    if x1 <= x0 or y1 <= y0: continue
                    st = np.outer(gy[y0 - y:y1 - y], gx[x0 - x:x1 - x]).astype(np.float32) * env * (0.6 + 0.8 * ph)
                    layer[y0:y1, x0:x1] += st[..., None] * np.float32(w.get("color", (1.0, 0.94, 0.80)))
        f = f + layer
        # grade: gentle contrast curve + a touch of saturation, then fine moving grain
        f = np.clip(f, 0, 1)
        f = f * f * (3 - 2 * f) * 0.22 + f * 0.78
        g = f.mean(axis=2, keepdims=True); f = g + (f - g) * 1.07
        gy, gx = self.rng.integers(0, 64, 2)
        gr = cv2.resize(self.grain[gy:gy + self.H // 2, gx:gx + self.W // 2], (self.W, self.H), interpolation=cv2.INTER_LINEAR)
        f = f + gr[..., None] * (0.011 * (1.15 - g))
        return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)

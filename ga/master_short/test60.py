"""60 fps style test: new cast in the s905 silhouette+rim style, cut to the song's drop (song 22.0 -> 33.4 s).
usage: python3 test60.py out.raw  (pipe to ffmpeg)"""
import math, sys, json, numpy as np, cv2, cairocffi as cairo

W, H, FPS = 1080, 1920, 60
T0, T1 = 22.0, 33.4
BEATS = [b for b in json.load(open('' + __import__('os').path.join(__import__('os').path.dirname(__file__), 'beats.json') + ''))['beats'] if T0 - 1 < b < T1 + 1]
DROP, BAR12, BAR13 = 28.56, 30.98, 33.44
SIL = (0.035, 0.03, 0.045)

def hx(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
TEAL, GOLD, AMBER, ROSE = hx('#2FB5A6'), hx('#E9B84A'), hx('#F2B33D'), hx('#FF5C8A')
def E(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def eout(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def beat_pulse(t, k=7.0):  # 1 on each beat, decays
    past = [b for b in BEATS if b <= t]
    return math.exp(-k * (t - past[-1])) if past else 0.0
def beat_index(t): return len([b for b in BEATS if b <= t])

# ------------------------------------------------------------------ the puppet (side view, faces right)
def P(x, y, L, a): a = math.radians(a); return x + L * math.sin(a), y + L * math.cos(a)
def seg(cr, a, b, w0, w1):
    (x0, y0), (x1, y1) = a, b; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    cr.move_to(x0 + nx * w0 / 2, y0 + ny * w0 / 2); cr.line_to(x1 + nx * w1 / 2, y1 + ny * w1 / 2)
    cr.line_to(x1 - nx * w1 / 2, y1 - ny * w1 / 2); cr.line_to(x0 - nx * w0 / 2, y0 - ny * w0 / 2); cr.close_path(); cr.fill()
    cr.arc(x0, y0, w0 / 2, 0, 7); cr.fill(); cr.arc(x1, y1, w1 / 2, 0, 7); cr.fill()

def body(cr, who, x, y, Hh, p, col):
    """draw the whole silhouette in one colour; returns key points"""
    k = Hh / 1000.0; cr.set_source_rgb(*col)
    shin, thigh, ua, fa = 250 * k, 245 * k, 175 * k, 165 * k
    hip = (x, y - shin - thigh - p.get('lift', 0) * k)
    for s in ('b', 'f'):
        kn = P(*hip, thigh, p['hip_' + s]); ft = P(*kn, shin, p['hip_' + s] - p['kn_' + s])
        seg(cr, hip, kn, 70 * k, 54 * k); seg(cr, kn, ft, 54 * k, 40 * k)
        cr.save(); cr.translate(ft[0] + 22 * k, ft[1]); cr.scale(1, 0.42); cr.arc(0, 0, 44 * k, 0, 7); cr.restore(); cr.fill()
    lean = math.radians(p.get('lean', 0)); tl = 300 * k
    sh = (hip[0] + tl * math.sin(lean), hip[1] - tl * math.cos(lean))
    # torso: hoodie / tee / saree
    cr.save(); cr.translate(*hip); cr.rotate(lean)
    if who == 'nani':
        cr.move_to(-62 * k, -tl); cr.line_to(68 * k, -tl); cr.line_to(150 * k, shin + thigh - 30 * k); cr.line_to(-130 * k, shin + thigh - 30 * k); cr.close_path(); cr.fill()
    w = 150 * k if who == 'dinesh' else 130 * k
    cr.move_to(-w / 2, 10 * k); cr.curve_to(-w / 2 - 6 * k, -tl * 0.6, -w / 2 + 10 * k, -tl, -10 * k, -tl - 6 * k)
    cr.curve_to(w / 2, -tl, w / 2 + 10 * k, -tl * 0.5, w / 2 - 8 * k, 10 * k); cr.close_path(); cr.fill()
    if who == 'dinesh':  # hood bunched at the back of the neck
        cr.arc(-34 * k, -tl + 4 * k, 46 * k, 0, 7); cr.fill()
    cr.restore()
    # head
    na = lean + math.radians(p.get('neck', 0)); hr = 66 * k
    neck_top = (sh[0] + 40 * k * math.sin(na), sh[1] - 40 * k * math.cos(na))
    seg(cr, sh, neck_top, 44 * k, 40 * k)
    hc = (neck_top[0] + hr * 0.8 * math.sin(na), neck_top[1] - hr * 0.8 * math.cos(na))
    cr.save(); cr.translate(*hc); cr.rotate(na)
    cr.arc(0, 0, hr, 0, 7); cr.fill()
    cr.move_to(hr * 0.8, -hr * 0.15); cr.line_to(hr * 1.18, hr * 0.18); cr.line_to(hr * 0.82, hr * 0.34); cr.close_path(); cr.fill()  # nose
    cr.move_to(hr * 0.2, hr * 0.7); cr.curve_to(hr * 0.6, hr * 1.12, hr * 0.95, hr * 0.8, hr * 0.9, hr * 0.45); cr.line_to(0, hr * 0.5); cr.close_path(); cr.fill()  # jaw
    if who == 'dinesh':
        for ax, ay, r in ((-0.55, -0.6, 0.5), (-0.05, -0.92, 0.5), (0.45, -0.78, 0.42), (-0.85, -0.1, 0.42), (0.75, -0.45, 0.3)):
            cr.arc(ax * hr, ay * hr, r * hr, 0, 7); cr.fill()
    elif who == 'nani':
        cr.arc(-hr * 1.0, -hr * 0.55, hr * 0.42, 0, 7); cr.fill()
    elif who == 'kabir':
        cr.arc(0, -hr * 0.15, hr * 1.04, math.pi, 2 * math.pi); cr.fill()
        cr.move_to(hr * 0.6, -hr * 0.3); cr.line_to(hr * 1.6, -hr * 0.2); cr.line_to(hr * 1.55, -hr * 0.05); cr.line_to(hr * 0.5, -hr * 0.1); cr.close_path(); cr.fill()
    cr.restore()
    # arms (back arm drawn too: one silhouette)
    hands = {}
    for s in ('b', 'f'):
        el = P(sh[0], sh[1] + 20 * k, ua, p['sh_' + s]); hd = P(*el, fa, p['sh_' + s] + p['el_' + s])
        seg(cr, (sh[0], sh[1] + 20 * k), el, 48 * k, 38 * k); seg(cr, el, hd, 38 * k, 30 * k)
        cr.arc(*hd, 22 * k, 0, 7); cr.fill(); hands[s] = hd
    return dict(hc=hc, hr=hr, na=na, sh=sh, hands=hands, k=k)

def puppet(cr, who, x, y, Hh, pose, t, rim, accent, light=(-1, -0.6), blink=False, eye_u=0.0):
    p = dict(hip_f=-4, kn_f=4, hip_b=6, kn_b=4, sh_f=-14, el_f=-18, sh_b=10, el_b=-10, lean=0, neck=0); p.update(pose)
    k = Hh / 1000
    cr.save(); cr.translate(light[0] * 5 * k, light[1] * 5 * k); body(cr, who, x, y, Hh, p, rim); cr.restore()   # rim on the lit side
    J = body(cr, who, x, y, Hh, p, SIL)
    hc, hr, na = J['hc'], J['hr'], J['na']
    cr.save(); cr.translate(*hc); cr.rotate(na)
    # the s905 eye: white almond, dark iris, looks right
    ex, ey = hr * 0.48, -hr * 0.08
    cr.save(); cr.translate(ex, ey); cr.scale(1, 0.12 if blink else 0.52)
    cr.arc(0, 0, hr * 0.26, 0, 7); cr.restore(); cr.set_source_rgb(0.98, 0.97, 0.94); cr.fill()
    if not blink:
        cr.arc(ex + hr * (0.08 + 0.05 * eye_u), ey, hr * 0.085, 0, 7); cr.set_source_rgb(0.08, 0.06, 0.05); cr.fill()
    cr.set_line_width(hr * 0.05); cr.set_source_rgba(*rim, 0.9)
    cr.move_to(ex - hr * 0.22, ey - hr * 0.24); cr.curve_to(ex, ey - hr * 0.34, ex + hr * 0.2, ey - hr * 0.3, ex + hr * 0.28, ey - hr * 0.22); cr.stroke()  # brow
    if who == 'nani':  # round glasses catch the light
        cr.set_source_rgba(*GOLD, 0.95); cr.set_line_width(hr * 0.06); cr.arc(ex + hr * 0.02, ey, hr * 0.3, 0, 7); cr.stroke()
        cr.move_to(ex - hr * 0.28, ey - hr * 0.02); cr.line_to(-hr * 0.4, -hr * 0.1); cr.stroke()
    cr.restore()
    if who == 'dinesh':  # headphones round the neck, glowing teal
        sx, sy = J['sh']; cr.set_line_width(14 * k); cr.set_source_rgb(*accent)
        cr.arc(sx + 8 * k, sy - 30 * k, 46 * k, 0.15 * math.pi, 0.85 * math.pi); cr.stroke()
        cr.arc(sx + 48 * k, sy - 14 * k, 20 * k, 0, 7); cr.fill()
    if who == 'kabir':
        hc2 = hc; cr.set_source_rgb(*accent); cr.set_line_width(8 * k)
        cr.arc(hc2[0], hc2[1] - hr * 0.15, hr * 1.04, math.pi * 1.05, math.pi * 1.95); cr.stroke()
    return J

# ------------------------------------------------------------------ sets (bright, glowing)
def grad(cr, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, c in stops: g.add_color_stop_rgb(o, *c)
    cr.set_source(g); cr.paint()
def halo(cr, x, y, r, c, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(1, *c, 0)
    cr.set_source(g); cr.arc(x, y, r, 0, 7); cr.fill()

def skyline(cr, base, rnd, col, hmin, hmax, wmin, wmax, lights=None, t=0):
    x = -40
    while x < W + 40:
        w = wmin + rnd.random() * (wmax - wmin); h = hmin + rnd.random() * (hmax - hmin)
        cr.set_source_rgb(*col); cr.rectangle(x, base - h, w, h + 400); cr.fill()
        if lights:
            for j in range(int(h / 34)):
                for i in range(int(w / 26)):
                    if rnd.random() < 0.22:
                        a = 0.5 + 0.5 * math.sin(t * 2 + i * 3 + j * 7)
                        cr.set_source_rgba(*lights, 0.35 + 0.5 * a); cr.rectangle(x + 8 + i * 26, base - h + 14 + j * 34, 10, 14); cr.fill()
        x += w + 6

def bedroom(cr, t, zoom, refresh):
    import random
    grad(cr, [(0, (0.10, 0.05, 0.28)), (0.55, (0.42, 0.10, 0.52)), (1, (0.08, 0.04, 0.16))])
    # big window full of neon city
    cr.save(); cr.translate(W / 2, H / 2); cr.scale(zoom, zoom); cr.translate(-W / 2, -H / 2)
    cr.rectangle(120, 260, 840, 900); cr.clip()
    grad(cr, [(0, (0.18, 0.06, 0.45)), (0.6, (0.95, 0.30, 0.55)), (1, (1.0, 0.62, 0.40))], 260, 1160)
    halo(cr, 700, 520, 260, (1, 0.9, 0.95), 0.5); cr.arc(700, 520, 70, 0, 7); cr.set_source_rgb(1, 0.95, 0.97); cr.fill()
    skyline(cr, 1100, random.Random(4), (0.25, 0.08, 0.38), 120, 380, 60, 140, lights=(1, 0.8, 0.5), t=t)
    skyline(cr, 1180, random.Random(9), (0.10, 0.04, 0.18), 60, 260, 80, 170, lights=(0.4, 0.95, 1.0), t=t + 1)
    cr.reset_clip(); cr.restore()
    cr.set_source_rgb(*SIL)  # window frame + desk as silhouettes
    cr.set_line_width(26); cr.rectangle(120, 260, 840, 900); cr.stroke(); cr.rectangle(527, 260, 26, 900); cr.fill()
    cr.rectangle(0, 1450, W, 470); cr.fill(); cr.rectangle(620, 1230, 460, 40); cr.fill(); cr.rectangle(640, 1270, 30, 200); cr.fill()
    # laptop glow on the desk
    halo(cr, 860, 1180, 320, (0.4, 0.9, 1.0), 0.35 + 0.4 * refresh)
    cr.set_source_rgb(*SIL); cr.move_to(760, 1230); cr.line_to(800, 1080); cr.line_to(990, 1080); cr.line_to(960, 1230); cr.close_path(); cr.fill()
    cr.set_source_rgba(0.55, 0.95, 1.0, 0.9); cr.move_to(808, 1090); cr.line_to(982, 1090); cr.line_to(955, 1215); cr.line_to(772, 1215); cr.close_path(); cr.fill()

def balcony(cr, t, sun_y=980):
    import random
    grad(cr, [(0, (0.98, 0.42, 0.42)), (0.45, (1.0, 0.66, 0.38)), (0.62, (1.0, 0.86, 0.55)), (1, (0.55, 0.20, 0.30))])
    halo(cr, 540, sun_y, 900, (1, 0.95, 0.7), 0.55); cr.arc(540, sun_y, 210, 0, 7); cr.set_source_rgb(1, 0.97, 0.82); cr.fill()
    for i in range(14):  # sun rays turn slowly
        a = i * math.pi / 7 + t * 0.15
        cr.move_to(540, sun_y); cr.line_to(540 + 1600 * math.cos(a - 0.04), sun_y + 1600 * math.sin(a - 0.04))
        cr.line_to(540 + 1600 * math.cos(a + 0.04), sun_y + 1600 * math.sin(a + 0.04)); cr.close_path(); cr.set_source_rgba(1, 0.95, 0.8, 0.10); cr.fill()
    skyline(cr, 1250, random.Random(2), (0.78, 0.36, 0.40), 80, 330, 70, 150)
    skyline(cr, 1330, random.Random(5), (0.45, 0.16, 0.26), 40, 200, 90, 180)
    cr.set_source_rgb(*SIL)  # railing + floor
    cr.rectangle(0, 1320, W, 30); cr.fill()
    for x in range(20, W, 110): cr.rectangle(x, 1320, 18, 300); cr.fill()
    cr.rectangle(0, 1600, W, 400); cr.fill()
    for (px, py, s) in ((70, 1600, 1.2), (1010, 1600, 1.0)):  # potted plants as silhouettes
        for j in range(7):
            a = -math.pi / 2 + (j - 3) * 0.32 + 0.05 * math.sin(t * 1.5 + j)
            cr.save(); cr.translate(px, py - 80 * s); cr.rotate(a + math.pi / 2); cr.scale(1, 0.35); cr.arc(0, -160 * s, 150 * s, 0, 7); cr.restore(); cr.fill()

def pot(cr, x, y, s, grow, t, rim=GOLD):
    for col, dx, dy in ((rim, -4, -3), (SIL, 0, 0)):
        cr.set_source_rgb(*col); cr.save(); cr.translate(dx, dy)
        cr.move_to(x - 110 * s, y - 170 * s); cr.line_to(x + 110 * s, y - 170 * s); cr.line_to(x + 80 * s, y); cr.line_to(x - 80 * s, y); cr.close_path(); cr.fill()
        cr.rectangle(x - 125 * s, y - 200 * s, 250 * s, 40 * s); cr.fill(); cr.restore()
    if grow > 0:  # the sprout bursts up, two leaves open
        g = eout(grow); top = y - 200 * s - 260 * s * g
        cr.set_source_rgb(0.45, 0.95, 0.45); cr.set_line_width(12 * s); cr.move_to(x, y - 200 * s); cr.curve_to(x - 20 * s, y - 260 * s, x + 20 * s, top + 60 * s, x, top); cr.stroke()
        for d in (-1, 1):
            cr.save(); cr.translate(x, top); cr.rotate(d * (0.9 - 0.4 * g)); cr.scale(1, 0.45); cr.arc(d * 70 * s * g, 0, 70 * s * g, 0, 7); cr.restore(); cr.fill()
        halo(cr, x, top, 420 * g, (0.8, 1, 0.6), 0.5 * g)

def counter_card(cr, x, y, s, num, pop):
    sc = s * (1 + 0.35 * pop); cr.save(); cr.translate(x, y); cr.scale(sc, sc)
    halo(cr, 0, 0, 260, (0.4, 0.95, 1.0), 0.45)
    cr.new_path(); r = 34; w, h = 300, 150
    cr.arc(-w / 2 + r, -h / 2 + r, r, math.pi, 1.5 * math.pi); cr.arc(w / 2 - r, -h / 2 + r, r, 1.5 * math.pi, 2 * math.pi)
    cr.arc(w / 2 - r, h / 2 - r, r, 0, 0.5 * math.pi); cr.arc(-w / 2 + r, h / 2 - r, r, 0.5 * math.pi, math.pi); cr.close_path()
    cr.set_source_rgba(0.05, 0.04, 0.1, 0.85); cr.fill_preserve(); cr.set_source_rgb(0.5, 0.95, 1); cr.set_line_width(4); cr.stroke()
    # eye icon
    cr.save(); cr.translate(-80, 0); cr.scale(1, 0.55); cr.arc(0, 0, 42, 0, 7); cr.restore(); cr.set_source_rgb(0.5, 0.95, 1); cr.set_line_width(6); cr.stroke()
    cr.arc(-80, 0, 13, 0, 7); cr.fill()
    cr.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(96)
    e = cr.text_extents(num); cr.move_to(40 - e[2] / 2, 34); cr.set_source_rgb(1, 1, 1); cr.show_text(num)
    cr.restore()

def drops(cr, x0, y0, t, n=14, col=(0.7, 0.95, 1)):
    for i in range(n):
        u = (t * 1.6 + i / n) % 1.0
        x = x0 + 40 * u + 6 * math.sin(i * 7); y = y0 + 330 * u * u
        cr.arc(x, y, 11 - 4 * u, 0, 7); cr.set_source_rgba(*col, 1 - u * 0.4); cr.fill()

def particles(cr, t, n, col, seed=1, a=0.7):
    for i in range(n):
        h = (math.sin(i * 12.9898 + seed) * 43758.5) % 1; g = (math.sin(i * 78.233 + seed) * 12543.1) % 1
        x = (h * W + 30 * t * (0.5 + g)) % W; y = (g * H - 60 * t * (0.3 + h)) % H
        cr.arc(x, y, 2 + 4 * h, 0, 7); cr.set_source_rgba(*col, a * (0.4 + 0.6 * g)); cr.fill()

# ------------------------------------------------------------------ shots
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf); cr.set_antialias(cairo.ANTIALIAS_BEST)
    bp = beat_pulse(t)
    if t < DROP:
        # setup: Dinesh alone at night, refresh on every beat, the 0 slams in
        build = E((t - 23.68) / (DROP - 23.68))          # bass enters at 23.68: slow push-in
        zoom = 1.0 + 0.10 * build
        cr.save(); cr.translate(W / 2, H * 0.55); cr.scale(zoom, zoom); cr.translate(-W / 2, -H * 0.55)
        bedroom(cr, t, 1.0, bp)
        breathe = 2 * math.sin(t * 2.2)
        J = puppet(cr, 'dinesh', 380, 1600, 1250, dict(lean=6, neck=24 + breathe, sh_f=38 + 4 * bp, el_f=146, sh_b=8, el_b=-6),
                   t, rim=(0.55, 0.95, 1.0), accent=TEAL, light=(1, -0.5), blink=(t % 3.1) < 0.1, eye_u=0.5)
        hx_, hy_ = J['hands']['f']
        halo(cr, hx_ + 20, hy_ - 30, 380, (0.5, 0.95, 1.0), 0.55 + 0.35 * bp)          # phone light on his face
        cr.save(); cr.translate(hx_ + 10, hy_ - 40); cr.rotate(-0.5); cr.set_source_rgb(*SIL); cr.rectangle(-28, -52, 56, 104); cr.fill()
        cr.set_source_rgb(0.6 + 0.4 * bp, 0.97, 1); cr.rectangle(-22, -46, 44, 92); cr.fill(); cr.restore()
        cr.restore()
        counter_card(cr, 760, 400, 1.0, '0', bp)
        particles(cr, t, 40, (0.7, 0.8, 1.0), seed=3, a=0.5)
        # last half-bar before the drop: the room sinks to black (the drop hits harder)
        dark = E((t - (DROP - 0.6)) / 0.55); cr.set_source_rgba(0, 0, 0, 0.85 * dark); cr.paint()
    elif t < BAR12:
        # DROP: hard cut to sunrise, Nani waters the empty pot, punch-in on every beat
        z = 1.0 + 0.06 * bp + 0.05 * E((t - DROP) / (BAR12 - DROP))
        cr.save(); cr.translate(W / 2, H * 0.6); cr.scale(z, z); cr.translate(-W / 2, -H * 0.6)
        balcony(cr, t)
        Jn = puppet(cr, 'nani', 330, 1600, 1080, dict(lean=12, neck=20, sh_f=58, el_f=24, sh_b=30, el_b=40, hip_f=-2, hip_b=4),
               t, rim=(1, 0.85, 0.55), accent=GOLD, light=(1, -0.8), eye_u=0.3)
        cx_, cy_ = Jn['hands']['f']
        cr.set_source_rgb(*SIL); cr.save(); cr.translate(cx_ + 40, cy_ + 20); cr.rotate(0.35)       # watering can
        cr.rectangle(-60, -50, 120, 100); cr.fill(); cr.move_to(50, -20); cr.line_to(170, -70); cr.line_to(178, -54); cr.line_to(60, 10); cr.fill(); cr.restore()
        drops(cr, cx_ + 205, cy_ + 20, t)
        pot(cr, cx_ + 230, 1470, 1.3, 0.0, t)
        cr.restore()
        particles(cr, t, 50, (1, 0.9, 0.6), seed=7, a=0.6)
        flash = math.exp(-14 * (t - DROP)); cr.set_source_rgba(1, 0.96, 0.85, 0.9 * flash); cr.paint()
    elif t < 32.19:
        # bar 12: close-up, the sprout bursts out of the soil on the beat
        z = 1.0 + 0.05 * bp
        cr.save(); cr.translate(W / 2, H * 0.62); cr.scale(1.9 * z, 1.9 * z); cr.translate(-W / 2, -H * 0.62)
        balcony(cr, t, sun_y=1000)
        pot(cr, 540, 1560, 1.0, (t - BAR12 - 0.05) / 0.9, t)
        cr.restore()
        particles(cr, t, 70, (0.85, 1, 0.6), seed=11, a=0.8)
        flash = math.exp(-14 * (t - BAR12)); cr.set_source_rgba(1, 1, 0.9, 0.7 * flash); cr.paint()
    else:
        # hero shot: Dinesh low angle against the sun, headphones on the beat, Kabir in the back
        z = 1.0 + 0.04 * bp + 0.03 * (t - 32.19)
        cr.save(); cr.translate(W / 2, H); cr.scale(z, z); cr.translate(-W / 2, -H)
        balcony(cr, t, sun_y=760)
        puppet(cr, 'kabir', 880, 1620, 820, dict(sh_f=-150, el_f=-20, sh_b=150, el_b=20), t, rim=(1, 0.8, 0.45), accent=AMBER, light=(-1, -0.6))
        puppet(cr, 'dinesh', 470, 1900, 1650, dict(lean=-4, neck=-10, sh_f=14, el_f=-12, sh_b=-16, el_b=-14, hip_f=-14, kn_f=6, hip_b=16, kn_b=10),
               t, rim=(1, 0.92, 0.7), accent=TEAL, light=(1, -0.9), eye_u=1.0)
        cr.restore()
        particles(cr, t, 60, (1, 0.9, 0.6), seed=5, a=0.7)
        flash = math.exp(-14 * (t - 32.19)); cr.set_source_rgba(1, 0.96, 0.85, 0.6 * flash); cr.paint()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
    # bloom at quarter size: keeps it bright and glowing, edges stay crisp
    small = cv2.resize(a[:, :, :3], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 14)
    hi = cv2.subtract(small, (110, 110, 110, 0))
    big = cv2.resize(hi, (W, H), interpolation=cv2.INTER_LINEAR)
    out = cv2.add(a[:, :, :3], cv2.multiply(big, (1.4, 1.4, 1.4, 0)))
    return out

if __name__ == '__main__':
    if len(sys.argv) > 2:  # stills: test60.py stills t1 t2 ...
        for s in sys.argv[2:]: cv2.imwrite(f'/home/claude/design/still_{s}.png', frame(float(s)))
        sys.exit()
    n = int(round((T1 - T0) * FPS)); f = sys.stdout.buffer
    for i in range(n): f.write(frame(T0 + i / FPS).tobytes())

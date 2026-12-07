"""Gita Automation: synthesized sound-effects toolkit (numpy/scipy only, no samples, licence-safe).

Every sound is a function  name(dur=..., seed=None, **params) -> float32 array [n, 2] at 48 kHz.
Library levels are set so that gain 0.5 in a cue is a natural level under a voice-over.
Percussive sounds carry a short silent pre-roll (fn._pre seconds); render() compensates for it,
so a cue's "t" is the audible onset.

    render(cues, duration=None, sr=48000) -> float32 [n, 2]   (soft-limited to -3 dBFS peak)

CLI:
    python tools/sfx.py cues.json out.wav [--duration S]
    python tools/sfx.py --preview
"""
import argparse
import json
import sys
import zlib
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

SR = 48000
ROOT = Path(__file__).resolve().parents[1]
PREVIEW_DIR = ROOT / "sfx_preview"
SOUNDS = {}


def sound(pre=0.0):
    def deco(fn):
        fn._pre = pre
        SOUNDS[fn.__name__] = fn
        return fn
    return deco


# --------------------------------------------------------------------------- helpers
def _rng(seed, name):
    if seed is None:
        seed = zlib.crc32(name.encode())
    return np.random.default_rng(int(seed) & 0xFFFFFFFF)


def _n(dur):
    return max(int(round(dur * SR)), 16)


def _t(n):
    return np.arange(n) / SR


def _db(x):
    return 20 * np.log10(max(float(x), 1e-12))


def _rc(n):
    """Raised-cosine ramp 0 -> 1 over n samples."""
    if n <= 1:
        return np.ones(max(n, 0))
    return 0.5 - 0.5 * np.cos(np.pi * np.arange(n) / (n - 1))


def _edge(x, a=0.004, r=0.03):
    """Eased raised-cosine fade at both ends (x is [n] or [n, 2])."""
    n = len(x)
    na, nr = min(_n(a), n // 2), min(_n(r), n // 2)
    g = np.ones(n)
    g[:na] = _rc(na)
    g[n - nr:] = _rc(nr)[::-1]
    return x * (g[:, None] if x.ndim == 2 else g)


def _sos(kind, f, order=2):
    return signal.butter(order, f, btype=kind, fs=SR, output="sos")


def _filt(x, kind, f, order=2):
    return signal.sosfilt(_sos(kind, f, order), x, axis=0)


def _peq(x, f0, gain_db, q=0.8):
    """RBJ peaking EQ."""
    A = 10 ** (gain_db / 40)
    w = 2 * np.pi * f0 / SR
    al = np.sin(w) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A])
    a = np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    return signal.lfilter(b / a[0], a / a[0], x, axis=0)


def _voice_safe(x, dip=-7.0):
    """Carve the 2-5 kHz voice-consonant band."""
    return _peq(_peq(x, 3000, dip, 0.9), 4300, dip * 0.6, 1.2)


def _pan_gains(p):
    th = (np.clip(p, -1, 1) + 1) * np.pi / 4
    return np.sqrt(2) * np.cos(th), np.sqrt(2) * np.sin(th)


def _pan_mono(m, p=0.0):
    gl, gr = _pan_gains(np.asarray(p, dtype=float))
    return np.stack([m * gl, m * gr], axis=1)


def _pan_st(x, p=0.0):
    gl, gr = _pan_gains(np.asarray(p, dtype=float))
    return np.stack([x[:, 0] * gl, x[:, 1] * gr], axis=1)


def _smooth_rand(n, rng, rate_hz, lo=0.0, hi=1.0):
    """Smooth random control signal (cosine-interpolated random points)."""
    k = max(int(n / SR * rate_hz) + 3, 3)
    pts = rng.uniform(lo, hi, k)
    xs = np.clip(np.arange(n) / SR * rate_hz, 0, k - 1.0001)
    i = xs.astype(int)
    fr = xs - i
    w = 0.5 - 0.5 * np.cos(np.pi * fr)
    return pts[i] * (1 - w) + pts[i + 1] * w


def _interp(u, pts):
    """Piecewise-smooth curve through (u, value) points, u in 0..1, eased between points."""
    us = np.array([p[0] for p in pts])
    vs = np.array([p[1] for p in pts], dtype=float)
    u = np.clip(u, us[0], us[-1])
    i = np.clip(np.searchsorted(us, u, side="right") - 1, 0, len(us) - 2)
    fr = (u - us[i]) / np.maximum(us[i + 1] - us[i], 1e-9)
    w = 0.5 - 0.5 * np.cos(np.pi * fr)
    return vs[i] * (1 - w) + vs[i + 1] * w


def _stft_shape(x, maskfn, N=1024, H=256):
    """Filter mono x with a time-varying magnitude mask: maskfn(u [frames,1], f [1,bins]) -> [frames, bins]."""
    n = len(x)
    w = signal.windows.hann(N, sym=False)
    pad = np.pad(x, (N, N + H))
    fr = sliding_window_view(pad, N)[::H]
    X = np.fft.rfft(fr * w, axis=1)
    f = np.fft.rfftfreq(N, 1 / SR)[None, :]
    u = ((np.arange(len(fr)) * H + N / 2 - N) / max(n, 1))[:, None]
    y = np.fft.irfft(X * maskfn(np.clip(u, 0, 1), f), n=N, axis=1) * w
    out = np.zeros(len(pad) + N)
    # simple exact OLA (frames of phase k are N apart -> reshape trick)
    step = N // H
    for k in range(step):
        blk = y[k::step]
        if len(blk) == 0:
            continue
        flat = blk.ravel()
        s0 = k * H
        out[s0:s0 + len(flat)] += flat
    out /= np.sum(w ** 2) / H
    return out[N:N + n]


def _band_mask(center, bw, dip_db=-8.0, top=None):
    """Log-gaussian band around center(u) Hz with width bw(u) octaves; voice-band dip; optional top rolloff."""
    def m(u, f):
        c = center(u) if callable(center) else center
        b = bw(u) if callable(bw) else bw
        lf = np.log2(np.maximum(f, 10.0) / c)
        g = np.exp(-0.5 * (lf / b) ** 2)
        d = 10 ** (dip_db / 20)
        g = g * (1 - (1 - d) * np.exp(-0.5 * (np.log2(np.maximum(f, 10.0) / 3400) / 0.45) ** 2))
        if top:
            g = g / np.sqrt(1 + (f / top) ** 8)
        return g
    return m


def _noise_st(n, rng, maskfn, corr=0.5, spread=1.0):
    """Stereo band-shaped noise, partially decorrelated; spread detunes the mask L/R for width."""
    base = rng.standard_normal(n)
    out = []
    for s in (1.0 / spread, spread):
        x = np.sqrt(corr) * base + np.sqrt(1 - corr) * rng.standard_normal(n)
        out.append(_stft_shape(x, (lambda u, f, s=s: maskfn(u, f / s))))
    y = np.stack(out, axis=1)
    return y / (np.max(np.abs(y)) + 1e-12)


def _modal(exc, freqs, taus, gains, dur):
    n = _n(dur)
    t = _t(n)
    h = np.zeros(n)
    for f, tau, g in zip(freqs, taus, gains):
        if f < SR / 2 - 500:
            h += g * np.sin(2 * np.pi * f * t) * np.exp(-t / tau)
    return signal.fftconvolve(exc, h)[:n]


def _pulse(ms, n_total, at=0):
    """Smooth raised-cosine (Hann) excitation pulse of `ms` milliseconds."""
    e = np.zeros(n_total)
    k = max(_n(ms / 1000), 3)
    e[at:at + k] = signal.windows.hann(k)[: max(0, min(k, n_total - at))]
    return e


def _thump(n, f_hi, f_lo, tau, att=0.008, glide=0.04, at=0):
    """Pitch-dropping sine thump with eased attack (no click)."""
    t = _t(n - at)
    f = f_lo + (f_hi - f_lo) * np.exp(-t / glide)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.exp(-t / tau)
    na = _n(att)
    env[:na] *= _rc(na)
    y = np.zeros(n)
    y[at:] = np.sin(ph) * env
    return y


def _stickslip(n, rng, rate, jitter=0.25):
    """Irregular impulse train (friction / creak) with instantaneous rate array (Hz)."""
    e = np.zeros(n)
    pos = 0.0
    blip = signal.windows.hann(max(_n(0.0007), 5))
    while True:
        i = int(pos)
        if i >= n - len(blip):
            break
        r = max(rate[i], 1.0)
        e[i:i + len(blip)] += blip * rng.uniform(0.5, 1.0)
        pos += SR / r * (1 + jitter * rng.uniform(-1, 1))
    return e


def _finish(y, level_db, mode="peak", a=0.004, r=0.03, pre=0.0, hp=18.0, voice_dip=None):
    """DC/sub cleanup, voice-band carve, eased fades, level, pre-roll; returns float32 [n, 2]."""
    y = np.asarray(y, dtype=float)
    if y.ndim == 1:
        y = np.stack([y, y], axis=1)
    y = np.nan_to_num(y)
    if voice_dip is not None:
        y = _voice_safe(y, voice_dip)
    y = signal.sosfilt(_sos("highpass", hp, 2), y, axis=0)  # causal: no pre-ringing into the pre-roll
    y = _edge(y, a, r)
    if mode == "peak":
        g = 10 ** (level_db / 20) / (np.max(np.abs(y)) + 1e-12)
    else:
        g = 10 ** (level_db / 20) / (np.sqrt(np.mean(y ** 2)) + 1e-12)
    y = y * g
    if pre > 0:
        y = np.concatenate([np.zeros((_n(pre), 2)), y])
    return y.astype(np.float32)


def _loopify(y, xf_n):
    """Make y (len n + xf) loop seamlessly over n samples with an equal-power crossfade."""
    n = len(y) - xf_n
    out = y[:n].copy()
    th = np.linspace(0, np.pi / 2, xf_n)[:, None]
    out[:xf_n] = y[:xf_n] * np.sin(th) + y[n:n + xf_n] * np.cos(th)
    return out


def _amb_out(y, level_db, dur, loop, fade, xf_n, hp=25.0):
    y = signal.sosfiltfilt(_sos("highpass", hp, 2), y, axis=0)
    y = _loopify(y, xf_n)
    if not loop:
        y = _edge(y, fade, fade)
    g = 10 ** (level_db / 20) / (np.sqrt(np.mean(y ** 2)) + 1e-12)
    y = y * g
    pk = np.max(np.abs(y))
    if pk > 10 ** (-6 / 20):
        y *= 10 ** (-6 / 20) / pk
    return y.astype(np.float32)


# --------------------------------------------------------------------------- ambiences
@sound()
def amb_night(dur=10.0, seed=None, loop=False, fade=1.0, owl=True):
    """Soft crickets above the voice band, gentle moving air, an occasional distant owl."""
    rng = _rng(seed, "amb_night")
    xf = _n(min(1.0, dur / 4))
    n = _n(dur) + xf
    t = _t(n)
    lfo = _smooth_rand(n, rng, 0.15, 0.7, 1.3)
    air = _noise_st(n, rng, _band_mask(lambda u: 320 * np.interp(u, np.linspace(0, 1, len(lfo[::4800])), lfo[::4800]), 1.4), corr=0.2, spread=1.05)
    air *= (0.6 + 0.4 * _smooth_rand(n, rng, 0.1))[:, None]
    crick = np.zeros((n, 2))
    for k in range(4):
        fc = rng.uniform(5400, 6600)
        pan = rng.uniform(-0.75, 0.75)
        amp = rng.uniform(0.35, 1.0)
        m = np.zeros(n)
        pulse = signal.windows.hann(_n(0.016))
        tt = rng.uniform(0, 0.8)
        per = rng.uniform(0.5, 0.95)
        while tt < n / SR - 0.3:
            for p in range(rng.integers(2, 5)):
                i = _n(tt + p * 0.034)
                if i + len(pulse) < n:
                    m[i:i + len(pulse)] += pulse * rng.uniform(0.7, 1.0)
            tt += per * rng.uniform(0.85, 1.15)
        car = np.sin(2 * np.pi * fc * t + 0.002 * np.sin(2 * np.pi * 30 * t)) + 0.15 * np.sin(2 * np.pi * 2 * fc * t)
        crick += _pan_mono(m * car * amp, pan)
    crick = _filt(crick, "lowpass", 9000, 2)
    y = air * 1.0 + crick * 0.22
    if owl:
        tt = rng.uniform(2.0, 5.0)
        while tt < n / SR - 1.5:
            pan = rng.choice([-0.8, 0.8]) * rng.uniform(0.6, 1)
            for j, (d, a) in enumerate([(0.0, 1.0), (0.55, 0.7), (0.8, 0.85)]):
                ln = _n(0.32)
                tl = _t(ln)
                f = 390 - 25 * tl / 0.32
                ph = 2 * np.pi * np.cumsum(f) / SR
                env = np.sin(np.pi * np.minimum(tl / 0.32, 1)) ** 2
                h = (np.sin(ph) + 0.18 * np.sin(2 * ph)) * env * a
                i = _n(tt + d)
                if i + ln < n:
                    y[i:i + ln] += _pan_mono(_filt(h, "lowpass", 900), pan) * 0.09
            tt += rng.uniform(8, 14)
    return _amb_out(y, -36, dur, loop, fade, xf)


@sound()
def amb_battlefield(dur=10.0, seed=None, loop=False, fade=1.0):
    """Low moving wind, a faint distant unintelligible crowd murmur, occasional flag flutter."""
    rng = _rng(seed, "amb_battlefield")
    xf = _n(min(1.0, dur / 4))
    n = _n(dur) + xf
    cl = _smooth_rand(_n(dur + 1) // 480 + 4, rng, 0.25 * 100 / 100, 0.6, 1.5)
    wind_c = lambda u: 260 * np.interp(u, np.linspace(0, 1, len(cl)), cl)
    wind = _noise_st(n, rng, _band_mask(wind_c, 1.1, top=1500), corr=0.3, spread=1.06)
    gust = 0.45 + 0.55 * _smooth_rand(n, rng, 0.18) ** 1.5
    wind *= gust[:, None]
    # crowd murmur: many syllabic noise "voices", heavily low-passed and smeared by distance
    mur = np.zeros((n, 2))
    for v in range(16):
        f1 = rng.uniform(320, 700)
        x = _filt(rng.standard_normal(n), "bandpass", [f1 * 0.7, f1 * 1.6], 2)
        syl = _smooth_rand(n, rng, rng.uniform(3.5, 6), 0, 1) ** 3
        phrase = _smooth_rand(n, rng, 0.3) ** 2
        mur += _pan_mono(x * syl * phrase, rng.uniform(-0.8, 0.8))
    mur = _filt(mur, "lowpass", 900, 2)
    ir_n = _n(0.5)
    ir = rng.standard_normal((ir_n, 2)) * np.exp(-_t(ir_n) / 0.12)[:, None]
    mur = signal.fftconvolve(mur, ir, axes=0)[:n]
    mur /= np.max(np.abs(mur)) + 1e-12
    # flag flutter: irregular flapping in a low-mid band
    flap = 0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(7 + 4 * _smooth_rand(n, rng, 0.5)) / SR)
    flag = _filt(rng.standard_normal(n), "bandpass", [500, 1400], 2) * flap ** 3 * _smooth_rand(n, rng, 0.12) ** 3
    flag = _pan_mono(flag / (np.max(np.abs(flag)) + 1e-12), rng.uniform(-0.6, 0.6))
    rumble = _filt(rng.standard_normal((n, 2)), "lowpass", 90, 2)
    rumble /= np.max(np.abs(rumble)) + 1e-12
    y = wind + 0.35 * mur + 0.12 * flag + 0.25 * rumble
    return _amb_out(y, -32, dur, loop, fade, xf)


@sound()
def amb_forest(dur=10.0, seed=None, loop=False, fade=1.0, birds=True):
    """Light high leaf rustle with gusts, soft air, a few sparse birds (kept above the voice band)."""
    rng = _rng(seed, "amb_forest")
    xf = _n(min(1.0, dur / 4))
    n = _n(dur) + xf
    leaves = _noise_st(n, rng, _band_mask(lambda u: 6800 + 0 * u, 0.55, dip_db=-12, top=11000), corr=0.1, spread=1.08)
    rust = (0.3 + 0.7 * _smooth_rand(n, rng, 6) ** 2) * (0.25 + 0.75 * _smooth_rand(n, rng, 0.15) ** 2)
    leaves *= rust[:, None]
    air = _noise_st(n, rng, _band_mask(380, 1.3), corr=0.3, spread=1.05) * (0.6 + 0.4 * _smooth_rand(n, rng, 0.1))[:, None]
    y = 0.45 * leaves + 0.7 * air
    if birds:
        tt = rng.uniform(0.8, 2.5)
        while tt < n / SR - 1.0:
            pan = rng.uniform(-0.85, 0.85)
            amp = rng.uniform(0.04, 0.09)
            base = rng.uniform(5300, 6600)
            call = np.zeros(_n(1.0))
            ct = 0.0
            for k in range(rng.integers(2, 6)):
                ln = _n(rng.uniform(0.05, 0.13))
                tl = _t(ln)
                f = base * (1 + rng.uniform(-0.12, 0.12) * tl / tl[-1]) * (1 + 0.03 * np.sin(2 * np.pi * rng.uniform(20, 40) * tl))
                env = np.sin(np.pi * tl / tl[-1]) ** 2
                i = _n(ct)
                if i + ln < len(call):
                    call[i:i + ln] += np.sin(2 * np.pi * np.cumsum(f) / SR) * env
                ct += rng.uniform(0.09, 0.18)
            i = _n(tt)
            if i + len(call) < n:
                y[i:i + len(call)] += _pan_mono(call * amp, pan)
            tt += rng.uniform(2.0, 5.0)
    return _amb_out(y, -36, dur, loop, fade, xf)


@sound()
def amb_cosmic(dur=10.0, seed=None, loop=False, fade=1.5, root_hz=73.42):
    """Warm, slowly evolving harmonic drone with a faint airy top."""
    rng = _rng(seed, "amb_cosmic")
    xf = _n(min(2.0, dur / 4))
    n = _n(dur) + xf
    t = _t(n)
    y = np.zeros((n, 2))
    cut = 260 + 520 * _smooth_rand(n, rng, 0.05)  # slow moving "filter"
    for ratio, g in [(1, 1.0), (1.5, 0.6), (2, 0.55), (3, 0.25)]:
        amp = 0.6 + 0.4 * _smooth_rand(n, rng, 0.07)
        for ch, det in enumerate((-0.0015, 0.0015)):
            f0 = root_hz * ratio * (1 + det + rng.uniform(-0.0004, 0.0004))
            for k in range(1, 9):
                fk = f0 * k
                w = k ** -1.3 * np.exp(-((fk / cut) ** 2))
                y[:, ch] += g * amp * w * np.sin(2 * np.pi * fk * t + rng.uniform(0, 2 * np.pi))
    y /= np.max(np.abs(y)) + 1e-12
    air = _noise_st(n, rng, _band_mask(lambda u: 7500 + 0 * u, 0.6, dip_db=-12, top=12000), corr=0.1, spread=1.1)
    air *= (0.3 + 0.7 * _smooth_rand(n, rng, 0.08))[:, None]
    y = y + 0.05 * air
    return _amb_out(y, -30, dur, loop, fade, xf)


@sound()
def amb_palace(dur=10.0, seed=None, loop=False, fade=1.0):
    """Quiet warm room tone with a faint lamp-flame flutter."""
    rng = _rng(seed, "amb_palace")
    xf = _n(min(1.0, dur / 4))
    n = _n(dur) + xf
    room = _noise_st(n, rng, _band_mask(170, 1.4, top=1200), corr=0.2, spread=1.04)
    flick = 0.25 + 0.75 * np.clip(_smooth_rand(n, rng, 9) * _smooth_rand(n, rng, 0.4) * 1.6, 0, 1) ** 2
    flame = _filt(rng.standard_normal(n), "bandpass", [180, 850], 2) * flick
    flame = _pan_mono(flame / (np.max(np.abs(flame)) + 1e-12), -0.25)
    y = room + 0.45 * flame
    return _amb_out(y, -40, dur, loop, fade, xf)


# --------------------------------------------------------------------------- camera / motion
def _whoosh(dur, rng, centers, bw, pan_from, pan_to, peak_u=0.5, sub=None, top=None):
    n = _n(dur)
    u = np.linspace(0, 1, n)
    y = _noise_st(n, rng, _band_mask(lambda uu: _interp(uu, centers), bw, dip_db=-10, top=top), corr=0.55, spread=1.05)
    env = np.where(u < peak_u, np.sin(np.pi / 2 * u / peak_u) ** 2, np.cos(np.pi / 2 * (u - peak_u) / (1 - peak_u)) ** 2)
    y = y * env[:, None]
    y = _pan_st(y, pan_from + (pan_to - pan_from) * _interp(u, [(0, 0), (1, 1)]))
    if sub is not None:
        f = _interp(u, sub[0])
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env ** 1.5 * sub[1]
        y = y + s[:, None]
    return y


@sound()
def swish_soft(dur=0.35, seed=None, pan_from=-0.3, pan_to=0.3):
    rng = _rng(seed, "swish_soft")
    y = _whoosh(dur, rng, [(0, 420), (0.4, 1150), (1, 650)], 0.9, pan_from, pan_to, 0.4, top=2200)
    return _finish(y, -12, a=0.01, r=0.03)


@sound()
def swish_long(dur=0.8, seed=None, pan_from=-0.4, pan_to=0.4):
    rng = _rng(seed, "swish_long")
    y = _whoosh(dur, rng, [(0, 240), (0.55, 1050), (1, 320)], 1.0, pan_from, pan_to, 0.55,
                sub=([(0, 55), (0.55, 80), (1, 50)], 0.35), top=2400)
    return _finish(y, -10, a=0.02, r=0.05)


@sound()
def whoosh_deep(dur=1.0, seed=None, pan_from=-0.25, pan_to=0.25):
    rng = _rng(seed, "whoosh_deep")
    y = _whoosh(dur, rng, [(0, 120), (0.5, 650), (1, 140)], 1.2, pan_from, pan_to, 0.5,
                sub=([(0, 36), (0.5, 62), (1, 38)], 1.6), top=1800)
    return _finish(y, -6, a=0.02, r=0.06)


@sound()
def riser(dur=1.5, seed=None, root_hz=146.83):
    rng = _rng(seed, "riser")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    nz = _noise_st(n, rng, _band_mask(lambda uu: 250 * (8 ** uu), lambda uu: 0.9 - 0.3 * uu, dip_db=-12, top=2600), corr=0.4, spread=1.06)
    env = u ** 2.2
    tone = np.zeros((n, 2))
    glide = 2 ** (5 / 12 * u ** 1.5)
    for r, g in [(1, 0.5), (1.5, 0.35), (2, 0.25)]:
        for ch, det in enumerate((0.997, 1.003)):
            f = root_hz * r * det * glide
            ph = 2 * np.pi * np.cumsum(f) / SR
            tone[:, ch] += g * (np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph))
    sub = np.sin(2 * np.pi * np.cumsum(45 * glide) / SR) * 0.6
    y = (nz * 0.9 + tone * 0.35 + sub[:, None]) * env[:, None]
    return _finish(y, -10, a=0.03, r=0.08)


# --------------------------------------------------------------------------- body / cloth
@sound()
def cloth_rustle(dur=0.5, seed=None):
    rng = _rng(seed, "cloth_rustle")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    y = _noise_st(n, rng, _band_mask(lambda uu: _interp(uu, [(0, 800), (0.4, 1300), (1, 700)]), 0.85, dip_db=-14, top=2200), corr=0.5)
    gr = np.zeros(n)
    for _ in range(45):
        ln = _n(rng.uniform(0.006, 0.03))
        i = int(rng.beta(2, 3) * (n - ln))
        gr[i:i + ln] += signal.windows.hann(ln) * rng.uniform(0.3, 1)
    gr = 0.35 + gr / (gr.max() + 1e-9)
    env = np.sin(np.pi * u) ** 1.2
    return _finish(y * (gr * env)[:, None], -14, a=0.015, r=0.05)


@sound()
def bed_creak(dur=0.6, seed=None):
    rng = _rng(seed, "bed_creak")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    rate = _interp(u, [(0, 18), (0.45, 45), (1, 22)])
    exc = _stickslip(n, rng, rate) * np.sin(np.pi * u) ** 1.5
    y = _modal(exc, [160, 345, 620, 990, 1450], [0.035, 0.03, 0.022, 0.016, 0.012], [1, 0.8, 0.5, 0.3, 0.15], dur)
    st = np.stack([y, _modal(exc, [163, 350, 628, 1002, 1440], [0.035, 0.03, 0.022, 0.016, 0.012], [1, 0.8, 0.5, 0.3, 0.15], dur)], 1)
    return _finish(st, -12, a=0.01, r=0.05, voice_dip=-8)


def _step(dur, rng, thump_f, crunch_band, crunch_n, modes=None, pre=0.005):
    n = _n(dur)
    p = _n(pre)
    th = _thump(n, thump_f[0], thump_f[1], 0.05, att=0.004, glide=0.02, at=p)
    cr = np.zeros(n)
    for _ in range(crunch_n):
        ln = _n(rng.uniform(0.002, 0.008))
        i = p + int(rng.gamma(1.5, 0.012) * SR)
        if i + ln < n:
            cr[i:i + ln] += signal.windows.hann(ln) * rng.uniform(-1, 1) * rng.standard_normal(ln)
    cr = _filt(cr, "bandpass", crunch_band, 2)
    cr /= np.max(np.abs(cr)) + 1e-9
    y = th + 0.35 * cr
    if modes:
        exc = _pulse(1.2, n, p)
        md = _modal(exc, *modes, dur)
        y += 0.45 * md / (np.max(np.abs(md)) + 1e-9)
    st = np.stack([y, 0.92 * y + 0.08 * np.roll(cr, 30) * 0.35], 1)
    return st


@sound(pre=0.005)
def footstep_dirt(dur=0.35, seed=None):
    rng = _rng(seed, "footstep_dirt")
    return _finish(_step(dur, rng, (85, 58), [250, 1600], 30), -10, a=0.001, r=0.06, voice_dip=-8)


@sound(pre=0.005)
def footstep_stone(dur=0.3, seed=None):
    rng = _rng(seed, "footstep_stone")
    y = _step(dur, rng, (100, 72), [450, 1400], 10, modes=([880, 1630, 2350], [0.018, 0.012, 0.008], [1, 0.4, 0.15]))
    return _finish(y, -10, a=0.001, r=0.06, voice_dip=-8)


@sound(pre=0.005)
def sit_thump(dur=0.5, seed=None):
    rng = _rng(seed, "sit_thump")
    n = _n(dur)
    p = _n(0.005)
    th = _thump(n, 72, 48, 0.09, att=0.012, glide=0.03, at=p)
    puff = np.zeros((n, 2))
    ln = n - p
    u = np.linspace(0, 1, ln)
    pf = _noise_st(ln, rng, _band_mask(450, 0.9, top=1500), corr=0.6) * (np.exp(-u * dur / 0.06) * _rc(ln) ** 0.2)[:, None]
    pf[: _n(0.01)] *= _rc(_n(0.01))[:, None]
    puff[p:] = pf
    return _finish(th[:, None] + 0.25 * puff, -9, a=0.001, r=0.08)


@sound()
def breath_sigh(dur=1.3, seed=None):
    """Soft unpitched airy exhale (noise only, no voicing)."""
    rng = _rng(seed, "breath_sigh")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    c = lambda uu: _interp(uu, [(0, 950), (0.3, 800), (1, 520)])
    y = _noise_st(n, rng, _band_mask(c, 1.0, dip_db=-14, top=2000), corr=0.7, spread=1.03)
    a = 0.16 / dur
    env = np.where(u < a, np.sin(np.pi / 2 * u / a) ** 2, np.exp(-(u - a) * dur / 0.38))
    return _finish(y * env[:, None], -16, a=0.02, r=0.12)


# --------------------------------------------------------------------------- props
@sound()
def bow_creak(dur=0.9, seed=None):
    rng = _rng(seed, "bow_creak")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    rate = _interp(u, [(0, 22), (0.7, 60), (1, 70)])
    swell = _interp(u, [(0, 0), (0.15, 0.6), (0.8, 1), (1, 0.4)])
    exc = _stickslip(n, rng, rate, 0.3) * swell
    w1 = _modal(exc, [220, 470, 830, 1350], [0.03, 0.025, 0.02, 0.014], [1, 0.7, 0.4, 0.2], dur)
    w2 = _modal(exc, [224, 462, 845, 1330], [0.03, 0.025, 0.02, 0.014], [1, 0.7, 0.4, 0.2], dur)
    t = _t(n)
    f = 196 * (1 + 0.05 * u) * (1 + 0.004 * np.sin(2 * np.pi * 5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    string = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * swell * 0.25
    pk = max(np.max(np.abs(w1)), 1e-9)
    y = np.stack([w1 / pk + string, w2 / pk + string], 1)
    return _finish(y, -12, a=0.03, r=0.08, voice_dip=-8)


@sound(pre=0.005)
def bow_release(dur=1.1, seed=None, pitch_hz=110.0):
    """String twang (Karplus-Strong) + low body thump + air."""
    rng = _rng(seed, "bow_release")
    n = _n(dur)
    p = _n(0.005)
    N = int(SR / pitch_hz)
    exc = np.zeros(n)
    burst = _filt(rng.standard_normal(N), "lowpass", 1800, 2) * signal.windows.hann(N)
    exc[p:p + N] = burst
    g = 0.988
    a = np.zeros(N + 2)
    a[0] = 1
    a[N] = -g * 0.5
    a[N + 1] = -g * 0.5
    ks = signal.lfilter([1.0], a, exc)
    ks /= np.max(np.abs(ks)) + 1e-9
    th = _thump(n, 90, 62, 0.07, att=0.004, glide=0.02, at=p)
    ln = n - p
    air = np.zeros((n, 2))
    ua = np.linspace(0, 1, ln)
    ar = _noise_st(ln, rng, _band_mask(lambda uu: _interp(uu, [(0, 1200), (0.3, 500), (1, 400)]), 0.9, top=2000), corr=0.5)
    ar *= (np.exp(-ua * dur / 0.12) * _rc(ln) ** 0.05)[:, None]
    ar[: _n(0.008)] *= _rc(_n(0.008))[:, None]
    air[p:] = ar
    y = 0.6 * ks[:, None] + 0.7 * th[:, None] + 0.3 * air
    return _finish(y, -8, a=0.001, r=0.1, voice_dip=-8)


@sound()
def arrow_fly(dur=0.4, seed=None, direction=1):
    rng = _rng(seed, "arrow_fly")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    y = _noise_st(n, rng, _band_mask(lambda uu: _interp(uu, [(0, 1700), (0.55, 1250), (1, 850)]), 0.55, dip_db=-12, top=2400), corr=0.6)
    f = _interp(u, [(0, 1150), (0.55, 1000), (1, 820)]) * (1 + 0.01 * np.sin(2 * np.pi * 45 * _t(n)))
    wh = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    env = np.exp(-0.5 * ((u - 0.55) / 0.2) ** 2)
    m = (y + wh[:, None]) * env[:, None]
    m = _pan_st(m, direction * (-0.7 + 1.4 * u))
    return _finish(m, -12, a=0.02, r=0.04)


@sound(pre=0.005)
def arrow_thunk(dur=0.6, seed=None):
    rng = _rng(seed, "arrow_thunk")
    n = _n(dur)
    p = _n(0.005)
    exc = _pulse(1.5, n, p) + 0.2 * _pulse(4, n, p)
    wood = _modal(exc, [190, 410, 730, 1150, 1700], [0.12, 0.08, 0.06, 0.04, 0.025], [1, 0.7, 0.45, 0.25, 0.12], dur)
    wood /= np.max(np.abs(wood)) + 1e-9
    th = _thump(n, 95, 60, 0.09, att=0.003, glide=0.02, at=p)
    t = _t(n - p)
    quiv = np.zeros(n)
    quiv[p:] = np.sin(2 * np.pi * 255 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 26 * t)) * np.exp(-t / 0.22) * _rc(n - p) ** 0.02
    quiv[p:p + _n(0.01)] *= _rc(_n(0.01))
    y = 0.7 * wood + 0.9 * th + 0.12 * quiv
    st = np.stack([y, 0.96 * y + 0.04 * np.roll(wood, 20)], 1)
    return _finish(st, -7, a=0.001, r=0.08, voice_dip=-8)


@sound()
def hand_clench(dur=0.3, seed=None):
    rng = _rng(seed, "hand_clench")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    rate = _interp(u, [(0, 60), (0.5, 120), (1, 80)])
    exc = _stickslip(n, rng, rate, 0.4) * np.sin(np.pi * u) ** 2
    y = _modal(exc, [650, 1050, 1550], [0.006, 0.005, 0.004], [1, 0.6, 0.3], dur)
    y /= np.max(np.abs(y)) + 1e-9
    lth = _noise_st(n, rng, _band_mask(900, 0.8, top=2000), corr=0.7) * (np.sin(np.pi * u) ** 2)[:, None]
    return _finish(0.7 * y[:, None] + 0.4 * lth, -18, a=0.01, r=0.04, voice_dip=-8)


@sound()
def wind_gust(dur=1.5, seed=None, sweep=0.5):
    """Wind gust; moves from -sweep to +sweep internally (use negative sweep to reverse); cue pan places it."""
    rng = _rng(seed, "wind_gust")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    y = _noise_st(n, rng, _band_mask(lambda uu: _interp(uu, [(0, 220), (0.5, 620), (1, 250)]), 1.1, dip_db=-12, top=2000), corr=0.4, spread=1.06)
    rum = _filt(rng.standard_normal((n, 2)), "lowpass", 110, 2)
    rum /= np.max(np.abs(rum)) + 1e-9
    env = np.sin(np.pi * u) ** 2 * (0.8 + 0.2 * _smooth_rand(n, rng, 4))
    y = (y + 0.4 * rum) * env[:, None]
    y = _pan_st(y, sweep * (2 * u - 1))
    return _finish(y, -10, a=0.03, r=0.08)


# --------------------------------------------------------------------------- shine / magic
def _partials(n, f, ratios, gains, tau, att, at=0):
    t = _t(n - at)
    y = np.zeros(n)
    s = np.zeros(n - at)
    for r, g in zip(ratios, gains):
        s += g * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (tau / max(r, 1) ** 0.5))
    na = _n(att)
    s[:na] *= _rc(na)
    y[at:] = s
    return y


@sound()
def shimmer(dur=0.9, seed=None, root_hz=146.83):
    """Sweet high sparkle: soft sine grains on high harmonics of the root (mostly 6-11 kHz) + a faint air band."""
    rng = _rng(seed, "shimmer")
    n = _n(dur)
    y = np.zeros((n, 2))
    for _ in range(26):
        k = rng.integers(40, 76)
        f = root_hz * k
        at = int(rng.beta(1.6, 2.6) * n * 0.75)
        g = _partials(n, f, [1], [1], rng.uniform(0.08, 0.22), rng.uniform(0.01, 0.025), at)
        y += _pan_mono(g * rng.uniform(0.4, 1.0), rng.uniform(-0.7, 0.7))
    u = np.linspace(0, 1, n)
    air = _noise_st(n, rng, _band_mask(9000, 0.4, dip_db=-15, top=12000), corr=0.2, spread=1.08)
    air *= (np.sin(np.pi * u) ** 2 * np.exp(-u * 1.5))[:, None]
    y = y / (np.max(np.abs(y)) + 1e-9) + 0.25 * air
    y = _filt(y, "lowpass", 12500, 2)
    return _finish(y, -16, a=0.015, r=0.1, hp=4000)


@sound(pre=0.005)
def glint(dur=0.3, seed=None, freq_hz=7048.0):
    p = _n(0.005)
    n = _n(dur)
    y = _partials(n, freq_hz, [1, 1.505], [1, 0.3], 0.07, 0.003, p)
    y2 = _partials(n, freq_hz * 1.0015, [1, 1.505], [1, 0.3], 0.07, 0.003, p)
    return _finish(np.stack([y, y2], 1), -18, a=0.001, r=0.06, hp=4000)


@sound(pre=0.005)
def bell_soft(dur=3.0, seed=None, freq_hz=293.66):
    """Warm temple bell: modal partials with gentle beating, soft mallet, long tail."""
    rng = _rng(seed, "bell_soft")
    n = _n(dur)
    p = _n(0.005)
    t = _t(n - p)
    modes = [(0.5, 0.55, 1.0), (1.0, 1.0, 0.75), (1.19, 0.42, 0.5), (1.5, 0.3, 0.42),
             (2.0, 0.32, 0.33), (2.51, 0.14, 0.22), (2.66, 0.1, 0.2), (3.01, 0.08, 0.15), (4.1, 0.035, 0.1)]
    y = np.zeros((n, 2))
    sc = dur / 3.0
    for r, g, tau in modes:
        ph0 = rng.uniform(0, 6.28)
        for ch in range(2):
            beat = rng.uniform(0.3, 1.4)
            f = freq_hz * r
            s = g * (np.sin(2 * np.pi * f * t + ph0) + 0.6 * np.sin(2 * np.pi * (f + beat) * t + rng.uniform(0, 6.28)))
            y[p:, ch] += s * np.exp(-t / (tau * sc * 1.6))
    na = _n(0.006)
    y[p:p + na] *= _rc(na)[:, None]
    mal = _thump(n, 140, 110, 0.03, att=0.004, glide=0.01, at=p)
    y += 0.25 * mal[:, None] * np.max(np.abs(y))
    return _finish(y, -9, a=0.001, r=0.4, voice_dip=-6)


@sound()
def chime_cloud(dur=2.0, seed=None):
    """Cluster of soft wind-chime tines in D major pentatonic, spread across the stereo field."""
    rng = _rng(seed, "chime_cloud")
    n = _n(dur)
    notes = [1174.7, 1318.5, 1480.0, 1760.0, 1975.5, 2349.3]
    y = np.zeros((n, 2))
    for _ in range(9):
        at = int(rng.beta(1.5, 2.5) * n * 0.6)
        f = rng.choice(notes) * rng.uniform(0.998, 1.002)
        c = _partials(n, f, [1, 2.76, 5.4], [1, 0.12, 0.03], rng.uniform(0.45, 0.8), 0.004, at)
        y += _pan_mono(c * rng.uniform(0.4, 1.0), rng.uniform(-0.7, 0.7))
    return _finish(y, -14, a=0.004, r=0.15, voice_dip=-8)


@sound()
def bloom_pad(dur=2.5, seed=None, root_hz=146.83):
    """Warm swelling pad: detuned harmonic voices with an opening/closing tone."""
    rng = _rng(seed, "bloom_pad")
    n = _n(dur)
    u = np.linspace(0, 1, n)
    t = _t(n)
    cut = _interp(u, [(0, 350), (0.55, 1600), (1, 500)])
    y = np.zeros((n, 2))
    for r, g in [(0.5, 0.8), (1, 1.0), (1.5, 0.7), (2, 0.5), (2.25, 0.25)]:
        for ch, det in enumerate((0.996, 1.004)):
            f0 = root_hz * r * det
            for k in range(1, 12):
                fk = f0 * k
                w = k ** -1.0 * np.exp(-((fk / cut) ** 2))
                y[:, ch] += g * w * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28))
    env = _interp(u, [(0, 0), (0.5, 1), (0.7, 0.9), (1, 0)])
    return _finish(y * env[:, None], -12, a=0.05, r=0.2, voice_dip=-6)


# --------------------------------------------------------------------------- hits
@sound(pre=0.005)
def boom_sub(dur=3.0, seed=None):
    """Soft deep hit: clean 40-75 Hz sine body with a long tail, no click."""
    rng = _rng(seed, "boom_sub")
    n = _n(dur)
    p = _n(0.005)
    t = _t(n - p)
    f = 42 + 33 * np.exp(-t / 0.12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = 0.6 * np.exp(-t / 0.35) + 0.4 * np.exp(-t / 1.3)
    na = _n(0.012)
    env[:na] *= _rc(na)
    body = np.sin(ph) * env + 0.1 * np.sin(2 * ph) * env ** 1.5
    nb = _filt(rng.standard_normal(n - p), "lowpass", 140, 2) * np.exp(-t / 0.15)
    nb[:na] *= _rc(na)
    y = np.zeros(n)
    y[p:] = body + 0.15 * nb / (np.max(np.abs(nb)) + 1e-9)
    y = _filt(y, "lowpass", 220, 2)
    return _finish(y, -6, a=0.001, r=0.5, hp=25)


@sound(pre=0.005)
def drum_low(dur=1.2, seed=None, freq_hz=82.0):
    """Single frame-drum hit: membrane modes with a slight pitch drop and soft skin noise."""
    rng = _rng(seed, "drum_low")
    n = _n(dur)
    p = _n(0.005)
    t = _t(n - p)
    ratios = [1, 1.59, 2.14, 2.30, 2.65, 2.92]
    gains = [1, 0.35, 0.2, 0.12, 0.08, 0.05]
    taus = [0.42, 0.22, 0.16, 0.13, 0.1, 0.08]
    s = np.zeros(n - p)
    drop = 1 + 0.07 * np.exp(-t / 0.05)
    for r, g, tau in zip(ratios, gains, taus):
        s += g * np.sin(2 * np.pi * np.cumsum(freq_hz * r * drop) / SR) * np.exp(-t / tau)
    sk = _filt(rng.standard_normal(n - p), "lowpass", 1200, 2) * np.exp(-t / 0.02)
    s += 0.15 * sk / (np.max(np.abs(sk)) + 1e-9)
    na = _n(0.004)
    s[:na] *= _rc(na)
    y = np.zeros(n)
    y[p:] = s
    return _finish(y, -7, a=0.001, r=0.15, voice_dip=-8)


@sound(pre=0.005)
def heartbeat(dur=0.9, seed=None, gap=0.27):
    n = _n(dur)
    p = _n(0.005)
    y = _thump(n, 62, 46, 0.07, att=0.012, glide=0.03, at=p)
    y += 0.7 * _thump(n, 66, 48, 0.065, att=0.012, glide=0.03, at=p + _n(gap))
    y = _filt(y, "lowpass", 160, 2)
    return _finish(y, -8, a=0.001, r=0.1, hp=25)


@sound(pre=0.005)
def tick(dur=0.12, seed=None, tock=False):
    """Soft woody clock tick (tock=True: a slightly lower partner)."""
    n = _n(dur)
    p = _n(0.005)
    k = 0.8 if tock else 1.0
    exc = _pulse(0.7, n, p)
    y = _modal(exc, [650 * k, 1250 * k, 5800 * k], [0.012, 0.008, 0.003], [1, 0.6, 0.12], dur)
    y = _filt(y, "lowpass", 7000, 2)
    return _finish(y, -16, a=0.001, r=0.03, voice_dip=-9)


@sound(pre=0.003)
def phone_ping(dur=0.6, seed=None):
    """Soft two-note notification ping (synthesised, licence-safe)."""
    n = _n(dur); t = _t(n); y = np.zeros(n)
    for k, (f, t0) in enumerate(((1318.5, 0.0), (1975.5, 0.11))):
        a = int(t0 * SR); tt = t[: n - a]
        env = np.exp(-tt / 0.16) * (1 - np.exp(-tt / 0.002))
        y[a:] += (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * 2 * f * tt)) * env * (0.9 if k else 1.0)
    return _finish(np.stack([y, y * 0.96], 1), -20, a=0.001, r=0.08, hp=300)


@sound(pre=0.0)
def phone_buzz(dur=0.55, seed=None):
    """Phone vibrating on a wooden floor: two short buzzes."""
    n = _n(dur); t = _t(n); y = np.zeros(n)
    for t0 in (0.0, 0.3):
        a = int(t0 * SR); b = min(n, a + int(0.2 * SR)); tt = t[: b - a]
        g = np.sin(np.pi * tt / 0.2) ** 0.5
        y[a:b] += (np.sin(2 * np.pi * 172 * tt) + 0.5 * np.sign(np.sin(2 * np.pi * 172 * tt)) * 0.4) * g * (1 + 0.3 * np.sin(2 * np.pi * 31 * tt))
    y = _filt(y, "lowpass", 2400, 2)
    return _finish(np.stack([y, y], 1), -24, a=0.003, r=0.03, hp=60)


# --------------------------------------------------------------------------- music bed
def _tanpura_note(f0, ln, rng):
    t = _t(ln)
    y = np.zeros(ln)
    hc = 2.0 + 15.0 * (t / 1.1) * np.exp(1 - t / 1.1)  # jawari sweep: formant climbs then settles
    for k in range(1, 48):
        fk = k * f0 * (1 + 0.0002 * rng.standard_normal())
        if fk > 6500:
            break
        base = k ** -0.85
        tau = 4.5 / (1 + 0.05 * k)
        jaw = 0.22 + np.exp(-0.5 * ((k - hc) / 2.6) ** 2)
        vw = 1 - 0.7 * np.exp(-0.5 * (np.log2(fk / 3300) / 0.5) ** 2)
        y += base * jaw * vw * np.exp(-t / tau) * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28))
    na = _n(0.012)
    y[:na] *= _rc(na)
    nr = _n(0.6)
    y[-nr:] *= _rc(nr)[::-1]
    return y / (np.max(np.abs(y)) + 1e-9)


@sound()
def bed(dur=20.0, seed=None, root_hz=146.83, fade_in=3.0, fade_out=3.0, cycle=4.4, pad_level=0.45):
    """Tanpura-like drone (Pa, Sa, Sa, low Sa plucked in a slow cycle) over a soft evolving pad."""
    rng = _rng(seed, "bed")
    n = _n(dur)
    t = _t(n)
    strings = [(root_hz * 0.75, -0.3, 0.85), (root_hz, 0.15, 0.8), (root_hz * 1.0012, 0.3, 0.8), (root_hz * 0.5, -0.05, 1.0)]
    ln = _n(7.0)
    variants = [[_tanpura_note(f, ln, rng) for _ in range(2)] for f, _, _ in strings]
    y = np.zeros((n + ln, 2))
    tt = 0.2
    while tt < dur:
        for si, (f, pan, g) in enumerate(strings):
            st = tt + si * cycle / 4 + rng.uniform(-0.04, 0.04)
            i = _n(st)
            if i < n:
                v = variants[si][rng.integers(0, 2)]
                y[i:i + ln] += _pan_mono(v * g * rng.uniform(0.85, 1.0), pan)
        tt += cycle * rng.uniform(0.98, 1.02)
    y = y[:n]
    y /= np.max(np.abs(y)) + 1e-9
    pad = np.zeros((n, 2))
    cut = 450 + 350 * _smooth_rand(n, rng, 0.04)
    for r, g in [(0.5, 0.9), (0.75, 0.6), (1.0, 0.7), (1.5, 0.35)]:
        amp = 0.55 + 0.45 * _smooth_rand(n, rng, 0.05)
        for ch, det in enumerate((0.9985, 1.0015)):
            f0 = root_hz * r * det
            for k in range(1, 10):
                fk = f0 * k
                w = k ** -1.1 * np.exp(-((fk / cut) ** 2))
                pad[:, ch] += g * amp * w * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28))
    pad /= np.max(np.abs(pad)) + 1e-9
    y = y + pad_level * pad
    y = signal.sosfiltfilt(_sos("highpass", 30, 2), y, axis=0)
    y = _edge(y, max(fade_in, 0.02), max(fade_out, 0.05))
    g = 10 ** (-28 / 20) / (np.sqrt(np.mean(y ** 2)) + 1e-12)
    y *= g
    pk = np.max(np.abs(y))
    if pk > 10 ** (-8 / 20):
        y *= 10 ** (-8 / 20) / pk
    return y.astype(np.float32)


# --------------------------------------------------------------------------- mixing
RESERVED = {"t", "sound", "gain", "pan", "dur", "fade_in", "fade_out", "seed"}


def limit(x, ceiling_db=-3.0, look=0.005, release=0.06):
    """Soft look-ahead peak limiter: smooth gain never lets |x| exceed the ceiling."""
    c = 10 ** (ceiling_db / 20)
    pk = np.max(np.abs(x), axis=1)
    g = np.minimum(1.0, c / np.maximum(pk, 1e-12))
    if g.min() >= 1.0:
        return x
    L = max(_n(look), 2)
    R = max(_n(release), L)
    gm = minimum_filter1d(g, size=2 * R + 1, mode="nearest")
    gs = uniform_filter1d(gm, size=R, mode="nearest")
    y = x * gs[:, None]
    return np.clip(y, -c, c)


def render(cues, duration=None, sr=48000):
    """Mix a list of cue dicts into a stereo float32 array (see module doc). Never clips (-3 dBFS ceiling)."""
    if sr != SR:
        raise ValueError("only 48000 Hz is supported")
    rendered = []
    uses = {}
    for i, c in enumerate(cues):
        name = c["sound"]
        if name not in SOUNDS:
            raise ValueError(f"unknown sound {name!r}; known: {', '.join(sorted(SOUNDS))}")
        fn = SOUNDS[name]
        kw = {k: v for k, v in c.items() if k not in RESERVED}
        if c.get("dur") is not None:
            kw["dur"] = float(c["dur"])
        k = uses.get(name, 0)
        uses[name] = k + 1
        kw["seed"] = c["seed"] if c.get("seed") is not None else zlib.crc32(name.encode()) + 7919 * k
        y = fn(**kw).astype(np.float64)
        n = len(y)
        fi, fo = c.get("fade_in"), c.get("fade_out")
        if fi:
            m = min(_n(fi), n)
            y[:m] *= _rc(m)[:, None]
        if fo:
            m = min(_n(fo), n)
            y[n - m:] *= _rc(m)[::-1][:, None]
        y = _pan_st(y, float(c.get("pan", 0.0))) * (float(c.get("gain", 0.5)) / 0.5)
        start = int(round(float(c["t"]) * SR)) - int(round(fn._pre * SR))
        rendered.append((start, y))
    if duration is None:
        duration = max([(s + len(y)) / SR for s, y in rendered] + [0.0]) + 0.25
    N = int(round(duration * SR))
    mix = np.zeros((N, 2))
    for s, y in rendered:
        a, b = max(s, 0), min(s + len(y), N)
        if b > a:
            mix[a:b] += y[a - s:b - s]
    mix = limit(np.nan_to_num(mix), -3.0)
    return mix.astype(np.float32)


# --------------------------------------------------------------------------- analysis / CLI
def analyse(y):
    m = y.mean(axis=1).astype(float)
    pk = np.max(np.abs(y))
    rms = np.sqrt(np.mean(y.astype(float) ** 2))
    f, P = signal.welch(m, SR, nperseg=4096)
    mag = np.sqrt(P)
    cen = float(np.sum(f * mag) / (np.sum(mag) + 1e-20))
    band = P[(f >= 2000) & (f <= 5000)].sum() / (P.sum() + 1e-30)
    e5 = _n(0.005)
    return dict(dur=len(y) / SR, peak=_db(pk), rms=_db(rms), centroid=cen,
                dc=float(np.max(np.abs(y.mean(axis=0)))), head=float(np.max(np.abs(y[:e5])) / (pk + 1e-12)),
                tail=float(np.max(np.abs(y[-e5:])) / (pk + 1e-12)), v25=100 * band,
                finite=bool(np.all(np.isfinite(y))))


def _write(path, y):
    import soundfile as sf
    sf.write(str(path), y, SR, subtype="PCM_24")


def preview():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    hdr = f"{'name':16s} {'dur s':>6s} {'peak dB':>8s} {'rms dB':>7s} {'centroid':>9s} {'2-5k %':>7s} {'DC':>8s} {'head':>7s} {'tail':>7s}"
    print(hdr)
    print("-" * len(hdr))
    bad = []
    for name, fn in SOUNDS.items():
        y = fn()
        _write(PREVIEW_DIR / f"{name}.wav", y)
        a = analyse(y)
        flag = []
        if a["peak"] > -1: flag.append("PEAK")
        if a["dc"] > 0.001: flag.append("DC")
        if a["head"] > 0.01 or a["tail"] > 0.01: flag.append("EDGE")
        if not a["finite"]: flag.append("NAN")
        if flag: bad.append((name, flag))
        print(f"{name:16s} {a['dur']:6.2f} {a['peak']:8.1f} {a['rms']:7.1f} {a['centroid']:9.0f} {a['v25']:7.1f} {a['dc']:8.5f} {a['head']:7.4f} {a['tail']:7.4f} {' '.join(flag)}")
    print("all checks passed" if not bad else f"FLAGGED: {bad}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Synthesized SFX toolkit")
    ap.add_argument("cues", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--duration", type=float, default=None)
    ap.add_argument("--preview", action="store_true")
    a = ap.parse_args(argv)
    if a.preview:
        preview()
        return
    if not (a.cues and a.out):
        ap.error("need cues.json and out.wav (or --preview)")
    cues = json.loads(Path(a.cues).read_text())
    if isinstance(cues, dict):
        cues = cues.get("cues", [])
    y = render(cues, a.duration)
    _write(a.out, y)
    import pyloudnorm as pyln
    lufs = pyln.Meter(SR).integrated_loudness(y.astype(np.float64))
    print(f"wrote {a.out}  {len(y)/SR:.2f} s  integrated {lufs:.1f} LUFS  peak {_db(np.max(np.abs(y))):.2f} dBFS")


if __name__ == "__main__":
    main()

"""Gita Automation: shared paths + layout patches applied on top of the recovered PREVIEW4 engine (engine3)."""
import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ENGINE = Path(os.environ.get("GA_ENGINE", ROOT / "engine"))
PY = sys.executable
CAP_Y = int(os.environ.get("GA_CAP_Y", "1432"))        # caption centre (was 1640: under the YouTube title/handle)
BAND_Y = int(os.environ.get("GA_BAND_Y", "1700"))      # bottom fade starts here (was 1440: a 480 px black band)
FEET = int(os.environ.get("GA_FEET", "1612"))          # where feet stand on screen
def setup(ep, fps=60, scale=1.0):
    os.environ.update(R3_FPS=str(fps), R3_SCALE=str(scale), P01_TL=str(Path(ep) / "timeline.json"))
    os.environ.pop("R3_LEGACY", None)
    p = str(ENGINE / "engine3")
    if p not in sys.path: sys.path.insert(0, p)
def patch_layout():
    """Move the caption fade band down so the picture fills the frame. Safe to call more than once."""
    import render3, stage3, shotlib
    old = 'x1="0" y1="1440" x2="0" y2="1590"'; new = f'x1="0" y1="{BAND_Y}" x2="0" y2="{BAND_Y+170}"'
    for m in (render3, stage3, shotlib):
        for k, v in list(vars(m).items()):
            if isinstance(v, str) and old in v: setattr(m, k, v.replace(old, new))

# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pillow"]
# ///
"""usage: uv run keyframes.py FRAME_DIR STEP_SEC THRESH [CROP] > keep.tsv
Frames named 0001.jpg.. taken every STEP_SEC (ffmpeg -vf fps=1/STEP). Prints `index<TAB>seconds` of frames that differ
from the last kept one by more than THRESH (mean abs grey diff, ~6-10 works). CROP = fraction of width to compare
(default 0.8: the right strip of a Meet/Zoom recording holds participant tiles that change on their own)."""
import glob, sys
import numpy as np
from PIL import Image

d, step, th = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
crop = int(160 * float(sys.argv[4] if len(sys.argv) > 4 else 0.8))
vec = lambda f: np.asarray(Image.open(f).convert("L").resize((160, 90)), float)[:, :crop]
last = None
for i, f in enumerate(sorted(glob.glob(f"{d}/*.jpg"))):
    v = vec(f)
    if v.mean() < 8:  # black frame / nothing shared
        continue
    if last is None or np.abs(v - last).mean() > th:
        last = v
        print(f"{i + 1:04d}\t{i * step:.0f}")

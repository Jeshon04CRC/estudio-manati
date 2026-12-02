# -*- coding: utf-8 -*-
r"""
Manatee Filter  -  background removal + common background + cartoon style
-------------------------------------------------------------------------
Reproduces exactly the filter used for the manatee motion comparison
(real vs. RL-generated).

Usage:
  - Double-click "Apply_Filter.bat"  -> processes every video in the
    "input" subfolder
  - Drag one or more videos onto "Apply_Filter.bat"  -> processes those.

Options (add them in the .bat after %*, or pass them when calling the script):
  --bg blue|gray|black   common background (default: blue)
  --no-bg                do NOT replace the background (cartoon only, on the original)
  --res 1280x720         output resolution (default 1280x720)
  --out FOLDER           output folder (default: output)

Output: output\<name>_filter.mp4  (same resolution and same fps in all).
Note: the output video has no audio.
"""
import os, sys, time, glob

import numpy as np
import cv2
from PIL import Image
from rembg import remove, new_session

# ----------------------- filter parameters -----------------------
# (identical to the ones used in the comparison; change here to tune)
DEFAULT_RES = (1280, 720)   # width, height
DEFAULT_BG  = "blue"        # blue | gray | black
BG_SEED     = 7             # background seed -> identical background in all videos
CARTOON_DIV = 28            # posterization strength (higher = "flatter")
MODEL       = "isnet-general-use"
VIDEO_EXTS  = (".mp4", ".mov", ".avi", ".mkv", ".webm", ".m4v")

# --------------------------- common background ----------------------------
def make_background(w, h, kind="blue", seed=BG_SEED):
    if kind == "black":
        return np.zeros((h, w, 3), np.uint8)
    if kind == "gray":
        top = np.array([180, 175, 170], np.float32)
        bot = np.array([120, 118, 115], np.float32)
    else:  # blue
        top = np.array([150, 120, 40], np.float32)   # BGR light turquoise blue
        bot = np.array([80, 55, 10], np.float32)     # deep blue
    ramp = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    bg = top[None, None, :] * (1 - ramp) + bot[None, None, :] * ramp
    bg = np.broadcast_to(bg, (h, w, 3)).copy()
    # soft low-frequency texture (caustics) so the cartoon step does not
    # produce horizontal stripes but organic patches
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal((h // 16 + 2, w // 16 + 2)).astype(np.float32)
    noise = cv2.resize(noise, (w, h), interpolation=cv2.INTER_CUBIC)
    noise = cv2.GaussianBlur(noise, (0, 0), 6)
    bg += noise[:, :, None] * 14.0
    return np.clip(bg, 0, 255).astype(np.uint8)

# ----------------- mask (alpha) cleanup -------------------
def largest_component_alpha(alpha):
    _, binm = cv2.threshold(alpha, 20, 255, cv2.THRESH_BINARY)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(binm, connectivity=8)
    if n <= 1:
        return alpha
    largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    keep = (labels == largest).astype(np.uint8)
    return (alpha * keep).astype(np.uint8)

def composite(fg_rgba, bg_bgr):
    fg = fg_rgba[:, :, :3][:, :, ::-1].astype(np.float32)   # RGB->BGR
    alpha = fg_rgba[:, :, 3].astype(np.uint8)
    alpha = largest_component_alpha(alpha).astype(np.float32) / 255.0
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    a = alpha[:, :, None]
    out = fg * a + bg_bgr.astype(np.float32) * (1 - a)
    return out.astype(np.uint8)

# ----------------------------- cartoon ------------------------------
_DITHER_CACHE = {}
def cartoonize(img):
    color = img.copy()
    for _ in range(2):
        color = cv2.bilateralFilter(color, d=9, sigmaColor=120, sigmaSpace=120)
    div = CARTOON_DIV
    key = color.shape
    if key not in _DITHER_CACHE:
        _DITHER_CACHE[key] = np.random.default_rng(3).uniform(
            -div / 2.2, div / 2.2, color.shape).astype(np.float32)
    colf = color.astype(np.float32) + _DITHER_CACHE[key]
    color = np.clip(np.floor(colf / div) * div + div / 2, 0, 255).astype(np.uint8)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, blockSize=9, C=5)
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return cv2.bitwise_and(color, edges)

# --------------------------- one video -------------------------------
def process_video(path, out_dir, res, bg_kind, replace_bg, sess):
    name = os.path.splitext(os.path.basename(path))[0]
    out_path = os.path.join(out_dir, name + "_filter.mp4")
    W, H = res
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        print("  [X] could not open:", path); return None
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(out_path, fourcc, fps, (W, H))
    bg = make_background(W, H, bg_kind)
    print(f"  -> {name}  ({total} frames, {fps:.2f} fps) -> {W}x{H}")
    t0 = time.time(); i = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA)
        if replace_bg:
            pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            cut = remove(pil, session=sess, post_process_mask=True)
            comp = composite(np.array(cut), bg)
        else:
            comp = frame
        writer.write(cartoonize(comp))
        i += 1
        if i % 25 == 0:
            el = time.time() - t0
            pct = (100.0 * i / total) if total else 0
            print(f"     {i}/{total} ({pct:4.1f}%)  {el/i:.2f}s/frame", flush=True)
    cap.release(); writer.release()
    print(f"  [OK] {out_path}  ({i} frames in {time.time()-t0:.0f}s)")
    return out_path

# ----------------------------- main ---------------------------------
def parse_args(argv):
    bg_kind, replace_bg, res = DEFAULT_BG, True, DEFAULT_RES
    out_dir, inputs = None, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--bg" and i + 1 < len(argv):
            bg_kind = argv[i + 1].lower(); i += 2
        elif a == "--no-bg":
            replace_bg = False; i += 1
        elif a == "--res" and i + 1 < len(argv):
            try:
                w, h = argv[i + 1].lower().split("x"); res = (int(w), int(h))
            except Exception:
                print("  (invalid --res, using 1280x720)")
            i += 2
        elif a == "--out" and i + 1 < len(argv):
            out_dir = argv[i + 1]; i += 2
        elif a.startswith("--"):
            i += 1
        else:
            inputs.append(a); i += 1
    return bg_kind, replace_bg, res, out_dir, inputs

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    bg_kind, replace_bg, res, out_dir, inputs = parse_args(sys.argv[1:])
    if out_dir is None:
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)

    # if no videos were dragged onto the .bat, process the input\ folder
    if not inputs:
        in_dir = os.path.join(here, "input")
        os.makedirs(in_dir, exist_ok=True)
        for f in sorted(os.listdir(in_dir)):
            if f.lower().endswith(VIDEO_EXTS):
                inputs.append(os.path.join(in_dir, f))

    if not inputs:
        print("\nNo videos to process.")
        print("Put your videos in the 'input' folder and run again,")
        print("or drag the videos directly onto Apply_Filter.bat\n")
        return

    print("\n=== Manatee Filter ===")
    print(f"background={bg_kind if replace_bg else 'NOT replaced'}  "
          f"resolution={res[0]}x{res[1]}  videos={len(inputs)}")
    print("Loading the background-removal model (the 1st time it downloads ~180MB)...\n")
    sess = new_session(MODEL) if replace_bg else None

    done = []
    for p in inputs:
        if not os.path.isfile(p):
            print("  [X] does not exist:", p); continue
        r = process_video(p, out_dir, res, bg_kind, replace_bg, sess)
        if r:
            done.append(r)
    print(f"\nDone. {len(done)} video(s) in: {out_dir}\n")

if __name__ == "__main__":
    main()

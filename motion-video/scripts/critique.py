"""Acusa quadros parados e mede energia de movimento por cena.
uso: python critique.py <pasta> --cuts 0,3.1,6.2  (início de cada cena em segundos)"""
import sys, glob, argparse, cv2, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('d'); ap.add_argument('--cuts', default='0'); ap.add_argument('--fps', type=float, default=30); ap.add_argument('--limiar', type=float, default=0.05)
a = ap.parse_args(); fs = sorted(glob.glob(a.d + '/*.jpg')); prev = None; diffs = []
for f in fs:
    g = cv2.resize(cv2.imread(f, 0), (270, 480)).astype(np.float32)[50:430]
    diffs.append(0 if prev is None else float(np.abs(g - prev).mean())); prev = g
diffs = np.array(diffs); cuts = [float(c) for c in a.cuts.split(',')] + [len(fs) / a.fps]; total = 0
for k in range(len(cuts) - 1):
    s, e = int(cuts[k] * a.fps), int(cuts[k + 1] * a.fps); seg = diffs[s + 1:e] if e > s + 1 else np.array([1.0])
    dead = seg < a.limiar; run = best = 0
    for v in dead: run = run + 1 if v else 0; best = max(best, run)
    total += int(dead.sum()); print(f'cena {k+1} ({cuts[k]:.2f}-{cuts[k+1]:.2f}s): parados {int(dead.sum())}/{len(seg)}  maior trecho parado {best}q  movimento médio {seg.mean():.2f}')
print('quadros parados no total:', total)

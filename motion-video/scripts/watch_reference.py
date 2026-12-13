"""Estuda um vídeo de referência: detecta cortes, extrai quadros (2 por segundo) e monta folhas de contato.
uso: python watch_reference.py ref.mp4 pasta_saida"""
import sys, os, subprocess, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 30; prev = None; cuts = [0.0]; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    g = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), (90, 160)).astype(np.float32)
    if prev is not None and np.abs(g - prev).mean() > 28: cuts.append(i / fps)
    prev = g; i += 1
dur = i / fps; print(f'duração {dur:.2f}s, {len(cuts)} planos'); print('cortes:', ' '.join(f'{c:.2f}' for c in cuts))
d = np.diff(cuts + [dur]); print(f'duração média do plano: {d.mean():.2f}s (mín {d.min():.2f}, máx {d.max():.2f})')
subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', 'fps=2,scale=216:-1', f'{out}/q_%04d.jpg'])
fs = sorted(f for f in os.listdir(out) if f.startswith('q_')); ims = []
for k, f in enumerate(fs):
    im = cv2.imread(f'{out}/{f}'); cv2.putText(im, f'{k/2:.1f}', (5, 20), 0, 0.6, (0, 255, 0), 2); ims.append(im)
H = max(im.shape[0] for im in ims); ims = [cv2.copyMakeBorder(im, 0, H - im.shape[0], 0, 0, cv2.BORDER_CONSTANT) for im in ims]
while len(ims) % 10: ims.append(np.zeros_like(ims[0]))
rows = [np.hstack(ims[k:k + 10]) for k in range(0, len(ims), 10)]
for k in range(0, len(rows), 4): cv2.imwrite(f'{out}/folha_{k//4}.jpg', np.vstack(rows[k:k + 4])); print(f'{out}/folha_{k//4}.jpg')

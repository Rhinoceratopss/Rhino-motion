"""Folha de contato para revisar quadros. uso: python contact_sheet.py <pasta> saida.jpg [colunas]"""
import sys, glob, cv2, numpy as np
fs = sorted(glob.glob(sys.argv[1] + '/*.jpg')); cols = int(sys.argv[3]) if len(sys.argv) > 3 else 7; fps = 30
ims = []
for f in fs:
    im = cv2.resize(cv2.imread(f), (216, 384)); n = int(''.join(c for c in f.split('/')[-1] if c.isdigit()) or 0)
    cv2.putText(im, f'{n/fps:.2f}s', (5, 20), 0, 0.6, (0, 255, 0), 2); ims.append(im)
while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)])); print(sys.argv[2])

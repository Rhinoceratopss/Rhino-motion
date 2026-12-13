"""Analisa a música: duração, BPM + fase, drop, energia por segundo e melhores trechos para loop.
uso: python analyze_audio.py musica.mp3 [--inicio 0] [--fim 120] [--loop 6]"""
import sys, argparse, numpy as np, librosa
ap = argparse.ArgumentParser(); ap.add_argument('f'); ap.add_argument('--inicio', type=float, default=0); ap.add_argument('--fim', type=float, default=None); ap.add_argument('--loop', type=int, default=0)
a = ap.parse_args()
y, sr = librosa.load(a.f, sr=22050); dur = len(y) / sr; fim = a.fim or dur
print(f'duração: {dur:.2f}s')
oe = librosa.onset.onset_strength(y=y, sr=sr, hop_length=256); ft = librosa.frames_to_time(np.arange(len(oe)), sr=sr, hop_length=256)
t0, _ = librosa.beat.beat_track(y=y, sr=sr); t0 = float(np.atleast_1d(t0)[0])
best = None
for bpm in np.arange(t0 * 0.97, t0 * 1.03, 0.02):
    per = 60 / bpm
    for ph in np.arange(0, per, 0.004):
        ts = np.arange(a.inicio + ph, fim, per); sc = oe[np.clip(np.searchsorted(ft, ts), 0, len(oe) - 1)].mean()
        if best is None or sc > best[0]: best = (sc, bpm, ph)
_, bpm, ph = best; per = 60 / bpm
print(f'BPM: {bpm:.2f} (pulso {per:.4f}s, meio-tempo {bpm/2:.2f}) | primeira batida em {ph:.3f}s')
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=256)); f = librosa.fft_frequencies(sr=sr); low = S[f < 120].sum(0); tot = S.sum(0)
lt = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr, hop_length=256)
sm = np.convolve(low, np.ones(40) / 40, 'same'); jump = sm[40:] - sm[:-40]; m = (lt[40:] > a.inicio) & (lt[40:] < fim)
i = np.argmax(np.where(m, jump, -1e9)); dt = lt[40:][i]; beats = ph + np.arange(0, dur / per) * per; dq = beats[np.argmin(abs(beats - dt))]
print(f'drop provável: {dt:.2f}s (batida mais próxima {dq:.3f}s)')
print('energia por segundo (grave / total):')
for s in range(int(a.inicio), int(fim)):
    k = (lt >= s) & (lt < s + 1); print(f'  {s:4d}s  {low[k].mean():8.0f}  {tot[k].mean():8.0f}  ' + '#' * int(30 * tot[k].mean() / tot.max()))
if a.loop:
    M = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=sr, hop_length=256, n_mels=64)); bar = 4 * per; L = a.loop * bar
    def seg(t): s0 = int(t * sr / 256); return M[:, s0:s0 + int(bar * sr / 256)].flatten()
    res = []
    for b0 in beats:
        if b0 < a.inicio or b0 + L + bar > min(fim, dur): continue
        x, z = seg(b0), seg(b0 + L)
        if len(x) == len(z): res.append((np.corrcoef(x, z)[0, 1], b0))
    print(f'melhores inícios para loop de {a.loop} compassos ({L:.3f}s):')
    for c, b0 in sorted(res, reverse=True)[:6]: print(f'  {b0:.3f}s  semelhança {c:.3f}')

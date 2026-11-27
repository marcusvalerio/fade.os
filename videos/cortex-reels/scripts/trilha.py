"""
Trilha original do Reels do CORTEX — sintetizada do zero (sem samples, sem
música de terceiros), então pode ser publicada sem licença.

120 BPM: 1 tempo = 0,5 s, 1 compasso = 2 s. Os cortes do vídeo caem nos
tempos (ver STORYBOARD.md). Estilo: phonk/trap pesado — 808 distorcido,
cowbell em fá menor, chimbal com rolos, riser e impactos nas viradas.

Uso: python3 scripts/trilha.py  → assets/trilha.wav
"""
import wave
from pathlib import Path

import numpy as np

SR = 44100
BPM = 120
BEAT = 60 / BPM
STEP = BEAT / 4  # semicolcheia
DUR = 38.0
N = int(SR * DUR)
rng = np.random.default_rng(7)

L = np.zeros(N)
R = np.zeros(N)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N:
        return
    sig = sig[: N - i]
    L[i : i + len(sig)] += sig * gain * (1 - max(pan, 0))
    R[i : i + len(sig)] += sig * gain * (1 + min(pan, 0))


def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def lowpass(x, cut):
    """Passa-baixa de um polo; `cut` pode ser um vetor (filtro varrendo)."""
    cut = np.broadcast_to(np.asarray(cut, dtype=float), x.shape)
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def highpass(x):
    return np.diff(x, prepend=0.0)


def nota(n):  # n semitons a partir de Fá1 (43,65 Hz)
    return 43.65 * 2 ** (n / 12)


# ---------------------------------------------------------------- instrumentos
def kick(dur=0.45, dist=2.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 45 + 140 * np.exp(-t / 0.035)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.16)
    s += rng.standard_normal(n) * env(n, 0.0005, 0.004) * 0.5
    return np.tanh(s * dist) * 0.9


def oito_oito(semitom, dur, glide=True):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f0 = nota(semitom)
    f = f0 * (1 + (1.0 if glide else 0.0) * np.exp(-t / 0.03))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    e = env(n, 0.003, dur * 0.7)
    e[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    return np.tanh(s * e * 3.2) * 0.75


def clap():
    n = int(0.35 * SR)
    ruido = highpass(rng.standard_normal(n))
    e = np.zeros(n)
    for k, off in enumerate((0, 0.011, 0.022)):
        i = int(off * SR)
        e[i:] += env(n - i, 0.0005, 0.012 if k < 2 else 0.12)
    s = ruido * e
    t = np.arange(n) / SR
    s += np.sin(2 * np.pi * 190 * t) * env(n, 0.001, 0.05) * 0.6
    return np.tanh(s * 1.4) * 0.6


def hat(dur=0.05, aberto=False):
    n = int((0.25 if aberto else dur) * SR)
    s = highpass(highpass(rng.standard_normal(n)))
    return s * env(n, 0.0003, 0.09 if aberto else 0.018) * 0.22


def cowbell(semitom, dur=0.22):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = nota(semitom + 48)
    s = np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sign(np.sin(2 * np.pi * f * 1.48 * t)) * 0.5
    s = lowpass(s, 3800)
    return np.tanh(s * env(n, 0.001, 0.07) * 2) * 0.32


def impacto(dur=3.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(30 + 90 * np.exp(-t / 0.08)) / SR) * env(n, 0.001, 0.9)
    ruido = lowpass(rng.standard_normal(n), 2500) * env(n, 0.001, 0.5)
    return np.tanh((boom * 1.6 + ruido * 0.9) * 1.5) * 0.85


def riser(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    corte = 200 + 9000 * (t / dur) ** 2
    s = lowpass(rng.standard_normal(n), corte)
    s += np.sin(2 * np.pi * np.cumsum(200 + 1400 * (t / dur) ** 2) / SR) * 0.25
    return s * (t / dur) ** 1.6 * 0.5


def reverso(dur=1.0):
    s = impacto(dur)[::-1]
    return s * 0.5


def pad(dur, semitons=(0, 3, 7, 12)):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for st in semitons:
        f = nota(st + 24)
        for det in (-0.18, 0.0, 0.21):
            fase = rng.uniform(0, 1)
            s += ((t * f * 2 ** (det / 12) + fase) % 1.0 * 2 - 1)
    s = lowpass(s / 12, 900)
    e = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.8)
    return s * e * 0.35


# ---------------------------------------------------------------- arranjo
# 0–2 s · Abertura: atmosfera e o golpe do quadrado em 0,5 s.
add(pad(2.2), 0.0, 0.8)
add(impacto(1.6), 0.5, 0.9)
add(kick(), 0.5, 0.9)
add(kick(dist=1.5), 1.5, 0.5)

# 2–8 s · A construção da marca: pulso e tensão crescendo.
add(pad(6.2, (0, 3, 7, 10)), 2.0, 0.55)
for b in range(12):
    t = 2.0 + b * BEAT
    add(kick(dist=1.8), t, 0.75 if b < 8 else 0.85)
    add(hat(), t + BEAT / 2, 0.8, pan=0.3)
    if b >= 4 and b % 2 == 1:
        add(clap(), t, 0.7)
add(riser(2.0), 6.0, 0.9)
# rolo de caixa acelerando até o drop (e silêncio no último oitavo)
t = 7.0
for k, passo in enumerate([0.125] * 4 + [0.0625] * 6):
    add(clap(), t, 0.25 + k * 0.05)
    t += passo
add(reverso(0.75), 7.25, 0.8)

# 8–21 s · DROP: as telas do sistema caem no tempo.
padrao_kick = [0, 3, 6, 10, 11, 14]  # em semicolcheias, por compasso de 16
riff_808 = [(0, 0, 3), (6, 0, 2), (10, 3, 2), (14, -2, 2)]  # (passo, semitom, passos)
riff_cow = [0, 3, 7, 3, 10, 7, 3, 5, 0, 3, 7, 3, 12, 10, 7, 5]
add(impacto(2.5), 8.0, 1.0)
for compasso in range(10):  # 8 → 28 s
    t0 = 8.0 + compasso * 2.0
    for p in padrao_kick:
        add(kick(dist=3), t0 + p * STEP, 0.85)
    for p, st, dur in riff_808:
        add(oito_oito(st if compasso % 2 == 0 else st + (3 if p == 10 else 0), dur * STEP * 1.6), t0 + p * STEP, 0.9)
    for b in (1, 3, 5, 7):
        add(clap(), t0 + b * BEAT, 0.85)
    for s in range(16):
        if compasso % 2 == 1 and s >= 12:
            for r in range(3):  # rolo em tercinas no fim do compasso
                add(hat(0.03), t0 + s * STEP + r * STEP / 3, 0.7, pan=-0.2)
        else:
            add(hat(), t0 + s * STEP, 0.9 if s % 2 == 0 else 0.55, pan=-0.2)
    add(hat(aberto=True), t0 + 7 * STEP, 0.6, pan=0.4)
    for s, st in enumerate(riff_cow):
        if (s + compasso) % 3 != 2:
            add(cowbell(st), t0 + s * STEP, 0.9, pan=0.25 if s % 2 else -0.25)
# 29–30 s · virada para o refrão
for k in range(8):
    add(kick(dist=3), 29.0 + k * STEP, 0.6 + k * 0.04)
    add(clap(), 29.0 + k * STEP + STEP / 2, 0.5)
add(riser(1.0), 29.0, 0.8)

# 30–34 s · "Um corte. Tudo resolvido." — meio-tempo, pesado.
add(impacto(2.5), 30.0, 1.0)
for compasso in range(2):
    t0 = 30.0 + compasso * 2.0
    add(kick(dist=3.5), t0, 0.95)
    add(kick(dist=3.5), t0 + 5 * STEP, 0.7)
    add(oito_oito(0, 1.2), t0, 1.0)
    add(oito_oito(-2 if compasso else 3, 0.8), t0 + 10 * STEP, 0.95)
    add(clap(), t0 + 2 * BEAT, 1.0)
    for s in range(0, 16, 2):
        add(hat(), t0 + s * STEP, 0.7)
    for s, st in enumerate(riff_cow[:8]):
        add(lowpass(cowbell(st), 1200) * 1.6, t0 + s * STEP * 2, 0.8)
add(riser(1.0), 33.0, 0.9)
add(reverso(0.5), 33.5, 0.7)

# 34–38 s · A marca. Impacto final e cauda.
add(impacto(5.0), 34.0, 1.1)
add(oito_oito(0, 3.5, glide=True), 34.0, 0.9)
add(pad(5.0, (0, 3, 7, 12, 15)), 34.0, 0.6)
add(cowbell(12, 0.6), 34.5, 0.5)
add(cowbell(7, 0.6), 35.0, 0.4)
add(cowbell(0, 1.2), 35.5, 0.35)

# Toques na tela (o vídeo mostra um quadrado azul no botão): um clique seco.
def clique():
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2400 * t) + highpass(rng.standard_normal(n)) * 0.6) * env(n, 0.0005, 0.012) * 0.5


for t in (13.1, 14.1, 17.25, 18.35):
    add(clique(), t, 1.0)

# ---------------------------------------------------------------- master
mix = np.stack([L, R])
mix = np.tanh(mix * 0.45)  # cola e satura de leve
fim = int(36.5 * SR)
mix[:, fim:] *= np.linspace(1, 0, N - fim) ** 1.5
mix /= np.max(np.abs(mix)) * 1.12
pcm = (mix.T * 32767).astype("<i2")

out = Path(__file__).resolve().parent.parent / "assets" / "trilha.wav"
with wave.open(str(out), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("ok", out)

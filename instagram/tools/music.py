"""Make an original, royalty-free soundtrack for an Eboro reel.

    python3 instagram/tools/music.py out.wav <seconds> <cut times comma-separated> [hit time]

Upbeat 120 BPM groove (kick, clap, hats, bass, plucked chords in A minor),
a whoosh just before every cut, a riser into the final hit, and a fade-out.
"""
import sys, wave
import numpy as np

SR = 44100
BPM = 120
BEAT = 60 / BPM

def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-t / d)
    return e

def kick(n=int(0.35 * SR)):
    t = np.arange(n) / SR
    f = 50 + 120 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12)

def clap(rng, n=int(0.25 * SR)):
    x = rng.standard_normal(n)
    x = np.convolve(x, np.ones(6) / 6, 'same') - np.convolve(x, np.ones(40) / 40, 'same')  # band-ish
    return x * env(n, 0.001, 0.07) * 0.8

def hat(rng, n=int(0.06 * SR)):
    x = rng.standard_normal(n)
    x = x - np.convolve(x, np.ones(8) / 8, 'same')  # high-pass
    return x * env(n, 0.0005, 0.018) * 0.35

def tone(freq, n, kind='saw', d=0.25):
    t = np.arange(n) / SR
    if kind == 'saw':
        x = 2 * ((t * freq) % 1) - 1
        x = np.convolve(x, np.ones(5) / 5, 'same')  # soften
    else:
        x = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t)
    return x * env(n, 0.004, d)

def whoosh(rng, n=int(0.45 * SR)):
    x = rng.standard_normal(n)
    out = np.zeros(n)
    # sweep a moving-average low-pass from dark to bright
    for i, w in enumerate(np.linspace(60, 3, 12)):
        a, b = i * n // 12, (i + 1) * n // 12
        k = max(1, int(w))
        out[a:b] = np.convolve(x, np.ones(k) / k, 'same')[a:b]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * e * 0.9

def add(buf, x, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[:j - i] * gain

def note(name):
    names = {'A': 0, 'B': 2, 'C': 3, 'D': 5, 'E': 7, 'F': 8, 'G': 10}
    return 110.0 * 2 ** (names[name[0]] / 12 + (int(name[1]) - 2))

def main():
    out, dur = sys.argv[1], float(sys.argv[2])
    cuts = [float(c) for c in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] else []
    hit = float(sys.argv[4]) if len(sys.argv) > 4 else None
    rng = np.random.default_rng(7)
    n = int(dur * SR)
    drums, music, fx = np.zeros(n), np.zeros(n), np.zeros(n)
    chords = [['A2', 'C3', 'E3'], ['F2', 'A2', 'C3'], ['C3', 'E3', 'G3'], ['G2', 'B2', 'D3']]
    k, c, h = kick(), clap(rng), hat(rng)
    beats = int(dur / BEAT) + 1
    for b in range(beats):
        t = b * BEAT
        intro = t < 1.0
        add(drums, k, t, 0.0 if intro else 1.0)
        if b % 2 == 1 and not intro:
            add(drums, c, t, 0.7)
        add(drums, h, t + BEAT / 2, 1.0)
        if not intro:
            add(drums, h, t, 0.5)
        ch = chords[(b // 4) % 4]
        root = note(ch[0]) / 2
        add(music, tone(root, int(BEAT * SR), 'saw', 0.18), t, 0.35)            # bass on the beat
        add(music, tone(root, int(BEAT * SR / 2), 'saw', 0.08), t + BEAT * 0.75, 0.25)
        for i, nm in enumerate(ch):                                             # plucked arpeggio
            add(music, tone(note(nm) * 2, int(0.3 * SR), 'sine', 0.12), t + i * BEAT / 3, 0.16)
    for ct in cuts:
        w = whoosh(rng)
        add(fx, w, ct - len(w) / SR * 0.8, 0.5)
    if hit is not None:
        r = int(1.5 * SR)                                                      # riser into the hit
        riser = whoosh(rng, r) * np.linspace(0.2, 1, r)
        add(fx, riser, hit - 1.5, 0.45)
        boom = kick(int(0.9 * SR)) * 1.4
        add(fx, boom, hit, 1.0)
        for nm in ['A3', 'C4', 'E4']:
            add(fx, tone(note(nm), int(1.2 * SR), 'sine', 0.6), hit, 0.18)
        # music ducks after the hit
        i = int(hit * SR)
        music[i:] *= np.linspace(1, 0.5, n - i)
    # sidechain feel: duck music on each kick
    duck = np.ones(n)
    for b in range(beats):
        i = int(b * BEAT * SR); j = min(n, i + int(0.15 * SR))
        duck[i:j] = np.minimum(duck[i:j], np.linspace(0.55, 1, j - i))
    mix = drums * 0.8 + music * duck + fx
    fade = int(0.8 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    mix = np.tanh(mix * 1.2) / np.tanh(1.2)                                    # soft clip
    mix /= np.max(np.abs(mix)) + 1e-9
    stereo = np.stack([mix, np.roll(mix, 12)], 1) * 0.89
    with wave.open(out, 'w') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((stereo * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    main()

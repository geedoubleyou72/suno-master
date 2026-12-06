"""Builds synthetic audio fixtures with known key, tempo, meter and chords for the A12 analysis tests.
Usage: python3 mkfixtures.py <outdir>   (needs numpy; ffmpeg optional for the MP3 copy)"""
import sys, os, json, subprocess, wave
import numpy as np
SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio')
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)
NOTE = {'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}

def hz(midi): return 440.0 * 2 ** ((midi - 69) / 12)
def chord_pcs(name):
    m = name.endswith('m'); root = NOTE[name[:-1] if m else name]
    return root, [root, (root + (3 if m else 4)) % 12, (root + 7) % 12]

def tone(f, dur, amp, harm=6, decay=0.0, detune=0.0):
    t = np.arange(int(dur * SR)) / SR; y = np.zeros_like(t)
    for h in range(1, harm + 1):
        y += np.sin(2 * np.pi * f * h * (1 + detune) * t + rng.random() * 6.28) / h ** 1.2
    env = np.minimum(1, t / 0.01) * (np.exp(-decay * t) if decay else 1) * np.minimum(1, (dur - t) / 0.03)
    return amp * y * env

def kick(): t = np.arange(int(.25 * SR)) / SR; f = 50 + 90 * np.exp(-t * 30); return .9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
def snare(): t = np.arange(int(.2 * SR)) / SR; return .45 * (rng.standard_normal(t.size) * np.exp(-t * 22) + .5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30))
def hat(): t = np.arange(int(.05 * SR)) / SR; n = rng.standard_normal(t.size); n = np.diff(n, prepend=0); return .12 * n * np.exp(-t * 90)

def song(name, bpm, meter, chords, bars, swing=False, tuning_cents=0, drums=True, kick_every=1, noise=0.0, scale=None):
    beat = 60 / bpm; n = int((bars * meter * beat + 1.5) * SR); y = np.zeros(n)
    def put(sig, t):
        i = int(t * SR); j = min(n, i + sig.size)
        if i < n: y[i:j] += sig[:j - i]
    tf = 2 ** (tuning_cents / 1200)
    for b in range(bars):
        ch = chords[b % len(chords)]; root, pcs = chord_pcs(ch); t0 = b * meter * beat
        # pad: triad voiced around C4..B4, whole bar
        for pc in pcs: put(tone(hz(60 + pc) * tf, meter * beat, .07, 5), t0)
        # bass: root on beat 1 (and 3 in 4/4), octave 2
        for k in ([0, 2] if meter == 4 else [0]):
            put(tone(hz(36 + root) * tf, beat * (2 if meter == 4 else meter) * .95, .22, 4, decay=1.5), t0 + k * beat)
        if meter == 3:
            for k in (1, 2): put(tone(hz(60 + pcs[1]) * tf, beat * .8, .05, 4, decay=3), t0 + k * beat)
        if drums:
            for k in range(meter):
                tb = t0 + k * beat
                if meter == 4:
                    if kick_every == 1 or k % 2 == 0: put(kick(), tb)
                    if k in (1, 3): put(snare(), tb)
                else:
                    if k == 0: put(kick(), tb)
                    else: put(snare() * .5, tb)
                put(hat(), tb); put(hat(), tb + beat * (2 / 3 if swing else .5))
        # simple melody: chord tones per beat, octave 5
        for k in range(meter):
            put(tone(hz(72 + pcs[k % 3]) * tf, beat * .9, .05, 3, decay=2), t0 + k * beat)
    if scale:  # busy 'vocal' line: random scale notes with vibrato, off the chord
        t = 0.0
        while t < bars * meter * beat:
            d = beat * rng.choice([.5, .5, 1, 1.5]); f = hz(67 + rng.choice(scale)) * tf
            tt = np.arange(int(d * SR)) / SR; v = np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 5.5 * tt)) + .4 * np.sin(4 * np.pi * f * tt)
            put(.09 * v * np.minimum(1, tt / .03) * np.minimum(1, (d - tt) / .05), t); t += d
    if noise: y += noise * np.convolve(rng.standard_normal(n), np.ones(8) / 8, 'same')
    y /= np.max(np.abs(y)) / .85
    st = np.stack([y, np.roll(y, 40) * .97], 1)
    p = os.path.join(OUT, name + '.wav')
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
    return p

FIX = [
    dict(name='a-minor-120', bpm=120, meter=4, chords=['Am', 'F', 'C', 'G'], bars=40, key='A minor'),
    dict(name='d-major-92-swing', bpm=92, meter=4, chords=['D', 'A', 'Bm', 'G'], bars=32, swing=True, key='D major'),
    dict(name='c-major-waltz-150', bpm=150, meter=3, chords=['C', 'G', 'Am', 'F'], bars=48, key='C major'),
    dict(name='e-minor-140-tuned', bpm=140, meter=4, chords=['Em', 'C', 'G', 'D'], bars=48, tuning_cents=-30, kick_every=2, key='E minor'),
    dict(name='f-major-78-ballad', bpm=78, meter=4, chords=['F', 'Dm', 'Bb', 'C'], bars=24, drums=False, key='F major'),
    dict(name='g-major-100-noisy', bpm=100, meter=4, chords=['G', 'Em', 'C', 'D'], bars=40, noise=.06, scale=[7, 9, 11, 12, 14, 16, 18, 19], key='G major'),
    dict(name='a-minor-two-loops-110', bpm=110, meter=4, chords=['Am', 'F', 'C', 'G'] * 2 + ['F', 'G', 'Em', 'Am'] * 2, bars=48, key='A minor', loops=[['Am', 'F', 'C', 'G'], ['F', 'G', 'Em', 'Am']]),
    dict(name='bb-major-128-house', bpm=128, meter=4, chords=['Bb', 'Gm', 'Eb', 'F'], bars=96, key='Bb major'),
]
truth = {}
for f in FIX:
    args = {k: v for k, v in f.items() if k not in ('name', 'key', 'loops')}
    song(f['name'], **args)
    truth[f['name'] + '.wav'] = dict(key=f['key'], bpm=f['bpm'], meter=f['meter'], chords=f['chords'], loops=f.get('loops') or [f['chords']])
# MP3 copy of the first (decode path)
try:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(OUT, 'a-minor-120.wav'), '-b:a', '192k', os.path.join(OUT, 'a-minor-120.mp3')], check=True)
    truth['a-minor-120.mp3'] = truth['a-minor-120.wav']
except Exception as e: print('mp3 skipped:', e)
# bad files
open(os.path.join(OUT, 'bad-not-audio.mp3'), 'wb').write(os.urandom(40000))
def raw(name, sec, sig=None):
    n = int(sec * SR); d = np.zeros(n) if sig is None else sig[:n]
    with wave.open(os.path.join(OUT, name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((d * 32767).astype('<i2').tobytes())
raw('bad-silent.wav', 20)
raw('bad-too-short.wav', 4, tone(220, 4, .3))
json.dump(truth, open(os.path.join(OUT, 'truth.json'), 'w'), indent=1)
print('fixtures:', sorted(os.listdir(OUT)))

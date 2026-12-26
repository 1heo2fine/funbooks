"""finish.py: music.wav, captions.ass, stitch + mix -> final.mp4   (python3 finish.py music|captions|video|all)"""
import os, sys, subprocess, math, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W = H + '/work'
SR = 44100; DUR = 50.76
TIMES = [0.0, 4.0, 5.2, 8.0, 10.5, 15.3, 19.0, 23.7, 26.6, 28.3, 31.4, 35.0, 39.5, 43.8, 46.1, 50.76]

# ---------------- music (original, numpy) ----------------
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)

def pluck(f, dur, amp=0.25):
    n = int(SR * dur); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) + 0.15 * np.sin(6 * np.pi * f * t)
    return s * env(n, 0.003, dur * 0.35) * amp

def pad(freqs, dur, amp=0.07):
    n = int(SR * dur); t = np.arange(n) / SR; s = np.zeros(n)
    for f in freqs:
        for det in (-0.004, 0.004): s += np.sin(2 * np.pi * f * (1 + det) * t) + 0.3 * np.sin(4 * np.pi * f * t)
    a = np.minimum(t / 0.4, 1) * np.minimum((dur - t) / 0.5, 1)
    return s * a * amp / max(1, len(freqs) / 3)

def kick(amp=0.5):
    n = int(SR * 0.3); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 18) + 40
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * amp

def hat(amp=0.06):
    n = int(SR * 0.05); return np.random.RandomState(1).randn(n) * np.exp(-np.arange(n) / SR * 90) * amp

def sub(f, dur, amp=0.3):
    n = int(SR * dur); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.minimum(t / 0.2, 1) * np.minimum((dur - t) / 0.3, 1) * amp

def put(buf, x, t):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[:j - i]

def music():
    np.random.seed(3)
    N = int((DUR + 1) * SR); L = np.zeros(N)
    bpm = 104; beat = 60 / bpm; bar = beat * 4
    # section A (0 - 23.7): quirky, playful. Am F C G
    A = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])]
    t = 0.0; k = 0
    while t < 23.7:
        root, ch = A[k % 4]
        put(L, pad([midi(n + 12) for n in ch], bar, 0.05), t)
        for b in range(8):
            nn = ch[[0, 1, 2, 1, 2, 1, 0, 1][b]] + 24
            put(L, pluck(midi(nn), beat, 0.18), t + b * beat / 2)
        put(L, sub(midi(root - 12), bar, 0.18), t)
        for b in range(4):
            put(L, kick(0.35 if b % 2 == 0 else 0.0) if b % 2 == 0 else hat(0.05), t + b * beat)
            put(L, hat(0.04), t + b * beat + beat / 2)
        t += bar; k += 1
    # section B (23.7 - 46.1): dark. Am Dm E Am, slow drones + heartbeat, rising
    B = [(45, [57, 60, 64]), (50, [50, 57, 62]), (52, [52, 56, 59]), (45, [57, 60, 63])]
    t = 23.7; k = 0
    while t < 46.1:
        root, ch = B[k % 4]; d = min(bar * 2, 46.1 - t)
        put(L, pad([midi(n) for n in ch], d, 0.05 + 0.002 * k), t)
        put(L, sub(midi(root - 12 if root > 40 else root), d, 0.28), t)
        for h in range(int(d / (beat * 2))):
            tt = t + h * beat * 2
            put(L, kick(0.5), tt); put(L, kick(0.35), tt + beat * 0.45)
        t += bar * 2; k += 1
    # tension riser into the red glow (30.6 - 35.0)
    n = int(4.4 * SR); tt = np.arange(n) / SR
    riser = np.sin(2 * np.pi * (200 * tt + 60 * tt ** 2 / 2)) * (tt / 4.4) ** 2 * 0.07
    put(L, riser, 30.6)
    # reveal hit at 46.1 and final low boom
    put(L, sub(41, 3.0, 0.5), 46.1); put(L, kick(0.9), 46.1)
    for i in range(7): put(L, pluck(midi(81 - i), 1.0, 0.04), 46.1)
    # fade end
    fade = np.clip((DUR + 0.5 - np.arange(N) / SR) / 1.5, 0, 1); L *= fade
    L = L / max(1e-6, np.abs(L).max()) * 0.8
    st = np.stack([L, L], 1)
    out = (st * 32767).astype('<i2')
    with wave.open(W + '/music.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
    print('music.wav', len(L) / SR, 's')

# ---------------- captions ----------------
SEG = [(0.0, 0.90, "In this town,"), (1.30, 3.30, "everyone's shadow is a different animal."), (4.01, 4.84, "Except mine."),
       (5.26, 7.53, "Mine is just a boring human shadow."), (8.09, 9.84, "Everyone treats me like I'm broken."),
       (10.58, 12.98, "Old Mr. Miller's shadow is a sleepy dog."), (13.43, 14.74, "It naps on the sidewalk."),
       (15.31, 16.95, "The baker's shadow is a crab."), (17.28, 18.47, "It snips at the bread."),
       (19.05, 21.42, "Even the mayor's shadow is a tiny giraffe."), (21.76, 23.07, "It peeks over the fence."),
       (23.75, 24.62, "Then one night,"), (24.88, 26.20, "the streetlights went dark."), (26.69, 27.88, "Completely black."),
       (28.31, 29.02, "No lights."), (29.23, 29.91, "No moon."), (30.26, 30.76, "Nothing."), (31.44, 31.98, "But then..."),
       (32.49, 34.48, "a red glow appeared on the ground."), (35.06, 36.09, "It was my shadow."),
       (36.64, 38.98, "It opened two glowing red eyes."), (39.53, 41.66, "Turns out, my shadow isn't missing."),
       (42.07, 43.39, "It just hides in the dark."), (43.82, 45.69, "Because it's not a human shadow."),
       (46.17, 47.08, "It's a monster."), (47.53, 50.53, "And it's been hiding right under my feet this whole time.")]

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def captions():
    ev = []
    for a, b, text in SEG:
        words = text.split(); wt = [len(w) + 2 for w in words]; tot = sum(wt); t = a
        for w, k in zip(words, wt):
            d = (b - a) * k / tot; ev.append((t, min(b + 0.12, t + d + 0.04) if w is words[-1] else t + d, w.upper())); t += d
    hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: W,DejaVu Sans,118,&H0000F0FF,&H0000F0FF,&H00101010,&H00000000,-1,0,0,0,100,100,0,0,1,9,3,5,40,40,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    with open(W + '/captions.ass', 'w') as f:
        f.write(hdr)
        for a, b, w in ev:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},W,,0,0,0,,{{\\an5\\pos(540,1130)\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{w.replace('...', '…')}\n")
    print('captions.ass', len(ev), 'words')

# ---------------- video ----------------
def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)

def video():
    parts = []
    for i in range(15):
        n = len([f for f in os.listdir(H + '/frames') if f.startswith(f'shot{i + 1:02d}_')])
        need = round((TIMES[i + 1] - TIMES[i]) * 30); need += need % 2
        assert n == need // 2, f'shot {i + 1}: {n} frames, expected {need // 2}'
        out = f'{W}/part{i + 1:02d}.mp4'
        sh(f"ffmpeg -loglevel error -y -framerate 15 -pattern_type glob -i '{H}/frames/shot{i + 1:02d}_*.jpg' "
           f"-vf 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p' -c:v libx264 -crf 14 -preset fast {out}")
        parts.append(out)
    with open(W + '/list.txt', 'w') as f:
        for p in parts: f.write(f"file '{p}'\n")
    sh(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {W}/list.txt -c copy {W}/silent.mp4")
    flt = ("[2:a]volume=0.55[m];[1:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.04:ratio=9:attack=15:release=350[d];"
           "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    sh(f"cd {W} && ffmpeg -loglevel error -y -i silent.mp4 -i vo.mp3 -i music.wav -filter_complex \"{flt}\" "
       f"-vf \"ass=captions.ass\" -map 0:v -map '[a]' -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {H}/final.mp4")
    print('final.mp4 done')

if __name__ == '__main__':
    m = sys.argv[1]
    if m in ('music', 'all'): music()
    if m in ('captions', 'all'): captions()
    if m in ('video', 'all'): video()

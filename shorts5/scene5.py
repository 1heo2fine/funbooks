"""'Huss' training story. python3 scene5.py render|test [shots]
Animation is authored in 30-unit 'design frames' and RENDERED AT TRUE 60 FPS by evaluating the
animation curves at half-frame sub-steps (2 output frames per design frame)."""
import sys, os
sys.path.insert(0, '/home/user/funbooks/shorts4')
import scene4 as S4
from scene4 import *            # lib2/lib3 helpers + Ring, bubble, streaks, house, strain, glow_me, add_fill ...
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/frames'
FPS_DESIGN, FPS_OUT = 30, 60
DUR = 51.05
ST = [0.0, 0.65, 2.35, 3.0, 3.95, 4.65, 5.85, 7.35, 8.0, 8.9, 10.2, 11.55, 12.2, 13.1, 14.5, 15.7, 16.3, 17.2, 18.6, 19.15, 20.4, 21.25, 22.45, 23.4, 24.25, 25.7, 27.4, 29.05, 30.8, 32.0, 33.25, 34.45, 35.7, 37.25, 38.7, 39.55, 40.1, 41.7, 42.85, 44.0, 45.25, 46.2, 46.95, 47.75, 48.55, 49.55]
NS = len(ST)
T0 = 0.0
FST = [2 * round(t * FPS_DESIGN / 2) for t in ST] + [2 * round(DUR * FPS_DESIGN / 2)]   # cumulative boundaries -> no sync drift
def nframes(i): return FST[i + 1] - FST[i]
def bf(t): return (t - T0) * FPS_DESIGN          # absolute audio second -> design frame in this shot

BEATS = {1: [2.59, 2.85, 3.11, 3.35, 3.59], 2: [7.57, 7.83, 8.09, 8.34, 8.6], 3: [11.79, 12.07, 12.34, 12.58, 12.84], 4: [15.92, 16.19, 16.44, 16.68, 16.94], 5: [47.16, 47.42, 47.68, 47.95, 48.21]}
def beats(k, lo=-99, hi=999): return [bf(t) for t in BEATS[k] if lo <= t < hi]
GREY = (0.55, 0.55, 0.6); BLUE = (0.3, 0.6, 1.0)

# ---------------------------------------------------------------- acting on the beat
def huss(ch, n, loc, bts, rot=0.0, power=1.0, col=ORANGE, fx=True, face_=None, idle_arms=0.0):
    """punch / strike on every beat (alternating arms) + hop + spark burst."""
    for i in range(0, n + 1, 2):
        p, k = 0.0, 0
        for j, b in enumerate(bts):
            d = i - b
            v = (1 - max(0, d) / 8.0) if d >= 0 else max(0, 1 + d / 2.0)
            if d >= -2 and d <= 8 and v > p: p, k = v, j
        L, Rr = (R(4) + idle_arms, R(-4) - idle_arms)
        if p > 0:
            if k % 2 == 0: Rr = R(-100) * p + R(-4) * (1 - p); L = R(-35) * p + R(4) * (1 - p)
            else: L = R(-100) * p + R(4) * (1 - p); Rr = R(-35) * p + R(-4) * (1 - p)
        ch.key(i, loc=(loc[0], loc[1], loc[2] + 0.22 * p * power), rot=rot, armL=L, armR=Rr, legL=R(14) * p, legR=-R(14) * p,
               head=(R(-8) * p, 0, 0), body=(R(12) * p * power, 0, 0))
    if face_: face(ch, 0, face_)
    if fx:
        for j, b in enumerate(bts):
            sx = loc[0] + (0.6 if j % 2 == 0 else -0.6) * math.cos(rot); sy = loc[1] - 1.3 * math.cos(rot)
            sparkle((sx, sy, 1.9), int(b) + 1, col, 7, 0.9, 1.2, seed=j + int(loc[0] * 3) + 1)

def row(ids, xs, y, n, bts, cols, rot=0.0, scale=1.0):
    out = []
    for k, (i, x) in enumerate(zip(ids, xs)):
        c = i() if callable(i) else npc(i)
        huss(c, n, (x, y, 0), bts, rot, col=cols[k % len(cols)], face_='laugh'); Ring(c, cols[k % len(cols)], size=0.95, energy=140); out.append(c)
    return out

def fireball(src, dst, f0, f1, size=0.9, col=(1.0, 0.15, 0.0)):
    o = sph(src, size, emat(col, 0.7), None); kf(o, 0, scl=(0.001,) * 3); kf(o, f0, loc=src, scl=(0.001,) * 3); kf(o, f0 + 4, scl=(1, 1, 1))
    for i in range(0, f1 - f0 + 1, 2):
        t = i / (f1 - f0); kf(o, f0 + i, loc=tuple(lerp(src[k], dst[k], t) for k in range(3)), scl=((1 + 0.25 * math.sin(i)),) * 3)
    kf(o, f1, scl=(1.8,) * 3); kf(o, f1 + 3, scl=(0.001,) * 3)
    L = light('POINT', src, 0, col, size=1.0); L.data.energy = 0; L.data.keyframe_insert('energy', frame=0)
    L.data.keyframe_insert('energy', frame=f0); L.data.energy = 900; L.data.keyframe_insert('energy', frame=f0 + 4); L.data.keyframe_insert('energy', frame=f1)
    L.data.energy = 0; L.data.keyframe_insert('energy', frame=f1 + 3)
    for i in range(0, f1 - f0 + 1, 2):
        t = i / (f1 - f0); kf(L, f0 + i, loc=tuple(lerp(src[k], dst[k], t) for k in range(3)))
    return o

def clock(loc, f0, f_stop=None, col=PURPLE, size=1.6):
    r = empty(loc); sph((0, 0, 0), size, emat(col, 1.6), r, (1, 0.04, 1)); sph((0, 0.04, 0), size * 0.8, emat((0.95, 0.9, 1), 1.2), r, (1, 0.03, 1))
    for a in range(12):
        t = a * math.pi / 6; box((size * 0.66 * math.sin(t), 0.1, size * 0.66 * math.cos(t)), (0.1, 0.05, 0.22 if a % 3 == 0 else 0.1), emat((0.2, 0.1, 0.4), 1), r)
    ph = empty((0, 0.12, 0), r); box((0, 0, size * 0.32), (0.1, 0.05, size * 0.66), emat((0.15, 0.05, 0.3), 1), ph)
    end = f_stop if f_stop is not None else 400
    for i in range(0, end + 1, 2): kf(ph, i, rot=(0, -i * 0.35, 0))
    kf(r, 0, scl=(0.001,) * 3); kf(r, f0, scl=(0.001,) * 3); kf(r, f0 + 6, scl=(1.1,) * 3); kf(r, f0 + 10, scl=(1,) * 3)
    return r

def machine(loc, mode='red', f_change=None, shake=True, n=400):
    """big power machine. mode: red (broken) / gold (working) / green (calm) / blue (rest). f_change: frame it turns green/blue."""
    r = empty(loc)
    box((0, 0, 1.0), (5.2, 3.6, 2.0), M((0.35, 0.37, 0.42), rough=0.5, metal=0.4), r, bevel=0.15)
    box((0, 0, 2.5), (3.6, 2.6, 1.8), M((0.45, 0.47, 0.52), rough=0.5, metal=0.4), r, bevel=0.15)
    for x in (-2.0, 2.0): box((x, -1.4, 3.0), (0.5, 0.5, 3.4), M((0.8, 0.6, 0.15), rough=0.4, metal=0.5), r, bevel=0.1)
    for x in (-1.2, 0, 1.2): box((x, -1.31, 1.0), (0.7, 0.1, 0.7), emat(GOLD if mode != 'red' else RED, 1.8), r)
    cols = {'red': (1, 0.1, 0.05), 'gold': (1, 0.75, 0.15), 'green': (0.2, 1, 0.4), 'blue': (0.3, 0.6, 1)}
    c0 = sph((0, -0.2, 4.0), 1.0, emat(cols[mode], 4.0), r)
    L = light('POINT', (0, -2.5, 4.0), 700, cols[mode], size=1.5); L.parent = r
    if f_change is not None:
        c1 = sph((0, -0.2, 4.0), 1.0, emat(cols['green'], 4.0), r)
        kf(c0, 0, scl=(1, 1, 1)); kf(c0, f_change, scl=(1, 1, 1)); kf(c0, f_change + 2, scl=(0.001,) * 3)
        kf(c1, 0, scl=(0.001,) * 3); kf(c1, f_change, scl=(0.001,) * 3); kf(c1, f_change + 2, scl=(1.7,) * 3); kf(c1, f_change + 10, scl=(1.1,) * 3)
        L.data.keyframe_insert('energy', frame=f_change - 1); L.data.energy = 3000; L.data.keyframe_insert('energy', frame=f_change + 2)
        L.data.energy = 600; L.data.keyframe_insert('energy', frame=f_change + 14)
        for i in range(f_change + 10, n + 1, 2): kf(c1, i, scl=(1.1 + 0.08 * math.sin(i * 0.25),) * 3)
    if shake:
        end = f_change if f_change is not None else n
        for i in range(0, end + 1, 2):
            a = 0.09 * (math.sin(i * 2.3) + math.sin(i * 3.7)); kf(r, i, loc=(loc[0] + a, loc[1], loc[2] + a * 0.5))
            kf(c0, i, scl=(1 + 0.18 * math.sin(i * 1.1),) * 3)
        if f_change is not None: kf(r, f_change + 2, loc=loc)
    return r

def zzz(loc, f0, n, col=(0.8, 0.9, 1.0)):
    for k in range(3):
        o = text3d('Z', (0, 0, 0), 0.5 + 0.25 * k, col, 2.5, (R(90), 0, 0)); a = f0 + k * 9
        kf(o, 0, loc=loc, scl=(0.001,) * 3); kf(o, a, loc=loc, scl=(0.001,) * 3)
        for i in range(0, n - a + 1, 2):
            if i > 90: break
            kf(o, a + i, loc=(loc[0] + 0.3 * math.sin(i * 0.13) + 0.012 * i, loc[1], loc[2] + 0.04 * i), scl=((1.0 - 0.012 * i if i < 80 else 0.05),) * 3)

def smoke(loc, f0, k=6, seed=1):
    r = random.Random(seed)
    for i in range(k):
        o = sph(loc, 0.4, M((0.25, 0.25, 0.28), rough=1), None); a = f0 + i * 4
        kf(o, 0, scl=(0.001,) * 3); kf(o, a, loc=loc, scl=(0.4,) * 3)
        kf(o, a + 24, loc=(loc[0] + r.uniform(-1, 1), loc[1] - r.uniform(0, 0.6), loc[2] + 3.4), scl=(1.6,) * 3); kf(o, a + 26, scl=(0.001,) * 3)

def slump(ch, n, loc, rot=0.0, f0=0):
    """character deflates: head drops, shoulders sag"""
    for i in range(0, n + 1, 2):
        t = max(0, min(1, (i - f0) / 14.0)); t = t * t * (3 - 2 * t)
        ch.key(i, loc=loc, rot=rot, armL=R(4 + 8 * t), armR=R(-4 - 8 * t), legL=0, legR=0, head=(R(34) * t, 0, R(5) * t * math.sin(i * 0.2)), body=(R(14) * t, 0, 0))

def fall(ch, n, a, b, f0, rot=0.0):
    """run then trip & face-plant"""
    dx = b[0] - a[0]; th = math.atan2(dx, -(b[1] - a[1])) if rot is None else rot
    for i in range(0, n + 1, 2):
        t = min(1, i / max(1, f0)); s = math.sin(2 * math.pi * i / 8); amp = R(60)
        if i <= f0:
            ch.key(i, loc=(lerp(a[0], b[0], t), lerp(a[1], b[1], t), abs(math.cos(2 * math.pi * i / 8)) * 0.22), rot=th, armL=s * amp, armR=-s * amp, legL=-s * amp, legR=s * amp, body=(R(20), 0, 0), head=(0, 0, 0))
        else:
            u = min(1, (i - f0) / 8.0)
            ch.key(i, loc=(b[0] + 0.5 * u, b[1], lerp(0.1, -0.9, u) + 0.0), rot=th, armL=R(-150) * u, armR=R(-150) * u, legL=0, legR=0, body=(R(85) * u, 0, 0), head=(R(-30) * u, 0, 0))

# ---------------------------------------------------------------- shots
def day(): return setup()
def night(): return setup(night=True, lights=True)

def s1(n):   # In this town,  (hook: whole town training)
    day(); cs = row([baker, mayor, kid, 71, 72], (-4.4, -2.2, 0, 2.2, 4.4), 1.5, n, [bf(0.15), bf(0.3), bf(0.45), bf(0.6)], (ORANGE, PURPLE, CYAN, PINK, GREEN))
    streaks(0, 1.5, -6, 8, 0, n, 6, 5)
    camset(n, [(0, (-0.5, -8.4, 9.0), (0, 2, 1.5), 22, 0), (1, (0.5, -5.2, 1.0), (0, 1.5, 2.2), 28, -5)])

def s2(n):   # everyone's power comes from training
    day(); cs = row([baker, mayor, kid, 73, 74, 75], (-4.2, -2.5, -0.8, 0.8, 2.5, 4.2), 1.2, n, [i for i in range(4, n, 9)], (ORANGE, PURPLE, CYAN, PINK, GREEN))
    camset(n, orbit((0, 1.2), 8.0, 5.0, -55, 40, 1.2, 2.6, 2.2, 30, (-5, 5)))

def s3(n):   # huss huss (1,2)
    day(); row([baker, mayor, kid], (-2.6, 0, 2.6), 1.0, n, beats(1, hi=3.0), (ORANGE, PURPLE, CYAN))
    camset(n, [(0, (-3.5, -4.6, 0.5), (0, 0, 2.2), 24, 7), (1, (3.5, -5.2, 0.7), (0, 0, 2.2), 24, -7)])

def s4(n):   # huss huss huss (3,4,5)
    day(); row([kid, 76, baker, 77, mayor], (-4.2, -2.1, 0, 2.1, 4.2), 1.8, n, beats(1, lo=3.0), (CYAN, PINK, ORANGE, GREEN, PURPLE))
    camset(n, [(0, (-0.4, -3.6, 0.4), (0, 1.8, 2.0), 22, -4), (1, (0.4, -7.5, 2.8), (0, 1.8, 2.0), 30, 4)])

def s5(n):   # Except me.
    day(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(16), 0, 0))
    row([baker, mayor, kid, 78], (-5.2, -2.8, 2.8, 5.2), 4.4, n, [i for i in range(2, n, 10)], (ORANGE, PURPLE, CYAN, PINK))
    camset(n, [(0, (0, -7.5, 2.0), (0, 1, 2.2), 30, 5), (1, (0, -3.5, 2.5), (0, 0, 2.3), 36, -3)])

def s6(n):   # I don't train at all (big yawn stretch)
    day(); m = me(); face(m, 0, 'shock')
    for i in range(0, n + 1, 2):
        u = min(1, i / 16.0); sw = math.sin(i * 0.25)
        m.key(i, loc=at(0, 0), rot=R(-14), armL=(0, R(150) * u, 0), armR=(0, -R(150) * u, 0), legL=0, legR=0, head=(R(-26) * u, 0, 0), body=(R(-6) * u, 0, 0))
    face(m, 14, 'sad'); zzz((0.8, -0.2, 3.4), 6, n)
    camset(n, [(0, (-2.2, -4.2, 1.5), (0, 0, 2.2), 32, 5), (1, (0.4, -2.6, 2.4), (0, -0.5, 2.3), 42, -3)])

def s7(n):   # baker trains every morning
    setup(); sun_sweep(n, (12, 0, -75), (25, 0, -60), 2.5, 4.0)
    b = baker(); face(b, 0, 'laugh'); gait(b, 0, n, at(-6, 0.5), at(6, 0.5), run=True, ang=R(-90) if False else None); Ring(b, ORANGE, size=1.2, energy=200)
    streaks(0, 1.4, -5, 8, 0, n, 6, 8)
    camset(n, [(0, (-2.5, -5.6, 1.4), (-1.5, 0.5, 1.6), 28, 4), (1, (3.5, -5.6, 1.6), (4.5, 0.5, 1.6), 28, -4)])

def s8(n):   # huss huss (fire)
    day(); b = baker(); huss(b, n, at(0, 0), beats(2, hi=8.0), 0, 1.3, ORANGE, face_='angry'); Ring(b, ORANGE, size=1.3, energy=300)
    for j, bt in enumerate(beats(2, hi=8.0)): fireball((0.6 * (1 if j % 2 == 0 else -1), -1.2, 1.9), (0.8 * (1 if j % 2 == 0 else -1), -4.0, 2.2), int(bt) + 1, int(bt) + 7, 0.45)
    camset(n, [(0, (-1.6, -5.0, 0.4), (0, -0.5, 2.1), 26, 6), (1, (1.6, -4.4, 0.8), (0, -0.5, 2.1), 24, -6)])

def s9(n):   # huss huss huss (fire)
    day(); b = baker(); huss(b, n, at(0, 0), beats(2, lo=8.0), 0, 1.5, ORANGE, face_='angry'); Ring(b, ORANGE, size=1.4, energy=300)
    for j, bt in enumerate(beats(2, lo=8.0)): fireball((0.6 * (1 if j % 2 == 0 else -1), -1.2, 1.9), (1.4 * (1 if j % 2 == 0 else -1), -4.5, 2.4), int(bt) + 1, int(bt) + 7, 0.55)
    camset(n, [(0, (0, -3.8, 2.8), (0, 0, 1.6), 26, 0), (1, (0, -5.6, 0.3), (0, -1, 2.4), 22, 5)])

def s10(n):  # His power is fire
    day(); b = baker(); face(b, 0, 'laugh'); Ring(b, ORANGE, size=1.5, energy=300)
    for i in range(0, n + 1, 2):
        u = min(1, i / 10.0); b.key(i, loc=at(0, 0), rot=0, armL=(R(-8), 0, 0), armR=(R(-110) * u, 0, 0), legL=0, legR=0, head=(R(-12), 0, 0), body=(R(10) * u, 0, 0))
    fireball((0.7, -1.3, 2.0), (0.3, -7.5, 2.4), 8, n - 1, 0.7); sparkle((0, -1.2, 2.0), 8, ORANGE, 14, 1.4, 1.6)
    camset(n, [(0, (-2.4, -5.8, 1.3), (0, 0, 2.0), 26, 6), (1, (-0.8, -8.5, 2.0), (0, -2.5, 2.3), 24, -3)])

def s11(n):  # mayor trains every night
    night(); m = mayor(); face(m, 0, 'smile'); cheer(m, 0, n, at(0, 0), 0, 12); Ring(m, PURPLE, size=1.2, energy=300)
    for i, x in enumerate((-4.2, 4.2)): c = npc(80 + i); idle_at(c, 0, n, at(x, 2.4), 0); face(c, 0, 'smile')
    camset(n, orbit((0, 0), 6.6, 5.0, -55, 30, 1.6, 2.4, 2.2, 28, (-4, 4)))

def s12(n):  # huss huss (time)
    night(); m = mayor(); huss(m, n, at(0, 0), beats(3, hi=12.2), 0, 1.3, PURPLE, face_='angry'); Ring(m, PURPLE, size=1.3, energy=400)
    clock((0, 1.5, 3.2), 0, size=1.5)
    camset(n, [(0, (-2.2, -4.8, 0.6), (0, 0, 2.2), 26, 6), (1, (2.0, -4.6, 1.0), (0, 0, 2.3), 24, -5)])

def s13(n):  # huss huss huss (time)
    night(); m = mayor(); huss(m, n, at(0, 0), beats(3, lo=12.2), 0, 1.5, PURPLE, face_='angry'); Ring(m, PURPLE, size=1.4, energy=400)
    clock((0, 1.5, 3.4), 0, size=1.9)
    camset(n, [(0, (0, -3.8, 2.6), (0, 0.5, 2.2), 24, 0), (1, (0, -6.2, 1.0), (0, 0.5, 2.6), 26, 4)])

def s14(n):  # His power is time
    night(); m = mayor(); face(m, 0, 'laugh'); Ring(m, PURPLE, size=1.4, energy=400)
    for i in range(0, n + 1, 2): u = min(1, i / 10.0); m.key(i, loc=at(0, 0), rot=0, armL=R(5), armR=(R(-120) * u, 0, 0), legL=0, legR=0, head=(R(6), 0, 0), body=(0, 0, 0), cape=R(14))
    clock((0, 1.8, 3.4), 0, f_stop=None, size=2.0)
    for k, x in enumerate((-3.2, 3.2, 0.0)):
        c = npc(85 + k); pose_at(c, 0, at(x, 2.2 + k * 0.5, 0.9), 0, armL=(0, R(140), 0), armR=(0, -R(140), 0), legL=R(20), legR=-R(20)); face(c, 0, 'shock')
    camset(n, orbit((0, 0.8), 6.2, 4.6, 40, -35, 1.4, 2.2, 2.4, 30, (-5, 5)))

def s15(n):  # kids train at school
    day(); ks = []
    for i, y in enumerate((-0.9, 0.4, 1.7)):
        k = kid() if i == 0 else npc(90 + i); face(k, 0, 'laugh'); Ring(k, CYAN, size=0.9, energy=150); gait(k, 0, n, at(-8, y), at(8, y), run=True, ang=R(-90)); k.root.scale = (0.9, 0.9, 0.9)
    box((0, 4.2, 1.5), (14, 0.4, 3.0), M((0.7, 0.35, 0.25), rough=0.9)); text3d('SCHOOL', (0, 3.9, 3.3), 0.9, (1, 1, 1), 1.0)
    camset(n, [(0, (-4.5, -6.0, 1.6), (-3, 0.4, 1.5), 28, 4), (1, (3.8, -6.0, 1.8), (5, 0.4, 1.5), 28, -4)])

def s16(n):  # huss huss (kids)
    day(); row([kid, 93, 94], (-2.4, 0, 2.4), 1.0, n, beats(4, hi=16.3), (CYAN, GREEN, PINK))
    streaks(-0.3, 1.5, -5, 6, 0, n, 7, 9)
    camset(n, [(0, (-3.5, -4.4, 0.4), (0, 0, 2.0), 24, 6), (1, (3.4, -4.6, 0.6), (0, 0, 2.0), 24, -6)])

def s17(n):  # huss huss huss (kids)
    day(); row([95, kid, 96, 97, 98], (-4.2, -2.1, 0, 2.1, 4.2), 1.6, n, beats(4, lo=16.3), (CYAN, GREEN, PINK, CYAN, GREEN))
    streaks(0, 1.5, -6, 8, 0, n, 8, 10)
    camset(n, [(0, (0, -3.4, 0.5), (0, 1.8, 2.0), 22, -5), (1, (0, -7.4, 2.8), (0, 1.8, 2.0), 30, 5)])

def s18(n):  # Their power is speed
    day(); k = kid(); face(k, 0, 'laugh'); Ring(k, CYAN, size=1.0, energy=200)
    gait(k, 0, n, at(-9, 0), at(11, 0), run=True, ang=R(-90)); car((2.2, 2.5, 0), (0.85, 0.15, 0.15), R(90))
    streaks(0, 1.4, -6, 9, 0, n, 12, 11)
    camset(n, [(0, (-3.0, -5.6, 1.4), (-6, 0, 1.4), 24, 4), (1, (4.0, -5.6, 1.6), (4, 0, 1.4), 24, -4)])

def s19(n):  # Me?
    day(); m = me(); face(m, 0, 'shock'); face(m, 8, 'sad')
    for i in range(0, n + 1, 2): u = min(1, i / 10.0); m.key(i, loc=at(0, 0), rot=0, armL=(0, R(55) * u, 0), armR=(0, -R(55) * u, 0), legL=0, legR=0, head=(R(10) * u, 0, R(10) * math.sin(i * 0.3) * u), body=(0, 0, 0))
    camset(n, [(0, (0, -3.2, 2.5), (0, 0, 2.4), 36, -3), (1, (0.3, -2.0, 2.5), (0, 0, 2.4), 44, 3)])

def s20(n):  # I just sit on my porch
    day(); house(0, 7.0); m = me(); face(m, 0, 'smile'); ch = chair((0, 2.6, 0)); ch.rotation_euler = (0, 0, math.pi)
    for i in range(0, n + 1, 2): s = math.sin(i * 0.18); m.key(i, loc=at(0, 2.2, 0.55 + 0.03 * s), rot=0, armL=R(10), armR=(R(-70), 0, 0), legL=R(-80), legR=R(-80), head=(R(6) * s, 0, 0), body=(R(-6), 0, 0))
    camset(n, [(0, (-3.2, -3.4, 1.8), (0, 2.4, 1.8), 28, 5), (1, (3.0, -2.6, 1.9), (0, 2.4, 1.8), 30, -4)])

def s21(n):  # No training.
    day(); house(0, 7.0); m = me(); face(m, 0, 'sad')
    for i in range(0, n + 1, 2): s = math.sin(i * 0.5); m.key(i, loc=at(0, 2.2), rot=0, armL=R(6), armR=R(-6), legL=0, legR=0, head=(R(8), 0, R(24) * s), body=(0, 0, 0))
    bubble((1.4, 2.0, 4.4), 'no gym', 4, 0); camset(n, [(0, (-1.2, -3.8, 2.3), (0, 2.2, 2.3), 34, -3), (1, (0.4, -2.4, 2.4), (0, 2.2, 2.4), 40, 3)])

def s22(n):  # No huss. No power.
    day(); m = me(); face(m, 0, 'sad')
    for i in range(0, n + 1, 2): u = min(1, i / 12.0); m.key(i, loc=at(0, 0), rot=0, armL=R(5), armR=(R(-90) * u, 0, 0), legL=0, legR=0, head=(R(14), 0, 0), body=(0, 0, 0))
    sparkle((0.0, -1.3, 2.1), 12, (0.5, 0.5, 0.55), 6, 0.4, 0.5, seed=4); sparkle((0.0, -1.3, 2.1), 28, (0.5, 0.5, 0.55), 5, 0.4, 0.4, seed=5)
    camset(n, [(0, (-1.8, -4.6, 2.5), (0, -0.6, 2.2), 34, -5), (1, (-0.4, -2.6, 2.4), (0, -1.0, 2.2), 44, 4)])

def s23(n):  # People laugh at me
    day(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(20), 0, 0))
    for k, (x, y) in enumerate(((-3.2, 2.0), (3.2, 2.2), (-1.6, 3.4), (1.8, 3.6))):
        c = npc(100 + k)
        for i in range(0, n + 1, 2): s = math.sin(i * 1.0 + k); c.key(i, loc=at(x, y, 0.1 * abs(s)), rot=math.atan2(-x, -y) * 0 + math.atan2(x, -y) * -1 + math.pi - math.pi, armL=R(8), armR=(R(-85), 0, 0), legL=0, legR=0, head=(R(-12), 0, 0), body=(R(-8) * s, 0, 0))
        face(c, 0, 'laugh')
    camset(n, orbit((0, 1.0), 6.2, 4.6, -45, 45, 1.4, 2.4, 2.1, 30, (-5, 5)))

def s24(n):  # Say I'm lazy.
    day(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(24), 0, 0))
    for k, x in enumerate((-3.0, 3.0)):
        c = npc(104 + k); idle_at(c, 0, n, at(x, 2.0), 0); face(c, 0, 'laugh'); bubble((x, 1.2, 4.6), 'LAZY' if k == 0 else 'lazy!', 3 + 5 * k, 0)
    camset(n, [(0, (0, -6.5, 1.8), (0, 1, 2.8), 28, 4), (1, (0, -4.0, 2.2), (0, 0.5, 2.6), 34, -3)])

def s25(n):  # never be anything
    day(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(28), 0, 0))
    for k in range(4):
        c = npc(110 + k); x = -3 + k * 2.0; gait(c, 0, n, at(x, 2.5, 0), at(x * 2.6 + (2.5 if k > 1 else -2.5), 8, 0))
    camset(n, [(0, (0, -3.2, 2.0), (0, 0, 2.4), 36, -3), (1, (0, -8.8, 7.5), (0, 0.5, 1.8), 30, 3)])

def s26(n):  # Then the town's power machine broke.
    night(); machine((0, 6, 0), 'red', n=n); smoke((1.4, 5.2, 5.2), 4, 6, 2); smoke((-1.6, 5.2, 4.6), 12, 5, 3)
    sparkle((0, 4.2, 4.2), 3, (1, 0.5, 0.1), 14, 2.2, 2.4, seed=2); sparkle((0, 4.2, 4.2), 16, (1, 0.5, 0.1), 14, 2.2, 2.4, seed=3)
    camset(n, [(0, (-3.0, -4.5, 1.0), (0, 6, 3.0), 26, 6), (1, (2.5, -2.0, 2.6), (0, 6, 3.6), 30, -5)], shake=0.06)

def s27(n):  # the one that gives everyone their power
    night(); machine((0, 7, 0), 'gold', n=n, shake=False); cs = []
    for k, (i, x) in enumerate(((baker, -4.5), (mayor, -1.5), (kid, 1.5), (120, 4.5))):
        c = i() if callable(i) else npc(i); idle_at(c, 0, n, at(x, 1.0), 0); face(c, 0, 'smile'); Ring(c, (ORANGE, PURPLE, CYAN, PINK)[k], size=1.0, energy=160, on=3 + k * 4)
        orb((0, 5.0, 4.0), (x, 1.0, 2.3), 2 + k * 3, 16 + k * 3, GOLD, 0.3, 1.8); orb((0, 5.0, 4.0), (x, 1.0, 2.3), 20 + k * 3, 34 + k * 3, GOLD, 0.3, 1.8)
    camset(n, [(0, (-3.5, -3.6, 1.2), (0, 3, 2.8), 24, 5), (1, (3.8, -3.8, 1.6), (0, 3, 3.0), 24, -4)])

def s28(n):  # It started draining everyone's strength
    night(); machine((0, 7, 0), 'red', n=n); cs = []
    for k, (i, x) in enumerate(((baker, -4.5), (mayor, -1.5), (kid, 1.5), (121, 4.5))):
        c = i() if callable(i) else npc(i); slump(c, n, at(x, 1.0), 0, 8 + k * 5); face(c, 0, 'smile'); face(c, 10 + 5 * k, 'sad'); Ring(c, (ORANGE, PURPLE, CYAN, PINK)[k], size=1.0, energy=160, off=14 + k * 7)
        orb((x, 1.0, 2.3), (0, 5.0, 4.0), 2 + k * 3, 16 + k * 3, GOLD, 0.3, 1.8); orb((x, 1.0, 2.3), (0, 5.0, 4.0), 18 + k * 3, 32 + k * 3, GOLD, 0.3, 1.8)
    camset(n, [(0, (3.0, -3.6, 1.6), (0, 3, 2.6), 24, -5), (1, (-3.0, -3.8, 1.2), (0, 3, 2.6), 24, 5)], shake=0.04)

def s29(n):  # baker's fire went out
    day(); b = baker(); face(b, 0, 'angry'); face(b, 14, 'sad'); slump(b, n, at(0, 0), 0, 12); Ring(b, ORANGE, size=1.3, energy=300, off=12)
    fireball((0.5, -1.2, 2.0), (0.5, -2.2, 2.6), 0, 14, 0.7); smoke((0.5, -1.3, 2.2), 14, 6, 5)
    camset(n, [(0, (-1.2, -4.2, 1.6), (0, 0, 2.2), 30, 4), (1, (0.4, -3.0, 2.0), (0, 0, 2.2), 40, -3)])

def s30(n):  # mayor's time stopped
    night(); m = mayor(); face(m, 0, 'smile'); face(m, 12, 'sad'); slump(m, n, at(0, 0), 0, 10); Ring(m, PURPLE, size=1.3, energy=400, off=10)
    clock((0, 1.5, 3.2), 0, f_stop=10, size=1.8)
    camset(n, [(0, (1.2, -4.4, 1.6), (0, 0.4, 2.6), 28, -4), (1, (-0.6, -3.2, 2.2), (0, 0.4, 2.8), 36, 3)])

def s31(n):  # kids couldn't run
    day()
    for i, y in enumerate((-0.8, 0.5, 1.8)):
        k = kid() if i == 0 else npc(130 + i); face(k, 0, 'laugh'); face(k, 14, 'shock'); Ring(k, CYAN, size=0.9, energy=150, off=12 + 3 * i); fall(k, n, at(-5 + 0.7 * i, y), at(0.5 + 0.9 * i, y), 14 + 2 * i, R(-90))
    camset(n, [(0, (-1.5, -5.6, 1.4), (0, 0.5, 1.2), 28, 4), (1, (1.5, -4.0, 1.8), (1, 0.5, 0.8), 30, -4)])

def s32(n):  # I walked up to the machine
    night(); machine((0, 6, 0), 'red', n=n); m = me(); face(m, 0, 'smile'); gait(m, 0, n, at(0, -3.2), at(0, 2.3))
    smoke((1.4, 5.2, 5.2), 2, 6, 2)
    camset(n, [(0, (-1.4, -6.2, 0.9), (0, 3, 2.4), 26, -5), (1, (-0.8, -2.0, 1.4), (0, 4.4, 2.6), 28, 5)], shake=0.03)

def s33(n):  # I didn't train. I didn't huss.
    night(); machine((0, 7, 0), 'red', n=n); m = me(); face(m, 0, 'smile'); idle_at(m, 0, n, at(0, 1.0), math.pi)
    for k, x in enumerate((-4.0, 4.0)): c = npc(140 + k); panic(c, 0, n, at(x, 3.0), at(x * 1.3, 4.0)); face(c, 0, 'shock')
    camset(n, [(0, (-1.8, -1.0, 1.2), (0, 2.0, 2.2), 28, 4), (1, (0.8, -3.6, 1.8), (0, 2.0, 2.4), 30, -3)], shake=0.03)

def s34(n):  # I just placed my hand on it
    night(); machine((0, 5.0, 0), 'red', f_change=n - 2, n=n); m = me(); face(m, 0, 'smile')
    for i in range(0, n + 1, 2): u = min(1, i / (n * 0.7)); m.key(i, loc=at(0, 0.9 + 0.5 * u), rot=math.pi, armL=R(5), armR=(R(-92) * u, 0, 0), legL=0, legR=0, head=(R(8), 0, 0), body=(R(6) * u, 0, 0))
    camset(n, [(0, (3.4, -1.6, 1.6), (0, 2.4, 2.0), 32, 4), (1, (1.7, 0.0, 2.0), (0, 2.3, 2.1), 44, -3)], shake=0.02)

def s35(n):  # And it stopped.
    night(); machine((0, 6, 0), 'red', f_change=4, n=n); m = me(); face(m, 0, 'shock'); face(m, 14, 'laugh'); pose_at(m, 0, at(0, 1.9), math.pi, armR=(R(-92), 0, 0))
    for i in range(0, n + 1, 2): u = min(1, max(0, (i - 12) / 10.0)); m.key(i, loc=at(0, 1.9), rot=math.pi + R(160) * u * 0, armL=(0, R(60) * u, 0), armR=(R(-92) * (1 - u), -R(60) * u, 0), legL=0, legR=0, head=(R(-8) * u, 0, 0), body=(0, 0, 0))
    sparkle((0, 4.0, 4.0), 4, GREEN, 14, 3.0, 3.0, seed=2)
    camset(n, [(0, (0, -1.6, 2.2), (0, 4, 3.2), 30, 3), (1, (-1.0, -4.8, 2.0), (0, 4, 3.4), 24, -3)])

def s36(n):  # Turns out,
    night(); machine((0, 7, 0), 'green', n=n, shake=False); m = me(); face(m, 0, 'laugh')
    for i in range(0, n + 1, 2): u = min(1, i / 12.0); m.key(i, loc=at(0, 0.6), rot=math.pi * (1 - u), armL=R(5), armR=R(-5), legL=0, legR=0, head=(R(-6) * u, 0, 0), body=(0, 0, 0))
    glow_me(m, 0, 200, (0.4, 1, 0.5))
    camset(n, [(0, (-2.2, -3.8, 1.2), (0, 1.6, 2.2), 30, 4), (1, (0.3, -3.2, 1.9), (0, 1.0, 2.3), 34, -2)])

def s37(n):  # the machine didn't run on training
    night(); machine((0, 7, 0), 'green', n=n, shake=False)
    c = npc(150); huss(c, n, at(-3.0, 1.5), [i for i in range(4, n, 9)], 0, 1.0, PINK, face_='angry'); Ring(c, PINK, size=0.9, energy=100)
    bubble((0, 1.0, 4.6), 'training', 4, 0)
    for s_ in (R(45), R(-45)): box((0, 0.85, 4.6), (1.9, 0.12, 0.16), emat((1, 0.1, 0.1), 3.0), None).rotation_euler = (0, s_, 0)
    camset(n, [(0, (0, -4.8, 2.2), (0, 3, 3.4), 28, -4), (1, (0, -3.2, 3.0), (0, 2.5, 3.8), 34, 3)])

def s38(n):  # It ran on rest
    night(); machine((0, 7, 0), 'blue', f_change=None, n=n, shake=False); zzz((-1.2, 5.0, 5.2), 2, n, (0.5, 0.8, 1.0)); zzz((1.4, 5.0, 4.4), 10, n, (0.5, 0.8, 1.0))
    m = me(); face(m, 0, 'smile'); idle_at(m, 0, n, at(0, 1.4), math.pi, arms=0.0); glow_me(m, 0, 160, (0.4, 0.7, 1.0))
    camset(n, orbit((0, 4.0), 7.0, 5.2, -35, 30, 2.0, 3.0, 3.2, 28, (-4, 4)))

def s39(n):  # the only one in town who knew how
    night(); m = me(); face(m, 0, 'smile'); face(m, 8, 'laugh'); glow_me(m, 0, 260, (1, 0.85, 0.3)); Ring(m, GOLD, size=1.3, energy=250)
    for i in range(0, n + 1, 2): s = math.sin(i * 0.16); m.key(i, loc=at(0, 0, 0.05 * s), rot=0, armL=(0, R(95), 0), armR=(0, -R(95), 0), legL=0, legR=0, head=(R(-12), 0, R(3) * s), body=(R(-5), 0, 0))
    for k, x in enumerate((-4.0, 4.0)): c = npc(160 + k); panic(c, 0, n, at(x, 3), at(-x * 0.5, 3.5)); face(c, 0, 'shock')
    camset(n, orbit((0, 0), 5.8, 4.4, -40, 20, 1.2, 2.2, 2.4, 28, (-4, 3)))

def s40(n):  # how to do nothing
    night(); m = me(); face(m, 0, 'laugh'); glow_me(m, 0, 260, (1, 0.85, 0.3)); Ring(m, GOLD, size=1.3, energy=250)
    for i in range(0, n + 1, 2): s = math.sin(i * 0.16); m.key(i, loc=at(0, 0, 0.05 * s), rot=0, armL=(0, R(95), 0), armR=(0, -R(95), 0), legL=0, legR=0, head=(R(-12), 0, R(3) * s), body=(R(-5), 0, 0))
    zzz((0.9, -0.5, 3.5), 2, n, (0.9, 0.95, 1.0)); zzz((-0.9, -0.5, 3.0), 12, n, (0.9, 0.95, 1.0))
    camset(n, [(0, (-1.4, -5.2, 0.6), (0, 0, 2.3), 26, 5), (1, (1.4, -3.0, 2.2), (0, 0, 2.5), 38, -4)])

def s41(n):  # So I sat there.
    night(); machine((0, 8, 0), 'green', n=n, shake=False); m = me(); face(m, 0, 'smile'); glow_me(m, 0, 220, (0.5, 1, 0.6))
    chair((0, 0.6, 0)).rotation_euler = (0, 0, math.pi)
    for i in range(0, n + 1, 2): s = math.sin(i * 0.12); m.key(i, loc=at(0, 0.6, 0.55 + 0.02 * s), rot=0, armL=R(8), armR=R(-8), legL=R(-82), legR=R(-82), head=(R(5), 0, 0), body=(R(-4), 0, 0))
    camset(n, [(0, (-3.0, -5.0, 1.4), (0, 1.0, 2.0), 26, 4), (1, (1.5, -3.4, 1.8), (0, 0.8, 2.0), 32, -3)])

def s42(n):  # Doing nothing.
    night(); m = me(); face(m, 0, 'smile'); glow_me(m, 0, 220, (0.5, 1, 0.6)); idle_at(m, 0, n, at(0, 0), 0, head=(R(8), 0, 0))
    zzz((0.8, -0.4, 3.3), 3, n); camset(n, [(0, (0, -3.0, 2.6), (0, 0, 2.4), 36, -3), (1, (0, -1.8, 2.5), (0, 0, 2.4), 46, 3)])

def s43(n):  # huss huss huss (meditation pulses)
    night(); m = me(); face(m, 0, 'smile'); glow_me(m, 0, 260, (1, 0.8, 0.3)); Ring(m, GOLD, size=1.5, energy=300)
    bts = beats(5, hi=47.8); huss(m, n, at(0, 0), bts, 0, 0.6, GOLD, face_='laugh', idle_arms=0.0)
    camset(n, [(0, (-1.8, -4.2, 0.8), (0, 0, 2.3), 26, 5), (1, (1.8, -3.6, 1.2), (0, 0, 2.3), 28, -5)])

def s44(n):  # huss huss
    night(); m = me(); bts = beats(5, lo=47.8); huss(m, n, at(0, 0), bts, 0, 0.8, GOLD, face_='laugh'); Ring(m, GOLD, size=1.6, energy=350); glow_me(m, 0, 400, (1, 0.8, 0.3))
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN); pts = []
    for k in range(5):
        a = -1.2 + k * 0.6; x, y = 5.0 * math.sin(a), 3.6 * math.cos(a) + 1.6; pts.append((x, y)); c = npc(170 + k); huss(c, n, at(x, y), bts, 0, 0.8, cols[k], face_='laugh'); Ring(c, cols[k], size=0.9, energy=140)
    camset(n, [(0, (0, -4.4, 0.7), (0, 1.5, 2.2), 24, 0), (1, (0, -8.5, 3.6), (0, 1.5, 2.2), 30, 4)])

def s45(n):  # And one by one,
    night(); m = me(); face(m, 0, 'laugh'); Ring(m, GOLD, size=1.4, energy=300); glow_me(m, 0, 350); cs = [(baker, -4.5), (mayor, -2.2), (kid, 2.2), (180, 4.5)]
    cols = (ORANGE, PURPLE, CYAN, PINK)
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=0, armL=(0, R(60), 0), armR=(0, -R(60), 0), legL=0, legR=0, head=(R(-6), 0, 0), body=(0, 0, 0))
    for k, (i_, x) in enumerate(cs):
        c = i_() if callable(i_) else npc(i_); slump(c, 12, at(x, 1.6), 0, 0)
        for f in range(0, n + 1, 2): c.key(f, loc=at(x, 1.6), rot=0, armL=R(12), armR=R(-12), legL=0, legR=0, head=(R(34), 0, 0), body=(R(14), 0, 0)) if f < 6 + 8 * k else None
        cheer(c, 6 + 8 * k, n, at(x, 1.6), 0, 10); face(c, 0, 'sad'); face(c, 6 + 8 * k, 'laugh'); Ring(c, cols[k], size=1.0, energy=200, on=6 + 8 * k)
        orb((0, 0, 2.6), (x, 1.6, 2.3), 2 + 8 * k, 14 + 8 * k, GOLD, 0.3, 1.5)
    camset(n, [(0, (0, -4.0, 1.4), (0, 1, 2.2), 26, 4), (1, (0, -7.6, 2.2), (0, 1, 2.4), 28, -4)])

def s46(n):  # everyone's powers came back (finale)
    night(); m = me(); face(m, 0, 'laugh'); Ring(m, GOLD, size=1.6, energy=450); glow_me(m, 0, 700)
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=0, armL=(0, R(150), 0), armR=(0, -R(150), 0), legL=0, legR=0, head=(R(-10), 0, 0), body=(0, 0, 0))
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN); pts = []
    for k in range(8):
        a = -1.6 + k * 0.46; x, y = 5.4 * math.sin(a), 4.0 * math.cos(a) + 1.0; pts.append((x, y)); c = (baker, mayor, kid)[k] () if k < 3 else npc(190 + k)
        cheer(c, 0, n, at(x, y), 0, 8 + k % 3); face(c, 0, 'laugh'); Ring(c, cols[k % 5], size=0.9, energy=150)
        for r_ in range(4): orb((0, 0, 2.6), (x, y, 2.6), 2 + k + r_ * 12, 14 + k + r_ * 12, GOLD, 0.26, 1.6)
    battery((0, 0, 5.0)); fireball((-4.5, 1.0, 2.0), (-4.5, -4, 6.0), 6, 22, 0.5); fireball((4.5, 1.0, 2.0), (4.5, -4, 6.0), 10, 26, 0.5, PURPLE)
    camset(n, [(0, (0, -5.2, 2.4), (0, 0, 3.0), 28, 0), (1, (0, -8.8, 13.0), (0, 0.4, 1.2), 32, 0)])

BUILD = [None] + [globals()[f's{i}'] for i in range(1, NS + 1)]

def run(shot, mode):
    global T0
    T0 = FST[shot - 1] / FPS_DESIGN; clear(); n = nframes(shot - 1); BUILD[shot](n); add_fill()
    sc = bpy.context.scene; sc.frame_start = 0; sc.frame_end = n
    sc.render.resolution_x, sc.render.resolution_y = int(os.environ.get('RX', 432)), int(os.environ.get('RY', 768))
    sc.cycles.samples = int(os.environ.get('SPP', 1)); sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 0
    sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.05; sc.cycles.use_denoising = True
    try: sc.cycles.denoising_quality = 'FAST'; sc.cycles.denoising_prefilter = 'FAST'
    except Exception: pass
    os.makedirs(OUT, exist_ok=True)
    if mode == 'test':               # build check + 1 tiny frame
        sc.render.resolution_x, sc.render.resolution_y = 216, 384; sc.cycles.samples = 1
        f = n // 2; apply_events(f); sc.frame_set(f); sc.render.filepath = f'{H}/test/t{shot:02d}.jpg'; bpy.ops.render.render(write_still=True); return
    for r in range(0, 2 * n):        # EVERY output frame: 60 fps, sub-frame accurate
        out = f'{OUT}/shot{shot:02d}_{r:04d}.jpg'
        if os.path.exists(out): continue
        f = r // 2; sub = 0.5 * (r % 2); apply_events(f); sc.frame_set(f, subframe=sub); sc.render.filepath = out; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    mode = sys.argv[1]; shots = [int(a) for a in sys.argv[2:]] or list(range(1, NS + 1)); os.makedirs(H + '/test', exist_ok=True)
    for s in shots:
        try: run(s, mode)
        except Exception:
            import traceback; print('FAIL shot', s); traceback.print_exc()

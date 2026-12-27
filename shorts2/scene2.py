"""Numbers story. python3 scene2.py preview [shots] | render [shots]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib2 import *

H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/frames'; PREV = H + '/preview'
SEGS = [0, 1.103, 3.603, 5.844, 8.021, 9.493, 10.914, 12.266, 14.385, 16.254, 19.209, 21.530, 23.009, 24.328, 26.335, 28.167, 29.963, 31.376, 33.417, 35.437, 36.265, 38.075, 40.011, 40.890, 44.010, 45.403, 47.279, 49.723, 50.753, 52.274, 54.527, 56.870, 58.497, 60.171, 63.040, 64.516, 67.920, 69.542, 71.123, 72.480, 74.622, 76.425, 78.943, 80.813]
FIRST = [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
TIMES = [0.0] + [max(0, SEGS[i] / 1.1 - 0.12) for i in FIRST[1:]] + [74.63]
NS = len(FIRST)
def nframes(i):
    n = round((TIMES[i + 1] - TIMES[i]) * 30); return n + (n % 2)

def me_(night=False): return me()
def blank(ch, **k): return Tag(ch, val='', col=ICE, **k)
def at(x, y, z=0): return (x, y, z)

# ---------------------------------------------------------------- shots
def s1(n):
    setup(); crowd(n, 9, 1, hi=60)
    camset(n, [(0, (-3, -5.5, 0.9), (0, 3, 3.4), 26, 0), (1, (3, -8.6, 6.2), (0, 0, 2.8), 32, -4)])

def s2(n):
    setup(); A, B = npc(2), npc(5); ta = Tag(A, val='11'); tb = Tag(B, val='4')
    gait(A, 0, 16, (-3.5, 0, 0), (-0.9, 0.1, 0), run=True)
    pose_at(A, 18, (-0.9, 0.1, 0), rot=R(-90), armR=-R(80), body=R(25)); pose_at(A, 30, (-0.9, 0.1, 0), rot=R(-90), armR=-R(60), body=R(10))
    idle_at(A, 32, n, (-0.9, 0.1, 0), R(-90))
    pose_at(B, 0, (0, 0, 0.3), rot=0, body=R(-88)); pose_at(B, 16, (0, 0, 0.3), body=R(-88)); pose_at(B, 34, (0, 0, 0), body=0)
    idle_at(B, 36, n, (0, 0, 0), 0); face(B, 0, 'shock'); face(B, 30, 'laugh'); face(A, 0, 'smile')
    ta.set(30, '12'); ta.pop(30); sparkle((-0.9, 0, 4.7), 30, GOLD, 14)
    camset(n, orbit((-0.4, 0), 6.5, 5.2, -45, 30, 2.4, 3.6, 2.0, 30))

def s3(n):
    setup(); m = me(); idle_at(m, 0, n, at(0, 0), 0, head=(R(10), 0, 0)); face(m, 0, 'sad'); blank(m)
    crowd(n, 6, 3, xr=(-6, 6), yr=(1.2, 2.6), tags=True)
    camset(n, [(0, (0, -8, 2.4), (0, 0, 3.2), 35, 9), (1, (0, -4.4, 3.2), (0, 0, 3.9), 35, -3)])

def s4(n):
    setup(); m = me(); wave(m, 0, n, at(0, 0), 0, 6); face(m, 0, 'shock'); blank(m)
    for i, (x0, x1, y) in enumerate(((-6, 1, -1.6), (6, -2, 1.4), (-5, 4, 0.9))):
        c = npc(20 + i); gait(c, 0, n, at(x0, y), at(x1, y)); face(c, 0, 'smile'); Tag(c, val=str(30 + i * 9))
    camset(n, [(0, (-2.4, -6.5, 1.0), (0, 0, 2.6), 28, -6), (1, (1.2, -5.0, 1.6), (0, 0, 3.0), 28, 4)])

def s5(n):
    setup(); m = me(); face(m, 0, 'shock'); blank(m)
    pose_at(m, 0, at(0, 0), armL=R(10), armR=R(-10)); pose_at(m, 8, at(0, -0.3), body=R(40), armL=-R(80), armR=-R(80))
    pose_at(m, 14, at(0, -0.9, 0.3), body=R(-88), armL=(0, R(100), 0), armR=(0, -R(100), 0)); pose_at(m, n, at(0, -0.9, 0.3), body=R(-88), armL=(0, R(100), 0), armR=(0, -R(100), 0))
    for i, (x0, x1, y) in enumerate(((-6, 6, -2.2), (6, -6, 1.8), (-7, 5, 0.2))):
        c = npc(30 + i); gait(c, 0, n, at(x0, y), at(x1, y)); face(c, 0, 'smile'); Tag(c, val=str(12 + i * 7))
    camset(n, [(0, (0, -4.0, 3.4), (0, -0.4, 1.8), 32, 0), (1, (0, -1.8, 9.0), (0, -0.3, 0), 30, 10)])

def s6(n):
    setup(); m = me(); idle_at(m, 0, n, at(0, 0), 0, head=(R(18), 0, 0)); face(m, 0, 'sad'); blank(m)
    crowd(n, 10, 6, xr=(-7, 7), yr=(-2.4, 2.4))
    camset(n, [(0, (0, -5.0, 1.8), (0, 0, 2.8), 28, 0), (1, (0, -8.8, 15), (0, 0, 0.5), 32, 6)])

def s7(n):
    setup(); b = baker(); face(b, 0, 'laugh'); t = Tag(b, val='42', col=GOLD, scale=1.25, h=6.3); t.pop(10, 1.6)
    for i in range(n // 6 + 1):
        s = math.sin(i * 1.3); b.key(i * 6, loc=at(0, 0, max(0, s) * 0.4), rot=0, armL=(0, R(160), 0), armR=(0, -R(160), 0), legL=0, legR=0, head=(R(-12), 0, 0), body=(0, 0, 0))
    box((0, 0, 4.3), (1.5, 0.7, 0.55), M((0.82, 0.5, 0.2), rough=0.7), b.root, bevel=0.2)
    sparkle((0, 0, 6.0), 10, GOLD, 16, 1.8)
    for i, ch in enumerate([npc(40 + j) for j in range(5)]):
        cheer(ch, 0, n, at(-4 + i * 2, 1.6 + (i % 2)), 0, 8 + i); face(ch, 0, 'laugh')
    camset(n, orbit((0, 0), 5.8, 4.8, -35, 25, 0.7, 1.2, 2.9, 30, (-7, 7)))

def s8(n):
    setup(); box((0, 2.8, 0.4), (8, 3.6, 0.8), M((0.45, 0.28, 0.12), rough=0.8))
    mm = mayor(); idle_at(mm, 0, n, at(0, 2.6, 0.8), 0, arms=0.0); face(mm, 0, 'laugh')
    t = Tag(mm, val='300', col=GOLD, scale=1.45); t.pop(8, 1.4)
    box((0, 1.6, 1.4), (1.2, 0.7, 1.2), M((0.35, 0.2, 0.1), rough=0.8))
    text3d('TOWN MEETING', (0, 4.3, 5.6), 0.9, (1, 1, 1), 2.0)
    for i in range(8):
        c = npc(50 + i); x = -4.2 + i * 1.2; y = -3.5 - (i % 3) * 0.9
        for f in range(0, n + 1, 4):
            k = (f // 4 + i) % 2
            c.key(f, loc=at(x, y), rot=math.pi, armL=-R(75 + 10 * k), armR=-R(75 + 10 * (1 - k)), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
        face(c, 0, 'smile')
    camset(n, [(0, (0, -8.9, 3.4), (0, 2.6, 3.8), 34, 0), (1, (0.8, -6.2, 3.0), (0, 2.6, 4.2), 30, -4)])

def s9(n):
    setup(); mm = mayor(); face(mm, 0, 'laugh'); t = Tag(mm, val='300', col=GOLD, scale=1.3)
    for i in range(0, n + 1, 4):
        s = math.sin(i * 0.7)
        mm.key(i, loc=at(0, 0, abs(s) * 0.1), rot=0, armL=R(8), armR=(R(-150), 0, 0), legL=0, legR=0, head=(R(-14), 0, 0), body=(R(-6), 0, 0), cape=R(15 + 10 * s))
    t.pop(6, 1.5); t.pop(22, 1.5); t.pop(40, 1.5); sparkle((0, 0, 4.7), 6, GOLD, 12); sparkle((0, 0, 4.7), 40, GOLD, 12, seed=3)
    standing(n, 5, 9, (-5, 5), (2.5, 4), 0, 'laugh')
    camset(n, orbit((0, 0), 5.5, 4.2, 40, -30, 1.4, 3.4, 3.0, 32, (8, -8)))

def s10(n):
    setup(); fence(2.6, -9, 9); m = me(); blank(m); face(m, 0, 'smile'); gait(m, 0, n, at(-4.5, 0.2), at(1.3, 1.0))
    o = oldman(); idle_at(o, 0, n, at(3.0, 1.2), R(-25)); Tag(o, val='1', col=GOLD); face(o, 0, 'smile')
    camset(n, [(0, (-4.5, -7, 2.4), (-2, 0.5, 2.6), 32, 0), (1, (2.2, -6.0, 2.6), (2.2, 1, 2.9), 32, 0)])

def s11(n):
    setup(); fence(2.6, -9, 9); o = oldman(); idle_at(o, 0, n, at(3.2, 1.2), 0); t = Tag(o, val='1', col=GOLD, scale=1.1); face(o, 0, 'smile')
    m = me(); idle_at(m, 0, n, at(-0.5, 0.2), R(35)); blank(m)
    camset(n, [(0, (3.2, -1.9, 5.0), (3.2, 1.2, 4.75), 55, 0), (0.45, (3.2, -2.6, 4.4), (3.2, 1.2, 4.0), 45, 0), (1, (1.0, -8.4, 3.2), (1.8, 1.0, 2.2), 28, -3)])

def s12(n):
    setup(); m = me(); blank(m); o = oldman(); Tag(o, val='1', col=GOLD); face(m, 0, 'smile'); face(o, 0, 'smile')
    fw = lambda s, i: (-R(85), -R(85))
    gait(m, 0, n, at(-1.6, 0), at(2.4, 0), arms=fw); gait(o, 0, n, at(-3.6, 1.0), at(0.4, 1.0), arms=fw)
    for k in range(3): crate(m.root, (0, -0.95, 1.6 + k * 0.95))
    crate(o.root, (0, -0.95, 1.6))
    camset(n, [(0, (-3.6, -6.4, 2.0), (-1.0, 0.4, 3.0), 30, 3), (1, (3.2, -6.0, 2.6), (1.4, 0.4, 3.2), 30, -3)])

def s13(n):
    setup(); m = me(); t = blank(m); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(12), 0, 0))
    for f in (8, 16, 24): t.set(f, '', RED); t.set(f + 4, '', ICE)
    o = oldman(); idle_at(o, 0, n, at(2.4, 0.4), R(-30)); Tag(o, val='1', col=GOLD)
    camset(n, [(0, (0.3, -6, 3.2), (0.2, 0, 3.8), 40, 5), (1, (0, -3.0, 4.2), (0, 0, 4.75), 45, -4)])

def s14(n):
    setup(); box((0, 1.4, 0.2), (5.5, 3.2, 0.4), M((0.5, 0.32, 0.15), rough=0.8))
    for x in (-2.6, 2.6): box((x, 2.8, 0.9), (0.2, 0.2, 1.4), M((0.6, 0.4, 0.2), rough=0.8))
    m = me(); blank(m); face(m, 0, 'smile')
    for i in range(0, n + 1, 2):
        s = math.sin(i * 0.9)
        m.key(i, loc=at(s * 0.5, 1.0, 0.4), rot=0, armL=(R(-40), 0, 0), armR=(R(-55) + R(25) * s, 0, 0), legL=0, legR=0, head=(R(20), 0, 0), body=(R(10), 0, 0))
    m.armR.keyframe_insert('rotation_euler', frame=0)
    box((0, -0.2, -0.3), (0.08, 0.08, 2.2), M((0.4, 0.25, 0.1)), m.armR); box((0, -0.2, -1.55), (0.7, 0.3, 0.3), M((0.8, 0.65, 0.3)), m.armR)
    for k in range(6):
        d = box((0.5 * (k - 3), 0.4, 0.5), (0.25, 0.25, 0.25), M((0.7, 0.65, 0.55), rough=1), None)
        for f in range(0, n + 1, 6): kf(d, f, loc=(0.5 * (k - 3) + math.sin(f + k) * 0.3, 0.3 + (f % 12) * 0.03, 0.5 + (f % 12) * 0.06), scl=(1, 1, 1) if (f // 6 + k) % 2 else (0.3, 0.3, 0.3))
    camset(n, orbit((0, 1.0), 6.2, 4.8, -50, 30, 1.2, 2.2, 1.8, 30, (4, -4)))

def s15(n):
    setup(); m = me(); t = blank(m); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 1.0), 0, head=(R(25), 0, 0))
    t.set(int(n * 0.55), '', RED); t.set(int(n * 0.55) + 4, '', ICE)
    camset(n, [(0, (0.9, -4.4, 0.6), (0.4, 1, 0.5), 30, -8), (0.38, (0.9, -4.4, 0.6), (0.4, 1, 0.5), 30, -8), (0.7, (0, -5.2, 3.8), (0, 1, 4.7), 40, 6), (1, (0, -4.0, 4.1), (0, 1, 4.75), 45, 0)])

def s16(n):
    setup(); m = me(); blank(m); k = kid(); Tag(k, val='5', col=GOLD, h=7.0, scale=1.2)
    pose_at(m, 0, at(1.2, 0.2), rot=0, armL=-R(70), armR=-R(70)); face(m, 0, 'shock'); face(m, int(n * 0.6), 'laugh')
    idle_at(m, int(n * 0.6), n, at(1.2, 0.2), 0, arms=-R(20))
    gait(k, 0, int(n * 0.65), at(-7, -0.6), at(-1.6, -0.6), run=True); cheer(k, int(n * 0.65), n, at(-1.6, -0.6), 0, 8); face(k, 0, 'shock'); face(k, int(n * 0.65), 'laugh')
    dog(at(-8, 0.4), 0, int(n * 0.55), at(0.4, 0.4)); sparkle((0.4, 0.2, 1.5), int(n * 0.6), GOLD, 14)
    camset(n, [(0, (-4.5, -6.5, 1.4), (-3, 0, 1.6), 30, -4), (1, (1.5, -5.0, 2.2), (-0.2, 0.2, 1.8), 30, 5)])

def s17(n):
    setup(); box((-1.8, 1.8, 1.3), (2.6, 1.8, 2.6), M((0.3, 0.3, 0.33), rough=0.4, metal=0.4), bevel=0.05)
    door = box((-1.8, 0.88, 1.3), (1.6, 0.06, 1.2), emat((1.0, 0.35, 0.05), 3.5), None)
    kf(door, 0, scl=(1, 1, 1)); kf(door, int(n * 0.6), scl=(1, 1, 1))
    m = me(); blank(m); face(m, 0, 'sad'); bk = baker(); Tag(bk, val='42', col=GOLD); face(bk, 0, 'shock'); face(bk, int(n * 0.65), 'laugh')
    for i in range(0, n + 1, 2):
        s = math.sin(i * 1.1)
        m.key(i, loc=at(-1.2, 0.0), rot=R(-40), armL=R(5), armR=(R(-90) + R(30) * s, 0, 0), legL=0, legR=0, head=(R(10), 0, 0), body=(R(8), 0, 0))
    box((0, -0.3, -0.95), (0.15, 0.15, 0.6), M((0.6, 0.6, 0.65), metal=0.8, rough=0.3), m.armR)
    flail(bk, 0, int(n * 0.6), at(2.2, 0.3), R(30), 6, 0.1); cheer(bk, int(n * 0.6), n, at(2.2, 0.3), R(30), 8)
    for f in (6, 14, 22): sparkle((-1.5, 0.7, 1.6), f, (1.0, 0.8, 0.2), 8, 0.9, 1.5, seed=f)
    sparkle((-1.8, 0.7, 2.0), int(n * 0.6), (0.4, 1.0, 0.4), 16, 1.6)
    camset(n, orbit((0, 0.5), 6.0, 5.0, -35, 35, 2.0, 3.0, 1.8, 30, (3, -3)))

def s18(n):
    setup(); m = me(); t = blank(m); face(m, 0, 'sad')
    for i in range(0, n + 1, 4):
        k = (i // 4) % 2
        m.key(i, loc=at(0, 0), rot=0, armL=(0, R(25 + 40 * min(1, i / 20)), 0) if False else R(4), armR=R(-4), legL=0, legR=0, head=(R(14 + 4 * k), 0, 0), body=(0, 0, 0))
    standing(n, 5, 18, (-5, 5), (2.0, 3.2), 0, 'smile', tag=True)
    camset(n, [(0, (0.4, -3.4, 3.3), (0, 0, 3.2), 45, 6), (0.45, (0, -4.5, 3.4), (0, 0, 3.6), 40, 0), (1, (0, -7.2, 3.8), (0, 0, 3.4), 32, -3)])

def bench(x, y):
    box((x, y + 0.5, 0.5), (2.8, 1.8, 0.95), M((0.5, 0.32, 0.15), rough=0.8))
    box((x, y + 1.4, 1.5), (2.8, 0.2, 1.4), M((0.45, 0.28, 0.12), rough=0.8))

def sit(m, n, x, y, head=(0, 0, 0), arms=-R(55)):
    for f in range(0, n + 1, 12):
        m.key(f, loc=at(x, y, 0.02), rot=0, armL=arms, armR=arms, legL=-R(88), legR=-R(88), head=head, body=(0, 0, 0))

def s19(n):
    setup(); bench(0, 0.6); m = me(); blank(m); sit(m, n, 0, 0.5, (R(8), 0, R(35))); face(m, 0, 'sad')
    c = npc(60); Tag(c, val='19'); wave(c, 0, n, at(-3.0, -2.0), R(55), 6); face(c, 0, 'shock')
    c2 = npc(61); gait(c2, 0, n, at(5, -1), at(-4, -1)); Tag(c2, val='33'); face(c2, 0, 'smile')
    camset(n, [(0, (-2.6, -7, 1.8), (0, 0.5, 2.3), 32, 4), (1, (1.2, -5.2, 2.4), (0, 0.5, 2.8), 32, -4)])

def s20(n):
    setup(); bench(0, 2.0); m = me(); blank(m); sit(m, n, 0, 1.9, (R(5), 0, R(35))); face(m, 0, 'sad'); sun_sweep(n, (25, 0, -70), (30, 0, 70), 4.5, 1.5)
    r = random.Random(20)
    for i in range(10):
        c = npc(70 + i); y = r.uniform(-1.8, 0.2); d = r.choice([-1, 1]); x0 = -9 * d; x1 = 9 * d
        gait(c, 0, n, at(x0, y), at(x1, y), run=True, arms=lambda s, j: (s * R(50), -s * R(50))); face(c, 0, 'laugh')
        t = Tag(c, val=str(r.randint(5, 30))); t.count(0, n, int(t.tl[0][1]), int(t.tl[0][1]) + 40, GOLD)
    camset(n, [(0, (-1.5, -8.5, 3.2), (0, 0.5, 2.4), 32, 0), (1, (1.5, -6.8, 2.6), (0, 0.8, 2.4), 32, 0)])

def s21(n):
    setup(night=True, lights=True); m = me(); blank(m); idle_at(m, 0, n, at(0, 0), 0); face(m, 0, 'smile'); face(m, int(n * 0.5), 'shock')
    for i, (ch, t) in enumerate(standing(n, 7, 21, (-5, 5), (-1.5, 3), 0, 'smile', tag=True, hi=60)):
        face(ch, int(n * 0.5), 'shock')
    lights_out(int(n * 0.5), 6)
    camset(n, [(0, (0, -8.6, 2.4), (0, 1, 2.6), 28, 3), (1, (0, -6.5, 9.0), (0, 0.5, 2.0), 32, -4)])

def dark_scene(): setup(night=True, lights=False)

def s22(n):
    dark_scene(); r = random.Random(22)
    for i in range(9):
        c = npc(80 + i); x = -3.6 + (i % 3) * 3.6 + r.uniform(-0.6, 0.6); y = -1 + (i // 3) * 2.6
        flail(c, 0, n, at(x, y), r.uniform(-0.5, 0.5), 5 + i % 3, 0.15); face(c, 0, 'shock')
        t = Tag(c, val=str(r.randint(30, 300)), col=RED); v0 = int(t.tl[0][1]); t.count(0, n, v0, 0, RED, every=2)
    camset(n, [(0, (-4, -8.5, 2.6), (0, 0, 2.8), 30, 4), (0.6, (3, -7.5, 2.8), (0, 0, 3), 30, -5), (1, (0, -5, 3.2), (0, 0, 3.4), 18, 0)], shake=0.1)

def s23(n):
    dark_scene(); r = random.Random(23)
    for i in range(9):
        c = npc(90 + i); x = r.uniform(-5, 5); y0 = r.uniform(2.5, 5); panic(c, 0, n, at(x, y0), at(x * 1.5, -7.5 + r.uniform(-0.5, 0.5))); face(c, 0, 'shock')
        t = Tag(c, val=str(r.randint(20, 90)), col=RED); t.count(0, n, int(t.tl[0][1]), 3, RED)
    camset(n, [(0, (0, -8.8, 0.9), (0, 0, 2.4), 26, 0), (1, (0, -8.8, 1.8), (0, 0, 2.4), 26, 6)], shake=0.15)

def s24(n):
    dark_scene(); mm = mayor(); face(mm, 0, 'shock'); t = Tag(mm, val='300', col=RED, scale=1.3); t.count(0, n, 300, 0, RED)
    for i in range(0, n + 1, 4):
        s = math.sin(i * 1.2)
        mm.key(i, loc=at(s * 0.12, 0), rot=0, armL=(R(-150), 0, 0), armR=(R(-150), 0, 0), legL=0, legR=0, head=(R(20), 0, 0), body=(R(12), 0, 0), cape=R(20 * s))
    camset(n, [(0, (-1.8, -6, 2.6), (0, 0, 3.4), 35, -10), (1, (1.2, -4.0, 3.4), (0, 0, 3.8), 35, 8)], shake=0.05)

def s25(n):
    dark_scene(); b = baker(); face(b, 0, 'sad'); t = Tag(b, val='42', col=RED, scale=1.3); t.count(0, n, 42, 0, RED)
    for i in range(0, n + 1, 4):
        s = math.sin(i * 1.0)
        b.key(i, loc=at(0, 0), rot=0, armL=(0, R(50), 0) if False else R(-60), armR=R(-60), legL=0, legR=0, head=(R(25), 0, R(10) * s), body=(R(10), 0, 0))
    camset(n, [(0, (1.8, -6, 2.4), (0, 0, 3.2), 35, 10), (1, (-1.0, -4.0, 3.2), (0, 0, 3.6), 35, -8)], shake=0.05)

def s26(n):
    dark_scene(); m = me(); blank(m); idle_at(m, 0, n, at(0, 0), 0, head=(0, 0, R(30))); face(m, 0, 'shock'); r = random.Random(26)
    for i in range(7):
        c = npc(100 + i); a = i * 0.9; panic(c, 0, n, at(4 * math.sin(a), 4 * math.cos(a) * 0.9), at(-4 * math.sin(a + 0.8), -4 * math.cos(a + 0.8) * 0.9)); face(c, 0, 'shock')
        t = Tag(c, val=str(r.randint(10, 80)), col=RED); t.count(0, n, int(t.tl[0][1]), 0, RED)
    camset(n, orbit((0, 0), 7.8, 7.0, 0, 200, 2.4, 3.6, 2.6, 30, (4, -4), 8))

def s27(n):
    dark_scene(); m = me(); blank(m); gait(m, 0, n, at(-4.5, -1.2), at(3.0, 0.2), run=True); face(m, 0, 'shock')
    r = random.Random(27)
    for i in range(6):
        c = npc(110 + i); y = r.uniform(-2, 2); d = r.choice([-1, 1]); panic(c, 0, n, at(-d * 6, y), at(d * 6, y + 1)); face(c, 0, 'shock'); t = Tag(c, val=str(r.randint(10, 80)), col=RED); t.count(0, n, int(t.tl[0][1]), 0, RED)
    o = oldman(); idle_at(o, 0, n, at(4.6, 0.8), 0); Tag(o, val='1', col=GOLD); warm_light((4.6, 0, 3), 300, size=1.5)
    camset(n, [(0, (-7.5, -4.5, 2.4), (-3, 0, 2.6), 30, 5), (1, (0.5, -5.8, 2.2), (3.8, 0.4, 2.6), 30, -4)], shake=0.08)

def s28(n):
    dark_scene(); o = oldman(); idle_at(o, 0, n, at(0, 0), 0); face(o, 0, 'smile'); t = Tag(o, val='1', col=GOLD, scale=1.2)
    warm_light((0, -1.5, 3.2), 550, size=1.2); warm_light((0, 0.8, 4.5), 250, size=1.0)
    r = random.Random(28)
    for i in range(7):
        c = npc(120 + i); flail(c, 0, n, at(r.uniform(-5, 5), r.uniform(2.5, 5.5)), 3.1, 5 + i % 3, 0.2); face(c, 0, 'shock'); t2 = Tag(c, val=str(r.randint(10, 80)), col=RED); t2.count(0, n, int(t2.tl[0][1]), 0, RED)
    camset(n, [(0, (0, -7.0, 0.8), (0, 0, 3.0), 32, 0), (1, (0, -4.4, 1.3), (0, 0, 3.2), 32, 0)])

def two_shot(n, mood_me, mood_o, lights=True):
    dark_scene(); m = me(); blank(m); o = oldman(); Tag(o, val='1', col=GOLD)
    idle_at(m, 0, n, at(-1.5, 0.3), R(40)); idle_at(o, 0, n, at(1.5, 0.3), R(-40)); face(m, 0, mood_me); face(o, 0, mood_o)
    warm_light((0, -2.0, 3.8), 500, size=1.5); return m, o

def s29(n):
    m, o = two_shot(n, 'shock', 'smile')
    camset(n, orbit((0, 0.3), 7.0, 5.6, -35, 15, 2.2, 3.0, 2.2, 32, (-4, 3)))

def s30(n):
    dark_scene(); o = oldman(); face(o, 0, 'smile'); t = Tag(o, val='1', col=GOLD, scale=1.2); t.pop(14, 1.3); t.pop(40, 1.3)
    for i in range(0, n + 1, 6):
        s = math.sin(i * 0.5)
        o.key(i, loc=at(0, 0), rot=0, armL=R(5), armR=(R(-55) + R(15) * s, 0, 0), legL=0, legR=0, head=(R(-5), 0, R(6) * s), body=(0, 0, 0))
    warm_light((0, -2.2, 3.4), 650, size=1.5)
    camset(n, [(0, (-0.8, -5.5, 3.0), (0, 0, 3.0), 40, -4), (1, (0.6, -3.8, 3.2), (0, 0, 3.3), 42, 3)])

def s31(n):
    dark_scene(); o = oldman(); face(o, 0, 'smile'); t = Tag(o, val='1', col=GOLD, scale=1.2)
    for i in range(0, n + 1, 2):
        u = min(1, i / (n * 0.6))
        o.key(i, loc=at(0, 0), rot=0, armL=R(5), armR=(R(-4) - R(166) * u * u * (3 - 2 * u), 0, 0), legL=0, legR=0, head=(R(-6) * u, 0, 0), body=(0, 0, 0))
    wl = warm_light((0.8, -1.2, 5.0), 0, size=1.0); wl.data.energy = 0; wl.data.keyframe_insert('energy', frame=int(n * 0.5)); wl.data.energy = 900; wl.data.keyframe_insert('energy', frame=int(n * 0.75))
    warm_light((0, -2.2, 2.2), 400, size=1.5)
    sparkle((0.75, -0.9, 3.8), int(n * 0.65), GOLD, 16, 1.2, 2.5)
    camset(n, [(0, (0, -4.6, 0.5), (0, 0, 0.8), 28, 0), (0.7, (0, -4.6, 0.7), (0.3, 0, 4.6), 28, 4), (1, (0, -4.6, 0.8), (0.4, 0, 5.2), 26, 6)])

def s32(n):
    dark_scene(); m = me(); t = blank(m); idle_at(m, 0, n, at(0, 0), 0); face(m, 0, 'shock'); face(m, int(n * 0.5), 'smile'); t.s = 1.0
    f = int(n * 0.4); t.set(f - 4, '', GOLD); t.set(f, '0', GOLD); t.pop(f, 1.7); sparkle((0, 0, 4.8), f, GOLD, 20, 1.8, 2.5); warm_light((0, -2, 4), 350, size=1.0)
    camset(n, [(0, (0, -6.5, 2.8), (0, 0, 3.4), 34, 6), (1, (0, -3.4, 4.1), (0, 0, 4.7), 40, -3)])

def s33(n):
    dark_scene(); m = me(); t = Tag(m, val='0', col=GOLD, scale=1.2); idle_at(m, 0, n, at(0, 0), 0); face(m, 0, 'shock'); face(m, int(n * 0.5), 'laugh')
    for f in range(0, int(n * 0.45), 4): t.set(f, '0' if (f // 4) % 2 == 0 else '', RED if (f // 4) % 2 else GOLD)
    t.count(int(n * 0.5), n, 1, 48, GOLD); t.pop(int(n * 0.5), 1.5)
    camset(n, [(0, (0.4, -4.2, 4.2), (0, 0, 4.75), 50, 5), (1, (0, -3.0, 4.6), (0, 0, 4.75), 55, -5)], shake=0.12)

def ring(n, k, r, seed=0, tag=True, rot_in=True, back=False):
    out = []
    for i in range(k):
        a = 2 * math.pi * i / k + seed; c = npc(130 + i + int(seed * 10))
        x, y = r * math.sin(a), (abs(r * math.cos(a)) * 0.8 + 0.6 if back else r * math.cos(a) * 0.8 + 0.5)
        rot = facing_rot((x, y), (0, 0)) if rot_in else 0
        idle_at(c, 0, n, at(x, y), rot); face(c, 0, 'smile'); t = Tag(c, val=str(5 + (i * 17) % 90), col=GOLD) if tag else None
        out.append((c, t, (x, y)))
    return out

def facing_rot(a, b): return math.atan2(b[0] - a[0], -(b[1] - a[1]))

def s34(n):
    dark_scene(); m = me(); t = Tag(m, val='1', col=GOLD, scale=1.3); idle_at(m, 0, n, at(0, 0), 0); face(m, 0, 'laugh')
    t.count(0, n, 1, 999, GOLD); t.set(n - 2, '999+', GOLD)
    warm_light((0, -2.5, 4.5), 500, size=1.5)
    for i, (c, tg, p) in enumerate(ring(n, 9, 4.2, 0.3)):
        orb((p[0], p[1], 3.0), (0, 0, 4.3), 4 + i * 3, 4 + i * 3 + 16)
        orb((p[0], p[1], 3.0), (0, 0, 4.3), 22 + i * 3, 22 + i * 3 + 16, size=0.22)
    camset(n, orbit((0, 0), 6.8, 5.4, -50, 50, 2.6, 3.4, 3.2, 32, (-4, 4)))

def s35(n):
    dark_scene(); m = me(); t = Tag(m, val='999+', col=GOLD, scale=1.3); idle_at(m, 0, n, at(0, 0), 0); face(m, 0, 'laugh')
    warm_light((0, -2.5, 4.5), 700, size=1.5)
    for i, (c, tg, p) in enumerate(ring(n, 12, 4.8, 0.1)):
        orb((p[0], p[1], 3.0), (0, 0, 4.3), 2 + i * 2, 2 + i * 2 + 14, arc=2.8)
        cheer(c, 0, n, at(p[0], p[1]), facing_rot(p, (0, 0)), 8 + i % 4)
    camset(n, [(0, (0, -5, 0.8), (0, 0, 3.6), 26, 0), (1, (0, -8.6, 9.5), (0, 0, 2.6), 30, 8)], shake=0.05)

def s36(n):
    setup(night=True, lights=True); m = me(); t = Tag(m, val='999+', col=GOLD, scale=1.3); idle_at(m, 0, n, at(0, 0), 0); face(m, 0, 'laugh')
    for i, (c, tg, p) in enumerate(ring(n, 10, 4.5, 0.5, back=True)): face(c, 0, 'laugh')
    camset(n, orbit((0, 0), 4.0, 8.2, 20, -40, 1.6, 6.5, 2.8, 32, (3, -3)))

def s37(n):
    setup(night=True, lights=True); m = me(); t = Tag(m, val='999+', col=GOLD, scale=1.35); face(m, 0, 'laugh')
    o = oldman(); Tag(o, val='1', col=GOLD); face(o, 0, 'smile')
    idle_at(m, 0, n, at(-1.0, 0), R(-15)); pose_at(o, 0, at(1.2, 0.1), rot=R(25), armR=(R(-70), 0, 0))
    for i in range(0, n + 1, 12): pose_at(o, i, at(1.2, 0.1), rot=R(25), armR=(R(-70) + R(4 * ((i // 12) % 2)), 0, 0))
    sparkle((-1.0, 0, 4.8), 8, GOLD, 18, 2.0, 2.5)
    camset(n, [(0, (-0.6, -6.5, 2.6), (0, 0, 3.4), 36, -3), (1, (-0.1, -4.2, 3.0), (-0.1, 0, 3.7), 36, 3)])

def s38(n):
    setup(night=True, lights=True); m = me(); t = Tag(m, val='999+', col=GOLD, scale=1.35); face(m, 0, 'laugh'); wave(m, 0, n, at(0, 0), 0, 8)
    r = random.Random(38)
    for i, (c, tg, p) in enumerate(ring(n, 16, 4.6, 0.2, back=True)):
        wave(c, 0, n, at(p[0], p[1]), facing_rot(p, (0, 0)) * 0.3, 8 + i % 3); face(c, 0, 'laugh')
    camset(n, [(0, (0, -6.0, 1.8), (0, 0, 3.4), 32, 0), (1, (0, -8.8, 12.0), (0, 0, 2.0), 32, 0)])

BUILD = [None] + [globals()[f's{i}'] for i in range(1, NS + 1)]

def run(shot, preview=False):
    clear(); n = nframes(shot - 1); BUILD[shot](n)
    sc = bpy.context.scene; sc.frame_start = 0; sc.frame_end = n
    if not preview:
        sc.cycles.samples = int(os.environ.get('SPP', 2)); sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 0
        sc.cycles.adaptive_threshold = 0.05; sc.cycles.use_denoising = True
    if preview:
        sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.cycles.samples = 4
        os.makedirs(PREV, exist_ok=True)
        for tag_, u in (('a', 0.3), ('b', 0.8)):
            f = int(n * u) // 2 * 2; apply_events(f); sc.frame_set(f)
            sc.render.filepath = f'{PREV}/shot{shot:02d}{tag_}.jpg'; bpy.ops.render.render(write_still=True)
        return
    os.makedirs(OUT, exist_ok=True)
    for f in range(0, n, 2):
        out = f'{OUT}/shot{shot:02d}_{f:04d}.jpg'
        if os.path.exists(out): continue
        apply_events(f); sc.frame_set(f); sc.render.filepath = out; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    mode = sys.argv[1]; shots = [int(a) for a in sys.argv[2:]] or list(range(1, NS + 1))
    for s in shots:
        try: run(s, mode == 'preview')
        except Exception as e:
            import traceback; print('FAIL shot', s); traceback.print_exc()

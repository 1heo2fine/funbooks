"""Superpower battery story. python3 scene4.py preview|render [shots]   (renders EVERY frame = 30 fps)"""
import sys, os
sys.path.insert(0, '/home/user/funbooks/shorts3'); sys.path.insert(0, '/home/user/funbooks/shorts2')
import lib3                      # Roblox-style avatars
from lib3 import sph, lt
from lib2 import *
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/frames'; PREV = H + '/preview'
K = 1.1
ST = [0.0, 0.95, 2.2, 4.0, 5.9, 7.5, 10.2, 12.2, 15.3, 17.9, 18.9, 20.1, 21.2, 22.8, 26.0, 27.0, 28.9, 30.5, 32.3, 34.2, 36.5, 38.7, 40.0, 42.7, 43.75, 45.0, 46.8, 49.3, 50.8, 52.5, 54.3, 55.7, 57.4, 60.0, 61.0, 62.7, 64.2, 65.3, 67.1, 68.0, 69.5, 71.1]
TIMES = [0.0] + [t / K - 0.1 for t in ST[1:]] + [74.11 / K]
NS = len(ST)
def nframes(i):
    n = round((TIMES[i + 1] - TIMES[i]) * 30); return n + (n % 2)

ORANGE, PURPLE, CYAN, GREEN, PINK = (1.0, 0.5, 0.05), (0.7, 0.2, 1.0), (0.1, 0.8, 1.0), (0.2, 1.0, 0.3), (1.0, 0.3, 0.6)
at = lambda x, y, z=0: (x, y, z)

# ---------------------------------------------------------------- FX / props
def Ring(ch, col, off=None, on=None, size=1.0, energy=170):
    r = empty((0, 0, 0)); c = r.constraints.new('COPY_LOCATION'); c.target = ch.root
    sph((0, 0, 0.05), 1.0 * size, emat(col, 2.4), r, (1, 1, 0.03))
    sph((0, 0, 0.06), 0.6 * size, emat(lt(col, 1.3), 3.0), r, (1, 1, 0.03))
    L = light('POINT', (0, 0, 1.8), energy, col, size=0.8); L.parent = r
    s1 = (1, 1, 1); s0 = (0.001, 0.001, 0.001)
    if on is not None:
        kf(r, 0, scl=s0); kf(r, max(1, on - 2), scl=s0); kf(r, on + 2, scl=(1.4,) * 3); kf(r, on + 8, scl=s1)
        L.data.energy = 0; L.data.keyframe_insert('energy', frame=max(1, on - 2)); L.data.energy = energy * 3; L.data.keyframe_insert('energy', frame=on + 2)
        L.data.energy = energy; L.data.keyframe_insert('energy', frame=on + 8)
    if off is not None:
        kf(r, max(0, off - 4), scl=s1); kf(r, off, scl=(1.5,) * 3); kf(r, off + 4, scl=s0)
        L.data.energy = energy; L.data.keyframe_insert('energy', frame=max(0, off - 4)); L.data.energy = energy * 4; L.data.keyframe_insert('energy', frame=off)
        L.data.energy = 0; L.data.keyframe_insert('energy', frame=off + 4)
    return r

def car(loc, col=(0.85, 0.15, 0.15), rot=0.0):
    r = empty(loc); r.rotation_euler = (0, 0, rot)
    box((0, 0, 0.75), (3.6, 1.7, 0.8), M(col, rough=0.35, metal=0.3), r, bevel=0.15)
    box((-0.1, 0, 1.45), (1.9, 1.55, 0.7), M(lt(col, 1.2), rough=0.35), r, bevel=0.15)
    box((-0.1, 0, 1.47), (1.95, 1.58, 0.45), M((0.5, 0.75, 0.95), rough=0.1), r, bevel=0.1)
    for x in (-1.2, 1.2):
        for y in (-0.85, 0.85): box((x, y, 0.4), (0.8, 0.3, 0.8), M((0.05, 0.05, 0.06), rough=0.9), r, bevel=0.2)
    box((1.82, 0.5, 0.8), (0.05, 0.3, 0.2), emat((1, 1, 0.7), 3), r); box((1.82, -0.5, 0.8), (0.05, 0.3, 0.2), emat((1, 1, 0.7), 3), r)
    return r

def chair(loc):
    r = empty(loc); m = M((0.6, 0.38, 0.18), rough=0.8)
    box((0, 0, 0.9), (0.9, 0.9, 0.12), m, r, bevel=0.03); box((0, 0.4, 1.5), (0.9, 0.1, 1.2), m, r, bevel=0.03)
    for x in (-0.38, 0.38):
        for y in (-0.38, 0.38): box((x, y, 0.45), (0.1, 0.1, 0.9), m, r)
    return r

def bubble(at_, text, f0, f1, col=(1, 1, 1)):
    r = empty(at_); sph((0, 0, 0), 0.55, M((0.98, 0.98, 1.0), rough=0.4), r, (1.7, 0.3, 0.9))
    text3d(text, (0, -0.2, 0), 0.34, (0.1, 0.1, 0.2), 1.2).parent = r
    sph((-0.7, 0, -0.75), 0.13, M((0.98, 0.98, 1), rough=0.4), r); sph((-0.55, 0, -0.55), 0.2, M((0.98, 0.98, 1), rough=0.4), r)
    kf(r, 0, scl=(0.001,) * 3); kf(r, f0, scl=(0.001,) * 3); kf(r, f0 + 5, scl=(1.2,) * 3); kf(r, f0 + 8, scl=(1,) * 3)
    if f1: kf(r, f1, scl=(1,) * 3); kf(r, f1 + 3, scl=(1.4,) * 3); kf(r, f1 + 6, scl=(0.001,) * 3)
    return r

def streaks(y, z, x0, x1, f0, f1, k=7, seed=1):
    r = random.Random(seed)
    for i in range(k):
        o = box((x0, y + r.uniform(-0.5, 0.5), z + r.uniform(-1, 1.2)), (1.6, 0.04, 0.05), emat((1, 1, 1), 2.5), None)
        kf(o, f0, loc=(x0, y + r.uniform(-.5, .5), z + r.uniform(-1, 1.2)))
        kf(o, f1, loc=(x1, o.location[1], o.location[2]))

def battery(loc, f0=0):
    r = empty(loc); box((0, 0, 0), (0.9, 0.5, 1.5), emat(GREEN, 2.0), r, bevel=0.1); box((0, 0, 0.9), (0.35, 0.3, 0.2), emat((0.9, 1, 0.9), 2.5), r, bevel=0.03)
    for k in range(3): box((0, -0.27, -0.45 + k * 0.45), (0.7, 0.02, 0.28), emat((0.95, 1, 0.6), 3.0), r)
    for f in range(0, 400, 12): kf(r, f, loc=(loc[0], loc[1], loc[2] + 0.15 * math.sin(f * 0.15)), rot=(0, 0, 0.3 * math.sin(f * 0.1)))
    return r

def house(x, y, door_open_at=None, door_close_at=None):
    box((x, y, 2.5), (7, 5, 5), M((0.9, 0.82, 0.65), rough=0.85)); box((x, y, 5.4), (7.8, 5.8, 0.9), M((0.55, 0.2, 0.15)))
    piv = empty((x - 0.8, y - 2.52, 0)); d = box((0.8, 0, 1.3), (1.6, 0.14, 2.6), M((0.4, 0.22, 0.1)), piv)
    for f, a in ((0, 0), ):
        pass
    if door_open_at is not None: kf(piv, 0, rot=(0, 0, 0)); kf(piv, door_open_at, rot=(0, 0, 0)); kf(piv, door_open_at + 10, rot=(0, 0, R(-100)))
    if door_close_at is not None: kf(piv, 0, rot=(0, 0, R(-100))); kf(piv, door_close_at, rot=(0, 0, R(-100))); kf(piv, door_close_at + 6, rot=(0, 0, 0))
    for wx in (-2.3, 2.5): box((x + wx, y - 2.52, 3), (1.4, 0.1, 1.2), emat((1, 0.85, 0.5), 1.0))
    return piv

def townhall(x, y):
    box((x, y, 3), (10, 4, 6), M((0.85, 0.85, 0.8), rough=0.85)); box((x, y, 6.3), (11, 4.8, 0.8), M((0.5, 0.5, 0.55)))
    for cx in (-3.5, -1.2, 1.2, 3.5): box((x + cx, y - 2.3, 2.6), (0.6, 0.6, 5.2), M((0.95, 0.95, 0.92)), bevel=0.05)
    text3d('TOWN HALL', (x, y - 2.45, 5.5), 0.7, (0.2, 0.2, 0.3), 0.3)

def sky_ground(): pass

def npcs(n, ids, xs, y, rot=0.0, mood='smile', rings=None, ys=None):
    out = []
    for k, (i, x) in enumerate(zip(ids, xs)):
        c = npc(i); idle_at(c, k % 5, n, at(x, y if ys is None else ys[k]), rot); face(c, 0, mood)
        if rings: Ring(c, rings[k % len(rings)])
        out.append(c)
    return out

def fly(c, n, a, b, z0=3.5, z1=5.0):
    dx = b[0] - a[0]; th = math.atan2(dx, 0)
    for i in range(0, n + 1, 2):
        t = i / n
        c.key(i, loc=(lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(z0, z1, t) + math.sin(i * 0.3) * 0.2), rot=th, armL=(R(-170), 0, 0), armR=(R(-170), 0, 0), legL=R(8), legR=-R(8), body=(R(80), 0, 0), head=(R(-60), 0, 0))

def strain(ch, n, at_, rot=0.0, arms=(R(-100), R(-100)), amp=0.06):
    for i in range(0, n + 1, 2):
        s = math.sin(i * 1.6)
        ch.key(i, loc=(at_[0] + s * amp, at_[1], at_[2]), rot=rot, armL=arms[0] + s * 0.1, armR=arms[1] - s * 0.1, legL=0, legR=0, head=(R(15), 0, R(6) * s), body=(R(14), 0, 0))

def orbs_to(srcs, dst, f0, step=3, dur=14, col=GOLD, rep=1):
    for r_ in range(rep):
        for i, s in enumerate(srcs): orb((s[0], s[1], 2.2), (dst[0], dst[1], 2.4), f0 + i * step + r_ * 9, f0 + i * step + r_ * 9 + dur, col, 0.26, 1.6)

def orbs_from(src, dsts, f0, step=3, dur=14, col=GOLD):
    for i, d in enumerate(dsts): orb((src[0], src[1], 2.4), (d[0], d[1], 2.4), f0 + i * step, f0 + i * step + dur, col, 0.26, 1.6)

def glow_me(m, f0, strength=300, col=(1.0, 0.8, 0.2)):
    L = light('POINT', (0, 0, 2.0), 0, col, size=1.0); L.parent = m.root
    L.data.energy = 0; L.data.keyframe_insert('energy', frame=0); L.data.keyframe_insert('energy', frame=f0); L.data.energy = strength; L.data.keyframe_insert('energy', frame=f0 + 14)
    return L

# ---------------------------------------------------------------- shots
def s1(n):   # HOOK: baker lifts a car
    setup(); b = baker(); face(b, 0, 'laugh'); Ring(b, ORANGE, size=1.3, energy=90)
    for i in range(0, n + 1, 2): b.key(i, loc=at(0, 0, 0), rot=0, armL=(0, R(165), 0), armR=R(10), legL=0, legR=0, head=(R(-14), 0, 0), body=(0, 0, 0))
    c = car((-0.9, 0.0, 4.1), rot=R(20)); kf(c, 0, loc=(-0.9, 0, 3.4), rot=(R(14), 0, R(20))); kf(c, n, loc=(-0.9, 0, 4.3), rot=(R(-10), 0, R(25)))
    sparkle((0, -1.4, 2.4), 4, ORANGE, 10, 2.2)
    camset(n, [(0, (0.2, -3.8, 0.35), (-0.5, 0, 3.0), 22, 8), (1, (1.5, -8.5, 2.2), (-0.5, 0, 3.3), 30, -2)], shake=0.05)

def s2(n):   # kids zoom past car
    setup(); car((0, 1.6, 0), (0.2, 0.4, 0.9)); c = empty((0, 1.6, 0))
    for i, d in enumerate((-1,)):
        pass
    cr = car((-6, 1.8, 0), (0.2, 0.4, 0.9))
    kf(cr, 0, loc=(-6, 1.8, 0)); kf(cr, n, loc=(5, 1.8, 0))
    for i, y in enumerate((-0.8, 0.4)):
        k = kid(); face(k, 0, 'laugh'); Ring(k, CYAN, size=0.8, energy=150); gait(k, 0, n, at(-8 + i * 1.2, y), at(11 + i, y), run=True); k.root.scale = (0.85, 0.85, 0.85)
    streaks(-0.2, 1.4, -4, 9, 0, n, 9, 2)
    camset(n, [(0, (-3.5, -6.5, 1.5), (0, 0.5, 1.4), 26, -6), (1, (3.5, -6.0, 1.7), (1, 0.5, 1.4), 26, 5)])

def s3(n):   # mayor reads minds
    setup(); m = mayor(); face(m, 0, 'smile'); Ring(m, PURPLE, size=1.3, energy=300)
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=0, armL=R(5), armR=(R(-135), 0, 0), legL=0, legR=0, head=(R(8), 0, 0), body=(0, 0, 0), cape=R(15 * math.sin(i * 0.3)))
    for k, (x, w) in enumerate(((-2.6, 'pizza?'), (2.8, 'cake!'), (0.2, 'nap...'))):
        c = npc(7 + k); idle_at(c, 0, n, at(x, 1.8 + k * 0.4), 0); bubble((x, 1.0, 4.6 + k * 0.1), w, 4 + k * 5, 0)
    sparkle((0, -0.5, 3.4), 3, PURPLE, 14, 1.6)
    camset(n, orbit((0, 0.4), 6.8, 5.0, -50, 30, 2.4, 3.2, 2.4, 30, (6, -4)))

def s4(n):   # except me
    setup(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(12), 0, 0))
    npcs(n, (3, 8, 12), (-4.5, 4.5, 0), 3.0, 0, 'laugh', (ORANGE, PURPLE, CYAN), ys=(2.4, 2.8, 4.4))
    camset(n, [(0, (0, -8, 2.4), (0, 0, 2.2), 32, 6), (1, (0, -3.6, 2.6), (0, 0, 2.5), 34, -3)])

def s5(n):   # mine never came
    setup(); m = me(); face(m, 0, 'sad')
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=R(-25), armL=R(5), armR=(R(-95), R(10), 0), legL=0, legR=0, head=(R(32), 0, 0), body=(R(6), 0, 0))
    sparkle((0.15, -1.35, 2.3), int(n * 0.4), (0.5, 0.5, 0.55), 8, 0.4, 0.6)
    camset(n, [(0, (-1.8, -4.8, 2.6), (0, -0.4, 2.2), 36, -6), (1, (-0.3, -2.6, 2.5), (0.1, -1.0, 2.3), 42, 4)])

def s6(n):   # baker lifts car hero
    setup(); b = baker(); face(b, 0, 'laugh'); Ring(b, ORANGE, size=1.3, energy=300)
    for i in range(0, n + 1, 2): b.key(i, loc=at(0, 0), rot=0, armL=(0, R(165), 0), armR=R(8), legL=0, legR=0, head=(R(-14), 0, 0), body=(0, 0, 0))
    car((-0.9, 0, 4.2), rot=R(20)); sparkle((0, -1, 2), 6, ORANGE, 16, 2.0)
    for i, c in enumerate([npc(20), npc(21)]): cheer(c, 0, n, at(-3.6 + i * 7.2, 1.2), 0, 8); face(c, 0, 'laugh')
    camset(n, orbit((0, 0), 6.0, 5.0, -40, 35, 0.6, 1.4, 3.0, 28, (-6, 6)))

def s7(n):   # mayor reads minds crowd
    setup(); m = mayor(); face(m, 0, 'smile'); Ring(m, PURPLE, size=1.2, energy=280)
    pose_at(m, 0, at(0, -0.5), armR=(R(-135), 0, 0)); idle_at(m, 0, n, at(0, -0.5), 0, arms=0)
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, -0.5), rot=0, armL=R(5), armR=(R(-135), 0, 0), legL=0, legR=0, head=(R(8), 0, 0), body=(0, 0, 0), cape=R(10))
    for k, (x, w) in enumerate(((-3.2, 'homework'), (3.2, 'lunch?'), (0, 'dog'))):
        c = npc(30 + k); idle_at(c, 0, n, at(x, 2.2 + 0.8 * (k == 2)), 0); bubble((x, 1.4, 4.7), w, 3 + 4 * k, 0)
    camset(n, orbit((0, 0.5), 7.0, 5.8, 40, -35, 2.0, 3.4, 2.6, 30, (-5, 5)))

def s8(n):   # kids outrun car
    setup(); cr = car((-5, 1.4, 0), (0.2, 0.4, 0.9)); kf(cr, 0, loc=(-5, 1.4, 0)); kf(cr, n, loc=(2.5, 1.4, 0))
    for i, y in enumerate((-1.2, 0.2, -0.2)):
        k = kid() if i == 0 else npc(40 + i); face(k, 0, 'laugh'); Ring(k, CYAN, size=0.9, energy=150); gait(k, 0, n, at(-6 + i * 0.9, y), at(10 + i, y), run=True, ang=R(90))
        if i == 0: k.root.scale = (0.9,) * 3
    streaks(-0.4, 1.5, -3, 8, 0, n, 10, 3)
    camset(n, [(0, (-1.0, -5.6, 1.7), (1, 0.2, 1.5), 28, -4), (1, (6.0, -5.6, 1.9), (8, 0.2, 1.5), 28, 6)])

def s9(n):   # only one with no power
    setup(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(14), 0, 0))
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN)
    for k in range(5):
        a = k * 1.26 + 0.2; c = npc(50 + k); x, y = 4.2 * math.sin(a), 3.6 * abs(math.cos(a)) + 1.2
        for f in range(0, n + 1, 12): c.key(f, loc=at(x, y), rot=0, armL=R(4), armR=R(-4), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
        Ring(c, cols[k], size=1.0, energy=200); face(c, 0, 'laugh')
    camset(n, [(0, (0, -4.6, 1.6), (0, 0, 2.3), 28, 0), (1, (0, -8.8, 8.6), (0, 0.8, 1.6), 30, 5)])

def s10(n):  # no flight
    setup(); m = me(); face(m, 0, 'sad'); idle_at(m, 0, n, at(0, 0), 0, head=(R(-24), 0, 0))
    c = npc(60); face(c, 0, 'laugh'); fly(c, n, (-7, 0.5), (7, 0.5), 5.0, 6.5); Ring(c, CYAN, size=0.001, energy=250)
    sparkle((-3, 0, 5.2), 2, CYAN, 12, 1.2); sparkle((0, 0, 5.8), 14, CYAN, 12, 1.2, seed=3)
    camset(n, [(0, (-1.5, -5.2, 0.5), (-1, 0.5, 4.2), 26, 5), (1, (1.5, -5.2, 0.5), (2.5, 0.5, 4.8), 26, -5)])

def s11(n):  # no strength
    setup(); m = me(); face(m, 0, 'angry'); cr = box((0.0, -0.9, 0.9), (1.5, 1.2, 1.8), M((0.55, 0.36, 0.16), rough=0.8), None, bevel=0.06)
    strain(m, n, at(0, 0.6), 0, (R(-60), R(-60)), 0.07)
    k = kid(); face(k, 0, 'laugh'); pose_at(k, 0, at(3.0, 0.4), armL=R(5), armR=(0, -R(160), 0)); Ring(k, CYAN, size=0.8)
    camset(n, [(0, (-2.6, -5.6, 1.6), (0.5, 0, 1.7), 30, -5), (1, (1.0, -4.4, 1.9), (0.5, 0, 1.8), 32, 4)])

def s12(n):  # nothing
    setup(); m = me(); face(m, 0, 'sad')
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=R(-15), armL=R(5), armR=(R(-90), 0, 0), legL=0, legR=0, head=(R(30), 0, 0), body=(R(4), 0, 0))
    camset(n, [(0, (-1.0, -3.8, 2.6), (0, -0.3, 2.3), 44, 4), (1, (-0.2, -2.4, 2.5), (0.2, -0.9, 2.3), 50, -3)])

def s13(n):  # so I just watched
    setup(); m = me(); face(m, 0, 'sad'); box((0, 0.3, 0.4), (3.2, 1.0, 0.8), M((0.5, 0.32, 0.15), rough=0.8))
    for f in range(0, n + 1, 12): m.key(f, loc=at(0, 0.1, 0.8), rot=0, armL=R(8), armR=R(-8), legL=-R(80), legR=-R(80), head=(R(8), 0, R(30 * math.sin(f * 0.1))), body=(0, 0, 0))
    c = npc(70); face(c, 0, 'laugh'); fly(c, n, (-7, -2.0), (6, -2.0), 4.0, 4.5); Ring(c, GREEN, size=0.001)
    k = npc(71); gait(k, 0, n, at(6, -3), at(-6, -3), run=True); Ring(k, CYAN, size=0.9); face(k, 0, 'laugh')
    camset(n, [(-0.0, (-3.4, -7.2, 1.6), (0, 0.3, 1.9), 30, 3), (1, (0.5, -5.6, 1.6), (0, 0.3, 2.0), 30, -3)])

def s14(n):  # for years
    setup(); m = me(); face(m, 0, 'sad'); box((0, 0.3, 0.4), (3.2, 1.0, 0.8), M((0.5, 0.32, 0.15), rough=0.8)); sun_sweep(n, (25, 0, -70), (32, 0, 70), 4.5, 1.2)
    for f in range(0, n + 1, 12): m.key(f, loc=at(0, 0.1, 0.8), rot=0, armL=R(8), armR=R(-8), legL=-R(80), legR=-R(80), head=(R(8), 0, R(40 * math.sin(f * 0.12))), body=(0, 0, 0))
    r = random.Random(14)
    for i in range(5):
        c = npc(80 + i); d = r.choice([-1, 1]); y = r.uniform(-3.6, -1.6)
        if i % 2: face(c, 0, 'laugh'); fly(c, n, (-9 * d, y), (9 * d, y), 3.2, 4.2); Ring(c, (PINK, GREEN, CYAN)[i % 3], size=0.001)
        else: gait(c, 0, n, at(-9 * d, y), at(9 * d, y), run=True); Ring(c, (ORANGE, PURPLE)[i % 2], size=0.9); face(c, 0, 'laugh')
    camset(n, [(0, (0, -8.0, 2.6), (0, 0, 1.8), 30, 0), (1, (0, -5.8, 2.0), (0, 0, 1.8), 30, 0)])

def s15(n):  # then one day, baker approaches
    setup(); m = me(); face(m, 0, 'shock'); idle_at(m, 0, n, at(0.8, 0.5), R(-40)); b = baker(); face(b, 0, 'smile'); Ring(b, ORANGE)
    gait(b, 0, n, at(-6, 0.0), at(-1.2, 0.3), arms=lambda s, i: (R(-20), -R(140) + R(25) * s * 0 + R(10) * math.sin(i * 0.5)))
    camset(n, [(0, (-1.5, -6.6, 1.5), (-1.5, 0, 2.2), 30, -4), (1, (0.2, -5.0, 2.2), (-0.2, 0.3, 2.4), 32, 3)])

def s16(n):  # shoulder grab, power drains
    setup(); m = me(); face(m, 0, 'shock'); idle_at(m, 0, n, at(1.0, 0.3), R(-35)); b = baker(); face(b, 0, 'smile'); face(b, int(n * 0.55), 'shock')
    for i in range(0, n + 1, 2):
        u = min(1, i / (n * 0.4))
        b.key(i, loc=at(-0.9, 0.3), rot=R(45), armL=R(5), armR=(R(-70) * u, 0, 0) if True else 0, legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
    f = int(n * 0.5); Ring(b, ORANGE, off=f, size=1.1, energy=250); sparkle((-0.9, 0.3, 2.0), f, ORANGE, 18, 1.5)
    orbs_to([(-0.9, 0.3)] * 6, (1.0, 0.3), f, 2, 12, ORANGE); glow_me(m, f, 160)
    camset(n, [(0, (-0.3, -5.8, 2.2), (0.0, 0.3, 2.4), 32, -3), (0.5, (0.0, -4.8, 2.4), (0, 0.3, 2.5), 36, 2), (1, (0.1, -4.2, 2.5), (0, 0.3, 2.5), 40, 0)], shake=0.0)

def s17(n):  # power vanished
    setup(night=True, lights=True); b = baker(); face(b, 0, 'shock')
    for i in range(0, n + 1, 2): b.key(i, loc=at(0, 0), rot=0, armL=R(5), armR=(R(-95), 0, 0), legL=0, legR=0, head=(R(26), 0, 0), body=(R(5), 0, 0))
    Ring(b, ORANGE, off=int(n * 0.25), size=1.2, energy=250); sparkle((0.0, -0.8, 2.2), int(n * 0.25), ORANGE, 20, 1.6)
    camset(n, [(0, (-1.8, -5.0, 3.0), (0, 0, 2.4), 36, 6), (1, (0.4, -2.8, 2.7), (0.3, -0.6, 2.3), 44, -3)])

def s18(n):  # tries to lift car
    setup(); b = baker(); face(b, 0, 'angry'); c = car((-1.7, 0.4, 0)); strain(b, n, at(0.3, -0.7), R(-90) * 0 + R(-70), (R(-60), R(-60)), 0.06)
    kf(c, 0, loc=(-1.7, 0.4, 0)); kf(c, int(n * 0.5), loc=(-1.7, 0.4, 0.15)); kf(c, int(n * 0.6), loc=(-1.7, 0.4, 0))
    camset(n, orbit((-0.5, 0), 6.2, 5.2, -30, 40, 1.1, 1.8, 1.6, 30, (3, -3)))

def s19(n):  # can't lift a chair
    setup(); b = baker(); face(b, 0, 'angry'); ch = chair((-1.3, 0.2, 0.0))
    for i in range(0, n + 1, 2):
        u = max(0, (i - n * 0.6) / (n * 0.4)); s = math.sin(i * 1.7)
        b.key(i, loc=at(0.4, 0.2 + u * 0.8), rot=R(-70), armL=(R(-55), 0, 0), armR=(R(-55), 0, 0), legL=0, legR=0, head=(R(15), 0, R(6) * s), body=(R(14) - u * R(95), 0, 0))
    face(b, int(n * 0.6), 'sad')
    camset(n, [(0, (-0.5, -6.0, 1.4), (-0.3, 0.2, 1.5), 30, 4), (1, (1.5, -4.6, 1.2), (0, 0.3, 1.3), 30, -6)], shake=0.05)

def s20(n):  # mayor handshake at town hall
    setup(); townhall(0, 6.5); m = mayor(); me_ = me(); face(m, 0, 'smile'); face(me_, 0, 'smile'); f = int(n * 0.45)
    for i in range(0, n + 1, 2):
        u = min(1, i / (n * 0.35))
        m.key(i, loc=at(-1.0, 0.0), rot=R(40), armL=R(5), armR=(R(-85) * u, 0, 0), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0), cape=R(8))
        me_.key(i, loc=at(1.0, 0.0), rot=R(-40), armL=R(5), armR=(R(-85) * u, 0, 0), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
    Ring(m, PURPLE, off=f, size=1.2, energy=250); sparkle((-1, 0, 2.2), f, PURPLE, 18, 1.5); face(m, f, 'shock'); orbs_to([(-1.0, 0)] * 5, (1.0, 0), f, 2, 12, PURPLE)
    camset(n, orbit((0, 0), 6.5, 4.6, -40, 25, 2.2, 3.0, 2.3, 32, (4, -3)))

def s21(n):  # mayor cannot read minds
    setup(night=True, lights=True); m = mayor(); face(m, 0, 'shock')
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=0, armL=(R(-140), 0, 0), armR=(R(-140), 0, 0), legL=0, legR=0, head=(R(20), 0, R(8) * math.sin(i)), body=(R(6), 0, 0), cape=R(10))
    for k, x in enumerate((-2.8, 2.8)):
        c = npc(90 + k); idle_at(c, 0, n, at(x, 1.6), 0); bubble((x, 1.0, 4.7), '?!', 0, 8 + k * 4)
    camset(n, [(0, (0, -7.0, 2.8), (0, 0, 2.8), 30, 0), (1, (0, -3.8, 3.4), (0, 0, 3.2), 38, 5)], shake=0.04)

def s22(n):  # one by one touches
    setup(); m = me(); face(m, 0, 'shock'); idle_at(m, 0, n, at(0, 0), 0)
    glow_me(m, 6, 260)
    for k in range(4):
        c = npc(100 + k); ang = -2.0 + k * 1.3; px, py = 3.6 * math.sin(ang), 3.6 * math.cos(ang) * 0.7 + 0.3
        f0 = 4 + k * 12
        gait(c, 0, f0 + 8, at(px * 2.2, py * 2.2 + 1.5), at(px * 0.45, py * 0.45), arms=lambda s, i: (R(-80), R(-80)))
        pose_at(c, f0 + 10, at(px * 0.45, py * 0.45), rot=facing_rot_(px * 0.45, py * 0.45), armR=(R(-85), 0, 0)); face(c, 0, 'smile'); face(c, f0 + 10, 'shock')
        Ring(c, (ORANGE, PURPLE, CYAN, PINK)[k], off=f0 + 10, size=1.0, energy=200); sparkle((px * 0.45, py * 0.45, 2.0), f0 + 10, (ORANGE, PURPLE, CYAN, PINK)[k], 14, 1.2)
        orb((px * 0.45, py * 0.45, 2.3), (0, 0, 2.5), f0 + 10, f0 + 22, (ORANGE, PURPLE, CYAN, PINK)[k], 0.28, 1.5)
    camset(n, orbit((0, 0.2), 6.6, 5.4, -50, 55, 2.2, 3.0, 2.2, 32, (3, -3)), shake=0.04)

def facing_rot_(x, y): return math.atan2(-x, y)

def s23(n):  # everyone lost power
    setup(); m = me(); face(m, 0, 'shock'); idle_at(m, 0, n, at(4.0, 0.5), R(60))
    glow_me(m, 4, 360)
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN)
    for k in range(5):
        x = -4.2 + k * 1.9; c = npc(110 + k); idle_at(c, 0, n, at(x, 0.5), R(-90) * 0 + 0); face(c, 0, 'sad'); face(c, 14 + k * 4, 'shock')
        Ring(c, cols[k], off=10 + k * 4, size=1.0, energy=200); orb((x, 0.5, 2.2), (4.0, 0.5, 2.4), 10 + k * 4, 24 + k * 4, cols[k], 0.28, 1.5)
    camset(n, [(0, (-5.0, -5.0, 1.4), (0, 0.5, 2.0), 28, -5), (1, (3.0, -5.6, 2.0), (3.8, 0.5, 2.2), 30, 4)])

def s24(n):  # I panicked
    setup(night=True, lights=True); m = me(); face(m, 0, 'shock'); panic(m, 0, n, at(-6, -0.5), at(2.5, 0.5)); house(5, 4.5)
    camset(n, [(0, (-3.0, -5.0, 2.4), (-3, 0, 2.2), 30, -6), (1, (3.5, -6.2, 3.0), (3.0, 0.5, 2.0), 28, 6)], shake=0.08)

def s25(n):  # hid in house
    setup(night=True, lights=True); pv = house(0, 3.0, door_open_at=0, door_close_at=int(n * 0.55)); m = me(); face(m, 0, 'shock')
    for i in range(0, n + 1, 2):
        u = min(1, i / (n * 0.5)); z = 0
        m.key(i, loc=at(lerp(-1.6, -0.2, u), lerp(-2.5, 1.6, u), 0), rot=R(0) + R(-10), armL=R(-60), armR=R(60), legL=R(30) * math.sin(i), legR=-R(30) * math.sin(i), head=(0, 0, 0), body=(R(10), 0, 0))
    camset(n, [(0, (-1, -8.0, 2.4), (0, 0, 2.0), 30, 0), (1, (0.3, -5.6, 2.6), (0, 0, 2.2), 32, 3)], shake=0.04)

def s26(n):  # I didn't touch anyone (inside room)
    reset(); town(night=True, lights_on=False)
    box((0, 0, 0.1), (9, 9, 0.2), M((0.4, 0.3, 0.2))); box((0, 4.5, 3), (9, 0.2, 6), M((0.55, 0.45, 0.35)))
    box((-4.5, 0, 3), (0.2, 9, 6), M((0.5, 0.4, 0.3))); box((0, 4.35, 3.4), (2.2, 0.1, 2.2), emat((0.5, 0.6, 1.0), 1.2))
    m = me(); face(m, 0, 'sad')
    for f in range(0, n + 1, 12): m.key(f, loc=at(0, 1.5, 0.35), rot=0, armL=R(-60), armR=R(-60), legL=-R(88), legR=-R(88), head=(R(25), 0, 0), body=(R(8), 0, 0))
    warm_light((2, -2, 4), 260, size=1.0)
    camset(n, [(0, (-2.5, -3.5, 2.2), (0, 1.5, 1.4), 34, 6), (1, (1.5, -2.6, 1.6), (0, 1.5, 1.3), 36, -4)])

def s27(n):  # whole town at door
    setup(night=True, lights=True); house(0, 6.0); m = me(); r = random.Random(27)
    for k in range(7):
        c = npc(120 + k); x = -5 + k * 1.7; y = 2.0 - abs(k - 3) * 0.2; gait(c, 0, n, at(x * 1.6, -3.5), at(x, y), arms=lambda s, i: (R(-30), R(-30))); face(c, 0, 'angry')
    camset(n, [(0, (0, -2.0, 2.2), (0, 4, 2.2), 28, 0), (1, (0, -8.8, 4.2), (0, 2, 2.4), 28, 0)], shake=0.03)

def s28(n):  # angry scared
    setup(night=True, lights=True); cs = []
    for k in range(4):
        c = npc(130 + k); idle_at(c, 0, n, at(-3.6 + k * 2.4, 0), 0); face(c, 0, 'angry'); face(c, int(n * 0.55), 'shock'); cs.append(c)
        flail(c, 0, n, at(-3.6 + k * 2.4, 0), 0, 6, 0.08)
    camset(n, [(0, (-3.6, -4.2, 2.6), (-3.6, 0, 2.6), 30, 4), (0.5, (3.6, -4.2, 2.6), (3.0, 0, 2.6), 30, -4), (1, (0, -5.5, 2.8), (0, 0, 2.6), 28, 0)], shake=0.05)

def s29(n):  # demanding answers
    setup(night=True, lights=True); house(0, 6.0)
    for k in range(7):
        c = npc(140 + k); flail(c, 0, n, at(-4.4 + k * 1.5, 1.2 + 0.5 * (k % 2)), 0, 5 + k % 3, 0.12); face(c, 0, 'angry')
    camset(n, [(0, (0, -8.2, 2.4), (0, 2, 2.6), 30, 0), (1, (0, -3.6, 2.8), (0, 2, 2.8), 30, 5)], shake=0.12)

def s30(n):  # baker pushes through crowd
    setup(night=True, lights=True); b = baker(); face(b, 0, 'smile'); gait(b, 0, n, at(-1.0, -3.5), at(0, 1.5), arms=lambda s, i: (R(-70), R(-70)))
    for k in range(6):
        c = npc(150 + k); x = -4.8 + k * 1.9; xe = x + (1.8 if x > 0 else -1.8); gait(c, 0, n, at(x, 0.6), at(xe, 0.6)) if False else idle_at(c, 0, n, at(x + (math.copysign(1, x) * 0.0), 0.6 + (k % 2) * 0.8), 0); face(c, 0, 'angry')
    camset(n, [(0, (-1.2, -8.0, 1.8), (0, -1, 2.4), 30, -3), (1, (0.8, -4.6, 2.2), (0, 1, 2.6), 32, 4)], shake=0.04)

def s31(n):  # he looked at me and said...
    setup(night=True, lights=True); b = baker(); face(b, 0, 'sad'); idle_at(b, 0, n, at(0, 0), 0, head=(R(6), 0, 0))
    camset(n, [(0, (-1.0, -4.2, 2.6), (0, 0, 2.7), 36, 3), (1, (0.3, -2.7, 2.9), (0, 0, 2.8), 42, -2)])

def s32(n):  # we know what you are
    setup(night=True, lights=True); b = baker(); face(b, 0, 'sad'); m = me(); face(m, 0, 'shock')
    for i in range(0, n + 1, 2): b.key(i, loc=at(-1.3, 0), rot=R(40), armL=R(5), armR=(R(-70) + R(8) * math.sin(i * 0.4), 0, 0), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
    idle_at(m, 0, n, at(1.3, 0), R(-40))
    for k in range(4): c = npc(160 + k); idle_at(c, 0, n, at(-4 + k * 2.6, 3.0), 0); face(c, 0, 'sad')
    camset(n, orbit((0, 0), 6.0, 4.6, -30, 20, 2.2, 2.8, 2.5, 34, (-3, 3)))

def s33(n):  # you are the power
    setup(night=True, lights=True); b = baker(); face(b, 0, 'smile'); m = me(); face(m, 0, 'shock')
    idle_at(b, 0, n, at(-1.5, 0), R(45)); idle_at(m, 0, n, at(1.2, 0), R(-30), head=(R(-8), 0, 0)); Ring(m, GOLD, on=int(n * 0.4), size=1.3, energy=300); glow_me(m, int(n * 0.4), 450)
    sparkle((1.2, 0, 2.4), int(n * 0.45), GOLD, 22, 1.8); sparkle((1.2, 0, 2.4), int(n * 0.7), GOLD, 22, 2.0, seed=8)
    camset(n, orbit((0, 0), 6.2, 4.4, 50, -25, 1.0, 2.8, 2.4, 30, (-4, 4)))

def s34(n):  # you take them
    setup(night=True, lights=True); m = me(); face(m, 0, 'shock'); idle_at(m, 0, n, at(0, 0), 0); glow_me(m, 0, 400); Ring(m, GOLD, size=1.4, energy=300)
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN)
    for k in range(5):
        x = -5 + k * 2.5; c = npc(170 + k); idle_at(c, 0, n, at(x, 2.2 + 0.5 * (k % 2)), R(0)); face(c, 0, 'smile')
        orb((x, 2.4, 2.2), (0, 0, 2.5), 2 + k * 3, 16 + k * 3, cols[k], 0.3, 1.8)
    camset(n, [(0, (0, -4.6, 2.0), (0, 1.0, 2.5), 30, -4), (1, (0, -5.6, 3.0), (0, 1.0, 2.6), 28, 3)])

def s35(n):  # you give them back
    setup(night=True, lights=True); m = me(); face(m, 0, 'laugh'); idle_at(m, 0, n, at(0, 0), 0, arms=-R(20)); Ring(m, GOLD, size=1.4, energy=300); glow_me(m, 0, 500)
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN)
    for k in range(5):
        x = -5 + k * 2.5; c = npc(180 + k); idle_at(c, 0, n, at(x, 2.2 + 0.5 * (k % 2)), 0); face(c, 0, 'sad'); face(c, 10 + k * 3, 'laugh')
        orb((0, 0, 2.5), (x, 2.4, 2.4), 2 + k * 3, 14 + k * 3, cols[k], 0.3, 1.8); Ring(c, cols[k], on=14 + k * 3, size=1.0, energy=200)
    camset(n, [(0, (0, -5.6, 3.0), (0, 1.0, 2.6), 28, 3), (1, (0, -4.4, 2.0), (0, 1.0, 2.5), 30, -4)])

def s36(n):  # held out his hand
    setup(night=True, lights=True); b = baker(); face(b, 0, 'smile')
    for i in range(0, n + 1, 2):
        u = min(1, i / (n * 0.6)); b.key(i, loc=at(0, 0), rot=R(30), armL=R(5), armR=(R(-90) * u, R(-5), 0), legL=0, legR=0, head=(R(4), 0, 0), body=(0, 0, 0))
    camset(n, [(0, (-2.4, -4.0, 2.4), (0, -0.4, 2.2), 38, 5), (1, (-0.4, -2.4, 2.1), (0.2, -1.0, 1.7), 44, -3)])

def s37(n):  # I touched it
    setup(night=True, lights=True); b = baker(); face(b, 0, 'smile'); m = me(); face(m, 0, 'shock'); f = int(n * 0.6)
    for i in range(0, n + 1, 2):
        u = min(1, i / (n * 0.55))
        b.key(i, loc=at(-0.9, 0), rot=R(65), armL=R(5), armR=(R(-90), 0, 0), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
        m.key(i, loc=at(1.0, 0), rot=R(-65), armL=R(5), armR=(R(-90) * u, 0, 0), legL=0, legR=0, head=(0, 0, 0), body=(0, 0, 0))
    sparkle((0.05, -0.3, 2.0), f, GOLD, 20, 1.0, 1.5); Ring(b, ORANGE, on=f, size=1.2); glow_me(m, f - 6, 300)
    camset(n, [(0, (-0.4, -4.4, 2.4), (0, -0.2, 2.0), 44, -3), (1, (0.1, -2.2, 2.2), (0.05, -0.3, 1.9), 52, 2)])

def s38(n):  # power came back!
    setup(night=True, lights=True); b = baker(); face(b, 0, 'laugh'); f = 8
    for i in range(0, n + 1, 2): b.key(i, loc=at(0, 0, 0), rot=0, armL=(0, R(165), 0), armR=R(8), legL=0, legR=0, head=(R(-14), 0, 0), body=(0, 0, 0))
    Ring(b, ORANGE, on=f, size=1.5, energy=450); c = car((-0.9, 0, 4.2), rot=R(20)); kf(c, 0, loc=(-0.9, 0, 0.0), rot=(0, 0, R(20))); kf(c, f, loc=(-0.9, 0, 0.0), rot=(0, 0, R(20))); kf(c, f + 12, loc=(-0.9, 0, 4.3), rot=(R(-8), 0, R(24)))
    sparkle((0, -1, 2.5), f, ORANGE, 24, 2.2); sparkle((0, -1, 3.5), f + 8, (1, 0.9, 0.3), 24, 2.4, seed=5)
    cs = npcs(n, (190, 191, 192, 193), (-4.4, -2.4, 3.2, 5.0), 2.0, 0, 'laugh')
    for k, c2 in enumerate(cs): cheer(c2, 0, n, at((-4.4, -2.4, 3.2, 5.0)[k], 2.0), 0, 8 + k)
    camset(n, [(0, (0, -7.5, 0.5), (0, 0, 3.0), 26, 0), (1, (1.5, -8.2, 3.0), (-0.3, 0, 3.4), 30, 8)], shake=0.08)

def s39(n):  # turns out
    setup(night=True, lights=True); m = me(); face(m, 0, 'shock')
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=R(-10), armL=(R(-85), 0, 0), armR=(R(-85), 0, 0), legL=0, legR=0, head=(R(28), 0, 0), body=(R(4), 0, 0))
    glow_me(m, 2, 500); sparkle((0, -1, 2.0), 6, GOLD, 16, 0.9, 1.2)
    camset(n, [(0, (-1.5, -4.4, 2.8), (0, -0.4, 2.2), 36, 4), (1, (0.4, -2.4, 2.4), (0, -0.9, 2.1), 44, -3)])

def s40(n):  # wasn't powerless
    setup(night=True, lights=True); m = me(); face(m, 0, 'laugh'); idle_at(m, 0, n, at(0, 0), 0, arms=-R(18)); Ring(m, GOLD, size=1.5, energy=400); glow_me(m, 0, 550)
    sparkle((0, 0, 2.4), 4, GOLD, 26, 2.2, 3.0); sparkle((0, 0, 2.4), 16, GOLD, 26, 2.2, 3.0, seed=6)
    camset(n, [(0, (0, -3.8, 0.5), (0, 0, 2.6), 26, 4), (1, (0, -6.4, 2.6), (0, 0, 2.8), 34, -3)])

def s41(n):  # I was the battery
    setup(night=True, lights=True); m = me(); face(m, 0, 'laugh'); Ring(m, GOLD, size=1.5, energy=400); glow_me(m, 0, 600)
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=0, armL=(0, R(150), 0), armR=(0, -R(150), 0), legL=0, legR=0, head=(R(-10), 0, 0), body=(0, 0, 0))
    battery((0, 0, 4.9)); sparkle((0, 0, 4.9), 6, GREEN, 20, 1.5, 1.5)
    camset(n, orbit((0, 0), 5.0, 6.0, -35, 35, 0.8, 2.4, 3.6, 28, (-5, 5)))

def s42(n):  # whole town running on me
    setup(night=True, lights=True); m = me(); face(m, 0, 'laugh'); Ring(m, GOLD, size=1.6, energy=450); glow_me(m, 0, 700)
    for i in range(0, n + 1, 2): m.key(i, loc=at(0, 0), rot=0, armL=(0, R(150), 0), armR=(0, -R(150), 0), legL=0, legR=0, head=(R(-10), 0, 0), body=(0, 0, 0))
    cols = (ORANGE, PURPLE, CYAN, PINK, GREEN); pts = []
    for k in range(10):
        a = k * 0.63; x, y = 5.4 * math.sin(a), 4.0 * math.cos(a) + 0.5; pts.append((x, y))
        c = npc(200 + k); idle_at(c, 0, n, at(x, y), math.atan2(-x, y) * 0 + 0); cheer(c, 0, n, at(x, y), math.atan2(-x, y), 8 + k % 4); face(c, 0, 'laugh'); Ring(c, cols[k % 5], size=0.9, energy=150)
    for r_ in range(4): orbs_from((0, 0), pts, r_ * 14, 1, 12, GOLD) if False else None
    for i, p in enumerate(pts):
        for r_ in range(5): orb((0, 0, 2.6), (p[0], p[1], 2.6), 2 + i + r_ * 12, 14 + i + r_ * 12, GOLD, 0.26, 1.6)
    battery((0, 0, 5.0))
    camset(n, [(0, (0, -5.5, 2.4), (0, 0, 3.0), 28, 0), (1, (0, -8.8, 13.0), (0, 0.4, 1.2), 32, 0)])

BUILD = [None] + [globals()[f's{i}'] for i in range(1, NS + 1)]

def add_fill():
    c = bpy.data.objects.get('CAM')
    if not c: return
    night = bpy.context.scene.world is not None and bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value < 0.5 if False else any(o.type == 'LIGHT' and o.data.type == 'SUN' and o.data.energy < 1.0 for o in bpy.data.objects)
    L = bpy.data.lights.new('fill', 'AREA'); L.energy = 260 if night else 90; L.size = 5; L.color = (1.0, 0.97, 0.92)
    o = bpy.data.objects.new('fill', L); o.parent = c; o.location = (0, 0.3, 0); bpy.context.scene.collection.objects.link(o)

def run(shot, preview=False):
    clear(); n = nframes(shot - 1); BUILD[shot](n)
    add_fill()
    sc = bpy.context.scene; sc.frame_start = 0; sc.frame_end = n
    sc.render.resolution_x, sc.render.resolution_y = int(os.environ.get('RX', 540)), int(os.environ.get('RY', 960))
    if preview:
        sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.cycles.samples = 4
        os.makedirs(PREV, exist_ok=True)
        for tag_, u in (('a', 0.25), ('b', 0.75)):
            f = int(n * u); apply_events(f); sc.frame_set(f); sc.render.filepath = f'{PREV}/shot{shot:02d}{tag_}.jpg'; bpy.ops.render.render(write_still=True)
        return
    sc.cycles.samples = int(os.environ.get('SPP', 2)); sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 0
    sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.05; sc.cycles.use_denoising = os.environ.get('DN', '1') == '1'
    try: sc.cycles.denoising_quality = os.environ.get('DQ', 'FAST'); sc.cycles.denoising_prefilter = 'FAST'
    except Exception as e: print('dq', e)
    os.makedirs(OUT, exist_ok=True)
    for f in range(0, n):    # EVERY frame = 30 fps
        out = f'{OUT}/shot{shot:02d}_{f:04d}.jpg'
        if os.path.exists(out): continue
        apply_events(f); sc.frame_set(f); sc.render.filepath = out; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    mode = sys.argv[1]; shots = [int(a) for a in sys.argv[2:]] or list(range(1, NS + 1))
    for s in shots:
        try: run(s, mode == 'preview')
        except Exception:
            import traceback; print('FAIL shot', s); traceback.print_exc()

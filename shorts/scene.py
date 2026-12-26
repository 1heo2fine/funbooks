"""Shadow story shots. usage: python3 scene.py preview | render N [N..] """
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from blocky_toolkit import *

R = math.radians
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frames')
PREV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview')

# (shot, start s, end s, what we see)
TIMES = [0.0, 4.0, 5.2, 8.0, 10.5, 15.3, 19.0, 23.7, 26.6, 28.3, 31.4, 35.0, 39.5, 43.8, 46.1, 50.76]
SHOTS = [(i + 1, TIMES[i], TIMES[i + 1]) for i in range(15)]
def nframes(i):
    n = round((TIMES[i] and 0 or 0) + (SHOTS[i][2] - SHOTS[i][1]) * 30)
    return n + (n % 2)

GREY, SHADOW = (0.5, 0.5, 0.52), (0.012, 0.012, 0.016)
RED = (1.0, 0.05, 0.05)
ZB = 0.03
EV = []   # face events (frame, char, mood)

def sm(): return M(SHADOW, rough=1.0, name='shadow')

def nocast(ch):
    for o in [ch.root] + list(ch.root.children_recursive):
        o.visible_shadow = False

def mk(name, shirt, pants, **kw):
    c = Char(name, shirt, pants, **kw); nocast(c); return c

def me(): return mk('me', GREY, (0.3, 0.3, 0.32), hair=(0.25, 0.17, 0.1))
def miller(): return mk('miller', (0.55, 0.32, 0.15), (0.25, 0.2, 0.15), hair=(0.92, 0.92, 0.92))
def baker(): return mk('baker', (0.96, 0.96, 0.96), (0.4, 0.4, 0.46), cap=(0.97, 0.97, 0.97))
def mayor(): return mk('mayor', (0.1, 0.25, 0.8), (0.1, 0.1, 0.22), cap=(0.05, 0.05, 0.07), cape=(0.75, 0.1, 0.1))

def pose(ch, n, x, y, rot=0.0, arms=0.0):
    ch.idle(0, n, (x, y, 0), rot, arms)

def facing(a, b):  # rotation so a faces b
    return math.atan2(b[0] - a[0], -(b[1] - a[1]))

def face(ch, f, mood): EV.append((f, ch, mood))

def kf(o, f, loc=None, rot=None, scl=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert('rotation_euler', frame=f)
    if scl is not None: o.scale = scl; o.keyframe_insert('scale', frame=f)

def fl(parent, x, y, w, h, rot=0.0):
    o = box((x, y, ZB), (w, h, 0.02), sm(), parent); o.rotation_euler = (0, 0, rot); return o

# ---------- shadows ----------
def human_shadow(at):
    r = empty((at[0], at[1], 0))
    for sx in (-0.25, 0.25): fl(r, sx, -0.45, 0.46, 0.9)
    fl(r, 0, -1.4, 1.0, 1.0); fl(r, -0.75, -1.4, 0.44, 1.0); fl(r, 0.75, -1.4, 0.44, 1.0); fl(r, 0, -2.25, 0.72, 0.72)
    return r

def dog_shadow(at, n, sc=1.6):
    r = empty((at[0], at[1], 0)); r.scale = (sc, sc, 1)
    body = fl(r, 0, 0, 1.7, 0.8)
    fl(r, 1.25, -0.1, 0.7, 0.7); fl(r, 1.7, -0.1, 0.4, 0.35); fl(r, 1.2, -0.55, 0.25, 0.3); fl(r, 1.2, 0.4, 0.25, 0.3)
    for sx in (-0.55, 0.55):
        for sy in (-0.55, 0.55): fl(r, sx, sy, 0.25, 0.4)
    tail = fl(r, -1.15, 0.2, 0.7, 0.15, 0.4)
    for f in range(0, n + 1, 12):
        k = (f // 12) % 2
        kf(body, f, scl=(1, 1.0 + 0.16 * k, 1))
        kf(tail, f, rot=(0, 0, 0.4 + 0.25 * k))
    # sleepy zzz
    for i in range(3):
        z = box((2.2 + 0.4 * i, 0.9 + 0.35 * i, ZB), (0.2 + 0.1 * i, 0.2 + 0.1 * i, 0.02), sm(), r)
    return r

def crab_shadow(at, n, sc=1.5):
    r = empty((at[0], at[1], 0)); r.scale = (sc, sc, 1)
    fl(r, 0, 0, 1.4, 0.9); fl(r, -0.3, -0.55, 0.12, 0.3); fl(r, 0.3, -0.55, 0.12, 0.3)
    for s in (-1, 1):
        fl(r, s * 0.95, -0.35, 0.6, 0.18, s * 0.5)
        for yy in (-0.2, 0.05, 0.3): fl(r, s * 1.0, yy, 0.6, 0.1, s * (0.3 - yy * 0.4))
        piv = empty((s * 1.35, -0.7, ZB), r)
        a = box((0, -0.15, 0), (0.18, 0.55, 0.02), sm(), piv); b = box((s * 0.2, -0.15, 0), (0.18, 0.5, 0.02), sm(), piv)
        a.rotation_euler = (0, 0, s * 0.0); b.rotation_euler = (0, 0, 0)
        for f in range(0, n + 1, 6):
            k = (f // 6) % 2
            kf(piv, f, rot=(0, 0, s * (0.35 if k else -0.1)))
    return r

def wall_giraffe(wx, wy, n, t_peek):
    """giraffe shadow on a wall (XZ plane); neck rises over time"""
    r = empty((wx, wy, 0))
    def b(x, z, w, h):
        return box((x, 0, z), (w, 0.02, h), sm(), r)
    b(0, 1.2, 1.4, 0.7)
    for lx in (-0.55, -0.2, 0.25, 0.6): b(lx, 0.45, 0.16, 0.9)
    b(-0.8, 1.35, 0.5, 0.12)
    neck = empty((0.55, 0, 1.45), r)
    box((0, 0, 0.7), (0.3, 0.02, 1.4), sm(), neck)
    head = empty((0.55, 0, 2.85), r)
    box((0.15, 0, 0), (0.7, 0.02, 0.34), sm(), head)
    box((-0.1, 0, 0.25), (0.08, 0.02, 0.28), sm(), head); box((0.05, 0, 0.25), (0.08, 0.02, 0.28), sm(), head)
    f0 = int(t_peek[0]); f1 = int(t_peek[1])
    kf(neck, 0, scl=(1, 1, 0.15)); kf(neck, f0, scl=(1, 1, 0.15)); kf(neck, f1, scl=(1, 1, 1))
    kf(head, 0, loc=(0.55, 0, 1.6)); kf(head, f0, loc=(0.55, 0, 1.6)); kf(head, f1, loc=(0.55, 0, 2.85))
    return r

def fence(y, x0, x1, h=3.4):
    box(((x0 + x1) / 2, y, h / 2), (x1 - x0, 0.2, h), M((0.93, 0.93, 0.9), rough=0.9))
    x = x0
    while x <= x1:
        box((x, y - 0.12, h / 2), (0.12, 0.08, h), M((0.8, 0.8, 0.78), rough=0.9)); x += 0.8
    box(((x0 + x1) / 2, y - 0.12, h), (x1 - x0, 0.14, 0.14), M((0.7, 0.7, 0.68), rough=0.9))

def monster_shadow(at, n, grow):
    r = empty((at[0], at[1], 0))
    fl(r, 0, -1.6, 2.8, 2.4); fl(r, 0, -3.5, 1.8, 1.5)
    for s in (-1, 1):
        fl(r, s * 0.8, -4.2, 0.28, 1.1, s * 0.35); fl(r, s * 2.2, -1.5, 1.8, 0.7, s * -0.2)
        for k in range(3): fl(r, s * (3.1 + 0.05 * k), -1.1 - 0.35 * k, 0.8, 0.14, s * (-0.5 + 0.3 * k))
        fl(r, s * 0.7, -0.4, 0.9, 1.1); fl(r, s * 1.7, -2.6, 0.5, 1.3, s * 0.5)
    f0, f1 = grow
    kf(r, 0, scl=(0.12, 0.12, 1)); kf(r, f0, scl=(0.12, 0.12, 1)); kf(r, f1, scl=(1, 1, 1))
    return r

def eyes(parent, pos, size, open_f, strength=3.0):
    es = []
    for s in (-1, 1):
        e = box((pos[0] + s * pos[2], pos[1], ZB + 0.03), (size[0], size[1], 0.02), M(RED, emit=strength, rough=0.4, name='eye'), parent)
        kf(e, 0, scl=(1, 0.02, 1)); kf(e, open_f, scl=(1, 0.02, 1)); kf(e, open_f + 4, scl=(1, 1.0, 1))
        es.append(e)
    return es

def redglow(loc, size, f_on, f_full, strength=1.6, energy=350, lz=1.2):
    g = box((loc[0], loc[1], ZB - 0.012), (size[0], size[1], 0.01), M((0.7, 0.01, 0.01), emit=strength, name='glow'), None)
    kf(g, 0, scl=(0.01, 0.01, 1)); kf(g, f_on, scl=(0.01, 0.01, 1)); kf(g, f_full, scl=(1, 1, 1))
    L = light('POINT', (loc[0], loc[1], lz), 0, (1.0, 0.08, 0.05), size=0.6)
    L.data.energy = 0; L.data.keyframe_insert('energy', frame=0); L.data.keyframe_insert('energy', frame=f_on)
    L.data.energy = energy; L.data.keyframe_insert('energy', frame=f_full)
    return g

def blackout(k=0.012, world_k=0.004):
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.energy *= k
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = world_k

def rim(loc, energy=60):   # faint blue moonless sheen so silhouettes just read
    return light('AREA', loc, energy, (0.4, 0.5, 1.0), (R(70), 0, 0), size=5)

def kill_emission(f):
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b = m.node_tree.nodes.get('Principled BSDF')
        if b and b.inputs['Emission Strength'].default_value >= 3 and m.name != 'eye':
            inp = b.inputs['Emission Strength']; v = inp.default_value
            inp.default_value = v; inp.keyframe_insert('default_value', frame=max(0, f - 6))
            inp.default_value = 0.0; inp.keyframe_insert('default_value', frame=f)

def shadow_fix():
    for m in bpy.data.materials: pass

# ---------- shots ----------
def s1(n):
    reset(); town(); fence(4.2, -9, 9)
    a, b, c = miller(), baker(), mayor()
    for ch, x in ((a, -3.3), (b, 0.0), (c, 3.3)):
        pose(ch, n, x, 1.5); face(ch, 0, 'smile')
    dog_shadow((-4.0, -0.9), n, 1.3); crab_shadow((-0.1, -1.0), n, 1.2)
    wall_giraffe(1.65, 4.07, n, (50, 90))
    cam_move(0, n, (0, -9.0, 4.6), (0, 2, 1.4), (0, -8.2, 4.2), (0, 2, 1.6), lens=24)

def s2(n):
    reset(); town(); m = me(); pose(m, n, 0, 0); face(m, 0, 'sad'); human_shadow((0, 0))
    cam_move(0, n, (0, -7.2, 2.6), (0, 0, 1.6), (0, -6.0, 2.4), (0, 0, 1.6), lens=40)

def s3(n):
    reset(); town(); m = me(); face(m, 0, 'sad')
    for f in range(0, n + 1, 12):
        k = (f // 12) % 2
        m.key(f, loc=(0, 0, 0), rot=0, armL=R(35 + 10 * k), armR=R(-35 - 10 * k), legL=0, legR=0, head=(R(12 + 2 * k), 0, 0))
    human_shadow((0, 0))
    cam_move(0, n, (0, -8.5, 6.5), (0, -1.2, 0.8), (0, -6.5, 5.2), (0, -1.2, 0.8), lens=35)

def s4(n):
    reset(); town(); fence(4.2, -9, 9)
    m, b, c = me(), baker(), mayor()
    pose(m, n, 0, 0.5); face(m, 0, 'sad'); human_shadow((0, 0.5))
    pose(b, n, -2.0, 0.8, facing((-2.0, 0.8), (0, 0.5)), 0.5); pose(c, n, 2.0, 0.8, facing((2.0, 0.8), (0, 0.5)), 0.5)
    face(b, 0, 'shock'); face(c, 0, 'sad')
    cam_move(0, n, (0, -9.2, 3.8), (0, 0, 1.5), (0, -8.4, 3.5), (0, 0, 1.5), lens=24)

def s5(n):
    reset(); town(); a = miller(); pose(a, n, 0, 1.0); face(a, 0, 'smile'); dog_shadow((-1.6, -0.9), n, 1.5)
    cam_move(0, n, (0, -8.6, 6.4), (0, -0.5, 1.0), (0, -7.0, 5.8), (0, -0.7, 0.8), lens=30)

def s6(n):
    reset(); town(); b = baker(); pose(b, n, -1.2, 1.0); face(b, 0, 'smile')
    box((1.9, 0.6, 0.9), (2.2, 1.1, 1.8), M((0.5, 0.3, 0.15), rough=0.8))
    for i, x in enumerate((1.2, 1.9, 2.6)):
        box((x, 0.6, 1.95), (0.6, 0.3, 0.3), M((0.8, 0.5, 0.2), rough=0.7), bevel=0.08)
    crab_shadow((1.9, -1.0), n, 1.4)
    cam_move(0, n, (0.3, -8.6, 6.4), (0.3, -0.2, 1.0), (0.5, -7.0, 5.8), (0.5, -0.4, 0.9), lens=30)

def s7(n):
    reset(); town(); fence(2.4, -6, 6); c = mayor(); pose(c, n, -1.4, 0); face(c, 0, 'smile')
    wall_giraffe(1.2, 2.27, n, (30, 100))
    cam_move(0, n, (0, -9.0, 3.2), (0, 0, 1.8), (0, -7.4, 3.0), (0, 0, 1.9), lens=32)

def s8(n):
    reset(); town(night=True, lights_on=True); m = me(); face(m, 0, 'smile')
    for f in range(0, n + 1, 12):
        k = (f // 12) % 2
        m.key(f, loc=(0, 0, 0), rot=0, armL=R(4 + 3 * k), armR=R(-4 - 3 * k), legL=0, legR=0, head=(R(-8), 0, 0))
    human_shadow((0, 0))
    cam_move(0, n, (0, -9.5, 3.4), (0, 1.0, 1.9), (0, -8.2, 3.0), (0, 1.0, 1.9), lens=30)
    for o in bpy.data.objects:
        if o.type == 'LIGHT':
            e = o.data.energy; o.data.energy = e; o.data.keyframe_insert('energy', frame=44)
            o.data.energy = e * 0.01; o.data.keyframe_insert('energy', frame=52)
    w = bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]
    w.default_value = 1.0; w.keyframe_insert('default_value', frame=44); w.default_value = 0.01; w.keyframe_insert('default_value', frame=52)
    kill_emission(52)
    EV.append((46, m, 'shock'))

YD = 1.4   # dark-scene character y (keeps shadow/glow off the sidewalk)
def dark(n, mood='shock', zoom=(8.0, 6.6), fillk=1.0):
    global ZB
    ZB = 0.13
    reset(); town(night=True, lights_on=False); blackout(); rim((0, -9, 6), 22 * fillk)
    m = me(); pose(m, n, 0, YD); face(m, 0, mood); human_shadow((0, YD))
    cam_move(0, n, (0, -zoom[0], 3.2), (0, YD, 1.7), (0, -zoom[1], 3.0), (0, YD, 1.7), lens=32)
    return m

def s9(n): dark(n, 'shock', (8.0, 6.8), 1.0)
def s10(n): dark(n, 'sad', (7.0, 6.6), 0.55)

def s11(n):
    m = dark(n, 'shock', (7.0, 6.3), 0.5)
    redglow((0, YD - 1.3), (3.4, 3.8), 36, 76)

def s12(n):
    m = dark(n, 'shock', (7.0, 6.0), 0.5)
    redglow((0, YD - 1.3), (3.4, 3.8), 0, 4)
    hs = empty((0, YD, 0)); eyes(hs, (0, -2.25, 0.17), (0.2, 0.2), 52)
    cam_move(0, n, (0, -7.0, 4.8), (0, YD - 1.0, 0.9), (0, -5.2, 3.6), (0, YD - 1.4, 0.7), lens=32)

def s13(n):
    m = dark(n, 'smile', (7.0, 6.0), 0.5)
    redglow((0, YD - 1.3), (3.4, 3.8), 0, 4)
    hs = empty((0, YD, 0)); e = eyes(hs, (0, -2.25, 0.17), (0.2, 0.2), 0)
    for s in e:
        kf(s, 60, scl=(1, 1, 1)); kf(s, 63, scl=(1, 0.05, 1)); kf(s, 66, scl=(1, 1, 1))
    cam_move(0, n, (-3.0, -7.2, 3.8), (0, YD - 1.0, 1.0), (3.0, -6.8, 3.4), (0, YD - 1.0, 1.0), lens=32)

def s14(n):
    m = dark(n, 'shock', (7.0, 6.0), 0.4)
    redglow((0, YD - 2.2), (6.5, 6.5), 0, 4, strength=1.4, energy=500, lz=2.0)
    ms = monster_shadow((0, YD), n, (6, 40)); eyes(ms, (0, -3.5, 0.45), (0.45, 0.32), 44)
    cam_move(0, n, (0, -4.5, 11.0), (0, YD - 1.6, 0.2), (0, -4.0, 10.0), (0, YD - 1.9, 0.2), lens=28)

def s15(n):
    m = dark(n, 'shock', (7.0, 6.0), 0.4)
    redglow((0, YD - 2.2), (6.5, 6.5), 0, 2, strength=1.4, energy=500, lz=2.0)
    ms = monster_shadow((0, YD), n, (0, 2)); eyes(ms, (0, -3.5, 0.45), (0.45, 0.32), 0)
    for i, x in enumerate((-0.7, -0.35, 0, 0.35, 0.7)):
        box((x, -3.95, ZB + 0.03), (0.16, 0.3, 0.02), M((1.0, 0.85, 0.75), emit=1.5, name='eye'), ms)
    cam_move(0, n, (0, -4.0, 8.0), (0, YD - 1.6, 0.4), (0, -6.5, 14.0), (0, YD - 1.8, 0.0), lens=28)
    EV.extend([(40, m, 'shock'), (150, m, 'sad')])

def cast():
    EV.clear(); reset(); town()
    for ch, x in ((me(), -4.5), (miller(), -1.5), (baker(), 1.5), (mayor(), 4.5)):
        pose(ch, 2, x, 0); 
    cam((0, -8.8, 2.6), (0, 0, 1.6), 20)
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 960, 540; sc.frame_set(0)
    os.makedirs(PREV, exist_ok=True); sc.render.filepath = PREV + '/cast.jpg'; bpy.ops.render.render(write_still=True)

BUILD = [None, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]

def apply_events(f):
    last = {}
    for fr, ch, mood in sorted(EV, key=lambda e: e[0]):
        if fr <= f: last[ch.name] = (ch, mood)
    for ch, mood in last.values(): ch.set_face(mood)

def run(shot, preview=False):
    EV.clear(); n = nframes(shot - 1); BUILD[shot](n)
    sc = bpy.context.scene; sc.frame_start = 0; sc.frame_end = n
    if preview:
        sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.cycles.samples = 4
        os.makedirs(PREV, exist_ok=True)
        f = int(n * 0.62) // 2 * 2; apply_events(f); sc.frame_set(f)
        sc.render.filepath = f'{PREV}/shot{shot:02d}.jpg'; bpy.ops.render.render(write_still=True); return
    os.makedirs(OUT, exist_ok=True)
    for f in range(0, n, 2):
        out = f'{OUT}/shot{shot:02d}_{f:04d}.jpg'
        if os.path.exists(out): continue
        apply_events(f); sc.frame_set(f); sc.render.filepath = out; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    mode = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else sys.argv[1]
    args = sys.argv[sys.argv.index(mode) + 1:]
    if mode == 'cast': cast(); sys.exit()
    shots = [int(a) for a in args] or list(range(1, 16))
    for s in shots: run(s, preview=(mode == 'preview'))

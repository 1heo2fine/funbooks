"""Upgraded animation helpers: number tags, dynamic camera, crowds, acting, FX."""
import sys, os, math, random
sys.path.insert(0, '/home/user/funbooks/shorts')
import bpy
from mathutils import Vector, Quaternion
from blocky_toolkit import *
R = math.radians
GOLD, RED, ICE, WHITE = (1.0, 0.72, 0.1), (1.0, 0.06, 0.05), (0.25, 0.4, 0.8), (1, 1, 1)
TAGS, FE = [], []

def clear(): TAGS.clear(); FE.clear()

def nocast(ch):
    for o in [ch.root] + list(ch.root.children_recursive): o.visible_shadow = False

def person(name, shirt, pants, **kw):
    c = Char(name, shirt, pants, **kw); nocast(c); return c

def face(ch, f, mood): FE.append((f, ch, mood))

def kf(o, f, loc=None, rot=None, scl=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert('rotation_euler', frame=f)
    if scl is not None: o.scale = scl; o.keyframe_insert('scale', frame=f)

def emat(col, strength=2.5, rough=0.5):
    m = bpy.data.materials.new('em'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Emission Color'].default_value = (*col, 1)
    b.inputs['Emission Strength'].default_value = strength; b.inputs['Roughness'].default_value = rough
    return m

def setcol(m, col, strength=None):
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Emission Color'].default_value = (*col, 1)
    if strength is not None: b.inputs['Emission Strength'].default_value = strength

# ---------------------------------------------------------------- number tags
class Tag:
    def __init__(self, ch=None, h=4.75, scale=1.0, at=(0, 0, 4.75), val='', col=ICE):
        self.root = empty(at if not ch else (0, 0, h))
        if ch:
            c = self.root.constraints.new('COPY_LOCATION'); c.target = ch.root; c.use_offset = True
        self.s = scale; self.root.scale = (scale,) * 3
        self.bm = emat(col, 2.0)
        box((0, 0.05, 0), (1.9, 0.06, 1.12), self.bm, self.root, bevel=0.03)
        box((0, 0, 0), (1.7, 0.12, 0.95), M((0.03, 0.04, 0.09), rough=0.4), self.root, bevel=0.03)
        # connector stalk down to the head
        box((0, 0, -0.75), (0.08, 0.08, 0.5), self.bm, self.root)
        self.cu = bpy.data.curves.new('t', 'FONT'); self.cu.size = 0.62; self.cu.extrude = 0.04
        self.cu.align_x = 'CENTER'; self.cu.align_y = 'CENTER'; self.cu.body = ''
        self.tm = emat(col, 2.5)
        self.txt = bpy.data.objects.new('t', self.cu); self.txt.data.materials.append(self.tm)
        self.txt.parent = self.root; self.txt.location = (0, -0.1, 0); self.txt.rotation_euler = (R(90), 0, 0)
        link(self.txt)
        self.tl = [(0, val, col)]; TAGS.append(self)

    def set(self, f, val, col=None):
        self.tl.append((f, str(val), col if col else self.tl[-1][2]))

    def count(self, f0, f1, v0, v1, col=None, every=2):
        n = max(1, (f1 - f0) // every)
        for i in range(n + 1):
            v = round(v0 + (v1 - v0) * i / n); self.set(f0 + i * every, v, col)

    def pop(self, f, k=1.5):
        s = self.s; kf(self.root, max(0, f - 1), scl=(s,) * 3); kf(self.root, f + 1, scl=(s * k,) * 3); kf(self.root, f + 6, scl=(s,) * 3)

    def apply(self, f):
        cur = self.tl[0]
        for e in self.tl:
            if e[0] <= f: cur = e
        _, v, col = cur
        self.cu.body = v; self.cu.size = 0.62 if len(v) <= 3 else 0.46
        setcol(self.tm, col, 2.8); setcol(self.bm, col, 2.2)

def apply_events(f):
    last = {}
    for fr, ch, mood in sorted(FE, key=lambda e: e[0]):
        if fr <= f: last[id(ch)] = (ch, mood)
    for ch, mood in last.values(): ch.set_face(mood)
    for t in TAGS: t.apply(f)

# ---------------------------------------------------------------- camera
def _smooth(t): return t * t * (3 - 2 * t)

def camset(n, keys, shake=0.0, seed=0, ease=True):
    """keys: (u, loc, look, lens=35, roll=0 deg)"""
    c = cam(keys[0][1], keys[0][2], 35)
    for f in range(0, n + 1, 2):
        u = f / n; a = b = keys[-1]
        for i in range(len(keys) - 1):
            if keys[i][0] <= u <= keys[i + 1][0]: a, b = keys[i], keys[i + 1]; break
        t = (u - a[0]) / max(1e-6, b[0] - a[0]) if b is not a else 0
        t = _smooth(max(0, min(1, t))) if ease else max(0, min(1, t))
        g = lambda i, d=None: (a[i] if len(a) > i else d, b[i] if len(b) > i else d)
        loc = [a[1][k] + (b[1][k] - a[1][k]) * t for k in range(3)]
        look = [a[2][k] + (b[2][k] - a[2][k]) * t for k in range(3)]
        l0, l1 = g(3, 35); r0, r1 = g(4, 0)
        lens = l0 + (l1 - l0) * t; roll = R(r0 + (r1 - r0) * t)
        if shake:
            ph = f * 0.9 + seed
            loc = [loc[0] + shake * (math.sin(ph * 1.7) + math.sin(ph * 2.9 + 1)) * 0.5,
                   loc[1] + shake * (math.sin(ph * 2.3 + 2) + math.sin(ph * 3.7)) * 0.5,
                   loc[2] + shake * (math.sin(ph * 2.0 + 4) + math.sin(ph * 4.1 + 3)) * 0.5]
            roll += shake * 0.05 * math.sin(ph * 1.3)
        c.location = loc
        d = Vector(look) - Vector(loc)
        q = d.to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), roll)
        c.rotation_euler = q.to_euler()
        c.data.lens = lens
        c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f); c.data.keyframe_insert('lens', frame=f)
    return c

def orbit(center, r0, r1, a0, a1, h0, h1, look_z=1.8, lens=35, roll=(0, 0), steps=5):
    ks = []
    for i in range(steps + 1):
        u = i / steps; a = R(a0 + (a1 - a0) * u); r = r0 + (r1 - r0) * u; h = h0 + (h1 - h0) * u
        ks.append((u, (center[0] + r * math.sin(a), center[1] - r * math.cos(a), h), (center[0], center[1], look_z), lens, roll[0] + (roll[1] - roll[0]) * u))
    return ks

# ---------------------------------------------------------------- acting
def lerp(a, b, t): return a + (b - a) * t

def gait(ch, f0, f1, a, b, run=False, arms=None, bounce=None, ang=None):
    dx, dy = b[0] - a[0], b[1] - a[1]
    th = math.atan2(dx, -dy) if ang is None else ang
    n = f1 - f0; amp = R(60 if run else 32); per = 8 if run else 16
    for i in range(0, n + 1, 2):
        t = i / n; s = math.sin(2 * math.pi * i / per)
        bob = abs(math.cos(2 * math.pi * i / per)) * (0.22 if run else 0.07)
        ar = arms(s, i) if arms else (s * amp, -s * amp)
        ch.key(f0 + i, loc=(a[0] + dx * t, a[1] + dy * t, a[2] + bob), rot=th, armL=ar[0], armR=ar[1],
               legL=-s * amp, legR=s * amp, body=(R(20 if run else 2), 0, 0), cape=R(35 + 12 * s) if run else R(8),
               head=(0, 0, 0))

def panic(ch, f0, f1, a, b, seed=0):
    r = random.Random(seed)
    gait(ch, f0, f1, a, b, run=True, arms=lambda s, i: (-R(140) + s * R(35), (-R(140)) - s * R(35)))

def idle_at(ch, f0, f1, at, rot=0.0, arms=0.0, head=None):
    for f in range(f0, f1 + 1, 12):
        k = ((f - f0) // 12) % 2
        ch.key(f, loc=at, rot=rot, armL=R(4 + 3 * k) + arms, armR=R(-4 - 3 * k) + arms, legL=0, legR=0,
               head=head if head else (R(2 * k), 0, 0), body=(0, 0, 0))

def pose_at(ch, f, at, rot=0.0, armL=0.0, armR=0.0, legL=0.0, legR=0.0, head=None, body=0.0):
    ch.key(f, loc=at, rot=rot, armL=armL, armR=armR, legL=legL, legR=legR, head=head if head else (0, 0, 0), body=(body, 0, 0))

def cheer(ch, f0, f1, at, rot=0.0, period=10):
    for i in range(0, f1 - f0 + 1, 2):
        s = math.sin(2 * math.pi * i / period); j = max(0, s)
        ch.key(f0 + i, loc=(at[0], at[1], at[2] + j * 0.9), rot=rot, armL=(0, R(150) - R(20) * s, 0), armR=(0, -R(150) + R(20) * s, 0),
               legL=-j * R(25), legR=j * R(25), head=(R(-10), 0, 0), body=(0, 0, 0))

def wave(ch, f0, f1, at, rot=0.0, period=8):
    for i in range(0, f1 - f0 + 1, 2):
        s = math.sin(2 * math.pi * i / period)
        ch.key(f0 + i, loc=at, rot=rot, armL=R(4), armR=(0, -R(140) + R(25) * s, 0), legL=0, legR=0, head=(0, 0, R(5) * s), body=(0, 0, 0))

def flail(ch, f0, f1, at, rot=0.0, period=6, rock=0.0):
    for i in range(0, f1 - f0 + 1, 2):
        s = math.sin(2 * math.pi * i / period)
        ch.key(f0 + i, loc=(at[0] + rock * s, at[1], at[2]), rot=rot + rock * 0.4 * s,
               armL=(R(-80) * (1 + s) / 1.0, R(120) + R(25) * s, 0), armR=(R(-80) * (1 - s), -R(120) - R(25) * s, 0),
               legL=R(10) * s, legR=-R(10) * s, head=(0, 0, R(10) * s), body=(0, 0, 0))

def crate(parent, loc, size=(0.9, 0.9, 0.9), col=(0.55, 0.36, 0.16)):
    b = box(loc, size, M(col, rough=0.8), parent, bevel=0.03)
    box((0, 0, 0), (size[0] + 0.03, size[1] * 0.2, size[2] + 0.03), M((0.35, 0.22, 0.1), rough=0.8), b)
    return b

def sparkle(at, f0, col=GOLD, k=12, spread=1.4, rise=2.2, seed=1):
    r = random.Random(seed)
    for i in range(k):
        o = box(at, (0.16, 0.16, 0.16), emat(col, 3.0), None)
        p = (at[0] + r.uniform(-spread, spread), at[1] + r.uniform(-spread, spread) * 0.5, at[2] + r.uniform(0.6, rise))
        kf(o, 0, scl=(0.001,) * 3); kf(o, f0, loc=at, scl=(0.001,) * 3); kf(o, f0 + 2, scl=(1, 1, 1))
        kf(o, f0 + 16, loc=p, scl=(0.001,) * 3)

def orb(src, dst, f0, f1, col=GOLD, size=0.28, arc=2.0):
    o = box(src, (size, size, size), emat(col, 3.5), None)
    kf(o, 0, scl=(0.001,) * 3); kf(o, f0, loc=src, scl=(0.001,) * 3); kf(o, f0 + 2, scl=(1, 1, 1))
    for i in range(0, f1 - f0 + 1, 2):
        t = i / (f1 - f0)
        kf(o, f0 + i, loc=(lerp(src[0], dst[0], t), lerp(src[1], dst[1], t), lerp(src[2], dst[2], t) + math.sin(math.pi * t) * arc))
    kf(o, f1, scl=(1, 1, 1)); kf(o, f1 + 2, scl=(0.001,) * 3)

# ---------------------------------------------------------------- cast
SHIRTS = [(0.85, 0.3, 0.3), (0.3, 0.7, 0.35), (0.9, 0.75, 0.2), (0.55, 0.35, 0.75), (0.2, 0.6, 0.8), (0.9, 0.5, 0.15), (0.8, 0.4, 0.6), (0.35, 0.8, 0.7)]
HAIRS = [None, (0.15, 0.1, 0.05), (0.6, 0.4, 0.15), (0.05, 0.05, 0.05), None]

def npc(i):
    r = random.Random(i * 7 + 3)
    return person(f'npc{i}', SHIRTS[i % 8], (0.15 + r.random() * 0.25, 0.15 + r.random() * 0.2, 0.25 + r.random() * 0.3),
                  hair=HAIRS[i % 5], cap=((0.9, 0.2, 0.2) if i % 7 == 3 else None))

def me(): return person('me', (0.5, 0.5, 0.52), (0.3, 0.3, 0.32), hair=(0.25, 0.17, 0.1))
def baker(): return person('baker', (0.96, 0.96, 0.96), (0.4, 0.4, 0.46), cap=(0.97, 0.97, 0.97))
def mayor(): return person('mayor', (0.1, 0.25, 0.8), (0.1, 0.1, 0.22), cap=(0.05, 0.05, 0.07), cape=(0.75, 0.1, 0.1))
def oldman():
    c = person('oldman', (0.5, 0.42, 0.3), (0.35, 0.35, 0.38), hair=(0.92, 0.92, 0.92))
    box((0, -0.25, -0.2), (0.1, 0.1, 1.9), M((0.35, 0.22, 0.1), rough=0.8), c.armR)
    return c
def kid():
    c = person('kid', (0.2, 0.75, 0.3), (0.2, 0.25, 0.5), cap=(0.9, 0.2, 0.2)); c.root.scale = (0.62, 0.62, 0.62); return c

def dog(at, f0, f1, b, color=(0.6, 0.38, 0.18)):
    r = empty(at); m = M(color, rough=0.8)
    box((0, 0, 0.55), (0.55, 1.1, 0.5), m, r, bevel=0.03); h = box((0, -0.65, 0.85), (0.42, 0.42, 0.42), m, r, bevel=0.03)
    box((0, -0.9, 0.8), (0.22, 0.2, 0.2), M((0.1, 0.07, 0.05)), r); box((0.0, 0.6, 0.85), (0.1, 0.5, 0.1), m, r)
    legs = []
    for sx in (-0.2, 0.2):
        for sy in (-0.4, 0.4): legs.append(empty((sx, sy, 0.45), r)); box((0, 0, -0.22), (0.14, 0.14, 0.44), m, legs[-1])
    th = math.atan2(b[0] - at[0], -(b[1] - at[1])); n = f1 - f0
    for i in range(0, n + 1, 2):
        t = i / n; s = math.sin(2 * math.pi * i / 6)
        kf(r, f0 + i, loc=(lerp(at[0], b[0], t), lerp(at[1], b[1], t), abs(s) * 0.2), rot=(0, 0, th))
        for j, lg in enumerate(legs): kf(lg, f0 + i, rot=((s if j % 2 == 0 else -s) * R(50), 0, 0))
    return r

def setup(night=False, lights=True, sky=None):
    reset(); L = town(night=night, lights_on=lights)
    return L

def sun_sweep(n, a0=(25, 0, -60), a1=(25, 0, 60), e0=4.0, e1=1.0):
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'SUN':
            kf(o, 0, rot=tuple(R(v) for v in a0)); kf(o, n, rot=tuple(R(v) for v in a1))
            o.data.energy = e0; o.data.keyframe_insert('energy', frame=0); o.data.energy = e1; o.data.keyframe_insert('energy', frame=n)

def lights_out(f, dur=6, keep=0.0):
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'POINT':
            e = o.data.energy; o.data.energy = e; o.data.keyframe_insert('energy', frame=max(0, f - dur))
            o.data.energy = e * keep; o.data.keyframe_insert('energy', frame=f)
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b = m.node_tree.nodes.get('Principled BSDF')
        if b and b.inputs['Emission Strength'].default_value >= 3 and m.name not in ('em',):
            i = b.inputs['Emission Strength']; v = i.default_value
            i.default_value = v; i.keyframe_insert('default_value', frame=max(0, f - dur))
            i.default_value = 0.0; i.keyframe_insert('default_value', frame=f)

def warm_light(loc, energy=400, col=(1.0, 0.7, 0.35), size=1.0):
    return light('POINT', loc, energy, col, size=size)

def fence(y, x0, x1, h=1.6, col=(0.93, 0.93, 0.9)):
    x = x0
    while x <= x1:
        box((x, y, h / 2), (0.16, 0.1, h), M(col, rough=0.8)); x += 0.45
    for z in (0.5, 1.2): box(((x0 + x1) / 2, y, z), (x1 - x0, 0.08, 0.12), M(col, rough=0.8))

def crowd(n, k, seed=1, xr=(-7, 7), yr=(-1.6, 1.8), speed=2.4, tags=True, run=False, hi=60, col=GOLD, start=0):
    r = random.Random(seed); out = []
    for i in range(k):
        ch = npc(seed * 10 + i); x = r.uniform(*xr); y = r.uniform(*yr); d = r.choice([-1, 1])
        dist = speed * n / 30 * r.uniform(0.7, 1.3) * d * (2.2 if run else 1)
        if run: panic(ch, start, n, (x, y, 0), (x + dist, y + r.uniform(-1, 1), 0))
        else: gait(ch, start, n, (x, y, 0), (x + dist, y, 0))
        face(ch, 0, 'shock' if run else 'smile'); t = None
        if tags: t = Tag(ch, val=str(r.randint(2, hi)), col=col)
        out.append((ch, t))
    return out

def text3d(txt, loc, size=1.0, col=(1, 1, 1), strength=2.5, rot=(R(90), 0, 0)):
    cu = bpy.data.curves.new('b', 'FONT'); cu.body = txt; cu.size = size; cu.extrude = 0.06; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    o = bpy.data.objects.new('b', cu); o.data.materials.append(emat(col, strength)); o.location = loc; o.rotation_euler = rot; link(o); return o

def standing(n, k, seed, xr, yr, rot=0.0, mood='smile', tag=None, col=GOLD, hi=60):
    r = random.Random(seed); out = []
    for i in range(k):
        ch = npc(seed * 10 + i); x = r.uniform(*xr); y = r.uniform(*yr)
        idle_at(ch, r.randint(0, 6), n, (x, y, 0), rot + r.uniform(-0.3, 0.3)); face(ch, 0, mood)
        t = Tag(ch, val=str(r.randint(2, hi)), col=col) if tag else None
        out.append((ch, t))
    return out

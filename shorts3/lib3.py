"""Roblox-style avatar model (Char2). Same rig/pivots as blocky_toolkit.Char, so all animation code keeps working.
import lib3  -> patches lib2.Char so person()/me()/npc() etc. build the new avatars."""
import sys, os, math, random, zlib
sys.path.insert(0, '/home/user/funbooks/shorts2'); sys.path.insert(0, '/home/user/funbooks/shorts')
import bpy, bmesh
import blocky_toolkit as bt
from blocky_toolkit import M, box, empty, link
import lib2
R = math.radians
T3 = os.path.dirname(os.path.abspath(__file__)) + '/tex/'

SKINS = [(1.0, 0.76, 0.58), (0.92, 0.68, 0.48), (0.76, 0.52, 0.36), (0.52, 0.33, 0.22), (0.33, 0.2, 0.13), (0.98, 0.84, 0.72)]
HAIRC = [(0.06, 0.05, 0.05), (0.22, 0.13, 0.07), (0.5, 0.3, 0.12), (0.85, 0.65, 0.25), (0.85, 0.3, 0.45), (0.3, 0.2, 0.15), (0.6, 0.2, 0.12)]
DENIM = [(0.2, 0.28, 0.5), (0.25, 0.33, 0.55), (0.15, 0.2, 0.35), (0.35, 0.4, 0.5)]

def dk(c, k=0.7): return tuple(v * k for v in c)
def lt(c, k=1.25): return tuple(min(1, v * k) for v in c)
def mt(c, rough=0.75): return M(tuple(c), rough=rough)

def sph(loc, r, mat, parent, sc=(1, 1, 1), seg=(10, 7)):
    me = bpy.data.meshes.new('s'); bm = bmesh.new()
    try: bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=r)
    except TypeError: bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], diameter=r)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('s', me); o.location = loc; o.scale = sc; o.data.materials.append(mat); o.parent = parent; return link(o)

def bx(loc, size, col, parent, bev=0.04, rough=0.75):
    return box(loc, size, mt(col, rough), parent, bevel=bev)

PRESET = {
    'me':      dict(style='hoodie', bottom='jeans', skin=2, hairstyle='curly', hairc=(0.14, 0.09, 0.05), pants=(0.2, 0.28, 0.5), shirt=(0.55, 0.56, 0.6)),
    'baker':   dict(style='chef', bottom='pants', skin=0, hairstyle='short', hairc=(0.3, 0.18, 0.1), hat='chef', mustache=True),
    'mayor':   dict(style='suit', bottom='pants', skin=1, hairstyle='short', hairc=(0.2, 0.2, 0.22), hat='top', pants=(0.08, 0.08, 0.16)),
    'oldman':  dict(style='cardigan', bottom='pants', skin=0, hairstyle='old', hairc=(0.93, 0.93, 0.93), glasses=True, pants=(0.35, 0.33, 0.3)),
    'kid':     dict(style='hoodie', bottom='jeans', skin=3, hairstyle='short', hairc=(0.05, 0.05, 0.05), hat='cap'),
}

class Char2(bt.Char):
    def __init__(self, name, shirt, pants, skin=None, hair=None, face='r', cap=None, cape=None, shoes=None, **kw):
        self.name = name; self.facepre = 'r'
        rnd = random.Random(zlib.crc32(name.encode()))
        P = dict(PRESET.get(name, {}))
        if name not in PRESET:   # random townsperson
            P = dict(style=rnd.choice(['hoodie', 'hoodie', 'tee', 'jacket', 'tee']), bottom=rnd.choice(['jeans', 'jeans', 'shorts', 'pants']),
                     skin=rnd.randrange(len(SKINS)), hairstyle=rnd.choice(['short', 'curly', 'long', 'spiky', 'bun', 'twin', 'short', 'ponytail']),
                     hairc=rnd.choice(HAIRC), glasses=rnd.random() < 0.18, hat=('cap' if cap else None))
        P.update(kw)
        shirt = P.get('shirt', shirt); pants = P.get('pants', pants)
        skin_c = SKINS[P['skin']]
        style, bottom = P['style'], P['bottom']
        self.root = empty(name=name)
        sk = mt(skin_c, 0.65); sh_ = tuple(shirt); dkc = dk(sh_, 0.78)
        shoe_c = shoes or rnd.choice([(0.96, 0.96, 0.97), (0.96, 0.96, 0.97), (0.85, 0.15, 0.12), (0.12, 0.12, 0.14), (0.2, 0.45, 0.9)])
        if name in PRESET: shoe_c = (0.96, 0.96, 0.97) if name != 'mayor' else (0.08, 0.08, 0.1)
        # ---------------- legs
        self.legL = empty((-0.25, 0, 1.0), self.root); self.legR = empty((0.25, 0, 1.0), self.root)
        for s, lg in ((-1, self.legL), (1, self.legR)):
            if bottom == 'shorts':
                bx((0, 0, -0.26), (0.54, 0.54, 0.56), pants, lg, 0.06); bx((0, 0, -0.66), (0.42, 0.42, 0.4), skin_c, lg, 0.03)
                bx((0, 0, -0.74), (0.45, 0.45, 0.14), (0.97, 0.97, 0.97), lg, 0.02)
            elif bottom == 'jeans':
                dn = pants if name in PRESET else tuple(DENIM[rnd.randrange(4)])
                bx((0, 0, -0.42), (0.52, 0.52, 0.84), dn, lg, 0.07)
                bx((0, 0, -0.78), (0.6, 0.6, 0.3), dn, lg, 0.06)            # baggy flare
                bx((s * 0.27, 0, -0.42), (0.03, 0.04, 0.84), lt(dn, 1.5), lg, 0.0)   # seam
                bx((0, 0, -0.9), (0.62, 0.62, 0.05), dk(dn, 0.6), lg, 0.0)    # hem
            else:
                bx((0, 0, -0.45), (0.5, 0.5, 0.9), pants, lg, 0.06)
                bx((0, -0.26, -0.45), (0.04, 0.02, 0.85), lt(pants, 1.3), lg, 0.0)  # crease
            # sneakers
            bx((0, -0.1, -0.95), (0.54, 0.72, 0.13), (0.97, 0.97, 0.97), lg, 0.05)            # sole
            bx((0, -0.08, -0.85), (0.5, 0.62, 0.1), shoe_c, lg, 0.05)                           # upper
            bx((0, -0.28, -0.84), (0.46, 0.2, 0.1), lt(shoe_c, 1.1) if shoe_c[0] < 0.9 else (0.88, 0.88, 0.9), lg, 0.04)   # toe cap
        # ---------------- torso
        self.torso = box((0, 0, 1.5), (1.0, 0.5, 1.0), mt(sh_, 0.8), self.root, bevel=0.07)
        T = self.torso
        if style == 'hoodie':
            bx((0, 0, -0.45), (1.04, 0.54, 0.14), dkc, T, 0.03)                                  # rib hem
            bx((0, -0.265, -0.15), (0.64, 0.03, 0.3), dk(sh_, 0.86), T, 0.01)                    # pocket
            bx((0, -0.27, 0.05), (0.035, 0.02, 0.9), (0.8, 0.8, 0.84), T, 0.0)                   # zipper
            bx((0, -0.2, 0.43), (0.5, 0.14, 0.16), (0.96, 0.96, 0.96), T, 0.03)                  # undershirt
            bx((0, 0.32, 0.4), (0.82, 0.24, 0.26), dk(sh_, 0.9), T, 0.08)                       # hood
            for sx in (-0.13, 0.13): bx((sx, -0.275, 0.18), (0.035, 0.02, 0.32), (0.97, 0.97, 0.97), T, 0.0)   # strings
        elif style == 'tee':
            bx((0, -0.18, 0.47), (0.44, 0.16, 0.1), dkc, T, 0.03)                                # collar
            bx((0, -0.255, 0.1), (0.9, 0.02, 0.16), lt(sh_, 1.35), T, 0.0)                       # chest stripe
        elif style == 'jacket':
            bx((0, -0.27, 0.02), (0.05, 0.02, 0.95), (0.85, 0.85, 0.88), T, 0.0)
            bx((0, -0.2, 0.46), (0.6, 0.16, 0.14), dkc, T, 0.04)
            for sx in (-0.28, 0.28): bx((sx, -0.265, -0.2), (0.28, 0.03, 0.24), dk(sh_, 0.82), T, 0.01)
            bx((0, -0.2, 0.38), (0.3, 0.12, 0.2), (0.95, 0.95, 0.95), T, 0.02)
        elif style == 'suit':
            bx((0, -0.26, 0.2), (0.34, 0.03, 0.62), (0.97, 0.97, 0.97), T, 0.01)                 # shirt
            bx((0, -0.285, 0.12), (0.1, 0.02, 0.6), (0.8, 0.1, 0.1), T, 0.0)                     # tie
            bx((0, -0.28, 0.43), (0.16, 0.03, 0.12), (0.8, 0.1, 0.1), T, 0.0)
            for s in (-1, 1): bx((s * 0.2, -0.265, 0.2), (0.18, 0.03, 0.66), dk(sh_, 0.8), T, 0.01)   # lapels
            for k in range(2): bx((0, -0.285, -0.1 - 0.2 * k), (0.07, 0.02, 0.07), (0.95, 0.8, 0.2), T, 0.0)
        elif style == 'chef':
            for sx in (-0.17, 0.17):
                for k in range(4): bx((sx, -0.27, 0.32 - 0.24 * k), (0.09, 0.02, 0.09), (0.55, 0.55, 0.6), T, 0.0)
            bx((0, -0.18, 0.47), (0.44, 0.16, 0.1), (0.85, 0.15, 0.15), T, 0.04)                 # neckerchief
            bx((0, -0.275, -0.05), (0.85, 0.02, 0.04), (0.8, 0.8, 0.84), T, 0.0)
        elif style == 'cardigan':
            bx((0, -0.2, 0.3), (0.38, 0.16, 0.42), (0.95, 0.93, 0.88), T, 0.03)                  # inner shirt
            for k in range(4): bx((0, -0.27, 0.2 - 0.22 * k), (0.07, 0.02, 0.07), (0.25, 0.15, 0.08), T, 0.0)
            for sx in (-0.3, 0.3): bx((sx, -0.265, -0.2), (0.24, 0.03, 0.26), dk(sh_, 0.85), T, 0.01)
            bx((0, -0.26, 0.42), (0.5, 0.08, 0.08), dk(sh_, 0.8), T, 0.0)
        # ---------------- arms
        self.armL = empty((-0.75, 0, 1.92), self.root); self.armR = empty((0.75, 0, 1.92), self.root)
        for ar in (self.armL, self.armR):
            if style == 'tee':
                bx((0, 0, -0.2), (0.5, 0.5, 0.36), sh_, ar, 0.05); bx((0, 0, -0.62), (0.42, 0.42, 0.7), skin_c, ar, 0.05)
            else:
                bx((0, 0, -0.38), (0.5, 0.5, 0.62), sh_, ar, 0.07)
                bx((0, 0, -0.68), (0.53, 0.53, 0.13), dkc if style != 'suit' else dk(sh_, 0.85), ar, 0.03)   # cuff
                bx((0, 0, -0.88), (0.4, 0.4, 0.3), skin_c, ar, 0.06)
                if style == 'suit': bx((0, -0.22, -0.7), (0.3, 0.04, 0.08), (0.97, 0.97, 0.97), ar, 0.0)
        # ---------------- head (rounded) + face
        self.head = empty((0, 0, 2.0), self.root)
        H = box((0, 0, 0.44), (0.86, 0.8, 0.84), sk, self.head, bevel=0.15); H.modifiers[0].segments = 4
        fn = self._face_plane((0, -0.405, 0.43), 0.68)
        # ears
        for s in (-1, 1): bx((s * 0.44, 0.02, 0.42), (0.07, 0.16, 0.2), skin_c, self.head, 0.02)
        self._hair(P['hairstyle'], P.get('hairc') if name in PRESET else (hair or P['hairc']), rnd)
        if P.get('hat') == 'chef' or (name == 'baker' and cap):
            hm = mt((0.98, 0.98, 0.98), 0.9); bx((0, 0.02, 0.85), (0.9, 0.88, 0.14), (0.98, 0.98, 0.98), self.head, 0.04)
            for dx, dy, r in ((0, 0, 0.3), (-0.22, 0.02, 0.24), (0.22, 0.02, 0.24), (0, 0.18, 0.22), (0, -0.16, 0.22)): sph((dx, dy, 1.2), r, hm, self.head)
        elif P.get('hat') == 'top':
            bx((0, 0.0, 0.86), (1.08, 1.04, 0.07), (0.06, 0.06, 0.08), self.head, 0.02); bx((0, 0.0, 1.17), (0.72, 0.7, 0.55), (0.06, 0.06, 0.08), self.head, 0.05)
            bx((0, 0.0, 0.93), (0.74, 0.72, 0.1), (0.75, 0.1, 0.1), self.head, 0.01)
        elif P.get('hat') == 'cap':
            cc = cap or (0.85, 0.2, 0.2)
            bx((0, 0.03, 0.84), (0.92, 0.88, 0.24), cc, self.head, 0.1); bx((0, -0.56, 0.76), (0.72, 0.5, 0.06), dk(cc, 0.85), self.head, 0.03)
        if P.get('glasses'):
            gm = M((0.08, 0.08, 0.1), rough=0.4)
            for s in (-1, 1):
                box((s * 0.19, -0.44, 0.45), (0.27, 0.02, 0.025), gm, self.head); box((s * 0.19, -0.44, 0.33), (0.27, 0.02, 0.025), gm, self.head)
                box((s * 0.32, -0.44, 0.39), (0.025, 0.02, 0.14), gm, self.head); box((s * 0.06, -0.44, 0.39), (0.025, 0.02, 0.14), gm, self.head)
            box((0, -0.44, 0.44), (0.1, 0.02, 0.025), gm, self.head)
        if P.get('mustache'): bx((0, -0.42, 0.18), (0.34, 0.05, 0.06), dk(P['hairc'], 0.8), self.head, 0.02)
        # ---------------- cape (mayor sash/cape)
        if cape:
            self.cape = empty((0, 0.27, 1.95), self.root)
            box((0, 0.04, -0.58), (1.0, 0.08, 1.2), M(cape, rough=0.6), self.cape, bevel=0.02)
            box((0, -0.0, 0.0), (1.08, 0.12, 0.1), M((0.95, 0.8, 0.2), rough=0.4, metal=0.5), self.cape)
        self.parts = [self.root, self.legL, self.legR, self.armL, self.armR, self.head, self.torso] + ([self.cape] if cape else [])
        self._bake()


    # ---- merge each rigid part's boxes into ONE mesh (huge render speedup)
    def _bake(self):
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        parts = [self.legL, self.legR, self.armL, self.armR, self.head, self.torso] + ([self.cape] if hasattr(self, 'cape') else [])
        for part in parts:
            srcs = []
            def walk(o):
                for c in o.children:
                    if c.type == 'MESH' and c is not self.face: srcs.append(c)
                    if c is not self.face and c.type == 'MESH': walk(c)
                    elif c.type == 'EMPTY': pass
            walk(part)
            if part.type == 'MESH': srcs.insert(0, part)
            if not srcs: continue
            inv = part.matrix_world.inverted(); V, F, SM, MI, mats = [], [], [], [], []
            for o in srcs:
                oe = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(oe, depsgraph=dg); mw = inv @ o.matrix_world
                off = len(V); V += [tuple(mw @ v.co) for v in me.vertices]
                mat = me.materials[0] if len(me.materials) else None
                if mat not in mats: mats.append(mat)
                mi = mats.index(mat)
                for p in me.polygons: F.append([off + i for i in p.vertices]); SM.append(p.use_smooth); MI.append(mi)
                bpy.data.meshes.remove(me)
            nm = bpy.data.meshes.new('merged'); nm.from_pydata(V, [], F)
            for m_ in mats: nm.materials.append(m_)
            for i, p in enumerate(nm.polygons): p.use_smooth = SM[i]; p.material_index = MI[i]
            nm.update()
            for o in srcs:
                if o is part: continue
            keep = part if part.type == 'MESH' else None
            for o in reversed(srcs):
                if o is not part: bpy.data.objects.remove(o)
            if part.type == 'MESH':
                part.modifiers.clear(); part.data = nm
            else:
                mo = bpy.data.objects.new('mergedpart', nm); mo.parent = part; link(mo)

    # ---- face plane with alpha
    def _face_plane(self, loc, size):
        me = bpy.data.meshes.new('p'); w = h = size / 2
        me.from_pydata([(-w, -h, 0), (w, -h, 0), (w, h, 0), (-w, h, 0)], [], [(0, 1, 2, 3)])
        me.uv_layers.new(); uv = me.uv_layers[0].data
        for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv[i].uv = c
        o = bpy.data.objects.new('face', me); o.location = loc; o.rotation_euler = (R(90), 0, 0)
        m = bpy.data.materials.new('face'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(T3 + 'r_smile.png', check_existing=True); t.interpolation = 'Linear'
        nt.links.new(t.outputs[0], b.inputs['Base Color']); nt.links.new(t.outputs[1], b.inputs['Alpha']); b.inputs['Roughness'].default_value = 0.7
        o.data.materials.append(m); o.parent = self.head; link(o); o['tex'] = t.name; self.face = o

    def set_face(self, mood):
        path = T3 + 'r_' + (mood if os.path.exists(T3 + f'r_{mood}.png') else 'smile') + '.png'
        t = self.face.data.materials[0].node_tree.nodes[self.face['tex']]; t.image = bpy.data.images.load(path, check_existing=True)

    # ---- hair
    def _hair(self, st, col, rnd):
        hm = mt(col, 0.9); hd = self.head
        if st == 'bald': return
        if st == 'old':   # sides + back only
            bx((0, 0.34, 0.55), (0.9, 0.2, 0.5), col, hd, 0.06)
            for s in (-1, 1): bx((s * 0.44, 0.05, 0.5), (0.1, 0.5, 0.36), col, hd, 0.04)
            return
        bx((0, 0.03, 0.82), (0.92, 0.86, 0.18), col, hd, 0.07)                                  # top cap
        if st == 'curly':
            r = random.Random(5)
            for i in range(26):
                a = r.uniform(0, 2 * math.pi); rr = r.uniform(0.15, 0.4); z = r.uniform(0.78, 1.0)
                if r.random() < 0.35: a = r.uniform(-R(115), R(115)); rr = 0.43; z = r.uniform(0.5, 0.9)
                sph((math.sin(a) * rr, math.cos(a) * rr * 0.9, z), r.uniform(0.11, 0.17), hm, hd, seg=(7, 5))
            bx((0, 0.38, 0.5), (0.86, 0.14, 0.5), col, hd, 0.05)
            for s in (-1, 1): bx((s * 0.45, 0.1, 0.62), (0.08, 0.5, 0.36), col, hd, 0.03)
        elif st == 'short':
            bx((0, 0.38, 0.55), (0.88, 0.12, 0.5), col, hd, 0.05)
            for s in (-1, 1): bx((s * 0.45, 0.1, 0.62), (0.08, 0.5, 0.36), col, hd, 0.03)
            bx((0, -0.38, 0.88), (0.84, 0.1, 0.1), col, hd, 0.03)
        elif st == 'spiky':
            for i, x in enumerate((-0.32, -0.16, 0, 0.16, 0.32)):
                o = bx((x, -0.05, 1.0 + 0.04 * (i % 2)), (0.16, 0.16, 0.28), col, hd, 0.02); o.rotation_euler = (R(8 * (i - 2)), 0, R(10 * (i - 2)))
            bx((0, 0.38, 0.55), (0.88, 0.12, 0.5), col, hd, 0.05)
        elif st in ('long', 'ponytail'):
            bx((0, 0.4, 0.3 if st == 'long' else 0.5), (0.94, 0.16, 1.3 if st == 'long' else 0.7), col, hd, 0.06)
            for s in (-1, 1): bx((s * 0.46, 0.12, 0.3 if st == 'long' else 0.6), (0.1, 0.5, 0.9 if st == 'long' else 0.4), col, hd, 0.04)
            bx((0, -0.38, 0.88), (0.84, 0.12, 0.12), col, hd, 0.03)
            if st == 'ponytail': sph((0, 0.55, 0.7), 0.22, hm, hd, (0.7, 0.7, 1.7))
        elif st == 'bun':
            sph((0, 0.15, 1.1), 0.27, hm, hd); bx((0, 0.38, 0.55), (0.88, 0.12, 0.5), col, hd, 0.05)
            for s in (-1, 1): bx((s * 0.45, 0.1, 0.62), (0.08, 0.5, 0.36), col, hd, 0.03)
        elif st == 'twin':
            for s in (-1, 1):
                sph((s * 0.58, 0.1, 0.75), 0.22, hm, hd, (1, 1, 1.3)); bx((s * 0.45, 0.1, 0.62), (0.08, 0.5, 0.4), col, hd, 0.03)
            bx((0, 0.38, 0.55), (0.88, 0.12, 0.5), col, hd, 0.05)

def install():
    lib2.Char = Char2
install()

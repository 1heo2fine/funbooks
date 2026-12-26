"""Blocky town toolkit for Cycles (bpy). Characters face -y at rotation 0."""
import bpy, math, random
R = math.radians
import os
TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex') + '/'
_mats = {}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 6
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
    sc.cycles.transmission_bounces = 0; sc.cycles.volume_bounces = 0; sc.cycles.transparent_max_bounces = 2
    sc.cycles.use_adaptive_sampling = True
    sc.render.resolution_x = 540; sc.render.resolution_y = 960; sc.render.resolution_percentage = 100
    sc.render.fps = 30
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
    try:
        sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    except Exception:
        sc.view_settings.view_transform = 'Filmic'
    sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.use_persistent_data = True
    return sc

def M(col, emit=0.0, rough=0.6, metal=0.0, img=None, name=None):
    key = (tuple(round(c, 3) for c in col), emit, rough, metal, img, name)
    if key in _mats: return _mats[key]
    m = bpy.data.materials.new(name or 'm'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); t.interpolation = 'Closest'
        nt.links.new(t.outputs[0], b.inputs['Base Color'])
        m['tex'] = t.name
    _mats[key] = m
    return m

def link(o):
    bpy.context.scene.collection.objects.link(o); return o

def box(loc, size, mat, parent=None, name='b', bevel=0.0):
    me = bpy.data.meshes.new(name)
    sx, sy, sz = (s / 2 for s in size)
    v = [(-sx,-sy,-sz),(sx,-sy,-sz),(sx,sy,-sz),(-sx,sy,-sz),(-sx,-sy,sz),(sx,-sy,sz),(sx,sy,sz),(-sx,sy,sz)]
    f = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); o.location = loc; o.data.materials.append(mat)
    if parent: o.parent = parent
    if bevel:
        mod = o.modifiers.new('bv', 'BEVEL'); mod.width = bevel; mod.segments = 2
    return link(o)

def empty(loc=(0,0,0), parent=None, name='e'):
    o = bpy.data.objects.new(name, None); o.location = loc
    if parent: o.parent = parent
    return link(o)

def plane_img(loc, size, img, parent=None, rot=(R(90),0,0), emit=0.0):
    me = bpy.data.meshes.new('p'); w, h = size[0]/2, size[1]/2
    me.from_pydata([(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)], [], [(0,1,2,3)])
    me.uv_layers.new(); uv = me.uv_layers[0].data
    for i, c in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv[i].uv = c
    o = bpy.data.objects.new('p', me); o.location = loc; o.rotation_euler = rot
    m = bpy.data.materials.new('face'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); t.interpolation = 'Closest'
    nt.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.7
    if emit:
        nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    o.data.materials.append(m)
    if parent: o.parent = parent
    link(o); o['tex'] = t.name
    return o

class Char:
    """Root at feet. Parts: hips pivot, torso, head pivot, arm pivots (shoulders), leg pivots (hips)."""
    def __init__(self, name, shirt, pants, skin=(1.0,0.78,0.55), hair=None, face='n', cap=None, cape=None, shoes=(0.1,0.1,0.12)):
        self.name = name; self.facepre = face
        self.root = empty(name=name)
        ms, mp, mk = M(shirt, rough=0.8), M(pants, rough=0.8), M(skin, rough=0.7)
        self.legL = empty((-0.25, 0, 1.0), self.root); self.legR = empty((0.25, 0, 1.0), self.root)
        for lg in (self.legL, self.legR):
            box((0, 0, -0.45), (0.46, 0.46, 0.9), mp, lg, bevel=0.02)
            box((0, -0.03, -0.93), (0.48, 0.52, 0.14), M(shoes), lg)
        self.torso = box((0, 0, 1.5), (1.0, 0.5, 1.0), ms, self.root, bevel=0.03)
        self.armL = empty((-0.75, 0, 1.92), self.root); self.armR = empty((0.75, 0, 1.92), self.root)
        for ar in (self.armL, self.armR):
            box((0, 0, -0.4), (0.44, 0.44, 0.62), ms, ar, bevel=0.02)
            box((0, 0, -0.86), (0.42, 0.42, 0.32), mk, ar, bevel=0.02)
        self.head = empty((0, 0, 2.0), self.root)
        box((0, 0, 0.36), (0.72, 0.72, 0.72), mk, self.head, bevel=0.06)
        self.face = plane_img((0, -0.365, 0.36), (0.66, 0.66), TEX + face + '_smile.png', self.head,
                              emit=(1.5 if face == 'g' else 0.0))
        if hair: box((0, 0.05, 0.74), (0.78, 0.7, 0.16), M(hair, rough=0.9), self.head, bevel=0.03); box((0, 0.36, 0.5), (0.78, 0.1, 0.5), M(hair, rough=0.9), self.head)
        if cap:
            box((0, 0.02, 0.76), (0.8, 0.8, 0.2), M(cap, rough=0.8), self.head, bevel=0.05)
            box((0, -0.52, 0.68), (0.74, 0.4, 0.06), M(cap, rough=0.8), self.head)
        if cape:
            self.cape = empty((0, 0.27, 1.95), self.root)
            box((0, 0.02, -0.55), (0.95, 0.06, 1.15), M(cape, rough=0.7), self.cape)
        self.parts = [self.root, self.legL, self.legR, self.armL, self.armR, self.head, self.torso] + ([self.cape] if cape else [])

    def set_face(self, mood):
        img = TEX + self.facepre + '_' + mood + '.png'
        m = self.face.data.materials[0]; t = m.node_tree.nodes[self.face['tex']]
        t.image = bpy.data.images.load(img, check_existing=True)

    def key(self, f, loc=None, rot=None, armL=None, armR=None, legL=None, legR=None, head=None, body=None, cape=None):
        r = self.root
        if loc is not None: r.location = loc; r.keyframe_insert('location', frame=f)
        if rot is not None or body is not None:
            bx = body[0] if body else 0; r.rotation_euler = (bx, 0, rot if rot is not None else r.rotation_euler[2]); r.keyframe_insert('rotation_euler', frame=f)
        for part, v in ((self.armL, armL), (self.armR, armR), (self.legL, legL), (self.legR, legR), (self.head, head)):
            if v is not None:
                part.rotation_euler = v if isinstance(v, tuple) else (v, 0, 0); part.keyframe_insert('rotation_euler', frame=f)
        if cape is not None and hasattr(self, 'cape'):
            self.cape.rotation_euler = (cape, 0, 0); self.cape.keyframe_insert('rotation_euler', frame=f)

    def idle(self, f0, f1, at, rot=0.0, arms=0.0):
        """gentle breathing idle"""
        for f in range(f0, f1 + 1, 12):
            k = ((f - f0) // 12) % 2
            self.key(f, loc=at, rot=rot, armL=R(4 + 3 * k) + arms, armR=R(-4 - 3 * k) + arms, legL=0, legR=0, head=(R(2 * k), 0, 0))

    def walk(self, f0, f1, a, b, speed=1.0, run=False):
        """walk from a to b, facing travel direction"""
        dx, dy = b[0] - a[0], b[1] - a[1]
        th = math.atan2(dx, -dy)  # faces (sin th, -cos th)
        n = f1 - f0; amp = R(55 if run else 30); per = 10 if run else 16
        for i in range(0, n + 1, 2):
            t = i / n; f = f0 + i
            s = math.sin(2 * math.pi * i / per)
            bob = abs(math.cos(2 * math.pi * i / per)) * (0.12 if run else 0.06)
            self.key(f, loc=(a[0] + dx * t, a[1] + dy * t, a[2] + bob), rot=th, armL=s * amp, armR=-s * amp,
                     legL=-s * amp, legR=s * amp, body=((R(18) if run else 0), 0, 0), cape=(R(25 + 10 * s) if run else R(6)))

def cam(loc, look, lens=35):
    c = bpy.data.objects.get('CAM')
    if not c:
        c = bpy.data.objects.new('CAM', bpy.data.cameras.new('CAM')); link(c); bpy.context.scene.camera = c
    c.data.lens = lens
    _aim(c, loc, look); return c

def _aim(c, loc, look):
    from mathutils import Vector
    c.location = loc
    d = Vector(look) - Vector(loc)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def cam_move(f0, f1, l0, k0, l1, k1, lens=35, shake=0.0):
    c = cam(l0, k0, lens)
    for f in range(f0, f1 + 1, 2):
        t = (f - f0) / max(1, f1 - f0); t = t * t * (3 - 2 * t)
        loc = [l0[i] + (l1[i] - l0[i]) * t for i in range(3)]
        lk = [k0[i] + (k1[i] - k0[i]) * t for i in range(3)]
        if shake: loc = [v + random.uniform(-shake, shake) for v in loc]
        _aim(c, loc, lk); c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
    return c

def light(kind, loc, energy, color=(1,1,1), rot=(0,0,0), size=0.5):
    d = bpy.data.lights.new('L', kind); d.energy = energy; d.color = color
    if hasattr(d, 'shadow_soft_size'): d.shadow_soft_size = size
    o = bpy.data.objects.new('L', d); o.location = loc; o.rotation_euler = rot; return link(o)

def world(col, strength=1.0):
    w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength

def town(night=False, lights_on=True, seed=4):
    """street along x at y=0..; houses on both sides; lamps; trees."""
    random.seed(seed)
    grass = M((0.18, 0.5, 0.16) if not night else (0.04, 0.09, 0.05), rough=0.95)
    road = M((0.22, 0.22, 0.25) if not night else (0.05, 0.05, 0.07), rough=0.9)
    side = M((0.62, 0.62, 0.6) if not night else (0.12, 0.12, 0.14), rough=0.9)
    box((0, 0, -0.1), (120, 120, 0.2), grass)
    box((0, 0, -0.04), (120, 6, 0.1), road)
    for yy in (-3.6, 3.6): box((0, yy, 0.0), (120, 1.4, 0.2), side)
    for x in range(-50, 51, 4): box((x, 0, 0.02), (1.8, 0.15, 0.02), M((0.9, 0.85, 0.3), rough=0.6))
    wall_cols = [(0.85, 0.55, 0.35), (0.6, 0.75, 0.9), (0.95, 0.85, 0.55), (0.75, 0.5, 0.6), (0.55, 0.8, 0.6), (0.9, 0.9, 0.88)]
    roof_cols = [(0.6, 0.15, 0.12), (0.2, 0.25, 0.45), (0.35, 0.22, 0.15)]
    win_on = M((1.0, 0.8, 0.45), emit=(4.0 if night and lights_on else 0.6 if not night else 0.0), rough=0.3)
    win_off = M((0.05, 0.06, 0.09), rough=0.2)
    wm = win_on if (lights_on or not night) else win_off
    for side_y, face_dir in ((12.5, -1), (-12.5, 1)):
        for x in range(-44, 45, 11):
            w, d, h = random.choice([8, 9]), 6, random.choice([5, 6, 7])
            wc = M(tuple(c * (0.35 if night else 1) for c in random.choice(wall_cols)), rough=0.85)
            box((x, side_y + face_dir * -0 + (3 if face_dir < 0 else -3) * 0, h / 2), (w, d, h), wc, bevel=0.05)
            box((x, side_y, h + 0.4), (w + 0.6, d + 0.6, 0.8), M(tuple(c * (0.4 if night else 1) for c in random.choice(roof_cols)), rough=0.8))
            fy = side_y + face_dir * (d / 2 + 0.02)
            box((x, fy, 1.1), (1.2, 0.08, 2.2), M((0.35, 0.2, 0.1), rough=0.8))
            for wx in (-2.5, 2.5):
                for wz in ([2.0] + ([4.3] if h > 5 else [])):
                    box((x + wx, fy, wz), (1.4, 0.1, 1.2), wm)
    lamps = []
    for x in range(-45, 46, 10):
        for yy in (4.0,):
            box((x, yy, 2.0), (0.18, 0.18, 4.0), M((0.12, 0.12, 0.14), rough=0.5, metal=0.5))
            on = (not night) or lights_on
            box((x, yy, 4.05), (0.6, 0.6, 0.35), M((1.0, 0.85, 0.5), emit=(8 if night and on else 0.2), rough=0.4))
            if night and on: lamps.append(light('POINT', (x, yy, 3.6), 180, (1.0, 0.72, 0.42), size=0.3))
    for x in range(-46, 47, 7):
        for yy in (-18, 18):
            tx = x + random.uniform(-1.5, 1.5)
            box((tx, yy, 1.0), (0.5, 0.5, 2.0), M((0.35, 0.22, 0.1) if not night else (0.08, 0.05, 0.03)))
            box((tx, yy, 2.8), (2.2, 2.2, 2.0), M((0.15, 0.45, 0.15) if not night else (0.03, 0.08, 0.04), rough=0.9), bevel=0.1)
    if night:
        world((0.01, 0.018, 0.06), 1.0)
        light('SUN', (0, 0, 20), 0.5 if lights_on else 0.45, (0.5, 0.62, 1.0), (R(55), R(10), R(-35)), size=0.05)
        light('AREA', (0, -9, 6), 260 if not lights_on else 120, (0.5, 0.62, 1.0), (R(60), 0, 0), size=8)
    else:
        world((0.35, 0.62, 1.0), 1.0)
        light('SUN', (0, 0, 20), 4.0, (1.0, 0.95, 0.85), (R(48), R(12), R(30)), size=0.04)
    return lamps

def render_range(path, f0, f1, step=1):
    sc = bpy.context.scene
    import os
    for f in range(f0, f1 + 1, step):
        out = f'{path}_{f:04d}.jpg'
        if os.path.exists(out): continue
        sc.frame_set(f); sc.render.filepath = out
        bpy.ops.render.render(write_still=True)

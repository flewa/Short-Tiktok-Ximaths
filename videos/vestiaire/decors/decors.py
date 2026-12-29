"""Décors 3D du vestiaire (Blender, moteur Cycles).
Usage : python decors.py <scene|all> <dossier> [echelle 0-1] [echantillons]"""
import bpy, sys, os, math, random
from mathutils import Vector
FONT = os.environ.get('POLICE_E', 'stix.ttf') # STIX Two Text Bold Italic, en .ttf
V = Vector; R = random.Random(7)

# ---------- outils ----------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.use_denoising = True
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.cycles.max_bounces = 5
    s.world = bpy.data.worlds.new('w'); R.seed(7); return s
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)
def N(m, t, **kw):
    n = m.node_tree.nodes.new(t)
    for k, v in kw.items():
        if k[0] == '_': setattr(n, k[1:], v)
    return n
def base(name, rough=.7):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = rough
    return m, b, m.node_tree.links.new
def ramp(m, cols):
    r = N(m, 'ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(cols): e.new(.5)
    for i, c in enumerate(cols): e[i].position = i / (len(cols) - 1); e[i].color = srgb(c)
    return r
def bump(m, b, l, out, k=.25, d=.05):
    n = N(m, 'ShaderNodeBump'); n.inputs['Strength'].default_value = k; n.inputs['Distance'].default_value = d
    l(out, n.inputs['Height']); l(n.outputs[0], b.inputs['Normal'])
def flat(c, rough=.6, metal=0):
    m, b, l = base('flat', rough); b.inputs['Base Color'].default_value = srgb(c); b.inputs['Metallic'].default_value = metal; return m
def glow(c, k):
    m, b, l = base('glow'); b.inputs['Base Color'].default_value = srgb(c); b.inputs['Emission Color'].default_value = srgb(c); b.inputs['Emission Strength'].default_value = k; return m
def paint(cols, scale=3, stretch=(1, 1, 1), rough=.65, bk=.2, per_obj=.55):
    """Matière peinte : variation par objet + veines de bruit étirées."""
    m, b, l = base('paint', rough); tc = N(m, 'ShaderNodeTexCoord'); mp = N(m, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
    nz = N(m, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 5
    oi = N(m, 'ShaderNodeObjectInfo'); mx = N(m, 'ShaderNodeMix'); mx.inputs['Factor'].default_value = per_obj
    l(tc.outputs['Object'], mp.inputs[0]); l(mp.outputs[0], nz.inputs['Vector']); l(nz.outputs[0], mx.inputs[2]); l(oi.outputs['Random'], mx.inputs[3])
    r = ramp(m, cols); l(mx.outputs[0], r.inputs[0]); l(r.outputs[0], b.inputs['Base Color']); bump(m, b, l, nz.outputs[0], bk); return m
def brick(c1, c2, mort, scale=5):
    m, b, l = base('brick', .85); tc = N(m, 'ShaderNodeTexCoord'); g = N(m, 'ShaderNodeNewGeometry'); sp = N(m, 'ShaderNodeSeparateXYZ'); cb = N(m, 'ShaderNodeCombineXYZ'); ad = N(m, 'ShaderNodeMath')
    l(g.outputs['Position'], sp.inputs[0]); l(sp.outputs[0], ad.inputs[0]); l(sp.outputs[1], ad.inputs[1]); l(ad.outputs[0], cb.inputs[0]); l(sp.outputs[2], cb.inputs[1])
    t = N(m, 'ShaderNodeTexBrick'); t.inputs['Scale'].default_value = scale; t.inputs['Mortar Size'].default_value = .018; t.inputs['Color1'].default_value = srgb(c1); t.inputs['Color2'].default_value = srgb(c2); t.inputs['Mortar'].default_value = srgb(mort)
    l(cb.outputs[0], t.inputs['Vector']); l(t.outputs[0], b.inputs['Base Color'])
    iv = N(m, 'ShaderNodeMath', _operation='SUBTRACT'); iv.inputs[0].default_value = 1; l(t.outputs[1], iv.inputs[1]); bump(m, b, l, iv.outputs[0], .5, .03); return m
def obj(mesh, mat, loc=(0, 0, 0), rot=(0, 0, 0), bev=0, smooth=False):
    o = bpy.context.object; o.data.materials.append(mat)
    if bev: d = o.modifiers.new('b', 'BEVEL'); d.width = bev; d.segments = 3
    if smooth: bpy.ops.object.shade_smooth()
    return o
def box(c, s, mat, rot=(0, 0, 0), bev=.015):
    # maillage direct : bien plus rapide que bpy.ops quand la scène a des milliers d'objets
    a, b, d = s[0] / 2, s[1] / 2, s[2] / 2
    me = bpy.data.meshes.new('b'); me.from_pydata([(x, y, z) for x in (-a, a) for y in (-b, b) for z in (-d, d)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    o = bpy.data.objects.new('b', me); o.location = c; o.rotation_euler = rot; bpy.context.collection.objects.link(o); me.materials.append(mat)
    if bev: m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 2
    return o
def cyl(c, r, h, mat, rot=(0, 0, 0), bev=.01, v=40, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=c, rotation=rot, vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=h, location=c, rotation=rot, vertices=v)
    return obj(None, mat, bev=bev)
def ball(c, r, mat, sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=c, segments=32, ring_count=18); o = bpy.context.object; o.scale = sc; return obj(None, mat, smooth=True)
def mesh(vs, fs, mat, smooth=False):
    me = bpy.data.meshes.new('m'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('m', me); bpy.context.collection.objects.link(o); me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return o
def tube(pts, r, mat):
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; s = cu.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new('c', cu); bpy.context.collection.objects.link(o); cu.materials.append(mat); return o
def light(kind, loc, col, e, size=1, to=None, ang=None, blend=.5):
    d = bpy.data.lights.new('l', kind); d.color = srgb(col)[:3]; d.energy = e
    if kind == 'AREA': d.size = size
    elif kind == 'SUN': d.angle = size
    else: d.shadow_soft_size = size
    if kind == 'SPOT': d.spot_size = ang; d.spot_blend = blend
    o = bpy.data.objects.new('l', d); o.location = loc; bpy.context.collection.objects.link(o)
    if to is not None: o.rotation_euler = (V(to) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
def cam(loc, to, fov=58, focus=None, f=2.8):
    d = bpy.data.cameras.new('c'); d.sensor_fit = 'VERTICAL'; d.angle = math.radians(fov); o = bpy.data.objects.new('c', d); o.location = loc
    o.rotation_euler = (V(to) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
    if focus: d.dof.use_dof = True; d.dof.focus_distance = focus; d.dof.aperture_fstop = f
def world(c, k):
    w = bpy.context.scene.world; w.use_nodes = True; b = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs[0].default_value = srgb(c); b.inputs[1].default_value = k; return w, b
def haze(size, loc, dens, col='#ffffff'):
    m = bpy.data.materials.new('haze'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); v = nt.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value = dens; v.inputs['Color'].default_value = srgb(col)
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(v.outputs[0], o.inputs['Volume']); return box(loc, size, m, bev=0)

WOOD = ['#4a2413', '#7a4021', '#9c5a2e', '#b87440']; DARK = ['#2f1710', '#4a2618', '#653620', '#7d4a2b']
def planks(x0, x1, y0, y1, z, w, mat):
    box(((x0 + x1) / 2, (y0 + y1) / 2, z - .09), (x1 - x0 + 1, y1 - y0 + 3, .06), flat('#1c0e08', .9), bev=0) # dessous sombre : pas de jour entre les lames
    x = x0
    while x < x1:
        y = y0 + R.uniform(-2, 0)
        while y < y1: L = R.uniform(1.6, 3); box((x + w / 2, y + L / 2, z + R.uniform(-.006, .006)), (w - .014, L - .014, .08), mat); y += L
        x += w
def wallx(x0, x1, y, z0, z1, h, mat, hole=None):
    dk = flat('#140a06', .9); X0, X1, Z0, Z1 = hole or (x0, x0, z0, z1)
    for a, b, u, v in ((x0, X0, z0, z1), (X1, x1, z0, z1), (X0, X1, z0, Z0), (X0, X1, Z1, z1)):
        if b > a and v > u: box(((a + b) / 2, y + .1, (u + v) / 2), (b - a, .05, v - u), dk, bev=0)
    z = z0
    while z < z1:
        x = x0 + R.uniform(-1.5, 0)
        while x < x1:
            L = R.uniform(1.4, 2.6); a, b = x, x + L; segs = [(a, b)]
            if hole and hole[2] - h < z < hole[3]: segs = [s for s in ((a, min(b, hole[0])), (max(a, hole[1]), b)) if s[1] - s[0] > .03]
            for a, b in segs: box(((a + b) / 2, y + R.uniform(-.01, .01), z + h / 2), (b - a - .012, .08, h - .014), mat)
            x += L
        z += h
def window(cx, y, z0, z1, w, sky, frame, k=1.0, dep=.12):
    box((cx, y + .06, (z0 + z1) / 2), (w, .02, z1 - z0), glow(sky, k), bev=0)
    for x in (cx - w / 2, cx, cx + w / 2): box((x, y - .02, (z0 + z1) / 2), (.07, dep, z1 - z0 + .07), frame)
    for z in (z0, (z0 + z1) / 2, z1): box((cx, y - .02, z), (w + .1, dep, .07), frame)
    box((cx, y - .1, z0 - .06), (w + .28, .26, .07), frame)
def lantern(x, y, z, iron, k=30):
    tube([(x, y, z + .32), (x, y, z + .75)], .012, iron); cyl((x, y, z + .24), .14, .12, iron, r2=.03); cyl((x, y, z - .15), .12, .05, iron)
    cyl((x, y, z + .02), .085, .28, glow('#ffb347', 9)); [tube([(x + .11 * math.cos(a), y + .11 * math.sin(a), z - .15), (x + .11 * math.cos(a), y + .11 * math.sin(a), z + .2)], .009, iron) for a in (0, 1.57, 3.14, 4.71)]
    light('POINT', (x, y - .3, z), '#ff9a3c', k, .12)
def plate(x, y, z, r, mat, tilt):
    prof = [(0, .0), (.55, .0), (.68, .012), (1, .06), (1.0, .075), (.66, .03), (.0, .018)]; n = 40; vs = []; fs = []
    for (a, h) in prof: vs += [(r * a * math.cos(2 * math.pi * i / n), r * a * math.sin(2 * math.pi * i / n), h) for i in range(n)]
    for j in range(len(prof) - 1): fs += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    o = mesh(vs, fs, mat, True); o.location = (x, y, z); o.rotation_euler = tilt; return o
def tower(x, y, z, n, mats, r=.24):
    ph = R.uniform(0, 6)
    for i in range(n): plate(x + math.sin(i * .22 + ph) * .035 * (i / n) * 2, y + math.cos(i * .3 + ph) * .02, z + i * .034, r * R.uniform(.86, 1.06), R.choice(mats), (R.uniform(-.05, .05), R.uniform(-.05, .05), 0))

# ---------- décors ----------
def cuisine():
    world('#2a3a6a', .35); cam((0, -6.2, 1.75), (0, 0, 1.35), 56, 7.4, 1.6)
    a, b_ = flat('#e9dcc0', .25), flat('#b8462f', .25)
    for i in range(-8, 9):
        for j in range(-12, 6): box((i * .62, j * .62, -.04), (.605, .605, .08), a if (i + j) % 2 else b_, bev=.012)
    wallx(-4, 4, 3.0, 1.55, 5.2, .32, paint(['#23566b', '#2f6f85', '#3d8699'], 2, (1, 8, 8)), (-1.55, .05, 1.9, 3.4))
    tl = paint(['#e8dcc4', '#f5ecd8', '#fffaf0'], 2, rough=.2)
    for i in range(-14, 15):
        for k in range(6): box((i * .29, 2.97, .15 + k * .29 - .15), (.28, .05, .28), tl)
    fr = paint(DARK, 4, (6, 6, 1)); window(-.75, 2.92, 1.9, 3.4, 1.6, '#4c6fd0', fr, 1.1)
    for x, z, c in ((-1.15, 3.0, '#ffd166'), (-.4, 2.75, '#ff7b6b'), (-.95, 2.55, '#9be7ff')):
        for q in range(12): t = q * math.pi / 6; tube([(x + .05 * math.cos(t), 2.86, z + .05 * math.sin(t)), (x + .19 * math.cos(t), 2.86, z + .19 * math.sin(t))], .008, glow(c, 5))
    w = paint(WOOD, 3, (1, 6, 6)); top = paint(['#8b5a34', '#b07a48', '#c89058'], 2, (.6, 7, 7), .4)
    box((0, 2.55, 1.0), (8, 1.0, .1), top, bev=.03)
    for i in range(-5, 6): box((i * .78, 2.12, .5), (.74, .08, .84), w, bev=.03); ball((i * .78 + .25, 2.05, .62), .035, flat('#d9a441', .3, 1))
    st = flat('#c9d3d8', .25, .8); box((1.55, 2.2, .98), (1.5, .75, .3), flat('#eee6d6', .3), bev=.07); box((1.55, 2.2, 1.12), (1.3, .58, .06), flat('#6fb3c9', .1), bev=.05)
    tube([(1.55, 2.75, 1.1), (1.55, 2.75, 1.75)] + [(1.55, 2.55 + .2 * math.cos(q), 1.75 + .2 * math.sin(q)) for q in [i * .3 for i in range(11)]] + [(1.55, 2.35, 1.62)], .035, st)
    bub = flat('#ffffff', .05); [ball((1.55 + R.uniform(-.6, .6), 2.05 + R.uniform(-.2, .25), 1.17 + R.uniform(0, .13)), R.uniform(.04, .12), bub) for _ in range(46)]
    P = [flat(c, .18) for c in ('#fbf7ee', '#f1ead9', '#dfe9ee', '#e9b7a4', '#9fc3d6')]
    for x, y, n in ((.45, 2.3, 34), (2.55, 2.3, 44), (3.15, 2.5, 30), (-1.9, 2.4, 20), (-2.5, 2.5, 30), (.98, 2.75, 38)): tower(x, y, 1.05, n, P)
    for x, y, n in ((1.95, .55, 64), (2.45, .95, 48), (1.5, 1.15, 40), (-2.35, 1.1, 36)): tower(x, y, 0, n, P, .3)
    bm = paint(DARK, 3, (1, 5, 5)); box((0, 0, 5.25), (8, 7, .1), bm); [box((x, 0, 5.05), (.26, 7, .3), bm, bev=.04) for x in (-2.4, -.8, .8, 2.4)]; box((0, 2.9, 4.95), (8, .3, .3), bm, bev=.04)
    cop = flat('#d9713a', .22, 1); tube([(-3.4, 2.6, 4.1), (3.4, 2.6, 4.1)], .03, flat('#3a3a40', .4, 1))
    for i, x in enumerate((.6, 1.15, 1.75, 2.3)): r = .2 + .04 * (i % 3); cyl((x, 2.6, 3.35), r, .13, cop, (1.57, 0, 0), .02); box((x, 2.6, 3.35 + r + .22), (.045, .03, .48), cop)
    lantern(-2.1, 1.7, 3.0, flat('#26262c', .4, 1), 70); light('AREA', (-3.4, -2.5, 4.6), '#ffca85', 330, 1.6, (.6, .8, .6)); light('AREA', (3.4, -4, 3.4), '#7d93ff', 60, 2.5, (0, 1, 1))

def _vestiaire():
    cam((0, -7.2, 1.85), (0, 0, 1.75), 58, 8.0, 2.4)
    planks(-3.4, 3.4, -8, 3.2, -.04, .42, paint(WOOD, 2.2, (6, .5, 6))); W = paint(DARK, 2, (.6, 6, 6)); wallx(-3.4, 3.4, 3.2, 0, 5.6, .36, W, (1.1, 2.3, 3.05, 4.25))
    for s in (-1, 1):
        for k in range(16): box((s * 3.2, R.uniform(-3, -2), k * .36 + .18), (.08, 13, .345), W)
    bm = paint(DARK, 3, (1, 5, 5))
    for y in (-3.5, -1.2, 1.1): box((0, y, 5.15), (6.6, .3, .34), bm, bev=.04)
    [box((x, -1, 5.42), (.42, 9, .08), W) for x in [-3.4 + .43 * i for i in range(17)]]
    for x in (-3.0, 0, 3.0): box((x, 3.05, 2.8), (.22, .16, 5.6), bm, bev=.03)
    box((0, 3.08, 2.86), (5.5, .1, .2), paint(['#a86a35', '#c98a4b'], 3, (.6, 6, 6)), bev=.03); br = flat('#e6b04a', .25, 1)
    for i in range(10): x = -2.45 + i * .545; tube([(x, 3.0, 2.86), (x, 2.86, 2.84), (x, 2.8, 2.88), (x, 2.8, 2.95)], .018, br); ball((x, 2.8, 2.96), .03, br)
    window(1.7, 3.1, 3.1, 4.2, 1.1, '#35559c', bm, .8); rug = flat('#a8322a', .95); cyl((0, .2, .006), 1.9, .02, rug, v=80); cyl((0, .2, .012), 1.55, .02, flat('#e0b566', .95), v=80); cyl((0, .2, .018), 1.45, .02, rug, v=80)
    cols = ['#f2c14e', '#e4572e', '#2e86ab', '#76b041', '#f7f0e0']
    for r, (y, z0) in enumerate(((.6, 4.75), (2.6, 4.75))):
        P = [(-3.2 + i * .32, y, z0 - .32 * math.sin(math.pi * ((i % 10) / 10))) for i in range(21)]; tube(P, .012, flat('#e9dcc0'))
        for i in range(20): x, _, z = [(P[i][q] + P[i + 1][q]) / 2 for q in range(3)]; mesh([(x - .12, y, z), (x + .12, y, z), (x, y - .03, z - .3)], [(0, 1, 2)], flat(cols[(i + r * 2) % 5], .8))
    cr = paint(['#9a6231', '#c08347', '#d9a261'], 3, (1, 5, 5))
    for x, y, z, s in ((-2.65, 2.2, .35, .7), (-2.7, 2.25, .95, .5), (2.7, 1.9, .3, .6)): box((x, y, z), (s, s, s), cr, bev=.04); [box((x, y - s / 2 - .01, z + q * s * .4), (s + .02, .03, s * .13), W) for q in (-1, 1)]
    cf = [flat(c, .6) for c in cols]; [box((R.uniform(-2.9, 2.9), R.uniform(-5.5, 2.6), .012), (.07, .035, .006), R.choice(cf), (0, 0, R.uniform(0, 3)), 0) for _ in range(170)]
def vestiaire():
    _vestiaire(); world('#ffcf9a', .28); iron = flat('#222228', .4, 1); lantern(-2.3, 1.6, 3.75, iron, 90)
    for i in range(14): x = -3 + i * .46; ball((x, 1.55, 4.72 - .2 * math.sin(math.pi * ((i % 7) / 7))), .055, glow('#ffd27a', 14))
    light('AREA', (-2.4, -3.4, 4.9), '#ffc27a', 420, 1.0, (.5, .6, .2)); light('AREA', (2.8, -5, 3), '#ff9b6b', 60, 2, (0, 1, 1.2))
def vestiaire_noir():
    _vestiaire(); world('#2c4da6', .28); light('SPOT', (3.0, 5.0, 6.2), '#8fb4ff', 10, .2, (0, 0, 0), 1); light('AREA', (1.6, 2.6, 3.7), '#7fa6ff', 40, 1, (-.6, -3, 0)); light('AREA', (0, -6, 4.5), '#5f80ea', 150, 3, (0, 1, 1))

ROOF = ['#7d2f25', '#a8432f', '#c25a3a']
def maison(x, y, w, d, h, wall, roof, frame, lit, face, snow=None):
    """Maison à pignon ; face = 'y' (façade vers la caméra) ou 'x' (façade vers la rue, à droite)."""
    box((x, y, h / 2), (w, d, h), wall, bev=.03); rh = (d if face == 'x' else w) * .62
    if face == 'x': vs = [(x + s * (w / 2 + .1), y + t * (d / 2 + .12), h) for s in (-1, 1) for t in (-1, 1)] + [(x - w / 2 - .1, y, h + rh), (x + w / 2 + .1, y, h + rh)]; fs = [(0, 1, 4), (2, 3, 5), (0, 2, 5, 4), (1, 3, 5, 4), (0, 1, 3, 2)]
    else: vs = [(x + s * (w / 2 + .12), y + t * (d / 2 + .1), h) for t in (-1, 1) for s in (-1, 1)] + [(x, y - d / 2 - .1, h + rh), (x, y + d / 2 + .1, h + rh)]; fs = [(0, 1, 4), (2, 3, 5), (0, 2, 5, 4), (1, 3, 5, 4), (0, 1, 3, 2)]
    o = mesh(vs, fs, wall); o.data.materials.append(roof)
    for i in (2, 3): o.data.polygons[i].material_index = 1
    if snow:
        q = [(V(v) + V((0, 0, .1))) for v in vs]; m = mesh([tuple(v) for v in q], [fs[2], fs[3]], snow, False); s = m.modifiers.new('s', 'SOLIDIFY'); s.thickness = .12; b = m.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 3
    span = d if face == 'x' else w; n = max(2, int(span / .85)); rows = int(h / 1.25)
    for r in range(rows):
        for i in range(n):
            u = (i - (n - 1) / 2) * span / n; z = .75 + r * 1.25; g = R.choice(lit); door = r == 0 and i == n // 2; hh = 1.3 if door else .8; z = .65 if door else z
            if face == 'x': X = x + w / 2; box((X, y + u, z), (.06, .56, hh + .1), frame); box((X + .03, y + u, z), (.05, .44, hh), g, bev=.005); (not door) and [box((X + .06, y + u, z), (.03, .04, hh), frame, bev=.003), box((X + .06, y + u, z), (.03, .44, .04), frame, bev=.003), box((X + .08, y + u, z - .46), (.16, .62, .06), snow or frame)]
            else: Y = y - d / 2; box((x + u, Y, z), (.56, .06, hh + .1), frame); box((x + u, Y - .03, z), (.44, .05, hh), g, bev=.005); (not door) and [box((x + u, Y - .06, z), (.04, .03, hh), frame, bev=.003), box((x + u, Y - .06, z), (.44, .03, .04), frame, bev=.003), box((x + u, Y - .08, z - .46), (.62, .16, .06), snow or frame)]
def lampadaire(x, y, iron, k, h=3.1):
    cyl((x, y, .15), .13, .3, iron, r2=.08); cyl((x, y, h / 2), .045, h, iron); cyl((x, y, h + .02), .1, .05, iron); cyl((x, y, h + .22), .1, .36, glow('#ffc56b', 11), r2=.15); cyl((x, y, h + .48), .19, .16, iron, r2=.02); ball((x, y, h + .6), .04, iron)
    if k: light('POINT', (x, y - .25, h + .1), '#ffb057', k, .15)
WALLS = [('#a8452f', '#c25a3c', '#e2cdb4'), ('#8f3a30', '#ab4a3a', '#d8bfa8'), ('#c98a4a', '#dba25e', '#efe0c4'), ('#5b7f96', '#6f95ab', '#dfe6e6'), ('#b86a4a', '#cc8060', '#ead6c0')]
def place():
    world('#101f57', .55); cam((0, -17, 13), (0, 3.4, .5), 50)
    snow = paint(['#9fb2dc', '#c3d0ec', '#e6edfa'], .35, bk=.12, rough=.9); box((0, 0, -.5), (90, 90, 1), snow, bev=0)
    ws = [brick(*c, 3.2) for c in WALLS]; rf = paint(ROOF, 3); fr = flat('#f4ead6'); lit = [glow('#ffc35c', 3.2), glow('#ffd98a', 2.4), flat('#2a3a66', .2)]; sn = flat('#dfe9ff', .9); x = -13
    i = 0
    while x < 13: w = R.uniform(2.0, 2.9); maison(x + w / 2, 15 + R.uniform(-.2, .3), w - .06, 3, R.uniform(3.6, 5.6), ws[i % 5], rf, fr, lit, 'y', sn); x += w; i += 1
    ir = flat('#1b2036', .4, .6); [lampadaire(q * 2.6, 12.4, ir, 260) for q in range(-3, 4)]
    for (px, pz, c) in ((-4.8, 14.2, '#ffd166'), (3.8, 15.4, '#ff6b6b'), (-.4, 16.6, '#7fe7ff'), (7, 13.6, '#c7ff8a')):
        for q in range(18): t = q * math.pi / 9; rr = 1.5 * R.uniform(.8, 1.1); tube([(px + .35 * math.cos(t), 26, pz + .35 * math.sin(t)), (px + rr * math.cos(t), 26, pz + rr * math.sin(t))], .035, glow(c, 6)); ball((px + rr * 1.1 * math.cos(t), 26, pz + rr * 1.1 * math.sin(t)), .07, glow(c, 9))
    light('SUN', (0, 0, 20), '#9db8ff', 1.5, .1, (6, 10, 0)); light('AREA', (0, -8, 16), '#b4c2ff', 900, 12, (0, 0, 0))
def plateau():
    world('#8a3040', .4); cam((0, -7.6, 1.9), (0, 0, 2.05), 58, 8.6, 3.2); planks(-4, 4, -8, 3.4, -.04, .38, paint(WOOD, 2.2, (6, .5, 6), .35))
    m = paint(['#7a0f1a', '#a81a26', '#c62b33'], 1.2, (1, 1, .2), .75, .1, 0)
    def rideau(x0, x1, y, z0, z1, k, amp, top=0):
        n = 220; vs = [];
        for j, z in enumerate((z1, z0)):
            for i in range(n + 1): u = i / n; vs.append((x0 + (x1 - x0) * u, y + amp * math.sin(u * k * 2 * math.pi) + amp * .4 * math.sin(u * k * 4.3 + 1), z - (top * math.sin(math.pi * ((u * 5) % 1)) if j else 0)))
        mesh(vs, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], m, True)
    rideau(-4, 4, 3.3, 0, 6.6, 15, .13); rideau(-3.9, -1.95, 1.6, 0, 6.6, 5, .16); rideau(1.95, 3.9, 1.6, 0, 6.6, 5, .16); rideau(-4, 4, 1.2, 5.35, 6.6, 18, .1, .35)
    gold = flat('#e0a23a', .28, 1); box((0, 2.7, 3.55), (3.55, .22, 3.05), gold, bev=.08); box((0, 2.6, 3.55), (3.2, .14, 2.7), flat('#16203f', .45), bev=.05); box((0, 2.52, 3.55), (3.05, .03, .035), gold)
    for i in range(15):
        for z in (2.12, 4.98): ball((-1.66 + i * .237, 2.54, z), .055, glow('#ffd98a', 9))
    for i in range(1, 12):
        for x in (-1.68, 1.68): ball((x, 2.54, 2.12 + i * .238), .055, glow('#ffd98a', 9))
    for x in (-1.2, 1.2): box((x, 2.75, 1.05), (.14, .14, 2.1), gold)
    for i in range(12): cyl((-3.3 + i * .6, -.0 + 2.05 * 0 - 4.9, .05), .12, .12, gold); ball((-3.3 + i * .6, -4.9, .15), .09, glow('#ffe0a0', 6))
    cf = [flat(c, .4) for c in ('#f2c14e', '#e4572e', '#f7f0e0', '#2e86ab')]; [box((R.uniform(-3.2, 3.2), R.uniform(-4.6, 2.4), .012), (.08, .04, .006), R.choice(cf), (0, 0, R.uniform(0, 3)), 0) for _ in range(190)]
    for s in (-1, 1): light('SPOT', (s * 3.2, -4.5, 6.4), '#ffe2ad', 3200, .15, (-s * .9, .3, 0), .5, .35)
    light('AREA', (0, -6, 5.5), '#ffb089', 420, 3, (0, 2.5, 3)); haze((9, 12, 8), (0, -1, 4), .005)
def musee():
    world('#bcd6ff', .75); cam((0, -7.4, 1.8), (0, 0, 2.0), 58, 8.4, 2.6); planks(-3.8, 3.8, -8, 4, -.04, .4, paint(WOOD, 2.2, (6, .5, 6), .28))
    st = brick('#c98f5e', '#dda874', '#a87a52', 1.6); W = 4.0
    zz = [(-W, 6.8), (W, 6.8)]
    for x0, x1, z0, z1 in ((-3.9, -2.75, 0, 7), (-.95 - .12, 1.07, 0, 7), (2.75, 3.9, 0, 7), (-2.75, -1.07, 0, 1.3), (1.07, 2.75, 0, 1.3), (-2.75, -1.07, 5.35, 7), (1.07, 2.75, 5.35, 7)): box(((x0 + x1) / 2, 4, (z0 + z1) / 2), (x1 - x0, .5, z1 - z0), st, bev=0)
    fr = paint(DARK, 3)
    for cx in (-1.91, 1.91):
        box((cx, 4.6, 3.3), (2.6, .02, 5.5), glow('#6fb2f5', 1.15), bev=0); [ball((cx + R.uniform(-.8, .8), 4.5, 2.4 + R.uniform(-.8, .9)), R.uniform(.2, .45), glow('#ffffff', 1.0), (1.3, .1, 1)) for _ in range(9)]
        n = 24; A = [(cx + .86 * math.cos(math.pi * i / n), 3.72, 4.5 + .86 * math.sin(math.pi * i / n)) for i in range(n + 1)]; tube([(cx + .86, 3.72, 1.3)] + A + [(cx - .86, 3.72, 1.3)], .07, fr)
        for s in (-1, 1): v = [(cx + s * .86, 3.76, 4.5), (cx + s * .86, 3.76, 5.4)] + [(cx + s * .86 * math.cos(math.pi / 2 * (1 - i / 12)), 3.76, 4.5 + .86 * math.sin(math.pi / 2 * (1 - i / 12))) for i in range(13)] + []; v = [(cx + s * .88, 3.76, 5.4)] + [(cx + s * .86 * math.cos(math.pi / 2 * i / 12), 3.76, 4.5 + .86 * math.sin(math.pi / 2 * i / 12)) for i in range(13)] + [(cx, 3.76, 5.4)]; mesh(v, [tuple(range(len(v)))], st)
        tube([(cx, 3.7, 1.3), (cx, 3.7, 5.3)], .035, fr); [tube([(cx - .86, 3.7, z), (cx + .86, 3.7, z)], .03, fr) for z in (2.1, 2.9, 3.7, 4.5)]; box((cx, 3.6, 1.26), (2.0, .4, .1), fr)
    bm = paint(DARK, 3, (1, 5, 5)); box((0, 0, 6.5), (9, 9, .1), paint(['#d8c4a0', '#e8d8b8'], 2)); [box((0, y, 6.3), (9, .3, .34), bm, bev=.04) for y in (-1.5, .4, 2.3)]; box((0, 3.6, 6.2), (9, .4, .4), bm, bev=.05)
    box((0, 3.6, .3), (7.6, .3, .14), fr); br = flat('#e0a23a', .25, 1)
    for s in (-1, 1):
        for k in range(17): box((s * 3.75, -2, k * .42 + .2), (.1, 13, .41), paint(['#a88f70', '#c0a887'], 3) if k == 0 else st, bev=0)
        for z in (.9, 1.75, 2.6): box((s * 3.4, 1.6, z), (.6, 2.8, .07), fr)
        for y in (.25, 3.0): box((s * 3.4, y, 1.4), (.6, .08, 2.8), fr)
        for z in (.94, 1.79, 2.64):
            for y in (.7, 1.4, 2.1, 2.7):
                q = R.random()
                if q < .35: cyl((s * 3.3, y, z + .06), .11, .1, fr); ball((s * 3.3, y, z + .32), .19, flat(R.choice(['#3f7fb5', '#4f9a6a', '#c2683a']), .3)); tube([(s * 3.3, y + .23 * math.cos(a), z + .32 + .23 * math.sin(a)) for a in [i * .3 for i in range(22)]], .012, br)
                elif q < .8: [box((s * 3.3, y - .2 + i * .085, z + h / 2), (.3, .07, h), flat(R.choice(['#8a2f2a', '#2f5a7a', '#3f6a45', '#c29a45', '#5a3a6a']), .7)) for i, h in enumerate([R.uniform(.34, .55) for _ in range(5)])]
                else: cyl((s * 3.3, y, z + .2), .1, .4, br, r2=.05); ball((s * 3.3, y, z + .45), .08, br)
    light('SUN', (0, 0, 8), '#ffdf9f', 7, .02, None).rotation_euler = (V((-1.1, -3.6, -2.7))).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (0, -6, 5.5), '#ffd9b0', 480, 3, (0, 2, 1.8)); haze((7.4, 12, 7), (0, -2.2, 3.5), .006, '#ffe2b0')
def rue():
    w, bg = world('#ffffff', 1); nt = w.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.2); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.1; nz.inputs['Detail'].default_value = 7
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e.new(.5); e.new(.6); [setattr(e[i], 'position', p) or setattr(e[i], 'color', srgb(c)) for i, (p, c) in enumerate(((.44, '#3f8fe0'), (.53, '#f7a98a'), (.6, '#ffd7b0'), (.72, '#fff3e2')))]
    L = nt.links.new; L(tc.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], nz.inputs['Vector']); L(nz.outputs[0], r.inputs[0]); L(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .85
    cam((.35, -8.4, 1.8), (.15, 0, 2.35), 58, 9.0, 3.2); pv = paint(['#8c93a8', '#a6adc0', '#c3c9d8', '#e4e9f3'], 5, rough=.85)
    for j in range(66):
        for i in range(-13, 14): y = -8 + j * .3; box((i * .3 + (.15 if j % 2 else 0), y, R.uniform(-.055, -.035)), (.285, .285, .1), pv, bev=.035)
    sn = paint(['#dfe8fb', '#ffffff'], 1.5, bk=.3, rough=.95); snb = flat('#f2f6ff', .95)
    for s in (-1, 1): box((s * 3.1, 2, .03), (1.5, 24, .16), pv, bev=.04); [ball((s * (2.45 + R.uniform(0, .5)), -7 + q * .55, .06), R.uniform(.22, .42), sn, (1.2, 1.5, .5)) for q in range(38)]
    ws = [brick(*c, 3.4) for c in WALLS]; rf = paint(ROOF, 3); fr = flat('#fbf3e2'); lit = [glow('#ffcf7a', 1.6), flat('#38558a', .12), flat('#46669c', .12)]
    for s in (-1, 1):
        y = -5.2; i = 0 if s < 0 else 2
        while y < 15:
            d = R.uniform(2.1, 2.9); h = R.uniform(3.7, 5.0)
            if s < 0: maison(-5.2, y + d / 2, 3, d - .05, h, ws[i % 5], rf, fr, lit, 'x', snb)
            else:
                n0 = set(bpy.data.objects); maison(-5.2, y + d / 2, 3, d - .05, h, ws[i % 5], rf, fr, lit, 'x', snb)
                for o in set(bpy.data.objects) - n0: o.location.x *= -1; o.scale.x = -1
            y += d; i += 1
    box((0, 26, -.12), (60, 32, .1), sn, bev=0)
    box((0, 17.5, 3.0), (3.2, 2.2, 6), brick('#c9b490', '#dcc8a6', '#a08c6c', 3), bev=.03); cyl((0, 17.5, 7.4), 2.3, 3.0, paint(['#3f6f7a', '#5a8f96'], 3), v=4, rot=(0, 0, .785), r2=.02); cyl((0, 16.35, 4.4), .8, .1, flat('#fff8e6'), (1.57, 0, 0)); tube([(0, 16.25, 4.4), (0, 16.25, 4.95)], .04, flat('#222228')); tube([(0, 16.25, 4.4), (.33, 16.25, 4.55)], .04, flat('#222228'))
    ir = flat('#1d2233', .4, .6); [lampadaire(s * 2.35, yy, ir, 14) for s in (-1, 1) for yy in (-1.6, 3.6, 8.8)]
    light('SUN', (0, 0, 9), '#ffc98a', 4.6, .03).rotation_euler = V((.75, .95, -.62)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (0, -8, 6), '#ffd9c0', 240, 4, (0, 2, 1)); haze((60, 34, 12), (0, 14, 5), .006, '#ffd9b8')
# ---------- accessoires détourés (fond transparent) ----------
def _studio(h, k=1):
    s = bpy.context.scene; s.render.film_transparent = True; world('#c9d6ff', .55)
    light('AREA', (-3, -4, h + 2), '#ffd9a8', 420 * k, 1.5, (0, 0, h / 2)); light('AREA', (3.5, -3, 1), '#8fa6ff', 90 * k, 2, (0, 0, h / 2))
def pile():
    bpy.context.scene['px'] = (420, 1500); _studio(3.4, .95); tower(0, 0, 0, 98, [flat(c, .18) for c in ('#fbf7ee', '#f1ead9', '#dfe9ee', '#e9b7a4', '#9fc3d6')], .4); cam((0, -14, 2.6), (0, 0, 1.72), 14.6)
def caisse():
    bpy.context.scene['px'] = (1000, 560); _studio(1, 1.4); cr = paint(['#9a6231', '#c08347', '#d9a261'], 3, (1, 5, 5)); dk = paint(WOOD, 3, (5, 1, 5)); sn = flat('#f2f6ff', .95)
    for i in range(4): box((0, 0, .13 + i * .235), (2.0, 1.1, .22), cr, bev=.02)
    for x in (-.88, .88): box((x, -.57, .48), (.2, .05, .96), dk, bev=.02)
    box((0, -.0, .975), (2.12, 1.2, .08), dk, bev=.03); cam((0, -9, 2.2), (0, 0, .5), 8.6)
def e3d():
    bpy.context.scene['px'] = (900, 900); _studio(1.4, 1.2); cu = bpy.data.curves.new('e', 'FONT'); cu.body = 'e'; cu.font = bpy.data.fonts.load(FONT); cu.size = 2.6; cu.extrude = .22; cu.bevel_depth = .045; cu.bevel_resolution = 5; cu.align_x = 'CENTER'
    o = bpy.data.objects.new('e', cu); bpy.context.collection.objects.link(o); cu.materials.append(flat('#ff5f3a', .28)); o.rotation_euler = (math.pi / 2, 0, -.28); bpy.context.view_layer.update()
    bb = [o.matrix_world @ V(q) for q in o.bound_box]; m = sum(bb, V()) / 8; cam((m.x, -9, m.z + .8), tuple(m), 11.5)
SC = dict(pile=pile, caisse=caisse, e3d=e3d, cuisine=cuisine, vestiaire=vestiaire, vestiaire_noir=vestiaire_noir, place=place, plateau=plateau, musee=musee, rue=rue)
def main(names, out, k, spp):
    import time
    for n in names:
        s = reset(); t = time.time(); SC[n](); s.cycles.samples = spp; s.render.resolution_x, s.render.resolution_y = s.get('px', (1080, 1920)); s.render.resolution_percentage = int(k * 100)
        s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA' if s.render.film_transparent else 'RGB'; s.render.filepath = f'{out}/{n}.png'; bpy.ops.render.render(write_still=True); print('OK', n, round(time.time() - t, 1), flush=True)
if __name__ == '__main__':
    a = sys.argv[1:]; main(list(SC) if a[0] == 'all' else a[0].split(','), a[1], float(a[2]) if len(a) > 2 else 1, int(a[3]) if len(a) > 3 else 96)

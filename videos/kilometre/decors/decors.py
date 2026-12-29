"""Décors 3D du kilomètre fantôme. Reprend les outils de ../../vestiaire/decors/decors.py.
Usage : POLICE=montserrat.ttf python decors.py <scene,...> <dossier> [echelle] [echantillons]"""
import sys, os, math, json, time, importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'vestiaire', 'decors', 'decors.py')
_s = importlib.util.spec_from_file_location('outils', _p); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K)
globals().update({k: v for k, v in vars(K).items() if not k.startswith('__')})
FONT = os.environ.get('POLICE', 'montserrat.ttf')
def ciel(cols, scale=2.6, k=.9, seedz=0):
    w, bg = world('#ffffff', 1); nt = w.node_tree; L = nt.links.new; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.4); mp.inputs['Location'].default_value = (seedz, 0, 0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 6; r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(cols): e.new(.5)
    for i, (p, c) in enumerate(cols): e[i].position = p; e[i].color = srgb(c)
    L(tc.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], nz.inputs['Vector']); L(nz.outputs[0], r.inputs[0]); L(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = k
JOUR = ((.46, '#4aa3ee'), (.55, '#8cc8f7'), (.61, '#ffffff'), (.8, '#fff6e6')); SOIR = ((.42, '#5a5fc4'), (.52, '#e88a8f'), (.6, '#ffc28a'), (.75, '#fff0cf'))
def feuilles(): return [paint(c, 2.2, rough=.9, bk=.6) for c in (['#2f6b2a', '#4c9438', '#7cbf4a'], ['#3b7a2c', '#63a83c', '#a3d25a'], ['#27603a', '#3f8c4c', '#6fb866'])]
def arbre(x, y, s, F, tr):
    cyl((x, y, .75 * s), .11 * s, 1.5 * s, tr, r2=.07 * s); f = R.choice(F)
    for _ in range(8): a = R.uniform(0, 6.3); d = R.uniform(0, .55) * s; ball((x + d * math.cos(a), y + d * math.sin(a), (1.75 + R.uniform(-.3, .75)) * s), R.uniform(.38, .62) * s, f, (1, 1, .85))
def texte(s, loc, size, mat, rot=(math.pi / 2, 0, 0), ext=.05):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(FONT); cu.size = size; cu.extrude = ext; cu.bevel_depth = .008; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; o = bpy.data.objects.new('t', cu); o.location = loc; o.rotation_euler = rot; bpy.context.collection.objects.link(o); cu.materials.append(mat); return o
def guirlande(p, q, creux, n, cols):
    P = [tuple(p[k] + (q[k] - p[k]) * i / n - (creux * math.sin(math.pi * i / n) if k == 2 else 0) for k in range(3)) for i in range(n + 1)]; tube(P, .012, flat('#f3ead6'))
    for i in range(n): x, y, z = [(P[i][k] + P[i + 1][k]) / 2 for k in range(3)]; dx, dy = [(P[i + 1][k] - P[i][k]) * .42 for k in (0, 1)]; mesh([(x - dx, y - dy, z), (x + dx, y + dy, z), (x, y, z - .3)], [(0, 1, 2)], flat(cols[i % len(cols)], .8))
CO = ['#f2c14e', '#e4572e', '#2e86ab', '#76b041', '#f7f0e0']
def _arrivee(soir):
    ciel(SOIR if soir else JOUR, 2.4, .95 if soir else .9, 3.1 if soir else .4); cam((0, -7.8, 1.9), (0, 0, 2.0), 58, 9, 3.2)
    g = paint(['#4f8f34', '#6fb044', '#97cc58'], 1.6, bk=.5, rough=.95); box((0, 20, -.15), (90, 70, .2), g, bev=0); road = paint(['#5b606b', '#6d727d', '#7f858f'], 9, bk=.35, rough=.9, per_obj=0); box((0, 16, -.03), (5.2, 60, .06), road, bev=.01); wh = flat('#f4f4ee', .7)
    for s in (-1, 1): box((s * 2.42, 16, .003), (.1, 60, .012), wh, bev=0)
    for i in range(9): box((0, -7 + i * 2.6 + (6 if i > 3 else 0), .003), (.11, 1.2, .012), wh, bev=0)
    for i in range(13): [box((-2.4 + i * .4, 3.0 + j * .4, .006), (.4, .4, .012), wh if (i + j) % 2 else flat('#1b1b20', .7), bev=0) for j in range(2)]
    red = flat('#e4472e', .4); po = flat('#fbf3e2', .4)
    for s in (-1, 1) if not soir else (): [box((s * 2.75, 3.6, .3 + i * .6), (.5, .5, .58), red if i % 2 else po, bev=.05) for i in range(8)]
    if not soir: box((0, 3.6, 4.35), (6.1, .55, 1.15), red, bev=.09); texte('ARRIVÉE', (0, 3.29, 4.33), .86, wh); [ball((s * 2.75, 3.6, 5.12), .24, flat('#f2c14e', .3)) for s in (-1, 1)]
    bar = flat('#dfe4ea', .35, .5)
    for s in (-1, 1):
        for i in range(8):
            y = -5.6 + i * 2.15; x = s * 2.95; tube([(x, y, .05), (x, y, .95), (x, y + 1.95, .95), (x, y + 1.95, .05)], .035, bar); tube([(x, y, .3), (x, y + 1.95, .3)], .025, bar); box((x, y + .97, .62), (.04, 1.7, .5), flat(CO[i % 4], .6), bev=.01)
        guirlande((s * 3.3, -6, 3.5), (s * 2.9, 3.4, 4.2), .7, 15, CO); guirlande((s * 2.9, 3.8, 4.4), (s * 3.4, 13, 3.6), .7, 14, CO)
    F = feuilles(); tr = paint(DARK, 4, (6, 6, 1))
    for s in (-1, 1):
        for i in range(15): arbre(s * (4.6 + R.uniform(-.3, 1.3)), -4 + i * 2.1 + R.uniform(-.5, .5), R.uniform(1.0, 1.55), F, tr)
        for i in range(12): arbre(s * (8 + R.uniform(0, 6)), 5 + i * 2.6, R.uniform(1.3, 2), F, tr)
    for x, y, r in ((-14, 48, 11), (3, 56, 13), (17, 50, 12)): ball((x, y, -3), r, g, (1.4, 1, .75))
    if soir: light('SUN', (0, 0, 9), '#ffa860', 4.4, .03).rotation_euler = V((.8, .75, -.5)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (0, -8, 6), '#ffc9b8', 300, 4, (0, 2, 1.5)); haze((60, 44, 12), (0, 20, 5), .006, '#ffc9a0')
    else: light('SUN', (0, 0, 9), '#fff0cf', 4.6, .03).rotation_euler = V((.75, .85, -1.0)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (0, -8, 6), '#fff6e6', 240, 4, (0, 2, 1.5))
def arrivee(): _arrivee(0)
def arrivee_soir(): _arrivee(1)
def parcours(): # panorama vu de côté, défile derrière les coureurs
    bpy.context.scene['px'] = (4860, 1920); ciel(JOUR, 3.4, .95, 1.7); cam((0, -26, 3.6), (0, 0, 2.75), 21)
    g = paint(['#4f8f34', '#6fb044', '#97cc58'], 1.2, bk=.5, rough=.95); box((0, 14, -.2), (90, 40, .2), g, bev=0); road = paint(['#5b606b', '#6d727d', '#7f858f'], 7, bk=.3, rough=.9, per_obj=0); box((0, -4.2, -.08), (90, 5.2, .1), road, bev=.01); wh = flat('#f4f4ee', .7)
    for i in range(-22, 23): box((i * 1.6, -4.3, -.025), (.9, .1, .012), wh, bev=0)
    box((0, -7.0, .0), (90, .25, .16), paint(['#b9b3a6', '#d2ccbf'], 4), bev=.03); box((0, -15.2, -.12), (90, 16, .2), g, bev=0)
    box((0, -1.55, .0), (90, .25, .16), paint(['#b9b3a6', '#d2ccbf'], 4), bev=.03); po = flat('#f7f0e0', .6)
    for i in range(-20, 21): box((i * .9, -.9, .42), (.12, .09, .95), po, bev=.03)
    for z in (.3, .65): box((0, -.86, z), (40, .06, .09), po, bev=.02)
    F = feuilles(); tr = paint(DARK, 4, (6, 6, 1)); ws = [brick(*c, 3.4) for c in WALLS]; rf = paint(ROOF, 3); fr = flat('#fbf3e2'); lit = [flat('#8fc6ee', .12), flat('#5f8fc0', .12), glow('#ffdf9a', 1)]
    for i, x in enumerate((-10.2, -7.4, -1.6, 3.2, 8.6, 11.2)): maison(x, 5 + (i % 2) * 1.2, 2.5, 2.4, 2.5 + (i % 3) * .5, ws[i % 5], rf, fr, lit, 'y')
    for i in range(34): arbre(-17 + i * 1.03 + R.uniform(-.3, .3), R.choice((1.2, 2.4, 9, 10)), R.uniform(.85, 1.5), F, tr)
    for x, y, r in ((-16, 40, 9), (-3, 46, 11), (11, 42, 9), (22, 46, 11)): ball((x, y, -2.6), r, g, (1.5, 1, .72))
    light('SUN', (0, 0, 9), '#fff0cf', 4.8, .03).rotation_euler = V((.7, .8, -1.1)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (0, -20, 9), '#fff6e6', 900, 14, (0, 0, 1))
# --- la carte : le tracé est choisi à l'écran, puis reporté au sol ; carte.json donne la position de chaque point
CP = (0, -14, 10.5); CT = (0, 3, 0); CF = 52
def _proj():
    f = (V(CT) - V(CP)).normalized(); r = f.cross(V((0, 0, 1))).normalized(); u = r.cross(f); F = 960 / math.tan(math.radians(CF / 2)); return f, r, u, F
def sol(sx, sy): f, r, u, F = _proj(); d = f * F + r * (sx - 540) + u * (960 - sy); t = -CP[2] / d.z; p = V(CP) + d * t; return p, F / (p - V(CP)).dot(f)
def trace():
    raw = [(540 + (392 - 70 * q) * math.sin(q * math.pi * 3.5 + .0) , 1235 - 600 * q) for q in [i / 2000 for i in range(2001)]]; L = [0]
    for a, b in zip(raw, raw[1:]): L.append(L[-1] + math.dist(a, b))
    out = []; j = 0
    for i in range(401):
        t = L[-1] * i / 400
        while j < len(L) - 2 and L[j + 1] < t: j += 1
        k = (t - L[j]) / (L[j + 1] - L[j]); out.append((raw[j][0] + (raw[j + 1][0] - raw[j][0]) * k, raw[j][1] + (raw[j + 1][1] - raw[j][1]) * k))
    return out
def carte():
    ciel(JOUR, 3, .9); cam(CP, CT, CF); g = paint(['#4a8a32', '#69ab42', '#8cc653', '#a6d463'], .35, bk=.4, rough=.95, per_obj=0); box((0, 40, -.1), (160, 130, .2), g, bev=0); P = trace()
    json.dump([[round(x, 1), round(y, 1)] for x, y in P], open(os.path.join(OUT, 'carte.json'), 'w'))
    def ruban(wpx, z, mat):
        vs = []
        for i, (x, y) in enumerate(P):
            a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; n = math.dist(a, b); nx, ny = -(b[1] - a[1]) / n, (b[0] - a[0]) / n; w = wpx * (1 - .34 * i / 400) / 2
            for s in (-1, 1): p, _ = sol(x + s * nx * w, y + s * ny * w * .8); vs.append((p.x, p.y, z))
        mesh(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], mat)
    ruban(84, .012, flat('#f0e6cf', .9)); ruban(66, .03, paint(['#5b606b', '#6d727d', '#7f858f'], 3, bk=.2, rough=.9, per_obj=0))
    F = feuilles(); tr = paint(DARK, 4, (6, 6, 1)); n = 0
    lib = lambda x, y, m: min(math.dist((x, y), q) for q in P[::6]) > m
    while n < 95:
        x, y = R.uniform(-60, 1140), R.uniform(470, 1900)
        if lib(x, y, 78) and not (150 < x < 930 and y > 1280): p, k = sol(x, y); arbre(p.x, p.y, R.uniform(46, 70) / k, F, tr); n += 1
    ws = [brick(*c, 6) for c in WALLS]; rf = paint(ROOF, 3); fr = flat('#fbf3e2'); lit = [flat('#5f8fc0', .12)]
    for i, (x, y) in enumerate(((120, 860), (960, 1010), (200, 590), (900, 700))):
        if lib(x, y, 70): p, k = sol(x, y); maison(p.x, p.y, 1.5, 1.4, 1.3, ws[i], rf, fr, lit, 'y')
    p, k = sol(560, 1010); 
    for x, y, r in ((-26, 62, 15), (4, 74, 18), (30, 64, 16)): ball((x, y, -5), r, g, (1.5, 1, .62))
    light('SUN', (0, 0, 9), '#fff0cf', 4.6, .02).rotation_euler = V((.8, .7, -1.1)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (0, -12, 14), '#fff6e6', 500, 10, (0, 0, 0)); haze((120, 60, 14), (0, 42, 6), .004, '#dcecff')
def stade():
    world('#1a2766', .5); cam((0, -7.8, 1.9), (0, 0, 2.05), 58, 9, 3); tr = paint(['#a63a26', '#bf4a30', '#d25c3c'], 6, bk=.3, rough=.9, per_obj=0); box((0, 6, -.05), (16, 34, .1), tr, bev=0); wh = flat('#f6f2ea', .6)
    for i in range(-5, 6): box((i * 1.22, 0, .004), (.07, 22, .01), wh, bev=0); 
    [texte(str(i + 4), (i * 1.22 + .61, -3.4, .012), .62, wh, (0, 0, 0), .001) for i in range(-3, 3)]
    con = paint(['#3b4470', '#4a558a'], 2); cols = ['#f2c14e', '#e4572e', '#4fa3d8', '#76b041', '#f7f0e0', '#c86fb0']; hd = flat('#fbf6f0', .6); M = [flat(q, .7) for q in cols]
    for r in range(9):
        y = 6 + r * .62; z = .9 + r * .52; box((0, y, z / 2), (22, .62, z), con, bev=.02)
        for i in range(46):
            if R.random() < .86: x = -8.3 + i * .37 + R.uniform(-.06, .06); cyl((x, y, z + .17), .13, .34, R.choice(M), v=12, r2=.07); ball((x, y, z + .43), .12, hd)
    bm = flat('#20243c', .4, .5); gold = flat('#e0a23a', .28, 1)
    box((0, 2.7, 3.55), (3.55, .22, 3.05), gold, bev=.08); box((0, 2.6, 3.55), (3.2, .14, 2.7), flat('#10183a', .45), bev=.05)
    for i in range(15): [ball((-1.66 + i * .237, 2.54, z), .055, glow('#ffd98a', 9)) for z in (2.12, 4.98)]
    for i in range(1, 12): [ball((x, 2.54, 2.12 + i * .238), .055, glow('#ffd98a', 9)) for x in (-1.68, 1.68)]
    for x in (-1.2, 1.2): box((x, 2.75, 1.05), (.14, .14, 2.1), gold)
    for s in (-1, 1):
        tube([(s * 4.6, 5, 0), (s * 4.6, 5, 7.4)], .1, bm); box((s * 4.4, 4.9, 7.3), (1.7, .2, 1.0), bm, bev=.04); [ball((s * 4.4 + (i - 1.5) * .4, 4.76, 7.08 + j * .42), .15, glow('#fff3d0', 14)) for i in range(4) for j in range(2)]; light('SPOT', (s * 4.2, 2, 7), '#fff0cc', 2600, .2, (-s * .7, -1, 0), .75, .5)
    for i in range(70): ball((R.uniform(-22, 22), 40, R.uniform(9, 26)), R.uniform(.03, .08), glow('#ffffff', 5))
    light('AREA', (0, -6, 6), '#a9b8ff', 260, 4, (0, 2.5, 2.5)); light('AREA', (0, 1, 8), '#ffe2b0', 500, 6, (0, 8, 2)); haze((14, 16, 9), (0, 0, 4.5), .006, '#c9d4ff')
def classe():
    world('#ffe6c0', .45); cam((0, -7.6, 1.85), (0, 0, 2.0), 58, 9.2, 2.8); planks(-3.8, 3.8, -8, 3.6, -.04, .4, paint(WOOD, 2.2, (6, .5, 6), .3)); wl = paint(['#e8c98e', '#f0d8a6'], 1.5, bk=.08); lo = paint(['#3c7d78', '#4b938c'], 2, bk=.1); fr = paint(WOOD, 3, (.6, 6, 6))
    box((0, 3.6, 3.4), (8, .1, 7), wl, bev=0); box((0, 3.52, .6), (8, .1, 1.2), lo, bev=0); box((0, 3.47, 1.24), (8, .1, .12), fr); bm = paint(DARK, 3, (1, 5, 5)); box((0, 0, 6.3), (9, 9, .1), wl, bev=0); [box((0, y, 6.12), (9, .3, .3), bm, bev=.04) for y in (-1.6, .4, 2.4)]
    for s in (-1, 1): box((s * 3.85, -2, 3.2), (.1, 13, 6.4), wl, bev=0); box((s * 3.78, -2, .6), (.1, 13, 1.2), lo, bev=0)
    box((0, 3.44, 3.5), (5.3, .12, 3.3), fr, bev=.05); box((0, 3.36, 3.5), (4.95, .06, 2.95), paint(['#1f4a3c', '#26584a', '#2c6353'], 1.1, bk=.04, rough=.85, per_obj=0), bev=.01); box((0, 3.25, 1.82), (5.3, .24, .07), fr); [cyl((-1.8 + i * .3, 3.2, 1.88), .025, .17, flat(q, .8), (0, 1.57, .2 * i)) for i, q in enumerate(('#ffffff', '#ffd25a', '#ff8a6a'))]; box((1.6, 3.2, 1.9), (.34, .13, .12), flat('#3a4a8a', .9))
    guirlande((-3.7, 3.2, 5.7), (0, 3.2, 5.75), .4, 11, CO); guirlande((0, 3.2, 5.75), (3.7, 3.2, 5.7), .4, 11, CO)
    box((-2.95, 1.7, .72), (1.3, .75, .09), fr, bev=.03); [box((-2.95 + a, 1.7 + b, .36), (.08, .08, .7), fr) for a in (-.55, .55) for b in (-.28, .28)]; cyl((-3.1, 1.7, .82), .13, .1, fr); ball((-3.1, 1.7, 1.12), .25, flat('#3f7fb5', .3)); tube([(-3.1, 1.7 + .29 * math.cos(q), 1.12 + .29 * math.sin(q)) for q in [i * .3 for i in range(22)]], .014, flat('#e0a23a', .25, 1))
    [box((-2.6 + .0 * i, 1.7, .8 + i * .1), (.5 - .03 * i, .36, .09), flat(q, .7), (0, 0, .15 * i)) for i, q in enumerate(('#8a2f2a', '#2f5a7a', '#c29a45'))]
    box((3.2, 2.3, 1.0), (.8, 1.6, 2.0), fr, bev=.03); [box((2.95, 1.75 + i * .16, 2.2 + h / 2 - .2), (.3, .13, h), flat(R.choice(['#8a2f2a', '#2f5a7a', '#3f6a45', '#c29a45', '#5a3a6a']), .7)) for i, h in enumerate([R.uniform(.45, .7) for _ in range(7)])]
    light('AREA', (-3.4, -3.2, 5.2), '#ffd79a', 460, 1.2, (.6, 1.5, .5)); light('AREA', (3, -5, 3.6), '#ffb98a', 90, 2, (0, 2, 2)); light('AREA', (0, 1.2, 5.6), '#fff0d0', 90, 2, (0, 3.4, 3.4))
SC = dict(arrivee=arrivee, arrivee_soir=arrivee_soir, parcours=parcours, carte=carte, stade=stade, classe=classe)
if __name__ == '__main__':
    a = sys.argv[1:]; OUT = a[1]; k = float(a[2]) if len(a) > 2 else 1; spp = int(a[3]) if len(a) > 3 else 48
    for n in (SC if a[0] == 'all' else a[0].split(',')):
        s = reset(); t = time.time(); SC[n](); s.cycles.samples = spp; s.render.resolution_x, s.render.resolution_y = s.get('px', (1080, 1920)); s.render.resolution_percentage = int(k * 100)
        s.render.image_settings.file_format = 'PNG'; s.render.filepath = f'{OUT}/{n}.png'; tb = time.time() - t; bpy.ops.render.render(write_still=True); print('OK', n, round(tb), round(time.time() - t), flush=True)

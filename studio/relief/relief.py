# Style « relief » : décors en vraie 3D dans Blender, au trait d'encre et à plat, avec les personnages dessinés posés dedans.
# python relief.py <dossier du film> <images : 0-90,120,…> [largeur]
# Repère : x à droite, y vers le fond, z en haut ; 1 unité = 400 px de dessin (une tête fait 0,75 de large). films/<nom>/scenes.py définit p0(S), p1(S)… qui construisent le décor et renvoient anime(t, u).
import bpy, bmesh, json, math, os, sys, random
from mathutils import Vector, Matrix, Quaternion
PI = math.pi; ICI = os.path.dirname(os.path.abspath(__file__)); ENCRE = "#1c0e2c"
cl = lambda x, a=0., b=1.: max(a, min(b, x)); seg = lambda t, a, b: cl((t - a) / (b - a)); lerp = lambda a, b, k: a + (b - a) * k; io = lambda k: k * k * (3 - 2 * k)
def sort(k): return 1 - (1 - cl(k)) ** 4                  # part vite, arrive doucement
def entre(k): return cl(k) ** 3                            # part doucement, finit vite
def rebond(k): k = cl(k); return 0 if k <= 0 else 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2
def choc(t, a, d=.35, f=17): q = t - a; return 0 if q < 0 or q > d else math.cos(q * f * 2) * (1 - q / d) ** 2
def bond(t, a, d=.4): q = (t - a) / d; return 0 if q < 0 or q > 1 else 4 * q * (1 - q)   # petit saut
def hz(n): s = math.sin(n * 127.1 + 11.7) * 43758.5453; return s - math.floor(s)
def V(*a): return Vector(a[0] if len(a) == 1 else a)
def mix(a, b, k): return V(a).lerp(V(b), k)
def lin(h):
    h = h.lstrip("#"); h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(((c / 255) / 12.92 if c / 255 <= .04045 else ((c / 255 + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) for i in (0, 2, 4)))

class Scene:
    def __init__(S, dossier, i, info):
        S.D, S.i, S.info, S.K = dossier + "/sortie/relief", i, info, info["cues"]; S.a = info["plans"][i]; S.b = (info["plans"] + [info["fin"]])[i + 1]; S.mats = {}; S.imgs = {}; S.seqs = []; S.plaques = []; S.fov = 50
        bpy.ops.wm.read_factory_settings(use_empty=True); s = S.s = bpy.context.scene; r = s.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100; r.use_persistent_data = True; r.threads_mode = "FIXED"; r.threads = 1
        s.view_settings.view_transform = "Standard"; s.render.image_settings.file_format = "JPEG"; s.render.image_settings.quality = 94; c = s.cycles; c.samples = int(os.environ.get("ECH", 2)); c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 0; c.light_sampling_threshold = 0; c.use_light_tree = False; c.transparent_max_bounces = 24; c.caustics_reflective = c.caustics_refractive = False; c.pixel_filter_type = "BLACKMAN_HARRIS"; c.filter_width = 1.3
        w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (*lin("#1c0e2c"), 1); S.monde = w.node_tree.nodes["Background"]
        cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = .02; cam.clip_end = 200; S.co = bpy.data.objects.new("cam", cam); s.collection.objects.link(S.co); s.camera = S.co
        S.lum = bpy.data.lights.new("l", "SUN"); S.lum.angle = 0; S.lo = bpy.data.objects.new("l", S.lum); s.collection.objects.link(S.lo); g = S.grp = bpy.data.node_groups.new("ambiance", "ShaderNodeTree"); g.interface.new_socket("A", in_out="OUTPUT", socket_type="NodeSocketColor"); g.interface.new_socket("F", in_out="OUTPUT", socket_type="NodeSocketColor"); g.interface.new_socket("P", in_out="OUTPUT", socket_type="NodeSocketColor"); g.interface.new_socket("M", in_out="OUTPUT", socket_type="NodeSocketFloat"); go = g.nodes.new("NodeGroupOutput")
        S.na, S.nf = g.nodes.new("ShaderNodeRGB"), g.nodes.new("ShaderNodeRGB"); g.links.new(S.na.outputs[0], go.inputs[0]); g.links.new(S.nf.outputs[0], go.inputs[1]); cd = g.nodes.new("ShaderNodeCameraData"); S.nm = g.nodes.new("ShaderNodeMapRange"); g.links.new(cd.outputs["View Distance"], S.nm.inputs[0]); S.np = g.nodes.new("ShaderNodeRGB"); g.links.new(S.np.outputs[0], go.inputs[2]); g.links.new(S.nm.outputs[0], go.inputs[3]); S.brume(); S.lumiere()
    # ---------- lumière : ambiance (ombres) + une seule source, donc des ombres nettes et aucun grain ----------
    def lumiere(S, dir=(-.5, .7, -1), force=.75, col="#fff0d0", amb="#7a6cc0", ambf=.62):
        S.lum.color = lin(col); S.lum.energy = force * PI; S.lo.rotation_mode = "QUATERNION"; S.lo.rotation_quaternion = V(dir).to_track_quat("-Z", "Y"); a = lin(amb); S.na.outputs[0].default_value = (*[x * ambf * 2 for x in a], 1); S.fl = force; S.am = [x * ambf * 2 for x in a]; S.ap = [lerp(x * ambf * 2, .62, .72) for x in a]; S.np.outputs[0].default_value = (*S.ap, 1)
    def bougie(S, pos, force=.8, col="#ffb860"): # source ponctuelle d'intensité constante
        S.lum.type = "POINT"; S.lum.shadow_soft_size = 0; S.lum.color = lin(col); S.lum.use_nodes = True; n = S.lum.node_tree; e = next(x for x in n.nodes if x.type == "EMISSION"); f = n.nodes.new("ShaderNodeLightFalloff"); f.inputs[0].default_value = 1; f.inputs[1].default_value = .6; n.links.new(f.outputs["Linear"], e.inputs[1]); S.lum.energy = force * 95; S.lo.location = pos; S.fl = force
    def intensite(S, k, amb=1.): S.lum.energy = S.fl * k * (95 if S.lum.type == "POINT" else PI); S.na.outputs[0].default_value = (*[x * amb for x in S.am], 1); S.np.outputs[0].default_value = (*[x * amb for x in S.ap], 1)
    def brume(S, col="#1c0e2c", a=100, b=200, m=0): S.nf.outputs[0].default_value = (*lin(col), 1); S.nm.inputs[1].default_value, S.nm.inputs[2].default_value, S.nm.inputs[4].default_value = a, b, m
    # ---------- matières ----------
    def image(S, f):
        if f not in S.imgs: S.imgs[f] = bpy.data.images.load(f"{S.D}/{f}")
        return S.imgs[f]
    def mat(S, col="#ffffff", tex=None, alpha=False, seul=False, rep=(1, 1), opac=1., perso=False):
        """seul : couleur telle quelle, sans lumière (ciel, halos, personnages à part)."""
        k = (col, tex, alpha, seul, rep, opac, perso)
        if k in S.mats: return S.mats[k]
        m = bpy.data.materials.new("m"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); out = n.new("ShaderNodeOutputMaterial"); rgb = n.new("ShaderNodeRGB"); rgb.outputs[0].default_value = (*lin(col), 1); C = rgb.outputs[0]; A = None; add = lambda t: n.new("ShaderNode" + t)
        if tex:
            ti = add("TexImage"); ti.image = S.image(tex); ti.extension = "REPEAT" if rep != (1, 1) else "EXTEND"; ti.name = "T"
            if rep != (1, 1): tc, mp = add("TexCoord"), add("Mapping"); l.new(tc.outputs["UV"], mp.inputs[0]); mp.inputs["Scale"].default_value = (*rep, 1); l.new(mp.outputs[0], ti.inputs[0])
            x = add("MixRGB"); x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1; l.new(ti.outputs[0], x.inputs[1]); l.new(C, x.inputs[2]); C = x.outputs[0]; A = ti.outputs[1] if alpha else None
        g = add("Group"); g.node_tree = S.grp; em = add("Emission")
        if seul: l.new(C, em.inputs[0]); sh = em.outputs[0]
        else:
            x = add("MixRGB"); x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1; l.new(C, x.inputs[1]); l.new(g.outputs[2 if perso else 0], x.inputs[2]); l.new(x.outputs[0], em.inputs[0]); df = add("BsdfDiffuse"); l.new(C, df.inputs[0]); ad = add("AddShader"); l.new(em.outputs[0], ad.inputs[0]); l.new(df.outputs[0], ad.inputs[1]); sh = ad.outputs[0]
            fo = add("Emission"); l.new(g.outputs[1], fo.inputs[0]); mx = add("MixShader"); l.new(g.outputs[3], mx.inputs[0]); l.new(sh, mx.inputs[1]); l.new(fo.outputs[0], mx.inputs[2]); sh = mx.outputs[0]
        if A or opac < 1:
            tr = add("BsdfTransparent"); mx = add("MixShader"); mx.name = "X"
            if A: mu = add("Math"); mu.operation = "MULTIPLY"; mu.name = "O"; l.new(A, mu.inputs[0]); mu.inputs[1].default_value = opac; l.new(mu.outputs[0], mx.inputs[0])
            else: mx.inputs[0].default_value = opac
            l.new(tr.outputs[0], mx.inputs[1]); l.new(sh, mx.inputs[2]); sh = mx.outputs[0]
        l.new(sh, out.inputs[0]); S.mats[k] = m; return m
    def encre(S, dos=False):
        k = ("encre", dos)
        if k not in S.mats:
            m = bpy.data.materials.new("encre"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); out = n.new("ShaderNodeOutputMaterial"); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*lin(ENCRE), 1)
            if dos: ge, lp, mx, tr, ma = (n.new("ShaderNode" + q) for q in ("NewGeometry", "LightPath", "MixShader", "BsdfTransparent", "Math")); ma.operation = "MAXIMUM"; l.new(ge.outputs["Backfacing"], ma.inputs[0]); l.new(lp.outputs["Is Shadow Ray"], ma.inputs[1]); l.new(ma.outputs[0], mx.inputs[0]); l.new(e.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
            else: l.new(e.outputs[0], out.inputs[0])
            S.mats[k] = m
        return S.mats[k]
    # ---------- formes ----------
    def objet(S, me, pos=(0, 0, 0), rot=(0, 0, 0), ech=1): o = bpy.data.objects.new("o", me); S.s.collection.objects.link(o); o.location = pos; o.rotation_euler = rot; o.scale = (ech,) * 3 if isinstance(ech, (int, float)) else ech; return o
    def forme(S, Vs, Fs, mats, idx=None, uv=None, trait=.014, coque=0., lisse=False):
        """trait : tubes d'encre sur les arêtes vives ; coque : contour d'encre des formes rondes."""
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in Vs]; L = bm.loops.layers.uv.new("uv")
        for i, f in enumerate(Fs):
            q = bm.faces.new([vs[j] for j in f]); q.material_index = idx[i] if idx else 0; q.smooth = lisse
            if uv: 
                for lo, c in zip(q.loops, uv[i]): lo[L].uv = c
        bm.normal_update(); n = len(mats)
        if coque:
            nn = [v.normal.copy() for v in vs]; w = [bm.verts.new(v.co + m * coque) for v, m in zip(vs, nn)]
            for f in Fs: q = bm.faces.new([w[j] for j in reversed(f)]); q.material_index = n + 1
        if trait:
            E = [e for e in bm.edges if e.verts[0] in set(vs) and (len(e.link_faces) < 2 or e.calc_face_angle(0) > .6)] if len(vs) < 4000 else []
            segs = [(e.verts[0].co.copy(), e.verts[1].co.copy()) for e in E if not (coque and any(f.material_index == n + 1 for f in e.link_faces))]
            for a, b in segs:
                d = (b - a)
                if d.length < 1e-5: continue
                d.normalize(); p = d.orthogonal().normalized(); q = d.cross(p); a2, b2 = a - d * trait * .6, b + d * trait * .6; A, B = [], []
                for k in range(5): z = k * 2 * PI / 5; off = (p * math.cos(z) + q * math.sin(z)) * trait; A.append(bm.verts.new(a2 + off)); B.append(bm.verts.new(b2 + off))
                for k in range(5): bm.faces.new([A[k], A[(k + 1) % 5], B[(k + 1) % 5], B[k]]).material_index = n
                bm.faces.new(A[::-1]).material_index = n; bm.faces.new(B).material_index = n
        me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free()
        for m in mats: me.materials.append(m)
        me.materials.append(S.encre()); me.materials.append(S.encre(True)); return me
    def boite(S, dim, col="#fff", tex=None, face=None, dessus=None, rep=None, trait=.014, jeu=.0, g=1):
        """boîte centrée en x, y et posée sur z = 0. tex : toutes les faces ; face : image de la face avant ; dessus : image du dessus."""
        w, d, h = dim; x, y = w / 2, d / 2; P = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, h), (x, -y, h), (x, y, h), (-x, y, h)]; P = [tuple(c + (hz(g * 7 + i * 3 + j) - .5) * jeu for j, c in enumerate(p)) for i, p in enumerate(P)]
        F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)]; sz = [(w, h), (d, h), (w, h), (d, h), (w, d), (w, d)]; base = S.mat(col, tex, rep=(1.0001, 1)) if tex else S.mat(col); M = [base]; ix = [0] * 6; q = rep or 2.; U = [[(0, 0), (a / q, 0), (a / q, b / q), (0, b / q)] if tex else [(0, 0), (1, 0), (1, 1), (0, 1)] for a, b in sz]
        for im, k in ((face, 0), (dessus, 4)):
            if im: M.append(S.mat("#ffffff", im)); ix[k] = len(M) - 1; U[k] = [(0, 0), (1, 0), (1, 1), (0, 1)]
        return S.forme(P, F, M, ix, U, trait)
    def plaque(S, w, h, tex=None, col="#ffffff", alpha=True, seul=False, rep=(1, 1), trait=0, bas=False, opac=1.): # image debout, face à -y
        z = 0 if bas else -h / 2; return S.forme([(-w / 2, 0, z), (w / 2, 0, z), (w / 2, 0, z + h), (-w / 2, 0, z + h)], [(0, 1, 2, 3)], [S.mat(col, tex, alpha and bool(tex), seul, rep, opac)], None, [[(0, 0), (1, 0), (1, 1), (0, 1)]], trait)
    def sol(S, w, d, tex=None, col="#ffffff", rep=(1, 1), seul=False): return S.forme([(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0)], [(0, 1, 2, 3)], [S.mat(col, tex, False, seul, rep)], None, [[(0, 0), (1, 0), (1, 1), (0, 1)]], 0)
    def tour(S, prof, col="#fff", n=20, coque=.014, trait=0, cols=None): # forme de révolution : [(rayon, z)…]
        P, F, ix = [], [], []; M = [S.mat(c) for c in (cols or [col])]
        for r, z in prof: P += [(r * math.cos(k * 2 * PI / n), r * math.sin(k * 2 * PI / n), z) for k in range(n)]
        for j in range(len(prof) - 1):
            for k in range(n): F.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k)); ix.append(j if cols else 0)
        F.append(tuple(range(n))[::-1]); F.append(tuple((len(prof) - 1) * n + k for k in range(n))); ix += [0, len(M) - 1]; return S.forme(P, F, M, ix, None, trait, coque)
    def boule(S, r, col, n=16, coque=.014): return S.tour([(max(r * math.sin(a), .001), -r * math.cos(a)) for a in [PI * k / 9 for k in range(10)]], col, n, coque)
    def decoupe(S, pts, ep, col, cote=None, trait=.016, face=None, debout=True): # contour 2D (x, z) épaissi
        n = len(pts); P = [(x, -ep / 2, z) for x, z in pts] + [(x, ep / 2, z) for x, z in pts]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((k + 1) % n, k, n + k, n + (k + 1) % n) for k in range(n)]; xs, zs = [p[0] for p in pts], [p[1] for p in pts]; uv0 = [((x - min(xs)) / (max(xs) - min(xs)), (z - min(zs)) / (max(zs) - min(zs))) for x, z in pts]
        return S.forme(P, F, [S.mat("#ffffff", face) if face else S.mat(col), S.mat(cote or col)], [0, 0] + [1] * n, [uv0, uv0[::-1]] + [[(0, 0)] * 4] * n, trait)
    def texte(S, s, taille=1, col="#ffd23d", police="open-sans-800", ep=.09, bord=.03):
        f = bpy.data.fonts.load(f"{ICI}/../polices/{police}.ttf"); pere = S.objet(None)
        for k, (c, off, e, y) in enumerate(((None, bord, ep * .9, .03), (col, 0, ep, 0))):
            cu = bpy.data.curves.new("t", "FONT"); cu.body = s; cu.font = f; cu.size = taille; cu.align_x = cu.align_y = "CENTER"; cu.extrude = e; cu.offset = off; cu.resolution_u = 4; cu.materials.append(S.mat(c, seul=True) if c else S.encre()); o = S.objet(cu, (0, y, 0), (PI / 2, 0, 0)); o.parent = pere
        return pere
    # ---------- objets tout faits ----------
    def livre(S, w=.62, d=.44, h=.1, col="#b3312a", g=1): # couverture + tranche
        w *= .9 + .2 * hz(g); p = S.objet(None); S.objet(S.boite((w, d, h), col, trait=.011, g=g)).parent = p; S.objet(S.boite((w - .06, .03, h * .62), "#f3e7c4", trait=.006), (0, -d / 2 - .004, h * .19)).parent = p; return p
    LIV = ("#b3312a", "#1f5f9a", "#1f8a5a", "#c9901c", "#6b3aa0", "#d06a3a", "#3f7a8a")
    def pile(S, x, y, z, n, g=1, w=.62): # pile de livres et de liasses
        L = []; 
        for i in range(n):
            q = hz(g * 13 + i); h = .07 + .06 * hz(g + i * 5); o = S.livre(w, w * .72, h, S.LIV[int(hz(g * 3 + i * 7) * 7)], g + i) if q > .35 else S.liasse(w * .95, w * .68, h * .8, g + i); o.location = (x + (hz(g + i * 11) - .5) * .09, y + (hz(g + i * 17) - .5) * .06, z); o.rotation_euler.z = (hz(g * 2 + i) - .5) * .45; o["z"] = z; z += h if q > .35 else h * .8; L.append(o)
        return L, z
    def liasse(S, w=.6, d=.44, h=.08, g=1, tex="tex/feuille1.png"): return S.objet(S.boite((w, d, h), "#efe0b8", dessus=tex, trait=.01, jeu=.02, g=g))
    def feuille(S, n=1, w=.42, h=.56): # une feuille souple, à plat
        P, F, U = [], [], []; N = 5
        for j in range(N + 1):
            for i in (0, 1): P.append(((i - .5) * w, (j / N - .5) * h, .035 * math.sin(j / N * PI * 1.3 + n)))
        for j in range(N): F.append((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)); U.append([(0, j / N), (1, j / N), (1, (j + 1) / N), (0, (j + 1) / N)])
        return S.forme(P, F, [S.mat("#ffffff", f"tex/feuille{n % 3 + 1}.png")], None, U, .007)
    def table(S, w=3., d=1.0, h=.78, y=0, bois="bois_roux", tiroirs=True):
        S.objet(S.boite((w, d, .07), tex=f"tex/{bois}.png", rep=1.6), (0, y, h - .07)); S.objet(S.boite((w - .2, d - .16, h - .07), "#8a3f18" if bois == "bois_roux" else "#4a2030", trait=.014), (0, y, 0))
        if tiroirs:
            for k in range(int(w / .8)): x = (k - (int(w / .8) - 1) / 2) * .82; S.objet(S.boite((.68, .03, .24), "#a8521f" if bois == "bois_roux" else "#5e2a3c", trait=.011), (x, y - d / 2 + .075, h - .36)); S.objet(S.boule(.032, "#e8b23a", 8, .01), (x, y - d / 2 + .04, h - .24))
    def chandelle(S, x, y, z, h=.34):
        S.objet(S.tour([(.17, 0), (.19, .03), (.06, .05), (.07, .1)], "#d9a02a"), (x, y, z)); S.objet(S.tour([(.055, .08), (.055, h), (.03, h + .015)], "#f7eed2", 12), (x, y, z)); f = S.carte(.13, .2, "tex/flamme.png", (x, y - .005, z + h + .1), seul=True); return f
    def tasse(S, x, y, z, col="#7fa0c4"): S.objet(S.tour([(.085, 0), (.1, .16), (.085, .16), (.08, .13)], cols=[col, col, "#3a1c14"]), (x, y, z)); S.objet(S.boite((.05, .03, .09), col, trait=.008), (x + .12, y, z + .035))
    def encrier(S, x, y, z): S.objet(S.tour([(.09, 0), (.07, .09), (.04, .1), (.045, .13)], "#3a2f70", 10), (x, y, z))
    def sapin(S, x, y, h=2., neige=True, z=0):
        S.objet(S.boite((.16, .16, h * .2), "#6b3a1c"), (x, y, z))
        for k in range(4): r = h * (.3 - .055 * k); b = h * (.14 + .19 * k); S.objet(S.tour([(r, b), (r * .12, b + h * .3)], "#1d5a58" if k % 2 else "#236a62", 9, .02), (x, y, z)); neige and S.objet(S.tour([(r * .62, b + h * .118), (r * .1, b + h * .31)], "#f4f2ff", 9, 0), (x, y, z + .012))
    def carte(S, w, h, tex, pos, seul=False, alpha=True, suit=True, bas=False, col="#ffffff", opac=1.): # image toujours tournée vers la caméra
        o = S.objet(S.plaque(w, h, tex, col, alpha, seul, bas=bas, opac=opac), pos)
        if suit: S.plaques.append(o)
        return o
    def mur(S, tex, w=5.5, h=4.8, y=2., lambris=True, cotes=True):
        for x, yy, rz, ww in ((0, y, 0, w), (-w / 2, y - 2.5, PI / 2, 5), (w / 2, y - 2.5, -PI / 2, 5))[:3 if cotes else 1]:
            S.objet(S.plaque(ww, h, f"tex/{tex}.png", alpha=False, rep=(ww / 1.84, h / 3), bas=True), (x, yy, 0), (0, 0, rz))
            if lambris: d = Matrix.Rotation(rz, 3, "Z") @ V(0, -.03, 0); S.objet(S.plaque(ww, 1.05, "tex/lambris.png", alpha=False, rep=(ww / 1.5, 1), bas=True), V(x, yy, 0) + d, (0, 0, rz)); S.objet(S.boite((ww, .1, .07), "#d9a02a"), V(x, yy, 1.05) + d, (0, 0, rz)); S.objet(S.boite((ww, .08, .12), "#7a3a14"), V(x, yy, 0) + d, (0, 0, rz))
        S.objet(S.boite((w, .12, .14), "#d9a02a"), (0, y - .05, h - .1))
    def parquet(S, tex="bois_roux", w=9, d=9): S.objet(S.sol(w, d, f"tex/{tex}.png", rep=(w / 2, d / 2)), (0, 0, 0))
    def tableau(S, tex, w, h, x, y, z, ep=.05, rz=0): return S.objet(S.plaque(w, h, f"tex/{tex}.png"), (x, y, z), (0, 0, rz))
    def etagere(S, x, y, z, n, g=1):
        S.objet(S.boite((n * .125 + .1, .34, .06), "#7a3a14"), (x, y, z)); a = x - n * .0625
        for i in range(n): w = .08 + .04 * hz(g + i); h = .34 + .16 * hz(g * 5 + i); S.objet(S.boite((w, .24, h), S.LIV[int(hz(g * 3 + i) * 7)], trait=.009), (a + w / 2, y, z + .06), (0, .12 if hz(g + i * 9) > .85 else 0, 0)); S.objet(S.boite((w * .7, .01, .025), "#f3dcae", trait=0), (a + w / 2, y - .127, z + .06 + h * .72)); a += w + .012
    # ---------- personnages et écrans animés ----------
    def acteur(S, nom, pos, ech=1.): # pos : centre de la tête
        return Acteur(S, nom, pos, ech)
    def ecran(S, nom, w, h, pos, rot=(0, 0, 0), seul=False, alpha=True, trait=0): k = f"p{S.i}_{nom}"; o = S.objet(S.plaque(w, h, f"{k}/0.png", alpha=alpha, seul=seul, trait=trait), pos, rot); S.seqs.append((S.imgs[f"{k}/0.png"], k)); return o
    # ---------- caméra ----------
    def cam(S, pos, vers, roule=0., fov=59, vie=1.):
        t = S.t; p = V(pos) + V(math.sin(t * 1.7), 0, math.cos(t * 1.3)) * .012 * vie; d = V(vers) - p; q = d.to_track_quat("-Z", "Y"); S.co.rotation_mode = "QUATERNION"; S.co.rotation_quaternion = q @ Quaternion((0, 0, 1), roule + math.sin(t * 1.1) * .004 * vie); S.co.location = p; S.co.data.angle = math.radians(fov)
    def secoue(S, k): p = S.co.location; f = int(S.t * 30); S.co.location = p + V(hz(f) - .5, 0, hz(f + 9) - .5) * k
    def ciel(S, tex, r=40, h=30, y=30, z=-3, ouest=0):
        S.monde.inputs[0].default_value = (*lin({"jour": "#3f8fd0", "nuit": "#0d0b38", "aurore": "#0b0a30", "couchant": "#5b3a9a"}[tex]), 1); S.objet(S.plaque(r, h, f"tex/{tex}.png", alpha=False, seul=True, bas=True), (ouest, y, z))
    def flocons(S, n=130, boite=((-4, 4), (-3, 6), (0, 5)), v=.5, col="#ffffff", r=.022, g=3): # neige ou poussière en volume
        me = S.forme([(-r, 0, 0), (0, 0, -r), (r, 0, 0), (0, 0, r)], [(0, 1, 2, 3)], [S.mat(col, seul=True)], trait=0); L = []
        for i in range(n): o = S.objet(me, ech=.6 + hz(i + g) * .9); o["g"] = i + g * 100.; L.append(o)
        (x0, x1), (y0, y1), (z0, z1) = boite
        def bouge(t, vent=0.):
            for o in L:
                i = o["g"]; d = .5 + hz(i) * .9; z = z1 - ((hz(i + 50) + t * v * d / (z1 - z0)) % 1) * (z1 - z0); x = x0 + ((hz(i + 99) + (t * vent + math.sin(t * d + i) * .05) / (x1 - x0)) % 1) * (x1 - x0); o.location = (x, lerp(y0, y1, hz(i + 7)), z); o.rotation_euler.y = t * d
        return bouge
    def images(S, t): # avance les dessins animés
        k = int((t - S.a) * 15 + 1e-6)
        for im, nom in S.seqs:
            f = f"{S.D}/{nom}/{min(k, S.info['images'][nom] - 1)}.png"
            if im.filepath != f: im.filepath = f; im.reload()
    def suit(S): # tourne les plaques vers la caméra
        c = S.co.location
        for o in S.plaques: 
            if o.get("fixe"): continue
            w = o.matrix_world.translation if o.parent else o.location; o.rotation_euler.z = math.atan2(c.x - w.x, w.y - c.y)

class Acteur:
    def __init__(A, S, nom, pos, ech):
        k = f"p{S.i}_{nom}"; m = S.mat("#ffffff", f"{k}/0.png", True, False, perso=True); z1, z0 = 440 / 400, (440 - 1240) / 400; me = S.forme([(-1, 0, z0), (1, 0, z0), (1, 0, z1), (-1, 0, z1)], [(0, 1, 2, 3)], [m], None, [[(0, 0), (1, 0), (1, 1), (0, 1)]], 0); A.o = S.objet(me, pos, ech=ech); A.e = ech; A.p = V(pos); S.seqs.append((S.imgs[f"{k}/0.png"], k)); S.plaques.append(A.o)
    def pose(A, x=None, y=None, z=None, large=1., haut=1., penche=0.): # écrasement et étirement autour des pieds
        p = A.p.copy(); 
        if x is not None: p.x = x
        if y is not None: p.y = y
        if z is not None: p.z = z
        A.o.location = p; A.o.scale = (A.e * large, 1, A.e * haut); A.o.rotation_euler.y = penche
    def saut(A, t, a, h=.3, d=.4): k = bond(t, a, d); s = choc(t, a + d, .3, 9) * .12; A.pose(z=A.p.z + h * k - s * .6, large=1 + s - .07 * k, haut=1 - s + .09 * k)

def principal():
    dossier, quoi = sys.argv[1], sys.argv[2]; info = json.load(open(dossier + "/sortie/relief/info.json")); sys.path.insert(0, dossier); sys.path.insert(0, ICI); sys.modules["relief"] = sys.modules["__main__"]; import scenes
    L = []; 
    for q in quoi.split(","): q, _, pas = q.partition("/"); a, _, b = q.partition("-"); L += range(int(a), int(b or a) + 1, int(pas or 1))
    pct = int(sys.argv[3]) if len(sys.argv) > 3 else 80; S = None; im = f"{dossier}/sortie/relief/{os.environ.get('IM', 'im')}"; os.makedirs(im, exist_ok=True); reprise = "reprise" in sys.argv; saute = getattr(scenes, "SANS", ())
    for f in L:
        t = f / 30; i = max(k for k, a in enumerate(info["plans"]) if t >= a - 1e-6)
        if i in saute or (reprise and os.path.exists(f"{im}/{f}.jpg")): continue
        if S is None or S.i != i: S = Scene(dossier, i, info); S.t = t; anime = getattr(scenes, f"p{i}")(S); S.s.render.resolution_percentage = pct
        S.t = t; S.images(t); anime(t, t - S.a); S.suit(); S.s.render.filepath = f"{im}/{f}.jpg"; bpy.ops.render.render(write_still=True); print("IM", f, flush=True)
if __name__ == "__main__": principal()

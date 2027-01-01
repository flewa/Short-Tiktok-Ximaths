# Style « cinéma » : rendu physique (Cycles) : matières PBR, lumière rebondie, vrais reflets, peau translucide, mer simulée, pluie, feu, éclats.
# python cine.py <dossier du film> <images : 0-90,120,0-90/2…> [taille en %] [reprise]      même usage que relief.py
# Repère : x à droite, y vers le fond, z en haut ; un personnage mesure 1,75. films/<nom>/scenes.py définit p0(S), p1(S)… qui construisent et renvoient anime(t, u).
import bpy, bmesh, json, math, os, sys, random
from mathutils import Vector, Matrix, Quaternion, noise
PI = math.pi; ICI = os.path.dirname(os.path.abspath(__file__))
cl = lambda x, a=0., b=1.: max(a, min(b, x)); seg = lambda t, a, b: cl((t - a) / (b - a)); lerp = lambda a, b, k: a + (b - a) * k; io = lambda k: cl(k) ** 2 * (3 - 2 * cl(k))
def sort(k): return 1 - (1 - cl(k)) ** 4
def entre(k): return cl(k) ** 3
def rebond(k): k = cl(k); return 0 if k <= 0 else 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2
def choc(t, a, d=.35, f=17): q = t - a; return 0 if q < 0 or q > d else math.cos(q * f * 2) * (1 - q / d) ** 2
def hz(n): s = math.sin(n * 127.1 + 11.7) * 43758.5453; return s - math.floor(s)
def V(*a): return Vector(a[0] if len(a) == 1 else a)
def mix(a, b, k): return V(a).lerp(V(b), k)
def lin(h):
    if not isinstance(h, str): return tuple(h)
    h = h.lstrip("#"); return tuple(((c / 255) / 12.92 if c / 255 <= .04045 else ((c / 255 + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) for i in (0, 2, 4)))

class Cine:
    def __init__(S, dossier, i, info):
        S.D, S.i, S.info, S.K = dossier + "/sortie/relief", i, info, info["cues"]; S.a = info["plans"][i]; S.b = (info["plans"] + [info["fin"]])[i + 1]; S.mats = {}; S.bouge = []; S.flou = .5; S.final = True
        bpy.ops.wm.read_factory_settings(use_empty=True); s = S.s = bpy.context.scene; r = s.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = 1080, 1920; r.use_persistent_data = True; r.threads_mode = "FIXED"; r.threads = int(os.environ.get("FILS", 1)); r.image_settings.file_format = "PNG"; r.image_settings.compression = 20
        s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"; c = s.cycles; c.samples = int(os.environ.get("ECH", 4)); c.use_light_tree = False; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.adaptive_min_samples = 4; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4; c.volume_bounces = 0; c.transparent_max_bounces = 24; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 12; c.caustics_reflective = c.caustics_refractive = False; c.blur_glossy = 1
        cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.clip_start = .01; cam.clip_end = 900; S.co = bpy.data.objects.new("cam", cam); s.collection.objects.link(S.co); s.camera = S.co; cam.dof.use_dof = True; cam.dof.aperture_blades = 7; cam.dof.aperture_ratio = 1.25
        S._monde(); S._brume(); S.flash = None
    # ---------- ciel : dégradé, nuages en volume simulés, soleil, étoiles ----------
    def _monde(S):
        w = bpy.data.worlds.new("w"); S.s.world = w; w.use_nodes = True; w.cycles.sampling_method = "MANUAL"; w.cycles.sample_map_resolution = 128; S.wn, S.wl = w.node_tree.nodes, w.node_tree.links
    def ciel(S, bas="#f2a65a", haut="#274a86", sol="#20242c", force=1., nuages=0., ncol="#ffffff", nombre="#5a5f74", etoiles=0., soleil=None, scol="#ffdca0", halo=1., ech=2.2, seuil=.5):
        """bas, haut : couleurs à l'horizon et au zénith ; soleil : direction (x, y, z) du disque lumineux ; nuages : 0 à 1."""
        n, l = S.wn, S.wl; n.clear(); N = lambda k, **a: S._n(n, k, **a); out = N("OutputWorld"); bg = S.fond = N("Background"); l.new(bg.outputs[0], out.inputs[0]); bg.inputs[1].default_value = force; S.ff = force
        tc = N("TexCoord"); g = tc.outputs["Generated"]; sx = N("SeparateXYZ"); l.new(g, sx.inputs[0]); z = sx.outputs[2]
        ra = N("ValToRGB"); mr = N("MapRange"); l.new(z, mr.inputs[0]); mr.inputs[1].default_value = -.12; mr.inputs[2].default_value = .75; l.new(mr.outputs[0], ra.inputs[0]); e = ra.color_ramp.elements; e[0].color = (*lin(sol), 1); e[0].position = .1; e[1].color = (*lin(haut), 1); m = e.new(.145); m.color = (*lin(bas), 1); q = e.new(.42); q.color = (*[lerp(a, b, .62) for a, b in zip(lin(bas), lin(haut))], 1); C = ra.outputs[0]
        mul = lambda a, b: S._math(n, l, "MULTIPLY", a, b)
        if soleil:
            d = V(soleil).normalized(); dp = N("VectorMath"); dp.operation = "DOT_PRODUCT"; l.new(g, dp.inputs[0]); dp.inputs[1].default_value = d; v = S._math(n, l, "MAXIMUM", dp.outputs["Value"], 0.)
            for p, f in ((2600, 14.), (60, .9 * halo), (7, .5 * halo)): C = S._mixc(n, l, "ADD", mul(S._math(n, l, "POWER", v, p), f), C, (*lin(scol), 1))
        if etoiles:
            vo = N("TexVoronoi"); vo.inputs["Scale"].default_value = 130; l.new(g, vo.inputs["Vector"]); C = S._mixc(n, l, "ADD", S._math(n, l, "LESS_THAN", vo.outputs["Distance"], .06), C, (etoiles,) * 3 + (1,))
        if nuages: # fbm étiré vers l'horizon ; la deuxième lecture, décalée vers le soleil, donne le volume
            dv = N("VectorMath"); dv.operation = "DIVIDE"; l.new(g, dv.inputs[0]); cz = N("CombineXYZ"); zz = S._math(n, l, "ADD", S._math(n, l, "ABSOLUTE", z, 0), .16); [l.new(zz, cz.inputs[k]) for k in range(3)]; l.new(cz.outputs[0], dv.inputs[1]); S.vent = N("VectorMath"); S.vent.operation = "ADD"; l.new(dv.outputs[0], S.vent.inputs[0]); L = []
            for off in (0, .1):
                ad = N("VectorMath"); ad.operation = "ADD"; l.new(S.vent.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = V(soleil or (0, 0, 1)) * off; no = N("TexNoise"); no.inputs["Scale"].default_value = ech; no.inputs["Detail"].default_value = 7; no.inputs["Roughness"].default_value = .58; no.inputs["Distortion"].default_value = .25; l.new(ad.outputs[0], no.inputs["Vector"]); L.append(no.outputs[0])
            dens = N("MapRange"); dens.interpolation_type = "SMOOTHSTEP"; l.new(L[0], dens.inputs[0]); dens.inputs[1].default_value = seuil; dens.inputs[2].default_value = seuil + .22; lu = N("MapRange"); l.new(S._math(n, l, "SUBTRACT", L[0], L[1]), lu.inputs[0]); lu.inputs[1].default_value = -.06; lu.inputs[2].default_value = .09; cc = S._mixc(n, l, "MIX", lu.outputs[0], (*lin(nombre), 1), (*lin(ncol), 1)); ho = N("MapRange"); l.new(z, ho.inputs[0]); ho.inputs[1].default_value = .0; ho.inputs[2].default_value = .14; C = S._mixc(n, l, "MIX", mul(mul(dens.outputs[0], ho.outputs[0]), nuages), C, cc)
        l.new(C, bg.inputs[0]); return bg
    @staticmethod
    def _n(n, k, **a):
        x = n.new("ShaderNode" + k)
        for q, v in a.items(): x.inputs[q].default_value = v
        return x
    @staticmethod
    def _math(n, l, op, a, b=0.):
        m = n.new("ShaderNodeMath"); m.operation = op
        for k, v in enumerate((a, b)): l.new(v, m.inputs[k]) if hasattr(v, "node") else setattr(m.inputs[k], "default_value", v)
        return m.outputs[0]
    @staticmethod
    def _mixc(n, l, mode, f, a, b):
        m = n.new("ShaderNodeMix"); m.data_type = "RGBA"; m.blend_type = mode; m.clamp_factor = mode == "MIX"
        for k, v in ((0, f), (6, a), (7, b)): l.new(v, m.inputs[k]) if hasattr(v, "node") else setattr(m.inputs[k], "default_value", v)
        return m.outputs[2]
    # ---------- brume : épaissit avec la distance et vers le sol (perspective aérienne, eau qui absorbe) ----------
    def _brume(S):
        g = S.gb = bpy.data.node_groups.new("brume", "ShaderNodeTree"); g.interface.new_socket("S", in_out="INPUT", socket_type="NodeSocketShader"); g.interface.new_socket("S", in_out="OUTPUT", socket_type="NodeSocketShader"); n, l = g.nodes, g.links; gi, go = n.new("NodeGroupInput"), n.new("NodeGroupOutput"); lp = n.new("ShaderNodeLightPath"); S.be = n.new("ShaderNodeEmission"); S.bd = n.new("ShaderNodeValue"); S.bh = n.new("ShaderNodeValue"); ge = n.new("ShaderNodeNewGeometry"); sx = n.new("ShaderNodeSeparateXYZ"); l.new(ge.outputs["Position"], sx.inputs[0]); M = lambda *a: S._math(n, l, *a)
        h = M("EXPONENT", M("MULTIPLY", M("MAXIMUM", sx.outputs[2], 0.), M("MULTIPLY", S.bh.outputs[0], -1.))); f = M("SUBTRACT", 1., M("EXPONENT", M("MULTIPLY", M("MULTIPLY", lp.outputs["Ray Length"], S.bd.outputs[0]), M("MULTIPLY", h, -1.)))); vis = M("MAXIMUM", lp.outputs["Is Camera Ray"], lp.outputs["Is Glossy Ray"]); mx = n.new("ShaderNodeMixShader"); l.new(M("MULTIPLY", f, vis), mx.inputs[0]); l.new(gi.outputs[0], mx.inputs[1]); l.new(S.be.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], go.inputs[0]); S.brume("#000000", 0)
    def brume(S, col, dens=.02, haut=0., force=1.): S.be.inputs[0].default_value = (*lin(col), 1); S.be.inputs[1].default_value = force; S.bd.outputs[0].default_value = dens; S.bh.outputs[0].default_value = haut
    # ---------- matières ----------
    def _base(S, k):
        m = bpy.data.materials.new(str(k)); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); out = n.new("ShaderNodeOutputMaterial"); b = n.new("ShaderNodeBsdfPrincipled"); g = n.new("ShaderNodeGroup"); g.node_tree = S.gb; l.new(b.outputs[0], g.inputs[0]); l.new(g.outputs[0], out.inputs[0]); return m, n, l, b, g
    def mat(S, col="#ffffff", rug=.5, metal=0., relief=0., grain=12., varie=.0, use=.0, vernis=0., velours=0., chair=0., lum=0., verre=0., irise=0., aniso=0., ior=1.5, tex=None, mouille=0., brut=False):
        """relief : bosses (force) ; grain : finesse ; varie : variation de teinte ; use : rayures et taches dans la brillance ; irise : épaisseur de film en nm ; mouille : 0 à 1."""
        k = (str(col), rug, metal, relief, grain, varie, use, vernis, velours, chair, lum, verre, irise, aniso, ior, tex, mouille, brut)
        if k in S.mats: return S.mats[k]
        m, n, l, b, g = S._base("m"); c = lin(col); I = b.inputs; I["Base Color"].default_value = (*c, 1); I["Roughness"].default_value = rug; I["Metallic"].default_value = metal; I["IOR"].default_value = ior; I["Coat Weight"].default_value = max(vernis, mouille); I["Coat Roughness"].default_value = .05; I["Sheen Weight"].default_value = velours; I["Sheen Roughness"].default_value = .4; I["Transmission Weight"].default_value = verre; I["Anisotropic"].default_value = aniso
        if irise: I["Thin Film Thickness"].default_value = irise; I["Thin Film IOR"].default_value = 1.4
        if chair: I["Subsurface Weight"].default_value = chair; I["Subsurface Radius"].default_value = (1., .35, .2); I["Subsurface Scale"].default_value = .06
        if lum: I["Emission Color"].default_value = (*c, 1); I["Emission Strength"].default_value = lum
        C = None; tc = n.new("ShaderNodeTexCoord"); P = tc.outputs["Object"]
        if tex: ti = n.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load(f"{S.D}/{tex}", check_existing=True); l.new(tc.outputs["UV"], ti.inputs[0]); C = ti.outputs[0]; lum and l.new(C, I["Emission Color"])
        if varie or relief or use:
            no = S._n(n, "TexNoise", Scale=grain, Detail=5, Roughness=.6); l.new(P, no.inputs["Vector"])
            if varie: q = n.new("ShaderNodeMapRange"); l.new(no.outputs[0], q.inputs[0]); q.inputs[1].default_value = .3; q.inputs[2].default_value = .7; q.inputs[3].default_value = 1 - varie; q.inputs[4].default_value = 1 + varie * .6; C = S._mixc(n, l, "MULTIPLY", 1., C or (*c, 1), q.outputs[0])
            if use: n2 = S._n(n, "TexNoise", Scale=grain * .35, Detail=3); l.new(P, n2.inputs["Vector"]); q = n.new("ShaderNodeMapRange"); l.new(n2.outputs[0], q.inputs[0]); q.inputs[1].default_value = .35; q.inputs[2].default_value = .65; q.inputs[3].default_value = cl(rug - use); q.inputs[4].default_value = cl(rug + use); l.new(q.outputs[0], I["Roughness"])
            if relief: bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = relief; bu.inputs["Distance"].default_value = .25 / grain; l.new(no.outputs[0], bu.inputs["Height"]); l.new(bu.outputs[0], I["Normal"])
        if C: l.new(C, I["Base Color"])
        if brut: l.new(b.outputs[0], next(x for x in n if x.type == "OUTPUT_MATERIAL").inputs[0])
        S.mats[k] = m; return m
    def marbre(S, col="#f1e9dc", veine="#8d8a92", ech=1.2, rug=.22, mouille=0.):
        k = ("marbre", col, veine, ech, rug, mouille)
        if k in S.mats: return S.mats[k]
        m, n, l, b, g = S._base("marbre"); tc = n.new("ShaderNodeTexCoord"); no = S._n(n, "TexNoise", Scale=ech, Detail=9, Roughness=.62, Distortion=1.1); l.new(tc.outputs["Object"], no.inputs["Vector"]); v = S._math(n, l, "ABSOLUTE", S._math(n, l, "SUBTRACT", no.outputs[0], .5)); r = n.new("ShaderNodeMapRange"); l.new(v, r.inputs[0]); r.inputs[1].default_value = .0; r.inputs[2].default_value = .07; r.inputs[3].default_value = .75; r.inputs[4].default_value = 0; C = S._mixc(n, l, "MIX", r.outputs[0], (*lin(col), 1), (*lin(veine), 1)); l.new(C, b.inputs["Base Color"]); f = S._n(n, "TexNoise", Scale=7, Detail=5); l.new(tc.outputs["Object"], f.inputs["Vector"]); q = n.new("ShaderNodeMapRange"); l.new(f.outputs[0], q.inputs[0]); q.inputs[3].default_value = cl(rug - .12); q.inputs[4].default_value = cl(rug + .25); l.new(q.outputs[0], b.inputs["Roughness"]); bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .12; bu.inputs["Distance"].default_value = .03; l.new(f.outputs[0], bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"]); b.inputs["Subsurface Weight"].default_value = .12; b.inputs["Subsurface Scale"].default_value = .05; b.inputs["Coat Weight"].default_value = mouille; b.inputs["Coat Roughness"].default_value = .03; S.mats[k] = m; return m
    def bois(S, a="#8a5a33", c="#3c2212", ech=1., rug=.45, mouille=0., axe=0):
        k = ("bois", a, c, ech, rug, mouille, axe)
        if k in S.mats: return S.mats[k]
        m, n, l, b, g = S._base("bois"); tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); l.new(tc.outputs["Object"], mp.inputs[0]); sc = [9., 9., 9.]; sc[axe] = .7; mp.inputs["Scale"].default_value = [x * ech for x in sc]; no = S._n(n, "TexNoise", Scale=1.6, Detail=8, Roughness=.65, Distortion=.6); l.new(mp.outputs[0], no.inputs["Vector"]); q = n.new("ShaderNodeMapRange"); l.new(no.outputs[0], q.inputs[0]); q.inputs[1].default_value = .32; q.inputs[2].default_value = .68; l.new(S._mixc(n, l, "MIX", q.outputs[0], (*lin(c), 1), (*lin(a), 1)), b.inputs["Base Color"]); bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .45; bu.inputs["Distance"].default_value = .02; l.new(no.outputs[0], bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"]); r = n.new("ShaderNodeMapRange"); l.new(no.outputs[0], r.inputs[0]); r.inputs[3].default_value = rug + .25; r.inputs[4].default_value = rug - .1; l.new(r.outputs[0], b.inputs["Roughness"]); b.inputs["Coat Weight"].default_value = mouille; b.inputs["Coat Roughness"].default_value = .06; S.mats[k] = m; return m
    def oeil(S, iris="#6b3d1e"): # blanc, iris strié, pupille, cornée brillante : tout dans la matière d'une boule qui regarde vers -y
        k = ("oeil", iris)
        if k in S.mats: return S.mats[k]
        m, n, l, b, g = S._base("oeil"); tc = n.new("ShaderNodeTexCoord"); nr = n.new("ShaderNodeVectorMath"); nr.operation = "NORMALIZE"; l.new(tc.outputs["Object"], nr.inputs[0]); sx = n.new("ShaderNodeSeparateXYZ"); l.new(nr.outputs[0], sx.inputs[0]); a = S._math(n, l, "ARCCOSINE", S._math(n, l, "MULTIPLY", sx.outputs[1], -1.)); th = S._math(n, l, "ARCTAN2", sx.outputs[0], sx.outputs[2]); cb = n.new("ShaderNodeCombineXYZ"); l.new(S._math(n, l, "MULTIPLY", th, 3.), cb.inputs[0]); no = S._n(n, "TexNoise", Scale=3., Detail=3); l.new(cb.outputs[0], no.inputs["Vector"]); ra = n.new("ShaderNodeValToRGB"); l.new(S._math(n, l, "MULTIPLY", a, 1.), ra.inputs[0]); e = ra.color_ramp.elements; c = lin(iris); cl3 = tuple(min(1, x * 2.6 + .03) for x in c)
        e[0].position = .0; e[0].color = (.004, .003, .004, 1); e[1].position = 1; e[1].color = (.8, .78, .76, 1)
        for p, q in ((.30, (.004, .003, .004)), (.33, c), (.50, cl3), (.60, tuple(x * .25 for x in c)), (.645, (.82, .80, .78))): z = e.new(p); z.color = (*q, 1)
        s2 = n.new("ShaderNodeMapRange"); l.new(no.outputs[0], s2.inputs[0]); s2.inputs[3].default_value = .6; s2.inputs[4].default_value = 1.4; l.new(S._mixc(n, l, "MULTIPLY", S._math(n, l, "LESS_THAN", a, .6), ra.outputs[0], s2.outputs[0]), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .25; b.inputs["Coat Weight"].default_value = 1; b.inputs["Coat Roughness"].default_value = .01; b.inputs["Subsurface Weight"].default_value = .05; S.mats[k] = m; return m
    def lueur(S, col="#ffd070", force=6., opac=1., bords=0.): # lumière pure, réglable par S.niveau ; bords : s'efface sur les bords de la plaque (rayons, halos)
        m, n, l, b, g = S._base("lueur"); e = S._n(n, "Emission"); e.inputs[0].default_value = (*lin(col), 1); e.inputs[1].default_value = force; e.name = "E"; tr = n.new("ShaderNodeBsdfTransparent"); mx = n.new("ShaderNodeMixShader"); mx.name = "X"; out = next(x for x in n if x.type == "OUTPUT_MATERIAL"); A = opac
        va = n.new("ShaderNodeValue"); va.name = "O"; va.outputs[0].default_value = opac; A = va.outputs[0]
        if bords: tc = n.new("ShaderNodeTexCoord"); sx = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["UV"], sx.inputs[0]); f = lambda q: S._math(n, l, "POWER", S._math(n, l, "MULTIPLY", S._math(n, l, "MULTIPLY", q, S._math(n, l, "SUBTRACT", 1., q)), 4.), bords); A = S._math(n, l, "MULTIPLY", A, S._math(n, l, "MULTIPLY", f(sx.outputs[0]), f(sx.outputs[1])))
        l.new(A, mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0]); n.remove(b); n.remove(g); return m
    def niveau(S, m, force=None, opac=None):
        n = m.node_tree.nodes
        if force is not None: n["E"].inputs[1].default_value = force
        if opac is not None: n["O"].outputs[0].default_value = opac
    def fumee(S, col="#c8ccd8", opac=.5, ech=2., lum=.0): # nappe de fumée ou de brume : plaque à bords doux, trouée par du bruit ; S.defile l'anime
        m, n, l, b, g = S._base("fumee"); out = next(x for x in n if x.type == "OUTPUT_MATERIAL"); tc = n.new("ShaderNodeTexCoord"); ad = n.new("ShaderNodeVectorMath"); ad.operation = "ADD"; ad.name = "V"; l.new(tc.outputs["Object"], ad.inputs[0]); no = S._n(n, "TexNoise", Scale=ech, Detail=6, Roughness=.6, Distortion=.4); l.new(ad.outputs[0], no.inputs["Vector"]); q = n.new("ShaderNodeMapRange"); l.new(no.outputs[0], q.inputs[0]); q.inputs[1].default_value = .38; q.inputs[2].default_value = .72; sx = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["UV"], sx.inputs[0]); M = lambda *a: S._math(n, l, *a); dx, dy = M("SUBTRACT", sx.outputs[0], .5), M("SUBTRACT", sx.outputs[1], .5); d = M("SQRT", M("ADD", M("MULTIPLY", dx, dx), M("MULTIPLY", dy, dy))); bd = n.new("ShaderNodeMapRange"); bd.interpolation_type = "SMOOTHSTEP"; l.new(d, bd.inputs[0]); bd.inputs[1].default_value = .5; bd.inputs[2].default_value = .1; va = n.new("ShaderNodeValue"); va.name = "O"; va.outputs[0].default_value = opac; A = M("MULTIPLY", M("MULTIPLY", q.outputs[0], bd.outputs[0]), va.outputs[0]); df = S._n(n, "BsdfDiffuse"); df.inputs[0].default_value = (*lin(col), 1); tl = S._n(n, "BsdfTranslucent"); tl.inputs[0].default_value = (*lin(col), 1); a1 = n.new("ShaderNodeAddShader"); l.new(df.outputs[0], a1.inputs[0]); l.new(tl.outputs[0], a1.inputs[1]); sh = a1.outputs[0]
        if lum: em = S._n(n, "Emission"); em.inputs[0].default_value = (*lin(col), 1); em.inputs[1].default_value = lum; a2 = n.new("ShaderNodeAddShader"); l.new(sh, a2.inputs[0]); l.new(em.outputs[0], a2.inputs[1]); sh = a2.outputs[0]
        tr = n.new("ShaderNodeBsdfTransparent"); mx = n.new("ShaderNodeMixShader"); l.new(A, mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(sh, mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0]); n.remove(b); n.remove(g); return m
    def defile(S, m, v): m.node_tree.nodes["V"].inputs[1].default_value = v
    # ---------- lumières ----------
    def soleil(S, dir, force=3., col="#ffd9a0", angle=1.5): d = bpy.data.lights.new("s", "SUN"); d.energy = force; d.color = lin(col); d.angle = math.radians(angle); o = S.lien(bpy.data.objects.new("s", d)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V(dir).to_track_quat("-Z", "Y"); return o
    def zone(S, pos, vers, force=100., col="#ffffff", t=1., cache=True): d = bpy.data.lights.new("a", "AREA"); d.energy = force; d.color = lin(col); d.size = t; o = S.lien(bpy.data.objects.new("a", d), pos); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (V(vers) - V(pos)).to_track_quat("-Z", "Y"); o.visible_camera = not cache; return o
    def point(S, pos, force=50., col="#ff9a4a", r=.08): d = bpy.data.lights.new("p", "POINT"); d.energy = force; d.color = lin(col); d.shadow_soft_size = r; return S.lien(bpy.data.objects.new("p", d), pos)
    # ---------- formes ----------
    def lien(S, o, pos=None): S.s.collection.objects.link(o); o.location = pos or (0, 0, 0); return o
    def obj(S, me, pos=(0, 0, 0), rot=(0, 0, 0), ech=1, pere=None): o = S.lien(bpy.data.objects.new("o", me), pos); o.rotation_euler = rot; o.scale = (ech,) * 3 if isinstance(ech, (int, float)) else ech; o.parent = pere; return o
    def maille(S, Vs, Fs, mats, idx=None, uv=None, lisse=True):
        me = bpy.data.meshes.new("m"); me.from_pydata([tuple(v) for v in Vs], [], Fs); [me.materials.append(m) for m in (mats if isinstance(mats, (list, tuple)) else [mats])]
        if idx: me.polygons.foreach_set("material_index", idx)
        if uv: L = me.uv_layers.new(); [setattr(L.data[j], "uv", c) for p, us in zip(me.polygons, uv) for j, c in zip(p.loop_indices, us)]
        me.polygons.foreach_set("use_smooth", [lisse] * len(Fs)); me.update(); return me
    def boite(S, dim, m, biseau=.02, pos=(0, 0, 0), rot=(0, 0, 0), pere=None, bas=True):
        w, d, h = dim; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, "co", V(v.co.x * w, v.co.y * d, (v.co.z + (.5 if bas else 0)) * h)) for v in bm.verts]
        if biseau: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(biseau, min(dim) * .45), segments=2, profile=.6, affect="EDGES")
        me = bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free(); me.materials.append(m); return S.obj(me, pos, rot, pere=pere)
    def boule(S, r, m, pos=(0, 0, 0), ech=1, pere=None, n=32, fn=None):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=max(8, n // 2), radius=r)
        if fn: [setattr(v, "co", V(fn(v.co.copy()))) for v in bm.verts]
        me = bpy.data.meshes.new("s"); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); return S.obj(me, pos, ech=ech, pere=pere)
    def tour(S, prof, m, n=48, pos=(0, 0, 0), pere=None, plis=None, lisse=True, ferme=True): # révolution ; plis(angle, k) multiplie le rayon (k : 0 en bas, 1 en haut)
        P, F, N = [], [], len(prof)
        for j, (r, z) in enumerate(prof): P += [(r * (plis(k * 2 * PI / n, j / (N - 1)) if plis else 1) * math.cos(k * 2 * PI / n), r * (plis(k * 2 * PI / n, j / (N - 1)) if plis else 1) * math.sin(k * 2 * PI / n), z) for k in range(n)]
        for j in range(N - 1): F += [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for k in range(n)]
        if ferme: F += [tuple(range(n))[::-1], tuple((N - 1) * n + k for k in range(n))]
        return S.obj(S.maille(P, F, m, lisse=lisse), pos, pere=pere)
    def tube(S, pts, r, m, pos=(0, 0, 0), pere=None, rayons=None): # courbe épaisse, modifiable avec S.plie
        cu = bpy.data.curves.new("t", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.resolution_u = 8; cu.use_fill_caps = True; sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
        for k, p in enumerate(pts): sp.points[k].co = (*p, 1); sp.points[k].radius = rayons[k] if rayons else 1
        cu.materials.append(m); return S.obj(cu, pos, pere=pere)
    def plie(S, o, pts):
        for q, p in zip(o.data.splines[0].points, pts): q.co = (*p, 1)
    def plaque(S, w, h, m, pos=(0, 0, 0), rot=(0, 0, 0), pere=None, bas=False): z = 0 if bas else -h / 2; return S.obj(S.maille([(-w / 2, 0, z), (w / 2, 0, z), (w / 2, 0, z + h), (-w / 2, 0, z + h)], [(0, 1, 2, 3)], m, uv=[[(0, 0), (1, 0), (1, 1), (0, 1)]], lisse=False), pos, rot, pere=pere)
    def sol(S, w, d, m, pos=(0, 0, 0), n=1, fn=None):
        P = [(x / n * w - w / 2, y / n * d - d / 2, 0) for y in range(n + 1) for x in range(n + 1)]; P = [(x, y, fn(x + pos[0], y + pos[1])) for x, y, _ in P] if fn else P; F = [(y * (n + 1) + x, y * (n + 1) + x + 1, (y + 1) * (n + 1) + x + 1, (y + 1) * (n + 1) + x) for y in range(n) for x in range(n)]; return S.obj(S.maille(P, F, m), pos)
    def decoupe(S, pts, ep, m, pos=(0, 0, 0), rot=(0, 0, 0), pere=None, biseau=.0): # contour (x, z) épaissi le long de y
        bm = bmesh.new(); vs = [bm.verts.new((x, -ep / 2, z)) for x, z in pts]; f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v, "co", v.co + V(0, ep, 0)) for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        if biseau: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=biseau, segments=2, affect="EDGES")
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); me = bpy.data.meshes.new("d"); bm.to_mesh(me); bm.free(); me.materials.append(m); return S.obj(me, pos, rot, pere=pere)
    def texte(S, s, taille, m, pos=(0, 0, 0), rot=(0, 0, 0), ep=.06, police="open-sans-800", biseau=.012, pere=None):
        cu = bpy.data.curves.new("x", "FONT"); cu.body = s; cu.font = bpy.data.fonts.load(f"{ICI}/../polices/{police}.ttf", check_existing=True); cu.size = taille; cu.align_x = cu.align_y = "CENTER"; cu.extrude = ep; cu.bevel_depth = biseau; cu.bevel_resolution = 2; cu.resolution_u = 6; cu.materials.append(m); return S.obj(cu, pos, (rot[0] + PI / 2, rot[1], rot[2]), pere=pere)
    def racine(S, h, m, pos=(0, 0, 0), pere=None, n="2", ep=.06): # le signe racine et son nombre, en volume ; h : hauteur
        p = S.obj(None, pos, pere=pere); e = h * .085; L = [(-.62, .02), (-.5, .1), (-.34, -.42), (-.1, .52), (.52, .52), (.52, .42)]; A = [(x * h, z * h) for x, z in L]
        for a, b, w in ((A[0], A[1], .7), (A[1], A[2], 1.3), (A[2], A[3], .8), (A[3], A[4], .8), (A[4], A[5], .8)): S.obj(S._capsule(V(a[0], 0, a[1]), V(b[0], 0, b[1]), e * .62 * w, m), pere=p)
        S.texte(n, h * .86, m, (h * .2, 0, -.02 * h), ep=ep * h, pere=p, biseau=.02 * h); return p
    def fraction(S, a, b, h, m, pos=(0, 0, 0), pere=None, ep=.05): p = S.obj(None, pos, pere=pere); w = h * .2 * (1 + max(len(a), len(b)) * .75); S.texte(a, h * .52, m, (0, 0, h * .27), ep=ep * h, pere=p, biseau=.012 * h); S.texte(b, h * .52, m, (0, 0, -h * .27), ep=ep * h, pere=p, biseau=.012 * h); S.boite((w, ep * 2 * h, h * .055), m, .01 * h, (0, 0, 0), pere=p, bas=False); return p
    def _capsule(S, a, b, r, m, n=14):
        d = b - a; L = d.length; q = d.to_track_quat("Z", "Y"); P, F = [], []; R = [(-r, .02)] + [(-r * math.cos(x), r * math.sin(x)) for x in (PI / 6, PI / 3)] + [(0, r), (L, r)] + [(L + r * math.cos(x), r * math.sin(x)) for x in (PI / 3, PI / 6)] + [(L + r, .02)]
        for z, k in R: k = k if k != .02 else r * .02; P += [a + q @ V(k * math.cos(j * 2 * PI / n), k * math.sin(j * 2 * PI / n), z) for j in range(n)]
        for i in range(len(R) - 1): F += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for j in range(n)]
        return S.maille(P, F, m)
    def bloc(S, pts, me, echs, pere=None): # comme grappe, pour ce qui ne bouge pas : une seule grosse maille, bien plus rapide à calculer
        V0 = [v.co.copy() for v in me.vertices]; F0 = [tuple(q.vertices) for q in me.polygons]; P, F = [], []
        for k, p in enumerate(pts): e = echs[k] if hasattr(echs, "__len__") else echs; b = len(P); P += [V(p) + v * e for v in V0]; F += [tuple(i + b for i in q) for q in F0]
        return S.obj(S.maille(P, F, me.materials[0]), pere=pere)
    def grappe(S, pts, me, echs, rots=None, pere=None): # beaucoup de copies d'une même forme (instances)
        L = []
        for k, p in enumerate(pts): L.append(S.obj(me, p, rots[k] if rots else (0, 0, 0), echs[k] if hasattr(echs, "__len__") else echs, pere))
        return L
    def eclats(S, m, n, r, g=1): # cailloux anguleux
        L = []
        for k in range(n):
            bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
            for v in bm.verts: v.co *= .55 + .8 * hz(g * 31 + k * 13 + v.index)
            bmesh.ops.convex_hull(bm, input=bm.verts[:]); me = bpy.data.meshes.new("e"); bm.to_mesh(me); bm.free(); me.materials.append(m); L.append(me)
        return L
    # ---------- mer simulée (spectre de houle, écume sur les crêtes) ----------
    def mer(S, vague=1.6, vent=14., pointe=1.3, taille=30, rep=3, res=12, creux="#01141c", crete="#0f5a5e", ecume=.25, z=0., rug=.06):
        o = S.lien(bpy.data.objects.new("mer", bpy.data.meshes.new("mer")), (0, 0, z)); m = o.modifiers.new("o", "OCEAN"); m.geometry_mode = "GENERATE"; m.repeat_x = m.repeat_y = rep; m.resolution = m.viewport_resolution = res; m.spatial_size = taille; m.wave_scale = vague; m.choppiness = pointe; m.wind_velocity = vent; m.wave_alignment = .3; m.use_foam = ecume > 0; m.foam_layer_name = "ecume"; m.foam_coverage = ecume; m.random_seed = 4
        mt, n, l, b, g = S._base("mer"); ge = n.new("ShaderNodeNewGeometry"); sx = n.new("ShaderNodeSeparateXYZ"); l.new(ge.outputs["Position"], sx.inputs[0]); h = n.new("ShaderNodeMapRange"); l.new(sx.outputs[2], h.inputs[0]); h.inputs[1].default_value = z - vague * .25; h.inputs[2].default_value = z + vague * 1.3; C = S._mixc(n, l, "MIX", h.outputs[0], (*lin(creux), 1), (*lin(crete), 1))
        if ecume: at = n.new("ShaderNodeAttribute"); at.attribute_name = "ecume"; no = S._n(n, "TexNoise", Scale=5., Detail=8, Roughness=.7); l.new(ge.outputs["Position"], no.inputs["Vector"]); q = n.new("ShaderNodeMapRange"); l.new(S._math(n, l, "MULTIPLY", at.outputs["Fac"], no.outputs[0]), q.inputs[0]); q.inputs[1].default_value = .12; q.inputs[2].default_value = .42; C = S._mixc(n, l, "MIX", q.outputs[0], C, (.75, .82, .86, 1)); r = n.new("ShaderNodeMapRange"); l.new(q.outputs[0], r.inputs[0]); r.inputs[3].default_value = rug; r.inputs[4].default_value = .8; l.new(r.outputs[0], b.inputs["Roughness"])
        else: b.inputs["Roughness"].default_value = rug
        w = S._n(n, "TexNoise", Scale=3.2, Detail=4); l.new(ge.outputs["Position"], w.inputs["Vector"]); bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .18; bu.inputs["Distance"].default_value = .05; l.new(w.outputs[0], bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"]); l.new(C, b.inputs["Base Color"]); b.inputs["IOR"].default_value = 1.33; l.new(C, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .05; o.data.materials.append(mt); return o, m
    def hauteur(S, mer, x, y): # niveau de la mer sous un point, pour faire flotter un objet
        dg = bpy.context.evaluated_depsgraph_get(); e = mer.evaluated_get(dg); ok, p, nm, _ = e.ray_cast(V(x, y, 30) - mer.location, V(0, 0, -1)); return (p.z + mer.location.z, nm) if ok else (mer.location.z, V(0, 0, 1))
    def flotte(S, mer, m, pts, a, b, vit=1., pas=.16, doux=2): # hauteur et pente de la mer sous un point, calculées d'avance ; renvoie f(t) -> [(z, normale)…]
        T = []; n = max(2, int((b - a) / pas) + 2)
        for k in range(n): m.time = (a + k * pas) * vit; bpy.context.view_layer.update(); T.append([S.hauteur(mer, x, y) for x, y in pts])
        T = [[(sum(T[cl(j, 0, n - 1)][q][0] for j in range(k - doux, k + doux + 1)) / (2 * doux + 1), sum((T[cl(j, 0, n - 1)][q][1] for j in range(k - doux, k + doux + 1)), V(0, 0, 0)).normalized()) for q in range(len(pts))] for k in range(n)]
        def f(t): u = cl((t - a) / pas, 0, n - 1.001); k = int(u); return [(lerp(p[0], q[0], u - k), p[1].lerp(q[1], u - k)) for p, q in zip(T[k], T[k + 1])]
        return f
    def vogue(S, m, t):
        if S.final: m.time = t
    def caustiques(S, pos, vers, force=900., col="#bff4ff", ech=5., angle=70): # lumière qui danse, comme au fond de l'eau
        d = bpy.data.lights.new("k", "SPOT"); d.energy = force; d.color = lin(col); d.spot_size = math.radians(angle); d.spot_blend = .6; d.shadow_soft_size = .02; d.use_nodes = True; n, l = d.node_tree.nodes, d.node_tree.links; e = next(x for x in n if x.type == "EMISSION"); tc = n.new("ShaderNodeTexCoord"); sx = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Normal"], sx.inputs[0]); cb = n.new("ShaderNodeCombineXYZ"); l.new(S._math(n, l, "DIVIDE", sx.outputs[0], sx.outputs[2]), cb.inputs[0]); l.new(S._math(n, l, "DIVIDE", sx.outputs[1], sx.outputs[2]), cb.inputs[1]); w = n.new("ShaderNodeValue"); l.new(w.outputs[0], cb.inputs[2]); no = S._n(n, "TexNoise", Scale=ech * .6, Detail=2); l.new(cb.outputs[0], no.inputs["Vector"]); ad = n.new("ShaderNodeVectorMath"); ad.operation = "ADD"; l.new(cb.outputs[0], ad.inputs[0]); mu = n.new("ShaderNodeVectorMath"); mu.operation = "SCALE"; mu.inputs["Scale"].default_value = .35; l.new(no.outputs["Color"], mu.inputs[0]); l.new(mu.outputs[0], ad.inputs[1]); vo = n.new("ShaderNodeTexVoronoi"); vo.feature = "SMOOTH_F1"; vo.inputs["Scale"].default_value = ech; l.new(ad.outputs[0], vo.inputs["Vector"]); l.new(S._math(n, l, "ADD", S._math(n, l, "MULTIPLY", S._math(n, l, "POWER", vo.outputs["Distance"], 2.6), 7.), .12), e.inputs[1]); o = S.lien(bpy.data.objects.new("k", d), pos); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (V(vers) - V(pos)).to_track_quat("-Z", "Y")
        return lambda t: setattr(w.outputs[0], "default_value", t * .55)
    # ---------- pluie, poussière, feu, éclairs, rayons ----------
    def pluie(S, n=260, boite=((-3, 3), (-3, 4), (0, 6)), long=.5, v=13., vent=.18, ep=.005):
        m = S.lueur("#b8cdf0", .8, .5); me = S.maille([(-ep, 0, 0), (ep, 0, 0), (ep, 0, long), (-ep, 0, long)], [(0, 1, 2, 3)], m); L = S.grappe([(0, 0, 0)] * n, me, 1.); (x0, x1), (y0, y1), (z0, z1) = boite
        def f(t, c=(0, 0, 0)):
            for i, o in enumerate(L): d = .8 + .4 * hz(i); k = (hz(i + 50) + t * v * d / (z1 - z0)) % 1; z = z1 - k * (z1 - z0); o.location = (c[0] + x0 + hz(i + 9) * (x1 - x0) - vent * (z - z0), c[1] + lerp(y0, y1, hz(i + 7)), c[2] + z); o.rotation_euler.y = -vent * .9
        return f
    def poussiere(S, n=120, boite=((-3, 3), (-3, 3), (0, 3)), r=.008, col="#ffe2b0", force=3., v=.08, monte=0.):
        me = S.boule(r, S.lueur(col, force), n=8).data; me.materials[0].cycles.emission_sampling = "NONE"; S.s.collection.objects.unlink(bpy.data.objects[-1]) if False else None; L = S.grappe([(0, 0, 0)] * n, me, [.5 + hz(i) for i in range(n)]); (x0, x1), (y0, y1), (z0, z1) = boite
        def f(t, c=(0, 0, 0)):
            for i, o in enumerate(L): d = .5 + hz(i); w = lambda q, a, b, s: a + ((hz(i + q) + t * s * d / (b - a)) % 1) * (b - a); o.location = (c[0] + w(3, x0, x1, v) + .06 * math.sin(t * 1.3 * d + i), c[1] + w(5, y0, y1, v * .3), c[2] + w(8, z0, z1, monte or -v * .4))
        return f
    def feu(S, pos, h=.5, force=60., lumiere=True): # flamme en trois nappes, braises, lumière qui vacille
        L = []
        for k, (c, f, e) in enumerate((("#ff4a10", 7, 1.), ("#ff9a20", 12, .72), ("#ffe9a0", 22, .42))): o = S.boule(h * .24 * (1 - .18 * k), S.lueur(c, f, .9 if k else .55), pos, n=20, fn=lambda p, h=h: (p.x * (1 - .75 * cl(p.z / (h * .24) * .5 + .3)), p.y * (1 - .75 * cl(p.z / (h * .24) * .5 + .3)), p.z * (2.3 if p.z > 0 else .9))); o.scale = (e, e, e); L.append((o, e))
        b = S.poussiere(14, ((-.15, .15), (-.15, .15), (0, h * 4)), .007, "#ff8a30", 25., .1, 1.1); lu = S.point(V(pos) + V(0, -.05, h * .4), force, "#ff8a3a", .12) if lumiere else None
        def f(t):
            g = pos[0] * 7 + pos[1] * 3; v = noise.noise(V(t * 5, g, 0)); b(t, pos)
            for k, (o, e) in enumerate(L): w = noise.noise(V(t * 7, g, k * 5)); o.scale = (e * (1 + .18 * w), e * (1 - .15 * w), e * (1.05 + .35 * noise.noise(V(t * 8, k * 3, g)))); o.rotation_euler = (.14 * w, .22 * noise.noise(V(t * 4, g, 9 + k)), 0); o.location = V(pos) + V(.03 * w, 0, .02 * k)
            if lu: lu.data.energy = force * (1 + .35 * v)
        return f
    def eclair(S, a, b, g=1, force=60., r=.05): # éclair ramifié ; renvoie f(k) : 0 éteint, 1 plein feu
        m = S.lueur("#cfe0ff", 0.); rnd = random.Random(g); L = []
        def trace(a, b, r, n):
            P = [V(a), V(b)]; am = (V(b) - V(a)).length * .16
            for _ in range(5):
                Q = []
                for p, q in zip(P, P[1:]): Q += [p, (p + q) / 2 + V(rnd.uniform(-am, am), rnd.uniform(-am, am) * .3, rnd.uniform(-am, am) * .4)]
                P = Q + [P[-1]]; am *= .52
            for k, (p, q) in enumerate(zip(P, P[1:])): L.append(S.obj(S._capsule(p, q, r * (1 - .6 * k / len(P)), m, 6)))
            if n: [trace(P[j], P[j] + V(rnd.uniform(-.5, .5), 0, -.6) * (V(b) - V(a)).length * .45, r * .45, n - 1) for j in (rnd.randrange(6, 14), rnd.randrange(15, 24))]
        trace(a, b, r, 1)
        def f(k):
            S.niveau(m, force * k)
            for o in L: o.hide_render = k <= .01
        return f
    def rayons(S, src, cible, n=6, larg=.5, col="#ffdf9e", force=.5, etale=2.5, opac=.35): # faisceaux de lumière dans la poussière
        L = []; a, b = V(src), V(cible); d = b - a
        for k in range(n): m = S.lueur(col, force, opac * (.5 + .5 * hz(k)), 1.3); w = larg * (.5 + hz(k + 3)); c = (a + b) / 2 + V((k / max(1, n - 1) - .5) * etale * 2, hz(k + 8) * .8, 0); o = S.plaque(w, d.length, m, c); o.rotation_mode = "QUATERNION"; z = d.normalized(); y = V(0, 1, 0); x = y.cross(z).normalized(); o.rotation_quaternion = Matrix((x, z.cross(x), z)).transposed().to_quaternion(); o.visible_shadow = False; L.append((m, k))
        def f(t, g=1.): [S.niveau(m, opac=opac * g * (.45 + .55 * hz(k)) * (1 + .3 * math.sin(t * .9 + k * 2))) for m, k in L]
        return f
    # ---------- caméra : mise au point, secousse, flou de bougé ----------
    def cam(S, pos, vers, roule=0., fov=50, net=None, f=2.8, vie=1.):
        t = S.t; p = V(pos) + V(math.sin(t * 1.7) + .5 * math.sin(t * 3.1), 0, math.cos(t * 1.3)) * .012 * vie; d = V(vers) - p; q = d.to_track_quat("-Z", "Y"); S.co.rotation_mode = "QUATERNION"; S.co.rotation_quaternion = q @ Quaternion((0, 0, 1), roule + math.sin(t * 1.1) * .006 * vie); S.co.location = p; c = S.co.data; c.angle = math.radians(fov); c.dof.focus_distance = (V(net) - p).length if net else d.length; c.dof.aperture_fstop = f
    def secoue(S, k): f = S.t * 30; S.co.location += V(noise.noise(V(f * .7, 0, 0)), 0, noise.noise(V(f * .7, 9, 0))) * k * 1.6; S.co.rotation_quaternion = S.co.rotation_quaternion @ Quaternion((0, 0, 1), noise.noise(V(f * .6, 4, 2)) * k * .25)

# ---------- personnages en volume ----------
def _sur(r, x, z, d=0.): # point de la tête (boule de rayon r) vu de face en (x, z)
    return V(x, -math.sqrt(max(0, (r + d) ** 2 - x * x - z * z)), z)
class Perso:
    """tête au-dessus d'une robe ; p : 0 aux pieds. Réglages par image : pose(...) ; mains en coordonnées du personnage (x à droite de l'image, y négatif vers la caméra, z en haut)."""
    def __init__(A, S, robe="#efe6d2", peau="#e0996c", cheveux="#2c1a10", iris="#6b3d1e", barbe=True, drape="#b5452c", capuche=None, coiffe="boucles", mouille=0., lunettes=False, ech=1.):
        A.S = S; R = A.R = .37; A.o = S.obj(None, ech=ech); A.h = S.obj(None, (0, 0, 1.3), pere=A.o); pe = S.mat(peau, .42, relief=.08, grain=60, chair=.35, vernis=.0, mouille=mouille, use=.08); A.pe = pe; ti = S.mat(robe, .85, relief=.3, grain=90, velours=.5, mouille=mouille * .5); dr = S.mat(drape or robe, .8, relief=.3, grain=90, velours=.6, mouille=mouille * .5); A.ti = ti; po = S.mat(cheveux, .5, relief=.6, grain=30, velours=.3, mouille=mouille * .6, aniso=.6); A.ech = ech
        plis = lambda a, k: 1 + .055 * (1 - k) ** .8 * math.sin(a * 11 + 2.2 * math.sin(a * 3)) + .02 * math.sin(a * 23) * (1 - k)
        A.corps = S.tour([(.36, .03), (.35, .1), (.315, .35), (.27, .6), (.265, .66), (.29, .78), (.27, .9), (.17, 1.0), (.1, 1.06)], ti, 88, pere=A.o, plis=plis); S.tour([(.27, .59), (.3, .605), (.3, .655), (.27, .67)], dr, 88, pere=A.o, ferme=False, plis=plis)
        if drape and not capuche: S.tube([(.24, -.06, .98), (.12, -.28, .86), (-.1, -.31, .66), (-.28, -.16, .48), (-.3, .1, .42), (-.1, .32, .6), (.16, .27, .88), (.24, -.04, .98)], .05, dr, pere=A.o, rayons=[1, 1.3, 1.5, 1.4, 1.2, 1.3, 1.2, 1])
        for x in (-.13, .13): S.boule(.1, pe, (x, -.2, .045), (1, 1.5, .5), A.o, 20)
        S.boule(R, pe, ech=(1, .96, .95), pere=A.h, n=56); S.boule(.055, pe, (0, -R - .01, -.03), (1, .9, .9), A.h, 20)
        for x in (-1, 1): S.boule(.075, pe, (x * (R - .005), .0, -.02), (.5, .9, 1.1), A.h, 20)
        A.yeux = []; A.paup = []
        for x in (-.135, .135): # œil, paupière
            c = _sur(R, x, .06, -.048); e = S.boule(.098, S.oeil(iris), c, pere=A.h, n=40); A.yeux.append(e); v = S.boule(.104, pe, c, pere=A.h, n=32, fn=lambda p: p if p.z > 0 else V(p.x, p.y, 0)); A.paup.append(v)
        A.sourcils = [S.tube([(-.085, 0, -.01), (-.03, -.012, .018), (.03, -.012, .018), (.085, 0, -.01)], .019, po, pere=A.h, rayons=[.6, 1.1, 1.1, .6]) for _ in (0, 1)]
        A.bouches = {n: A._bouche(n) for n in ("sourire", "grand", "o", "moue", "plat")}
        boucle = S.boule(.07, po, n=12, fn=lambda p: p * (1 + .12 * math.sin(p.x * 90) * math.cos(p.z * 80))); bm = boucle.data; S.s.collection.objects.unlink(boucle); P, E = [], []
        if barbe:
            for k in range(190):
                a = lerp(-1.75, 1.75, hz(k + .3)); z = lerp(-.33, -.06, hz(k * 3 + 1)); w = abs(a) / 1.75
                if z > -.15 - .03 * math.cos(a) and abs(a) < .75: continue
                r = math.sqrt(max(.004, R * R - z * z)) + .015; P.append((r * math.sin(a), -r * math.cos(a), z - .05 * (1 - w))); E.append(.4 + .32 * hz(k + 7))
        if coiffe == "boucles" and not capuche:
            for k in range(330):
                v = math.acos(1 - 2 * (k + .5) / 470); a = k * 2.39996; d = V(math.sin(v) * math.sin(a), -math.sin(v) * math.cos(a), math.cos(v))
                if d.y < -.3 and d.z < .74 - .12 * abs(d.x): continue
                if d.z < -.25: continue
                P.append(d * (R + .012)); E.append(.56 + .34 * hz(k))
        P and S.bloc(P, bm, E, A.h)
        if coiffe == "long": S.boule(R + .035, po, (0, .03, .01), (1.02, 1, 1.0), A.h, 48, fn=lambda p: p if p.y > -.12 - .55 * max(0, p.z - .12) else V(p.x * .9, max(p.y, -.1), p.z * .95)); [S.tube([(x * .33, -.06, .1), (x * .42, -.02, -.15), (x * .4, .0, -.42), (x * .34, -.03, -.6)], .085, po, pere=A.h, rayons=[1, 1.2, 1, .4]) for x in (-1, 1)]
        if coiffe == "casquette": r = S.mat(cheveux, .7, relief=.3, grain=80, velours=.4); S.boule(R + .03, r, (0, 0, .03), pere=A.h, n=48, fn=lambda p: p if p.z > .06 else V(p.x, p.y, .06)); S.boule(.3, r, (0, -R + .02, .1), (1, .85, .1), A.h)
        if capuche:
            cp = S.mat(capuche, .9, relief=.3, grain=70, velours=.5, mouille=mouille * .5)
            def f(p):
                q = V(p) / (R + .09); o = cl((-q.y - .25) / .6); 
                return V(p.x * (1 + .05 * o), p.y - .09 * o, p.z + (.1 * cl(q.z) if q.y > -.3 else 0)) 
            h = S.boule(R + .09, cp, (0, .04, .02), (1, 1, 1.06), A.h, 128, fn=f); me = h.data; b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.y < -.16 and abs(v.co.x) < .3 * math.sqrt(max(0, 1 - (v.co.z / .42) ** 2)) and v.co.z < .33], context="VERTS"); b.to_mesh(me); b.free(); so = h.modifiers.new("e", "SOLIDIFY"); so.thickness = .035; so.offset = 1; ms = h.modifiers.new('l', 'CORRECTIVE_SMOOTH'); ms.iterations = 12; ms.use_only_smooth = True; ms.use_pin_boundary = False; S.tour([(.44, .55), (.42, .8), (.34, 1.0), (.24, 1.12)], cp, 72, pere=A.o, plis=plis, ferme=False)
        if lunettes: lm = S.mat("#1c1c22", .25, vernis=1); [S.obj(S._anneau(.115, .014, lm), _sur(R, x, .06, .055), pere=A.h) for x in (-.135, .135)]
        A.bras = [S.tube([(0, 0, 0)] * 4, .062, pe, pere=A.o, rayons=[1.25, 1.05, .9, .8]) for _ in (0, 1)]; A.manche = [S.tube([(0, 0, 0)] * 3, .098, ti if not capuche else S.mat(capuche, .9, relief=.3, grain=70, velours=.5), pere=A.o, rayons=[1.1, 1.1, 1.15]) for _ in (0, 1)]; A.mains = [S.boule(.082, pe, pere=A.o, n=20) for _ in (0, 1)]; A.pouces = [S.boule(.036, pe, pere=A.o, n=14) for _ in (0, 1)]
        A.pose()
    def _bouche(A, n):
        S, R = A.S, A.R; no = S.mat("#3a0c0e", .5); le = S.mat("#a8483c", .35, chair=.3, vernis=.2); z0 = -.17; L = []
        def nappe(pts, d, m): P = [_sur(R, x, z + z0, d) for x, z in pts]; c = sum(P, V(0, 0, 0)) / len(P); c = _sur(R, c.x, c.z, d); return S.obj(S.maille(P + [c], [(k, (k + 1) % len(P), len(P)) for k in range(len(P))], m), pere=A.h)
        def trait(pts, r, m): return S.tube([_sur(R, x, z + z0, .004) for x, z in pts], r, m, pere=A.h)
        el = lambda a, b, c=0., n=24, q=None: [(a * math.cos(k * 2 * PI / n), c + (b if math.sin(k * 2 * PI / n) < 0 or q is None else q) * math.sin(k * 2 * PI / n)) for k in range(n)]
        if n == "grand": L = [nappe(el(.115, .1, .035, q=.018), .004, no), nappe([(x * .9, max(z, .012)) for x, z in el(.105, .05, .035, q=.014)], .008, S.mat("#f4efe6", .2, vernis=1)), nappe([(x, z) for x, z in el(.062, .03, -.03)], .008, S.mat("#d0504a", .3, chair=.3, vernis=.6)), trait([(x, z) for x, z in el(.118, .104, .035, 24, .021)] + [(.118, .035)], .012, le)]
        elif n == "o": L = [nappe(el(.05, .065), .004, no), trait(el(.053, .068) + [(.053, 0)], .013, le)]
        elif n == "sourire": L = [trait([(-.1, .025), (-.05, -.022), (.05, -.022), (.1, .025)], .014, le)]
        elif n == "moue": L = [trait([(-.08, -.03), (-.035, .02), (.035, .02), (.08, -.03)], .014, le)]
        else: L = [trait([(-.07, 0), (-.02, 0), (.02, 0), (.07, 0)], .014, le)]
        return L
    def pose(A, x=0., y=0., z=0., tourne=0., penche=0., tete=(0, 0, 0), yeux=1., regard=(0, 0), sourcil=0., hauts=0., bouche="sourire", mains=((-.42, -.12, .6), (.42, -.12, .6)), ecrase=0., poings=False):
        """yeux : 0 fermé, 1 ouvert, 1.25 écarquillé ; sourcil : +1 colère, -1 peine ; hauts : sourcils levés ; tete : (hoche, penche, tourne)."""
        t = A.S.t if hasattr(A.S, "t") else 0; A.o.location = (x, y, z); A.o.rotation_euler = (0, penche, tourne); e = A.ech; A.o.scale = (e * (1 + ecrase * .6), e * (1 + ecrase * .6), e * (1 - ecrase)); A.h.rotation_euler = tete; A.h.location = (0, 0, 1.3 + .008 * math.sin(t * 2.6))
        c = (t * .37 + hz(A.ech * 7)) % 1; cligne = 0 if c > .035 or yeux > 1.1 else 1; o = yeux * (1 - cligne)
        for e_, v in zip(A.yeux, A.paup): e_.rotation_euler = (regard[1] * -.45, 0, regard[0] * .5); v.rotation_euler = (lerp(.95, -.75, cl(o)), 0, 0); v.hide_render = o > 1.05; e_.scale = (1.06,) * 3 if o > 1.05 else (1,) * 3
        for k, s in enumerate(A.sourcils): g = -1 if k == 0 else 1; s.location = _sur(A.R, g * .14, .195 + .035 * hauts - .02 * max(0, sourcil), .012); s.rotation_euler = (-.35, -g * .38 * sourcil, g * .32)
        for n, L in A.bouches.items():
            for q in L: q.hide_render = n != bouche
        for k, m in enumerate(mains): g = -1 if k == 0 else 1; ep = V(g * .2, 0, .93); m = V(m); d = m - ep; cd = (ep + m) / 2 + V(g * .1, .05, -.1 if m.z < 1.05 else -.02); A.S.plie(A.bras[k], [ep, cd, mix(cd, m, .55), m]); A.S.plie(A.manche[k], [ep, mix(ep, cd, .6), mix(cd, m, .18)]); A.mains[k].location = m; A.mains[k].scale = (1, .8, 1.1) if not poings else (1, 1, 1); A.pouces[k].location = m + V(-g * .06, -.03, .045)
def _anneau(S, R, r, m, n=40, k=10):
    P = [((R + r * math.cos(j * 2 * PI / k)) * math.cos(i * 2 * PI / n), r * math.sin(j * 2 * PI / k), (R + r * math.cos(j * 2 * PI / k)) * math.sin(i * 2 * PI / n)) for i in range(n) for j in range(k)]; return S.maille(P, [(i * k + j, i * k + (j + 1) % k, ((i + 1) % n) * k + (j + 1) % k, ((i + 1) % n) * k + j) for i in range(n) for j in range(k)], m)
Cine._anneau = _anneau

# flou de bougé : la caméra et les objets de S.bouge sont calculés un peu avant et un peu après l'image, puis Cycles étale le mouvement
def flouter(S, anime, f):
    d = S.flou / 60; L = [S.co] + S.bouge; M = []
    for q in (-d, d): S.t = f / 30 + q; S.final = False; anime(S.t, S.t - S.a); bpy.context.view_layer.update(); M.append([o.matrix_world.copy() for o in L])
    S.t = f / 30; S.final = True; anime(S.t, S.t - S.a); bpy.context.view_layer.update()
    for o, a, b in zip(L, *M):
        if (a.translation - b.translation).length > 3: continue     # changement d'angle : pas de flou
        if o.parent: continue
        o.rotation_mode = "QUATERNION"; qa = a.to_quaternion(); qb = b.to_quaternion(); qb = -qb if qa.dot(qb) < 0 else qb
        for fr, m, q in ((0, a, qa), (2, b, qb)): o.location = m.translation; o.rotation_quaternion = q; o.keyframe_insert("location", frame=fr); o.keyframe_insert("rotation_quaternion", frame=fr)
        for c in _courbes(o):
            for k in c.keyframe_points: k.interpolation = "LINEAR"
    S.s.render.use_motion_blur = True; S.s.render.motion_blur_shutter = 2.; S.s.frame_set(1); return L
def _courbes(o):
    a = o.animation_data.action
    if hasattr(a, "fcurves"): return a.fcurves
    return [c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]

def principal():
    dossier, quoi = sys.argv[1], sys.argv[2]; info = json.load(open(dossier + "/sortie/relief/info.json")); sys.path.insert(0, dossier); sys.path.insert(0, ICI); sys.modules["cine"] = sys.modules["__main__"]; import scenes
    L = []
    for q in quoi.split(","): q, _, pas = q.partition("/"); a, _, b = q.partition("-"); L += range(int(a), int(b or a) + 1, int(pas or 1))
    pct = int(sys.argv[3]) if len(sys.argv) > 3 else 55; S = None; im = f"{dossier}/sortie/relief/{os.environ.get('IM', 'im')}"; os.makedirs(im, exist_ok=True); reprise = "reprise" in sys.argv
    for f in L:
        t = f / 30; i = max(k for k, a in enumerate(info["plans"]) if t >= a - 1e-6)
        if not hasattr(scenes, f"p{i}") or (reprise and os.path.exists(f"{im}/{f}.png")): continue
        if S is None or S.i != i: S = Cine(dossier, i, info); S.t = t; anime = getattr(scenes, f"p{i}")(S); S.s.render.resolution_percentage = pct
        K = flouter(S, anime, f) if S.flou else None
        if not K: S.t = t; anime(t, t - S.a)
        tmp = f"{im}/.{f}.png"; S.s.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, f"{im}/{f}.png"); print("IM", f, flush=True)
        for o in K or []: o.animation_data_clear()
if __name__ == "__main__": principal()

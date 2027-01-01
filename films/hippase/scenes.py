# Mise en scène du film sur Hippase, en rendu « cinéma » (voir studio/relief/cine.py)
from cine import *
OR, ROSE, CYAN = "#ffa51e", "#ff3f6e", "#39d5ff"
si = math.sin
def forme(o): d = o.data; d.materials[0].cycles.emission_sampling = "NONE"; bpy.data.objects.remove(o); return d # ne garder que la forme, pour la semer
def or_(S, lum=.9): return S.mat(OR, .22, 1., lum=lum, varie=.05, use=.1)
def hippase(S, **k): return Perso(S, **k)
def pyth(S): return Perso(S, robe="#f4f1ea", cheveux="#d8d4cc", drape="#3c56a8", iris="#3c6ea8", ech=1.12)
def garde(S, k=0): return Perso(S, robe="#33323f", capuche=("#2a2836", "#35293a", "#232a38")[k % 3], drape="#2a2836", iris=("#7f93a8", "#6b8a5e", "#8a6b4a")[k % 3], cheveux=("#8a8a8a", "#4a3020", "#b8b0a4")[k % 3])
def colonne(S, x, y, h=4.2, r=.3, m=None, z=0, pere=None, haut=True):
    m = m or S.marbre(); p = S.obj(None, (x, y, z), pere=pere); can = lambda a, k: 1 - .06 * abs(si(a * 10)) ** .6 if .03 < k < .97 else 1
    S.boite((r * 3, r * 3, .16), m, .02, pere=p); S.tour([(r * 1.35, .16), (r * 1.4, .24), (r * 1.15, .32), (r, .36)], m, 40, pere=p); S.tour([(r, .36), (r, .5), (r * .98, h * .5), (r * .88, h - .34), (r * .88, h - .3)], m, 120, pere=p, plis=can)
    if haut: S.tour([(r * .9, h - .32), (r * 1.3, h - .16), (r * 1.35, h - .12)], m, 40, pere=p); S.boite((r * 3, r * 3, .14), m, .02, (0, 0, h - .12), pere=p)
    return p
def torche(S, x, y, z=0, h=1.5, force=55.):
    f = S.mat("#3a3230", .5, .9, relief=.3, grain=30); S.tour([(.16, 0), (.05, .05), (.035, h - .15), (.06, h - .1), (.15, h), (.13, h + .02)], f, 20, (x, y, z)); return S.feu((x, y, z + h + .07), .42, force)
def dallage(S, w=14, d=14, mouille=0., y=0): return S.sol(w, d, S.marbre("#cfc4b4", "#7d7480", .7, .3, mouille), (0, y, 0))
def marches(S, n=4, w=6, y=1., m=None): [S.boite((w, 3, .2), m or S.marbre("#e2d8c8"), .02, (0, y + k * .42 + 1.5, k * .2)) for k in range(n)]
def coque(S, a=0., b=1., m=None, L=3.6, mouille=.6): # une partie de la barque, de a à b dans la longueur (le long de x)
    m = m or S.bois("#8a5230", "#3a2012", 1., .4, mouille); N, M = 22, 12; P, F = [], []
    for i in range(N + 1):
        s = lerp(a, b, i / N); x = (s - .5) * L; w = .62 * max(.02, math.sin(PI * s)) ** .55; h = .62 + .55 * abs(2 * s - 1) ** 3; q = .28 * abs(2 * s - 1) ** 2.5
        for j in range(M + 1): u = j / M * 2 - 1; cr = .012 * ((j * 1.0) % 2); P.append((x + .12 * (2 * s - 1) * abs(u), (w + cr) * u * (1 - .15 * (1 - abs(u))), q + (h - q) * abs(u) ** 2.1))
    F = [(i * (M + 1) + j, i * (M + 1) + j + 1, (i + 1) * (M + 1) + j + 1, (i + 1) * (M + 1) + j) for i in range(N) for j in range(M)]; o = S.obj(S.maille(P, F, m)); so = o.modifiers.new("e", "SOLIDIFY"); so.thickness = .05; so.offset = 0
    for g in (0, M): S.tube([V(P[i * (M + 1) + g]) + V(0, 0, .02) for i in range(0, N + 1, 2)], .04, m, pere=o)
    for s in (.3, .5, .72):
        if a <= s <= b: S.boite((.2, 1.05 * math.sin(PI * s) ** .55, .05), m, .01, ((s - .5) * L, 0, .42), pere=o)
    return o
def barque(S, voile=True, mouille=.6):
    p = S.obj(None); c = [coque(S, 0, .5, mouille=mouille), coque(S, .5, 1, mouille=mouille)]; [setattr(o, "parent", p) for o in c]; b = S.bois("#8a5230", "#3a2012", 1., .4, mouille, 2); mat_ = S.obj(None, (.35, 0, .2), pere=p); S.tube([(0, 0, 0), (0, 0, 1.2), (.02, 0, 2.7)], .05, b, pere=mat_); v = None
    if voile:
        S.tube([(-.95, -.02, 2.3), (0, -.05, 2.38), (.95, -.02, 2.3)], .035, b, pere=mat_); t = S.mat("#d8c9a8", .9, relief=.25, grain=50, velours=.3, varie=.15); N = 18; P = [((i / N - .5) * 1.8, 0, 2.3 - j / N * 1.45) for j in range(N + 1) for i in range(N + 1)]; F = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)]; v = S.obj(S.maille(P, F, t), pere=mat_)
        def souffle(tt, k=1.):
            for q, vt in enumerate(v.data.vertices): i, j = q % (N + 1), q // (N + 1); x, z = i / N, j / N; vt.co.y = -.45 * k * math.sin(PI * x) * math.sin(PI * min(1, z * 1.05)) - .06 * k * si(tt * 9 + x * 7 + z * 5) * z; vt.co.z = 2.3 - z * 1.45 + .05 * k * si(tt * 11 + x * 9) * z
            v.data.update()
        p["v"] = 1; S.souffle = souffle
    return p, c, mat_
def pose_mer(o, zn, roulis=0., tourne=0., dz=0.): # incline un objet selon la vague
    z, n = zn; o.location.z = z + dz; q = V(0, 0, 1).rotation_difference(n.lerp(V(0, 0, 1), .45)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q @ Quaternion((0, 0, 1), tourne) @ Quaternion((1, 0, 0), roulis)
def suivi(A, p, loc, **k): # personnage accroché à un objet
    if A.o.parent is None: A.o.parent = p
    A.pose(x=loc[0], y=loc[1], z=loc[2], **k)
def debris(S, me, n, centre, g=1, v=4., t0=0., ech=(.5, 1.4), sol=0., haut=1., etale=(1, 1, 1)): # éclats lancés, qui retombent, rebondissent et roulent ; trajectoires calculées
    L = S.grappe([(0, 0, -50)] * n, me[0], 1.); [setattr(o, "data", me[k % len(me)]) for k, o in enumerate(L)]; D = []
    for k in range(n): a, b = hz(g + k) * 2 * PI, hz(g * 3 + k); e = .35 + .9 * hz(k + g * 7); D.append((V(centre) + V((hz(k + 1) - .5) * etale[0], (hz(k + 2) - .5) * etale[1], (hz(k + 3) - .5) * etale[2]), V(math.cos(a) * b * v, math.sin(a) * b * v * .8 - .5, (.35 + hz(k + 4)) * v * haut), lerp(*ech, hz(k + 5))))
    def f(t):
        u = t - t0
        for k, (o, (p, w, e)) in enumerate(zip(L, D)):
            o.hide_render = u < 0
            if u < 0: continue
            q, vz, z, r = u, w.z, p.z, 1.
            for _ in range(3): # rebonds
                T = (vz + math.sqrt(max(0, vz * vz + 2 * 9.8 * (z - sol)))) / 9.8
                if q < T: break
                q -= T; vz = .32 * math.sqrt(max(0, vz * vz + 2 * 9.8 * (z - sol))); z = sol; r *= .5
            else: q = 0; vz = 0
            h = 1 - math.exp(-u * 1.6); o.location = (p.x + w.x * h / 1.6, p.y + w.y * h / 1.6, max(sol + .01, z + vz * q - 4.9 * q * q)); o.rotation_euler = (h * 9 * hz(k), h * 11 * hz(k + 1), h * 7); o.scale = (e,) * 3
    return f
def embruns(S, n=160, g=5): # gouttes et écume arrachées aux crêtes
    me = forme(S.boule(.02, S.mat("#dfeef4", .15, verre=.6, ior=1.33), n=8)); L = S.grappe([(0, 0, -50)] * n, me, [.4 + 1.3 * hz(i + g) ** 2 for i in range(n)])
    def f(t, src, k=1.):
        for i, o in enumerate(L): T = .7 + .6 * hz(i + g); u = (t / T + hz(i)) % 1 * T; c = math.floor(t / T + hz(i)); h = lambda q: hz(i * 3 + c * 17 + q); o.location = (src[0] + (h(1) - .5) * src[3] + (h(2) - .3) * 2.2 * u, src[1] + (h(3) - .5) * src[4] - .8 * u, src[2] + (1.5 + 3 * h(4)) * k * u - 4.9 * u * u)
    return f

def tempete(S, a, b, vague=1.9, x=0.):
    S.ciel("#27364e", "#070b16", "#04070c", .55, nuages=.9, ncol="#50607c", nombre="#0a0e18", seuil=.34, ech=1.8); S.brume("#1a2740", .035, .1, .8); mer, m = S.mer(vague, 17., 1.35, 26, 3, 12, "#010d14", "#0c4a50", .32); S.zone((-5, 5, 6), (0, 0, 1), 900, "#7fa6ff", 3); S.zone((4, -5, 5), (0, 0, 1), 260, "#a9c4ff", 3); z = S.flotte(mer, m, [(x - 1.1, 0), (x, 0), (x + 1.1, 0)], a, b)
    def etat(t): q = z(t); n = sum((k[1] for k in q), V(0, 0, 0)).normalized(); n = V(-(q[2][0] - q[0][0]) / 2.2 * .8 + n.x * .2, n.y * .6, 1).normalized(); return (sum(k[0] for k in q) / 3, n)
    return mer, m, etat
def flash(S, t, L): # éclat des éclairs : L = [(instant, force)…]
    k = 0
    for a, f in L: u = t - a; k = max(k, f * (math.exp(-u * 9) * (1 if (u * 30) % 4 > 1 or u > .15 else .35)) if u >= 0 else 0)
    return k

def p0(S): # la barque dans la tempête
    K = S.K; mer, m, etat = tempete(S, S.a + 2, S.b + 2.2); p, c, mt = barque(S); mt.location.x = .62; mt.scale = (.86, 1, .92); A = hippase(S, mouille=.8); pl = S.pluie(300, ((-3, 3), (-1.9, 4), (-1, 6)), .5); em = embruns(S); S.bouge = [p]; la = S.point((-.95, -.6, 1.05), 62, "#ffa040", .05); la.parent = p; S.zone((1.6, -3.4, 2.6), (-.4, 0, 1.3), 120, "#b8ccff", 1.2); lb = S.boule(.07, S.lueur("#ffb050", 30), (-1.05, -.3, .95), pere=p); S.boite((.17, .17, .03), S.mat("#2a2018", .5, .8), .01, (-1.05, -.3, .82), pere=p); ec = S.eclair((1.6, 14, 11), (2.6, 14, .5), 3, 90, .07); fl = S.zone((3, 9, 8), (0, 0, 1), 0, "#cfe0ff", 4); so = S.a
    def f(t, u):
        v = t + 2; S.vogue(m, v); p.location = (0, 0, 0); zn = etat(v); pose_mer(p, zn, .1 * si(t * 3), -.35, -.12); S.souffle(t, 1.25); suivi(A, p, (-.42, -.16, .3), tourne=.12 + .1 * si(t * 4), penche=.16 * si(t * 3.4), yeux=1.25, bouche="grand", sourcil=-.9, hauts=.5, regard=(.5 * si(t * 5), .2), mains=((-.5, -.3, 1.25 + .06 * si(t * 13)), (.56, -.05, 1.0)))
        k = flash(S, t, ((so + .12, 1), (so + .82, .8))); ec(k); fl.data.energy = 5200 * k; S.fond.inputs[1].default_value = .55 + 1.6 * k; pl(t); em(t, (-1.3, .1, zn[0] + .35, 1.2, 1.4), 1.2); w = io(u / 1.3); S.cam(mix((.9, -5.2, zn[0] + 1.25), (-.2, -3.35, zn[0] + 1.45), w), mix((0, 0, zn[0] + 1.4), (-.3, 0, zn[0] + 1.42), w), .06 * si(t * 2.2), 50, net=(-.4, -.4, zn[0] + 1.5), f=2.4); S.secoue(.02 + .06 * k)
    return f

def sousleau(S, prof=6.):
    S.ciel("#0a5a78", "#1a90a8", "#011420", .35); S.brume("#04405a", .11, 0, .55); no = S.lueur("#8fe8ff", 5, 1); n, l = no.node_tree.nodes, no.node_tree.links; tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeVectorMath"); mp.operation = "ADD"; l.new(tc.outputs["Object"], mp.inputs[0]); w = S._n(n, "TexNoise", Scale=.9, Detail=3, Distortion=1.6); l.new(mp.outputs[0], w.inputs["Vector"]); r = S._math(n, l, "POWER", S._math(n, l, "SUBTRACT", 1., S._math(n, l, "ABSOLUTE", S._math(n, l, "MULTIPLY", S._math(n, l, "SUBTRACT", w.outputs[0], .5), 5.))), 5.); ge = n.new("ShaderNodeNewGeometry"); ln = n.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; l.new(tc.outputs["Object"], ln.inputs[0]); fa = S._math(n, l, "EXPONENT", S._math(n, l, "MULTIPLY", ln.outputs["Value"], -.34)); l.new(S._math(n, l, "MULTIPLY", S._math(n, l, "ADD", S._math(n, l, "MULTIPLY", S._math(n, l, "MAXIMUM", r, 0.), 9.), 1.6), fa), n["E"].inputs[1]); S.sol(40, 40, no, (0, 1.5, prof)); ra = S.rayons((.3, 2.4, prof), (-.5, 1.4, -4), 8, 1.1, "#9fefff", .9, 2.2, .3); ca = S.caustiques((.4, -1.2, prof), (0, 0, 0), 1500); S.zone((-3, 2, 3), (0, 0, 0), 160, "#58c8ff", 2); S.zone((2.5, -3, .5), (0, 0, .3), 60, "#7fd8ff", 2)
    bu = S.boule(.05, S.mat("#e8fbff", .02, verre=1, ior=1.02, irise=420), n=16); B = S.grappe([(0, 0, 0)] * 70, forme(bu), [.25 + 1.1 * hz(i) ** 2 for i in range(70)])
    def bulles(t, c): 
        for i, o in enumerate(B): k = (hz(i) + t * (.22 + .2 * hz(i + 4))) % 1; o.location = (c[0] + (hz(i + 1) - .5) * (.7 + 1.6 * k) + .08 * si(t * 4 + i), c[1] + (hz(i + 2) - .5) * 1.2, c[2] - .5 + k * 4.5)
    def f(t): S.passe_eau = mp.inputs[1]; mp.inputs[1].default_value = (t * .25, t * .1, t * .6); ra(t); ca(t)
    return f, bulles
def p1(S): # il coule, son nombre brille sous lui
    K = S.K; eau, bulles = sousleau(S); A = hippase(S, mouille=.3); g = or_(S, 2.2); R = S.racine(1.15, g, (0, .9, -.9)); lu = S.point((0, .2, -.6), 0, "#ffb040", .3); po = S.poussiere(90, ((-2, 2), (-2, 2), (-2, 3)), .007, "#b8f4ff", 1.2, .05); S.bouge = [A.o]
    def f(t, u):
        eau(t); z = lerp(1.1, .0, sort(u / 2.6)); A.pose(x=.1 * si(t * 1.3), y=0, z=z, tourne=.25 * si(t * .9), penche=.3 + .12 * si(t * 1.1), tete=(-.25, .1, 0), yeux=.0 if u > .9 else .8, bouche="o" if u < .7 else "plat", sourcil=-.8, hauts=.3, mains=((-.62, -.1, 1.5 + .07 * si(t * 2.1)), (.6, -.15, 1.62 + .07 * si(t * 1.8)))); bulles(t, (0, 0, z + 1.3)); po(t)
        k = rebond(seg(t, K["nombre"] - .05, K["nombre"] + .5)); R.scale = (max(.001, .88 * k),) * 3; R.location = (.05, .1, z - .72); R.rotation_euler = (0, 0, .12 * si(t * 2)); lu.data.energy = 110 * k; lu.location = (0, -.6, z - .45); w = io(seg(t, K["nombre"] - .25, K["nombre"] + .35)); S.cam(mix((.6, -3.5, z + .9), (.1, -5.7, z - .6), w), mix((.34, 0, z + 1.0), (.1, 0, z - .4), w), .05 * si(t), 50, net=(0, -.2, z + 1.1), f=2.4)
    return f

def temple(S, couchant=True):
    S.ciel("#ffa552", "#35508c", "#3a2c28", 1., nuages=.85, ncol="#ffd9ac", nombre="#a0627a", soleil=(.25, .95, .2), seuil=.46); S.brume("#ffb46a", .016, .12, .75); S.soleil((-.3, -.95, -.26), 5.5, "#ffb45e", 1.2); S.zone((-3, -5, 4), (0, 0, 1.2), 260, "#9fb8ff", 4); S.zone((2.5, -4, 2.5), (0, 0, 1.2), 90, "#ffd9b0", 2); dallage(S, 24, 30, .25, 4)
def p2(S): # travelling dans le temple, puis Hippase au milieu des disciples
    K = S.K; temple(S); [colonne(S, s * 1.75, y) for s in (-1, 1) for y in (-1.5, 1.2, 3.9, 6.6, 9.3)]; [S.boite((.9, 14, .5), S.marbre("#e2d4c0"), .03, (s * 1.75, 4, 4.2)) for s in (-1, 1)]; T = [torche(S, s * 1.05, 2.6, force=30) for s in (-1, 1)]; P = pyth(S); marches(S, 3, 3.2, 5.2); D = [Perso(S, robe=r, cheveux=h, drape=d, iris=i, barbe=b, coiffe=q) for r, h, d, i, b, q in (("#e8dcc4", "#6a4424", "#4a7a58", "#4a7a3a", True, "boucles"), ("#efe6d2", "#3a2416", "#7a4a8a", "#6b3d1e", False, "long"))]; A = hippase(S); ra = S.rayons((1.5, 9, 5), (-1, 0, 0), 6, .7, "#ffd08a", 1.1, 1.8, .22); po = S.poussiere(130, ((-2, 2), (-3, 4), (0, 3.2)), .006, "#ffdca0", 4)
    def f(t, u):
        [q(t) for q in T]; ra(t); po(t); h = t > K["hippase"]; P.pose(y=5.6, z=.6, mains=((-.6, -.2, 1.5), (.6, -.2, 1.5)), bouche="grand", hauts=.5); D[0].pose(x=-.95, y=.75, tourne=.3, bouche="sourire", regard=(.4, 0), mains=((-.3, -.3, .8), (.25, -.35, .85))); D[1].pose(x=.98, y=.95, tourne=-.3, bouche="sourire", regard=(-.4, 0), mains=((-.25, -.35, .85), (.3, -.3, .8)))
        A.pose(x=0, y=0, z=.03 * abs(si(t * 7)) if h else 0, tete=(-.06, .07 * si(t * 3), .1 * si(t * 1.7)), regard=(.3 * si(t * 1.5), .15), bouche="sourire" if t < K["hippase"] + .5 else "grand", hauts=.6, mains=((-.42, -.25, .75), (.5, -.25, 1.38 + .05 * si(t * 9))))
        if not h: w = io(u / 1.25); S.cam(mix((1.0, -5.6, .5), (.35, -2.9, 1.9), w), mix((0, 5, 2.9), (0, 5, 1.75), w), .04 * (1 - w), 52, net=(0, 5, 1.8), f=4)
        else: w = sort((t - K["hippase"]) / 2.2); S.cam(mix((.9, -3.9, 1.0), (-.25, -2.75, 1.45), w), mix((0, 0, 1.25), (0, 0, 1.22), w), 0, 46, net=(0, -.35, 1.35), f=1.6)
    return f
def p3(S): # Pythagore et les nombres d'or
    K = S.K; temple(S); g = or_(S, 1.3); [colonne(S, s * 1.9, y) for s in (-1, 1) for y in (1.6, 4.3, 7)]; P = pyth(S); marches(S, 3, 4, .0); T = [torche(S, s * 1.3, .9, .6, 1.2, 30) for s in (-1, 1)]; N = [S.texte(str(k + 1), .62, g, ep=.09) for k in range(4)]; F = [S.fraction(a, b, .62, g) for a, b in (("1", "2"), ("2", "3"), ("3", "4"))]; po = S.poussiere(110, ((-2, 2), (-2, 3), (0, 4)), .006, "#ffdca0", 4); lu = S.point((0, .3, 3.0), 0, "#ffb040", .4); ra = S.rayons((1.2, 7, 6), (-.8, .5, .5), 6, .7, "#ffd08a", 1.1, 1.8, .2); S.bouge = N + F
    def f(t, u):
        [q(t) for q in T]; po(t); ra(t); e = t > K["rien"]; d = K["regle"] + .55; P.pose(y=.7, z=.6, tete=(-.1, .05 * si(t * 4), 0), bouche="moue" if e and t > K["rien"] + .55 else "grand" if (t * 6) % 2 > .7 else "o", sourcil=.7 if e else 0, hauts=.5, mains=((-.62, -.3, 1.45 + .05 * si(t * 5)), (.62, -.3, 1.45 - .05 * si(t * 5))) if not e else ((-.3, -.35, .8), (.3, -.62, 1.42 + .1 * abs(si((t - K["rien"]) * 8)))))
        for k, o in enumerate(N): q = rebond(seg(t, d + k * .14, d + k * .14 + .45)); m = 1 - entre(seg(t, K["entiers"] + .62, K["entiers"] + .85)) if 0 else 1; a = (k - 1.5) * .5; z = 3.15 + .22 * math.cos(a * 1.3) + .04 * si(t * 2 + k) + .42 * io(seg(t, K["entiers"] + .6, K["entiers"] + .9)); o.location = ((k - 1.5) * .62, .3, z); o.scale = (max(.001, q),) * 3; o.rotation_euler.z = .25 * si(t * 1.6 + k)
        for k, o in enumerate(F): q = rebond(seg(t, K["entiers"] + .7 + k * .12, K["entiers"] + 1.1 + k * .12)); o.location = ((k - 1) * .82, .05, 2.72 + .04 * si(t * 2.3 + k)); o.scale = (max(.001, q),) * 3; o.rotation_euler.z = .2 * si(t * 1.7 + k)
        lu.data.energy = 70 * seg(t, d, d + .5)
        for o in F: o.location.z += 9 * e
        if not e: w = io(seg(t, S.a, K["entiers"])); S.cam(mix((-.5, -3.4, 1.0), (.25, -4.6, 1.9), w), mix((0, .7, 2.0), (0, .6, 2.3), w), 0, 50, net=(0, .5, 2.2), f=3)
        else: w = sort((t - K["rien"]) / .5); S.cam(mix((.25, -4.0, 2.0), (.0, -1.9, 1.95), w), mix((0, .6, 2.2), (0, .7, 1.95), w), .05 * w, 50, net=(0, .25, 2.1), f=1.8); S.secoue(.12 * max(0, 1 - (t - K["rien"]) * 3))
    return f

def nuit(S, brume=.03): S.ciel("#2c3a6a", "#070a20", "#0a0a14", .5, etoiles=1.2, nuages=.5, ncol="#4a5a8c", nombre="#10142a", seuil=.52); S.brume("#1c2448", brume, .3, .5); S.soleil((.5, .5, -.8), .5, "#8fa8ff", 2); S.zone((-3, 4, 4), (0, 0, .8), 240, "#6f8cff", 3)
COTE = 1.15
def p4(S): # il trace un carré dans le sable
    K = S.K; nuit(S); h = lambda x, y: .035 * noise.noise(V(x * 2.2, y * 2.2, 0)) + .012 * si(x * 9 + y * 21 + 3 * noise.noise(V(x, y, 4))); S.sol(16, 16, S.mat("#c9a066", .95, relief=.5, grain=70, varie=.25, velours=.2), (0, 2, 0), 150, h); [colonne(S, x, y, 4.2, .32) for x, y in ((-2, 3.2), (.0, 4.2), (2, 3.4))]; T = [torche(S, x, y, 0, 1.25, 60) for x, y in ((-1.35, .95), (1.3, 1.2))]; A = hippase(S); ro = [S.obj(S._capsule(V(0, 0, -.25), V(0, 0, .95), .025, S.bois("#8a5a33", "#3c2212", 2., axe=2))) for _ in (0,)][0]
    c = COTE / 2; y0 = -1.2; Q = [(-c, y0 - c), (c, y0 - c), (c, y0 + c), (-c, y0 + c)]; lg = S.lueur("#ffb23a", 9); ld = S.lueur(ROSE, 11); L = []
    def barre(a, b, m, r=.018): d = V(*b, 0) - V(*a, 0); o = S.obj(S._capsule(V(0, 0, 0), V(0, 0, 1), r, m, 10), (*a, .05)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); return o, d.length, V(*a, .05), d
    C = [barre(Q[k], Q[(k + 1) % 4], lg) for k in range(4)]; D = barre(Q[0], Q[2], ld, .024); un = S.texte("1", .42, or_(S, 1.6), (0, y0 - c - .28, .19), ep=.025); un2 = S.texte("1", .42, or_(S, 1.6), (c + .24, y0, .19), ep=.025); un.rotation_euler.x -= .45; un2.rotation_euler.x -= .45; qu = S.texte("?", .62, S.mat("#fff2d0", .25, .3, lum=1.6), ep=.03); lu = S.point((0, y0, .35), 0, "#ffb040", .2); po = S.poussiere(60, ((-1.5, 1.5), (-2, 1.5), (0, 2.5)), .006, "#ffb060", 8, .1, .25)
    def f(t, u):
        [q(t) for q in T]; po(t); a, b = S.a + .1, K["cote"] - .05; bout = V(*Q[0], 0)
        for k, (o, l, p, d) in enumerate(C):
            w = seg(t, lerp(a, b, k / 4), lerp(a, b, (k + 1) / 4)); o.scale = (1, 1, max(.001, w * l)); o.hide_render = w <= 0
            if w > 0: bout = p + d * w
        o, l, p, d = D; w = io(seg(t, K["diag"] - .05, K["diag"] + .42)); o.scale = (1, 1, max(.001, w * l)); o.hide_render = w <= 0
        if w > 0: bout = p + d * w
        pt = V(bout.x, bout.y, .0); fini = K["cote"] - .05 < t < K["diag"] - .05; pt = mix(pt, (.1, y0 + c + .1, .05), io(seg(t, K["cote"], K["cote"] + .25)) * (1 - io(seg(t, K["diag"] - .3, K["diag"] - .05)))); ma = V(lerp(pt.x, .28, .62), lerp(pt.y, .0, .62), .82); ro.location = pt; ro.rotation_mode = "QUATERNION"; ro.rotation_quaternion = (ma - pt).to_track_quat("Z", "Y")
        x = .12 * pt.x; A.pose(x=x, y=.12, z=-.28, penche=.06 * si(t * 2), tete=(.3, .05 * si(t * 3), pt.x * .3), regard=(pt.x * .6, -.7), bouche="o" if t > K["diag"] else "sourire", yeux=1.2 if t > K["diag"] else 1, hauts=.9 if t > K["diag"] else .3, mains=((-.42, -.3, .85), (ma.x - x, ma.y - .12, ma.z + .28)))
        for k, o in enumerate((un, un2)): o.scale = (max(.001, rebond(seg(t, K["cote"] + .35 + k * .12, K["cote"] + .75 + k * .12))),) * 3
        q = rebond(seg(t, K["diag"] + .3, K["diag"] + .65)); qu.scale = (max(.001, q),) * 3; qu.rotation_euler.x = PI / 2 - .45; qu.location = (.0, y0 - .02, .36 + .03 * si(t * 4)); lu.data.energy = 9 + 10 * seg(t, K["cote"], K["cote"] + .3); w = io(seg(t, S.a, K["cote"])); v = io(seg(t, K["diag"] - .2, K["diag"] + .5)); S.cam(mix(mix((-1.1, -3.3, .75), (.1, -4.9, 2.75), w), (.05, -4.8, 2.75), v), mix(mix((.05, -.8, .3), (.08, -1.14, .06), w), (.08, -1.12, .08), v), .03 * (1 - w), 50, net=(0, -1.0, .2), f=3.2)
    return f

U = 1.18 # longueur d'un côté, à l'écran, dans le banc d'essai
def banc(S):
    nuit(S, .05); S.sol(14, 14, S.mat("#4a4454", .35, relief=.25, grain=6, varie=.3, mouille=.8), (0, 2, 0)); [colonne(S, x, y, 4.6, .36, S.marbre("#b8aeb8", "#5a5468")) for x, y in ((-1.9, 2.4), (1.9, 2.4), (0, 4.4))]; T = [torche(S, x, 1.5, 0, 1.9, 70) for x in (-1.25, 1.25)]; S.zone((0, -4, 3.4), (0, 0, 1.2), 160, "#ffe0c0", 2); x0 = -.83; pi = S.mat("#d9c7a6", .75, relief=.55, grain=11, varie=.35, use=.15); di = S.lueur(ROSE, 7); D = S.boite((2 ** .5 * U, .12, .12), di, .03, (x0 + 2 ** .5 * U / 2, -.3, 2.02)); R = S.racine(.34, S.mat(ROSE, .3, .2, lum=2.), (x0 + .3, -.45, 2.34), n="?"); R.hide_render = True
    lz = S.lueur("#ff5a86", 5); S.repere = S.boite((.012, .002, 2.3), lz, 0, (x0 + 2 ** .5 * U, -.474, -.1)); B = []
    for k, (a, b) in enumerate(((3, 2), (7, 5), (17, 12))): l = a / b * U; p = S.obj(None); S.boite((l, .34, .4), pi, .025 if k < 2 else .0006, (l / 2, 0, 0), pere=p); S.fraction(str(a), str(b), .33, S.mat("#3a2418", .6), (l / 2, -.18, .2), pere=p, ep=.03); B.append((p, l))
    A = hippase(S); return A, T, x0, D, B, R, pi
Z3 = (1.42, .9, .38)
def p5(S): # trois barres, trois essais
    K = S.K; A, T, x0, D, B, R, pi = banc(S); lv = 2 ** .5 * U; rg = S.lueur("#ff2a1a", 9); bl = S.lueur("#3a8cff", 9); de3 = S.boite((17 / 12 * U - lv, .002, .4), rg, 0, (x0 + (lv + 17 / 12 * U) / 2, -.4712, Z3[2])); dep = S.boite((1.5 * U - lv, .345, .405), rg, .01, (0, -.005, 0)); tr = S.boite((lv - 1.4 * U, .345, .405), bl, .01, (0, -.005, 0)); ps = [S.plaque(1.9, .8, S.fumee("#b8a890", .5, 3.), (0, -.55, 0)) for _ in range(3)]; C = [("f1", "r1"), ("f2", "r2"), ("f3", "r3")]; S.bouge = [q[0] for q in B]; ct = [S.boite((1.75, .5, .06), S.mat("#2c2830", .4, relief=.3, grain=8), .01, (0, -.02, z - .06)) for z in Z3]
    def f(t, u):
        [q(t) for q in T]; im = 0
        for k, ((p, l), (a, r)) in enumerate(zip(B, C)): q = seg(t, K[a] - .05, K[a] + .2); z = Z3[k] + 1.9 * (1 - q * q); p.location = (x0, -.3 + (-.9 if k == 0 else -.6) * (1 - q) * 0, z); [setattr(o, "hide_render", t < K[a] - .05) for o in p.children_recursive]; im = max(im, math.exp(-(t - K[a] - .2) * 8) if t > K[a] + .2 else 0); v = t - K[a] - .2; ps[k].location = (.0, -.6, Z3[k] + .1 + .2 * max(0, v)); ps[k].scale = (.7 + sort(v / .8) * .6,) * 3; S.niveau(ps[k].data.materials[0], opac=.75 * cl(1 - v / .9) if v > 0 else 0); S.defile(ps[k].data.materials[0], (t * .2, 0, -t * .5))
        k = 1 if t > K["r1"] - .1 else 0; dep.hide_render = not k; dep.location = (x0 + (lv + 1.5 * U) / 2, -.303, Z3[0] - .002); dep.scale = (1, 1, 1 + .03 * si(t * 20)); k = t > K["r2"] - .1; tr.hide_render = not k; tr.location = (x0 + (lv + 1.4 * U) / 2, -.303, Z3[1] - .002); e = t - K["f1"]
        der = "r3" if t > K["r3"] - .1 else ""; no = (t > K["r1"] and t < K["f2"]) or (t > K["r2"] and t < K["f3"]) or der; A.pose(x=.05, y=.25, z=.95 + .04 * abs(si(t * 6)), tete=(.2, .05 * si(t * 4), .14 * si((t - K["r1"]) * 15) if no else 0), regard=(.35, -.7), yeux=1.2 if not no else .75, sourcil=.5 if no else 0, hauts=.7 if not no else 0, bouche="moue" if no else "o", mains=((-.5, -.55, 1.18), (.55, -.55, 1.18)))
        w = io(seg(t, K["r3"] - .3, K["r3"] + .25)); de3.hide_render = t < K["r3"] - .1; S.repere.scale.x = lerp(1, .07, w); a = io(seg(t, S.a, K["f2"])); S.cam(mix(mix((.3, -5.0, 1.5), (-.1, -5.4, 1.2), a), (x0 + lv + .008, -.47 - .2, Z3[2] + .41), w ** .6), mix((.02, 0, .92), (x0 + lv + .001, -.47, Z3[2] + .397), w ** .5), .02 * si(t) * (1 - w), lerp(50, 20, w), net=mix((0, -.35, 1.5), (x0 + lv, -.47, Z3[2] + .39), w), f=lerp(3, 16, w)); S.secoue(.1 * im)
    return f
def p6(S): # tout explose
    K = S.K; A, T, x0, D, B, R, pi = banc(S); ec = S.eclats(pi, 8, .085); j = K["jamais"]; dv = [debris(S, ec, 90, (0, -.35, z + .2), 11 + 7 * k, 4.6, j, (.4, 1.5), etale=(1.6, .2, .3)) for k, z in enumerate(Z3)]; et = forme(S.boule(.012, S.lueur("#ffc060", 40), n=8)); es = debris(S, [et], 130, (0, -.4, 1.1), 3, 7., j, (.5, 1.6), etale=(1.5, .2, 1.2)); sm = [S.plaque(3.4, 3.4, S.fumee("#9a8a7c", .0, 1.3), (-.4 + .8 * k, .0 - .15 * k, 1.1)) for k in range(2)]; on = S.obj(S._anneau(1, .035, S.lueur("#ffd9a0", 14, .6)), (0, -.2, 1.15)); lu = S.point((0, -1.0, 1.2), 0, "#ffb060", .3)
    for k, (p, l) in enumerate(B): p.location = (x0, -.3, Z3[k])
    def f(t, u):
        [q(t) for q in T]; [q(t) for q in dv]; es(t); v = t - j; cr = seg(t, K["aucune"] + .5, j)
        for k, (p, l) in enumerate(B): p.location = (x0 + .02 * cr * si(t * 90 + k), -.3, Z3[k] + .012 * cr * si(t * 75 + k * 2)); [setattr(o, "hide_render", v >= 0) for o in p.children_recursive]
        on.hide_render = not 0 <= v < .4; q = .2 + 5 * sort(max(0, v) / .5); on.scale = (q, 1, q); lu.data.energy = 900 * math.exp(-v * 7) if v >= 0 else 30 * cr
        for k, o in enumerate(sm): S.niveau(o.data.materials[0], opac=.8 * cl(v / .1) * cl(1.3 - v) if v > 0 else 0); o.scale = (.35 + .9 * sort(v / .9),) * 3; S.defile(o.data.materials[0], (k * 3, t * .2, -t * .6))
        b = v >= 0; A.pose(x=.05, y=.25 + (.35 * sort(v / .3) if b else 0), z=.95 if not b else .95 * (1 - .0 * v), penche=.0 if not b else -.1, tete=(-.3 * sort(v / .2) if b else .15, .03 * si(t * 30) * cr, 0), yeux=1.25, hauts=1, sourcil=-.6, regard=(.15 * si(t * 23) * cr, -.5 if not b else 0), bouche="o" if not b else "grand", mains=((-.5, -.55, 1.18), (.55, -.55, 1.18)) if not b else ((-.66, -.2, 1.55), (.66, -.2, 1.55)))
        w = io(u / 1.3); S.cam(mix((.4, -5.4, 1.1), (0, -4.7, 1.25), w) if not b else mix((0, -4.7, 1.25), (0, -5.2, 1.3), sort(v / .4)), mix((.02, 0, .92), (.02, 0, 1.05), w), .0, 50, net=(0, -.1, 1.9), f=2.8); S.secoue(.02 * cr + (.3 * math.exp(-v * 5) if b else 0))
    return f
def p7(S): # le temple s'effondre
    K = S.K; temple(S); m = S.marbre(); g = or_(S, 1.2); [colonne(S, x, y) for x, y in ((-1.9, 4), (1.9, 4), (-1.9, 7), (1.9, 7), (0, 9))]; c0 = K["detruit"] + .45; B = []; r = .36
    can = lambda a, k: 1 - .06 * abs(si(a * 10)) ** .6
    for c, x in enumerate((-.95, .95)):
        S.boite((1.1, 1.1, .2), m, .02, (x, .8, 0))
        for k in range(6): o = S.obj(None, (x, .8, .2 + k * .62)); S.tour([(r * .96, 0), (r, .012), (r, .03), (r, .3), (r, .57), (r, .588), (r * .96, .6)], m, 90, pere=o, plis=lambda a, k: 1 - .07 * abs(si(a * 10)) ** .6).data.set_sharp_from_angle(angle=.7); B.append((o, V(x, .8, .2 + k * .62), k, c))
    L = S.boite((3.2, 1, .45), m, .03, (0, .8, 3.95)); N = [S.texte(s, .55, g, ep=.09) for s in "123"]; ec = S.eclats(m, 8, .09); dv = [debris(S, ec, 90, (x, .6, 1.6), 5 + k, 3.2, c0 + .1 + .12 * k, (.3, 1.3), etale=(.8, .6, 3)) for k, x in enumerate((-.95, .95))]; sm = [S.plaque(4.5, 3.2, S.fumee("#e6c8a4", 0, .9), (-.8 + .8 * k, -.1 + .5 * k, .9)) for k in range(3)]; S.bouge = [b[0] for b in B] + [L] + N
    def chute(t, t0, p, v, sol, w): u = max(0, t - t0); z = p.z + v.z * u - 4.9 * u * u; k = min(u, .9); return V(p.x + v.x * k, p.y + v.y * k, max(sol, z)), k * w
    def f(t, u):
        [q(t) for q in dv]
        for o, p, k, c in B: g_ = -1 if c == 0 else 1; q, a = chute(t, c0 + .05 * (5 - k) + .1 * c, p, V(g_ * (.1 + .16 * k) * (1 if k % 2 else -.7), -.5 - .25 * k, .3), .3, (2.2 + k * .5) * g_); tr = .02 * seg(t, K["detruit"], c0) * si(t * 60 + k); o.location = q + V(tr, 0, 0); o.rotation_euler = (a * .9 if k else 0, a * (1 if k % 2 else -1) if k else 0, 0)
        q, a = chute(t, c0 + .1, V(0, .8, 3.95), V(0, -.5, 0), .5, .5); L.location = q; L.rotation_euler = (a * .5, a * .7, 0)
        for k, o in enumerate(N): q, a = chute(t, c0 + .05 * k, V((k - 1) * .75, .25, 4.62), V((k - 1) * .5, -1.5, 1.), .3, 3); o.location = q; o.rotation_euler = (PI / 2 - a * .9, a * .6 * (k - 1), a * .3)
        for k, o in enumerate(sm): v = t - c0 - .3; S.niveau(o.data.materials[0], opac=.85 * cl(v / .4)); o.scale = (.6 + .6 * sort(v / 1.4),) * 3; S.defile(o.data.materials[0], (k * 3 + t * .1, 0, -t * .25))
        i = max(0, t - c0 - .35); S.cam(mix((.5, -5.6, .6), (-.3, -6.0, 1.3), io(u / 1.7)), (0, .6, 2.15), .04 * si(t), 50, net=(0, .4, 2), f=4); S.secoue(.02 + (.22 * math.exp(-i * 2.5) if t > c0 + .35 else 0))
    return f
def p8(S): # trois capuches
    K = S.K; nuit(S, .08); dallage(S, 14, 14, .6); G = [garde(S, k) for k in range(3)]; T = [torche(S, x, 1.6, 0, 1.7, 90) for x in (-1.3, 1.35)]; S.zone((.4, -2.4, .35), (0, 0, 1.3), 46, "#ffb070", .6); dg = S.obj(S._capsule(V(0, 0, 0), V(0, -.01, .2), .04, S.mat("#d98a5c", .42, relief=.08, grain=60, chair=.35))); fu = [S.plaque(6, 2.4, S.fumee("#5a6690", .5, .8), (0, y, .7)) for y in (-.6, .9, 2.2)]
    def f(t, u):
        [q(t) for q in T]; [S.defile(o.data.materials[0], (t * .15 + k, 0, 0)) for k, o in enumerate(fu)]; av = .25 * io(u / 1.3)
        for k, (x, y) in enumerate(((0, -.15), (-.78, .55), (.78, .6))): G[k].pose(x=x, y=y - av, tete=(.16, .05 * si(t * 1.5 + k), -x * .25), sourcil=1, yeux=.72, regard=(-x * .3, -.1), bouche="moue", mains=((-.3, -.35, .8), mix((.3, -.45, .7), (.06, -.62, .8), sort(u / .35))) if k == 0 else ((-.15, -.38, .85), (.15, -.38, .88)))
        q = mix((.3, -.45, .7), (.06, -.62, .8), sort(u / .35)); dg.location = (q.x - .01, q.y - .15 - av, q.z + .06); dg.rotation_euler = (-.12, -.12, 0); w = u / 1.3; S.cam(mix((.15, -2.75, .75), (-.05, -2.2, .95), w), mix((0, 0, 1.42), (0, 0, 1.36), w), .05, 48, net=(0, -.55, 1.3), f=1.8)
    return f
def p9(S): # Hippase parle quand même
    K = S.K; temple(S); marches(S, 5, 7, .6); [colonne(S, x, 4.2, 4.6, .36, z=1.) for x in (-2.1, -.0, 2.1)]; A = hippase(S); R = S.racine(.85, S.mat(ROSE, .25, .3, lum=1.7), ep=.07); lu = S.point((0, .6, 2.9), 90, "#ff5a80", .3); ra = S.rayons((.6, 6, 6), (0, .6, 1), 7, .7, "#ffd9a0", 1.3, 1.8, .26); F = [Perso(S, robe=r, cheveux=h, drape=d, barbe=b, coiffe=c) for r, h, d, b, c in (("#d8c8a8", "#5a3a20", "#4a7a58", False, "boucles"), ("#c8b8d0", "#2a1a12", "#8a5a30", False, "long"))]; po = S.poussiere(80, ((-2, 2), (-2, 3), (0, 4)), .006, "#ffdca0", 4)
    def f(t, u):
        ra(t); po(t); A.pose(y=.9, z=.2, penche=.03 * si(t * 7), tete=(-.14, .06 * si(t * 6), 0), bouche="grand" if (t * 5) % 1 > .25 else "o", yeux=1.1, hauts=.4, sourcil=.4, mains=((-.62, -.15, 1.62 + .06 * si(t * 12)), (.62, -.15, 1.62 - .06 * si(t * 12)))); q = rebond(seg(u, .15, .6)); R.scale = (max(.001, q),) * 3; R.location = (.04, .8, 2.72 + .03 * si(t * 3)); R.rotation_euler.z = .15 * si(t * 2)
        for k, o in enumerate(F): o.pose(x=(-.78, .8)[k], y=-1.0, z=-.35, tourne=PI + (.35, -.35)[k], tete=(-.25, 0, 0), mains=((-.3, -.3, .9), (.3, -.3, .9)))
        w = sort(u / 1.2); S.cam(mix((-.7, -4.6, .9), (.1, -3.7, 1.35), w), mix((0, .8, 2.0), (0, .8, 1.95), w), -.03, 50, net=(0, .5, 1.6), f=1.9)
    return f
def p10(S): # la tombe d'un vivant
    K = S.K; S.ciel("#33405c", "#0a0f1e", "#06080e", .55, nuages=.9, ncol="#5a6a88", nombre="#141a2a", seuil=.4); S.brume("#26324c", .07, .25, .6); S.sol(14, 14, S.mat("#2e2a26", .8, relief=.8, grain=4, varie=.4, use=.0, mouille=.35), (0, 2, 0), 90, lambda x, y: .05 * noise.noise(V(x * 1.3, y * 1.3, 2)) + .02 * noise.noise(V(x * 5, y * 5, 2)) - .01); S.sol(14, 14, S.mat("#10141c", .02, ior=1.33, vernis=1), (0, 2, -.012)); st = S.marbre("#a8a6a8", "#4c4a56", 1.6, .55, .15); cr = S.mat("#1c1a22", .7); k0 = S.obj(None, (-.1, .6, 0), rot=(0, 0, .0)); S.boite((1.5, .5, .18), st, .03, pere=k0); S.decoupe([(-.55, 0), (.55, 0), (.55, 1.75), (.3, 1.95), (0, 2.05), (-.3, 1.95), (-.55, 1.75)], .24, st, (0, 0, .18), pere=k0, biseau=.02); S.texte("ΙΠΠΑΣΟΣ", .2, cr, (0, -.125, 1.55), ep=.004, biseau=.003, police="stix-grec", pere=k0); S.boite((.8, .01, .012), cr, 0, (0, -.122, 1.36), pere=k0); S.decoupe([(.16 * math.cos(a) * (1 if k % 2 else .45), .16 * math.sin(a) * (1 if k % 2 else .45)) for k, a in enumerate([j * PI / 5 + PI / 10 for j in range(10)])], .02, cr, (0, -.118, 1.08), pere=k0)
    A = hippase(S, mouille=.9); G = [garde(S, k) for k in range(3)]; pl = S.pluie(300, ((-3, 3), (-1.3, 4), (0, 5)), .36, 12, .1); S.zone((-3, 3.5, 4), (0, .6, 1), 700, "#8fb0ff", 2.5); la = S.point((.52, -.25, .42), 32, "#ff9a3c", .05); S.boule(.055, S.lueur("#ffb050", 30), (.52, -.25, .3)); S.tour([(.1, 0), (.11, .03), (.02, .05)], S.mat("#4a3020", .5, .5), 20, (.52, -.25, .17)); S.zone((1.5, -3.5, 2.4), (0, 0, 1.2), 90, "#b8ccff", 1.6); fu = [S.plaque(7, 1.8, S.fumee("#6a7898", .55, .7), (0, y, .45)) for y in (-.9, 1.6, 2.8)]; fl = S.zone((2, 6, 6), (0, 0, 1), 0, "#cfe0ff", 3); sp = forme(S.obj(S._anneau(1, .06, S.mat("#90a8c8", .05, lum=.1)))); E = S.grappe([(0, 0, -9)] * 46, sp, 1.); gr = [torche(S, x, 2.0, 0, 1.5, 26) for x in (-1.5, 1.5)]
    def f(t, u):
        pl(t); [q(t) for q in gr]; la.data.energy = 32 * (1 + .25 * noise.noise(V(t * 6, 0, 0))); [S.defile(o.data.materials[0], (t * .12 + k * 2, 0, 0)) for k, o in enumerate(fu)]; v = t > K["vivant"] - .02; k = flash(S, t, ((K["vivant"], 1), (S.a + .1, .6))); fl.data.energy = 2600 * k; S.fond.inputs[1].default_value = .55 + .9 * k
        for i, o in enumerate(E): T = .5; q = (t / T + hz(i)) % 1; c = math.floor(t / T + hz(i)); o.location = ((hz(i + c * 7) - .5) * 3, -1.6 + hz(i * 3 + c * 5) * 2.2, .004); o.rotation_euler = (PI / 2, 0, 0); s = .02 + .1 * q; o.scale = (s, s * (1 - q) * .5, s)
        for i, g in enumerate(G): g.pose(x=(-1.15, 1.05, .1)[i], y=(1.5, 1.6, 2.3)[i], tete=(.35, 0, 0), yeux=.5, sourcil=.4, bouche="plat", mains=((-.12, -.38, .85), (.12, -.38, .88)))
        A.pose(x=.62 if v else 3.5, y=-.35, tourne=.0, tete=(-.05, .12, .3 if u < 9 else 0), regard=(-.6, .1), yeux=1.25, hauts=1, sourcil=-.9, bouche="o", mains=((-.3, -.36, 1.02), (.34, -.36, 1.0 + .01 * si(t * 30)))); la.hide_render = False
        if not v: w = io(u / 1.8); S.cam(mix((-.9, -3.4, .45), (-.1, -2.3, 1.35), w), mix((-.1, .6, 1.3), (-.1, .6, 1.42), w), .04 * (1 - w), 50, net=(-.1, .45, 1.5), f=2.2)
        else: w = sort((t - K["vivant"]) / 1.0); S.cam(mix((.5, -2.6, 1.3), (.25, -3.5, 1.3), w), mix((.55, -.3, 1.32), (.26, .0, 1.25), w), 0, 50, net=(.55, -.65, 1.35), f=2.4)
    return f
def p11(S): # la vague brise la barque
    K = S.K; mer, m, etat = tempete(S, S.a, S.b + .2, 2.3); p, c, mt = barque(S); A = hippase(S, mouille=.8); pl = S.pluie(300, ((-3.4, 3.4), (-2, 4), (-1, 7)), .5, 14, .28); S.zone((1.5, -4.5, 3), (0, 0, 1), 260, "#b8ccff", 2); em = embruns(S, 220); S.bouge = [p]; b = K["brise"] + .12; ec = S.eclair((-.4, .6, 10), (.35, .1, 3.0), 8, 120, .05); e2 = S.eclair((-3, 15, 11), (-2.2, 15, .5), 5, 90, .07); fl = S.zone((-1, -2, 7), (0, 0, 1), 0, "#cfe0ff", 3); bo = S.bois("#8a5230", "#3a2012", 1., .4, .6); pc = [forme(S.boite((.5, .09, .03), bo, .006)), forme(S.boite((.3, .06, .03), bo, .006))]; dv = debris(S, pc, 60, (.2, 0, 1.2), 4, 4.6, b, (.5, 1.3), sol=-3, etale=(1.6, .6, .8)); es = debris(S, [forme(S.boule(.014, S.lueur("#ffc070", 40), n=8))], 90, (.35, 0, 2.4), 6, 5.5, b, sol=-3); la = S.point((-.9, -.25, .95), 30, "#ffa040", .05); la.parent = p; S.boule(.07, S.lueur("#ffb050", 30), (-1.05, -.3, .95), pere=p); fe = S.point((.35, -.2, 2.2), 0, "#ff9040", .2)
    def f(t, u):
        S.vogue(m, t); zn = etat(t); p.location = (0, 0, 0); pose_mer(p, zn, .12 * si(t * 3.2), .3, -.12); v = t - b; q = sort(v / .9); c[0].location = (-.55 * q, 0, .1 * q); c[0].rotation_euler = (.3 * q, .55 * q, .2 * q); c[1].location = (.6 * q, 0, .0); c[1].rotation_euler = (-.25 * q, -.6 * q, -.3 * q); mt.rotation_euler = (.5 * entre(v / .9) if v > 0 else .05 * si(t * 5), 1.2 * io(v / 1.0) if v > 0 else 0, 0); S.souffle(t, 1.4)
        suivi(A, p, (-.45 - .3 * q, -.1, .28 + .4 * (4 * q * (1 - q)) + .42 * q), penche=.14 * si(t * 4) - .5 * q, tete=(-.2 * q, 0, 0), yeux=1.25, bouche="grand" if v > -.3 else "moue", sourcil=-.9, hauts=.6, regard=(.3, .5), mains=((-.55, -.3, 1.3 + .3 * q), (.55, -.1, 1.0 + .6 * q)))
        k = flash(S, t, ((b, 1.),)); k2 = flash(S, t, ((S.a + .3, .9),)); ec(k); e2(k2); fl.data.energy = 3600 * k + 1500 * k2; S.fond.inputs[1].default_value = .55 + 1.4 * max(k, k2); fe.data.energy = 300 * k; dv(t); es(t); pl(t); em(t, (0, .0, zn[0] + .3, 3.2, 1.2), 1.5 if v < 0 else 2.2); w = io(u / 2.1); S.cam(mix((1.1, -5.2, zn[0] + 1.1), (-.2, -5.9, zn[0] + 1.6), w), (-.15, 0, zn[0] + 1.4), .06 * si(t * 2), 50, net=(-.4, -.3, zn[0] + 1.3), f=2.8); S.secoue(.03 + (.18 * math.exp(-v * 4) if v > 0 else 0))
    return f
def p12(S): # l'épave, le ciel gronde
    K = S.K; mer, m, etat = tempete(S, S.a, S.b + .2, 1.5); pl = S.pluie(260, ((-3, 3), (-2, 4), (-1, 7)), .5, 13, .2); S.zone((2, -4, 3.5), (0, 0, .5), 420, "#a8c0ff", 2); q0 = coque(S, .5, 1); q0.parent = h = S.obj(None); pr = [S.boite((.9, .14, .05), S.bois("#8a5230", "#3a2012", 1., .4, .7), .01) for _ in range(5)]; E = [S.eclair((x, 16, 12), (x + d, 16, .3), g, 90, .08) for x, d, g in ((-2.4, .8, 2), (2.2, -.9, 6), (.3, .2, 9))]; fl = S.zone((0, 8, 9), (0, 0, 0), 0, "#cfe0ff", 5); T = [(S.a + .15, .9, 0), (S.a + .85, .8, 1), (S.a + 1.45, 1., 2)]; em = embruns(S, 90)
    def f(t, u):
        S.vogue(m, t); zn = etat(t); h.location = (-.1, .2, 0); pose_mer(h, zn, .3, .5, -.35 - .25 * u); h.rotation_quaternion = h.rotation_quaternion @ Quaternion((0, 1, 0), -.9 - .12 * u); g = 0
        for k, o in enumerate(pr): x, y = (-.9, .8, -.4, 1.0, .1)[k], (-.7, -.5, -1.3, .6, -1.9)[k]; o.location = (x + .1 * u, y, zn[0] * .6 + .12 * si(t * 1.7 + k * 2) - .05); o.rotation_euler = (.2 * si(t * 2 + k), .2 * si(t * 1.6 + k * 3), k * 1.3)
        for (a, fo, i) in T: k = flash(S, t, ((a, fo),)); E[i](k); g = max(g, k)
        fl.data.energy = 4200 * g; S.fond.inputs[1].default_value = .5 + 1.8 * g; pl(t); em(t, (0, .2, zn[0] + .1, 1.6, .8), .8); w = io(u / 2.2); S.cam(mix((.3, -4.6, 1.5), (0, -5.3, 1.5), w), mix((0, 0, .8), (0, 2, 3.1), w), .03 * si(t * 1.6), 52, net=(0, .2, .6), f=4); S.secoue(.1 * g)
    return f
def p13(S): # l'aube, le nombre flotte
    K = S.K; S.ciel("#ffb47a", "#4a7ec0", "#3a4a5c", 1., nuages=.9, ncol="#fff0d8", nombre="#c88a94", soleil=(.06, .99, .085), scol="#ffd49a", halo=1.2, seuil=.47, ech=1.7); S.brume("#ffc49a", .008, .2, .8); mer, m = S.mer(.34, 6., .8, 22, 4, 11, "#032833", "#1d8a90", .0, rug=.05); S.soleil((-.05, -.95, -.14), 4, "#ffc080", 1.); S.zone((-2, -4, 3), (0, 0, .8), 130, "#cfe0ff", 3); g = or_(S, .55); R = S.racine(1.5, g, ep=.08); lu = S.point((0, -.8, .9), 30, "#ffc060", .4); gt = S.boule(.022, S.mat("#f2fbff", .03, verre=1, ior=1.33), n=10); gt = forme(gt); G = S.grappe([(0, 0, -9)] * 90, gt, [.4 + hz(i) for i in range(90)]); pl = [S.boite((.9, .15, .05), S.bois("#9a6238", "#3a2012", 1., .4, .5), .01) for _ in range(3)]; a = K["mort"] + .55
    def f(t, u):
        S.vogue(m, t * .8); k = sort((t - a) / 1.5); z = lerp(-1.2, 1.22, k) + .05 * si(t * 1.8); R.location = (.02, .2, z); R.rotation_euler = (.03 * si(t * 1.3), 0, .5 * (1 - k) + .12 * si(t * 1.2)); lu.data.energy = 55 * k
        for i, o in enumerate(G): T = .7 + .5 * hz(i); q = t - a - .25 - hz(i + 9) * .9; o.location = (0, 0, -9) if not 0 < q < T else ((hz(i + 1) - .5) * 1.7 + (hz(i + 2) - .5) * 1.2 * q, (hz(i + 3) - .5) * .5 - .4 * q + .1, .1 + (1.4 + 1.6 * hz(i + 4)) * q - 4.9 * q * q * .6)
        for i, o in enumerate(pl): o.location = ((-.95, 1.0, .5)[i], (-.9, .5, -1.6)[i], .04 + .04 * si(t * 1.3 + i)); o.rotation_euler = (.06 * si(t + i), .08 * si(t * 1.2 + i), (.4, -.5, 1.2)[i])
        w = io(u / 2.8); S.cam(mix((.5, -4.3, .55), (0, -4.9, .95), w), mix((0, 0, .7), (0, .2, 1.28), w), .03 * (1 - w), 50, net=(0, .1, 1.1), f=3.4)
    return f
def bureau(S): # table en bois au soleil, devant une fenêtre
    S.ciel("#ffe2b8", "#8fc0f0", "#c8b8a8", .8); S.brume("#ffe8c8", .0); S.sol(14, 14, S.bois("#b07a4a", "#6a4020", .7, .35), (0, 0, 0)); S.soleil((.75, .35, -.75), 4.2, "#ffdca8", 1.2); S.zone((-1.5, -1.5, 2.5), (0, 0, 0), 60, "#dce8ff", 2)
    for k in range(4): S.boite((.05, 2.6, .05), S.mat("#4a3020", .6), 0, (-1.9 + k * .42, -.6, 1.6))    # croisillons hors champ, pour leurs ombres
    S.tour([(.16, 0), (.18, .02), (.17, .36), (.15, .36), (.14, .05)], S.mat("#2f6f8a", .2, vernis=1), 40, (.95, .78, 0)); S.tour([(.145, .29), (.001, .291)], S.mat("#2a140a", .08, vernis=1), 40, (.95, .78, 0), ferme=False)
    for k, c in enumerate(("#b3312a", "#1f5f9a", "#2f8a5a")): S.boite((.85, .6, .09), S.mat(c, .5, relief=.2, grain=60, vernis=.2), .012, (-.92 + .03 * k, 1.02, k * .095), (0, 0, .15 + .08 * k))
    S.obj(S._capsule(V(0, 0, 0), V(.0, .9, 0), .022, S.mat("#1c3a9a", .2, vernis=1)), (1.02, -.5, .024), (0, 0, -.12))
def papier(S): return S.mat("#fbf8f0", .75, relief=.06, grain=40)
def p14(S): # la feuille A4
    K = S.K; bureau(S); w, h = .99, 1.4; F = S.obj(S.maille([((i / 12 - .5) * w, (j / 16 - .5) * h, .012 + .02 * (i / 12) ** 4 * (j / 16) ** 3) for j in range(17) for i in range(13)], [(j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i) for j in range(16) for i in range(12)], papier(S))); F.modifiers.new("e", "SOLIDIFY").thickness = .004; a = S.lueur(OR, 2.6); b = S.lueur("#1f8cff", 2.2); tg = S.mat("#e06400", .45, .0, lum=.12); tb = S.mat("#0a48d8", .45, .0, lum=.12); d = K["a4"]
    def fleche(l, m, rz, pos): p = S.obj(None, pos, (0, 0, rz)); S.obj(S._capsule(V(-l / 2 + .05, 0, 0), V(l / 2 - .05, 0, 0), .013, m), pere=p); [S.obj(S.maille([(g * l / 2, 0, 0), (g * (l / 2 - .09), .05, 0), (g * (l / 2 - .09), -.05, 0)], [(0, 1, 2) if g > 0 else (0, 2, 1)], m), pere=p) for g in (-1, 1)]; return p
    L = fleche(h, a, PI / 2, (w / 2 + .1, 0, .04)); l = fleche(w, b, 0, (0, -h / 2 - .1, .04)); R = S.racine(.62, or_(S, .7), ep=.08); R.rotation_euler = (-.5, 0, 0); fr = S.obj(None); S.boite((.84, .025, .03), S.mat("#2a2230", .5), 0, pere=fr, bas=False); tL = S.texte("longueur", .2, tg, (0, 0, .15), ep=.02, pere=fr, biseau=.004); tl = S.texte("largeur", .2, tb, (0, 0, -.15), ep=.02, pere=fr, biseau=.004); fr.rotation_euler = (-.95, 0, 0); po = S.poussiere(60, ((-1, 1), (-1, 1), (0, 1.5)), .004, "#fff0d0", 2.5); ra = S.rayons((-1.6, 1.4, 2.2), (.4, -.4, 0), 4, .35, "#ffe2b0", .6, .7, .14)
    def f(t, u):
        po(t); ra(t); F.location = (0, 1.6 * (1 - sort(u / .5)), .25 * (1 - sort(u / .6))); F.rotation_euler = (.2 * (1 - sort(u / .6)), 0, .25 * (1 - sort(u / .6))); q = sort(seg(t, d + .75, d + 1.15)); L.scale = (max(.001, q),) * 3; q2 = sort(seg(t, d + 1.5, d + 1.9)); l.scale = (max(.001, q2),) * 3; L.hide_render = l.hide_render = False; k = t > K["lui"]; e = sort(seg(t, K["lui"] - .12, K["lui"] + .05)); fr.location = (0, .18, .16); fr.scale = (max(.001, rebond(seg(t, d + .8, d + 1.2)) * (1 - e)),) * 3; tl.scale = (max(.001, rebond(seg(t, d + 1.5, d + 1.9))),) * 3; z = rebond(seg(t, K["lui"] - .05, K["lui"] + .4)); R.scale = (max(.001, z),) * 3; R.location = (0, .02, .34 + .02 * si(t * 3)); R.rotation_euler.z = .1 * si(t * 2.5)
        v = io(u / 2.4); S.cam(mix((-.35, -2.3, 1.6), (.04, -2.15, 3.1), v), mix((0, -.3, .0), (.04, -.52, 0), v), .04 * (1 - v), 46, net=(0, -.05, .1 if not k else .35), f=3.6)
    return f
def copie(S, x=0., y=0., z=.01, rz=0., pere=None): # une copie manuscrite
    o = S.boite((.99, 1.4, .012), papier(S), .0, (x, y, z), (0, 0, rz), pere=pere); en = S.mat("#1f3a9a", .5); rnd = random.Random(4)
    for k in range(11):
        yy = .48 - k * .1; x0 = -.4; n = 26 if k % 4 != 3 else 13; P = [(x0 + i * .031, yy + .016 * si(i * 2.1 + k) * (.5 + hz(i + k * 9)) + .004 * rnd.random(), .016) for i in range(n)]; S.tube(P, .0045, en, pere=o)
    S.texte("Ma copie", .12, S.mat("#c8321e", .5), (0, .6, .016), (-PI / 2, 0, 0), ep=.001, police="patrick-hand", pere=o, biseau=.001); return o
def p15(S): # la photo
    K = S.K; bureau(S); copie(S); tel = S.obj(None); no = S.mat("#15161c", .18, .6, vernis=1, use=.05); ca = S.boite((.92, .07, 1.72), no, .05, pere=tel, bas=False); c2 = bpy.data.cameras.new("x"); ec = S.plaque(.84, 1.6, S.mat("#f4ead8", .05, lum=.45, vernis=1), (0, -.0362, 0), pere=tel); mi = S.obj(None, (0, -.045, .05), pere=tel, ech=(.72, .72, .72)); cp = S.plaque(.84, 1.19, S.mat("#fbf8f0", .5, lum=.85), (0, 0, .0), pere=mi); en = S.lueur("#1f3a9a", .8); [S.boite((.66 if k % 4 != 3 else .34, .002, .012), en, 0, (0 if k % 4 != 3 else -.16, -.004, .36 - k * .085), pere=mi) for k in range(10)]; S.texte("Ma copie", .12, S.lueur("#e03a22", 1.1), (0, -.005, .49), ep=.001, police="patrick-hand", pere=mi, biseau=.0005); cy = S.lueur(OR, 5); cad = S.obj(None, (0, -.05, .05), pere=tel)
    for x, z in ((-1, 1), (1, 1), (-1, -1), (1, -1)): S.boite((.13, .006, .016), cy, 0, (x * .3, 0, z * .46), pere=cad, bas=False); S.boite((.016, .006, .13), cy, 0, (x * .36, 0, z * .4), pere=cad, bas=False)
    bt = S.tour([(.07, 0), (.07, .01)], S.lueur("#ffffff", 2.5), 32, (0, -.04, -.66), tel); bt.rotation_euler = (PI / 2, 0, 0); pe = S.mat("#e0996c", .42, relief=.08, grain=60, chair=.35); [S.boule(.085, pe, (s * .5, -.02, z), (.7, 1, .62), tel, 24) for s in (-1, 1) for z in (-.3, -.47)]; ph = S.zone((0, -.4, 1.4), (0, 0, 0), 0, "#ffffff", .5); S.bouge = [tel]
    def f(t, u):
        q = sort(u / .55); tel.location = (0, -.42 - .0 * q, lerp(-1.2, .92, q) + .01 * si(t * 3)); tel.rotation_euler = (-.72, .03 * si(t * 2), .25 * (1 - q)); k = t - K["photo"]; w = 1 - .12 * sort(seg(t, K["photo"] - .5, K["photo"] - .2)); cad.scale = (w, 1, w); ph.data.energy = 260 * math.exp(-k * 12) if k > 0 else 0; bt.scale = (1 - .25 * choc(t, K["photo"], .25),) * 2 + (1,); v = io(u / 2); S.cam(mix((.55, -2.6, 2.1), (.1, -2.55, 2.25), v), mix((0, -.1, .25), (0, -.35, .78), q), 0, 44, net=(0, -.5, .9), f=3)
    return f
def p16(S): # trois étudiants relisent
    K = S.K; S.ciel("#ffdcb0", "#8fb8f0", "#b8a898", .7); S.brume("#ffe8c8", 0); S.boite((8, .2, 5), S.mat("#3f6f8f", .85, relief=.15, grain=18, varie=.1), 0, (0, 2.2, 0)); S.soleil((.6, .8, -.7), 3, "#ffdca8", 2); S.zone((-2, -3, 3), (0, 0, 1.2), 120, "#ffe8d0", 1.5); S.zone((2.2, 1.6, 3), (0, 0, 1.3), 150, "#8fc0ff", 1); S.boite((3.4, .1, .06), S.bois(), .01, (0, 2.0, 2.45)); [S.boite((.13, .26, .42 + .16 * hz(k)), S.mat(("#b3312a", "#1f5f9a", "#2f8a5a", "#c9901c", "#6b3aa0")[k % 5], .5, vernis=.2), .01, (-1.3 + k * .17, 1.95, 2.51), (0, .1 if k % 6 == 4 else 0, 0)) for k in range(16)]; S.boite((3.4, 1.3, .1), S.bois("#b07a4a", "#6a4020", .8, .35), .03, (0, -.75, .78))
    E = [Perso(S, robe="#e07a1e", drape="", barbe=False, cheveux="#c8281e", coiffe="casquette", iris="#3a6a3a"), Perso(S, robe="#7a3ab0", drape="", barbe=False, cheveux="#d9a441", coiffe="long", iris="#3c6ea8", lunettes=True), Perso(S, robe="#2f6fb0", drape="", barbe=False, cheveux="#2a1a12", coiffe="boucles", peau="#8a5232")]; S.boite((3.4, .06, .8), S.bois("#8a5a34", "#4a2c16", .8, .4), .01, (0, -1.3, 0)); S.sol(9, 9, S.bois("#9a6a40", "#5a3820", .5, .4), (0, 0, 0)); c = copie(S, 0, -.95, .885); c.rotation_euler = (0, 0, .05); rg = S.mat("#e0241a", .25, lum=.9, vernis=1); V_ = []
    for k in range(3): p = S.obj(None); S.obj(S._capsule(V(-.11, 0, 0), V(-.03, 0, -.1), .024, rg), pere=p); S.obj(S._capsule(V(-.03, 0, -.1), V(.15, 0, .13), .024, rg), pere=p); V_.append(p)
    cf = [forme(S.boite((.05, .004, .03), S.mat(q, .4, lum=.3), 0)) for q in ("#ffd23d", "#ff3f6e", "#39d5ff", "#5ad06a")]; co = S.grappe([(0, 0, -9)] * 110, cf[0], 1.); [setattr(o, "data", cf[k % 4]) for k, o in enumerate(co)]
    def f(t, u):
        r = K["relisent"]
        for k, a in enumerate(E): q = rebond(seg(u, -.1 + .16 * k, .3 + .16 * k)); j = t > r; a.pose(x=(-.72, 0, .74)[k], y=(.0, .3, .05)[k], z=lerp(-1.1, (.0, .22, .0)[k], q) + (.1 * abs(si((t - r) * 8 + k)) if j else 0), tete=(.16 if not j else -.08, .07 * si(t * 4 + k * 2), (.25, 0, -.25)[k]), regard=((.3, 0, -.3)[k], -.7 if not j else 0), bouche="grand" if j else "sourire", hauts=.6, yeux=1, mains=((-.34, -.55, .98), (.34, -.55, .98)) if not j else ((-.66, .05, 1.62 + .05 * si(t * 12)) if k != 2 else (-.34, -.45, 1.0), (.66, .05, 1.62 - .05 * si(t * 12)) if k != 0 else (.34, -.45, 1.0)))
        for k, p in enumerate(V_): q = rebond(seg(t, r - .05 + .13 * k, r + .25 + .13 * k)); p.scale = (max(.001, q),) * 3; p.location = (-.42 + .42 * k, -1.25, 1.28 + .03 * si(t * 4 + k)); p.rotation_euler.x = -.2
        for i, o in enumerate(co): q = t - r - .05; o.location = (0, 0, -9) if q < 0 else ((hz(i) - .5) * 3.2 + .1 * si(t * 3 + i), .7 + hz(i + 3) * .8, 3.6 - (.9 + hz(i + 5)) * q * 1.5 + hz(i + 6) * 1.0); o.rotation_euler = (t * 6 * hz(i), t * 7 * hz(i + 2), i)
        w = io(u / 1.5); S.cam(mix((.3, -4.9, 1.9), (0, -4.3, 1.75), w), (0, -.1, 1.2), 0, 48, net=(0, -.25, 1.4), f=2.6)
    return f

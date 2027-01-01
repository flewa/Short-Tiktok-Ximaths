# Décors et personnages antiques communs aux films « cinéma » (Hippase, Archimède) : colonnes, torches, barque, tempête, débris, temple, soldats, tombe
from cine import *
OR, ROSE, CYAN = "#ffa51e", "#ff3f6e", "#39d5ff"
si = math.sin
def forme(o): d = o.data; d.materials[0].cycles.emission_sampling = "NONE"; bpy.data.objects.remove(o); return d # ne garder que la forme, pour la semer
def or_(S, lum=.9): return S.mat(OR, .22, 1., lum=lum, varie=.05, use=.1)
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

def temple(S, couchant=True):
    S.ciel("#ffa552", "#35508c", "#3a2c28", 1., nuages=.85, ncol="#ffd9ac", nombre="#a0627a", soleil=(.25, .95, .2), seuil=.46); S.brume("#ffb46a", .016, .12, .75); S.soleil((-.3, -.95, -.26), 5.5, "#ffb45e", 1.2); S.zone((-3, -5, 4), (0, 0, 1.2), 260, "#9fb8ff", 4); S.zone((2.5, -4, 2.5), (0, 0, 1.2), 90, "#ffd9b0", 2); dallage(S, 24, 30, .25, 4)
def nuit(S, brume=.03): S.ciel("#2c3a6a", "#070a20", "#0a0a14", .5, etoiles=1.2, nuages=.5, ncol="#4a5a8c", nombre="#10142a", seuil=.52); S.brume("#1c2448", brume, .3, .5); S.soleil((.5, .5, -.8), .5, "#8fa8ff", 2); S.zone((-3, 4, 4), (0, 0, .8), 240, "#6f8cff", 3)
# ---------- Romains et Archimède ----------
def crane_nu(S, A, col="#e6e2da"): # couronne de boucles autour d'un crâne chauve
    po = S.mat(col, .5, relief=.6, grain=30, velours=.3); b = S.boule(.07, po, n=12); me = b.data; bpy.data.objects.remove(b); P, E = [], []
    for k in range(120):
        a = lerp(-2.0, 2.0, hz(k + .7)) + PI; z = lerp(-.24, .1, hz(k * 3 + 2)); r = math.sqrt(A.R ** 2 - z * z) + .01; P.append((r * math.sin(a), -r * math.cos(a), z)); E.append(.5 + .35 * hz(k + 4))
    S.bloc(P, me, E, A.h)
def archimede(S, **k): A = Perso(S, robe="#efe7d4", cheveux="#e6e2da", drape="#1f7d86", iris="#3c7ea8", coiffe="rien", **k); crane_nu(S, A); return A
def glaive(S, pere=None): # origine à la poignée, lame vers le haut
    p = S.obj(None, pere=pere); ac = S.mat("#dfe6ee", .16, 1., use=.25); o = S.mat(OR, .25, 1.); S.decoupe([(-.06, .08), (.06, .08), (.05, .5), (.062, .72), (0, .92), (-.062, .72), (-.05, .5)], .03, ac, pere=p, biseau=.008); S.boite((.22, .07, .05), o, .015, (0, 0, .05), pere=p); S.obj(S._capsule(V(0, 0, -.13), V(0, 0, .05), .03, S.mat("#5a2f1a", .7, relief=.4, grain=40)), pere=p); S.boule(.05, o, (0, 0, -.16), pere=p, n=16); return p
def scutum(S, pere=None): # bouclier romain bombé
    p = S.obj(None, pere=pere); N, M = 16, 12; f = lambda u, v: (.3 * math.sin(u * 1.1) / math.sin(1.1), .16 * (1 - math.cos(u * 1.1)) / (1 - math.cos(1.1)), v * .46); r = S.mat("#a8201c", .45, relief=.1, grain=40, vernis=.3, use=.2); P = [f(i / N * 2 - 1, j / M * 2 - 1) for j in range(M + 1) for i in range(N + 1)]; q = S.obj(S.maille(P, [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(M) for i in range(N)], r), pere=p); q.modifiers.new("e", "SOLIDIFY").thickness = .035; o = S.mat(OR, .25, 1., use=.2); S.tube([V(f(a, b)) + V(0, -.01, 0) for a, b in ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1))], .018, o, pere=p); S.boule(.09, o, (0, -.01, 0), (1, .6, 1), p, 24)
    for a in (-1, 1): S.decoupe([(.0, .0), (.11 * a, .17), (.05 * a, .17), (.13 * a, .36), (-.01 * a, .19), (.05 * a, .19)], .015, o, (0, -.02, .05), pere=p); S.decoupe([(.0, .0), (.11 * a, -.17), (.05 * a, -.17), (.13 * a, -.36), (-.01 * a, -.19), (.05 * a, -.19)], .015, o, (0, -.02, -.05), pere=p)
    return p
def soldat(S, k=0, chef=False, arme=True, bouclier=False, ech=1.): # légionnaire ; chef : général, cuirasse dorée et panache blanc
    A = Perso(S, robe="#9c231d" if not chef else "#7a1420", peau=("#d98f62", "#c47a50", "#e0a078")[k % 3], cheveux="#2a1a12", iris=("#5a3a1e", "#4a6a4a", "#5a7a9a")[k % 3], barbe=False, drape="", coiffe="rien", ech=ech); m = S.mat("#c98a3a" if not chef else OR, .24, 1., relief=.05, grain=8, use=.3, varie=.08); ac = S.mat("#aab2bd" if not chef else OR, .28, 1., use=.35, relief=.04, grain=8); pl = S.mat("#d8201a" if not chef else "#f6f2ea", .8, relief=.9, grain=60, velours=.5); R = A.R
    S.boule(R + .045, ac, (0, .02, .02), (1.02, 1.02, 1.0), A.h, 64, fn=lambda p: p if p.y > -.14 - .5 * max(0, p.z - .16) else V(p.x * .93, max(p.y, -.12), p.z)); pts = [(.445 * math.cos(a), .445 * math.sin(a)) for a in [lerp(.25, 2.75, i / 18) for i in range(19)]] + [((.64 + .02 * (i % 2)) * math.cos(a), (.64 + .02 * (i % 2)) * math.sin(a)) for i, a in [(i, lerp(2.85, .15, i / 36)) for i in range(37)]]; S.decoupe(pts, .1, pl, (0, .02, .0), (0, 0, PI / 2), A.h, .02); S.tube([_ for _ in [V(.0, -.44 * math.cos(a) + .02, .445 * math.sin(a) + .01) for a in [lerp(.3, 2.8, i / 10) for i in range(11)]]], .03, m, pere=A.h)
    S.tube([(R * 1.13 * math.sin(a), .02 - R * 1.1 * math.cos(a), .2 + .03 * math.cos(a)) for a in [lerp(-1.5, 1.5, i / 12) for i in range(13)]], .026, m, pere=A.h)
    for s in (-1, 1): S.boite((.05, .16, .26), ac, .02, (s * .36, -.1, -.3), (0, s * .18, 0), A.h)
    S.tour([(.285, .6), (.3, .62), (.325, .78), (.31, .9), (.22, .99), (.13, 1.04)], ac, 64, pere=A.o); S.tour([(.29, .585), (.32, .59), (.32, .655), (.29, .665)], m, 48, pere=A.o, ferme=False); cu = S.mat("#6a3a1e", .6, relief=.3, grain=40)
    for j in range(18): a = j / 18 * 2 * PI; S.boite((.085, .02, .26), cu, .008, (.345 * math.cos(a), .345 * math.sin(a), .34), (-.0, 0, a + PI / 2), A.o)
    for s in (-1, 1): S.boule(.13, m, (s * .25, 0, .93), (1, 1, .6), A.o, 24)
    if chef: N = 10; P = [((i / N - .5) * (.55 + .35 * j / N), .27 + .1 * j / N + .03 * math.sin(i * 1.9), .98 - .9 * j / N) for j in range(N + 1) for i in range(N + 1)]; S.obj(S.maille(P, [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)], S.mat("#a01828", .85, velours=.6, relief=.2, grain=60)), pere=A.o)
    A.glaive = glaive(S, A.o) if arme else None; A.bouclier = scutum(S, A.o) if bouclier else None; return A
def arme(A, rot=(0, 0, 0)): # à appeler après A.pose : met l'épée dans la main droite de l'image
    if A.glaive: A.glaive.location = A.mains[1].location; A.glaive.rotation_euler = rot
    if A.bouclier: A.bouclier.location = A.mains[0].location + V(0, -.1, 0)
def galere(S, ech=1., aigle=True): # navire romain, l'avant vers +x ; renvoie (racine, rames)
    p = S.obj(None, ech=ech); m = S.bois("#7a4526", "#3a2012", 1., .4, .3); c = coque(S, 0, 1, m, 4.2, .3); c.parent = p; c.scale = (1, .85, 1.1); o = S.mat(OR, .3, 1.); S.tube([(2.0, 0, .55), (2.35, 0, .5), (2.6, 0, .62)], .07, o, pere=p, rayons=[1, .9, .3]); S.tube([(-2.0, 0, .9), (-2.35, 0, 1.3), (-2.2, 0, 1.75), (-1.95, 0, 1.7)], .06, o, pere=p, rayons=[1, .8, .6, .4]); S.tube([(.1, 0, .2), (.1, 0, 2.75)], .05, m, pere=p); S.tube([(.1, -.95, 2.45), (.1, 0, 2.5), (.1, .95, 2.45)], .035, m, pere=p)
    t = S.mat("#b3221c", .85, relief=.25, grain=50, velours=.3, varie=.12); N = 14; P = [(.1 + .42 * math.sin(PI * i / N) * math.sin(PI * min(1, j / N * 1.05)), (i / N - .5) * 1.8, 2.43 - j / N * 1.35) for j in range(N + 1) for i in range(N + 1)]; S.obj(S.maille(P, [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)], t), pere=p)
    ra = []
    for s in (-1, 1):
        for k in range(7): r = S.obj(None, (-1.2 + k * .4, s * .5, .55), pere=p); S.obj(S._capsule(V(0, 0, 0), V(0, s * 1.0, -.62), .02, m, 8), pere=r); ra.append((r, s, k))
    for k in range(5): b = S.obj(None, (-1.1 + k * .5, 0, .7), pere=p)
    return p, ra
def rame(ra, t, v=3.2):
    for r, s, k in ra: a = t * v - k * .1; r.rotation_euler = (s * .18 * math.sin(a), 0, .35 * math.cos(a))
def rempart(S, x0=-8, x1=8, y=0, h=5., m=None): # muraille crénelée
    m = m or S.mat("#d9b98c", .85, relief=.9, grain=3.2, varie=.3); S.boite((x1 - x0, 1.2, h), m, .03, ((x0 + x1) / 2, y, 0)); n = int((x1 - x0) / .9); S.grappe([(x0 + .45 + k * .9, y - .45, h) for k in range(n)], forme(S.boite((.5, .3, .5), m, .03)), 1.); jo = S.mat("#8a6c4a", .9); me = forme(S.boite((.9, .02, .03), jo, 0)); P = [(x0 + .5 + i * 1.0 + (j % 2) * .5, y - .605, .35 + j * .42) for j in range(int(h / .42)) for i in range(int(x1 - x0))]; S.grappe(P, me, 1.); return m
def engrenage(S, r, m, dents=14, ep=.12):
    P = []
    for k in range(dents):
        for d, q in ((0, .88), (.25, .88), (.33, 1), (.67, 1), (.75, .88)): a = (k + d) / dents * 2 * PI; P.append((r * q * math.cos(a), r * q * math.sin(a)))
    p = S.obj(None); S.decoupe(P, ep, m, pere=p, biseau=.012); S.tour([(r * .25, -.1), (r * .25, .1)], S.mat("#6a4a2a", .5, 1.), 24, pere=p).rotation_euler = (PI / 2, 0, 0); so = S.mat("#3a2412", .7); [S.boite((r * 1.5, .02, r * .1), so, .01, (0, -ep / 2 - .012, -r * .05), (0, 0, 0), p).__setattr__("rotation_euler", (0, a, 0)) for a in (0, PI / 3, 2 * PI / 3)]; return p
def griffe(S, pere=None): # main de fer à trois doigts, suspendue
    p = S.obj(None, pere=pere); f = S.mat("#4a4a52", .4, 1., relief=.3, grain=14, use=.4); S.boule(.16, f, pere=p, n=24)
    for k in range(3): a = k / 3 * 2 * PI + .5; u = V(math.cos(a), math.sin(a), 0); S.tube([u * .05, u * .42 + V(0, 0, -.1), u * .5 + V(0, 0, -.5), u * .22 + V(0, 0, -.85)], .065, f, pere=p, rayons=[1.1, 1.2, 1, .25])
    return p
VERRE = lambda S: S.mat("#e8fbff", .03, verre=1., ior=1.07, vernis=.5)
def boule_cylindre(S, r=.3, pere=None, pos=(0, 0, 0), lum=.35): # la sphère dans son cylindre ; renvoie (racine, boule)
    p = S.obj(None, pos, pere=pere); b = S.boule(r * .985, or_(S, lum), (0, 0, r), pere=p, n=48); S.tour([(r * 1.02, 0), (r * 1.02, 2 * r)], VERRE(S), 64, pere=p, ferme=False); o = S.mat(OR, .25, 1., lum=.2); [S.obj(S._anneau(r * 1.03, r * .035, o), (0, 0, z), (PI / 2, 0, 0), pere=p) for z in (0, 2 * r)]; return p, b

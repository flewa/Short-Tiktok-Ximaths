# Décors 3D de la vidéo sur Abel. pN construit le plan N de film.js et renvoie anime(t, u) : t = temps du film, u = temps depuis le début du plan.
from relief import *
SANS = (16, 19)  # 16 reprend des images déjà calculées, 19 est le carton de fin

def piece(S, mur="mur_vert", sol="bois_roux", **q): S.mur(mur, **q); S.parquet(sol)
def lettre(S, w=.62): return S.objet(S.forme([(-w / 2, -.012, -w * .33), (w / 2, -.012, -w * .33), (w / 2, -.012, w * .33), (-w / 2, -.012, w * .33), (-w / 2, .012, -w * .33), (w / 2, .012, -w * .33), (w / 2, .012, w * .33), (-w / 2, .012, w * .33)], [(0, 1, 2, 3), (5, 4, 7, 6), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], [S.mat("#ffffff", "tex/lettre.png"), S.mat("#ffffff", "tex/lettre_dos.png"), S.mat("#efdfb4")], [0, 1, 2, 2, 2, 2], [[(0, 0), (1, 0), (1, 1), (0, 1)]] * 6, .012))
def volee(S, n, g=1, w=.42): return [S.objet(S.feuille(i % 7, w, w * 1.33)) for i in range(n)]

# ------------------------------------------------ 0. la chambre
def p0(S):
    S.lumiere(amb="#5a4ea8", ambf=.62); S.bougie((1.25, .2, 1.55), .95); piece(S, "mur_nuit", "bois_sombre"); S.tableau("fenetre_nuit", 1.15, 1.56, -1.35, 1.93, 2.15); S.tableau("tableau_mer", .8, .66, 1.45, 1.93, 2.35)
    S.objet(S.decoupe([(-1.02, 0), (1.02, 0), (1.02, 1.75), (.7, 2.05), (.3, 2.2), (-.3, 2.2), (-.7, 2.05), (-1.02, 1.75)], .12, "#8a4a20", "#5b2a10"), (0, 1.15, 0)); S.objet(S.decoupe([(-.8, 1.0), (.8, 1.0), (.8, 1.65), (.55, 1.88), (-.55, 1.88), (-.8, 1.65)], .04, "#a55e2c"), (0, 1.07, 0))
    S.objet(S.boite((1.9, 2.5, .5), "#7a3a1c"), (0, -.15, 0)); S.objet(S.boite((1.8, 2.3, .16), "#f0ecff"), (0, -.1, .5)); S.objet(S.decoupe([(-.72, 0), (.72, 0), (.8, .2), (.76, .75), (.6, .86), (-.6, .86), (-.76, .75), (-.8, .2)], .16, "#f0ecff", "#cfc8f0"), (0, 1.0, .72))
    n = 9; P, F, U = [], [], []
    for j in range(n + 1): 
        y = lerp(.52, -1.45, j / n)
        for i in range(n + 1): x = lerp(-1.02, 1.02, i / n); e = abs(x) > .95; P.append((x, y, .2 if e else .88 + .05 * math.sin(i * 1.9 + j * .7) - .015 * j))
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; F.append((a + n + 1, a + n + 2, a + 1, a)); U.append([(i / n, j / n), ((i + 1) / n, j / n), ((i + 1) / n, (j + 1) / n), (i / n, (j + 1) / n)])
    S.objet(S.forme(P, F, [S.mat("#ffffff", "tex/couverture.png")], None, U, .012, lisse=True)); S.objet(S.boite((2.02, .26, .06), "#f4f0ff"), (0, .5, .9))
    S.objet(S.boite((.62, .55, .95), tex="tex/bois_roux.png", rep=1.4), (1.42, .45, 0)); fl = S.chandelle(1.42, .4, .95); S.pile(1.22, .5, .95, 2, 4, .34); h = S.carte(2.2, 2.2, "tex/mousse.png", (1.42, .36, 1.42), seul=True, col="#ff9a3a", opac=.35)
    a = S.acteur("abel", (0, .6, 1.62)); L = lettre(S, .7); hl = S.carte(1.7, 1.7, "tex/mousse.png", (0, 0, -9), seul=True, col="#ffdf9a", opac=.13); po = S.flocons(26, ((-1.8, 1.8), (.95, 1.8), (.8, 3.2)), .07, "#ffe2a0", .012)
    def anime(t, u):
        K = S.K; po(t); fl.scale = (1, 1, 1 + .1 * math.sin(t * 13)); h.scale = (1 + .05 * math.sin(t * 9),) * 3
        if t < K["attend"]:
            k = sort(u / .75); p = mix((.9, -5.6, 3.1), (.12, -1.35, 1.72), k) + V(0, .28 * u, 0); L.location = (0, 0, -9); a.pose(penche=.02 * math.sin(t * 4)); S.cam(p, mix((0, .7, 1.2), (.02, .74, 1.42), k), .16 * (1 - k) - .02)
        else:
            v = t - K["attend"]; e = sort(v / .7); f = entre(seg(t, S.b - .34, S.b)); q = mix((-2.3, 1.5, 2.7), (.42, .1, 2.42), e) + V(0, 0, .05 * math.sin(v * 5)); c = mix((-.8, -2.3, 1.2), (-.25, -1.75, 1.45), v / 1.3); L.location = q.lerp(c + V(.12, .52, .2), f); L.rotation_euler = (.15 * math.sin(v * 4), .12 * math.sin(v * 3), 5.5 * PI * (1 - e) + .3 * math.sin(v * 2.5) * (1 - f)); hl.location = L.location + V(0, .05, 0); hl.scale = (e * (1 - f) + .001,) * 3
            a.pose(z=1.62 + .05 * e, large=1 - .02 * e, haut=1 + .03 * e, penche=-.05 * e); w = t - K["changer"]
            if w < 0: S.cam(c, mix((0, .5, 1.75), (.2, .5, 1.98), e), -.1 + .05 * v)
            else: k = sort(w / 1.0); S.cam(mix((1.0, -1.75, 1.35), (.3, -1.6, 1.5), k), mix((.2, .4, 1.88), (.22, .3, 1.92), k), .16 - .2 * k)
    return anime

# ------------------------------------------------ 1. le village
def maison(S, x, y, w, h, tex, rz=0, g=1):
    p = S.objet(None, (x, y, 0), (0, 0, rz)); L = [S.objet(S.boite((w, 1.4, h), "#7a2420", face=f"tex/{tex}.png", trait=.022))]
    for s, col, e, dz in ((1, "#4a2a5c", 0, 0), (1.0, "#f6f5ff", 1, .06)): L.append(S.objet(S.decoupe([(-w / 2 - .18, 0), (-w / 2 - .02, -.04 if not e else .02), (0, .78), (w / 2 + .02, -.04 if not e else .02), (w / 2 + .18, 0), (.08, 1.0), (-.08, 1.0)], 1.65, col), (0, 0, h + dz)))
    L.append(S.objet(S.decoupe([(-w / 2, 0), (w / 2, 0), (0, .8)], 1.38, "#8a2a24" if "rouge" in tex else "#b8781c"), (0, 0, h))); L.append(S.objet(S.boite((.26, .26, .6), "#8d6a7a"), (w * .25, .2, h + .5))); L.append(S.objet(S.boite((.32, .32, .1), "#ffffff"), (w * .25, .2, h + 1.1)))
    for o in L: o.parent = p
def p1(S):
    S.lumiere((-.7, .55, -.75), .62, "#fff2d8", "#8f9ae0", .66); S.brume("#cfe4f5", 9, 26, .75); S.ciel("jour", 60, 34, 34, -4); S.objet(S.plaque(26, 11, "tex/monts.png", alpha=True), (0, 24, 4.2)); S.objet(S.sol(60, 60, None, "#f2f3ff"))
    for x, y, w, h, tx, rz in ((-3.4, 4.2, 2.6, 1.9, "bardage_rouge", .35), (-.6, 6.2, 2.2, 1.6, "bardage_ocre", .05), (2.5, 4.6, 2.6, 2.0, "bardage_rouge", -.3), (5.4, 7.5, 2.4, 1.8, "bardage_vert", -.2), (-6.2, 8, 2.4, 1.8, "bardage_vert", .2)): maison(S, x, y, w, h, tx, rz)
    for x, y, h in ((-1.9, 7.6, 2.6), (1.0, 8.4, 3), (4.3, 3.2, 2.2), (-5, 3.6, 2.3), (.3, 10, 3.2)): S.sapin(x, y, h)
    for i in range(7): S.objet(S.boule(.5 + .5 * hz(i), "#fbfbff", 14, .02), ((hz(i + 3) - .5) * 9, 2.6 + 2 * hz(i + 8), -.32), ech=(1.6, 1, .6))
    A, C = S.acteur("abel", (-.42, 0, 1.75)), S.acteur("christine", (.62, .06, 1.6), .93); nei = S.flocons(150, ((-5, 5), (-2.5, 9), (0, 5)), .6)
    co = [(0, -.52), (-.62, .08), (-.64, .34), (-.46, .52), (-.2, .5), (0, .28)]; D = [(-x, z) for x, z in co[::-1][1:-1]]; g = S.objet(S.decoupe(co + [(-.07, .1), (.07, -.05), (-.06, -.2)], .16, "#e23b32", "#a81f2a", .02)); d = S.objet(S.decoupe([(0, .28)] + D + [(0, -.52), (-.06, -.2), (.07, -.05), (-.07, .1)], .16, "#e23b32", "#a81f2a", .02))
    E = S.objet(S.decoupe(co + D, .17, "#e23b32", "#a81f2a", .02)); mo = [S.objet(S.tour([(.085, 0), (.085, .025)], "#ffcf4a", 12, .009, .006)) for _ in range(5)]
    def anime(t, u):
        K = S.K; nei(t, .4); k = sort(u / .45); A.pose(z=lerp(.4, 1.75, rebond(u / .4)), x=lerp(-.42, -.42, k), large=1 + .16 * choc(t, S.a + .3), haut=1 - .16 * choc(t, S.a + .3)); v = t - K["fiance"]; s = t - K["sans"]; m = t - K["mariage"]; fu = entre(cl((m - .1) / .6))
        if t < K["fiance"] - .1: A.pose(x=0, z=lerp(.2, 1.75, rebond(u / .4))); 
        C.pose(x=lerp(3.2, .62, sort((v + .12) / .35)) + fu * 1.6, large=1 + .12 * choc(t, K["fiance"] + .1), haut=1 - .12 * choc(t, K["fiance"] + .1), penche=-.12 * (1 - sort((v + .1) / .4)) + .1 * fu)
        sr = 1 if s < 0 else 1 + .1 * abs(choc(t, K["sans"], .3)); b = sr * rebond(v / .35) * (1 + .09 * math.sin(t * 15)); br = cl((m + .05) / .75); q = br * br
        for o, sg in ((g, -1), (d, 1)): o.location = (.1 + sg * (.02 + q * .75), .0, 2.62 - q * 2.2 + .25 * math.sin(br * PI)); o.rotation_euler.y = sg * q * 2.1; o.scale = (.68 * b + .0001,) * 3
        E.location = (.1, 0, 2.62); E.rotation_euler.y = .08 * math.sin(t * 6); E.scale = ((.68 * b if t < K["fauche"] + .25 else 0) + .0001,) * 3
        if t < K["sans"] - .03: g.location = d.location = (0, 0, -9)
        for i, o in enumerate(mo): f = t - K["fauche"] - i * .05; o.location = (-.42 + (-1 if i % 2 else 1) * (.5 + .25 * f), -.1 - .3 * f, max(.03, 1.0 + 1.2 * f - 4.2 * f * f)) if f > 0 else (0, 0, -5); o.rotation_euler = (f * 11, f * 7, 0)
        if K["age"] < t < K["fiance"] - .1: q = t - K["age"]; S.cam((.95 - .9 * q, -1.55, 1.95), (.02, 0, 1.62), .1 - .1 * q)
        elif t < K["fiance"] - .1: S.cam(mix((-.7, -1.7, .35), (.4, -2.9, 1.0), k), mix((0, 0, 1.2), (0, 0, 1.42), k), -.14 * (1 - k) + .04)
        elif t < K["fauche"] - .04: S.cam(mix((.9, -2.9, 1.2), (.35, -3.5, 1.35), sort(v / .5)), (.1, 0, 1.55), .03)
        elif t < K["sans"] - .03: f = t - K["fauche"]; S.cam(mix((-.5, -2.6, 1.3), (-.46, -1.9, 1.35), sort(f / .25)), (-.42, 0, 1.15), .05); S.secoue(.1 * abs(choc(t, K["fauche"], .25)))
        else: S.cam(mix((-.9, -3.0, .5), (.5, -3.7, .75), io(cl(s / 1.35))), (.14, 0, 1.6), .13 - .05 * s); S.secoue(.14 * abs(choc(t, K["mariage"], .3)))
    return anime

# ------------------------------------------------ 2. la nuit, à la chandelle
def bureau_abel(S):
    piece(S, "mur_violet", "bois_sombre"); S.tableau("fenetre_nuit", 1.1, 1.5, -1.45, 1.93, 2.2); S.etagere(1.35, 1.8, 2.0, 8, 3); S.etagere(1.35, 1.8, 2.75, 7, 9); S.table(3.0, 1.0, .78, 0); S.pile(-1.12, .1, .78, 7, 2, .5); S.pile(1.28, .22, .78, 4, 8, .42); S.encrier(.62, -.12, .78); return S.chandelle(.98, -.05, .78, .36)
def p2(S):
    S.lumiere(amb="#5a4ea8", ambf=.6); S.bougie((.98, -.35, 1.75), .95); fl = bureau_abel(S); h = S.carte(2.4, 2.4, "tex/mousse.png", (.98, -.1, 1.25), seul=True, col="#ff9a3a", opac=.35); A = S.acteur("abel", (0, .62, 1.72)); f0 = S.objet(S.feuille(1, .5, .62), (0, -.12, .79)); V0 = volee(S, 16); T = S.texte("250", .82, "#ffd23d", ep=.14, bord=.035); T2 = S.texte("ANS", .42, "#ffffff", ep=.1, bord=.028)
    def anime(t, u):
        K = S.K; fl.scale = (1, 1, 1 + .1 * math.sin(t * 13)); q = t - K["probleme"]; g = t - K["ans"]; A.pose(large=1 + .1 * choc(t, K["probleme"]), haut=1 - .1 * choc(t, K["probleme"]))
        if q > 0: A.saut(t, K["probleme"], .22, .35)
        for i, o in enumerate(V0): # les feuilles s'envolent en spirale
            if q < 0: o.location = (0, 0, -5); continue
            a = i * .9 + q * (2.2 + hz(i)); r = .75 + .6 * hz(i + 4); o.location = (math.cos(a) * r * 1.25, 1.22 + math.sin(a) * r * .42, .95 + sort(q / 1.6) * (.4 + 1.9 * hz(i + 9))); o.rotation_euler = (a * 1.3, a * .8, a)
        k = sort(g / .22); T.scale = T2.scale = ((lerp(3.2, 1, k) if g > 0 else 0.0001),) * 3; T.location = (0, -.55 - 1.0 * (1 - k), 1.02); T2.location = (0, -.6 - 1.0 * (1 - k), .6)
        if q < 0: a = lerp(-1.25, -.35, sort(u / .9)) + .08 * u; S.cam((math.sin(a) * 2.6, .4 - math.cos(a) * 2.6, 1.95 - .25 * u), (.02, .4, 1.3), -.07)
        elif g < -.02: a = lerp(-.5, .5, io(cl(q / 1.0))); S.cam((math.sin(a) * 2.9, .4 - math.cos(a) * 2.9, 1.15 + .3 * q), (0, .4, 1.5), .08 - .1 * q)
        else: S.cam((.12, -2.55 - .25 * sort(g / .3) + .1 * g, 1.45), (0, .3, 1.32), 0); S.secoue(.16 * abs(choc(t, K["ans"] + .12, .3)))
    return anime

# ------------------------------------------------ 3. le tableau noir
def p3(S):
    S.lumiere((-.45, .8, -.7), .55, "#fff0d0", "#8a86d8", .68); piece(S, "mur_vert", "bois_roux"); S.objet(S.boite((3.4, .1, 2.24), "#8a4a1c", trait=.02), (0, 1.86, .72)); S.ecran("ardoise", 3.2, 2.05, (0, 1.79, 1.84), alpha=False); S.objet(S.boite((3.3, .16, .06), "#a35e26"), (0, 1.76, .72)); [S.objet(S.boite((.14, .04, .04), c), (x, 1.72, .78)) for x, c in ((-1.1, "#fff"), (-.8, "#ffd23d"), (.9, "#ff8a7a"))]
    c5 = S.texte("5", 1.25, "#ffd23d", ep=.16, bord=.04); X = S.objet(S.decoupe([(-.75, -.55), (-.55, -.75), (0, -.2), (.55, -.75), (.75, -.55), (.2, 0), (.75, .55), (.55, .75), (0, .2), (-.55, .75), (-.75, .55), (-.2, 0)], .2, "#ff4a3a", "#a81f2a", .025)); po = [S.carte(.5, .5, "tex/mousse.png", (0, 0, -5), seul=True, opac=.6) for _ in range(8)]
    def anime(t, u):
        K = S.K; L = {2: (-.62, 2.5), 3: (-.62, 2.1), 4: (-.62, 1.7)}; n = 4 if t > K["d4"] - .1 else 3 if t > K["d3"] - .1 else 2; c = V(-.62, 0, 2.48)
        for q, z in (("d3", 2.08), ("d4", 1.68)): c = c.lerp(V(-.62, 0, z), sort((t - K[q] + .1) / .22))
        w = io(cl((t - K["d4"] - .35) / .45)); d = t - K["d5"]; g = t - K["pas"] - .1
        k = sort((d + .1) / .3); c5.scale = ((lerp(.2, 1, rebond((d + .1) / .35)) if d > -.1 else .0001),) * 3; c5.location = (.86, lerp(1.7, 1.35, k), 1.98); c5.rotation_euler.z = .12 * math.sin(t * 5) + 4 * (1 - k)
        x = sort(g / .16); X.scale = ((lerp(4, .84, x) if g > 0 else .0001),) * 3; X.location = (.8, lerp(-1.2, 1.05, x), 1.98); X.rotation_euler.y = .5 * (1 - x) + .08
        for i, o in enumerate(po): r = sort((g - .14) / .7); o.location = (.8 + math.cos(i * .785) * 1.1 * r, 1.0, 1.98 + math.sin(i * .785) * .9 * r) if g > .14 else (0, 0, -5); o.scale = (1.4 * (1 - cl((g - .14) / .8)) + .01,) * 3
        if d < -.12: S.cam(mix((c.x + .16, -.72 + .12 * u, c.z - .3), (-.35, -1.75, 1.7), w), mix((c.x + .06, 1.8, c.z - .22), (-.35, 1.8, 1.6), w), .06 * math.sin(u * 5) * (1 - w))
        elif g < 0: S.cam(mix((.3, -1.3, 1.6), (.72, -.62 + .12 * d, 1.62), k), mix((.2, 1.8, 1.7), (.86, 1.5, 1.7), k), -.1 + .06 * d)
        else: S.cam(mix((.75, -.6, 1.4), (.1, -2.75, 1.45), sort(g / .3)), (.05, 1.6, 1.4), .05); S.secoue(.2 * abs(choc(t, K["pas"] + .22, .35)))
    return anime

# ------------------------------------------------ 4 et 5. Gauss
def paquet(S, w=.66): return S.objet(S.boite((w, w * .7, .09), "#fbf1d8", dessus="tex/paquet.png", trait=.012))
def chez_gauss(S):
    S.lumiere((.6, .7, -.75), .62, "#ffe2b0", "#8a5a9a", .62); piece(S, "mur_rouge", "bois_roux"); S.tableau("fenetre_jour", 1.05, 1.42, 0, 1.93, 2.45); S.etagere(-1.55, 1.8, 1.95, 9, 1); S.etagere(1.55, 1.8, 1.95, 9, 5); S.etagere(-1.55, 1.8, 2.7, 8, 12); S.etagere(1.55, 1.8, 2.7, 8, 15); S.table(3.4, 1.15, .78, 0); S.pile(-1.3, .15, .78, 9, 3, .5); S.encrier(-.72, -.1, .78); S.tasse(-.98, -.35, .78)
def p4(S):
    chez_gauss(S); S.pile(1.25, .15, .78, 6, 6, .55); G = S.acteur("gauss", (0, .68, 1.72)); P = paquet(S); po = [S.carte(.45, .45, "tex/mousse.png", (0, 0, -5), seul=True, col="#ffe9c8", opac=.6) for _ in range(8)]; V0 = volee(S, 8, w=.34)
    def anime(t, u):
        K = S.K; b = K["arrive"] + .12; k = cl(u / (b - S.a)); g = t - b; c = t - K["crier"]
        p = mix((3.2, -3.2, 2.9), (0, -.18, .8), k) + V(-1.1 * math.sin(k * PI), 0, .75 * math.sin(k * PI)); P.location = p; P.rotation_euler = ((1 - k) * 5, (1 - k) * 3, lerp(4, .1, k)) if g < 0 else (0, 0, .1)
        for i, o in enumerate(po): r = sort(g / .6); o.location = (math.cos(i * .785) * .9 * r, -.2 + math.sin(i * .785) * .35 * r, .86 + .12 * r) if g > 0 else (0, 0, -5); o.scale = (1.2 * (1 - cl(g / .7)) + .01,) * 3
        for i, o in enumerate(V0): r = cl(g / 1.4); o.location = ((hz(i) - .5) * 2.6 * sort(g / .7), -.2 - .6 * hz(i + 3), .8 + 3.2 * r * (1 - r) * (1 + hz(i + 5))) if g > 0 and c < -.03 else (0, 0, -5); o.rotation_euler = (g * 5 + i, g * 3, i)
        G.pose(large=1 + .1 * choc(t, b), haut=1 - .1 * choc(t, b)); c > 0 and G.saut(t, K["crier"], .2, .3)
        if g < 0: S.cam(p + V(.35 + .8 * (1 - k), -1.15 - .35 * k, .32 + .25 * k), mix(p, (0, .5, 1.35), k), .35 * (1 - k))
        elif c < -.03: S.cam(mix((.1, -1.65, 1.6), (-.35, -1.9, 1.35), sort(g / .5)), (0, .5, 1.32), -.04); S.secoue(.16 * abs(choc(t, b, .3)))
        else: S.cam(mix((-.3, -2.2, 1.2), (.0, -1.05, 1.5), sort(c / .22)) + V(0, .1 * c, 0), (0, .68, 1.5), .07 * math.sin(c * 14) * (1 - cl(c)), fov=lerp(58, 66, sort(c / .3)))
    return anime
def p5(S):
    chez_gauss(S); L, z = S.pile(.95, -.05, .78, 5, 21, .62); G = S.acteur("gauss", (-.35, .68, 1.72)); P = paquet(S, .62); B = [S.livre(.72, .5, .15, c, 40 + i) for i, c in enumerate(("#1f5f9a", "#b3312a", "#1f8a5a", "#6b3aa0"))]; W = S.objet(S.plaque(.36, .27, "tex/toile.png"), (.62, -.31, z + .0)); po = S.flocons(40, ((.2, 1.7), (-.9, .3), (.8, 2.2)), .25, "#ffe9c8", .013)
    def anime(t, u):
        K = S.K; po(t); a, o0 = K["non"] + .12, K["ouvre"]; k = cl((t - S.a) / (a - S.a)); P.location = mix((-.1, -.35, 1.5), (.95, -.05, z), k) + V(0, 0, .3 * math.sin(k * PI)); P.rotation_euler = (0, 2 * PI * (1 - k), .12); zz = z + .1
        for i, b in enumerate(B): f = o0 + .12 + i * .2; q = cl(1 - (f - t) / .2); b.location = (.95 + (hz(i) - .5) * .1, -.05, lerp(zz + 2.4, zz, q * q)) if q > 0 else (0, 0, -5); b.rotation_euler = (0, .3 * (1 - q), (hz(i + 5) - .5) * .6); zz += .15
        W.location.z = z + .02; W.scale = (seg(t, S.b - .55, S.b - .2) + .001,) * 3; s = max(abs(choc(t, a, .25)), *[abs(choc(t, o0 + .12 + i * .2, .2)) for i in range(4)]); v = t - o0
        if v < 0: S.cam(mix((.5, -2.0, 1.75), (.45, -2.1, 1.65), sort(u / .3)), (.38, .1, 1.38), -.07)
        else: S.cam(mix((1.5, -2.0, 1.1), (.75, -2.75, 1.55), io(cl(v / 1.0))), mix((.55, .0, 1.35), (.36, .2, 1.42), io(cl(v / 1.0))), .1 - .06 * v)
        S.secoue(.13 * s)
    return anime

# ------------------------------------------------ 6. Paris
def p6(S):
    S.lumiere((.75, -.35, -.55), .7, "#ffd9a0", "#9a6ac0", .7); S.brume("#f59a78", 7, 30, .8); S.ciel("couchant", 60, 36, 34, -5); S.objet(S.plaque(13, 13.5, "tex/institut.png", alpha=True, bas=True), (0, 24, -.5)); S.objet(S.sol(5.4, 60, "tex/paves.png", rep=(2.7, 30)), (0, 12, 0))
    for c in (-1, 1):
        S.objet(S.boite((.7, 60, .14), "#d8b0a0"), (c * 2.6, 12, 0))
        for i in range(7): y = -3.2 + i * 3.1; h = 4.6 + 1.2 * hz(i * 3 + c); q = S.objet(S.boite((3.0, 1.9, h), "#c99a6a", face=f"tex/facade{1 + int(hz(i * 7 + c * 3) * 3)}.png", trait=.03), (c * 4.05, y, 0), (0, 0, -c * PI / 2)); S.objet(S.decoupe([(-1.6, 0), (1.6, 0), (1.25, .95), (-1.25, .95)], 2.1, "#4a4f9a", None, .03), (c * 4.05, y, h), (0, 0, -c * PI / 2)); S.objet(S.boite((.3, .3, .7), "#c4704a"), (c * 3.9, y + .5, h + .8))
        for i in range(5): y = -1 + i * 4; S.objet(S.tour([(.1, 0), (.06, .2), (.04, 2.1), (.1, 2.15)], "#2b2a5a", 8), (c * 2.35, y, .12)); S.objet(S.tour([(.08, 0), (.16, .3), (.02, .45)], "#ffe08a", 6, .012, .01), (c * 2.35, y, 2.27))
    A = S.acteur("abel", (0, 0, 1.75)); N = 17; R = []
    for i in range(N): o = S.liasse(.62, .4, .085, 50 + i, "tex/memoire.png") if i % 3 else S.livre(.64, .42, .09, S.LIV[i % 7], i); o["g"] = i; R.append(o)
    vol = volee(S, 12, w=.3)
    def anime(t, u):
        K = S.K; y = 13 - 3.1 * u; e = t - K["enorme"]; A.p.y = y; b = abs(math.sin(t * 11)) * .06; A.pose(z=1.75 + b, penche=.03 * math.sin(t * 11)); n = 4 + (N - 4) * sort((e + .1) / .35)
        for i, o in enumerate(R): q = cl(n - i); s = math.sin(t * 5.5) * .012 * i * (1 if e > 0 else .3); o.location = (s, y - .28, .86 + b + i * .088 + (1 - q) * 1.6) if q > 0 else (0, 0, -9); o.rotation_euler.z = (hz(i) - .5) * .25
        for i, o in enumerate(vol): o.location = ((hz(i) - .5) * 3, y - 1.5 + 3 * hz(i + 4), (.6 + 2.6 * hz(i + 8) + .3 * math.sin(t * 3 + i))) if e > -.05 else (0, 0, -9); o.rotation_euler = (t * 3 + i, t * 2 + i, i)
        if t < K["paris"] - .06: k = sort(u / 1.1); S.cam(mix((1.9, y - 6.5, 4.6), (.75, y - 3.6, 1.0), k), mix((0, y + 2, 2.4), (0, y, 1.45), k), .12 * (1 - k))
        elif e < -.06: v = t - K["paris"]; S.cam((-1.15 + .5 * v, y - 2.9, .55), (.05, y, 1.62), -.12)
        else: S.cam(mix((.5, y - 1.9, .9), (.35, y - 3.5, .5), sort((e + .06) / .4)), (0, y, 1.78), .1 - .1 * e)
    return anime

# ------------------------------------------------ 7 et 8. Cauchy
def chez_cauchy(S):
    S.lumiere((-.6, .75, -.7), .66, "#fff0c8", "#6a6ab0", .62); piece(S, "mur_vert", "bois_roux"); S.tableau("tableau_mer", .95, .78, -1.5, 1.93, 2.3); S.tableau("portrait_vieux", .8, .9, 1.5, 1.93, 2.35); S.table(3.4, 1.1, .78, 0)
def p7(S):
    chez_cauchy(S); C = S.acteur("cauchy", (0, .66, 1.72))
    for i, (x, y, n) in enumerate(((-.95, -1.15, 24), (.95, -1.45, 26), (-1.35, -2.3, 22), (1.35, -2.6, 25), (-1.2, .1, 10), (1.2, .05, 12))): S.pile(x, y, .78 if y > -.5 else 0, n, 60 + i * 5, .62)
    M = S.objet(None, (0, -.18, .78)); [setattr(S.liasse(.62, .8, .07, 70 + i, "tex/memoire.png"), "parent", M) or None for i in range(3)]
    for i, o in enumerate(M.children): o.location.z = i * .06
    ha = S.carte(2.6, 2.6, "tex/mousse.png", (0, .5, 1.0), seul=True, col="#ffe9a0", opac=.2); ray = [S.objet(S.plaque(.22, 2.6, None, "#ffe9a0", seul=True, bas=True, opac=.13), (0, .62, .85), (0, a, 0)) for a in (-1.2, -.75, -.3, .15, .6, 1.05)]
    def anime(t, u):
        K = S.K; e = t - K["oeil"]; k = sort((e + .05) / .3); ha.scale = (k + .001,) * 3
        for i, r in enumerate(ray): r.scale = (1, 1, k + .001); r.rotation_euler.y = (-1.2 + i * .45) + .12 * math.sin(t * 2)
        C.pose(); e > -.05 and C.saut(t, K["oeil"] - .05, .16, .28)
        if e < -.05: v = cl(u / (K["oeil"] - S.a)); q = 1 - (1 - v) ** 2.2; S.cam(mix((.1, -4.9, 1.15), (.05, -1.75, 1.6), q), (0, .6, 1.52), .1 * (1 - q))
        else: S.cam(mix((.05, -1.7, 1.55), (0, -1.05, 1.3), k), (0, .6, 1.52), -.05 + .08 * e, fov=lerp(58, 66, k))
    return anime
def p8(S):
    chez_cauchy(S); C = S.acteur("cauchy", (-.15, .66, 1.72)); M = S.objet(S.boite((.6, .8, .12), "#efe0b8", dessus="tex/memoire.png", trait=.012)); V0 = volee(S, 46, w=.62); V1 = volee(S, 14, w=.36); S.objet(S.sol(9, 9, "tex/bois_sombre.png", rep=(3, 3)), (0, -20, 0)); S.pile(-1.2, .1, .78, 8, 61, .6); S.pile(1.25, .1, .78, 11, 66, .6); M2 = S.objet(S.boite((.95, 1.27, .1), "#efe0b8", dessus="tex/memoire.png", trait=.016), (0, -20, 0), (0, 0, .1))
    def anime(t, u):
        K = S.K; d = t - K["disparait"] + .2
        if d < 0:
            k = cl((u - .12) / .62); f = entre(k); M.location = mix((.4, .3, 1.75), (.45, -2.05, 1.72), k) + V(.55 * math.sin(k * PI), 0, .75 * math.sin(k * PI)); M.rotation_euler = (1.2 + k * 7, k * 3, .4)
            for i, o in enumerate(V1): q = cl((u - .16) / .9); o.location = (.4 + (hz(i) - .5) * 2.4 * q, .2 - 1.4 * hz(i + 2) * q, 1.7 + 1.6 * q * (1 - q) * 2 - q * hz(i + 5)); o.rotation_euler = (u * 6 + i, u * 4, i)
            S.cam((.3, -2.35 + .2 * u, 1.35), (.08, .5, 1.62), .06 - .1 * u)
        else: # avalanche de feuilles vue de dessus
            for i, o in enumerate(V0): a = -.05 + i * .0155; q = cl((d - a) / .2); g = 1 - (1 - q) ** 2; o.location = ((hz(i) - .5) * 1.7, -20 + (hz(i + 30) - .5) * 2.7, lerp(4.2, .13 + i * .006, g)) if q > 0 else (0, 0, -9); o.rotation_euler = ((1 - g) * 4, (1 - g) * 3, (hz(i + 60) - .5) * 2.6)
            S.cam((0, -20.02, lerp(2.5, 3.35, sort(d / .8))), (0, -20, 0), -.35 + .5 * d); S.secoue(.08 * abs(choc(t, S.b - .45, .3)))
    return anime

# ------------------------------------------------ 9. la nuit polaire
def nuit_neige(S, ciel):
    S.lumiere((.5, .6, -.65), .42, "#bcd0ff", "#4a52b8", .62); S.brume("#5a66c8", 7, 28, .7); S.ciel(ciel, 64, 40, 34, -4); S.objet(S.plaque(28, 11, "tex/monts_nuit.png", alpha=True), (1, 25, 4)); S.objet(S.sol(70, 70, None, "#e4e8ff"))
def p9(S):
    nuit_neige(S, "aurore")
    for i in range(16): S.sapin(-7 + i * 1.5 + hz(i), 3 + 5 * hz(i + 4), 2.2 + 1.6 * hz(i + 9))
    for x in (-2.9, .75, 2.6): S.sapin(x, -1.6, 1.15)
    A = S.acteur("abel", (0, 0, 1.75)); va = S.objet(S.boite((.5, .2, .36), "#8a4a1c", trait=.018)); an = S.objet(S.boite((.16, .05, .06), "#5b2a10")); nei = S.flocons(260, ((-6, 8), (-2.6, 6), (0, 5)), .8); H = S.ecran("mouchoir", 1.5, 1.5, (0, -40, 1.5), seul=True); S.objet(S.plaque(9, 9, None, "#3a1030", seul=True), (0, -39, 1.5)); bu = [S.carte(.3, .3, "tex/mousse.png", (0, 0, -5), seul=True, col="#e6e9ff", opac=.7) for _ in range(5)]
    def anime(t, u):
        K = S.K; nei(t, -1.3); x = -1.9 + 1.25 * min(u, K["malade"] - S.a); m = t - K["malade"]; s = t - K["sang"]; A.pose(x=x + (.03 * math.sin(t * 42) if m > 0 else 0), z=1.75 + (abs(math.sin(t * 8)) * .04 if m < 0 else -.06 * abs(math.sin(t * 19))), penche=.06); p = (x + .47, -.05, .55) if m < 0 else (x + .55, -.05, max(.0, .55 - 5 * m * m)); va.location = p; an.location = V(p) + V(0, 0, .36)
        for i, o in enumerate(bu): q = (t * 1.7 + i / 5) % 1; o.location = (x + .2 + q * .7, -.1, 1.52 + .12 * q) if m > 0 else (0, 0, -5); o.scale = (.4 + q,) * 3
        if m < -.03: S.cam((x + .9 - .25 * u, -3.0, .85 + .1 * u), (x + .1, 0, 1.42), .05)
        elif s < -.06: S.cam(mix((x + .3, -2.6, 1.4), (x + .1, -1.6, 1.55), sort((m + .03) / .25)), (x + .06, 0, 1.45), -.08 + .1 * m); S.secoue(.05)
        else: S.cam((0, -42.0 + .32 * sort((s + .06) / .5), 1.5), (0, -40, 1.42), .09 - .1 * s); S.secoue(.12 * abs(choc(t, K["sang"], .3)))
    return anime

# ------------------------------------------------ 10 et 11. Berlin
def p10(S):
    S.lumiere((-.55, .7, -.7), .66, "#ffe6b8", "#8a4a7a", .62); piece(S, "mur_rouge", "bois_roux"); S.tableau("portrait_vieux", 1.05, 1.2, 0, 1.93, 2.6); S.etagere(-1.6, 1.8, 2.0, 8, 2); S.etagere(1.6, 1.8, 2.0, 8, 7); S.table(3.4, 1.15, .78, 0); C = S.acteur("crelle", (0, .66, 1.72)); O = [S.objet(None, (x, y, .78)) for x, y in ((-1.1, .1), (.95, -.1), (.55, -.35), (-.55, -.3))]
    L, _ = S.pile(0, 0, 0, 5, 31, .5); [setattr(o, "parent", O[0]) for o in L]; o = S.objet(S.tour([(.085, 0), (.1, .16), (.085, .16), (.08, .13)], cols=["#7fa0c4", "#7fa0c4", "#3a1c14"])); o.parent = O[1]; o = S.objet(S.tour([(.09, 0), (.07, .09), (.04, .1), (.045, .13)], "#3a2f70", 10)); o.parent = O[2]; o = S.objet(S.feuille(2, .5, .62)); o.parent = O[3]
    dos = []
    for x, c, v in ((-.62, "#a9acbd", "#2c2350"), (.66, "#4a2a1c", "#3a1a3a")): d = S.objet(None, (x, -1.75, 0)); dos.append(d); a = S.objet(S.boule(.42, c, 18, .03), (0, 0, 1.28)); a.parent = d; a = S.objet(S.tour([(.62, 0), (.6, .55), (.35, .85), (.2, .9)], v, 18, .03)); a.parent = d
    def anime(t, u):
        T = PI / 9.5; q = (t - S.K["bat"] + T * 2) / T; f = q % 1; hit = math.exp(-f * 7) # un coup à chaque passage à zéro
        for i, o in enumerate(O): o.location.z = .78 + .3 * (.6 + .6 * hz(i)) * max(0, 4 * f * (1 - f)) * .55; o.rotation_euler.y = .25 * (hz(i + 3) - .5) * 4 * f * (1 - f)
        for i, d in enumerate(dos): d.location.y = -1.75 if t < S.K["bat"] - .05 else -30; d.location.z = .1 * hit * (1 if i else .7); d.rotation_euler.y = (.05 if i else -.05) * hit
        C.pose(z=1.72 + .1 * 4 * f * (1 - f) * .6, large=1 + .05 * hit, haut=1 - .05 * hit); b = t - S.K["bat"]
        if b < -.05: k = sort(u / .8); S.cam(mix((1.5, -4.7, 2.7), (.1, -3.9, 2.0), k), (0, .4, 1.45), .1 * (1 - k))
        else: S.cam(mix((-.75, -1.6, .95), (-.35, -1.45, 1.05), cl(b)), (0, .6, 1.5), .12 - .1 * b, fov=64)
        S.secoue(.07 * hit)
    return anime
def p11(S):
    S.lumiere((-.5, .75, -.7), .66, "#fff0c8", "#7a86c0", .66); piece(S, "mur_vert", "bois_roux"); S.tableau("tableau_mer", .95, .78, 1.5, 1.93, 2.35); S.etagere(1.5, 1.8, 1.6, 6, 4); S.table(3.4, 1.1, .78, 0); S.pile(-1.2, .1, .78, 6, 31, .5); S.pile(1.3, .15, .78, 4, 34, .5); S.encrier(.75, -.1, .78); S.objet(S.feuille(1, .5, .62), (0, -.15, .79)); C = S.acteur("crelle", (0, .66, 1.72))
    cal = S.objet(None, (-1.05, 1.86, 2.3)); fond = S.objet(S.boite((1.0, .1, 1.3), "#fbf1d8", trait=.018), (0, 0, -.65)); fond.parent = cal; ba = S.objet(S.boite((1.04, .13, .32), "#c4302a", trait=.018), (0, 0, .34)); ba.parent = cal; te = S.texte("AVRIL 1829", .165, "#ffffff", ep=.012, bord=.0); te.parent = cal; te.location = (0, -.09, .49); PG = []
    for i, n in enumerate("345678"): p = S.objet(None); p.parent = cal; a = S.objet(S.plaque(.94, .92, None, "#fffaf0", trait=.01), (0, 0, -.46)); a.parent = p; b = S.texte(n, .9, "#1c0e2c", "patrick-hand", .008, 0); b.parent = p; b.location = (0, -.02, -.46); PG.append(p)
    R = [S.objet(S.boite((.09, .006, .055), c, trait=0)) for c in ("#ffd23d", "#e23b32", "#4fb3e8", "#7be08a", "#ffffff", "#ff8ad0") for _ in range(24)]; rt = S.objet(None)
    def anime(t, u):
        K = S.K; j = t - K["poste"]; e = t - K["ecrit"]
        for i, p in enumerate(PG):
            q = 9 if i == 5 else u - .06 - i * .11; p.location = (0, -.062 - (5 - i) * .006, .33); p.rotation_euler = (0, 0, 0)
            if i < 5 and u > 1.1: p.location = (0, 0, -9)
            elif i < 5 and q > 0: p.location = V(p.location) + V((1 if i % 2 else -1) * (.9 + hz(i)) * 1.5 * q, -1.7 * q, .5 * q - 2.2 * q * q); p.rotation_euler = (-6 * q, 2 * q, 1.5 * q)
        PG[5].scale = (1 + .16 * bond(t, S.a + .62, .3),) * 3
        for i, o in enumerate(R): q = j - .02 * hz(i); a = hz(i) * 6.28; r = (.5 + 1.7 * hz(i + 200)) * sort(q / .5); o.location = (math.cos(a) * r, .5 + math.sin(a) * r * .55, 1.5 + (1.1 + .9 * hz(i + 100)) * sort(q / .4) - 1.1 * max(0, q - .1) * (.6 + hz(i + 50))) if q > 0 else (0, 0, -9); o.rotation_euler = (t * 9 + i, t * 7 + i * 2, i)
        C.pose(); j > -.05 and e < 0 and C.saut(t, K["poste"] - .03 + .36 * int((j + .03) / .36), .3, .34)
        if u < 1.12: k = sort(u / .5); S.cam(mix((-.2, -1.6, 1.6), (-1.0, -.12 + .1 * u, 2.0), k), mix((-.6, 1.8, 2.0), (-1.05, 1.86, 2.0), k), .12 * (1 - k)); S.secoue(.1 * abs(choc(t, S.a + .64, .25)))
        elif j < -.05: S.cam(mix((.5, -2.4, 1.2), (.3, -1.7, 1.45), sort((u - 1.12) / .5)), (0, .6, 1.42), -.05)
        elif e < -.02: S.cam((.5 * math.sin(j * 3), -2.75 + .3 * j, .95 + .3 * j), (0, .5, 1.62), .16 * math.sin(j * 8), fov=64)
        else: S.cam(mix((.9, -1.7, 1.9), (.5, -1.5, 1.7), sort(e / .5)), (.05, .3, 1.2), -.1)
    return anime

# ------------------------------------------------ 12. la lettre
def p12(S):
    S.lumiere((.5, .5, -.8), .6, "#ffe6b8", "#8a5a8a", .66); S.objet(S.sol(12, 12, "tex/bois_roux.png", rep=(6, 6))); S.ecran("page", 2.7, 3.0, (0, 0, .02), (-PI / 2, 0, 0), alpha=False, trait=.014); q = S.objet(S.plaque(.55, 1.1, "tex/plume.png", bas=True), (0, 0, .1)); S.encrier(1.75, .7, 0); S.objet(S.tour([(.2, 0), (.22, .02), (.2, .05)], "#d3322b", 12), (1.72, -.4, 0)); S.pile(-1.95, .6, 0, 4, 12, .7); S.pile(1.95, 1.7, 0, 5, 15, .7)
    def anime(t, u):
        K = S.K; n = seg(t, K["soyez"] - .1, K["soyez"] + 1.35) * 34; l, c = (0, n / 16) if n < 16 else (1, (n - 16) / 18); x = -1.14 + c * (1.72 if l == 0 else 1.95); y = .33 - l * .45; q.location = (x + .05, y - .08, .03); q.rotation_euler = (-.75, .45 + .12 * math.sin(t * 24), .1); f = sort((t - K["pour"] - .62) / .5)
        a = V(x * .1 - .2, y - 2.2, 2.35 + .1 * u); S.cam(a.lerp(V(.05, -1.7, 4.3), f), V(x * .1 - .2, y - .22, 0).lerp(V(0, -.3, 0), f), lerp(-.16, .05, cl(u / 1.6)))
    return anime

# ------------------------------------------------ 13. le cimetière
def p13(S):
    nuit_neige(S, "nuit"); S.lumiere((-.55, .6, -.6), .5, "#c8d4ff", "#4a4aa8", .66)
    for i in range(18): x = (hz(i) - .5) * 15; S.sapin(x + (2.2 if x > 0 else -2.2), 2.5 + 8 * hz(i + 4), 2.2 + 1.8 * hz(i + 9))
    for x, y, h in ((-1.7, -5.4, 2.6), (1.55, -4.1, 2.4), (-1.6, -2.6, 2.0), (2.0, -1.4, 2.2)): S.sapin(x, y, h)
    P = [(-.72, 0), (.72, 0), (.72, 1.35)] + [(.72 * math.cos(a), 1.35 + .62 * math.sin(a)) for a in [PI * k / 14 for k in range(1, 14)]] + [(-.72, 1.35)]; S.objet(S.decoupe(P, .3, "#9d9abc", "#6d6a92", .024), (0, 0, 0)); S.objet(S.plaque(1.3, 1.66, "tex/tombe.png"), (0, -.165, 1.0)); N = [(.8 * math.cos(a), 1.35 + .7 * math.sin(a)) for a in [PI * (.12 + .76 * k / 14) for k in range(15)]] + [(.66 * math.cos(a), 1.33 + .57 * math.sin(a) + .02 * math.sin(k * 2)) for k, a in enumerate([PI * (.88 - .76 * k / 14) for k in range(15)])]; S.objet(S.decoupe(N, .36, "#ffffff", "#dfe2ff", .02))
    for x, y, r in ((-.75, -.1, .42), (.7, -.15, .5), (0, -.2, .55), (1.6, .8, .7), (-1.8, .6, .8)): S.objet(S.boule(r, "#f4f5ff", 14, 0), (x, y, -.16), ech=(1.5, 1, .55))
    for x, y in ((-2.5, 1.4), (2.6, 1.9)): S.objet(S.boite((.16, .14, 1.3), "#6d6a92", trait=.02), (x, y, 0)); S.objet(S.boite((.8, .14, .16), "#6d6a92", trait=.02), (x, y, .82))
    L = lettre(S, .7); nei = S.flocons(170, ((-4, 4), (-7, 6), (0, 5)), .35)
    def anime(t, u):
        nei(t, .15); a = sort(u / .75); k = cl((u - .1) / 1.95); g = 1 - (1 - k) ** 1.6; x = .55 * math.sin(k * 9) * (1 - k); L.location = (x, lerp(-3.2, -.72, g), lerp(2.7, .2, g)); L.rotation_euler = (lerp(-.3, -PI / 2 + .25, g), .5 * math.sin(k * 9 + 1) * (1 - k), .7 * math.sin(k * 7) * (1 - k) - .2 * k)
        S.cam(mix((.5, -7.2, 2.9), (.12, -3.75, 1.05), a) + V(0, .16 * u, -.02 * u), mix((0, 0, 1.4), (0, 0, 1.0), a), -.14 * (1 - a), vie=.5)
    return anime

# ------------------------------------------------ 14. retrouvé, puis la chaise vide
def p14(S):
    S.lumiere((-.35, .8, -.8), .7, "#fff0c0", "#5a7ac0", .62); S.mur("mur_bleu"); S.parquet("bois_sombre", 6, 7); S.etagere(-1.5, 1.8, 2.0, 9, 21); S.etagere(1.5, 1.8, 2.0, 9, 25); A = S.acteur("savant", (0, .5, 1.72)); H = [S.objet(S.liasse(.6, .45, .1, i).data if False else S.boite((.62, .46, .1), "#efe0b8", dessus=f"tex/feuille{i % 3 + 1}.png", trait=.012, jeu=.02, g=i), ((hz(i) - .5) * 2.6, -.4 - .7 * hz(i + 40), .08 * (i % 13) * (1 - abs((hz(i) - .5) * 1.1))), (0, 0, hz(i + 8) * 3)) for i in range(78)]
    M = S.objet(S.boite((.62, .1, .84), "#efe0b8", face="tex/memoire.png", trait=.016)); V0 = volee(S, 22, w=.36); ha = S.carte(2.8, 2.8, "tex/mousse.png", (0, .52, -9), seul=True, col="#ffe48a", opac=.6)
    # la scène de théâtre, plus loin
    Y = -30; S.objet(S.plaque(9, 7, "tex/rideau.png", alpha=False, bas=True, rep=(2, 1)), (0, Y + 2, 0)); S.objet(S.sol(9, 8, "tex/bois_roux.png", rep=(4.5, 4)), (0, Y - 1, 0)); S.objet(S.boite((9, .12, .16), "#d9a02a"), (0, Y + 1.9, 0)); [S.objet(S.boite((.1, .1, z), "#7a3a14", trait=.014), (x, Y + y, 0)) for x in (-.42, .42) for y, z in ((-.35, .8), (.35, 2.1))]; S.objet(S.boite((1.0, .84, .12), "#a85a22"), (0, Y, .78)); S.objet(S.boite((.92, .06, .95), "#2f62a8"), (0, Y + .35, 1.12)); S.objet(S.boite((1.0, .1, .16), "#a85a22"), (0, Y + .35, 2.04)); fa = S.objet(S.tour([(1.35, 0), (.18, 5.5)], cols=["#ffe9a0"], coque=0), (0, Y, 0)); fa.data.materials[0] = S.mat("#ffe9a0", seul=True, opac=.05); S.objet(S.tour([(1.35, .004), (1.34, .012)], "#ffdf9a", 26, .0), (0, Y, 0))
    P = S.objet(None, (0, Y - .1, 2.0)); r1 = S.objet(S.decoupe([(-.02, 0), (-.2, .62), (-.05, .62), (.08, .06)], .02, "#2f62c0", None, .012)); r2 = S.objet(S.decoupe([(.02, 0), (.2, .62), (.05, .62), (-.08, .06)], .02, "#e23b32", None, .012), (0, -.02, 0)); d = S.objet(S.tour([(.3, 0), (.32, .02), (.32, .05), (.3, .07)], "#f0b429", 24, .016), (0, .0, -.28), (PI / 2, 0, 0)); fd = S.objet(S.plaque(.6, .6, "tex/medaille.png"), (0, -.085, -.28)); [setattr(o, "parent", P) for o in (r1, r2, d, fd)]
    def anime(t, u):
        K = S.K; r = t - K["retrouve"]; g = t - K["acad"]
        if g < -.03:
            S.intensite(1); k = rebond((r + .05) / .35) if r > -.05 else 0; A.pose(x=.0 if r > -.05 else .35 * math.sin(u * 7), z=lerp(1.38, 1.9, k), large=1 + .1 * choc(t, K["retrouve"]), haut=1 - .1 * choc(t, K["retrouve"])); M.location = (0, .36, lerp(.6, 2.3, k)) if r > -.05 else (0, .4, -5); M.rotation_euler.y = .08 * math.sin(t * 14); ha.location = (0, .55, 2.75) if r > 0 else (0, 0, -9); ha.scale = (.8 + .1 * math.sin(t * 9),) * 3
            for i, o in enumerate(V0): q = (u * 1.7 + hz(i)) % 1 if r < -.05 else cl(r / 1.1); sg = 1 if i % 2 else -1; o.location = (sg * (.3 + 1.5 * q * hz(i + 3)), .1 - 1.3 * q * hz(i + 6), 1.0 + 3.4 * q * (1 - q) * (1 + .7 * hz(i + 9))); o.rotation_euler = (q * 7 + i, q * 5, i)
            if r < -.05: S.cam(mix((-1.0, -3.4, 2.0), (-.45, -2.7, 1.6), sort(u / .8)), (.05, .3, 1.3), -.08)
            else: S.cam(mix((.5, -2.5, 1.0), (.1, -2.35, 1.35), sort(r / .3)), (0, .4, 1.75), .06 - .06 * r, fov=63); S.secoue(.1 * abs(choc(t, K["retrouve"], .3)))
        else:
            off = t > K["tard"] + .05; on = 1 if not off else 0; S.intensite(.12 + .95 * on, .38 + .5 * on); fa.location.z = 0 if on else -20; q = cl(g / .3); P.location.z = lerp(4.2, 1.98, q * q) + (.12 * abs(math.sin((g - .3) * 9)) * math.exp(-(g - .3) * 5) if g > .3 else 0); P.rotation_euler = (0, .55 * math.sin(g * 7) * math.exp(-g * 1.1), 0)
            S.cam(mix((.9, Y - 4.3, .7), (.0, Y - 3.3, 1.5), sort(g / 1.2)) + V(0, .3 * g, 0), (0, Y, 1.28), .1 * (1 - sort(g / 1.2)), vie=.6)
    return anime

# ------------------------------------------------ 15. la salle de prépa
def p15(S):
    S.lumiere((-.7, .65, -.7), .55, "#fff0c8", "#a89ad0", .7); S.mur("mur_vert", 6.5, 5, lambris=True); S.objet(S.plaque(6.5, 4.9, None, "#f2dfae", bas=True), (0, 1.985, 0)); S.parquet("bois_clair"); S.objet(S.boite((3.3, .1, 2.1), "#8a4a1c", trait=.02), (-.1, 1.86, .85)); S.ecran("ardoise", 3.1, 1.95, (-.1, 1.79, 1.9), alpha=False); po = S.ecran("portrait", .95, 1.12, (2.2, 1.8, 2.25)); A = S.acteur("prof", (-.95, .95, 1.72)); S.objet(S.boite((1.6, .6, .8), tex="tex/bois_roux.png", rep=1.6), (-1.0, .3, 0)); S.pile(-1.55, .3, .8, 4, 3, .4)
    T = []
    for i, (x, y, c, v) in enumerate(((-.9, -1.55, "#3a2018", "#c4482c"), (.75, -1.45, "#d9a441", "#2f62c0"), (1.95, -1.1, "#6e3b1c", "#1f8a5a"), (-2.1, -1.0, "#1c1430", "#d9921f"))): d = S.objet(None, (x, y, 0)); a = S.objet(S.boule(.36, c, 18, .026), (0, 0, 1.12)); a.parent = d; a = S.objet(S.tour([(.52, 0), (.5, .45), (.3, .72), (.16, .8)], v, 18, .026)); a.parent = d; T.append(d); S.objet(S.boite((1.3, .5, .06), tex="tex/bois_clair.png", rep=1.2), (x, y + .55, .72))
    def anime(t, u):
        K = S.K; l = t - K["lui"]; g = t - K["groupe"]; A.pose(large=1 + .06 * choc(t, K["groupe"]), haut=1 - .06 * choc(t, K["groupe"])); k = sort((l + .1) / .28); b = rebond((l + .02) / .35); po.scale = (1 + .22 * b if l > -.02 else 1,) * 3; po.rotation_euler.y = .16 * choc(t, K["lui"], .5, 8)
        for i, d in enumerate(T): d.location.z = .05 * abs(math.sin(t * 6 + i)); d.rotation_euler.y = .04 * math.sin(t * 4 + i)
        if g < -.05: q = sort(u / .8); S.cam(mix((1.6, -4.6, 2.5), (.35, -2.9, 1.9), q), (-.35, 1.2, 1.55), -.1 * (1 - q))
        else: a = mix((-.2, -2.75, 1.6), (-.15, -2.5, 1.7), sort((g + .05) / .3)); S.cam(a.lerp(V(2.0, -.2, 2.05), k), mix((-.15, 1.6, 1.62), (2.2, 1.8, 2.05), k), .2 * math.sin(k * PI))
    return anime

# ------------------------------------------------ 17. le téléphone
def p17(S):
    S.lumiere((.45, .5, -.85), .6, "#fff4dc", "#9a90d8", .7); S.objet(S.sol(30, 30, "tex/bois_clair.png", rep=(15, 15))); S.ecran("copie", 1.6, 2.13, (0, 0, .02), (-PI / 2, 0, 0), trait=0); c = S.objet(S.boite((.09, 1.2, .09), "#2f62c0", trait=.014), (1.12, .3, 0), (0, 0, .15)); S.tasse(-1.3, .75, 0, "#c9355b"); S.pile(1.55, 1.3, 0, 3, 5, .6)
    M = S.objet(None); a = S.objet(S.boite((1.06, .1, 2.06), "#1f2350", trait=.022), (0, .05, -1.03)); a.parent = M; e = S.ecran("mobile", .96, 1.92, (0, -.022, 0), seul=True, alpha=False, trait=.008); e.parent = M
    def anime(t, u):
        K = S.K; k = sort((t - K["toi"] - .3) / .55); f = t - K["photo"]; b = bond(t, K["photo"], .25); M.location = mix((2.6, -3.4, 2.4), (.05, -.62, 1.28), k) + V(0, 0, -.08 * b); M.rotation_euler = (lerp(.6, -.72, k), lerp(1.4, .04, k), lerp(-1.2, .06, k) + .03 * math.sin(t * 3)); q = sort(u / .5); S.cam(mix((-.9, -1.4, 3.4), (.0, -2.75, 3.0), io(cl(u / 1.1))) + V(0, .1 * u, -.12 * sort(f / .4) if f > 0 else 0), mix((0, 0, 0), (0, -.45, .95), k), .22 * (1 - q) + .03)
    return anime

# ------------------------------------------------ 18. les trois étudiants
def p18(S):
    S.lumiere((-.4, .8, -.75), .62, "#ffe2b0", "#7a6ad0", .66); piece(S, "mur_violet", "bois_roux"); S.tableau("fenetre_nuit", 1.05, 1.42, -1.6, 1.93, 2.3); S.etagere(1.4, 1.8, 2.1, 8, 3); S.table(3.4, 1.2, .78, -.1, "bois_clair"); E = [S.acteur("eleve1", (-.8, .62, 1.6)), S.acteur("eleve2", (0, .85, 1.95)), S.acteur("eleve3", (.8, .64, 1.6))]; S.tasse(-1.3, -.3, .78, "#4fb3e8"); S.pile(1.35, -.2, .78, 3, 8, .5); S.ecran("copie", .84, 1.12, (0, -.2, .83), (-PI / 2 + .1, 0, 0)); R = [S.objet(S.boite((.07, .006, .045), c, trait=0)) for c in ("#ffd23d", "#e23b32", "#4fb3e8", "#7be08a") for _ in range(16)]
    def anime(t, u):
        K = S.K; r = t - K["relisent"]
        for i, a in enumerate(E): q = u - .02 - i * .18; z = a.p.z; a.pose(z=lerp(z - 1.5, z, rebond(q / .32)), large=1 + .1 * choc(t, S.a + .2 + i * .18), haut=1 - .1 * choc(t, S.a + .2 + i * .18)); r > 0 and a.saut(t, K["relisent"] + i * .1, .14, .28)
        for i, o in enumerate(R): q = r - .1; a = hz(i) * 6.28; o.location = (math.cos(a) * 1.6 * sort(q / .5) * (.4 + hz(i + 9)), -.1 + .6 * math.sin(a), 1.0 + 1.9 * sort(q / .4) * (.4 + .6 * hz(i + 5)) - 1.2 * q * q) if q > 0 else (0, 0, -9); o.rotation_euler = (t * 9 + i, t * 7, i)
        k = sort(u / .7); S.cam(mix((-1.5, -3.6, 2.6), (.05, -3.0, 2.15), k) + V(.15 * u, 0, 0), (0, .3, 1.3), .1 * (1 - k)); S.secoue(.05 * abs(choc(t, K["relisent"], .25)))
    return anime

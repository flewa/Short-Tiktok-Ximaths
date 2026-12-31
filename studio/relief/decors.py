# Décors 3D prêts à l'emploi, tirés de la vidéo sur Abel. Dans scenes.py : from relief import * ; from decors import *
# Aperçu des plans déjà calculés : studio/relief/reserve/catalogue.jpg.
from relief import *

def piece(S, mur="mur_vert", sol="bois_roux", **q): S.mur(mur, **q); S.parquet(sol)

def lettre(S, w=.62): return S.objet(S.forme([(-w / 2, -.012, -w * .33), (w / 2, -.012, -w * .33), (w / 2, -.012, w * .33), (-w / 2, -.012, w * .33), (-w / 2, .012, -w * .33), (w / 2, .012, -w * .33), (w / 2, .012, w * .33), (-w / 2, .012, w * .33)], [(0, 1, 2, 3), (5, 4, 7, 6), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], [S.mat("#ffffff", "tex/lettre.png"), S.mat("#ffffff", "tex/lettre_dos.png"), S.mat("#efdfb4")], [0, 1, 2, 2, 2, 2], [[(0, 0), (1, 0), (1, 1), (0, 1)]] * 6, .012))

def volee(S, n, g=1, w=.42): return [S.objet(S.feuille(i % 7, w, w * 1.33)) for i in range(n)]

def maison(S, x, y, w, h, tex, rz=0, g=1):
    p = S.objet(None, (x, y, 0), (0, 0, rz)); L = [S.objet(S.boite((w, 1.4, h), "#7a2420", face=f"tex/{tex}.png", trait=.022))]
    for s, col, e, dz in ((1, "#4a2a5c", 0, 0), (1.0, "#f6f5ff", 1, .06)): L.append(S.objet(S.decoupe([(-w / 2 - .18, 0), (-w / 2 - .02, -.04 if not e else .02), (0, .78), (w / 2 + .02, -.04 if not e else .02), (w / 2 + .18, 0), (.08, 1.0), (-.08, 1.0)], 1.65 + .1 * e, col), (0, 0, h + dz)))
    L.append(S.objet(S.decoupe([(-w / 2, 0), (w / 2, 0), (0, .8)], 1.38, "#8a2a24" if "rouge" in tex else "#b8781c"), (0, 0, h))); L.append(S.objet(S.boite((.26, .26, .6), "#8d6a7a"), (w * .25, .2, h + .5))); L.append(S.objet(S.boite((.32, .32, .1), "#ffffff"), (w * .25, .2, h + 1.1)))
    for o in L: o.parent = p

def paquet(S, w=.66): return S.objet(S.boite((w, w * .7, .09), "#fbf1d8", dessus="tex/paquet.png", trait=.012))

def nuit_neige(S, ciel):
    S.lumiere((.5, .6, -.65), .42, "#bcd0ff", "#4a52b8", .62); S.brume("#5a66c8", 7, 28, .7); S.ciel(ciel, 64, 40, 34, -4); S.objet(S.plaque(28, 11, "tex/monts_nuit.png", alpha=True), (1, 25, 4)); S.objet(S.sol(70, 70, None, "#e4e8ff"))

def chez_gauss(S):
    S.lumiere((.6, .7, -.75), .62, "#ffe2b0", "#8a5a9a", .62); piece(S, "mur_rouge", "bois_roux"); S.tableau("fenetre_jour", 1.05, 1.42, 0, 1.93, 2.45); S.etagere(-1.55, 1.8, 1.95, 9, 1); S.etagere(1.55, 1.8, 1.95, 9, 5); S.etagere(-1.55, 1.8, 2.7, 8, 12); S.etagere(1.55, 1.8, 2.7, 8, 15); S.table(3.4, 1.15, .78, 0); S.pile(-1.3, .15, .78, 9, 3, .5); S.encrier(-.72, -.1, .78); S.tasse(-.98, -.35, .78)

def chez_cauchy(S):
    S.lumiere((-.6, .75, -.7), .66, "#fff0c8", "#6a6ab0", .62); piece(S, "mur_vert", "bois_roux"); S.tableau("tableau_mer", .95, .78, -1.5, 1.93, 2.3); S.tableau("portrait_vieux", .8, .9, 1.5, 1.93, 2.35); S.table(3.4, 1.1, .78, 0)

def bureau_abel(S, mur="mur_violet"):
    piece(S, mur, "bois_sombre"); S.tableau("fenetre_nuit", 1.1, 1.5, -1.45, 1.93, 2.2); S.etagere(1.35, 1.8, 2.0, 8, 3); S.etagere(1.35, 1.8, 2.75, 7, 9); S.table(3.0, 1.0, .78, 0); S.pile(-1.12, .1, .78, 7, 2, .5); S.pile(1.28, .22, .78, 4, 8, .42); S.encrier(.62, -.12, .78); return S.chandelle(.98, -.05, .78, .36)

def chambre(S): # chambre la nuit, lit, bougie : flamme, halo ; tête du malade vers (0, .6, 1.62)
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
    return fl, h

def village(S): # village sous la neige, de jour : personnages vers y = 0
    S.lumiere((-.7, .55, -.75), .62, "#fff2d8", "#8f9ae0", .66); S.brume("#cfe4f5", 9, 26, .75); S.ciel("jour", 60, 34, 34, -4); S.objet(S.plaque(26, 11, "tex/monts.png", alpha=True), (0, 24, 4.2)); S.objet(S.sol(60, 60, None, "#f2f3ff"))
    for x, y, w, h, tx, rz in ((-3.4, 4.2, 2.6, 1.9, "bardage_rouge", .35), (-.6, 6.2, 2.2, 1.6, "bardage_ocre", .05), (2.5, 4.6, 2.6, 2.0, "bardage_rouge", -.3), (5.4, 7.5, 2.4, 1.8, "bardage_vert", -.2), (-6.2, 8, 2.4, 1.8, "bardage_vert", .2)): maison(S, x, y, w, h, tx, rz)
    for x, y, h in ((-1.9, 7.6, 2.6), (1.0, 8.4, 3), (4.3, 3.2, 2.2), (-5, 3.6, 2.3), (.3, 10, 3.2)): S.sapin(x, y, h)
    for i in range(7): S.objet(S.boule(.5 + .5 * hz(i), "#fbfbff", 14, .02), ((hz(i + 3) - .5) * 9, 2.6 + 2 * hz(i + 8), -.32), ech=(1.6, 1, .6))

def tableau_noir(S): # salle avec grand tableau : il faut un écran « ardoise » 1000 x 640 dans film.js
    S.lumiere((-.45, .8, -.7), .55, "#fff0d0", "#8a86d8", .68); piece(S, "mur_vert", "bois_roux"); S.objet(S.boite((3.4, .1, 2.24), "#8a4a1c", trait=.02), (0, 1.86, .72)); S.ecran("ardoise", 3.2, 2.05, (0, 1.79, 1.84), alpha=False); S.objet(S.boite((3.3, .16, .06), "#a35e26"), (0, 1.76, .72)); [S.objet(S.boite((.14, .04, .04), c), (x, 1.72, .78)) for x, c in ((-1.1, "#fff"), (-.8, "#ffd23d"), (.9, "#ff8a7a"))]

def rue_paris(S): # rue de Paris au couchant : marcher de y = 13 vers la caméra
    S.lumiere((.75, -.35, -.55), .7, "#ffd9a0", "#9a6ac0", .7); S.brume("#f59a78", 7, 30, .8); S.ciel("couchant", 60, 36, 34, -5); S.objet(S.plaque(13, 13.5, "tex/institut.png", alpha=True, bas=True), (0, 24, -.5)); S.objet(S.sol(5.4, 60, "tex/paves.png", rep=(2.7, 30)), (0, 12, 0))
    for c in (-1, 1):
        S.objet(S.boite((.7, 60, .14), "#d8b0a0"), (c * 2.6, 12, 0))
        for i in range(7): y = -3.2 + i * 3.1; h = 4.6 + 1.2 * hz(i * 3 + c); q = S.objet(S.boite((3.0, 1.9, h), "#c99a6a", face=f"tex/facade{1 + int(hz(i * 7 + c * 3) * 3)}.png", trait=.03), (c * 4.05, y, 0), (0, 0, -c * PI / 2)); S.objet(S.decoupe([(-1.6, 0), (1.6, 0), (1.25, .95), (-1.25, .95)], 2.1, "#4a4f9a", None, .03), (c * 4.05, y, h), (0, 0, -c * PI / 2)); S.objet(S.boite((.3, .3, .7), "#c4704a"), (c * 3.9, y + .5, h + .8))
        for i in range(5): y = -1 + i * 4; S.objet(S.tour([(.1, 0), (.06, .2), (.04, 2.1), (.1, 2.15)], "#2b2a5a", 8), (c * 2.35, y, .12)); S.objet(S.tour([(.08, 0), (.16, .3), (.02, .45)], "#ffe08a", 6, .012, .01), (c * 2.35, y, 2.27))

def foret_nuit(S): # forêt enneigée sous une aurore
    nuit_neige(S, "aurore")
    for i in range(16): S.sapin(-7 + i * 1.5 + hz(i), 3 + 5 * hz(i + 4), 2.2 + 1.6 * hz(i + 9))
    for x in (-2.9, .75, 2.6): S.sapin(x, -1.6, 1.15)

def cimetiere(S): # cimetière sous la neige : pierre à y = 0, texte de la texture « tombe »
    nuit_neige(S, "nuit"); S.lumiere((-.55, .6, -.6), .5, "#c8d4ff", "#4a4aa8", .66)
    for i in range(18): x = (hz(i) - .5) * 15; S.sapin(x + (2.2 if x > 0 else -2.2), 2.5 + 8 * hz(i + 4), 2.2 + 1.8 * hz(i + 9))
    for x, y, h in ((-1.7, -5.4, 2.6), (1.55, -4.1, 2.4), (-1.6, -2.6, 2.0), (2.0, -1.4, 2.2)): S.sapin(x, y, h)
    P = [(-.72, 0), (.72, 0), (.72, 1.35)] + [(.72 * math.cos(a), 1.35 + .62 * math.sin(a)) for a in [PI * k / 14 for k in range(1, 14)]] + [(-.72, 1.35)]; S.objet(S.decoupe(P, .3, "#9d9abc", "#6d6a92", .024), (0, 0, 0)); S.objet(S.plaque(1.3, 1.66, "tex/tombe.png"), (0, -.165, 1.0)); N = [(.8 * math.cos(a), 1.35 + .7 * math.sin(a)) for a in [PI * (.12 + .76 * k / 14) for k in range(15)]] + [(.66 * math.cos(a), 1.33 + .57 * math.sin(a) + .02 * math.sin(k * 2)) for k, a in enumerate([PI * (.88 - .76 * k / 14) for k in range(15)])]; S.objet(S.decoupe(N, .36, "#ffffff", "#dfe2ff", .02))
    for x, y, r in ((-.75, -.1, .42), (.7, -.15, .5), (0, -.2, .55), (1.6, .8, .7), (-1.8, .6, .8)): S.objet(S.boule(r, "#f4f5ff", 14, 0), (x, y, -.16), ech=(1.5, 1, .55))
    for x, y in ((-2.5, 1.4), (2.6, 1.9)): S.objet(S.boite((.16, .14, 1.3), "#6d6a92", trait=.02), (x, y, 0)); S.objet(S.boite((.8, .14, .16), "#6d6a92", trait=.02), (x, y, .82))

def classe(S): # salle de classe : écran « ardoise » dans film.js
    S.lumiere((-.7, .65, -.7), .55, "#fff0c8", "#a89ad0", .7); S.mur("mur_vert", 6.5, 5, lambris=True); S.objet(S.plaque(6.5, 4.9, None, "#f2dfae", bas=True), (0, 1.985, 0)); S.parquet("bois_clair"); S.objet(S.boite((3.3, .1, 2.1), "#8a4a1c", trait=.02), (-.1, 1.86, .85)); S.ecran("ardoise", 3.1, 1.95, (-.1, 1.79, 1.9), alpha=False)

def theatre(S, Y=-30): # chaise vide sous un projecteur, posée loin du reste ; renvoie le faisceau
    S.objet(S.plaque(9, 7, "tex/rideau.png", alpha=False, bas=True, rep=(2, 1)), (0, Y + 2, 0)); S.objet(S.sol(9, 8, "tex/bois_roux.png", rep=(4.5, 4)), (0, Y - 1, 0)); S.objet(S.boite((9, .12, .16), "#d9a02a"), (0, Y + 1.9, 0)); [S.objet(S.boite((.1, .1, z), "#7a3a14", trait=.014), (x, Y + y, 0)) for x in (-.42, .42) for y, z in ((-.35, .8), (.35, 2.1))]; S.objet(S.boite((1.0, .84, .12), "#a85a22"), (0, Y, .78)); S.objet(S.boite((.92, .06, .95), "#2f62a8"), (0, Y + .35, 1.12)); S.objet(S.boite((1.0, .1, .16), "#a85a22"), (0, Y + .35, 2.04)); fa = S.objet(S.tour([(1.35, 0), (.18, 5.5)], cols=["#ffe9a0"], coque=0), (0, Y, 0)); fa.data.materials[0] = S.mat("#ffe9a0", seul=True, opac=.05); S.objet(S.tour([(1.35, .004), (1.34, .012)], "#ffdf9a", 26, .0), (0, Y, 0))
    return fa

def cours_portrait(S, mot, chute): # salle de classe (écrans « ardoise » et « portrait », acteur « prof ») : au repère `mot` on lit le tableau, au repère `chute` on file sur le portrait
    classe(S); po = S.ecran("portrait", .95, 1.12, (2.2, 1.8, 2.25)); A = S.acteur("prof", (-.95, .95, 1.72)); S.objet(S.boite((1.6, .6, .8), tex="tex/bois_roux.png", rep=1.6), (-1.0, .3, 0)); S.pile(-1.55, .3, .8, 4, 3, .4)
    T = []
    for i, (x, y, c, v) in enumerate(((-.9, -1.55, "#3a2018", "#c4482c"), (.75, -1.45, "#d9a441", "#2f62c0"), (1.95, -1.1, "#6e3b1c", "#1f8a5a"), (-2.1, -1.0, "#1c1430", "#d9921f"))): d = S.objet(None, (x, y, 0)); a = S.objet(S.boule(.36, c, 18, .026), (0, 0, 1.12)); a.parent = d; a = S.objet(S.tour([(.52, 0), (.5, .45), (.3, .72), (.16, .8)], v, 18, .026)); a.parent = d; T.append(d); S.objet(S.boite((1.3, .5, .06), tex="tex/bois_clair.png", rep=1.2), (x, y + .55, .72))
    def anime(t, u):
        K = S.K; l = t - K[chute]; g = t - K[mot]; A.pose(large=1 + .06 * choc(t, K[mot]), haut=1 - .06 * choc(t, K[mot])); k = sort((l + .1) / .28); b = rebond((l + .02) / .35); po.scale = (1 + .22 * b if l > -.02 else 1,) * 3; po.rotation_euler.y = .16 * choc(t, K[chute], .5, 8)
        for i, d in enumerate(T): d.location.z = .05 * abs(math.sin(t * 6 + i)); d.rotation_euler.y = .04 * math.sin(t * 4 + i)
        if g < -.05: q = sort(u / .8); S.cam(mix((1.6, -4.6, 2.5), (.35, -2.9, 1.9), q), (-.35, 1.2, 1.55), -.1 * (1 - q))
        else: a = mix((-.2, -2.75, 1.6), (-.15, -2.5, 1.7), sort((g + .05) / .3)); S.cam(a.lerp(V(2.0, -.2, 2.05), k), mix((-.15, 1.6, 1.62), (2.2, 1.8, 2.05), k), .2 * math.sin(k * PI))
    return anime

# ---------- décors de la vidéo sur Cantor ----------
def infini(S, r=1., ep=.15, col="#ffd23d", coque=.03): # signe infini en tube, debout, face à -y
    N, n = 60, 10; f = lambda a: V(r * math.cos(a) / (1 + math.sin(a) ** 2), ep * .95 * math.sin(a), r * 1.35 * math.sin(a) * math.cos(a) / (1 + math.sin(a) ** 2)); P, F = [], []
    for i in range(N):
        a = 2 * PI * i / N; c = f(a); d = (f(a + .01) - f(a - .01)).normalized(); q = d.cross(V(0, 1, 0)).normalized(); w = q.cross(d); P += [tuple(c + (q * math.cos(k * 2 * PI / n) + w * math.sin(k * 2 * PI / n)) * ep) for k in range(n)]
    for i in range(N):
        for k in range(n): F.append((i * n + k, ((i + 1) % N) * n + k, ((i + 1) % N) * n + (k + 1) % n, i * n + (k + 1) % n))
    return S.objet(S.forme(P, F, [S.mat(col, perso=True)], None, None, 0, coque, True))

def nombres(S): # monde des nombres : une route qui file vers l'horizon, sous les étoiles
    S.lumiere((-.45, .65, -.7), .6, "#ffe2c0", "#7a68e0", .7); S.brume("#5a4cc0", 9, 40, .9); S.ciel("nuit", 70, 44, 40, -5); S.objet(S.sol(90, 90, None, "#4a3cae")); S.objet(S.sol(3.0, 90, None, "#8a78ec"), (0, 0, .008))
    for c in (-1, 1): S.objet(S.boite((.09, 90, .09), "#ffd76a", trait=.012), (c * 1.5, 0, 0))
    for i in range(24): S.objet(S.boite((3.0, .05, .012), "#5a49c4", trait=0), (0, -4 + i * 1.7, .01))

def barreaux(S, w, h, n=7, col="#3a3560", r=.035): # grille de fer ; origine en bas au milieu
    G = S.objet(None)
    for i in range(n): S.objet(S.tour([(r, 0), (r, h)], col, 8, .012), ((i / (n - 1) - .5) * w, 0, 0)).parent = G
    for z in (.12 * h, .88 * h): S.objet(S.boite((w + .1, .06, .07), col, trait=.011), (0, 0, z)).parent = G
    return G

def clinique(S): # chambre de clinique la nuit : lit de fer sous une fenêtre à barreaux ; personnage vers (0, .35, 1.6)
    S.lumiere((.5, .55, -.8), .6, "#dbe6ff", "#7f8cc8", .68); S.mur("mur_clinique", lambris=False); S.parquet("carrelage"); S.tableau("fenetre_barreaux", 1.3, 1.7, .0, 1.93, 2.75)
    S.objet(S.boite((2.3, .85, .12), "#f0f2ff"), (0, 1.4, .62)); S.objet(S.boite((2.2, .8, .16), "#8fa4c4"), (.12, 1.38, .74)); S.objet(S.boite((.5, .62, .16), "#ffffff", jeu=.03), (-.86, 1.38, .76))
    for x, h in ((-1.2, 1.5), (1.2, 1.2)):
        for y in (1.0, 1.8): S.objet(S.tour([(.035, 0), (.035, h), (.06, h + .04), (.01, h + .1)], "#e8ecf6", 8, .012), (x, y, 0))
        S.objet(S.boite((.05, .8, .05), "#e8ecf6", trait=.011), (x, 1.4, h - .1)); S.objet(S.boite((.05, .8, .05), "#e8ecf6", trait=.011), (x, 1.4, .6))
    S.objet(S.plaque(1.3, 2.0, "tex/lune_barreaux.png", seul=True, opac=.5), (-.15, -.75, .012), (-PI / 2, 0, .18))

def fenetre_dehors(S, Y=0): # la même fenêtre vue du dehors, dans un grand mur de briques, sous la neige ; ouverture centrée en (0, Y, 1.9), 1,3 x 1,7
    y = Y + .25; b = lambda w, h, x, z: S.objet(S.boite((w, .5, h), tex="tex/briques.png", rep=1.9), (x, y, z)); b(5, 9, -3.15, -2); b(5, 9, 3.15, -2); b(1.3, 4.2, 0, 2.75); b(1.3, 3.05, 0, -2); fo = S.objet(S.plaque(3.4, 3, None, "#f2b65a", seul=True), (0, Y + 1.5, 1.9)); no = S.objet(S.plaque(3.4, 3, None, "#1d1848", seul=True), (0, Y + 1.52, 1.9))
    for w, h, x, z in ((1.6, .16, 0, .98), (1.6, .16, 0, 2.7), (.14, 1.8, -.7, 1.0), (.14, 1.8, .7, 1.0)): S.objet(S.boite((w, .14, h), "#d8d4ea"), (x, Y - .05, z))
    S.objet(S.boite((1.7, .34, .1), "#ffffff", jeu=.05), (0, Y - .16, 1.1)); g = barreaux(S, 1.12, 1.66, 5, "#2b2850", .04); g.location = (0, Y - .02, 1.08); return fo

def nuages(S, n=36, larg=9, y0=-2.5, y1=9): # tapis de nuages
    for i in range(n): r = .5 + .55 * hz(i + 2); S.objet(S.boule(r, "#ffffff" if i % 3 else "#e8ecff", 14, .02), ((hz(i) - .5) * larg, lerp(y0, y1, hz(i + 31)), -.42 - .15 * hz(i + 5)), ech=(1.5, 1.2, .75))

def paradis(S): # portail doré dans les nuages ; renvoie les deux battants (à faire tourner autour de z)
    S.lumiere((-.4, .7, -.7), .62, "#fff2cc", "#b4a6ea", .74); S.brume("#dcecff", 14, 40, .6); S.ciel("jour", 70, 44, 40, -6); S.objet(S.sol(80, 80, None, "#f4f3ff"), (0, 0, -.55)); nuages(S, 60, 11, -2.5, 22); L = []
    for c in (-1, 1):
        S.objet(S.boite((.34, .34, 3.1), "#fff6e2", trait=.02), (c * 1.28, 2.2, -.3)); S.objet(S.boite((.46, .46, .14), "#f0b429"), (c * 1.28, 2.2, 2.8)); S.objet(S.boule(.2, "#ffd23d", 14, .02), (c * 1.28, 2.2, 3.12)); p = S.objet(None, (c * 1.1, 2.2, 0)); L.append(p)
        for i in range(5): S.objet(S.tour([(.035, 0), (.035, 1.9 + .13 * i), (.075, 1.97 + .13 * i), (.005, 2.18 + .13 * i)], "#ffc62e", 8, .013), (-c * (.1 + .22 * i), 0, -.1)).parent = p
        for z in (.35, 1.55): S.objet(S.boite((1.08, .07, .08), "#ffc62e", trait=.012), (-c * .54, 0, z)).parent = p
    return L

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

def bureau_abel(S):
    piece(S, "mur_violet", "bois_sombre"); S.tableau("fenetre_nuit", 1.1, 1.5, -1.45, 1.93, 2.2); S.etagere(1.35, 1.8, 2.0, 8, 3); S.etagere(1.35, 1.8, 2.75, 7, 9); S.table(3.0, 1.0, .78, 0); S.pile(-1.12, .1, .78, 7, 2, .5); S.pile(1.28, .22, .78, 4, 8, .42); S.encrier(.62, -.12, .78); return S.chandelle(.98, -.05, .78, .36)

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

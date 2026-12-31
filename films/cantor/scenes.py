# Décors 3D de la vidéo sur Cantor. pN construit le plan N de film.js et renvoie anime(t, u) : t = temps du film, u = temps depuis le début du plan.
from relief import *
from decors import *
SANS = (14, 15, 16)  # 14 et 15 viennent de la réserve, 16 est le carton de fin
OR, BLEU, CORAIL = "#ffd23d", "#6fc3ff", "#ff8a6a"

def cache(o): o.location = (0, 0, -40)
def spectateurs(S, L, dy=0): # têtes vues de dos : (x, y, cheveux, veste)
    T = []
    for x, y, c, v in L:
        d = S.objet(None, (x, y + dy, 0)); a = S.objet(S.boule(.36, c, 18, .026), (0, 0, 1.12)); a.parent = d; a = S.objet(S.tour([(.52, 0), (.5, .45), (.3, .72), (.16, .8)], v, 18, .026)); a.parent = d; T.append(d)
    return T
def violon(S): # petit violon debout, posé contre un dossier
    p = S.objet(None); b = [(.0, 0), (.15, .02), (.21, .12), (.19, .24), (.12, .31), (.13, .37), (.17, .45), (.15, .56), (.06, .62)]; b += [(-x, z) for x, z in b[::-1][:-1]]
    for me, q in ((S.decoupe(b, .09, "#d9742a", "#8a3f18", .016), (0, 0, 0)), (S.boite((.055, .05, .5), "#3a2018", trait=.01), (0, -.05, .42)), (S.boite((.09, .06, .1), "#8a3f18", trait=.01), (0, -.05, .92)), (S.boite((.12, .03, .025), "#fff6e2", trait=.008), (0, -.065, .2)), (S.boite((.05, .03, .15), "#3a2018", trait=.008), (0, -.06, .04)), (S.boite((.02, .01, .13), "#3a2018", trait=0), (-.095, -.05, .16)), (S.boite((.02, .01, .13), "#3a2018", trait=0), (.095, -.05, .16))): o = S.objet(me, q); o.parent = p
    for x in (-.018, 0, .018): o = S.objet(S.boite((.005, .005, .72), "#fff6e2", trait=0), (x, -.083, .18)); o.parent = p
    return p
def confettis(S, n=60): return [S.objet(S.boite((.07, .006, .045), c, trait=0)) for c in ("#ffd23d", "#e23b32", "#4fb3e8", "#7be08a") for _ in range(n // 4)]

# ------------------------------------------------ 0. la clinique : l'infini entre ses mains, puis la grille tombe
def p0(S):
    clinique(S); A = S.acteur("cantor_vieux", (0, .2, 1.5)); I = infini(S, .54, .095, OR); ha = S.carte(2.3, 2.3, "tex/mousse.png", (0, .3, 2.5), seul=True, col="#ffd76a", opac=.16); G = barreaux(S, 2.9, 4.6, 8, "#2b2850", .05); po = S.flocons(22, ((-1.6, 1.6), (.4, 1.5), (.9, 3.4)), .06, "#ffe2a0", .013)
    def anime(t, u):
        K = S.K; po(t); f = t - K["enferme"]; k = sort(u / .6); b = rebond((t - K["infini"] + .12) / .4); I.scale = (max(.001, lerp(.5, 1.0, b)),) * 3; I.location = (0, .15, 2.4 + .05 * math.sin(t * 4)); I.rotation_euler = (0, .1 * math.sin(t * 3), .45 * math.sin(t * 2.6)); ha.scale = (.9 + .08 * math.sin(t * 7),) * 3
        q = cl((f + .02) / .3); G.location = (0, -1.55, lerp(5, 0, q * q)); s = t - K["enferme"] - .28; A.pose(z=1.5 - .05 * sort(f / .3), large=1 + .08 * choc(t, K["infini"]), haut=1 - .08 * choc(t, K["infini"]))
        if f < 0: S.cam(mix((.7, -4.6, 2.7), (.1, -2.35, 1.7), k) + V(0, .08 * u, 0), mix((0, .3, 1.4), (0, .3, 1.66), k), .14 * (1 - k) - .02)
        else: S.cam(mix((-.35, -2.9, 1.5), (-.1, -3.5, 1.6), sort(f / 1.2)), (0, .2, 1.55), .05 - .04 * f); S.secoue(.2 * abs(choc(t, K["enferme"] + .28, .4)))
    return anime

# ------------------------------------------------ 1. le bureau : la question
def p1(S):
    S.lumiere(amb="#5a5ab8", ambf=.66); S.bougie((.98, -.2, 1.55), .95); fl = bureau_abel(S, "mur_bleu"); h = S.carte(1.9, 1.9, "tex/mousse.png", (.98, .3, 1.35), seul=True, col="#ff9a3a", opac=.22); A = S.acteur("cantor", (0, .62, 1.62)); I = infini(S, .56, .1, BLEU); q3 = S.texte("?", 1.5, OR, ep=.14, bord=.04)
    def anime(t, u):
        K = S.K; p = t - K["plus"]; fl.scale = (1, 1, 1 + .1 * math.sin(t * 13)); a = rebond((u - .75) / .4); b = rebond((p - .32) / .35); e = sort((p + .05) / .3)
        I.scale = (max(.001, a),) * 3; I.location = V(.0, .45, lerp(2.5, 2.4, e) + .04 * math.sin(t * 5)); I.rotation_euler.z = .5 * math.sin(t * 2.4); q3.scale = (max(.0001, b * .68),) * 3; q3.location = (.0, .45, 3.1); q3.rotation_euler.y = .16 * math.sin(t * 7)
        A.pose(z=lerp(1.62, 1.5, e), large=1 + .08 * choc(t, K["plus"]), haut=1 - .08 * choc(t, K["plus"]))
        k = sort(u / .7)
        if p < -.03: S.cam(mix((-1.5, -3.4, 2.5), (-.35, -2.15, 1.62), k) + V(.12 * u, 0, 0), mix((0, .5, 1.4), (.02, .5, 1.72), k), -.14 * (1 - k) + .03)
        else: S.cam(mix((.5, -1.9, 1.0), (.12, -2.75, 1.25), sort(p / .45)) + V(0, .1 * p, 0), (0, .4, 1.8), .1 - .1 * sort(p / .45)); S.secoue(.07 * abs(choc(t, K["plus"] + .4, .25)))
    return anime

# ------------------------------------------------ 2. la route des nombres
def p2(S):
    nombres(S); C = (OR, CORAIL, BLEU, "#7be08a", "#d9a0ff"); N = []
    for i in range(1, 27): o = S.texte(str(i), 1.5 if i < 10 else 1.25, C[i % 5], ep=.16, bord=.035); o.location = ((-1 if i % 2 else 1) * (.62 if i < 4 else 1.05), i * 2.1, .72); N.append(o)
    A = S.acteur("cantor", (0, 0, 1.75), .62)
    def anime(t, u):
        K = S.K; j = t - K["jamais"]; r = [K["un"], K["deux"], K["trois"]]
        for i, o in enumerate(N): d = t - (r[i] if i < 3 else K["trois"] + .12 * (i - 2)); b = rebond((d + .06) / .28); o.scale = (max(.0001, b),) * 3; o.rotation_euler.z = .12 * math.sin(t * 5 + i)
        A.o.hide_render = j < -.1; y = 1.4 + lerp(0, 3.4, cl((t - S.a) / (K["jamais"] - S.a))) + max(0, j) * 3.2; A.pose(x=.1 * math.sin(t * 5), y=y, z=1.09 + .05 * abs(math.sin(t * 15)))
        if j < 0:
            i = 2 if t > r[2] - .05 else 1 if t > r[1] - .05 else 0; v = t - r[i] + .05; n = N[i].location; w = N[max(0, i - 1)].location; e = sort(v / .2) if i else 1; P = lambda n: V(n.x * .55, n.y - 2.15, .95); S.cam(P(w).lerp(P(n), e) + V(0, .18 * v, 0), V(w).lerp(V(n), e) + V(-n.x * .3, 0, -.12), (-.09, .09, -.09)[i])
        else: k = sort(j / .8); S.cam(mix((.0, 1.0, 1.0), (0, .4, 3.4), k) + V(0, 1.6 * j, 0), mix((0, 8, 1.0), (0, 9.5, .6), k), .12 * (1 - k))
    return anime

# ------------------------------------------------ 3. entre 0 et 1
def p3(S):
    nombres(S); z0 = S.texte("0", 1.35, OR, ep=.16, bord=.035); u1 = S.texte("1", 1.35, OR, ep=.16, bord=.035); z0.location = (-.62, 0, 1.75); u1.location = (.62, 0, 1.75); ba = S.objet(S.boite((1.5, .12, .1), "#ffffff", trait=.016), (0, 0, 1.0)); M = []
    for n in range(1, 7): # graduations de plus en plus serrées
        for k in range(1, 2 ** n, 2): x = -.62 + 1.24 * k / 2 ** n; M.append((S.objet(S.boite((.05 / (1 + n * .45), .14, .62 / (1 + n * .32)), (OR, CORAIL, BLEU, "#7be08a", "#d9a0ff", "#ffffff")[n - 1], trait=.008 if n < 5 else 0), (x, 0, 1.1)), n, k / 2 ** n))
    L = [S.texte(s, .32, c, ep=.045, bord=.016) for s, c in (("0,5", OR), ("0,25", CORAIL), ("0,1", BLEU), ("0,75", "#7be08a"), ("0,333…", "#d9a0ff"), ("0,9", OR), ("0,01", CORAIL), ("0,62", BLEU), ("0,4142…", "#7be08a"), ("0,08", "#d9a0ff"), ("0,99", OR), ("0,1415…", CORAIL))]
    I1, I2, eg, qu = infini(S, .55, .1, BLEU), infini(S, .55, .1, OR), S.texte("=", 1.0, "#ffffff", ep=.1, bord=.03), S.texte("?", 1.0, CORAIL, ep=.1, bord=.03)
    def anime(t, u):
        K = S.K; s = t - K["serre"]; p = t - K["pareil"]; fini = p > -.04
        for o, d in ((z0, .0), (u1, .32)): o.scale = (0.0001 if fini else max(.0001, rebond((u - d) / .3)),) * 3; o.rotation_euler.z = .15 * math.sin(t * 4 + d)
        ba.location.z = -40 if fini else 1.0; ba.scale = (.0001 if fini else max(.0001, sort((u - .35) / .3)), 1, 1)
        for o, n, x in M: o.location.z = -40 if fini else 1.1; b = rebond((s + .1 - n * .11 - .1 * x) / .2); o.scale = (1, 1, 0.0001 if fini else max(.0001, b))
        for i, o in enumerate(L): q = (s - .55 - i * .1) / .9; o.location = ((hz(i * 3) - .5) * .95, -.35 - .55 * cl(q), 1.35 + 1.75 * cl(q) * (.6 + .4 * hz(i))) if 0 < q < 1.25 and not fini else (0, 0, -40); o.scale = (max(.001, rebond(q / .25)),) * 3; o.rotation_euler.y = .3 * (hz(i + 4) - .5)
        for o, z, d in ((I1, 2.85, 0), (I2, 1.35, .1)): o.location = (0, 0, z) if fini else (0, 0, -40); o.scale = (max(.001, rebond((p - d + .04) / .3)),) * 3; o.rotation_euler.z = .5 * math.sin(t * 3 + d * 20)
        k = sort((p - .55) / .2); eg.location = (0, 0, 2.1) if fini and p < .62 else (0, 0, -40); eg.scale = (max(.001, rebond((p - .15) / .25)),) * 3; qu.location = (0, 0, 2.1) if p > .62 else (0, 0, -40); qu.scale = (max(.001, rebond((p - .62) / .25)),) * 3; qu.rotation_euler.y = .2 * math.sin(t * 9)
        if fini: S.cam(mix((.7, -3.0, 1.6), (.0, -3.35, 2.0), sort(p / .4)) + V(0, .12 * p, 0), (0, 0, 1.55), .1 - .1 * sort(p / .4))
        else: k = sort(u / .5); z = io(cl((s + .05) / .9)); S.cam(mix((-1.0, -4.9, 2.3), (0, -3.75, 1.7), k).lerp(V(.0, -3.3, 1.6), z) + V(.12 * math.sin(s * 1.6) * z, 0, 0), mix((0, 0, 1.6), (0, 0, 1.75), z), .1 * (1 - k) + .05 * z)
    return anime

# ------------------------------------------------ 4. la liste au tableau
def p4(S):
    tableau_noir(S); A = S.acteur("cantor", (1.0, .9, 1.3), .8); po = [S.carte(.5, .5, "tex/mousse.png", (0, 0, -5), seul=True, opac=.5) for _ in range(8)]
    def anime(t, u):
        K = S.K; m = t - K["manque"]; W = K["manque"] - K["liste"] - .35; l = cl((t - K["liste"]) / W) * 3.6; z = lerp(2.62, 1.72, l / 3.6); k = sort((m + .08) / .35); A.pose(x=lerp(2.6, .7, rebond((m - .1) / .4)), z=1.16 + .05 * abs(math.sin(t * 9)))
        for i, o in enumerate(po): r = sort((m - .02) / .6); o.location = (-.1 + math.cos(i * .785) * 1.0 * r, 1.2, 2.0 + math.sin(i * .785) * .8 * r) if m > 0 else (0, 0, -5); o.scale = (1.1 * (1 - cl(m / .7)) + .01,) * 3
        x = -.32 + .08 * math.sin(l * 2.2); a = V(x - .1, -.3, z - .22); q = sort(u / .5); a = mix((-1.0, -1.6, 1.5), a, q); b = mix((0, 1.8, 1.9), (x, 1.8, z - .1), q)
        S.cam(a.lerp(V(.02, -1.6 + .1 * max(0, m), 1.62), k), b.lerp(V(.0, 1.8, 1.38), k), .08 * math.sin(u * 3) * (1 - k) + .035 * k); S.secoue(.1 * abs(choc(t, K["manque"], .3)))
    return anime

# ------------------------------------------------ 5. le grand infini, puis la gloire rêvée
def p5(S):
    nombres(S); a, b = infini(S, .5, .09, BLEU), infini(S, 2.35, .4, OR, .06); ha = S.carte(9, 9, "tex/mousse.png", (0, 9, 4.4), seul=True, col="#ffd76a", opac=.14); po = [S.carte(1.4, 1.4, "tex/mousse.png", (0, 0, -9), seul=True, col="#c8bcff", opac=.55) for _ in range(9)]
    Y = -62; fa = theatre(S, Y); A = S.acteur("cantor", (0, Y - .7, 1.62)); R = confettis(S, 72)
    def anime(t, u):
        K = S.K; g = t - K["grand"]; h = t - K["gloire"]
        if h < -.03:
            k = sort((g - .1) / .55); a.location = (0, 1.0, .95 + .03 * math.sin(t * 6)); a.rotation_euler.z = .4 * math.sin(t * 3); b.location = (0, 6.5, lerp(-3.4, 4.3, k) + .1 * math.sin(t * 5)); b.rotation_euler.z = .16 * math.sin(t * 2.2); ha.location.z = b.location.z
            for i, o in enumerate(po): r = sort((g - .1) / .9); o.location = ((i - 4) * .75 * (1 + r), 5.6, .4 + .5 * r * hz(i)) if g > .05 else (0, 0, -9); o.scale = (1.5 * (1 - cl((g - .1) / 1.2)) + .01,) * 3
            S.cam(mix((.25, -1.2, 1.15), (0, -2.6, .75), k), mix((0, 1, .85), (0, 5.5, 2.1), k), -.08 * (1 - k)); S.secoue(.14 * abs(choc(t, K["grand"] + .15, .5)))
        else:
            fa.data.materials[0] = S.mat("#ffe9a0", seul=True, opac=.02); A.pose(z=lerp(.6, 1.62, rebond(h / .35)) + .06 * abs(math.sin(t * 9)))
            for i, o in enumerate(R): q = h - .05 - .3 * hz(i + 2); o.location = ((hz(i) - .5) * 2.6, Y + .1 - .3 * hz(i + 7), 3.9 - 1.5 * q * (.6 + hz(i + 5))) if q > 0 else (0, 0, -40); o.rotation_euler = (t * 7 + i, t * 5, i)
            k = sort(h / .5); S.cam(mix((-.9, Y - 4.4, .9), (.0, Y - 3.0, 1.35), k) + V(0, .14 * h, 0), (0, Y - .5, 1.66), -.12 * (1 - k))
    return anime

# ------------------------------------------------ 6. Kronecker
def p6(S):
    S.lumiere((-.6, .75, -.7), .62, "#ffe6c0", "#7a5a9a", .62); piece(S, "mur_rouge", "bois_sombre"); S.tableau("portrait_vieux", .9, 1.0, 1.35, 1.93, 2.45); S.etagere(-1.3, 1.8, 2.1, 8, 31); S.etagere(-1.3, 1.8, 2.85, 8, 35); S.table(3.4, 1.1, .78, 0, "bois_sombre"); S.pile(-1.3, .1, .78, 6, 23, .5); S.encrier(.95, -.05, .78); A = S.acteur("kronecker", (0, .7, 1.64)); F = S.objet(S.boite((.62, .84, .05), "#efe0b8", dessus="tex/article.png", trait=.014)); po = [S.carte(1.1, 1.1, "tex/mousse.png", (0, 0, -9), seul=True, col=("#b9b2cc", "#9a92b8", "#d8d2e6")[i % 3], opac=.6) for i in range(16)]
    def anime(t, u):
        K = S.K; n = t - K["non"]; p = t - K["prof"]; f = t - K["fume"]; k = sort((p + .05) / .4); c = choc(t, K["non"] + .04, .4); A.pose(large=1 + .08 * c, haut=1 - .08 * c, penche=.04 * k)
        if f < 0: F.location = mix((0, -1.2, .6), (0, -.2, .79), k); F.rotation_euler = (.0, 0, .12)
        else: q = cl(f / .75); F.location = mix((.35, .1, 1.5), (.75, .9, 3.6), sort(q)) + V(0, 0, -2.6 * q * q); F.rotation_euler = (1.2 + 5 * q, 3 * q, 4 * q)
        for i, o in enumerate(po): q = (f - .06 * (i % 8)) / 1.4; o.location = (((i % 8) - 3.5) * .42 + .2 * math.sin(t * 2 + i), 1.25 + .06 * i, .8 + 2.6 * cl(q) * (.6 + .5 * hz(i))) if q > 0 else (0, 0, -9); o.scale = (.4 + 1.1 * cl(q),) * 3
        if p < -.05: S.cam(mix((.05, -.95, 1.55), (.0, -.72, 1.6), sort(u / .3)), (0, .7, 1.68), .06 * math.sin(u * 12) * math.exp(-u * 4)); S.secoue(.12 * abs(c))
        elif f < -.03: S.cam(mix((1.1, -2.6, 2.3), (.45, -2.15, 1.95), sort((p + .05) / 1.0)), mix((0, .3, 1.3), (0, .4, 1.5), k), .08)
        else: q = sort(f / .45); S.cam(mix((-.9, -1.9, 1.3), (-.1, -2.35, 1.5), q) + V(0, .12 * f, 0), (.04, .5, 1.78), -.12 * (1 - q)); S.secoue(.06 * abs(choc(t, K["fume"], .3)))
    return anime

# ------------------------------------------------ 7. le tampon « refusé »
def p7(S):
    S.lumiere((.5, .55, -.8), .6, "#ffeccc", "#8a78c8", .68); S.objet(S.sol(14, 14, "tex/bois_sombre.png", rep=(7, 7))); d1 = S.ecran("d1", 1.8, 2.2, (0, 0, .02), (-PI / 2, 0, 0), alpha=False, trait=.012); d2 = S.ecran("d2", 1.8, 2.2, (0, 0, .05), (-PI / 2, 0, 0), alpha=False, trait=.012); S.encrier(1.35, .9, 0); S.pile(-1.6, 1.1, 0, 5, 41, .7); S.pile(1.6, 1.7, 0, 6, 44, .7); S.objet(S.boite((.7, .5, .09), "#b3281c", trait=.016), (1.3, -.75, 0), (0, 0, .3))
    T = S.objet(None); L = [S.objet(S.boite((1.35, .55, .16), "#6b3a1c", trait=.02), (0, 0, 0)), S.objet(S.tour([(.13, .16), (.09, .3), (.09, .62), (.17, .72), (.2, .86), (.12, 1.0), (.01, 1.03)], "#a8521f", 14, .02), (0, 0, 0)), S.objet(S.boite((1.3, .5, .05), "#d3222b", trait=.01), (0, 0, -.04))]; [setattr(o, "parent", T) for o in L]
    def anime(t, u):
        K = S.K; r, e = t - K["refus"], t - K["encore"]; g = t - K["encorei"]; k = sort((g + .05) / .3); d2.location = mix((-.4, -4.2, .05), (.05, -.04, .05), k); d2.rotation_euler = (-PI / 2, 0, lerp(-.7, -.05, k)); d1.rotation_euler = (-PI / 2, 0, .04)
        v = e if g > 0 else r; z = 0; q = V(-.03, .0, .1)
        if v < 0: z = 1.0 + .55 * cl((v + .5) / .35) if v < -.12 else 1.55 * cl(-v / .12) ** .6
        else: z = 1.7 * sort((v - .1) / .3)
        side = sort((v - .1) / .35) if v > 0 else 0; T.location = q + V(.95 * side, .25 * side, z); T.rotation_euler = (.12 * (z > .02), .25 * side, .2)
        a = mix((1.1, -2.9, 2.9), (.45, -2.2, 2.75), sort(u / .6)); b = mix((-.5, -1.9, 2.6), (-.3, -1.95, 2.75), sort((g + .05) / .6)); S.cam(a if g < -.05 else b, (0, -.16, .1), (.12 if g < -.05 else -.12) + .03 * u); S.secoue(.16 * abs(choc(t, K["refus"], .3)) + .2 * abs(choc(t, K["encore"], .3)))
    return anime

# ------------------------------------------------ 8. il s'effondre : la bougie s'éteint
def p8(S):
    S.lumiere(amb="#4a4aa0", ambf=.6); S.bougie((.98, -.2, 1.55), .9); fl = bureau_abel(S, "mur_bleu"); A = S.acteur("cantor", (0, .55, 1.6)); h = S.carte(1.9, 1.9, "tex/mousse.png", (.98, .3, 1.35), seul=True, col="#ff9a3a", opac=.22); fu = [S.carte(.3, .3, "tex/mousse.png", (0, 0, -9), seul=True, col="#a8a0d0", opac=.4) for _ in range(5)]; V0 = volee(S, 9, w=.36)
    def anime(t, u):
        K = S.K; c = t - K["craque"]; k = io(cl((c - .05) / .9)); on = 1 - sort((c - .1) / .25); S.intensite(max(.001, on) * (.94 + .06 * math.sin(t * 15)), lerp(1, .8, 1 - on)); fl.scale = (max(.001, on),) * 3; h.scale = (max(.001, on),) * 3
        A.pose(z=lerp(1.6, 1.3, k), penche=.1 * k, haut=1 - .04 * k)
        for i, o in enumerate(fu): q = c - .15 - i * .12; o.location = (.98 + .05 * math.sin(q * 6 + i), 0, 1.35 + .7 * q) if q > 0 else (0, 0, -9); o.scale = (.4 + q,) * 3 if q > 0 else (.01,) * 3
        for i, o in enumerate(V0): q = cl((c - .06 * i) / 1.5); o.location = ((-1 if i % 2 else 1) * (.55 + .35 * hz(i)), .95 + .3 * hz(i + 3), lerp(3.6, .9, q)) if c > .06 * i else (0, 0, -9); o.rotation_euler = (q * 5 + i, q * 3, i)
        S.cam(mix((.5, -1.5, 1.45), (.12, -1.35, 1.5), sort(u / .8)).lerp(V(-.1, -2.75, 2.35), k), mix((0, .5, 1.62), (0, .5, 1.36), k), .03 + .13 * k)
    return anime

# ------------------------------------------------ 9. la conférence, puis la petite chaise vide
def p9(S):
    S.lumiere((-.5, .75, -.7), .62, "#fff0cc", "#8a7ad0", .68); piece(S, "mur_vert", "bois_roux"); S.tableau("tableau_mer", 1.0, .82, -1.3, 1.93, 2.6); S.etagere(1.3, 1.8, 2.3, 8, 51); A = S.acteur("cantor", (0, .7, 1.75)); S.objet(S.boite((1.0, .5, 1.05), tex="tex/bois_sombre.png", rep=1.4), (0, .15, 0)); S.objet(S.boite((1.16, .62, .08), "#a35e26", trait=.018), (0, .12, 1.05), (.12, 0, 0)); S.liasse(.5, .36, .06, 3).location = (0, .06, 1.13)
    T = spectateurs(S, ((-.62, -1.5, "#3a2018", "#c4482c"), (.66, -1.4, "#a8552a", "#2f62c0"), (1.8, -1.0, "#6e3b1c", "#1f8a5a"), (-1.75, -.95, "#1c1430", "#d9921f")))
    Y = -30; fa = theatre(S, Y); fa.data.materials[0] = S.mat("#ffe9a0", seul=True, opac=.025); vi = violon(S); vi.location = (0, Y + .02, .93); vi.rotation_euler = (-.16, .16, 0)
    def anime(t, u):
        K = S.K; f = t - K["fils"]; c = t - K["conf"]
        for i, d in enumerate(T): d.location.z = .04 * abs(math.sin(t * 5 + i)); d.rotation_euler.y = .04 * math.sin(t * 3 + i)
        if f < -.03:
            S.intensite(1); A.pose(z=lerp(.75, 1.75, rebond((u - .02) / .55)), large=1 + .05 * choc(t, K["conf"]), haut=1 - .05 * choc(t, K["conf"]))
            if c < -.05: k = sort(u / .7); S.cam(mix((.7, -1.7, 2.1), (.15, -1.15, 1.7), k), mix((0, .7, 1.2), (0, .7, 1.72), k), .08 * (1 - k))
            else: k = sort((c + .05) / .7); S.cam(mix((-1.3, -4.4, 2.6), (-.1, -3.45, 2.0), k) + V(.14 * c, .12 * c, 0), (0, .4, 1.62), -.1 * (1 - k))
        else: S.intensite(.5 + .5 * sort(f / .5), .75); fa.scale = (1, 1, 1); k = io(cl(f / 2.2)); S.cam(mix((.35, Y - 4.6, 2.1), (.12, Y - 2.75, 1.65), k), mix((0, Y, 1.25), (0, Y, .98), k), .02, vie=.5)
    return anime

# ------------------------------------------------ 10. 1917 : les lettres, puis la fenêtre vue du dehors
def p10(S):
    clinique(S); A = S.acteur("cantor_vieux", (0, .2, 1.52)); S.table(1.7, .8, .78, -.35, "bois_sombre", tiroirs=False); S.encrier(.6, -.35, .78); an = S.texte("1917", .62, "#ffffff", ep=.09, bord=.028); L = [lettre(S, .46) for _ in range(16)]; pl = S.objet(S.plaque(.3, .6, "tex/plume.png", bas=True), (.2, -.45, .8))
    Y = -30; fenetre_dehors(S, Y); nei = S.flocons(120, ((-2.2, 2.2), (Y - 4, Y - .4), (0, 4.2)), .4, "#ffffff", .02)
    def anime(t, u):
        K = S.K; i0 = t - K["interne"]; e = t - K["ecrit"]; r = t - K["rentrer"]; nei(t, .1)
        b = rebond((u - .02) / .3); an.scale = (max(.001, b),) * 3; an.location = (0, -.75, 1.12) if i0 < -.02 else (0, 0, -40); an.rotation_euler.y = .05 * math.sin(t * 6); pl.rotation_euler = (-.3, .35 + .15 * math.sin(t * 21), .1); pl.location.x = .16 + .1 * math.sin(t * 5)
        for i, o in enumerate(L): # la pile de lettres monte
            q = cl((e - .05 - i * .085) / .3); x = (-.5, -.08, .5)[min(2, i // 5)] + .06 * (hz(i) - .5); z = .815 + .068 * (i % 5 if i < 15 else 5); o.location = mix((1.9 - 3.8 * (i % 2), -1.0, 2.6), (x, -.42 if i < 10 else -.5, z), sort(q)) if q > 0 else (0, 0, -40); o.rotation_euler = (-PI / 2 + 2.5 * (1 - sort(q)), 0, .5 * (hz(i + 3) - .5) + 2 * (1 - sort(q)))
        if r < -.03:
            A.pose(x=0, y=.2, z=1.52)
            if i0 < -.02: S.cam(mix((.3, -3.4, 1.4), (.0, -2.75, 1.5), sort(u / .4)), (0, 0, 1.55), .08 * (1 - sort(u / .4)))
            elif e < -.05: k = sort((i0 + .02) / .6); S.cam(mix((-.9, -2.0, 2.6), (-.25, -1.85, 1.75), k) + V(.08 * i0, 0, 0), mix((0, .8, 1.9), (0, .4, 1.5), k), -.07)
            else: k = sort((e + .05) / .5); S.cam(mix((.9, -2.0, 2.5), (.35, -2.15, 2.2), k) + V(-.12 * e, .06 * e, 0), (.0, .0, 1.18), .09 - .03 * e)
        else: A.pose(x=0, y=Y + .75, z=1.95); k = io(cl(r / 1.5)); S.cam(mix((.12, Y - 1.75, 1.95), (-.05, Y - 3.1, 1.85), k), (0, Y, 1.88), .02, vie=.5)
    return anime

# ------------------------------------------------ 11. la même fenêtre, vide ; la lumière s'éteint
def p11(S):
    S.lumiere((.5, .55, -.8), .55, "#c8d6ff", "#6a72c0", .64); fo = fenetre_dehors(S, 0); nei = S.flocons(150, ((-2.8, 2.8), (-5, -.4), (-.5, 5)), .35, "#ffffff", .02); L = lettre(S, .5); L.location = (.22, -.2, 1.24); L.rotation_euler = (-.35, .08, .1)
    def anime(t, u):
        nei(t, .06)
        if u > .95 and fo.location.y < 5: fo.location.y = 1.6
        k = io(cl(u / 3.0)); S.cam(mix((.0, -3.0, 1.85), (.0, -4.9, 2.0), k), (0, 0, 1.88), 0, vie=.4)
    return anime

# ------------------------------------------------ 12. Hilbert et le portail
def p12(S):
    P = paradis(S); H = S.acteur("hilbert", (0, .3, 1.62)); I = infini(S, 1.15, .2, OR, .045); C = S.acteur("cantor", (0, 7.0, 1.7)); ha = S.carte(7, 7, "tex/mousse.png", (0, 9.5, 3.2), seul=True, col="#fff0b0", opac=.35); N = [S.texte(s, .7, c, ep=.09, bord=.025) for s, c in (("1", CORAIL), ("2", BLEU), ("3", OR), ("0,5", "#7be08a"), ("0,1", "#d9a0ff"), ("4", CORAIL), ("5", BLEU), ("0,25", OR))]
    for x, r in ((-.6, .62), (.1, .7), (.75, .6), (-1.3, .7), (1.4, .75)): S.objet(S.boule(r, "#ffffff", 14, .02), (x, 6.4, .12), ech=(1.3, .9, .85))
    def anime(t, u):
        K = S.K; p = t - K["paradis"]; c = t - K["cree"]; w = io(cl((p - .75) / .9)); o = 1.75 * sort((p - .55) / .9)
        for s, q in zip((-1, 1), P): q.rotation_euler.z = s * o
        for i, n in enumerate(N): s = -1 if i % 2 else 1; n.location = (s * (.72 + .35 * hz(i)), 5.4 + .55 * i, 1.0 + .5 * (i // 2) + .12 * math.sin(t * 3 + i)); n.rotation_euler.y = .15 * math.sin(t * 2.5 + i)
        I.location = (0, 8.2, 3.62 + .07 * math.sin(t * 3)); I.rotation_euler.z = .3 * math.sin(t * 2); H.pose(x=lerp(0, -2.2, sort((p - .8) / .5)), z=1.62 + .12 * bond(t, K["paradis"], .3), large=1 + .06 * choc(t, K["paradis"]), haut=1 - .06 * choc(t, K["paradis"])); C.pose(z=1.45 + .12 * abs(math.sin(t * 6)))
        if p < -.03: k = sort(u / .6); S.cam(mix((1.1, -3.9, 2.4), (.15, -2.0, 1.6), k) + V(0, .1 * u, 0), mix((0, .3, 1.4), (0, .3, 1.7), k), .1 * (1 - k))
        else: a = mix((-.35, -1.5, 1.35), (-.1, -1.75, 1.45), sort(p / .4)); a = a.lerp(V(.0, 1.6, 1.75), w); S.cam(a.lerp(V(0, 3.05, 1.85), sort(c / .6) if c > 0 else 0), mix((0, .3, 1.7), (0, 7, 1.95), w), -.06 * (1 - w)); S.secoue(.05 * abs(choc(t, K["paradis"], .3)))
    return anime

# ------------------------------------------------ 13. la salle de classe
def p13(S): return cours_portrait(S, "cours", "lui")

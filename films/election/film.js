// Exercice 328. P(A strictement en tête pendant tout le dépouillement) = (a − b)/(a + b) = 20/100 = 1/5 (comptage exact vérifié).
// cinq dépouillements : la courbe est l'avance de Léo ; une seule reste toujours au-dessus de zéro
const COURBES = [[1, 2, 1, 2, 3, 2, 3, 2, 3, 4], [-1, 0, 1, 0, 1, 2, 3, 2, 3, 4], [1, 0, -1, 0, 1, 2, 1, 2, 3, 4], [1, 2, 1, 0, 1, 0, 1, 2, 3, 4], [-1, -2, -1, 0, 1, 2, 3, 2, 3, 4]];
function courbe({ c, poly, line, INK, COUL }, D, x, y, w, h, k, col) { // avance de Léo au fil du dépouillement
  const P = [[0, 0], ...D.map((v, i) => [i + 1, v])], n = P.length - 1, X = (i) => x + (w * i) / n, Y = (v) => y - (h * v) / 5; c.setLineDash([14, 12]); poly([[x, y], [x + w, y]]); line("#fff", 5); c.setLineDash([]); c.lineCap = c.lineJoin = "round";
  const q = k * n, L = P.filter((_, i) => i <= q), a = Math.floor(q), f = q - a; if (a < n) L.push([q, P[a][1] + (P[a + 1][1] - P[a][1]) * f]); poly(L.map(([i, v]) => [X(i), Y(v)])); line(INK, 20); line(col, 11); const z = L.at(-1); return [X(z[0]), Y(z[1])];
}
const plans = [
  { ton: "excited", decor: "classe", dit: "Léo gagne l'élection…|@perd*et PERD son pari !", camera: { de: 1.1, a: 1.02, choc: "perd" }, montre: [{ type: "confettis", jusqua: "perd" }],
    dessin: (o, t) => { o.txt("LÉO ÉLU !", 540, 640, 150, t < o.K.perd ? o.COUL.or : "#8fae98", 0.16); if (t >= o.K.perd) o.dans(540, 830, o.ap(t, "perd"), -0.05, () => o.txt("pari perdu", 0, 0, 104, o.COUL.rouge, 0.2)); },
    dessus: (o, t) => { const p = t >= o.K.perd; if (p) o.balai(705, 1440, 1.15, 0.12 + Math.sin(t * 6) * 0.12); o.couronne(p ? 556 : 540, o.crane(1640, t, { saute: !p }) + (p ? 22 : 16), 0.95, p ? 0.28 : 0); },
    qui: [{ p: "nina", x: 205, humeur: "content", geste: "saute", puis: { perd: { geste: "repos", humeur: "surpris", vers: [1, 0] } } }, { p: "max", x: 885, taille: 0.92, humeur: "content", geste: "saute", puis: { perd: { geste: "repos", humeur: "surpris", vers: [-1, 0] } } }, { p: "leo", x: 540, humeur: "content", geste: "saute", puis: { perd: { humeur: "inquiet", geste: "designe" } } }] },
  { ton: "curious", decor: "classe", dit: "@score 60 voix pour lui,|@quarante*40 pour Zoé.",
    dessin: (o, t) => { o.panneau(230, 930); for (const [x, v, col, nom, q] of [[320, 60, "bleu", "Léo", "score"], [760, 40, "rose", "Zoé", "quarante"]]) { const k = o.va(t, q, 0.5), h = v * 7.2 * k; if (k <= 0) continue; o.boite(x - 120, 838 - h, 240, h, 14, o.COUL[col], 9); o.txt(String(Math.round(v * k)), x, 838 - h - 66, 118, o.COUL[col], 0.2); o.txt(nom, x, 884, 56, "#fff", 0); } },
    qui: [{ p: "leo", x: 310, humeur: "content", geste: "saute" }, { p: "zoe", x: 780, humeur: "neutre", vers: [-0.6, -0.8] }] },
  { ton: "curious", decor: "classe", dit: "@ouvre On ouvre les bulletins|*un par un.",
    dessin: (o, t, u) => { for (let i = 0; i < 4; i++) { const k = o.va(t, "ouvre", 0.55, 0.15 + i * 0.4); if (k > 0) o.bulletin(o.lerp(540, 200 + i * 227, k), o.lerp(760, 380, k) - Math.sin(k * Math.PI) * 120, 0.66, "", "#fff", (1 - k) * 2 + (i - 1.5) * 0.07); } o.urne(540, 800, 1.15); },
    qui: [{ p: "prof", x: 215, humeur: "sourit", geste: "designe", vers: [0.8, -0.8] }, { p: "leo", x: 860, humeur: "malin", vers: [-0.7, -1] }] },
  { ton: "mischievously", decor: "classe", dit: "@pari Léo parie :|@tete je serai seul en tête|@tout*du DÉBUT à la FIN !",
    dessin: (o, t) => { o.panneau(230, 930); o.txt("avance de Léo", 540, 305, 60, "#fff", 0); o.txt("égalité", 215, 836, 44, "#fff", 0); const p = courbe(o, [1, 2, 1, 2, 3, 2, 3, 4, 3, 4], 130, 785, 820, 460, o.va(t, "tete", Math.max(1.2, o.K.tout - o.K.tete + 0.7)), o.COUL.bleu); o.couronne(p[0], p[1] - 16, 0.55); },
    qui: [{ p: "leo", x: 320, humeur: "malin", geste: "montre", puis: { tout: { humeur: "content", geste: "saute" } } }, { p: "mamie", x: 780, humeur: "malin", vers: [-0.7, 0] }] },
  { ton: "shouting", decor: "classe", min: 1.6, dit: "@premier Premier bulletin…|@zoe*ZOÉ !", camera: { de: 1.02, a: 1.12, choc: "zoe" },
    dessin: (o, t) => { const q = t >= o.K.zoe; o.bulletin(540, 640, q ? 2.1 + 0.4 * o.kick(t - o.K.zoe, 0.6) : 1.7, q ? "ZOÉ" : "", "#e0527a", q ? -0.05 : Math.sin(t * 36) * 0.05); },
    qui: [{ p: "leo", x: 300, humeur: "malin", vers: [0.5, -1], puis: { zoe: { humeur: "panique", geste: "ailes" } } }, { p: "zoe", x: 790, humeur: "sourit", vers: [-0.4, -1], puis: { zoe: { humeur: "content", geste: "saute" } } }] },
  { ton: "excited", decor: "classe", dit: "@chance Avec 60 contre 40,|@une il n'avait qu'une chance|@cinq*sur CINQ !", camera: { choc: "cinq" },
    dessin: (o, t) => { o.panneau(230, 930, 1, 45, 1035); COURBES.forEach((D, i) => { const x = 82 + i * 190, k = o.va(t, "chance", 1.1, i * 0.12), bon = i === 0; courbe(o, D, x, 610, 150, 260, k, bon ? o.COUL.vert : "#ff8a70"); const v = o.ap(t, "chance", 1.2 + i * 0.14); if (bon) o.coche(x + 75, 800, 0.8 * v); else o.cross(x + 75, 800, 1.2 * v, o.COUL.rouge, 20); }); o.txt("toujours en tête ?", 540, 300, 60, "#fff", 0); },
    qui: [{ p: "leo", x: 320, humeur: "epuise", geste: "hausse" }, { p: "mamie", x: 780, humeur: "content", geste: "montre-g" }] },
  { ton: "mischievously", decor: "soir", dit: "@pourquoi Pourquoi une sur cinq ?|@appel À toi de trouver…|*avant de parier !", montre: [{ type: "carte", y: 560, large: 700, haut: "60 voix contre 40", val: "1 sur 5", coul: "or", des: "pourquoi", jusqua: "appel" }],
    dessin: (o, t) => o.rappel(t, "60 voix contre 40, toujours en tête :", "pourquoi 1 chance sur 5 ?"),
    dessus: (o, t) => { o.balai(520 + Math.sin(t * 6) * 40, 1440, 1.1, Math.sin(t * 6) * 0.25); o.couronne(330, o.crane(1650, t) + 20, 0.9, 0.2); },
    qui: [{ p: "leo", x: 330, humeur: "epuise", geste: "designe" }, { p: "zoe", x: 800, humeur: "malin", geste: "montre-g", vers: [-0.6, 0] }] },
];

export default {
  exercice: 328, musique: "folie",
  titre: "Il gagne l'élection… et perd 🗳️", description: "60 voix contre 40. Être en tête du premier au dernier bulletin ? 1 chance sur 5 seulement. Pourquoi ? La preuve est à trouver sur ximaths.fr, exercice 328 👇", mots_cles: "#maths #probabilités #delegue #apprendresurtiktok",
  calcul: "P(A strictement en tête pendant tout le dépouillement) = (a − b)/(a + b) = 20/100 = 1/5 (comptage exact vérifié).",
  plans,
};

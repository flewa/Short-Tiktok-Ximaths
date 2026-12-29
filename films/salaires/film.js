// Exercice 348. Salaires 1500, 1600, 1650, 1700, 1800, 1900, 10 850 : total 21 000, moyenne 3 000, médiane 1 700. Six sont sous la moyenne.
const S = [1500, 1600, 1650, 1700, 1800, 1900, 10850], euro = (v) => String(Math.round(v)).replace(/(\d)(\d{3})$/, "$1 $2") + " €";
const X = (i) => 160 + i * 127, B = 862; // sept salariés, du plus petit au plus gros salaire
function salaires(o, ech, { moy, cache, or: med, patron = 1, corde } = {}) { // barres à l'échelle : ech pixels par millier d'euros
  const { c, txt, line, poly, COUL } = o; S.forEach((v, i) => { const h = Math.min(612, (v * (i === 6 ? patron : 1) * ech) / 1000); if (i === 6 && cache) return txt("?", X(i), 760, 150, "#fff", 0.2); o.boite(X(i) - 46, B - h, 92, h, 10, med && i === 3 ? COUL.or : i === 6 ? "#ff5a3c" : "#8fd0ff", 8); });
  ["Léo", "", "", "Mamie", "", "", "patron"].forEach((n, i) => n && !(cache && i === 6) && txt(n, X(i), 900, 36, "#fff", 0));
  if (moy) { const y = B - (moy * ech) / 1000; c.setLineDash([20, 12]); poly([[85, y], [995, y]]); line("#7ed957", 9); c.setLineDash([]); return y; }
}
const plans = [
  { ton: "excited", decor: "classe", dit: "Salaire moyen :|3 000 euros.|@pleure*Et Léo PLEURE !", camera: { de: 1.1, a: 1.02, choc: "pleure" },
    dessin: (o, t) => { o.txt("SALAIRE MOYEN", 540, 600, 84, "#e9f2ea", 0.12); o.txt("3 000 €", 540, 780, 200 + Math.sin(t * 6) * 8, o.COUL.or, 0.14); },
    dessus: (o, t) => { for (let i = 0; i < 10; i++) { const u = (t * 1.1 + i / 10) % 1, d = i % 2 ? 1 : -1; o.rond(540 + d * (44 + u * 190), 1120 - Math.sin(u * Math.PI) * 90 + u * 380, 15, "#8fd0ff", 5); } },
    qui: [{ p: "leo", x: 540, taille: 1.05, humeur: "panique", geste: "hausse", puis: { pleure: { geste: "ailes" } } }] },
  { ton: "curious", decor: "classe", dit: "@leo Lui gagne 1 500 euros.|@seul Il se croit|*le seul.", montre: [{ type: "carte", y: 700, large: 640, haut: "salaire de Léo", val: "1 500 €", coul: "ciel", des: "leo" }],
    qui: [{ p: "leo", x: 300, humeur: "inquiet", geste: "hausse", vers: [0.8, 0] }, { p: "mamie", x: 640, taille: 0.86, humeur: "neutre", des: "seul", vers: [-0.6, 0] }, { p: "max", x: 880, taille: 0.8, humeur: "neutre", des: "seul", vers: [-0.6, 0] }] },
  { ton: "mischievously", decor: "classe", dit: "@autres Mais sur 7 salariés,|@sixs*6 sont sous la moyenne !", camera: { choc: "sixs" },
    dessin: (o, t) => { o.panneau(230, 932); const y = salaires(o, 150, { moy: 3000, cache: true }); o.txt("moyenne 3 000 €", 540, y - 52, 62, o.COUL.vert, 0.2); for (let i = 0; i < 6; i++) o.cross(X(i), 535, 0.95 * o.ap(t, "sixs", i * 0.08), o.COUL.rouge, 17); },
    qui: [{ p: "leo", x: 290, humeur: "surpris", geste: "montre", vers: [0.4, -1] }, { p: "mamie", x: 780, humeur: "surpris", geste: "hausse", vers: [-0.4, -1] }] },
  { ton: "excited", decor: "classe", dit: "@coupable Le coupable ?|@patron*Le patron :|@montant*10 850 euros !", camera: { choc: "patron" },
    dessin: (o, t) => { const k = o.va(t, "patron", 0.6); o.panneau(230, 932); salaires(o, o.lerp(150, 56, k), { moy: 3000, cache: k <= 0, patron: k }); if (k > 0) o.dans(560, 370, o.ap(t, "montant"), 0, () => o.txt("10 850 €", 0, 0, 126, o.COUL.rouge, 0.2)); },
    qui: [{ p: "leo", x: 290, humeur: "neutre", geste: "reflechit", vers: [0.6, -1], puis: { patron: { humeur: "panique", geste: "designe", vers: [1, 0] } } }, { p: "marcel", x: 800, habit: "prof", taille: 1.08, humeur: "malin", geste: "hausse", des: "patron" }] },
  { ton: "curious", decor: "classe", dit: "@tire Un seul gros salaire|@moy*tire la moyenne|vers le haut.",
    dessin: (o, t) => { const k = o.va(t, "moy", 0.9), m = o.lerp(10150 / 6, 3000, k); o.panneau(230, 932); const y = salaires(o, 56, { moy: m, patron: o.va(t, "tire", 0.6) }); o.txt("moyenne : " + euro(m), 470, 490, 68, o.COUL.vert, 0.2); o.fleche(470, 665, 470, 665 - 90 * k, o.COUL.vert, 24); },
    qui: [{ p: "leo", x: 290, humeur: "surpris", vers: [0.4, -1] }, { p: "marcel", x: 800, habit: "prof", humeur: "content", geste: "saute" }] },
  { ton: "mischievously", decor: "classe", dit: "@regarde Regarde plutôt|@milieu le salaire du milieu :|@m17*1 700 euros.", camera: { choc: "m17" },
    dessin: (o, t) => { o.panneau(230, 932); salaires(o, 56, { or: t >= o.K.milieu }); const k = o.va(t, "milieu", 0.35); if (k > 0) { o.fleche(X(3), 535, X(3), 535 + 200 * k, o.COUL.or, 26); o.txt("3 gagnent moins", X(1), 700, 32, "#8fd0ff", 0); o.txt("3 gagnent plus", X(5) - 58, 700, 32, "#ff8a70", 0); } o.dans(X(3), 455, o.ap(t, "m17"), 0, () => o.txt("1 700 €", 0, 0, 130, o.COUL.or, 0.2)); },
    qui: [{ p: "mamie", x: 540, humeur: "malin", puis: { milieu: { humeur: "content", geste: "saute" } } }, { p: "leo", x: 235, taille: 0.88, humeur: "sourit", vers: [0.7, -0.4] }, { p: "marcel", x: 860, taille: 0.88, habit: "prof", humeur: "neutre", vers: [-0.7, -0.4] }] },
  { ton: "mischievously", decor: "soir", dit: "@double Le patron double sa paie.|@celle Et celle du milieu,|elle bouge ?|@appel À toi de trouver…|*et garde tes mouchoirs !",
    dessin: (o, t) => { if (t < o.K.appel) { o.panneau(230, 932); salaires(o, 28, { or: true, patron: 1 + o.va(t, "double", 0.7, 0.4) }); o.dans(X(6) - 130, 400, o.ap(t, "double", 0.6), 0, () => o.txt("× 2", 0, 0, 120, o.COUL.rouge, 0.2)); o.dans(X(3), 690, o.ap(t, "celle"), 0, () => o.txt("?", 0, 0, 190, o.COUL.or, 0.2)); } o.rappel(t, "Le patron double sa paie :", "le salaire du milieu bouge ?"); },
    qui: [{ p: "mamie", x: 300, humeur: "sourit", geste: "reflechit" }, { p: "marcel", x: 790, habit: "prof", humeur: "content", geste: "saute", puis: { appel: { geste: "hausse", humeur: "malin" } } }] },
];

export default {
  exercice: 348, musique: "enquete",
  titre: "6 sur 7 sous la moyenne 💸", description: "Salaire moyen : 3 000 €. Et pourtant 6 salariés sur 7 gagnent moins ! Que se passe-t-il si le patron double son salaire ? Réponse à trouver sur ximaths.fr, exercice 348 👇", mots_cles: "#maths #salaire #statistiques #apprendresurtiktok",
  calcul: "Salaires 1500, 1600, 1650, 1700, 1800, 1900, 10 850 : total 21 000, moyenne 3 000, médiane 1 700. Six sont sous la moyenne.",
  plans,
};

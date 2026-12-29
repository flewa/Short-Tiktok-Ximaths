// Exercice 530. n = 100, m = 37 : p = (37/100) × (1/37 + … + 1/99) = 0,3710, et 37 est bien le meilleur m. Au hasard : 1/100. À la limite, 1/e.
// 100 prétendants notés au hasard (mélange fixe) : barre = qualité. Le meilleur des 37 premiers fixe la barre à battre.
const NOTE = (() => { for (let g = 1; ; g++) { const h = (i) => { const s = Math.sin((i + 1) * 91.7 + g * 13.13) * 43758.5453; return s - Math.floor(s); }, r = Array.from({ length: 100 }, (_, i) => i).sort((a, b) => h(a) - h(b)), N = r.map((v) => v + 1), m = Math.max(...N.slice(0, 37)), c = N.findIndex((v, i) => i >= 37 && v > m); if (N[c] === 100 && c > 46 && c < 60 && m < 98) return { N, m, c }; } })();
function barres(o, vu, trait, choisi) { // vu : combien de prétendants déjà reçus
  const X = (i) => 105 + i * 8.75, H = (v) => 130 + v * 4.1; o.panneau(235, 985);
  NOTE.N.forEach((v, i) => { const c = o.c, on = i < vu, g = choisi && i === NOTE.c; c.fillStyle = g ? "#ffc93d" : !on ? "#39427a" : i < 37 ? "#9a9db3" : "#ff8a70"; c.fillRect(X(i) - (g ? 7 : 3), 950 - H(v), g ? 14 : 6.4, H(v)); });
  if (trait > 0) { const y = 950 - H(NOTE.m); o.c.setLineDash([18, 12]); o.poly([[90, y], [90 + 890 * trait, y]]); o.line("#fff", 7); o.c.setLineDash([]); } return { X, H };
}
const plans = [
  { ton: "excited", decor: "soir", dit: "Zoé dit NON|@n37 à 37 prétendants…|@expres*EXPRÈS !", camera: { de: 1.1, a: 1.02, choc: "expres" },
    dessin: (o, t) => { const n = Math.min(37, 1 + Math.floor(t * 14)); o.txt("NON !", 540, 470, 210 + Math.abs(Math.sin(t * 9)) * 26, o.COUL.rouge, 0.18); o.txt(n + (n > 1 ? " refusés" : " refusé"), 540, 660, 96, "#fff", 0.2); const L = ["max", "leo", "marcel", "papi", "prof"], d = 0.62; for (let j = 0; j < 9; j++) { const v = t - (j - 1) * d; if (v < -2.2 || v > d + 0.5) continue; const f = Math.max(0, v - 0.25); o.dans(700 - Math.min(0, v) * 380 + f * 900, 1650 - f * 1300, 1, f * 7, () => { o.perso({ p: L[j % 5], x: 0, y: 0, taille: 0.86, humeur: f > 0 ? "panique" : "content", geste: f > 0 ? "ailes" : "repos", vers: [-1, 0] }, t); if (f <= 0) o.fleur(-118, -310, 0.75, -0.3); }); } },
    qui: [{ p: "zoe", x: 285, taille: 1.12, humeur: "malin", geste: "designe", vers: [1, 0] }] },
  { ton: "curious", decor: "place", dit: "@cent Elle en verra 100,|@un un par un.|@non Refusé ?|@parti*Parti pour toujours !", camera: { choc: "parti" }, montre: [{ type: "carte", y: 600, haut: (t, K) => (t < K.un ? "elle en verra" : "prétendant"), val: (t, K) => (t < K.un ? "100" : t < K.non ? "n° 1" : "n° 2"), coul: "or", large: 560, des: "cent", secoue: "un" }],
    dessin: (o, t) => { const f = Math.max(0, t - o.K.parti); o.dans(790 + f * 900, 1650 - f * 1500, 1, f * 7, () => o.perso({ p: "marcel", x: 0, y: 0, taille: 0.95, humeur: t < o.K.non ? "content" : "panique", geste: f > 0 ? "ailes" : "repos", vers: [-1, 0] }, t)); if (t > o.K.non) o.dans(790, 950, o.ap(t, "non") * (f > 0.3 ? 0 : 1), -0.1, () => o.txt("NON", 0, 0, 110, o.COUL.rouge, 0.2)); },
    qui: [{ p: "zoe", x: 290, taille: 1.1, humeur: "sourit", vers: [1, 0], puis: { non: { geste: "designe", humeur: "malin" } } }] },
  { ton: "mischievously", decor: "place", dit: "@hasard Au hasard,|@une elle a 1 chance sur 100|@meilleur de choisir le meilleur.",
    dessin: (o, t, u) => { o.panneau(235, 985); for (let i = 0; i < 100; i++) o.pion(128 + (i % 10) * 91.5, 300 + Math.floor(i / 10) * 69, 0.72, i === 63 && t > o.K.une ? "#ffc93d" : "#8fd0ff", { couronne: i === 63 && t > o.K.une }); const j = Math.floor(t * 6) * 37 % 100; o.rond(128 + (j % 10) * 91.5, 300 + Math.floor(j / 10) * 69, 42, "rgba(255,90,60,0.35)", 0); },
    qui: [{ p: "zoe", x: 540, taille: 1.1, humeur: "dort", geste: "designe" }] },
  { ton: "excited", decor: "place", dit: "@refuse Alors elle refuse|les 37 premiers,|@comparer*juste pour comparer.",
    dessin: (o, t) => { const n = Math.floor(37 * o.seg(t, o.K.refuse + 0.2, o.K.comparer)); barres(o, n, o.va(t, "comparer", 0.6)); o.txt(n < 37 ? n + " refusés" : "37 refusés", 300, 300, 62, "#d5d7e6", 0); if (t < o.K.comparer) o.txt("plus c'est haut, mieux c'est", 660, 372, 40, "#fff", 0); if (t > o.K.comparer) o.dans(700, 460 - 0, o.ap(t, "comparer", 0.3), 0, () => o.txt("à battre", 0, -88, 60, "#fff", 0.2)); },
    qui: [{ p: "zoe", x: 300, taille: 1.1, humeur: "malin", geste: "reflechit", vers: [0.4, -1] }, { p: "papi", x: 800, humeur: "surpris", geste: "hausse", vers: [-0.5, -1] }] },
  { ton: "excited", decor: "place", dit: "@prend Puis elle prend|le premier|@bat*qui les bat tous !", camera: { choc: "bat" },
    dessin: (o, t) => { const n = 37 + Math.floor((NOTE.c - 37) * o.seg(t, o.K.prend, o.K.bat - 0.05)), q = t >= o.K.bat, { X, H } = barres(o, n, 1, q); if (q) { o.coeur(X(NOTE.c), 950 - H(100) - 60, 0.85 * o.ap(t, "bat") * (1 + 0.08 * Math.sin(t * 10))); } },
    qui: [{ p: "zoe", x: 300, taille: 1.1, humeur: "malin", geste: "montre", vers: [0.4, -1], puis: { bat: { humeur: "content", geste: "saute" } } }, { p: "max", x: 800, taille: 0.86, humeur: "neutre", vers: [-0.6, 0], puis: { bat: { humeur: "content", geste: "saute" } } }] },
  { ton: "excited", decor: "stade", dit: "@gagne Elle trouve le meilleur|@pct*37 fois sur 100 !", camera: { choc: "pct" },
    montre: [{ type: "carte", y: 590, large: 640, haut: "au hasard", val: "1 %", des: "gagne", jusqua: "pct" }, { type: "carte", y: 690, large: 700, taille: 1.2, haut: "avec sa méthode", val: "37 %", coul: "or", des: "pct" }, { type: "confettis", des: "pct" }],
    qui: [{ p: "zoe", x: 320, taille: 1.1, humeur: "malin", geste: "montre", puis: { pct: { humeur: "content", geste: "saute" } } }, { p: "max", x: 790, taille: 0.86, humeur: "sourit", puis: { pct: { humeur: "content", geste: "saute" } } }] },
  { ton: "mischievously", decor: "soir", dit: "@pareil 37 refusés,|@pct2 37 % :|@coin coïncidence ?|@appel À toi de trouver…|@dire*avant de dire non !", camera: { choc: "dire" },
    montre: [{ type: "carte", x: 295, y: 560, taille: 0.86, haut: "refusés", val: "37", coul: "or", des: "pareil", jusqua: "appel" }, { type: "carte", x: 785, y: 560, taille: 0.86, haut: "réussite", val: "37 %", coul: "or", des: "pct2", jusqua: "appel" }],
    dessin: (o, t) => o.rappel(t, "Refuser 37 sur 100, gagner à 37 % :", "pourquoi 37 ?"), dessus: (o, t) => { const f = Math.max(0, t - o.K.dire - 0.35); if (f <= 0) o.fleur(675, 1345, 0.75, -0.3); },
    qui: [{ p: "zoe", x: 290, taille: 1.1, humeur: "malin", geste: "repos", vers: [1, 0], puis: { dire: { geste: "designe" } } }, { p: "leo", x: 800, humeur: "content", vers: [-1, 0], puis: { dire: { humeur: "panique", geste: "ailes" } } }] },
];

export default {
  exercice: 530, musique: "espion",
  titre: "Elle dit NON 37 fois exprès 💔", description: "Refuser les 37 premiers, puis prendre le premier qui les bat tous : c'est la meilleure stratégie. Pourquoi 37 ? La preuve est à trouver sur ximaths.fr, exercice 530 👇", mots_cles: "#maths #amour #probabilités #apprendresurtiktok",
  calcul: "n = 100, m = 37 : p = (37/100) × (1/37 + … + 1/99) = 0,3710, et 37 est bien le meilleur m. Au hasard : 1/100. À la limite, 1/e.",
  plans,
};

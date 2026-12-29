// Exercice 80. Bayes : 0,99 × 0,01 / (0,99 × 0,01 + 0,05 × 0,99) = 1/6 exactement. Sur 1000 personnes : 9,9 vrais positifs (environ 10) et 49,5 fausses alertes (environ 50).
const PX = (i) => 118 + (i % 40) * 21.6, PY = (i) => 285 + Math.floor(i / 40) * 17.4; // 1000 personnes, 40 par rang
const MAL = new Set(Array.from({ length: 10 }, (_, i) => (i * 97 + 41) % 1000)), FAUX = new Set(); for (let i = 0; FAUX.size < 50; i++) { const n = (i * 193 + 17) % 1000; if (!MAL.has(n)) FAUX.add(n); }
function foule(o, t, malades, fausses) { // les positifs descendent dans le cadre
  const { c } = o; o.panneau(235, 985); o.boite(100, 748, 880, 206, 24, "#0f1430", 6); o.line("#fff", 4); o.txt("TESTS POSITIFS", 540, 784, 42, "#fff", 0); c.fillStyle = "#c9cdea"; for (let i = 0; i < 1000; i++) if (!(MAL.has(i) || FAUX.has(i))) { c.beginPath(); c.arc(PX(i), PY(i), 6.2, 0, 7); c.fill(); }
  const vole = (S, k, col, dec, z) => [...S].forEach((n, j) => { const q = o.io(o.seg(k, (j / S.size) * 0.5, (j / S.size) * 0.5 + 0.5)), on = k > 0 || (S === MAL && malades > -1), i = dec + j; o.rond(o.lerp(PX(n), 172 + (i % 20) * 38.7, q), o.lerp(PY(n), 836 + Math.floor(i / 20) * 41, q), on ? o.lerp(z, 14, q) : 6.2, on ? col : "#c9cdea", on ? 4 : 0); }); vole(MAL, malades, "#ff5a3c", 0, 11); vole(FAUX, fausses, "#ffb03a", 10, 9);
}
const huppe = (o, x, t, n = 1, y = 1640) => { const h = o.crane(y, t) + 26; for (let i = 0; i < n; i++) o.plume(x + (i - (n - 1) / 2) * 44, h, 0.8, (i - (n - 1) / 2) * 0.5 + Math.sin(t * 5 + i) * 0.1); };
const plans = [
  { ton: "excited", decor: "rue", dit: "Test positif :|Léo devient|@poulet*un POULET !", camera: { de: 1.1, a: 1.02, choc: "poulet" },
    dessin: (o, t) => { o.bulle(600, 530, 330, 270, 1, 430, 930); o.perso({ p: "leo", tenue: "poulet", x: 600, y: 745, taille: 0.66, humeur: "panique", geste: "ailes" }, t); },
    dessus: (o, t) => { huppe(o, 380, t, 1, 1610); o.dans(800, 1150, 1 + 0.06 * Math.sin(t * 9), 0.1, () => { o.boite(-190, -86, 380, 172, 24, "#fff", 12); o.txt("TEST", 0, -40, 48, o.INK, 0); o.txt("POSITIF", 0, 30, 82, "#e4472e", 0); }); },
    qui: [{ p: "leo", x: 380, humeur: "panique", geste: "ailes", vers: [0.6, -1] }] },
  { ton: "mischievously", decor: "cuisine", dit: "@reperes Le test repère|@p99*99 % des malades.|@adieu Léo fait ses adieux.", montre: [{ type: "carte", y: 660, large: 640, haut: "malades repérés", val: "99 %", coul: "or", des: "reperes" }],
    dessus: (o, t) => { huppe(o, 330, t, 1, 1580); if (t > o.K.adieu) for (let i = 0; i < 8; i++) { const u = (t * 1.1 + i / 8) % 1, d = i % 2 ? 1 : -1; o.rond(330 + d * (40 + u * 150), 1060 - Math.sin(u * Math.PI) * 70 + u * 330, 14, "#8fd0ff", 5); } },
    qui: [{ p: "leo", x: 330, humeur: "inquiet", geste: "hausse", puis: { adieu: { humeur: "panique", geste: "montre" } } }, { p: "mamie", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.8, 0] }] },
  { ton: "curious", decor: "classe", dit: "Mais Mamie compte.|@mille Sur 1000 personnes,|@dix*10 sont malades.|@trouve Le test les trouve.",
    dessin: (o, t) => { const { K } = o; if (t > K.mille - 0.15) foule(o, t, t < K.dix ? -1 : t < K.trouve ? 0 : o.seg(t, K.trouve, K.trouve + 1.0), 0); if (t > K.mille && t < K.dix) o.dans(540, 460, o.ap(t, "mille"), 0, () => o.txt("1000", 0, 0, 190, "#fff", 0.2)); if (t > K.dix && t < K.trouve) o.dans(540, 460, o.ap(t, "dix"), 0, () => o.txt("10 malades", 0, 0, 130, o.COUL.rouge, 0.2)); }, dessus: (o, t) => huppe(o, 790, t),
    qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "inquiet", vers: [-0.4, -1] }] },
  { ton: "curious", decor: "classe", dit: "@faux Mais il accuse aussi|@saines*50 personnes saines !", camera: { choc: "saines" },
    dessin: (o, t) => { foule(o, t, 1, o.seg(t, o.K.saines - 0.3, o.K.saines + 1.0)); if (t > o.K.saines) o.dans(540, 460, o.ap(t, "saines"), 0, () => o.txt("50 en trop !", 0, 0, 130, "#ffb03a", 0.2)); }, dessus: (o, t) => huppe(o, 790, t),
    qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "surpris", geste: "hausse", vers: [-0.4, -1] }] },
  { ton: "excited", decor: "classe", dit: "@total 60 positifs,|@vrais mais 10 vrais malades.|@donc Léo n'a|@six*qu'1 chance sur 6 !", camera: { choc: "six" },
    dessin: (o, t) => { const { K } = o; o.panneau(235, 985); for (let i = 0; i < 60; i++) { const m = i < 10, p = o.ap(t, "total", i * 0.006), att = t > K.vrais && !m ? "#6b5a3f" : m ? "#ff5a3c" : "#ffb03a"; o.pion(135 + (i % 10) * 90, 312 + Math.floor(i / 10) * 86, 0.86 * p * (m && t > K.vrais ? 1 + 0.1 * Math.sin(t * 9) : 1), att); } if (t >= K.six) o.carton(540, 640, 1.15 * o.ap(t, "six"), "Léo est malade :", "1 sur 6", o.COUL.or, 640); },
    dessus: (o, t) => huppe(o, 790, t), qui: [{ p: "mamie", x: 300, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "inquiet", vers: [-0.4, -1], puis: { six: { humeur: "content", geste: "montre-g" } } }] },
  { ton: "mischievously", decor: "soir", dit: "@pileq Et c'est 1 sur 6 pile !|Tu sais le calculer ?|@appel À toi de trouver…|@plumes*avant les plumes !", camera: { choc: "plumes" }, montre: [{ type: "carte", y: 560, large: 640, haut: "exactement", val: "1 sur 6", coul: "or", des: "pileq", jusqua: "appel" }],
    dessin: (o, t) => { o.rappel(t, "1 % de malades, 99 % repérés,", "5 % de fausses alertes"); }, dessus: (o, t) => huppe(o, 330, t, t < o.K.plumes ? 1 : 1 + Math.min(4, Math.ceil((t - o.K.plumes) * 5)), 1650),
    qui: [{ p: "leo", x: 330, humeur: "sourit", puis: { plumes: { humeur: "panique", geste: "ailes" } } }, { p: "mamie", x: 790, humeur: "malin", geste: "montre-g", vers: [-0.8, -0.4] }] },
];

export default {
  exercice: 80, musique: "complot",
  titre: "Il va devenir un poulet ?! 🐔", description: "Un test qui repère 99 % des malades… et pourtant Léo n'a qu'1 chance sur 6 d'être malade. 1 % de malades, 5 % de fausses alertes : le calcul est à trouver sur ximaths.fr, exercice 80 👇", mots_cles: "#maths #probabilités #prepa #apprendresurtiktok",
  calcul: "Bayes : 0,99 × 0,01 / (0,99 × 0,01 + 0,05 × 0,99) = 1/6 exactement. Sur 1000 personnes : 9,9 vrais positifs (environ 10) et 49,5 fausses alertes (environ 50).",
  plans,
};

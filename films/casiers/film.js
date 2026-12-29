// Exercice 28. Le casier k est touché une fois par diviseur de k. 6 : 1, 2, 3, 6 (4 fois, fermé). 9 : 1, 3, 9 (3 fois, ouvert). 144 : 15 diviseurs, donc ouvert (réponse à ne pas dévoiler).
const mur = (o, etat, special = true) => { for (let i = 0; i < 144; i++) { const n = i + 1, x = 112 + (i % 12) * 72, y = 250 + Math.floor(i / 12) * 57, q = n === 144 && special; o.casier(x, y, 64, 50, q ? "?" : n, q ? 0 : etat(n) ? 1 : 0, { col: q ? "#ffb000" : "#2f7fd6", z: q ? 40 : 21 }); } };
const apres = (n, e) => { let s = 0; for (let d = 1; d <= e; d++) if (n % d === 0) s ^= 1; return s; }; // état du casier n après le passage des élèves 1 à e
function gros(o, t, n, cue, fin) { // un casier en gros plan et les élèves qui le touchent
  const { K, txt, COUL, back, seg } = o, D = []; for (let d = 1; d <= n; d++) if (n % d === 0) D.push(d); const p = (K[fin] - K[cue]) / D.length, vus = D.filter((_, i) => t > K[cue] + (i + 0.15) * p).length, dep = t - (K[cue] + (vus - 0.85) * p), ouv = vus % 2 ? Math.min(1, dep / 0.12) : 1 - Math.min(1, dep / 0.12);
  o.casier(150, 330, 330, 520, n, vus ? ouv : 0, { z: 180, dit: vus > 0 }); txt("élèves", 740, 330, 58, "#fff", 0.2);
  D.forEach((d, i) => { const k = back(seg(t, K[cue] + (i + 0.15) * p, K[cue] + (i + 0.15) * p + 0.25)), h = 480 / D.length; if (k > 0) { const y = 430 + i * Math.min(130, h); o.dans(660, y, k, 0, () => { o.rond(0, 0, 50, COUL.or, 9); txt(String(d), 0, 3, 64, "#fff", 0.2); }); txt((i % 2 ? "ferme" : "ouvre"), 830, y, 52, i % 2 ? COUL.rouge : COUL.vert, 0.2); } });
}
const plans = [
  { ton: "excited", decor: "classe", dit: "144 élèves claquent|@casiers 144 casiers…|@chaos*c'est le CHAOS !", camera: { de: 1.1, a: 1.02, choc: "chaos" },
    dessin: (o, t) => mur(o, (n) => o.hash(n + Math.floor(t * 7 + o.hash(n) * 5) * 13) > 0.5, false),
    qui: [{ p: "zoe", x: 205, geste: "saute", humeur: "content" }, { p: "leo", x: 875, geste: "saute", humeur: "content" }, { p: "prof", x: 540, geste: "ailes", humeur: "panique", vers: [0, -1] }] },
  { ton: "curious", decor: "classe", dit: "@un Le premier élève|*les ouvre tous.",
    dessin: (o, t, u) => mur(o, (n) => (n - 1) % 12 < u * 7.5), qui: [{ p: "zoe", x: (t, K, u) => 150 + (t - K.un) * 340, geste: "court", humeur: "content", vers: [1, 0] }] },
  { ton: "curious", decor: "classe", dit: "@deux Le deuxième|change un casier sur deux.|@trois Le troisième,|un sur trois…|@suite*et ainsi de suite !",
    dessin: (o, t) => { const { K } = o, e = t < K.trois ? 2 : t < K.suite ? 3 : Math.min(100, 4 + Math.floor((t - K.suite) * 22)), a = e === 2 ? K.deux : e === 3 ? K.trois : 0; mur(o, (n) => apres(n, a && Math.floor((n - 1) / 12) > (t - a - 0.25) * 14 ? e - 1 : e)); o.txt("élève n° " + e, 540, 192, 74, o.COUL.or, 0.2); },
    qui: [{ p: "leo", x: (t, K) => 200 + (t - K.deux) * 330, geste: "court", humeur: "malin", jusqua: "trois" }, { p: "nina", x: (t, K) => 200 + (t - K.trois) * 400, geste: "court", humeur: "malin", des: "trois", jusqua: "suite" }, ...["max", "lila", "zoe", "marcel", "rose"].map((p, i) => ({ p, des: "suite", geste: "court", humeur: "content", x: (t, K) => -120 - i * 250 + (t - K.suite) * 1150 }))] },
  { ton: "mischievously", decor: "classe", dit: "@six Le casier 6|est touché 4 fois :|@ferme*FERMÉ !", camera: { choc: "ferme" }, dessin: (o, t) => gros(o, t, 6, "six", "ferme"),
    qui: [{ p: "zoe", x: 300, humeur: "sourit", geste: "montre", vers: [0.3, -1] }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.4, -1], puis: { ferme: { humeur: "surpris", geste: "hausse" } } }] },
  { ton: "excited", decor: "classe", dit: "@neuf Le casier 9,|3 fois :|@ouvert*OUVERT !", camera: { choc: "ouvert" }, dessin: (o, t) => gros(o, t, 9, "neuf", "ouvert"),
    qui: [{ p: "zoe", x: 300, humeur: "sourit", geste: "montre", vers: [0.3, -1], puis: { ouvert: { humeur: "content", geste: "saute" } } }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.4, -1], puis: { ouvert: { humeur: "content", geste: "saute" } } }] },
  { ton: "mischievously", decor: "soir", dit: "@quoi Et le casier 144 ?|@appel À toi de trouver…|*avant la sonnerie !", camera: { choc: "quoi" },
    dessin: (o, t) => { if (t < o.K.appel) { o.dans(540, 610, 1, Math.sin(t * 34) * 0.025, () => { o.plume(150, -60, 1.1, 1.3); o.casier(-180, -290, 360, 580, 144, 0, { z: 150, col: "#ffb000" }); }); } o.rappel(t, "Casier 144 :", "ouvert ou fermé ?"); },
    qui: [{ p: "prof", x: 285, humeur: "inquiet", geste: "reflechit", vers: [0.5, -1] }, { p: "zoe", x: 800, humeur: "malin", geste: "hausse", vers: [-0.5, -1], puis: { appel: { humeur: "panique", geste: "ailes" } } }] },
];

export default {
  exercice: 28, musique: "folie",
  titre: "144 casiers, 144 élèves 🚪", description: "Le premier élève ouvre tout, le deuxième change un casier sur deux, le troisième un sur trois… À la fin, le casier 144 est ouvert ou fermé ? Réponds en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 28 👇", mots_cles: "#maths #enigme #logique #apprendresurtiktok",
  calcul: "Le casier k est touché une fois par diviseur de k. 6 : 1, 2, 3, 6 (4 fois, fermé). 9 : 1, 3, 9 (3 fois, ouvert). 144 : 15 diviseurs, donc ouvert (réponse à ne pas dévoiler).",
  plans,
};

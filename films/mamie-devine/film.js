// Exercice 145. x ≡ 2 [5], x ≡ 3 [7], x ≡ 4 [9] : un seul nombre entre 0 et 314, 157 (réponse à ne pas dévoiler).
const foule = (o, t, y0 = 1010, n = 4) => { const C = ["#8fd0ff", "#ff8a70", "#7ed957", "#ffc93d", "#c9a4ff"]; for (let r = 0; r < n; r++) for (let i = 0; i < 12; i++) o.pion(50 + i * 89 + (r % 2) * 44, y0 + r * 84 - Math.abs(Math.sin(t * 7 + i * 1.3 + r)) * 22, 1.15, C[(i * 3 + r) % 5]); };
function rangs(o, t, u, m, reste, cue) { // rangs de m, puis ceux qui restent
  const p = Math.min(128, 860 / m), X = (i) => 540 + (i - (m - 1) / 2) * p, z = Math.min(1.15, p / 70); o.panneau(235, 985); o.txt("par " + m, 540, 306, 84, "#fff", 0);
  for (let r = 0; r < 3; r++) for (let i = 0; i < m; i++) { const k = o.back(o.seg(u, 0.05 + r * 0.12 + i * 0.02, 0.3 + r * 0.12 + i * 0.02)); if (k > 0) o.pion(X(i), 420 + r * 100, z * k); }
  for (let q = 0; q < 3; q++) o.rond(540, 690 + q * 24, 7, "#fff", 0);
  const k = o.ap(t, cue); for (let i = 0; i < reste; i++) if (k > 0) o.pion(X(i), 830 - Math.abs(Math.sin(t * 8 + i)) * 20, z * k, "#ffc93d"); o.dans(m === 5 ? 700 : 740, 905, k, 0, () => o.txt("reste " + reste, 0, 0, 92, o.COUL.or, 0.2));
}
const COMPTE = (n, k) => (k < 1 || n % 5 === 2) && (k < 2 || n % 7 === 3) && (k < 3 || n % 9 === 4);
const MELE = (() => { for (let m = 50; ; m++) { const L = Array.from({ length: 314 }, (_, i) => i + 1).sort((a, b) => ((a * m) % 317) - ((b * m) % 317)), i = L.findIndex((n) => COMPTE(n, 3)), l = Math.floor(i / 21), k = i % 21; if (l > 5 && l < 9 && k > 12 && k < 17) return L; } })(); // places mélangées : la réponse ne se lit pas à l'écran
const plans = [
  { ton: "excited", decor: "stade", dit: "Mamie devine|combien ils sont…|@sans*SANS LES COMPTER !", camera: { de: 1.12, a: 1.02, choc: "sans" },
    dessin: (o, t) => { foule(o, t); o.txt("?", 540, 700, 330 + Math.sin(t * 7) * 24, o.COUL.or, 0.12); },
    dessus: (o) => { o.dans(330, 1168, 1, -0.05, () => { o.boite(-112, -24, 224, 48, 12, "#e4472e", 9); }); },
    qui: [{ p: "mamie", x: 330, humeur: "content", geste: "designe" }, { p: "leo", x: 820, humeur: "surpris", geste: "hausse", vers: [-0.8, 0] }] },
  { ton: "curious", decor: "stade", dit: "@par5 Elle les range par 5 :|@cinq*il en reste 2.", dessin: (o, t, u) => rangs(o, t, u, 5, 2, "cinq"), qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.4, -1] }] },
  { ton: "curious", decor: "stade", dit: "@par7 Par 7 :|@sept*il en reste 3.", dessin: (o, t, u) => rangs(o, t, u, 7, 3, "sept"), qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.4, -1] }] },
  { ton: "curious", decor: "stade", dit: "@par9 Par 9 :|@neuf*il en reste 4.", dessin: (o, t, u) => rangs(o, t, u, 9, 4, "neuf"), qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.4, -1] }] },
  { ton: "excited", decor: "stade", dit: "@annonce Mamie annonce|le nombre EXACT !|@recompte Léo recompte…|@raison*elle a RAISON !", camera: { choc: "raison" },
    dessin: (o, t) => { foule(o, t); if (t < o.K.recompte) o.dans(540, 700, o.ap(t, "annonce", 0.15), 0, () => o.txt("? ? ?", 0, 0, 170, o.COUL.or, 0.18)); else if (t < o.K.raison) { const n = 1 + Math.floor((t - o.K.recompte) * 34); o.txt(`${n}, ${n + 1}, ${n + 2}…`, 540, 700, 92, "#fff", 0.2); } else { o.coche(540, 700, 2.6 * o.ap(t, "raison")); } },
    qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", puis: { raison: { humeur: "content", geste: "saute" } } }, { p: "leo", x: 790, humeur: "neutre", vers: [-0.8, 0], puis: { recompte: { humeur: "epuise", geste: "traine" }, raison: { humeur: "panique", geste: "ailes" } } }] },
  { ton: "mischievously", decor: "stade", dit: "@secret En dessous de 315,|@seul*un SEUL nombre|colle avec tout.", camera: { choc: "seul" },
    dessin: (o, t) => { const { K } = o, p = Math.max(0.3, (K.seul - K.secret) / 3.2), e = Math.min(3, Math.floor((t - K.secret) / p)); o.panneau(235, 985); o.txt(["tous les nombres jusqu'à 314", "par 5, reste 2", "… et par 7, reste 3", "… et par 9, reste 4 : un seul !"][Math.max(0, e)], 540, 305, 54, e ? o.COUL.or : "#fff", 0); MELE.forEach((n, i) => { const x = 128 + (i % 21) * 41.2, y = 375 + Math.floor(i / 21) * 40, ok = COMPTE(n, e); if (ok && e === 3) return; o.rond(x, y, ok ? 15 : 6, ok ? "#8fd0ff" : "#3d4778", ok ? 4 : 0); }); const i = MELE.findIndex((n) => COMPTE(n, 3)); if (e === 3) { const k = o.ap(t, K.secret + 3 * p); o.dans(128 + (i % 21) * 41.2, 375 + Math.floor(i / 21) * 40, k * (1 + 0.08 * Math.sin(t * 9)), 0, () => { o.rond(0, 0, 70, o.COUL.or, 12); o.txt("?", 0, 4, 104, "#fff", 0.2); }); } },
    qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 790, humeur: "surpris", geste: "hausse", vers: [-0.4, -1] }] },
  { ton: "mischievously", decor: "soir", dit: "@lequel Lequel ?|@appel À toi de trouver…|*sans compter !",
    dessin: (o, t) => { if (t < o.K.appel) [[5, 2], [7, 3], [9, 4]].forEach(([m, r], i) => o.carton(540, 330 + i * 235, 0.88 * o.ap(t, "lequel", -0.1 + i * 0.1), "par " + m, "reste " + r, o.COUL.or, 620)); o.rappel(t, "par 5 reste 2, par 7 reste 3,", "par 9 reste 4, moins de 315"); },
    qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre" }, { p: "leo", x: 790, humeur: "inquiet", geste: "reflechit", vers: [-0.6, 0] }] },
];

export default {
  exercice: 145, musique: "espion",
  titre: "Elle devine combien ils sont 🤯", description: "Par 5, il en reste 2. Par 7, il en reste 3. Par 9, il en reste 4. Ils sont moins de 315 : combien exactement ? Ta réponse en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 145 👇", mots_cles: "#maths #enigme #devinette #apprendresurtiktok",
  calcul: "x ≡ 2 [5], x ≡ 3 [7], x ≡ 4 [9] : un seul nombre entre 0 et 314, 157 (réponse à ne pas dévoiler).",
  plans,
};

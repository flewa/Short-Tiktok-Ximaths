// Exercice 77. 7^2026 a 1713 chiffres. Derniers chiffres : 7, 9, 3, 1, puis la boucle recommence. 2026 = 4 × 506 + 2, donc 9 (réponse à ne pas dévoiler).
const NB = String(7n ** 2026n), COL = { 7: "#ff5a3c", 9: "#8fd0ff", 3: "#7ed957", 1: "#ffc93d" };
function nombre({ c, txt }, v, xd, y, z, k = 1) { // nombre aligné à droite, dernier chiffre en couleur
  if (k <= 0) return; const s = String(v); c.font = `800 ${z}px Montserrat`; const w = c.measureText(s.slice(-1)).width, w0 = c.measureText(s.slice(0, -1)).width;
  if (w0) txt(s.slice(0, -1), xd - w - w0 / 2 - 4, y, z, "#e9f2ea", 0.12); txt(s.slice(-1), xd - w / 2, y, z * (0.7 + 0.5 * k), COL[s.slice(-1)], 0.2);
}
function roue({ c, txt, line, INK, rond, poly }, x, y, r, tour, cache) { // 4 cases 7, 9, 3, 1 et une flèche en haut
  ["7", "9", "3", "1"].forEach((q, i) => { const a = tour + (i * Math.PI) / 2 - Math.PI / 2; c.beginPath(); c.moveTo(x, y); c.arc(x, y, r, a - Math.PI / 4, a + Math.PI / 4); c.closePath(); c.fillStyle = cache ? (i % 2 ? "#5b6bd6" : "#7f8df0") : COL[q]; c.fill(); line(INK, 11); txt(cache ? "?" : q, x + Math.cos(a) * r * 0.62, y + Math.sin(a) * r * 0.62, r * 0.46, "#fff", 0.2); });
  rond(x, y, r * 0.16, "#fff", 9); poly([[x - 38, y - r - 52], [x + 38, y - r - 52], [x, y - r + 26]], true); c.fillStyle = "#fff"; c.fill(); line(INK, 10);
}
const plans = [
  { ton: "excited", decor: "classe", dit: "Mamie bat|une calculatrice…|@sans*SANS CALCULER !", camera: { de: 1.12, a: 1.03, choc: "sans" },
    dessin: (o, t) => { o.calculatrice(540 + Math.sin(t * 40) * 7, 690, 1.12, t * 3 % 1 < 0.6 ? "ERREUR" : "", t, { fumee: 1, r: Math.sin(t * 31) * 0.04 }); },
    qui: [{ p: "mamie", x: 285, humeur: "malin", geste: "montre", vers: [0.8, -0.4], puis: { sans: { humeur: "content", geste: "saute" } } }, { p: "leo", x: 800, humeur: "panique", geste: "ailes", vers: [-0.8, -0.8] }] },
  { ton: "curious", decor: "classe", dit: "@sept Prends 2026 fois|le chiffre 7,|@tout*et multiplie tout.",
    dessin: (o, t, u) => { const { txt, seg, ap, COUL } = o, n = Math.floor(36 * seg(u, 0.1, 2.2)) + 1; for (let i = 0; i < Math.min(n, 30); i++) txt("7", 200 + (i % 6) * 136, 530 + Math.floor(i / 6) * 92, 76, "#e9f2ea", 0.1); for (let i = 0; i < Math.min(n - 1, 30); i++) if (i % 6 < 5) txt("×", 268 + (i % 6) * 136, 530 + Math.floor(i / 6) * 92, 46, "#a9cdb4", 0.1); const k = ap(t, "sept", 0.25); o.dans(540, 330, k, 0, () => { o.boite(-300, -78, 600, 156, 36, "#1b2350", 14); txt("2026 fois", 0, 4, 100, COUL.or, 0); }); },
    qui: [{ p: "mamie", x: 300, humeur: "malin", geste: "montre" }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.5, -1], puis: { tout: { humeur: "inquiet", geste: "hausse" } } }] },
  { ton: "excited", decor: "classe", dit: "@res Résultat :|@long*1 713 chiffres !", camera: { choc: "long" }, montre: [{ type: "carte", y: 720, haut: "ce nombre a", val: "1 713 chiffres", coul: "or", large: 800, des: "long" }],
    dessin: ({ c, txt }, t, u) => { c.save(); c.beginPath(); c.rect(150, 494, 786, 474); c.clip(); for (let l = 0; l < 9; l++) txt(NB.slice(l * 41 + Math.floor(u * 16), l * 41 + 26 + Math.floor(u * 16)), 543, 520 + l * 54, 50, l % 2 ? "#bfe0c8" : "#e9f2ea", 0); c.restore(); },
    qui: [{ p: "leo", x: 540, humeur: "panique", geste: "ailes", vers: [0, -1] }] },
  { ton: "mischievously", decor: "classe", dit: "@der Mamie veut juste|@le*le DERNIER chiffre.",
    dessin: (o, t) => { const { txt, COUL, ap } = o; txt("…" + NB.slice(-8, -1), 455, 730, 96, "#e9f2ea", 0.14); const k = 1 + 0.09 * Math.sin(t * 9); o.dans(818, 730, k * (0.6 + 0.4 * ap(t, "le")), 0, () => { o.boite(-68, -84, 136, 168, 24, COUL.or, 12); txt("?", 0, 4, 128, "#fff", 0.2); }); },
    qui: [{ p: "mamie", x: 560, humeur: "malin", geste: "montre", vers: [0.8, -1] }] },
  { ton: "curious", decor: "classe", dit: "@reg Regarde :|@liste*7, 9, 3, 1…|@encore et ça recommence !|@bis*7, 9, 3, 1…",
    dessin: (o, t) => { const { K, seg, back } = o, L = [7, 49, 343, 2401, 16807, 117649, 823543, 5764801], n = (K.encore - K.liste) / 4.4, q = Math.min(0.42, (K.encore + 1.2 - K.bis + 1.6) / 5); L.forEach((v, i) => { const a = i < 4 ? K.liste + i * n : Math.max(K.encore + 0.1, K.bis - 0.35) + (i - 4) * Math.max(0.24, q); nombre(o, v, i < 4 ? 430 : 890, 545 + (i % 4) * 116, 82, back(seg(t, a, a + 0.25))); }); },
    qui: [{ p: "mamie", x: 300, humeur: "malin", geste: "montre", vers: [0.6, -1] }, { p: "leo", x: 790, humeur: "neutre", geste: "reflechit", vers: [-0.3, -1], puis: { encore: { humeur: "surpris", geste: "hausse" } } }] },
  { ton: "excited", decor: "classe", dit: "@roue Une boucle de 4.|@plus*Plus rien à calculer !",
    dessin: (o, t, u) => { roue(o, 540, 640, 250, -u * u * 3.2 - u * 2); },
    qui: [{ p: "mamie", x: 275, humeur: "content", geste: "saute" }, { p: "leo", x: 810, humeur: "surpris", geste: "hausse", vers: [-0.5, -1] }] },
  { ton: "mischievously", decor: "soir", dit: "@fin Alors,|quel est le dernier chiffre ?|@appel À toi de trouver…|*sans calculatrice !",
    dessin: (o, t, u) => { if (t < o.K.appel) { roue(o, 540, 620, 235, -9 * (1 - Math.exp(-2.2 * u)) + 0.78, true); o.txt("7 × 7 × 7 × …  2026 fois", 540, 268, 66, "#fff", 0.2); } o.rappel(t, "7 × 7 × 7 × …  2026 fois", "dernier chiffre = ?"); },
    qui: [{ p: "mamie", x: 310, humeur: "malin", geste: "montre" }, { p: "leo", x: 780, humeur: "inquiet", geste: "reflechit", puis: { appel: { humeur: "panique", geste: "ailes" } } }] },
];

export default {
  exercice: 77, musique: "singes",
  titre: "Mamie bat la calculatrice 🧮", description: "2026 fois le chiffre 7, multipliés entre eux. Quel est le DERNIER chiffre du résultat ? Écris-le en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 77 👇", mots_cles: "#maths #2026 #calculmental #apprendresurtiktok",
  calcul: "7^2026 a 1713 chiffres. Derniers chiffres : 7, 9, 3, 1, puis la boucle recommence. 2026 = 4 × 506 + 2, donc 9 (réponse à ne pas dévoiler).",
  plans,
};

// Exercice 122. P(20 lancers sans 6) = (5/6)^20 = 2,6 % : rare mais possible. Loi géométrique : P(X > n+k | X > n) = P(X > k).
const RATES = [3, 1, 5, 2, 4, 4, 1, 3, 2, 5, 1, 5, 3, 2, 4, 1, 2, 5, 3, 4]; // les 20 lancers sans 6
const rates = (o, n, y, z = 1, f) => { for (let i = 0; i < n; i++) { const q = f ? f(i) : 1; if (q > 0) { o.c.save(); o.c.globalAlpha = Math.min(1, q); o.de(140 + (i % 10) * 89, y + Math.floor(i / 10) * 92, 0.36 * z, RATES[i], { col: "#d9d6e4" }); o.c.restore(); } } };
const plans = [
  { ton: "excited", decor: "cuisine", dit: "Léo rate son 6|pour la 20e fois…|@craque*il CRAQUE !", camera: { de: 1.12, a: 1.02, choc: "craque" },
    dessin: (o, t) => { rates(o, 20, 290); const v = Math.max(0, 1 - t / 0.9); o.de(540 + v * 260, 690 - Math.abs(Math.sin(v * 7)) * 160 * v, 1.35, v > 0 ? 1 + (Math.floor(t * 14) % 5) : 4, { r: v * 9 }); o.dans(845, 690, o.ap(t, 1.0), 0, () => o.cross(0, 0, 2.4, o.COUL.rouge, 26)); },
    qui: [{ p: "leo", x: 540, humeur: "panique", geste: "ailes", vers: [0, -1], puis: { craque: { geste: "saute" } } }] },
  { ton: "mischievously", decor: "cuisine", dit: "Il se dit :|le prochain,|@sur*c'est FORCÉMENT un 6 !",
    dessin: (o, t, u) => { o.bulle(590, 520, 330, 230, o.back(o.seg(u, 0.05, 0.4)), 430, 950); if (u > 0.3) o.de(590, 520, 1.45 * o.back(o.seg(u, 0.3, 0.6)) * (1 + 0.05 * Math.sin(t * 8)), 6, { col: "#ffe08a", bord: "#e0a52a", r: Math.sin(t * 4) * 0.12 }); },
    qui: [{ p: "leo", x: 360, humeur: "malin", geste: "reflechit", vers: [0.6, -1], puis: { sur: { humeur: "content", geste: "saute" } } }] },
  { ton: "curious", decor: "cuisine", dit: "@neuf Mamie prend|un dé tout neuf.|@duel Qui aura son 6|*en premier ?", camera: { choc: "duel" },
    dessin: (o, t) => { o.de(300, 560, 1.25, 4, { col: "#cfcbd9", bord: "#9c97ab", r: -0.1 }); o.txt("20 ratés", 300, 760, 62, o.COUL.rouge, 0.2); const k = o.ap(t, "neuf", 0.3); o.de(780, 560, 1.25 * k, 5, { r: 0.1 }); o.dans(780, 760, k, 0, () => o.txt("tout neuf", 0, 0, 62, o.COUL.vert, 0.2)); o.dans(540, 560, o.ap(t, "duel"), 0, () => o.txt("VS", 0, 0, 120, o.COUL.or, 0.22)); },
    qui: [{ p: "leo", x: 300, humeur: "malin", vers: [0.8, 0], puis: { duel: { geste: "designe" } } }, { p: "mamie", x: 780, humeur: "malin", geste: "montre", vers: [-0.8, 0] }] },
  { ton: "excited", decor: "cuisine", dit: "@egal Aucun n'a d'avance !|@chance 1 chance sur 6|@deux*pour les deux.", camera: { choc: "egal" },
    montre: [{ type: "carte", x: 290, y: 780, taille: 0.86, haut: "Léo", val: "1 sur 6", coul: "or", des: "chance" }, { type: "carte", x: 790, y: 780, taille: 0.86, haut: "Mamie", val: "1 sur 6", coul: "or", des: "chance" }],
    dessin: (o, t) => { o.de(290, 480, 1.15, 4, { col: "#cfcbd9", bord: "#9c97ab" }); o.de(790, 480, 1.15, 5); o.dans(540, 480, o.ap(t, "egal", 0.1), 0, () => o.txt("=", 0, 0, 220, "#fff", 0.2)); },
    qui: [{ p: "leo", x: 300, humeur: "panique", geste: "hausse" }, { p: "mamie", x: 780, humeur: "content", geste: "saute" }] },
  { ton: "mischievously", decor: "cuisine", dit: "@oubli Le dé|ne se souvient|@rien*de RIEN.", camera: { choc: "rien" },
    dessin: (o, t) => { rates(o, 20, 290, 1, (i) => 1 - o.seg(t, o.K.oubli + 0.2 + i * 0.06, o.K.oubli + 0.6 + i * 0.06)); o.de(540, 700, 1.9, 1, { visage: t, r: Math.sin(t * 3) * 0.12 }); },
    qui: [{ p: "leo", x: 230, humeur: "surpris", vers: [0.8, -1], geste: "hausse" }, { p: "mamie", x: 850, humeur: "malin", vers: [-0.8, -1] }] },
  { ton: "mischievously", decor: "soir", dit: "@preuve Tu sais le prouver ?|@appel À toi de trouver…|Léo, lui,|@lance*lance encore !",
    dessin: (o, t) => { const { K } = o; if (t < K.appel) { o.de(540, 600, 1.7 * o.ap(t, "preuve", -0.1), 1, { visage: t, r: Math.sin(t * 3) * 0.1 }); } o.rappel(t, "Après 20 échecs, toujours", "1 chance sur 6 : prouve-le !"); },
    dessus: (o, t) => { if (t >= o.K.lance - 0.1) { const v = Math.max(0, 1 - (t - o.K.lance) / 0.8); o.de(690 + (1 - v) * 90, 1580 - Math.abs(Math.sin(v * 6)) * 260 * v, 0.8, v > 0 ? 1 + (Math.floor(t * 14) % 5) : 2, { r: v * 9 }); } },
    qui: [{ p: "leo", x: 400, humeur: "epuise", geste: "traine", puis: { appel: { humeur: "inquiet", geste: "repos" }, lance: { humeur: "panique", geste: "designe" } } }] },
];

export default {
  exercice: 122, musique: "hyperfun",
  titre: "20 lancers et toujours pas de 6 🎲", description: "« Ça fait 20 fois, le 6 va forcément tomber ! » Non. Le dé ne se souvient de rien, et ça se démontre : ximaths.fr, exercice 122 👇", mots_cles: "#maths #probabilités #hasard #apprendresurtiktok",
  calcul: "P(20 lancers sans 6) = (5/6)^20 = 2,6 % : rare mais possible. Loi géométrique : P(X > n+k | X > n) = P(X > k).",
  plans,
};

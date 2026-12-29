// Exercice 23. Marche symétrique partant de 3, arrêtée en 0 ou 10 : P(atteindre 10) = 3/10, P(ruine) = 7/10.
function escalier(o, pos, t, humeur = "malin", geste = "repos") { // marches de 0 à 10 euros
  const { txt, COUL, boite } = o, X = (i) => 118 + i * 84, Y = (i) => 880 - i * 44;
  for (let i = 0; i <= 10; i++) { boite(X(i) - 41, Y(i), 82, 960 - Y(i), 8, i === 0 ? "#c8361f" : i === 10 ? "#4fae35" : "#3a4580", 7); txt(String(i), X(i), Y(i) + 42, 46, "#fff", 0.16); }
  const a = Math.floor(pos), f = pos - a; o.perso({ p: "leo", x: X(pos), y: Y(a) - 44 * f - Math.sin(f * Math.PI) * 40 + 2, taille: 0.3, humeur, geste }, t); return { X, Y };
}
const plans = [
  { ton: "excited", decor: "plateau", dit: "Léo attaque|le casino…|@trois_e*avec 3 euros !", camera: { de: 1.12, a: 1.02, choc: "trois_e" },
    dessin: (o, t) => { o.txt("CASINO", 538, 610, 118, Math.floor(t * 4) % 2 ? o.COUL.or : "#fff", 0.16); for (let i = 0; i < 3; i++) o.piece(400 + i * 138, 800 - Math.abs(Math.sin(t * 5 + i)) * 60, 58, t * 5 + i); },
    qui: [{ p: "marcel", x: 800, taille: 1.22, habit: "prof", humeur: "malin", geste: "hausse", vers: [-1, 0.4] }, { p: "leo", x: 270, taille: 0.92, humeur: "malin", geste: "designe", vers: [1, -0.5], puis: { trois_e: { geste: "saute", humeur: "content" } } }] },
  { ton: "curious", decor: "plateau", dit: "@pile Pile,|@gagne il gagne 1 euro.|@face Face,|@perd*il perd 1 euro.",
    dessin: (o, t) => { const { K, txt, COUL } = o, f = t >= K.face, a = f ? K.face : K.pile, v = Math.max(0, 1 - (t - a) / 0.45); o.piece(540, 610 - Math.sin(v * Math.PI) * 130, 150, v * 16, f ? "FACE" : "PILE"); const k = o.ap(t, f ? "perd" : "gagne"); o.dans(540, 850, k, 0, () => txt(f ? "− 1 €" : "+ 1 €", 0, 0, 150, f ? COUL.rouge : COUL.vert, 0.2)); },
    qui: [{ p: "leo", x: 270, humeur: "sourit", vers: [0.6, -1], puis: { gagne: { humeur: "content", geste: "saute" }, face: { humeur: "neutre", geste: "repos" }, perd: { humeur: "inquiet", geste: "hausse" } } }, { p: "marcel", x: 810, habit: "prof", humeur: "malin", vers: [-0.6, -1] }] },
  { ton: "curious", decor: "plateau", dit: "@stop Il s'arrête|@dix à 10 euros…|@zero*ou RUINÉ !", camera: { choc: "zero" },
    dessin: (o, t) => { const { K, lerp, va } = o, p = t < K.dix ? 3 : t < K.zero ? lerp(3, 10, va(t, "dix", 0.75)) : lerp(10, 0, va(t, "zero", 0.7)); o.panneau(240, 985, 1, 55, 1025); escalier(o, p, t, t > K.zero ? "panique" : "malin"); o.dans(330, 400, o.ap(t, "dix"), 0, () => o.txt("10 € : gagné !", 60, 0, 66, o.COUL.vert, 0.2)); o.dans(330, 500, o.ap(t, "zero"), 0, () => o.txt("0 € : ruiné !", 40, 0, 66, o.COUL.rouge, 0.2)); },
    qui: [{ p: "marcel", x: 540, y: 1680, habit: "prof", humeur: "malin", geste: "hausse", vers: [0, -1] }] },
  { ton: "mischievously", decor: "plateau", dit: "@moitie Le jeu est équitable.|@chance Donc une chance sur deux ?|@rate*RATÉ !", camera: { choc: "rate" },
    montre: [{ type: "carte", y: 700, haut: "chance de gagner", val: "1 sur 2 ?", large: 640, des: "chance" }, { type: "croix", x: 540, y: 700, taille: 2.6, des: "rate" }],
    dessin: (o, t) => { if (t < o.K.chance) o.piece(540, 700, 150, t * 6, "PILE"); },
    qui: [{ p: "leo", x: 290, humeur: "malin", geste: "reflechit", vers: [0.5, -1], puis: { rate: { humeur: "panique", geste: "ailes" } } }, { p: "marcel", x: 800, habit: "prof", humeur: "malin", vers: [-0.6, -0.4], puis: { rate: { humeur: "content", geste: "saute" } } }] },
  { ton: "excited", decor: "plateau", dit: "@bas La ruine|est à 3 pas.|@haut La victoire,|@sept*à 7 pas !", camera: { choc: "sept" },
    dessin: (o, t) => { const { lerp, va, txt, COUL } = o; o.panneau(240, 985, 1, 55, 1025); const { X, Y } = escalier(o, 3, t, t > o.K.haut ? "inquiet" : "neutre"), b = va(t, "bas", 0.5), h = va(t, "haut", 0.9); o.fleche(X(3) - 50, Y(3) - 80, lerp(X(3) - 50, X(0) - 20, b), lerp(Y(3) - 80, Y(0) - 60, b), COUL.rouge); if (b > 0.5) txt("3 pas", 175, 660, 66, COUL.rouge, 0.2); o.fleche(X(3) + 50, Y(3) - 110, lerp(X(3) + 50, X(10) - 30, h), lerp(Y(3) - 110, Y(10) - 70, h), COUL.vert); if (h > 0.6) txt("7 pas", 530, 400, 92, COUL.vert, 0.2); },
    qui: [{ p: "marcel", x: 540, y: 1680, habit: "prof", humeur: "malin", geste: "hausse", vers: [0, -1] }] },
  { ton: "excited", decor: "plateau", dit: "@fin Il finit gagnant|@trois*3 fois sur 10 !", camera: { choc: "trois" },
    dessin: (o, t, u) => { o.panneau(235, 985, 1, 55, 1025); for (let i = 0; i < 10; i++) { const k = o.back(o.seg(u, 0.05 + i * 0.05, 0.3 + i * 0.05)), g = i < 3; if (k > 0) o.perso({ p: "leo", x: 165 + (i % 5) * 188, y: 555 + Math.floor(i / 5) * 340, taille: 0.37 * k, humeur: g ? "content" : "epuise", geste: g ? "saute" : "hausse" }, t + i * 0.17); if (t > o.K.trois) o.dans(165 + (i % 5) * 188, 592 + Math.floor(i / 5) * 340, o.ap(t, "trois", i * 0.04), 0, () => o.txt(g ? "10 €" : "0 €", 0, 0, 46, g ? o.COUL.vert : o.COUL.rouge, 0.2)); } },
    qui: [{ p: "marcel", x: 540, y: 1700, habit: "prof", humeur: "content", geste: "hausse" }] },
  { ton: "mischievously", decor: "soir", dit: "@e3 3 euros,|@e10 3 sur 10…|hasard ?|@appel À toi de trouver…|*avant d'être ruiné !",
    montre: [{ type: "carte", x: 300, y: 560, taille: 0.86, haut: "il a", val: "3 €", coul: "or", des: "e3", jusqua: "appel" }, { type: "carte", x: 780, y: 560, taille: 0.86, haut: "il gagne", val: "3 sur 10", coul: "or", des: "e10", jusqua: "appel" }],
    dessin: (o, t) => { if (t < o.K.appel) o.dans(540, 560, o.ap(t, "e10", 0.15), 0, () => o.txt("=", 0, 0, 130, "#fff", 0.2)); o.rappel(t, "Départ 3 €, arrêt à 0 ou 10 € :", "pourquoi 3 chances sur 10 ?"); },
    qui: [{ p: "leo", x: 540, humeur: "epuise", geste: "hausse", puis: { appel: { humeur: "malin", geste: "designe" } } }] },
];

export default {
  exercice: 23, musique: "fouine",
  titre: "3 euros contre le casino 🎰", description: "Un jeu 100 % équitable… et pourtant Léo finit ruiné 7 fois sur 10. Pourquoi ? La preuve est à trouver sur ximaths.fr, exercice 23 👇", mots_cles: "#maths #probabilités #casino #apprendresurtiktok",
  calcul: "Marche symétrique partant de 3, arrêtée en 0 ou 10 : P(atteindre 10) = 3/10, P(ruine) = 7/10.",
  plans,
};

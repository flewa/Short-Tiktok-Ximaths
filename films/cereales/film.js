// Exercice 109. Dernière image : probabilité 1/6 par paquet, donc 6 paquets en moyenne. Total : 6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1 = 14,7 (réponse à ne pas dévoiler).
const rangee = (o, y, s, k = () => 1, seul = -1, t = 0) => { for (let i = 0; i < 6; i++) { const q = k(i); if (q > 0) o.paquet(165 + i * 150, y - (i === seul ? Math.abs(Math.sin(t * 7)) * 34 : 0), s * q, i === seul ? 0 : 2 + (i % 2) * 0, i === seul ? Math.sin(t * 9) * 0.08 : 0); } };
const plans = [
  { ton: "excited", decor: "cuisine", dit: "Mamie dévore|tout le rayon céréales…|@une*pour UNE image !", camera: { de: 1.12, a: 1.02, choc: "une" },
    dessin: (o, t) => { const L = [[150, 1450], [320, 1470], [760, 1470], [930, 1450], [235, 1200], [850, 1200], [140, 950], [330, 940], [750, 940], [940, 950], [240, 690], [845, 690], [150, 440], [935, 440]]; L.forEach(([x, y], i) => o.paquet(x, y, 0.98, i, Math.sin(i * 3) * 0.1 + Math.sin(t * 14 + i) * 0.02)); for (let i = 0; i < 26; i++) { const u = (t * 0.8 + o.hash(i)) % 1; o.rond(540 + (o.hash(i + 5) - 0.5) * 620, 760 + u * 900 - Math.sin(u * 3) * 200, 15, "#ffc93d", 5); } },
    dessus: (o, t) => { if (t >= o.K.une) o.vignette(540, 610, 1.7 * o.ap(t, "une"), 0, Math.sin(t * 5) * 0.08); },
    qui: [{ p: "mamie", x: 540, taille: 1.12, humeur: "content", geste: "saute" }] },
  { ton: "curious", decor: "cuisine", dit: "@six Il y a 6 images,|@hasard une au hasard|par paquet.",
    dessin: (o, t, u) => { const { K, va, lerp } = o; o.album(540, 510, 1.18 * (0.6 + 0.4 * o.back(o.seg(u, 0, 0.3))), 0); if (t > K.hasard - 0.1) { const k = va(t, "hasard", 0.6, 0.35); o.paquet(540, 1010, 1.1 * o.ap(t, "hasard", -0.1), 0, Math.sin(t * 30) * 0.06 * (1 - k)); if (k > 0) o.vignette(lerp(540, 764, k), lerp(980, 371, k), 0.5 + 0.68 * k, 2, (1 - k) * 5); } },
    qui: [{ p: "mamie", x: 235, humeur: "malin", geste: "montre", vers: [0.4, -1] }, { p: "leo", x: 850, humeur: "sourit", vers: [-0.4, -1] }] },
  { ton: "mischievously", decor: "cuisine", dit: "Léo dit :|@naif*6 paquets, facile !",
    dessin: (o, t) => { rangee(o, 640, 0.86, (i) => o.ap(t, "naif", i * 0.07)); o.dans(540, 380, o.ap(t, "naif", 0.45), 0, () => o.txt("6 images = 6 paquets ?", 0, 0, 72, "#fff", 0.2)); },
    qui: [{ p: "leo", x: 330, humeur: "malin", geste: "montre" }, { p: "mamie", x: 790, humeur: "neutre", vers: [-0.8, 0], puis: { naif: { humeur: "malin" } } }] },
  { ton: "curious", decor: "cuisine", dit: "@un La première image|est toujours nouvelle.|@mais Mais après…|@doubles*des doubles !", camera: { choc: "doubles" },
    dessin: (o, t) => { const { K } = o; o.album(540, 475, 1.02, 1, { pleins: [o.ap(t, "un", 0.3), 0, 0, 0, 0, 0] }); if (t > K.mais) for (let i = 0; i < 6; i++) { const k = o.ap(t, "mais", 0.25 + i * 0.16); if (k > 0) o.vignette(190 + i * 140, 838 + Math.sin(i * 5) * 12, 0.9 * k, 0, Math.sin(i * 7) * 0.2); } o.dans(540, 840, o.ap(t, "doubles", 0.1), -0.07, () => { o.boite(-290, -62, 580, 124, 20, "#e4472e", 12); o.txt("DÉJÀ VUE !", 0, 4, 86, "#fff", 0.14); }); },
    qui: [{ p: "leo", x: 290, humeur: "content", geste: "saute", puis: { mais: { humeur: "inquiet", geste: "hausse", vers: [0.3, -1] }, doubles: { humeur: "panique", geste: "ailes" } } }, { p: "mamie", x: 800, humeur: "malin", vers: [-0.5, -0.6] }] },
  { ton: "excited", decor: "cuisine", dit: "@reste Pour la dernière,|@sur6 1 chance sur 6.|@seule 6 paquets en moyenne,|@elle*rien que pour elle !", camera: { choc: "elle" },
    dessin: (o, t) => { const h = o.va(t, "seule", 0.4); o.album(540, o.lerp(500, 420, h), o.lerp(1.05, 0.82, h), 5, { vide: 5, t }); if (t > o.K.sur6 && h < 0.5) o.dans(540, 855, o.ap(t, "sur6"), 0, () => o.txt("1 chance sur 6", 0, 0, 92, o.COUL.or, 0.2)); rangee(o, 772, 0.84, (i) => o.ap(t, "seule", 0.1 + i * 0.12), t > o.K.elle ? 5 : -1, t); },
    qui: [{ p: "mamie", x: 300, humeur: "inquiet", geste: "montre", vers: [0.3, -1] }, { p: "leo", x: 790, humeur: "surpris", geste: "hausse", vers: [-0.3, -1], puis: { elle: { humeur: "panique", geste: "ailes" } } }] },
  { ton: "mischievously", decor: "soir", dit: "@tout Et pour les 6 images,|@combien combien de paquets ?|@appel À toi de trouver…|*Mamie n'a plus faim !",
    dessin: (o, t) => { if (t < o.K.appel) { o.album(540, 500, 1.02 * o.ap(t, "tout", -0.15), 6); o.dans(540, 860, o.ap(t, "combien"), 0, () => o.txt("= ? paquets", 0, 0, 112, o.COUL.or, 0.2)); } o.rappel(t, "6 images à trouver :", "combien de paquets en moyenne ?"); },
    qui: [{ p: "mamie", x: 300, humeur: "epuise", geste: "traine" }, { p: "leo", x: 790, humeur: "inquiet", geste: "reflechit", vers: [-0.6, -0.5] }] },
];

export default {
  exercice: 109, musique: "canard",
  titre: "Elle a mangé TOUT le rayon 🥣", description: "6 images à collectionner, 1 au hasard par paquet. Il faut combien de paquets en moyenne pour toutes les avoir ? Donne ton chiffre en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 109 👇", mots_cles: "#maths #probabilités #collection #apprendresurtiktok",
  calcul: "Dernière image : probabilité 1/6 par paquet, donc 6 paquets en moyenne. Total : 6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1 = 14,7 (réponse à ne pas dévoiler).",
  plans,
};

// Exercice 219. Course de Léo : passage au km s = 5s + (1 - cos(πs))/2 minutes.
// 10 km en 50 min ; les kilomètres font 6, 4, 6, 4… min ; un kilomètre pris au départ s dure 5 + cos(πs) min, donc 5 pile pour s = 0,5.
const duree = (s) => 5 + Math.cos(Math.PI * s), X = (s) => 250 + 350 * s, Y = 1690;
const dit = (m) => { const q = Math.round(m * 60), a = Math.floor(q / 60), b = q % 60; return b ? `${a} min ${String(b).padStart(2, "0")}` : `${a} min`; };
const U = { lerp: (a, b, k) => a + (b - a) * k, seg: (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a))), io: (k) => (k < 0.5 ? 4 * k ** 3 : 1 - (2 - 2 * k) ** 3 / 2) };
const coul = (m) => (Math.abs(m - 5) < 0.004 ? "or" : m > 5 ? "rouge" : "bleu");

function piste({ c, poly, line, txt, COUL, INK, bloc }, s, m, fini) { // trois poteaux et la règle d'un kilomètre
  for (let i = 0; i < 3; i++) { const x = X(i); poly([[x, Y + 34], [x, Y - 150]]); line(INK, 22); poly([[x, Y + 34], [x, Y - 150]]); line("#fff", 10); c.beginPath(); c.arc(x, Y - 160, 40, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 8); txt(String(i), x, Y - 158, 50, INK, 0); }
  if (s !== null) bloc(X(s), Y - 42, 350, 84, COUL[coul(m)], "1 kilomètre", 46);
}
function cadran({ c, txt, line, poly, COUL, INK, lerp, back, seg }, m, u, libelle) { // aiguille de 6 (trop lent) à 4 (trop rapide)
  const x = 540, y = 720, R = 300, A = (v) => Math.PI * (1 + (6 - v) / 2), k = back(seg(u, 0, 0.3)); c.save(); c.translate(x, y); c.scale(k, k); c.lineCap = "butt";
  for (const [a, b, q] of [[6, 5.08, "rouge"], [5.08, 4.92, "or"], [4.92, 4, "bleu"]]) { c.beginPath(); c.arc(0, 0, R, A(a), A(b)); line(INK, 104); c.beginPath(); c.arc(0, 0, R, A(a), A(b)); line(COUL[q], 80); }
  for (const v of [6, 5, 4]) txt(String(v), Math.cos(A(v)) * (R + 98), Math.sin(A(v)) * (R + 98) + (v === 5 ? 6 : -10), 92, v === 5 ? COUL.or : "#fff", 0.2);
  if (m !== null) { const a = A(m), P = [[Math.cos(a + 1.57) * 17, Math.sin(a + 1.57) * 17], [Math.cos(a) * (R + 26), Math.sin(a) * (R + 26)], [Math.cos(a - 1.57) * 17, Math.sin(a - 1.57) * 17]]; poly(P, true); line(INK, 18); c.fillStyle = "#fff"; c.fill(); }
  c.beginPath(); c.arc(0, 0, 34, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 10); c.restore();
  if (m !== null) { txt(dit(m), x, y + 104, 118, COUL[coul(m)], 0.18); if (libelle) txt(libelle, x, y + 196, 58, "#fff", 0.2); }
}
const pos = (o, t) => { const { K, lerp, io, seg } = o; if (t < K.glisse) return 0; if (t < K.debut) return 0.12 * Math.sin((t - K.glisse) * 4) ** 2; if (t < K.arrive) return lerp(0, 1, io(seg(t, K.debut + 0.7, K.arrive + 0.05))); if (t < K.entre) return 1; return lerp(1, 0.5, io(seg(t, K.entre, K.cinq))); };

export default {
  exercice: 219, musique: "singes",
  titre: "Il a perdu un pari de maths 🐔", description: "Tu cours 10 km en 50 minutes ? Alors il y a forcément 1 km couru en 5 minutes pile (sans pause). Et 5 km en 25 minutes ? La preuve est à trouver sur ximaths.fr, exercice 219 👇", mots_cles: "#maths #running #prepa #apprendresurtiktok",
  plans: [
    { ton: "excited", decor: "parcours", defile: 620, dit: "Léo court en poulet…|à cause d'un pari|*de MATHS !", camera: { de: 1.12, a: 1.02 }, qui: [{ p: "chien", x: (t) => 215 + Math.sin(t * 5) * 30 }, { p: "leo", tenue: "poulet", x: 730, geste: "court", humeur: "panique", vers: [-1, 0.2] }] },
    { ton: "mischievously", decor: "arrivee", dit: "Sa course :|@dix 10 kilomètres|@temps*en 50 minutes.|@pari Mamie parie :|@un dedans, il y a~1 kilomètre|@pile*en 5 minutes PILE.", camera: { choc: "pile" },
      montre: [{ type: "carte", y: 830, haut: "sa course", val: "10 km", des: "dix", jusqua: "temps" }, { type: "carte", y: 830, large: 640, haut: "10 km en", val: "50 min", coul: "or", des: "temps", jusqua: "un" }, { type: "carte", y: 830, large: 640, haut: "1 km en", val: (t, K) => (t < K.pile ? "?" : "5 min pile"), coul: "or", des: "un", secoue: "pile" }].map((e) => ({ ...e, taille: 0.92 })),
      qui: [{ p: "mamie", x: 330, humeur: "malin", vers: [0.8, 0], puis: { pari: { geste: "montre" }, pile: { humeur: "content", geste: "montre" } } }, { p: "leo", x: 755, dossard: 1, humeur: "content", geste: "saute", puis: { pari: { humeur: "neutre", geste: "repos", vers: [-1, 0] }, pile: { humeur: "inquiet", vers: [-0.5, -0.6] } } }] },
    { ton: "curious", decor: "parcours", capY: 1130, depart: 900, dit: "Léo vérifie.|@km1 Premier kilomètre :|@six*6 minutes.|@km2 Deuxième :|@quatre*4 minutes.|@jamais*Jamais 5 !|Il a gagné ?", camera: { de: 1, a: 1.03 },
      dessin: (o, t, u) => { const { K, seg, cross } = o, n = t < K.km1 ? null : t < K.km2 ? 0 : 1, m = t < K.six ? null : t < K.km2 ? 6 : t < K.quatre ? null : 4; piste(o, n, n === null ? 5.5 : n ? 4 : 6); cadran(o, m, u, m === 6 ? "trop lent" : m === 4 ? "trop rapide" : ""); },
      qui: [{ p: "leo", dossard: 1, taille: 0.62, y: 1648, x: (t, K) => (t < K.km1 ? 170 : t < K.km2 ? 250 + 330 * Math.min(1, (t - K.km1) / (K.km2 - K.km1)) : 600 + 330 * Math.min(1, (t - K.km2) / (K.jamais - K.km2 - 0.3))), humeur: "sourit", puis: { km1: { humeur: "epuise", geste: "traine" }, km2: { humeur: "panique", geste: "court" }, jamais: { humeur: "content", geste: "saute" } } }] },
    { ton: "mischievously", decor: "parcours", capY: 1130, depart: 900, dit: "@glisse Mais Mamie|*fait glisser le kilomètre !|@debut Ici, 6 minutes.|@arrive Là, 4 minutes.|@entre Pour passer de 6 à 4…|@cinq*on passe par 5 !", camera: { de: 1, a: 1.03, choc: "cinq" },
      dessin: (o, t, u) => { const s = pos(o, t), m = duree(s); piste(o, s, m); cadran(o, m, 9, t > o.K.cinq ? "PILE !" : m > 5.9 ? "trop lent" : m < 4.1 ? "trop rapide" : ""); },
      qui: [{ p: "mamie", taille: 0.66, y: 1648, x: (t, K) => X(pos({ K, ...U }, t)) - 75, geste: "pousse", humeur: "malin", vers: [1, 0], puis: { cinq: { geste: "saute", humeur: "content" } } }] },
    { ton: "shouting", min: 1.1, decor: "arrivee", dit: "@perdu*PERDU !", camera: { de: 1.3, a: 1.36, x: 740, y: 1330, choc: "perdu" }, montre: [{ type: "pouf", x: 755, plumes: 30, devant: 1 }], qui: [{ p: "mamie", x: 330, humeur: "content", geste: "saute" }, { p: "leo", tenue: "poulet", x: 755, humeur: "neutre" }] },
    { ton: "excited", decor: "stade", dit: "@tous Et ça marche|@toi*même pour TA course !", montre: [{ type: "texte", val: "10 km en 50 min", y: 640, taille: 52 }, { type: "texte", val: "1 km en 5 min", y: 750, taille: 62, coul: "or", des: "toi" }, { type: "texte", val: "obligé !", y: 850, taille: 60, coul: "vert", des: "toi" }], qui: [{ p: "mamie", x: 330, humeur: "malin", geste: "montre" }, { p: "leo", tenue: "poulet", x: 755, humeur: "neutre", vers: [-0.4, -1], puis: { toi: { geste: "hausse", humeur: "sourit" } } }] },
    { ton: "mischievously", decor: "soir", dit: "@et5 Et 5 kilomètres|@vingt*en 25 minutes,|c'est obligé aussi ?|@appel À toi de trouver…|sinon,|*costume de poulet !", montre: [{ type: "carte", y: 520, large: 700, haut: "5 km en", val: "25 min ?", coul: "or", des: "et5", jusqua: "appel" }], qui: [{ p: "mamie", x: 320, humeur: "malin", geste: "montre", vers: [0, 0] }, { p: "leo", tenue: "poulet", x: 760, humeur: "sourit", geste: "hausse", puis: { appel: { humeur: "panique", geste: "ailes" } } }] },
  ],
};

// Lecture d'un film : groupes de sous-titres, repères, texte à dire, contrôle de clarté.
const EGAL = { kilomètre: "km", kilomètres: "km", premier: "1er", première: "1re", deuxième: "2ème", troisième: "3ème", pourcent: "%", heures: "h", heure: "h", euros: "€", euro: "€", un: "1", une: "1", deux: "2", trois: "3", quatre: "4", cinq: "5", six: "6", sept: "7", huit: "8", neuf: "9", dix: "10", cent: "100", mille: "1000" };
// Un mot, réduit à ses lettres et chiffres, sous la forme qu'écrit l'outil d'écoute.
export const norme = (s) => { const q = s.toLowerCase().normalize("NFC").replace(/[^\p{L}\p{N}%€]/gu, ""); return EGAL[q] ?? q; };
// « a|@repere b|*c » : | sépare les sous-titres, * colore, ~ va à la ligne, @nom marque un instant.
export function groupes(film) {
  return film.plans.flatMap((p, i) => (p.dit || "").split("|").filter((s) => s.trim()).map((s, j) => {
    const m = s.match(/^\s*@([\w-]+)\s*/), txt = (m ? s.slice(m[0].length) : s).trim(); return { plan: i, debut: j === 0, repere: m?.[1], txt, dit: txt.replace(/[*]/g, "").replace(/~/g, " ") };
  }));
}
export const aDire = (film) => film.plans.map((p) => { const t = groupes({ plans: [p] }).map((g) => g.dit).join(" "); return t && (p.ton ? `[${p.ton}] ` : "") + (p.voix || t).replace(/’/g, "'"); }).filter(Boolean).join(" ");
const FLOUS = ["espérance", "variance", "dérangement", "bijection", "asymptot", "équiprobable", "borne", "corollaire", "intégrale", "dérivée", "convergence", "conditionnelle"];
export function clarte(film, cales) {
  const E = [], A = [], nu = groupes(film).map((g) => g.dit).join(" "), ph = nu.split(/(?<=[.!?…])\s+/).filter((s) => /\p{L}/u.test(s)), mots = (s) => s.split(/\s+/).filter((q) => /[\p{L}\p{N}]/u.test(q)).length, n = mots(nu), H = ["histoire", "relief"].includes(film.style), MAXI = H ? { mots: 205, vise: 195, duree: 66, nombres: 10, phrase: 20 } : { mots: 95, vise: 85, duree: 38, nombres: 7, phrase: 16 };
  if (n > MAXI.mots) E.push(`${n} mots : trop long, vise ${MAXI.vise}`); else if (n > MAXI.vise) A.push(`${n} mots : un peu long, vise ${MAXI.vise}`);
  if (mots(ph[0]) > 13) E.push(`accroche de ${mots(ph[0])} mots : 13 au maximum`);
  if (/^(si|quand|lorsque|imagine|dans|bonjour|salut)\b/i.test(ph[0])) E.push(`l'accroche commence par « ${ph[0].split(" ")[0]} » : dis d'abord ce qui se passe`);
  ph.forEach((s) => { if (mots(s) > MAXI.phrase) E.push(`phrase trop longue (${mots(s)} mots) : ${s}`); });
  const nb = new Set(nu.match(/\d[\d,.\u202f ]*\d|\d/g)?.map((q) => q.trim())); if (nb.size > MAXI.nombres) E.push(`${nb.size} nombres différents (${[...nb].join(" ; ")}) : ${MAXI.nombres} au maximum`);
  FLOUS.forEach((m) => { if (nu.toLowerCase().includes(m)) E.push(`mot difficile : « ${m} »`); });
  if (!H && !film.plans[0].qui?.some((q) => q.geste && q.geste !== "repos")) E.push("première image immobile : donne un geste au personnage");
  if (cales) {
    if (cales.fin > MAXI.duree) E.push(`${cales.fin} s : ${MAXI.duree} s au maximum`); const p1 = cales.plans[1] ?? cales.fin; if (p1 > 4) A.push(`premier plan de ${p1.toFixed(1)} s : 4 s au maximum`);
    film.plans.forEach((p, i) => { const a = cales.plans[i], b = cales.plans[i + 1] ?? cales.fin, R = Object.values(cales.cues).filter((q) => q > a + 0.3 && q < b).sort((x, y) => x - y); [a, ...R, b].reduce((x, y) => { if (y - x > 4.5) A.push(`plan ${i + 1} : ${(y - x).toFixed(1)} s sans changement à l'image`); return y; }); });
  }
  return { mots: n, erreurs: E, alertes: A };
}

// Deux textes par vidéo. Mots-clés communs dans `mots_cles` ; chaque réseau ajoute le sien. `youtube: { titre, description, mots_cles }` remplace ce qu'il faut dire autrement en Short.
const PROPRES = /\s*#(apprendresurtiktok|shorts)\b/gi;
export function publications(film, ...musiques) {
  const credit = `♫ ${musiques.filter(Boolean).map((q) => q.titre).join(" et ")}, Kevin MacLeod (incompetech.com), CC BY 4.0`, y = film.youtube ?? {}, cles = (s, propre) => `${s.replace(PROPRES, "").trim()} ${propre}`;
  const titre = y.titre ?? `${film.titre} #maths`; if ([...titre].length > 100) throw new Error(`titre YouTube de ${[...titre].length} caractères : 100 au maximum`);
  return {
    tiktok: { titre: film.titre, texte: `${film.titre}\n\n${film.description}\n${cles(film.mots_cles, "#apprendresurtiktok")}\n\n${credit}` },
    youtube: { titre, texte: `${y.description ?? film.description}\n${cles(y.mots_cles ?? film.mots_cles, "#shorts")}\n\n${credit}` },
  };
}

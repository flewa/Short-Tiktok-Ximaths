// Hippase de Métaponte. C'est une LÉGENDE, annoncée comme telle dès la première phrase. Sources : Wikipédia (en) « Hippasus », qui cite les textes antiques.
// Jamblique (vers 300 apr. J.-C.) : celui qui révéla la nature des grandeurs incommensurables fut exclu et on lui dressa une tombe, comme s'il était mort (Vie pythagoricienne, 246). Ailleurs, celui qui publia le dodécaèdre périt en mer, puni par les dieux.
// Pappus : la première personne à divulguer le secret des irrationnels mourut noyée. Aucun texte antique n'attribue la découverte à Hippase en personne ; les auteurs modernes réunissent ces récits.
// Simplifié : on réunit les versions (secret, tombe, naufrage) en une seule histoire. Le carré et sa diagonale sont l'exemple classique ; les anciens ne disent pas quel nombre fut trouvé en premier.
// Calculs : racine de 2 = 1,41421… ; 3/2 = 1,5 (trop grand) ; 7/5 = 1,4 (trop petit) ; 17/12 = 1,41667 (trop grand). A4 : 297 / 210 = 1,41429, défini par longueur / largeur = racine de 2, arrondi au millimètre.
const S = Math.sin;
const plans = [
  { optique: { expo: 1.1 }, ton: "serious, urgent, storytelling", dit: "@legende La légende dit|que cet homme" }, // 0. la barque dans la tempête
  { calme: true, dit: "@noye est mort *noyé…|@nombre à cause *d'un nombre." }, // 1. sous l'eau
  { pas: 3, ton: "storytelling", dit: "@temple Il y a 2 500 ans,|@hippase Hippase est un disciple|de Pythagore." }, // 2. le temple au couchant
  { pas: 3, calme: true, dit: "@regle Leur règle :|*tout est nombre.|@entiers Des entiers,|des fractions.|@rien *Rien d'autre." }, // 3. Pythagore et ses nombres d'or
  { optique: { lueur: 0.7 }, ton: "curious", dit: "@trace Un soir,|il trace un carré.|@cote Côté : *1.|@diag Et la *diagonale ?" }, // 4. le carré dans le sable, aux torches
  { ton: "fast", dit: "@f1 3 demis ?|@r1 *Trop grand.|@f2 7 cinquièmes ?|@r2 *Trop petit.|@f3 17 douzièmes ?|@r3 *Encore raté !" }, // 5. les barres de pierre
  { pas: 1, ton: "shocked", calme: true, dit: "@aucune Aucune fraction|ne marche.|@jamais *Aucune !" }, // 6. tout explose
  { ton: "serious", dit: "@detruit Ce nombre détruit|*tout ce qu'ils croient." }, // 7. la colonne s'effondre
  { pas: 3, optique: { chaud: 0.4 }, calme: true, dit: "@taire On lui ordonne|de se taire." }, // 8. les capuches
  { pas: 3, calme: true, dit: "@parle *Il parle quand même." }, // 9. Hippase sur les marches
  { optique: { expo: 1.1 }, ton: "dark, slow", dit: "@tombe Ses compagnons|lui dressent une tombe…|@vivant *alors qu'il est vivant." }, // 10. la stèle sous la pluie
  { optique: { expo: 1.22 }, ton: "tense", dit: "@mer Puis la mer|se lève.|@brise *Son bateau se brise." }, // 11. la tempête
  { optique: { expo: 1.22 }, calme: true, dit: "@dieux Une punition|des dieux, disent-ils." }, // 12. l'épave sous les éclairs
  { pas: 3, ton: "quiet", min: 2.6, calme: true, dit: "@mort Mais son nombre, lui,|@flotte *n'a jamais coulé." }, // 13. l'aube sur la mer calme
  { optique: { lueur: 0.25, seuil: 0.85, trait: 0.2 }, ton: "warm", dit: "@a4 Prends une feuille A4 :|longueur divisée|par largeur,|@lui *c'est lui !" }, // 14. la feuille
  { pas: 3, optique: { lueur: 0.25, seuil: 0.85, trait: 0.2 }, ton: "energetic", dit: "@toi Toi, sur XiMaths,|tu envoies ta copie|@photo *en photo," }, // 15. le téléphone
  { optique: { lueur: 0.3, seuil: 0.8 }, dit: "et trois|étudiants|@relisent *la relisent." }, // 16. les trois étudiants
  { dit: "@appel Trouve la solution|de l'exercice 318 :|quand une racine carrée|est-elle une fraction ?", muet: true, dessin(o, t, u) { o.fin(t, u); } }, // 17. carton de fin
];
export default {
  style: "relief", rendu: "cine", exercice: 318, sujet: "√n est-il une fraction ?", musique: "cavale", silence: "mort", musiqueApres: "givre", reste: 1.1,
  // coupes de caméra à l'intérieur d'un plan : jamais d'image inventée par-dessus
  coupes: [["hippase"], ["rien"], ["jamais"], ["vivant", -0.02], ["f1", -0.05], ["f2", -0.05], ["f3", -0.05], ["r1", -0.1], ["r2", -0.1], ["r3", -0.1], ["brise", 0.12]],
  eclairs: [["jamais", 0.22, "255,236,200", 0.9], ["temple", 0.25, "255,214,150", 0.7], ["vivant", 0.16, "210,225,255", 0.5], ["mort", 0.5, "0,0,0", 1], ["lui", 0.16, "255,240,200", 0.5]],
  vitesse: [["jamais", 0.45, "255,220,150"], ["rien", 0.35], ["brise", 0.35, "200,220,255"]],
  sons: [["tempete_courte", "legende", 0, 0.25], ["tonnerre", "legende", 0, 0.28], ["souffle", "noye", -0.05, 0.6], ["pop", "nombre", 0, 0.7], ["vent", "temple", 0, 0.08], ["souffle", "hippase", -0.1, 0.5], ["pop", "regle", 0.55, 0.55], ["pop", "regle", 0.69, 0.55], ["pop", "regle", 0.83, 0.55], ["pop", "regle", 0.97, 0.55], ["pop", "entiers", 0.7, 0.55], ["pop", "entiers", 0.82, 0.55], ["pop", "entiers", 0.94, 0.55], ["livre", "rien", 0, 0.9], ["plume", "trace", 0.05, 0.3], ["pop", "cote", 0.35, 0.6], ["plume", "diag", -0.05, 0.5], ["pop", "diag", 0.3, 0.7],
    ["livre", "f1", 0.1, 0.55], ["livre", "f2", 0.1, 0.55], ["livre", "f3", 0.1, 0.55], ["souffle", "r3", -0.25, 0.5], ["ecroule", "jamais", 0, 0.38], ["ecroule", "detruit", 0.55, 0.22], ["projecteur", "taire", 0, 0.5], ["pop", "parle", 0.15, 0.6], ["tonnerre", "tombe", 0, 0.14], ["tempete", "tombe", 0, 0.09], ["tonnerre", "vivant", -0.1, 0.16], ["tempete", "mer", 0, 0.16], ["tonnerre", "brise", -0.05, 0.24], ["ecroule", "brise", 0.3, 0.14], ["tonnerre", "dieux", 0.15, 0.15], ["tonnerre", "dieux", 1.45, 0.22], ["pop", "mort", 0.75, 0.5],
    ["papiers", "a4", 0, 0.5], ["pop", "a4", 0.8, 0.5], ["pop", "a4", 1.5, 0.5], ["pop", "lui", 0, 0.8], ["souffle", "toi", 0, 0.4], ["photo", "photo", 0, 0.9], ["pop", 16, 0.05, 0.6], ["pop", 16, 0.21, 0.6], ["pop", 16, 0.37, 0.6], ["pop", "relisent", 0, 0.6], ["pop", "relisent", 0.13, 0.65], ["pop", "relisent", 0.26, 0.7], ["pop", "appel", 0.95, 0.5]],
  titre: "Mort noyé… à cause d'un nombre 🌊",
  description: "La légende dit qu'Hippase a découvert un nombre qui n'est pas une fraction. Ses compagnons lui ont dressé une tombe de son vivant, puis la mer l'a pris. C'est une légende : les textes antiques se contredisent. Mais le nombre, lui, est bien réel : il est dans chaque feuille A4. Sur ximaths.fr, tu envoies la photo de ta copie et trois étudiants te disent ce qui est juste. Pour commencer : l'exercice 318, quand une racine carrée est-elle une fraction ? 👇",
  mots_cles: "#maths #prepa #racinecarree #Pythagore #MPSI #histoire",
  calcul: "racine de 2 = 1,41421… ; 3/2 = 1,5 ; 7/5 = 1,4 ; 17/12 = 1,4167 ; 297/210 = 1,4143.",
  plans,
};

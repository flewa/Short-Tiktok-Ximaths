// Mort d'Archimède, Syracuse, 212 av. J.-C. Sources antiques lues en traduction sur math.nyu.edu/Archimedes (pages Siege, Death, Tomb) :
// Plutarque, Vie de Marcellus : des machines soulèvent les navires romains et les relâchent ; les Romains croient se battre contre des dieux ; il voulait sur sa tombe un cylindre contenant une sphère, avec leur rapport.
// Valère Maxime VIII, 7 : Marcellus ordonne de l'épargner ; un soldat, l'épée levée, lui demande son nom ; il protège son dessin des mains (« noli, obsecro, istum disturbare ») et il est tué.
// Tite-Live XXV, 31 : tué par un soldat qui ne savait pas qui il était, penché sur des figures tracées dans la poussière ; Marcellus le fait enterrer. Cicéron, Tusculanes V, 64-66 : en 75 av. J.-C. il retrouve la tombe sous les ronces, grâce à la sphère et au cylindre ; les habitants niaient qu'elle existe.
// Simplifié : « Ne touche pas à mon cercle » résume la phrase célèbre et tardive « Ne dérange pas mes cercles », tirée de Valère Maxime ; les récits de la mort diffèrent entre eux ; siège daté de 213-212 (ou dès 214).
// Calculs : boule de rayon r : 4/3 π r³ ; cylindre (rayon r, hauteur 2r) : 2 π r³ ; rapport = 2/3. 212 - 75 = 137. Exercice 35 : aire entre y = x² et y = √x = 2/3 - 1/3 = 1/3 ; chaque moitié, coupée par y = x, est un segment de parabole, qu'Archimède savait calculer (4/3 du triangle inscrit).
const S = Math.sin;
const plans = [
  { ton: "serious, urgent, storytelling", dit: "@soldat Ce soldat va tuer|*Archimède," }, // 0. l'épée levée derrière le vieil homme
  { calme: true, dit: "@cercle à cause|*d'un cercle." }, // 1. le cercle lumineux dans le sable, l'épée au-dessus
  { ton: "storytelling", dit: "@flotte Il y a 2200 ans,|l'armée romaine|attaque sa ville,|Syracuse." }, // 2. la flotte devant les murailles
  { dit: "@archi Archimède la défend|@nom *avec ses inventions." }, // 3. Archimède sur le rempart, ses machines
  { ton: "excited", dit: "@griffe *Une griffe géante|soulève les bateaux|romains,|@lache *puis les lâche !" }, // 4. la griffe
  { calme: true, dit: "@peur Les soldats croient|se battre|@dieux *contre des dieux." }, // 5. trois soldats terrifiés
  { ton: "serious", dit: "@entre Après des mois|de siège,|la ville tombe.|@ordre Le général romain|donne un ordre :|@vivant *ne tuez pas|*Archimède !" }, // 6. la porte tombe, Marcellus
  { pas: 3, ton: "quiet", calme: true, dit: "@dessine Pendant ce temps,|Archimède réfléchit.|@sable Il dessine *un cercle|dans le sable." }, // 7. la maison calme
  { ton: "tense", dit: "@epee Un soldat entre|@qui et lui demande|son nom." }, // 8. la silhouette dans la porte en feu
  { dit: "@repond Archimède répond :|@touche *ne touche pas|*à mon cercle !" }, // 9. il protège son dessin
  { ton: "dark, slow", calme: true, dit: "@ignore Le soldat ne sait pas|*qui il est.|@tue Il le tue." }, // 10. son visage, puis l'épée dans le cercle qui s'éteint
  { pas: 3, ton: "quiet", calme: true, dit: "@tombe Archimède|avait demandé|qu'on mette|sur sa tombe|@boule *une boule|*dans un cylindre." }, // 11. la tombe
  { ton: "warm", dit: "@preuve C'était|sa grande découverte :|@deux la boule occupe|exactement *deux tiers|du cylindre." }, // 12. la boule fond dans le cylindre
  { ton: "serious", calme: true, dit: "@oubli Puis on oublie|où est sa tombe." }, // 13. les ronces poussent
  { ton: "storytelling", dit: "@ans 137 ans plus tard,|un Romain, Cicéron,|la cherche.|@grace Il voit *une boule|*et un cylindre :|c'est elle !" }, // 14. Cicéron écarte les ronces
  { ton: "energetic", emprunte: "cine_telephone", dit: "@toi Toi, sur XiMaths,|tu envoies ta copie|@photo *en photo," },
  { emprunte: "cine_trois_etudiants", dit: "et trois|étudiants|@relisent *la relisent." },
  { dit: "@appel Trouve la solution|de l'exercice 35 :|calculer l'aire|entre deux courbes.", muet: true, dessin(o, t, u) { o.fin(t, u); } },
];
export default {
  style: "relief", rendu: "cine", exercice: 35, sujet: "l'aire entre deux courbes", musique: "armees", silence: "tombe", musiqueApres: "antique", reste: 1.1,
  coupes: [["ordre", -0.1], ["tue", -0.05], ["grace", -0.12]],
  eclairs: [["cercle", 0.14, "255,210,140", 0.5], ["dieux", 0.18, "210,225,255", 0.5], ["ordre", 0.16, "255,200,140", 0.5], ["tombe", 0.5, "0,0,0", 1]],
  vitesse: [["soldat", 0.3, "255,190,120"], ["entre", 0.35, "255,190,120"]],
  sons: [["souffle", "soldat", 0.05, 0.5], ["vent", "flotte", 0, 0.08], ["ecroule", "griffe", 0.1, 0.12], ["tempete_courte", "lache", 0.55, 0.3], ["tonnerre", "dieux", 0, 0.22], ["ecroule", "entre", 0.7, 0.35], ["plume", "dessine", 0.1, 0.4], ["plume", "sable", 0.2, 0.4], ["ecroule", "tue", 0.28, 0.3], ["vent", "tombe", 0.3, 0.08], ["pop", "boule", 0.35, 0.6], ["pop", "boule", 0.95, 0.5], ["pop", "deux", 1.4, 0.7], ["papiers", "oubli", 0, 0.25], ["papiers", "ans", 1.6, 0.25], ["fete", "grace", 0.1, 0.2], ["photo", "photo", 0.1, 0.5]],
  titre: "Tué pour un cercle dans le sable ⚔️",
  description: "Il y a 2 200 ans, Archimède défend sa ville contre les Romains avec ses inventions. Le général romain ordonne de ne pas le tuer. Un soldat le tue quand même, pendant qu'il dessine un cercle dans le sable. Sur sa tombe, il voulait une boule dans un cylindre : la boule occupe exactement deux tiers du cylindre. C'est comme ça que Cicéron a retrouvé la tombe, 137 ans plus tard. Sur ximaths.fr, tu envoies la photo de ta copie et trois étudiants te disent ce qui est juste. Pour commencer : l'exercice 35, l'aire entre deux courbes 👇",
  mots_cles: "#maths #prepa #Archimède #PCSI #histoire #geometrie",
  calcul: "boule / cylindre = (4/3) / 2 = 2/3 ; 212 - 75 = 137 ans ; aire entre x² et √x = 2/3 - 1/3 = 1/3.",
  plans,
};

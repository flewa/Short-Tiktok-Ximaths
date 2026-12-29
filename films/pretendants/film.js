// Exercice 530. n = 100, m = 37 : p = (37/100) × (1/37 + … + 1/99) = 0,3710, et 37 est bien le meilleur m. Au hasard : 1/100. À la limite, 1/e.
export default {
  etat: "script", exercice: 530, musique: "espion",
  titre: "Elle dit NON 37 fois exprès 💔", description: "Refuser les 37 premiers, puis prendre le premier qui les bat tous : c'est la meilleure stratégie. Pourquoi 37 ? La preuve est à trouver sur ximaths.fr, exercice 530 👇", mots_cles: "#maths #amour #probabilités #apprendresurtiktok",
  calcul: "n = 100, m = 37 : p = (37/100) × (1/37 + … + 1/99) = 0,3710, et 37 est bien le meilleur m. Au hasard : 1/100. À la limite, 1/e.",
  plans: [
    { ton: "excited", decor: "soir", dit: "Zoé dit NON|à 37 prétendants…|*EXPRÈS !",
      image: "File de prétendants avec des fleurs ; Zoé les renvoie d'un geste, un par un.",
      qui: [{ p: "zoe", x: 540, geste: "designe", humeur: "malin" }] },
    { ton: "curious", decor: "place", dit: "@cent Elle en verra 100,|un par un.|@non Refusé ?|*Parti pour toujours !",
      image: "Compteur « 1 / 100 ». Un refusé s'envole hors de l'écran." },
    { ton: "mischievously", decor: "place", dit: "@hasard Au hasard,|elle a 1 chance sur 100|de choisir le meilleur.",
      image: "100 silhouettes, une seule couronne dorée. Carte « 1 % »." },
    { ton: "excited", decor: "place", dit: "@refuse Alors elle refuse|les 37 premiers,|*juste pour comparer.",
      image: "37 silhouettes passent en gris ; Zoé note sur un carnet." },
    { ton: "excited", decor: "place", dit: "@prend Puis elle prend|le premier|*qui les bat tous !",
      image: "Le suivant est plus grand que tous les gris : projecteur, cœur." },
    { ton: "excited", decor: "stade", dit: "@gagne Elle trouve le meilleur|*37 fois sur 100 !",
      image: "La carte « 1 % » s'envole, remplacée par « 37 % »." },
    { ton: "mischievously", decor: "soir", dit: "@pareil 37 refusés, 37 % :|coïncidence ?|@appel À toi de trouver…|*avant de dire non !",
      image: "Les deux 37 se font face. Léo arrive avec une fleur : Zoé dit non." },
  ],
};

// Exercice 28. Le casier k est touché une fois par diviseur de k. 6 : 1, 2, 3, 6 (4 fois, fermé). 9 : 1, 3, 9 (3 fois, ouvert). 144 : 15 diviseurs, donc ouvert (réponse à ne pas dévoiler).
export default {
  etat: "script", exercice: 28, musique: "folie",
  titre: "144 casiers, 144 élèves 🚪", description: "Le premier élève ouvre tout, le deuxième change un casier sur deux, le troisième un sur trois… À la fin, le casier 144 est ouvert ou fermé ? Réponds en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 28 👇", mots_cles: "#maths #enigme #logique #apprendresurtiktok",
  calcul: "Le casier k est touché une fois par diviseur de k. 6 : 1, 2, 3, 6 (4 fois, fermé). 9 : 1, 3, 9 (3 fois, ouvert). 144 : 15 diviseurs, donc ouvert (réponse à ne pas dévoiler).",
  plans: [
    { ton: "excited", decor: "classe", dit: "144 élèves claquent|144 casiers…|*c'est le CHAOS !",
      image: "Mur de casiers qui claquent dans tous les sens, le prof se bouche les oreilles.",
      qui: [{ p: "prof", x: 540, geste: "ailes", humeur: "panique" }] },
    { ton: "curious", decor: "classe", dit: "@un Le premier élève|*les ouvre tous.",
      image: "Zoé court le long du mur : tout s'ouvre." },
    { ton: "curious", decor: "classe", dit: "@deux Le deuxième|change un casier sur deux.|@trois Le troisième,|un sur trois…|@suite*et ainsi de suite !",
      image: "Un casier sur deux se referme, puis un sur trois change d'état. Les 144 élèves défilent en accéléré." },
    { ton: "mischievously", decor: "classe", dit: "@six Le casier 6|est touché 4 fois :|*FERMÉ !",
      image: "Gros plan sur le 6 : les élèves 1, 2, 3 et 6 le touchent. Ouvert, fermé, ouvert, fermé." },
    { ton: "excited", decor: "classe", dit: "@neuf Le casier 9,|3 fois :|*OUVERT !",
      image: "Gros plan sur le 9 : les élèves 1, 3 et 9. Ouvert, fermé, ouvert." },
    { ton: "mischievously", decor: "soir", dit: "@quoi Et le casier 144 ?|@appel À toi de trouver…|*avant la sonnerie !",
      image: "Le casier 144 tremble. Que cache-t-il ? Une plume dépasse." },
  ],
};

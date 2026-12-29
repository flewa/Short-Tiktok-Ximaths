// Exercice 348. Salaires 1500, 1600, 1650, 1700, 1800, 1900, 10 850 : total 21 000, moyenne 3 000, médiane 1 700. Six sont sous la moyenne.
export default {
  etat: "script", exercice: 348, musique: "enquete",
  titre: "6 sur 7 sous la moyenne 💸", description: "Salaire moyen : 3 000 €. Et pourtant 6 salariés sur 7 gagnent moins ! Que se passe-t-il si le patron double son salaire ? Réponse à trouver sur ximaths.fr, exercice 348 👇", mots_cles: "#maths #salaire #statistiques #apprendresurtiktok",
  calcul: "Salaires 1500, 1600, 1650, 1700, 1800, 1900, 10 850 : total 21 000, moyenne 3 000, médiane 1 700. Six sont sous la moyenne.",
  plans: [
    { ton: "excited", decor: "classe", dit: "Salaire moyen :|3 000 euros.|*Et Léo PLEURE !",
      image: "Affiche « Salaire moyen 3 000 € ». Léo regarde sa fiche de paie, en larmes.",
      qui: [{ p: "leo", x: 540, geste: "hausse", humeur: "panique" }] },
    { ton: "curious", decor: "classe", dit: "@leo Lui gagne 1 500 euros.|Il se croit|*le seul.",
      image: "Carte « 1 500 € » au-dessus de Léo." },
    { ton: "mischievously", decor: "classe", dit: "@autres Mais sur 7 salariés,|*6 sont sous la moyenne !",
      image: "Sept barres apparaissent ; la ligne « moyenne » passe au-dessus de six d'entre elles." },
    { ton: "excited", decor: "classe", dit: "@coupable Le coupable ?|@patron*Le patron :|10 850 euros !",
      image: "La septième barre crève le haut de l'écran. Marcel en costume, au sommet." },
    { ton: "curious", decor: "classe", dit: "@tire Un seul gros salaire|*tire la moyenne|vers le haut.",
      image: "Marcel tire la ligne « moyenne » avec une corde." },
    { ton: "mischievously", decor: "classe", dit: "@milieu Regarde plutôt|le salaire du milieu :|*1 700 euros.",
      image: "Les 7 salaires rangés par ordre ; le quatrième, Mamie, s'allume." },
    { ton: "mischievously", decor: "soir", dit: "@double Le patron double sa paie.|Et celle du milieu,|elle bouge ?|@appel À toi de trouver…|*et garde tes mouchoirs !",
      image: "La barre du patron double. Point d'interrogation au-dessus de Mamie." },
  ],
};

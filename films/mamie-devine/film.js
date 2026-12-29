// Exercice 145. x ≡ 2 [5], x ≡ 3 [7], x ≡ 4 [9] : un seul nombre entre 0 et 314, 157 (réponse à ne pas dévoiler).
export default {
  etat: "script", exercice: 145, musique: "espion",
  titre: "Elle devine combien ils sont 🤯", description: "Par 5, il en reste 2. Par 7, il en reste 3. Par 9, il en reste 4. Ils sont moins de 315 : combien exactement ? Ta réponse en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 145 👇", mots_cles: "#maths #enigme #devinette #apprendresurtiktok",
  calcul: "x ≡ 2 [5], x ≡ 3 [7], x ≡ 4 [9] : un seul nombre entre 0 et 314, 157 (réponse à ne pas dévoiler).",
  plans: [
    { ton: "excited", decor: "stade", dit: "Mamie devine|combien ils sont…|*SANS LES COMPTER !",
      image: "Mamie, les yeux bandés, montre une foule de coureurs.",
      qui: [{ p: "mamie", x: 540, geste: "designe", humeur: "malin" }] },
    { ton: "curious", decor: "stade", dit: "Elle les range par 5 :|@cinq*il en reste 2.",
      image: "La foule se range par 5 ; 2 coureurs restent seuls. Carte « reste 2 »." },
    { ton: "curious", decor: "stade", dit: "Par 7 :|@sept*il en reste 3.",
      image: "Nouveau rangement par 7. Carte « reste 3 »." },
    { ton: "curious", decor: "stade", dit: "Par 9 :|@neuf*il en reste 4.",
      image: "Nouveau rangement par 9. Carte « reste 4 »." },
    { ton: "excited", decor: "stade", dit: "@annonce Mamie annonce|le nombre EXACT !|@recompte Léo recompte…|*elle a RAISON !",
      image: "Mamie écrit un nombre, caché. Léo recompte jusqu'à la nuit et tombe à genoux." },
    { ton: "mischievously", decor: "stade", dit: "@secret En dessous de 315,|*un SEUL nombre|colle avec tout.",
      image: "Droite de 0 à 315 : les nombres s'éteignent, un seul reste allumé, marqué « ? »." },
    { ton: "mischievously", decor: "soir", dit: "@lequel Lequel ?|@appel À toi de trouver…|*sans compter !",
      image: "Les trois cartes « 5 reste 2 », « 7 reste 3 », « 9 reste 4 » restent affichées." },
  ],
};

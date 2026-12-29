// Exercice 80. Bayes : 0,99 × 0,01 / (0,99 × 0,01 + 0,05 × 0,99) = 1/6 exactement. Sur 1000 personnes : 9,9 vrais positifs (environ 10) et 49,5 fausses alertes (environ 50).
export default {
  etat: "script", exercice: 80, musique: "complot",
  titre: "Il va devenir un poulet ?! 🐔", description: "Un test fiable à 99 %… et pourtant Léo n'a qu'1 chance sur 6 d'être malade. 1 % de malades, 5 % de fausses alertes : le calcul est à trouver sur ximaths.fr, exercice 80 👇", mots_cles: "#maths #probabilités #prepa #apprendresurtiktok",
  calcul: "Bayes : 0,99 × 0,01 / (0,99 × 0,01 + 0,05 × 0,99) = 1/6 exactement. Sur 1000 personnes : 9,9 vrais positifs (environ 10) et 49,5 fausses alertes (environ 50).",
  plans: [
    { ton: "excited", decor: "rue", dit: "Test positif :|Léo devient|*un POULET !",
      image: "Léo brandit son test, une plume lui pousse sur la tête, il hurle.",
      qui: [{ p: "leo", x: 540, geste: "ailes", humeur: "panique" }] },
    { ton: "mischievously", decor: "cuisine", dit: "Le test repère|*99 % des malades.|Léo fait ses adieux.",
      image: "Carte « 99 % ». Léo en larmes serre Mamie dans ses bras." },
    { ton: "curious", decor: "classe", dit: "Mais Mamie compte.|@mille Sur 1000 personnes,|@dix*10 sont malades.|Le test les trouve.",
      image: "Foule de petits ronds blancs ; 10 deviennent rouges, encadrés « positif »." },
    { ton: "curious", decor: "classe", dit: "@faux Mais il accuse aussi|*50 personnes saines !",
      image: "50 ronds blancs passent en orange et rejoignent le cadre « positif »." },
    { ton: "excited", decor: "classe", dit: "@total 60 positifs,|mais 10 vrais malades.|@six Léo n'a|*qu'1 chance sur 6 !",
      image: "Il ne reste que le cadre : 10 rouges et 50 oranges. Léo souffle, soulagé." },
    { ton: "mischievously", decor: "soir", dit: "Et c'est 1 sur 6 pile !|Tu sais le calculer ?|@appel À toi de trouver…|*avant les plumes !",
      image: "Léo sourit… et une deuxième plume pousse. Retour au début." },
  ],
};

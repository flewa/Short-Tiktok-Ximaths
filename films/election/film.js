// Exercice 328. P(A strictement en tête pendant tout le dépouillement) = (a − b)/(a + b) = 20/100 = 1/5 (comptage exact vérifié).
export default {
  etat: "script", exercice: 328, musique: "folie",
  titre: "Il gagne l'élection… et perd 🗳️", description: "60 voix contre 40. Être en tête du premier au dernier bulletin ? 1 chance sur 5 seulement. Pourquoi ? La preuve est à trouver sur ximaths.fr, exercice 328 👇", mots_cles: "#maths #probabilités #delegue #apprendresurtiktok",
  calcul: "P(A strictement en tête pendant tout le dépouillement) = (a − b)/(a + b) = 20/100 = 1/5 (comptage exact vérifié).",
  plans: [
    { ton: "excited", decor: "classe", dit: "Léo gagne l'élection…|*et PERD son pari !",
      image: "Léo porté en triomphe, une couronne sur la tête… qui se transforme en balai.",
      qui: [{ p: "leo", x: 540, geste: "saute", humeur: "content" }] },
    { ton: "curious", decor: "classe", dit: "@score 60 voix pour lui,|*40 pour Zoé.",
      image: "Deux barres : 60 bleue, 40 rose." },
    { ton: "curious", decor: "classe", dit: "@ouvre On ouvre les bulletins|*un par un.",
      image: "Une urne. Les bulletins sortent, le score monte petit à petit." },
    { ton: "mischievously", decor: "classe", dit: "@pari Léo parie :|je serai seul en tête|*du DÉBUT à la FIN !",
      image: "Léo tape sur la table. Mamie sourit et lui tend la main." },
    { ton: "shouting", decor: "classe", dit: "@premier Premier bulletin…|@zoe*ZOÉ !",
      image: "Suspense, le bulletin s'ouvre : « Zoé ». Léo se fige." },
    { ton: "excited", decor: "classe", dit: "@chance Avec 60 contre 40,|il n'avait qu'une chance|*sur CINQ !",
      image: "5 petites courbes de score : une seule reste toujours au-dessus de l'égalité." },
    { ton: "mischievously", decor: "soir", dit: "@pourquoi Pourquoi une sur cinq ?|@appel À toi de trouver…|*avant de parier !",
      image: "Léo balaie la classe, couronne sur la tête." },
  ],
};

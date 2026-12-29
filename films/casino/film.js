// Exercice 23. Marche symétrique partant de 3, arrêtée en 0 ou 10 : P(atteindre 10) = 3/10, P(ruine) = 7/10.
export default {
  etat: "script", exercice: 23, musique: "fouine",
  titre: "3 euros contre le casino 🎰", description: "Un jeu 100 % équitable… et pourtant Léo finit ruiné 7 fois sur 10. Pourquoi ? La preuve est à trouver sur ximaths.fr, exercice 23 👇", mots_cles: "#maths #probabilités #casino #apprendresurtiktok",
  calcul: "Marche symétrique partant de 3, arrêtée en 0 ou 10 : P(atteindre 10) = 3/10, P(ruine) = 7/10.",
  plans: [
    { ton: "excited", decor: "plateau", dit: "Léo attaque|le casino…|*avec 3 euros !",
      image: "Léo pose fièrement 3 pièces face à un croupier géant.",
      qui: [{ p: "leo", x: 540, geste: "designe", humeur: "malin" }] },
    { ton: "curious", decor: "plateau", dit: "@pile Pile,|il gagne 1 euro.|@face Face,|il perd 1 euro.",
      image: "Une pièce tourne. Colonne de pièces : +1, puis −1." },
    { ton: "curious", decor: "plateau", dit: "@stop Il s'arrête|à 10 euros…|*ou RUINÉ !",
      image: "Échelle de 0 à 10 : drapeau vert en haut, tête de mort en bas, Léo sur le 3." },
    { ton: "mischievously", decor: "plateau", dit: "@moitie Le jeu est équitable.|Donc une chance sur deux ?|@rate*RATÉ !",
      image: "Carte « 1 sur 2 ? », grosse croix rouge." },
    { ton: "excited", decor: "plateau", dit: "@bas La ruine|est à 3 pas.|@haut La victoire,|*à 7 pas !",
      image: "Deux flèches sur l'échelle : 3 marches vers le bas, 7 vers le haut." },
    { ton: "excited", decor: "plateau", dit: "@trois Il finit gagnant|*3 fois sur 10 !",
      image: "10 petits Léo : 3 dansent, 7 ont les poches vides." },
    { ton: "mischievously", decor: "soir", dit: "3 euros,|3 sur 10… hasard ?|@appel À toi de trouver…|*avant d'être ruiné !",
      image: "Léo retourne ses poches, trouve 3 euros, et y retourne." },
  ],
};

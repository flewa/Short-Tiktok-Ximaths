// Exercice 77. 7^2026 a 1713 chiffres. Derniers chiffres : 7, 9, 3, 1, puis la boucle recommence. 2026 = 4 × 506 + 2, donc 9 (réponse à ne pas dévoiler).
export default {
  etat: "script", exercice: 77, musique: "singes",
  titre: "Mamie bat la calculatrice 🧮", description: "2026 fois le chiffre 7, multipliés entre eux. Quel est le DERNIER chiffre du résultat ? Écris-le en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 77 👇", mots_cles: "#maths #2026 #calculmental #apprendresurtiktok",
  calcul: "7^2026 a 1713 chiffres. Derniers chiffres : 7, 9, 3, 1, puis la boucle recommence. 2026 = 4 × 506 + 2, donc 9 (réponse à ne pas dévoiler).",
  plans: [
    { ton: "excited", decor: "classe", dit: "Mamie bat|une calculatrice…|*SANS CALCULER !",
      image: "La calculatrice de Léo fume ; Mamie tricote tranquillement.",
      qui: [{ p: "mamie", x: 540, geste: "montre", humeur: "malin" }] },
    { ton: "curious", decor: "classe", dit: "@sept Prends 2026 fois|le chiffre 7,|*et multiplie tout.",
      image: "« 7 × 7 × 7 × 7… » défile et remplit l'écran. Compteur : 2026." },
    { ton: "excited", decor: "classe", dit: "@long Résultat :|*1 713 chiffres !",
      image: "Un ruban de chiffres enroule Léo ; la calculatrice explose." },
    { ton: "mischievously", decor: "classe", dit: "@der Mamie veut juste|*le DERNIER chiffre.",
      image: "Mamie attrape le bout du ruban : le dernier chiffre est caché par « ? »." },
    { ton: "curious", decor: "classe", dit: "@boucle Regarde :|@liste*7, 9, 3, 1…|@encore et ça recommence !|*7, 9, 3, 1…",
      image: "7, 49, 343, 2401 : seul le dernier chiffre est en couleur. Il se place sur une roue à 4 cases qui tourne." },
    { ton: "excited", decor: "classe", dit: "@roue Une boucle de 4.|*Plus rien à calculer !",
      image: "La roue accélère, le compteur file vers 2026." },
    { ton: "mischievously", decor: "soir", dit: "@fin Alors,|quel est le dernier chiffre ?|@appel À toi de trouver…|*sans calculatrice !",
      image: "La roue s'arrête derrière un « ? ». Mamie fait un clin d'œil." },
  ],
};

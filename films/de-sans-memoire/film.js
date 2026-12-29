// Exercice 122. P(20 lancers sans 6) = (5/6)^20 = 2,6 % : rare mais possible. Loi géométrique : P(X > n+k | X > n) = P(X > k).
export default {
  etat: "script", exercice: 122, musique: "hyperfun",
  titre: "20 lancers et toujours pas de 6 🎲", description: "« Ça fait 20 fois, le 6 va forcément tomber ! » Non. Le dé ne se souvient de rien, et ça se démontre : ximaths.fr, exercice 122 👇", mots_cles: "#maths #probabilités #hasard #apprendresurtiktok",
  calcul: "P(20 lancers sans 6) = (5/6)^20 = 2,6 % : rare mais possible. Loi géométrique : P(X > n+k | X > n) = P(X > k).",
  plans: [
    { ton: "excited", decor: "cuisine", dit: "Léo rate son 6|pour la 20e fois…|*il CRAQUE !",
      image: "Léo lance le dé, hurle, s'arrache les cheveux. Compteur « 20 ratés ».",
      qui: [{ p: "leo", x: 540, geste: "saute", humeur: "panique" }] },
    { ton: "mischievously", decor: "cuisine", dit: "@sur Il se dit :|le prochain,|*c'est FORCÉMENT un 6 !",
      image: "Bulle de Léo : un 6 doré et brillant." },
    { ton: "curious", decor: "cuisine", dit: "@neuf Mamie prend|un dé tout neuf.|@duel Qui aura son 6|*en premier ?",
      image: "Face à face : le vieux dé usé de Léo, le dé brillant de Mamie." },
    { ton: "excited", decor: "cuisine", dit: "@egal Aucun n'a d'avance !|@chance 1 chance sur 6|*pour les deux.",
      image: "Les deux cartes affichent « 1 sur 6 ». Léo s'étrangle." },
    { ton: "mischievously", decor: "cuisine", dit: "@oubli Le dé|ne se souvient|*de RIEN.",
      image: "Le dé a un petit visage : il regarde les 20 ratés et hausse les épaules." },
    { ton: "mischievously", decor: "soir", dit: "Tu sais le prouver ?|@appel À toi de trouver…|Léo, lui,|*lance encore !",
      image: "Léo relance, encore raté : on retombe sur la première image." },
  ],
};

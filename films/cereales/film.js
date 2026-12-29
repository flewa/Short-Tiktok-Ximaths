// Exercice 109. Dernière image : probabilité 1/6 par paquet, donc 6 paquets en moyenne. Total : 6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1 = 14,7 (réponse à ne pas dévoiler).
export default {
  etat: "script", exercice: 109, musique: "canard",
  titre: "Elle a mangé TOUT le rayon 🥣", description: "6 images à collectionner, 1 au hasard par paquet. Il faut combien de paquets en moyenne pour toutes les avoir ? Donne ton chiffre en commentaire, puis fais valider ta solution sur ximaths.fr, exercice 109 👇", mots_cles: "#maths #probabilités #collection #apprendresurtiktok",
  calcul: "Dernière image : probabilité 1/6 par paquet, donc 6 paquets en moyenne. Total : 6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1 = 14,7 (réponse à ne pas dévoiler).",
  plans: [
    { ton: "excited", decor: "cuisine", dit: "Mamie dévore|tout le rayon céréales…|*pour UNE image !",
      image: "Mamie engloutit les céréales, montagne de paquets vides derrière elle.",
      qui: [{ p: "mamie", x: 540, geste: "saute", humeur: "content" }] },
    { ton: "curious", decor: "cuisine", dit: "@six Il y a 6 images,|@hasard une au hasard|par paquet.",
      image: "Un album à 6 cases vides s'ouvre ; un paquet laisse tomber une image." },
    { ton: "mischievously", decor: "cuisine", dit: "Léo dit :|@naif*6 paquets, facile !",
      image: "Léo tient 6 paquets, l'air malin." },
    { ton: "curious", decor: "cuisine", dit: "@un La première image|est toujours nouvelle.|@doubles Mais après…|*des doubles !",
      image: "La case 1 se remplit. Puis les doubles s'empilent sous l'album." },
    { ton: "excited", decor: "cuisine", dit: "@reste Pour la dernière,|1 chance sur 6.|@seule 6 paquets en moyenne,|*rien que pour elle !",
      image: "Il manque une seule case, elle clignote. 6 paquets s'alignent, un seul est bon." },
    { ton: "mischievously", decor: "soir", dit: "@tout Et pour les 6 images,|combien de paquets ?|@appel À toi de trouver…|*Mamie n'a plus faim !",
      image: "Album complet, compteur « ? paquets ». Mamie gonflée s'écroule." },
  ],
};

// Ibn al-Haytham (Alhazen), Le Caire, vers l'an 1000. Source principale : biographie MacTutor (mathshistory.st-andrews.ac.uk/Biographies/Al-Haytham/), d'après al-Qifti :
// il propose de régler le cours du Nil, al-Hakim le nomme à la tête d'une équipe ; en remontant le fleuve il comprend que c'est impossible ; le calife est cruel et fait assassiner ses ennemis ;
// il semble qu'il ait fait semblant d'être fou, et qu'il ait été enfermé chez lui jusqu'à la mort d'al-Hakim (1021). Autres versions : fuite en Syrie, ou folie jouée à Bassora.
// Maths : dans ses Opuscula il cherche un nombre qui laisse 1 quand on le divise par 2, 3, 4, 5 ou 6 et qui se divise par 7 ; réponse : (7 - 1)! + 1 = 721. C'est le « théorème de Wilson ». Attribué à John Wilson (1741-1793) par Waring en 1770, démontré par Lagrange en 1771.
// Le film ne dit pas qu'il l'a démontré, ni qu'il l'a trouvé pendant son enfermement.
// Calculs : 1×2×3×4×5×6 = 720 ; 720 + 1 = 721 = 7 × 103 ; 1741 - 965 = 776 ans entre les deux naissances.
const plans = [
  { ton: "serious, urgent, storytelling", dit: "@fou Ce savant|*fait semblant d'être fou|@tuer pour ne pas|*être tué." },
  { ton: "storytelling", dit: "@mille Il y a 1000 ans,|Ibn al-Haytham|@promet promet au calife|d'Égypte|@nil *de contrôler le Nil." },
  { dit: "@fleuve Mais devant le fleuve,|il comprend|@impossible que c'est *impossible." },
  { ton: "tense", dit: "@calife Or ce calife|est cruel :|@ennemis *il fait tuer|*ses ennemis." },
  { ton: "excited", dit: "@joue Alors le savant|*joue la folie.|@marche Et ça marche !" },
  { ton: "quiet", calme: true, dit: "@enferme On l'enferme|chez lui,|@mort jusqu'à la mort|du calife." },
  { ton: "warm", dit: "@astuce Ce savant connaît|une astuce incroyable.|@multiplie Multiplie|les nombres|de 1 à 6 :|@r720 *720." },
  { dit: "@ajoute Ajoute 1 :|@r721 *721.|@sept Ce nombre|se divise|*par 7 !" },
  { ton: "excited", dit: "@premiers Et ça marche|avec tous|*les nombres premiers." },
  { ton: "serious", calme: true, dit: "@nom Mais ce théorème|porte le nom|d'un autre :|@wilson *Wilson." },
  { ton: "quiet", calme: true, dit: "@ans Un Anglais né|*plus de 700 ans|@apres *après lui." },
  { ton: "energetic", emprunte: "cine_telephone", dit: "@toi Toi, sur XiMaths,|tu envoies ta copie|@photo *en photo," },
  { emprunte: "cine_trois_etudiants", dit: "et trois|étudiants|@relisent *la relisent." },
  { dit: "@appel Trouve la solution|de l'exercice 144 :|démontrer|ce théorème.", muet: true, dessin(o, t, u) { o.fin(t, u); } },
];
export default {
  style: "relief", rendu: "cine", exercice: 144, sujet: "le théorème de Wilson", musique: "enquete", silence: "enferme", musiqueApres: "antique", reste: 1.1,
  titre: "Il a fait semblant d'être fou pour survivre 🎭",
  description: "Il y a 1 000 ans, Ibn al-Haytham promet au calife d'Égypte de contrôler le Nil. C'est impossible, et le calife est cruel. Alors il fait semblant d'être fou, et on l'enferme chez lui. Ce savant connaissait déjà une astuce sur les nombres premiers : 1×2×3×4×5×6, plus 1, se divise par 7. Aujourd'hui, elle porte le nom d'un autre : Wilson. Sur ximaths.fr, tu envoies la photo de ta copie et trois étudiants te disent ce qui est juste. Pour commencer : l'exercice 144, le théorème de Wilson 👇",
  mots_cles: "#maths #prepa #IbnAlHaytham #MPSI #histoire #nombrespremiers",
  calcul: "1×2×3×4×5×6 = 720 ; 720 + 1 = 721 = 7 × 103 ; 1741 - 965 = 776 ans.",
  plans,
};

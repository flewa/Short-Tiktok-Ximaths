# Studio Ximaths : une vidéo = un fichier

Chaque vidéo est un script `films/<nom>/film.js`. Décors, personnages, musiques, sous-titres et montage sont communs : rien à refaire d'une vidéo à l'autre.

## Produire dix vidéos d'un coup
1. Écrire les dix `films/<nom>/film.js` (modèle : `films/kilometre/film.js`).
2. `node studio/studio.mjs textes tous` : contrôle la clarté et affiche le texte à dire de chaque film.
   Un film marqué `etat: "script"` n'est pas encore mis en scène : `node studio/studio.mjs scripts` rassemble ces films dans `films/SCRIPTS.md` pour validation. Retirer `etat` une fois le film mis en scène.
3. Générer les voix dans ElevenLabs (`eleven_v4`, voix `WUAdt1wuIPYQ1XruI5dW`, français, une prise chacune). L'offre gratuite n'en traite qu'une à la fois : attendre la fin d'une voix avant de lancer la suivante, et produire la vidéo reçue pendant ce temps. Puis `node studio/studio.mjs voix nom1=url1 nom2=url2 …`
4. `node studio/studio.mjs photos <nom>` : planche d'images en quelques secondes, à regarder avant de produire.
5. `node studio/studio.mjs produire tous` : cale la voix, mixe, dessine et vérifie, en parallèle.

Résultat dans `films/<nom>/sortie/` : `<nom>.mp4`, `planche.jpg` (à relire), et deux textes prêts à publier, crédit musique compris : `publication-tiktok.txt` et `publication-youtube.txt` (titre du Short sur la première ligne).
Mesuré sur 4 cœurs, pour 35 s de vidéo : 22 s pour une, 5 min pour dix.

Première fois sur une machine : `npm install` dans `studio/`, puis une transcription pour installer l'outil de calage : `npx hyperframes transcribe voix.mp3 --engine whisper --model base --language fr`.

## Règles de clarté (la commande refuse un film qui les enfreint)
Elles viennent de la courbe de rétention du vestiaire : 76 % à 1 s, environ 30 % à 5 s, puis presque plat jusqu'à 16 s.
- **Accroche** : une phrase de 13 mots au plus, comprise seule. On montre une situation absurde déjà en cours. Jamais « Si… », « Imagine… », « Quand… ».
- **Première image** : un personnage en action, pas une pose.
- **Une seule idée** par vidéo. Une seule question ouverte, à la fin, que l'exercice du site résout.
- **85 mots, 30 s.** Phrases de 16 mots au plus. 7 nombres différents au maximum, ronds de préférence.
- **Montrer avant de dire** : chaque nombre dit est à l'écran, et la même couleur garde le même sens.
- **Un changement à l'image** au moins toutes les 4 s.
- **La fin renvoie au début** pour que la vidéo reboucle.
- Pas de vocabulaire de cours. Les chiffres doivent être vérifiés par un calcul, noté en tête du film.

## Écrire un film
`dit` : `|` sépare les sous-titres, `*` colore, `~` va à la ligne, `@nom` marque un instant réutilisable partout (`des`, `jusqua`, `puis`, `camera.choc`).

| Champ d'un plan | Valeurs |
|---|---|
| `decor` | arrivee, parcours (avec `defile`), carte, stade, classe, soir, cuisine, vestiaire, vestiaire_noir, place, plateau, musee, rue |
| `ton` | indication de jeu pour la voix : excited, mischievously, curious, shouting… |
| `qui[].p` | leo, mamie, papi, zoe, max, lila, nina, marcel, prof, rose, chien |
| `humeur` | content, sourit, neutre, malin, inquiet, panique, surpris, dort, epuise |
| `geste` | repos, montre, montre-g, designe, saute, hausse, ailes, reflechit, traine, pousse, court |
| `tenue` / `dossard` | `"poulet"` / `1` |
| `puis` | changements à un repère : `{ perdu: { humeur: "panique" } }` |
| `montre[].type` | carte, texte, coche, croix, grille, barres, pile, confettis, pouf |
| `camera` | `de`, `a` (zoom), `x`, `y` (centre), `choc` (repère d'une secousse) |
| `min` | durée minimale du plan, en secondes |
| `dessin`, `dessus` | fonction de dessin libre, derrière ou devant les personnages |

Accessoires prêts à l'emploi dans `dessin(o, t)` : `studio/accessoires.js` (panneau, casier, dé, album, paquet, urne, pièce, calculatrice, couronne, flèche, bulle…). `o.ap` fait surgir un objet à un repère, `o.va` anime une valeur, `o.rappel` réaffiche la question sous l'appel final. Garder les panneaux au-dessus de y = 930, sinon les têtes les cachent.

`appel` : repère où s'affiche « Trouve la solution… ximaths.fr » (par défaut `@appel`).

## Style « histoire » (vraies histoires de mathématiciens)
Dessin à plat, rapide à produire. Mettre `style: "histoire"` ; le dessin vient de `histoire.js`, dans l'esprit de la vidéo Galois.
- **Récit en boucles** : enjeu (un personnage, un risque, une urgence) → question → fausse piste (on fait croire A, c'est B) → relance avant que la boucle se ferme.
- Limites propres à ce style : 205 mots, 66 s, 10 nombres, phrases de 20 mots. Viser un plan toutes les 2 à 4 s.
- Un plan = `dit`, `cam: { de, a, choc }` et `scene(o, t, u)` : `t` temps du film, `u` temps depuis le début du plan. `muet: true` cache les sous-titres (carton de fin, `o.fin`).
- `o` fournit les personnages (`o.perso({ p: "abel", yeux, bouche, mains… })`), les décors (`mur`, `fenetre`, `etagere`, `bureau`, `table`, `cadre`) et les objets (`feuille`, `lettre`, `pile`, `bougie`, `plume`…).
- `silence: "repère"` coupe la musique 2,5 s à cet instant ; `sujet` complète la ligne de l'exercice sur le carton de fin.
- Chaque fait doit avoir une source, notée en tête du film.

## Style « relief » : vraies histoires en 3D (Blender)
**Lire `METHODE.md` avant de commencer** : étapes, défauts à éviter, calcul rapide.
- Déjà prêts : plans calculés dans `relief/reserve/` (aperçu `catalogue.jpg`), décors dans `relief/decors.py`, personnages dans `histoire.js`.
Modèle : `films/abel/`. C'est le style à prendre pour les histoires de mathématiciens. Mêmes règles de récit et mêmes limites que « histoire », mais les personnages dessinés jouent dans des décors 3D éclairés, avec une caméra qui bouge vraiment.
- `film.js` : texte, repères, et les dessins animés. `acteurs: { abel: (o, t) => ({ yeux, bouche, mains… }) }` pour les personnages, `ecrans` pour ce qui s'écrit (tableau, lettre, téléphone).
- `scenes.py` : une fonction `pN(S)` par plan construit le décor avec `studio/relief/relief.py` (`mur`, `table`, `pile`, `sapin`, `texte`, `acteur`…) et renvoie `anime(t, u)`, qui place les objets et la caméra (`S.cam`, `S.secoue`). `SANS` liste les plans sans 3D.
- Effets du montage, dans `film.js` : `vitesse` (lignes de vitesse), `eclairs`, `reprises` (images déjà vues en rafale), `calme: true` (pas de passage rapide), `sansTexte`, `sons` (bruitages de `studio/sons/`), `musiqueApres` (morceau après le silence).
- Rythme : changer d'angle ou d'échelle toutes les 1 à 1,5 s, sur un mot fort. Le bas de l'image, sous 1 300 pixels, reste libre pour le sous-titre.
- **Essai avant le calcul final**, une image sur trois en petite taille : `IM=essai python studio/relief/relief.py films/<nom> 0,3,6… 22`, puis `IM=essai node studio/relief/montage.mjs films/<nom> 1.2,1.4 photo planche.jpg`.
- `produire <nom>` enchaîne tout. Durée de calcul et façons de la réduire : `METHODE.md`. `plans=3,11` ne recalcule que ces plans, `garde=1` reprend un calcul interrompu. Blender (430 Mo) s'installe seul la première fois.

## Style « relief » en rendu « cinéma » (`rendu: "cine"`)
Modèle : `films/hippase/`. Tout est en volume (personnages compris), avec de vraies matières et une vraie lumière calculées par `relief/cine.py`, puis un passage en 60 images/s et des effets d'objectif par `relief/optique.py`. Mêmes règles de récit.
- `scenes.py` : une fonction `pN(S)` par plan, qui renvoie `anime(t, u)`. Le moteur fournit ciels, brume, mer, pluie, éclairs, feu, rayons, lumière sous l'eau, marbre, bois, `Perso` (visage, barbe, capuche, casquette, lunettes, mains).
- Dans `film.js` : `pas` par plan (1 image calculée sur 1, 2 ou 3, le reste est deviné), `coupes` (changements de caméra dans un plan : rien n'est deviné par-dessus), `optique: { lueur, seuil, trait, chaud, expo, sat }` par plan.
- Témoins : `studio/relief/essai_cine.sh <film> planche.jpg "0:.2,.8 3:.5"`. Un seul plan à refaire : `produire <film> plans=3`.

## Musique
Morceaux de Kevin MacLeod, liste dans `musiques/musiques.json`. Licence CC BY 4.0 : **le crédit est obligatoire dans la description**, il est déjà dans les deux textes de publication.

## Publier
Chaque vidéo sort sur TikTok **et** en Short sur YouTube, avec deux textes différents : dans Metricool, créer une publication par réseau, jamais une seule pour les deux.
- `mots_cles` ne contient que les mots-clés communs : `#apprendresurtiktok` et `#shorts` s'ajoutent tout seuls au bon texte.
- `youtube: { titre, description, mots_cles }` (facultatif) remplace le titre ou la description du Short. Sans lui, le titre est celui de TikTok suivi de `#maths`.
- `node studio/studio.mjs publications <nom>` réécrit les deux textes sans refaire la vidéo.
- TikTok : public, étiquette IA cochée. YouTube : Short public, catégorie Éducation, pas conçu pour les enfants.
- Limite gratuite de Metricool : 20 publications par mois civil, comptées **par réseau**. Une vidéo sur TikTok et YouTube en prend deux, donc dix vidéos par mois au maximum.

# Méthode : faire une vidéo « histoire » en 3D, du sujet à la livraison

Écrite après la vidéo sur Abel (`films/abel/`), qui sert de modèle. À lire en entier avant d'en commencer une nouvelle. Le détail des commandes est dans `LISEZMOI.md`.

## Ce qui a été demandé et reste valable
- Très clair avant tout : l'accroche se comprend en 2 secondes.
- Montage dynamique, vraie 3D Blender, dessins soignés. Une image fixe ou un simple zoom ne suffit pas.
- Voix Nicolas Petit (`WUAdt1wuIPYQ1XruI5dW`), à garder. Musique présente, qui ne fait pas « IA », jamais au-dessus de la voix.
- De vraies histoires de mathématiciens : ce sont les plus vues (Galois 30 013 vues, Riemann 16 355, Sophie Germain 6 288 ; vidéos à bonshommes 428 à 701).
- « Trouve la solution », jamais « Découvre la solution ». Rien n'est publié ni programmé sans accord.

## Étapes
1. **Sujet et faits.** Un mathématicien, une injustice ou un danger, un lien direct avec un exercice du site. Chaque fait et chaque date ont une source, notée en tête de `film.js`. Écrire à part ce qu'on simplifie (Abel : grand prix partagé avec Jacobi) et le signaler à la livraison.
2. **Récit en boucles.** Enjeu → question → fausse piste → relance, avant que la boucle précédente se ferme. 190 mots, 55 s, phrases courtes. Le fait qui porte la chute doit être **visible à l'écran** (Abel : la tombe dit « mort le 6 avril 1829 », la lettre est du 8).
3. **Voix.** Une seule prise, accélérée de 7 % (`atempo=1.07`). Un silence d'environ 1,3 s après la phrase la plus forte.
4. **Découpage.** Un repère `@nom` sur chaque mot fort. Un plan toutes les 2 à 3 s, et dans chaque plan un changement d'angle ou d'échelle toutes les 1 à 1,5 s, calé sur un repère. Écrire pour chaque plan : décor, geste du personnage, objet qui bouge, mouvement de caméra.
5. **Reprendre avant de créer.** Pour chaque plan, dans cet ordre : un plan déjà calculé (`reserve/catalogue.jpg`), sinon un décor existant (`decors.py`), sinon un décor nouveau. Viser **2 ou 3 décors nouveaux au plus** par vidéo. `film.js` contient les visages et ce qui s'écrit, `scenes.py` la 3D.
6. **Images témoins** : 3 à 5 par plan, à 36 % (30 s pour 30 images) : `studio/relief/essai.sh <nom> temoins planche.jpg "0:.1,.5 3:.2"`. Corriger les cadrages.
7. **Essai animé** : `studio/relief/essai.sh <nom> anime <dossier>` calcule une image sur six en petit et la monte avec sous-titres et passages (35 s). Regarder **toutes** les planches. C'est ici que se voient les vrais défauts, jamais après le calcul final.
8. **Son** : vérifier les niveaux, puis faire réécouter le mixage par la reconnaissance vocale : le score doit rester proche de celui de la voix seule (Abel : 0,946 contre 0,953).
9. **Calcul final**, en arrière-plan, une seule fois.
10. **Contrôle** : planche, **4 ou 5 images en pleine taille** (un ciel en marches d'escalier ne se voit pas en petit : à faire aussi avant le calcul final), durée, volume, textes à 0 erreur. Puis envoi, et seulement ensuite la question de la publication.

## Défauts déjà rencontrés, à éviter d'emblée
| Défaut | Règle |
|---|---|
| Texte coupé sur les bords | L'image est étroite : reculer la caméra jusqu'à voir tout le mot, avec une marge. |
| Feuilles, confettis ou poussière sur les visages | Les faire voler derrière le personnage (`y` plus grand) ou les retirer quand le visage compte. |
| Sous-titre sur un visage ou sur un texte 3D | Visage au-dessus de 1 300 px. Texte déjà écrit en 3D : `sansTexte`. |
| Caméra qui traverse un personnage au changement d'angle | Déplacer hors champ ce qui ne sert plus. |
| Halo qui blanchit l'image | Opacité de 0,05 à 0,2, jamais plus, et placé derrière le personnage. |
| Personnage qui cligne des yeux au moment d'une surprise | `yeux: "rond"` ne cligne pas. |
| Teint gris dans les scènes de nuit | Déjà réglé : les personnages gardent un teint clair. |
| Musique plus forte que la voix | Déjà réglé : toutes les musiques sont ramenées au même niveau. |
| Vent ou ambiance trop forts dans un silence | Volume de 0,15 à 0,25. |
| Écriture au tableau pas finie avant la coupe | Finir d'écrire 0,3 s avant la fin du plan. |
| Ciel ou fond en marches d'escalier | Texture trop petite : échelle 2 au moins pour ce qui est loin et large. |
| Sous-titre sur le bas du visage en gros plan | Viser plus bas avec la caméra : le visage remonte dans l'image. |
| Objet symbolique peu lisible en petit (une casquette ressemblait à un casque) | Choisir une forme reconnue au premier coup d'œil : un violon a marché. |
| Voix refusée : « Free generations are busy » | Rien n'est débité. Un essai par tour, puis attendre une vingtaine de minutes ; avancer les essais avec des temps estimés. |
| Bord du ciel visible | La caméra tourne trop sur le côté dans un décor extérieur. |

# Plan pour calculer vite

## Où part le temps (mesuré sur Abel, 4 cœurs, sans carte graphique)
Première version : 1 478 images en 3D, 54 min de calcul, puis 2 min de montage. Une image occupe un cœur 8 à 9 s, et **tout** ce temps va aux rayons de lumière : la préparation de l'image ne coûte rien. Le temps suit donc exactement le nombre d'images × la taille × le nombre de rayons.

| Levier | Mesure | Où |
|---|---|---|
| 2 rayons par point au lieu de 4 | 8,2 s → 4,0 s par image, léger grain gommé au montage | par défaut ; `ECH=4` pour la qualité maximale |
| Deviner une image sur deux | 0,75 s au lieu de 4 à 8 s ; ressemblance 0,93 à 0,98 sur les plans calmes, 0,58 à 0,84 quand des feuilles volent | `demi: true` sur un plan calme |
| Reprendre un plan de la réserve | 0 s de calcul 3D | `emprunte: "telephone"` |
| Découper les plans longs | les 4 cœurs travaillent jusqu'à la fin | automatique |
| Corriger un seul plan | quelques minutes au lieu de tout refaire | `produire <nom> plans=9` |
| Reprendre un calcul interrompu | rien n'est perdu | `garde=1` |

Essayés sans gain : retirer les lampes cachées, changer le filtre des points, garder ou non les données en mémoire. Ne pas les retenter.

## Objectif pour une vidéo de 55 s
| | Images à calculer | Temps de calcul 3D estimé |
|---|---|---|
| Abel, première version | 1 478 | 54 min (mesuré) |
| Mêmes plans, réglages rapides | 1 478 | environ 27 min |
| + un tiers des images en plans calmes `demi` | environ 1 230 | environ 23 min |
| + fin commune et un ou deux plans empruntés | environ 1 000 | environ 18 min |
| **Cantor** (51 s, réglages rapides, fin commune empruntée) | 1 283, dont une quarantaine devinées | **24 min (mesuré)**, plus 2 min de montage |

Les lignes « environ » restent des estimations. Pour descendre sous 24 min : emprunter un ou deux plans d'histoire et mettre plus de plans calmes en `demi`.

## Rendu « cinéma » (`rendu: "cine"`, modèle Hippase, 47,6 s)
Mesuré : 613 images calculées, environ 32 min de 3D, 19 min pour passer à 60 images/s et ajouter les effets d'objectif, 2 min 30 de montage. Soit **environ 55 min**, le double de l'ancien style.
- Réglages retenus : 50 % de la taille, 4 rayons par point puis débruitage, `pas` 3 sur les plans calmes, 2 ailleurs, 1 pour une explosion. Plus de rayons ne se voit pas et coûte trois fois plus.
- Ce qui a fait gagner le plus : une petite carte du ciel (`sample_map_resolution`), les boucles de cheveux fusionnées en une maille, pas d'arbre de lumières.
- **Sous-titre : rien d'important entre 67 % et 78 % de la hauteur.** Le vérifier sur les témoins avant le calcul : quatre plans ont dû être refaits pour ça (21 min).
- Vérifier aussi : tête entière dans le cadre, doigt ou main devant le visage, objet modèle resté à l'origine (passer par `forme()`).
- Bruitages forts (tonnerre, pierres) : volume 0,15 à 0,4, sinon ils couvrent la voix. `studio.mjs son <film>` refait seulement le son.
- Plans rangés dans la réserve pour ce style : `cine_capuches`, `cine_epave`, `cine_telephone`, `cine_trois_etudiants`. Ne pas les mélanger avec les plans dessinés.

## Règles
1. **Un seul calcul final.** Ce qui a coûté le plus après le calcul lui-même, ce sont les reprises : tout voir dans l'essai animé.
2. `demi: true` quand rien ne vole et que personne ne marche : visage qui parle, lettre posée, chaise, calendrier arrêté, portrait. Jamais sur un choc, un objet qui tombe, des feuilles, une marche ou une foule (essai sur la tombe d'Abel : l'enveloppe qui tombe bave).
3. La fin est toujours la même : `telephone`, `trois_etudiants`, puis le carton. La phrase dite peut changer un peu, le plan s'étire à sa durée.
4. Ranger dans la réserve chaque nouveau plan réutilisable, et dans `decors.py` chaque nouveau décor. La réserve pèse 33 Mo pour 21 plans : n'y mettre que ce qui resservira.
5. Un plan emprunté montre le même personnage : `gauss_pile` pour une histoire où Gauss ignore quelqu'un, `cauchy_egare` pour un mémoire perdu (Galois). Jamais Abel à la place d'un autre. Sans personnage, donc utilisables partout : `zero_un` (les nombres entre 0 et 1), `deux_infinis`, `chaise_vide`. Le nom « N. H. Abel » se lit sur `gauss_recoit`, `cauchy_lit` et `savant_trouve`.
6. Ne pas reprendre plus de 3 ou 4 plans par vidéo, et pas les mêmes deux vidéos de suite (hors fin commune) : les abonnés le verraient.
7. Plusieurs vidéos d'un coup : préparer et valider tous les essais d'abord, puis lancer les calculs finaux à la suite, sans surveillance.

## Ranger un plan dans la réserve
`ffmpeg -framerate 30 -start_number <première> -i films/<nom>/sortie/relief/im/%d.jpg -frames:v <nombre> -vf crop=776:1380,hqdn3d=2:2:3:3 -c:v libx264 -crf 23 -pix_fmt yuv420p studio/relief/reserve/<plan>.mp4`
Les images calculées ne sont pas gardées d'une session à l'autre : ranger avant de finir. Pour une feuille sans numéro d'exercice : `COPIE="Ma copie"` (voir `films/abel/film.js`).

## Décors antiques communs (`studio/relief/antique.py`)
À reprendre pour toute histoire antique : `from antique import *`. Colonnes, torches, barque, tempête, temple, nuit ; et depuis Archimède : `archimede`, `soldat(chef=, bouclier=)` + `arme`, `glaive`, `scutum`, `galere` + `rame`, `rempart`, `engrenage`, `griffe`, `boule_cylindre`. Dans `films/archimede/scenes.py` : `maison` (pièce, porte sur la ville en feu), `cercle`/`trait`/`montre` (dessin lumineux qui se trace), `ville`, `jardin`, `tombeau`, `cypres`, `ronces` (qui poussent).
- Faire valider le texte avant la voix : une voix refaite coûte environ 1 050 crédits ElevenLabs.
- Après un nouveau calage, supprimer `sortie/relief/info.json` : sinon les images témoins gardent l'ancien minutage.
- Texte : phrases complètes, et le nom plutôt que « lui » quand on change de personnage.
- Une flamme juste derrière une tête fait des « oreilles » : `maison(S, flammes=False)` pour un gros plan. Une lampe `S.point` se reflète dans le verre : `visible_glossy = False`.
- Mesuré pour Archimède (53,8 s, environ 660 images 3D) : 69 min de calcul, 3 min de montage.

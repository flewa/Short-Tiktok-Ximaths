# Le vestiaire du Nouvel An : script v4, quatre boucles, décors 3D, voix et musique

Vidéo 1 · exercice 226 (dérangements) · 1080×1920, 30 i/s, 49 s · voix off et musique

**Le pari de Léo :** si personne n'a son propre manteau, il lave toute la vaisselle.

| Boucle | Enjeu | Question | Fausse piste | Relance |
|---|---|---|---|---|
| 1 · 0-14,7 s | La vaisselle, et la lumière qui va revenir | Quelqu'un a le sien ? | Neuf ratés, il en reste un… et c'est perdu | Revanche : 10 000 invités ! |
| 2 · 14,7-29,3 s | Une pile d'assiettes géante | Tu paries avec lui ? | Le risque descend à 0,1 %… puis claque sur 36,8 % | Pourquoi le MÊME risque ?! |
| 3 · 29,3-37,5 s | Comprendre | Pourquoi la taille ne change rien ? | La foule fait plonger la balance, puis tout s'équilibre | Et ce nombre… |
| 4 · 37,5-48,2 s | Le nombre mystère | Pourquoi e ? | Le e jaillit du manteau | **Laissée ouverte : la réponse est sur ximaths.fr** |

## Décors, voix et sous-titres
La voix est l'horloge. Sous-titres : un à trois mots à la fois, calés mot par mot.

| Temps | Décor | Voix et sous-titres |
|---|---|---|
| 0,0-3,2 | Cuisine, tour d’assiettes | Si personne n’a son manteau, Léo lave TOUT ! |
| 3,2-6,2 | Vestiaire : la fête, puis le noir | 10 invités, 10 manteaux… panne de courant ! |
| 6,2-8,1 | Bagarre dans le noir | Chacun attrape un manteau au hasard. |
| 8,1-14,7 | Lumière : un par un, puis gros plan sur le dernier | Quelqu’un a le sien ? Raté. Raté. Encore raté. Plus qu’un… PERDU ! |
| 14,7-22,3 | Place enneigée, 10 000 invités | Revanche : 10 000 invités ! Sur 10 000, quelqu’un aura FORCÉMENT le sien ! Tu paries avec lui ? 3… 2… 1… |
| 22,3-29,3 | Plateau de jeu, tableau lumineux | Risque de perdre à 10 invités : 36,8 %. Et à 10 000 ? 36,8 % aussi ! |
| 29,3-37,5 | Musée, balance | Pourquoi le même risque ? Chacun a 1 chance sur 10 000. Mais ils sont 10 000 à essayer. En moyenne, 1 seul retrouve le sien. À 10 comme à 10 000. |
| 37,5-42,6 | Rue à l’aube : le e jaillit du manteau | Et ce 36,8 % ? Il cache un e ! L’exponentielle se cachait dans le vestiaire ! |
| 42,6-48,2 | Appel : Trouve la solution et explore plus de défis sur ximaths.fr, Exercice 226 | Mais pourquoi e ? La réponse ? À toi de la trouver ! |
| 48,2-48,9 | Noir : la boucle repart | |

## Son
- Voix : ElevenLabs v4, « Voix Nicolas Petit ton Animateur Radio » (voice_id `WUAdt1wuIPYQ1XruI5dW`).
- Musique : ElevenLabs Music v2.5, instrumentale, 112 bpm demandés, style « casse de dessin animé ».
- `decors/son.sh` prépare le mixage : musique basse sous la voix, presque coupée sur la panne et le décompte, coupée juste avant « 36,8 % aussi ! », puis montée pendant l'appel.
- Changer la voix : remplacer `assets/audio/voix.mp3`, relancer `caler.py` avec le nouvel horodatage, `sous-titres.py`, `son.sh`, puis ajuster les repères `CALE` dans `index.html`.

## Vérification des chiffres
- P(personne n'a le sien) = Σ (−1)^k / k!, pour k de 0 à n (exercice 226).
- n = 10 : 0,36787946… ; n = 10 000 : 0,36787944…, soit 1/e.
- Nombre moyen de manteaux bien rendus : n × 1/n = 1 pour tout n (exercice 243).
- « Quelqu'un aura forcément le sien » est l'erreur de Léo ; la vidéo la corrige.

## Accroches de rechange
- À minuit, quelqu'un va repartir avec TON manteau
- 10 invités ou 10 000 : la probabilité est la même (dévoile la chute)

## Légende proposée
Léo a parié sa vaisselle. 10 invités ou 10 000, tu aurais misé avec lui ? 🧥🍽️
Exercice 226 sur ximaths.fr (lien en bio).
#maths #probabilités #prepa #mpsi #licencemaths

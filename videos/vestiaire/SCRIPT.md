# Le vestiaire du Nouvel An : script v4, quatre boucles, décors 3D (version muette)

Vidéo 1 · exercice 226 (dérangements) · 1080×1920, 30 i/s, 48 s · aucun son

**Le pari de Léo :** si personne n'a son propre manteau, il lave toute la vaisselle.

| Boucle | Enjeu | Question | Fausse piste | Relance |
|---|---|---|---|---|
| 1 · 0-13,6 s | La vaisselle, et la lumière qui va revenir | Quelqu'un a le sien ? | Neuf ratés, il en reste un… et c'est perdu | Revanche : 10 000 invités ! |
| 2 · 13,6-27,7 s | Une pile d'assiettes géante | Tu paries avec lui ? | Le risque descend à 0,1 %… puis claque sur 36,8 % | Pourquoi le MÊME risque ?! |
| 3 · 27,7-37,9 s | Comprendre | Pourquoi la taille ne change rien ? | La foule fait plonger la balance, puis tout s'équilibre | Et ce nombre… |
| 4 · 37,9-47,5 s | Le nombre mystère | Pourquoi e ? | Le e jaillit du manteau | **Laissée ouverte : la réponse est sur ximaths.fr** |

## Décors et sous-titres
Un à trois mots à la fois, écrits dans `decors/sous-titres.txt` puis injectés par `python3 decors/sous-titres.py`. Lus à la suite, ils forment aussi le texte de la voix off.

| Temps | Décor | Sous-titres |
|---|---|---|
| 0,0-3,2 | Cuisine, tour d’assiettes | Si personne n’a son manteau, Léo lave TOUT ! |
| 3,2-6,0 | Vestiaire : la fête, puis le noir | 10 invités, 10 manteaux… panne de courant ! |
| 6,0-8,5 | Bagarre dans le noir | Chacun attrape un manteau au hasard. |
| 8,5-13,6 | Lumière : un par un, puis gros plan sur le dernier | Quelqu’un a le sien ? Raté. Raté. Encore raté. Plus qu’un… PERDU ! |
| 13,6-22,4 | Place enneigée, 10 000 invités | Revanche : 10 000 invités ! Sur 10 000, quelqu’un aura FORCÉMENT le sien ! Tu paries avec lui ? 3… 2… 1… |
| 22,4-27,7 | Plateau de jeu, tableau lumineux | Risque de perdre à 10 invités : et à 10 000 ? 36,8 % aussi ! |
| 27,7-37,9 | Musée, balance | Pourquoi le même risque ?! Chacun a 1 chance sur 10 000. Mais ils sont 10 000 à essayer. En moyenne, 1 seul retrouve le sien. À 10 comme à 10 000. |
| 37,9-42,8 | Rue à l’aube : le e jaillit du manteau | Et ce 36,8 % ? Il cache un e ! L’exponentielle se cachait dans le vestiaire ! |
| 42,8-47,5 | Appel : Trouve la solution et explore plus de défis sur ximaths.fr, Exercice 226 | Mais pourquoi e ? La réponse ? À toi de la trouver ! |
| 47,5-48,2 | Noir : la boucle repart | |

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

# Le vestiaire du Nouvel An : script v2 (version muette)

Vidéo 1 · exercice 226 (dérangements) · 1080×1920, 30 i/s, 42 s · aucun son

## Accroches testées
| Mécanisme | Accroche | Verdict |
|---|---|---|
| Question + situation absurde | **Et si PERSONNE ne repartait avec SON manteau ?** | **Retenue** : se comprend en une seconde, sans son, et l'image la montre |
| Enjeu personnel | À minuit, quelqu'un va repartir avec TON manteau | Bonne variante à tester |
| Paradoxe | 10 invités ou 10 000 : la probabilité est la même | Forte, mais dévoile la chute |

## Déroulé
| Temps | Image | Texte à l'écran |
|---|---|---|
| 0,0-3,4 | Fête, Léo devant son manteau corail. À 1,5 s, coupure : il ne reste que des yeux. | Et si PERSONNE ne repartait avec SON manteau ? |
| 3,4-5,8 | Bagarre dans le noir, manteaux qui volent. | 10 invités, 10 manteaux, au hasard |
| 5,8-9,0 | Lumière : tout le monde est mal habillé. Le géant porte le manteau corail. | Aucun n'a le sien. Quelle probabilité ? |
| 9,0-11,8 | Dézoom jusqu'à 10 000 stickmen (100 × 100, réellement dessinés). | Et avec 10 000 invités ? |
| 11,8-15,2 | Ola dans la foule, compte à rebours. | Plus probable ? Moins probable ? Parie ! |
| 15,2-25,2 | La foule tombe dans un plateau de balance, qui finit à l'équilibre. | Chacun a 1 chance sur 10 000 / mais ils sont 10 000 à essayer / En moyenne, 1 seul retrouve le sien. À 10 comme à 10 000 |
| 25,2-31,2 | Deux compteurs s'arrêtent sur la même valeur. | 10 invités 36,8 % = 10 000 invités 36,8 % |
| 31,2-36,0 | Léo ouvre son manteau : un « e » en jaillit. | 36,8 % ≈ 1/e. L'exponentielle se cachait dans le vestiaire |
| 36,0-41,5 | Léo montre l'adresse. | Pourquoi e ? Trouve la solution et explore plus de défis sur ximaths.fr. Exercice 226 |
| 41,5-42,2 | Nouvelle coupure, les yeux : la boucle repart sur la fête. | |

## Vérification des chiffres
- P(personne n'a le sien) = Σ (−1)^k / k!, pour k de 0 à n (exercice 226).
- n = 10 : 1 334 961 / 3 628 800 = 0,3678794…
- n = 10 000 : 0,3678794…, soit 1/e à la précision affichée.
- Nombre moyen de manteaux bien rendus : n × 1/n = 1 pour tout n (exercice 243).

## Légende proposée
10 invités ou 10 000 : ta chance de voir TOUT LE MONDE repartir avec le mauvais manteau est… 🧥
Tu avais parié quoi ? Exercice 226 sur ximaths.fr (lien en bio).
#maths #probabilités #prepa #mpsi #licencemaths

**Relancer la vue :** « Tu as retrouvé le manteau corail dans la foule ? » en commentaire épinglé.

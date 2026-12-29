# Le kilomètre fantôme : script

Vidéo 2 · exercice 219 (corde universelle) · 1080×1920, 30 i/s, 53,7 s · voix off et musique

**Le pari :** Léo a couru 10 km en 50 minutes, sans s'arrêter. Mamie parie que, quelque part, il a couru 1 km en 5 minutes pile. Le perdant finit en poulet.

| Boucle | Enjeu | Question | Fausse piste | Relance |
|---|---|---|---|---|
| 1 · 0-22 s | Finir en poulet | 1 km en 5:00 pile ? | De borne en borne, jamais 5:00 : Léo croit avoir gagné | « Sauf que… » |
| 2 · 22-31 s | Le pari de Léo | Et sans partir d'une borne ? | Trop lent, trop rapide | Perdu, Mamie double la mise |
| 3 · 31-47,5 s | Le pari de Mamie | 3 km en 15:00 ? | On croit que ça marche pareil : 14:45 partout | Pourquoi 1, et pas 3 ? |
| 4 · 47,5-53,7 s | Les deux sont en poulet | Et 2,5 km ? | | **Laissée ouverte : ximaths.fr** |

## Texte dit
Si Mamie gagne son pari, Léo finit en poulet ! Léo court 10 kilomètres en 50 minutes, sans s'arrêter. Il sprinte, il traîne, un chien le poursuit… Mamie parie : quelque part, il a couru 1 kilomètre en 5 minutes pile. On vérifie ? 5 minutes 45. 4 minutes 55. 4 minutes 05. Jamais 5 minutes ! Léo a gagné ! Sauf que… qui t'oblige à partir d'une borne ? Décale le départ. Trop lent… trop rapide… donc entre les deux : 5 minutes pile ! Perdu ! Mamie double la mise : 3 kilomètres en 15 minutes pile ! Tu paries avec elle ? 3… 2… 1… 14 minutes 45. Partout ! Pourquoi 1 kilomètre marche, et pas 3 ? 10 morceaux de 1 remplissent la course. Mais avec 3, il reste 1 kilomètre… et le retard se cache dedans ! Et 2 kilomètres et demi, ça marche ? À toi de trouver !

## Vérification des chiffres
Temps de passage au kilomètre s, en minutes : T(s) = 5s + (10/9)·(sin²(πs/3) − 0,075 s).
- T(10) = 50:00, et T est strictement croissante (allure entre 3:45 et 6:05 au km) : Léo ne s'arrête jamais.
- De borne en borne : 5:45, 4:55, 4:05, et ainsi de suite. Jamais 5:00.
- Fenêtre de 1 km : 5:00 exactement en partant du km 0,9586. L'existence est garantie pour toute course (exercice 219 avec n = 10, valeurs intermédiaires).
- Fenêtre de 3 km : 14:45 quel que soit le départ. 3 × 14:45 + 5:45 = 50:00.
- 2,5 km : 10 / 2,5 = 4 est entier, donc la réponse est oui. Elle n'est pas donnée dans la vidéo.

## Son
Voix ElevenLabs v4, « Nicolas Petit » (`WUAdt1wuIPYQ1XruI5dW`). Musique ElevenLabs Music v2.5, instrumentale. Changer la voix : remplacer `assets/audio/voix.mp3`, puis `caler.py mots.json`, `sous-titres.py` et `son.sh` dans `decors/` (les silences de `son.sh` sont à reprendre à la main).

## Publication
**Titre :** Mamie parie qu'elle sait un truc sur ta course 🏃🐔
**Description :** 10 km en 50 min : as-tu forcément couru 1 km en 5 minutes pile ? Et 3 km en 15 ? Trouve la solution sur ximaths.fr (exercice 219) 👇 #maths #running #prepa #apprendresurtiktok

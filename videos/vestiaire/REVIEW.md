# Revue : Le vestiaire (version muette)

**Choix.** Un seul plan de dessin continu (`assets/film.js`, fonction pure du temps) plutôt qu'un fichier par scène : le dézoom de 10 à 10 000 et les personnages traversent plusieurs scènes. Les textes sont dans `index.html` ; accroche et appel à l'action sont des variables.

**Vérifié.** Images relues sur toute la durée (1 par seconde) et passages rapides (chute de la foule, échange de manteaux, jaillissement du e). Chiffres : voir `SCRIPT.md`. Les dix manteaux portés forment bien un dérangement.

**Alertes gardées.**
- `film_silent` : version muette demandée.
- `canvas_content_at_edge` : la foule et les invités touchent volontairement les bords.
- `outside_safe_zone` : léger débord sur YouTube Shorts seulement, la vidéo vise TikTok.
- `nested_structure`, `track_too_dense` : conséquence du plan continu.

**Point le plus faible.** De loin, la foule se lit comme une texture ; c'est le dézoom qui fait comprendre que ce sont des personnes.

**Non vérifié.** Lecture sur un vrai téléphone, dans l'application TikTok.

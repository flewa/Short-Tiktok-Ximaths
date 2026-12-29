# Décors 3D
- `decors.py` : les scènes Blender (`uv pip install bpy`, Python 3.13). `python decors.py cuisine sortie/ 1 56` rend un décor ; `all` les rend tous.
- Le « e » demande la police STIX en .ttf : `POLICE_E=stix.ttf` (convertie depuis `assets/fonts/stix-two-text-latin-700-italic.woff2`).
- Les images utilisées par la vidéo sont dans `assets/decors/`.
- `sous-titres.txt` : début, durée, texte (`*` = couleur, `~` = retour à la ligne) ; `python3 sous-titres.py` les écrit dans `index.html`.

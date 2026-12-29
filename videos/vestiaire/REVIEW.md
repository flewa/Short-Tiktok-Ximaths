# Revue : Le vestiaire (v3, décors 3D, voix et musique)

**Choix.** Les personnages sont dessinés en code (`assets/film.js`, fonction pure du temps) sur des décors rendus dans Blender (`decors/decors.py`). La voix est l'horloge : `CALE`, dans `index.html`, fait correspondre l'instant de la voix et celui du dessin.

**Vérifié.** Fichier final relu à une image par seconde, plus les passages rapides. Paroles confirmées par une transcription indépendante (Whisper). Son mesuré : -14,4 LUFS, crête à -3,4 dBFS, musique 16 dB sous la voix. Chiffres : voir `SCRIPT.md`. Les dix manteaux portés forment bien un dérangement.

**Alertes gardées.**
- `outside_safe_zone` : sous-titres à 70 % de la hauteur, comme dans les références. Garder une légende courte sur TikTok.
- `line_unread` : groupes de mots brefs, la voix les dit en même temps.
- `canvas_content_at_edge` : la foule et les décors touchent volontairement les bords.

**Non vérifié.** Le son a été mesuré, pas écouté. Lecture sur un vrai téléphone, dans l'application TikTok.

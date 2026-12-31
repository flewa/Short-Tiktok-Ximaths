#!/bin/bash
# Essais avant le calcul final. À lancer depuis la racine du projet.
#   essai.sh <film> temoins planche.jpg "0:.1,.5 3:.2"   images choisies : plan:fraction (36 %, 6 par ligne)
#   essai.sh <film> anime dossier                        tout le film, une image sur six à 24 %, sous-titres compris -> dossier/essai1.jpg, essai2.jpg, essai3.jpg
set -e; F=films/$1; I=$F/sortie/relief; PY=~/.cache/ximaths-blender/bin/python; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
rendu() { IM=$1 xargs -P 4 -I{} "$PY" studio/relief/relief.py $F {} $2 < "$T/liste" 2>&1 | grep -E "Error|scenes.py" | sort | uniq -c || true; }
if [ "$2" = temoins ]; then
  python3 - "$4" $I/info.json > "$T/liste" <<'P'
import json, sys
i = json.load(open(sys.argv[2])); p = i["plans"] + [i["fin"]]
for q in sys.argv[1].split():
    k, f = q.split(":"); k = int(k); print(",".join(str(max(int(p[k] * 30) + 1, round((p[k] + (p[k + 1] - p[k]) * float(x)) * 30))) for x in f.split(",")))
P
  rm -rf $I/vue; rendu vue 36; n=0; for f in $(tr ',' ' ' < "$T/liste"); do n=$((n + 1)); cp $I/vue/$f.jpg "$T/$n.jpg"; done
  ffmpeg -v error -y -i "$T/%d.jpg" -vf "scale=240:-2,tile=6x$(((n + 5) / 6))" -frames:v 1 "$3"
else
  python3 - $F $I/info.json > "$T/liste" <<'P'
import importlib.util, json, re, sys
i = json.load(open(sys.argv[2])); p = i["plans"] + [i["fin"]]; m = re.search(r"^SANS\s*=\s*\(([^)]*)\)", open(sys.argv[1] + "/scenes.py").read(), re.M); sans = [int(x) for x in m[1].split(",") if x.strip()] if m else []
for k in range(len(i["plans"])):
    F = [f for f in range(int(p[k] * 30) + 1, int(p[k + 1] * 30) + 1) if f % 6 == 0]
    if k in sans or not F: continue
    n = max(1, round(len(F) / 12))
    for q in range(n): print(",".join(map(str, F[q * len(F) // n:(q + 1) * len(F) // n])))
P
  rm -rf $I/essai; rendu essai 24; ls $I/essai | sed 's/.jpg//' | sort -n > "$T/im"; split -n l/3 "$T/im" "$T/part_"; k=0
  for x in "$T"/part_*; do k=$((k + 1)); IM=essai node studio/relief/montage.mjs $F "$(awk '{printf "%s%.4f", (NR > 1 ? "," : ""), ($1 - 1) / 30}' "$x")" photo "$3/essai$k.jpg" & done; wait
fi

#!/bin/bash
# Images témoins d'un film « cinéma » : essai_cine.sh <film> planche.jpg "0:.2,.8 3:.5" [colonnes] [taille %]      (plan:moment dans le plan, de 0 à 1). Environ 1 min pour 12 images.
cd "$(dirname "$0")/../.." || exit 1; F=films/$1; PY=${BLENDER_ENV:-$HOME/.cache/ximaths-blender}/bin/python; T=$(mktemp -d); V=$F/sortie/relief/vue; C=${4:-6}
[ -f "$F/sortie/relief/info.json" ] || node studio/relief/dessins.mjs "$F" 0 1
python3 - "$F" "$3" > "$T/l" <<'P'
import json, sys
i = json.load(open(sys.argv[1] + "/sortie/relief/info.json")); p = i["plans"] + [i["fin"]]
for q in sys.argv[2].split(): k, f = q.split(":"); k = int(k); print(",".join(str(max(int(p[k] * 30 + .999), round((p[k] + (p[k + 1] - p[k]) * float(x)) * 30))) for x in f.split(",")))
P
IM=vue xargs -P 4 -I{} "$PY" studio/relief/cine.py "$F" {} "${5:-32}" < "$T/l" 2>&1 | grep -E "Error" | grep -v CUEW | sort | uniq -c
n=0; for f in $(tr ',' ' ' < "$T/l"); do [ -f "$V/$f.png" ] && n=$((n + 1)) && cp "$V/$f.png" "$T/$n.png"; done
ffmpeg -v error -y -i "$T/%d.png" -vf "scale=270:-2,tile=${C}x$(((n + C - 1) / C))" -frames:v 1 -q:v 3 "$2"; rm -r "$T"; echo "$n images"

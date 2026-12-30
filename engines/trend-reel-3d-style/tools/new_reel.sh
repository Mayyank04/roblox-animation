#!/bin/bash
# new_reel.sh <studio> <reel_name> [starter|christmas|kids-vs-90s]
# Copies shared assets into the studio once (never overwriting) and creates <studio>/<reel_name> ready to render.
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"; S="$1"; R="$2"; F="${3:-starter}"
[ -z "$S" -o -z "$R" ] && { echo "usage: new_reel.sh <studio> <reel_name> [starter|christmas|kids-vs-90s]"; exit 1; }
SRC="$K/examples/$F"; [ "$F" = starter ] && SRC="$K/engine/starter"; [ -d "$SRC" ] || { echo "no template $F"; exit 1; }
mkdir -p "$S"/assets/{fonts,model,trend_tex,trend_faces} "$S"/{sfx,music}; S="$(cd "$S" && pwd)"; D="$S/$R"
[ -e "$D" ] && { echo "$D already exists - not overwriting"; exit 1; }
cpn(){ for f in "$1"/*; do [ -e "$2/$(basename "$f")" ] || cp "$f" "$2/"; done; }
cpn "$K/assets/fonts" "$S/assets/fonts"; cpn "$K/assets/model" "$S/assets/model"; cpn "$K/sfx" "$S/sfx"; cpn "$K/music" "$S/music"
mkdir -p "$D"/{work,frames,seg,out,sfx,tex,faces}; cp "$K"/engine/core/* "$D/"; cp "$SRC"/*.py "$D/"
if [ ! -e "$S/assets/trend_faces/a_winkL.png" ]; then   # drawn once per studio, about 30 s
  P="$S/.venv/bin/python"; [ -x "$P" ] || { echo "run tools/setup.sh $S first"; rm -rf "$D"; exit 1; }
  (cd "$D"; { "$P" tex.py && "$P" tex2.py; } & A=$!; "$P" faces.py && "$P" faces2.py; wait $A) > /dev/null
  cp "$K"/assets/hdri/* "$D/tex/"; cp "$D"/tex/* "$S/assets/trend_tex/"; cp "$D"/faces/* "$S/assets/trend_faces/"
else cp "$S"/assets/trend_tex/* "$D/tex/"; cp "$S"/assets/trend_faces/* "$D/faces/"; fi
echo "new reel at $D (from $F)"

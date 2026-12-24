#!/bin/bash
# parcalari ayni anda uretir, sonra iki kolda studyo karesi ceker.
# kullanim: CIKTI=klasor derle.sh "govde alt ic teker doku" "yan,on" "kabin,ust"
cd "$(dirname "$0")/.."
B="${BLENDER:-blender}"; G="${GODOT:-godot}"; CIKTI="${CIKTI:-.}"
for p in $1; do if [ $p = doku ]; then python kaynak/doku.py & else "$B" -b --factory-startup --python-exit-code 1 -P kaynak/arac.py -- $p 2>&1 | grep -iE 'error|trace|line|AKTAR' & fi; done; wait
"$G" --headless --path . --import 2>&1 | grep -iE 'error|warn' | head
for c in "$2" "$3"; do [ -n "$c" ] && "$G" --path . --resolution 1344x756 studyo.tscn -- cek=$c klasor=$CIKTI 2>&1 | grep -iE 'error|warn|malzeme' | head -20 & done; wait

#!/bin/bash
# islev denetimi: uc grup ayni anda. kullanim: sina.sh [cekim listesi]
cd "$(dirname "$0")/.."; G="${GODOT:-godot}"; CIKTI="${CIKTI:-.}"
# once yazim denetimi: hata varsa oyun hic acilmaz
Y=$(for f in arac dunya lcd_arayuz arayuz sinama malzeme ana; do timeout 25 "$G" --headless --path . --check-only --script betik/$f.gd 2>&1 | grep -A1 -E 'Parse Error|Compile Error' & done; wait)
[ -n "$Y" ] && { echo "$Y" | sort -u | head -30; exit 1; }
SUZ='SCRIPT ERROR|Parse|ERROR|WARNING|HATA|TAMAM|SONUC|kare|   at:'
if [ -n "$1" ]; then timeout 50 "$G" --path . --resolution 1600x900 -- "cek=$1" klasor=$CIKTI 2>&1 | grep -E "$SUZ" | head -30; exit; fi
for g in surus kapi isik; do timeout 100 "$G" --path . --resolution 960x540 --position $((RANDOM%400)),80 -- test=$g > "$CIKTI/test_$g.txt" 2>&1 & done; wait
for g in surus kapi isik; do echo "== $g"; grep -E "$SUZ" "$CIKTI/test_$g.txt" | head -40; done

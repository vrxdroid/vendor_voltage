#!/usr/bin/env bash
# Render the VoltageRx boot animation at one size and pack it as an uncompressed bootanimation zip.
set -euo pipefail
ART=$(dirname "$0")/vrx_art.py
NAME=$1; W=$2; H=$3; OUT=$4
WORK=$(mktemp -d)
python3 -I "$ART" frames "$WORK" "$W" "$H"
find "$WORK" -name '*.svg' -print0 | nice -n 19 xargs -0 -P 4 -I{} sh -c 'rsvg-convert "$1" -o "${1%.svg}.png" && rm "$1"' _ {}
( cd "$WORK" && zip -q -0 -X -r "$OUT/$NAME.zip" desc.txt part0 part1 part2 )
rm -rf "$WORK"
echo "$NAME.zip $(du -h "$OUT/$NAME.zip" | cut -f1) $(unzip -l "$OUT/$NAME.zip" | tail -1 | awk '{print $2}') files"

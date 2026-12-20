#!/usr/bin/env bash
# Render the VoltageRx default wallpaper into the framework overlay.
set -euo pipefail
ART=$(dirname "$0")/vrx_art.py
RES=$(dirname "$0")/../../overlay/common/frameworks/base/core/res/res
WORK=$(mktemp -d)
for spec in "drawable-nodpi 1080 2340" "drawable-sw600dp-nodpi 2000 1200" "drawable-sw720dp-nodpi 2000 1200"; do
    set -- $spec
    python3 -I "$ART" wallpaper "$WORK" "$2" "$3"
    rsvg-convert "$WORK/wallpaper_$2x$3.svg" -o "$RES/$1/default_wallpaper.png"
    echo "$1: $2x$3"
done
rm -rf "$WORK"

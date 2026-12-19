#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"; rm -rf dist/splash dist/logo; mkdir -p dist/splash dist/logo
for s in "1080 1920" "1080 2400" "1440 3200" "720 1280" "480 480" "466 466" "454 454" "720 720"; do
  set -- $s; python3 -I vrx_art.py splash dist/splash "$1" "$2"
done
for f in dist/splash/*.svg; do rsvg-convert "$f" -o "${f%.svg}.png"; done
python3 -I vrx_art.py logos dist/logo
for n in 48 96 192 512; do rsvg-convert -w $n dist/logo/vrx_mark.svg -o dist/logo/vrx_mark_${n}.png; done
rsvg-convert -w 1400 dist/logo/vrx_lockup.svg -o dist/logo/vrx_lockup.png
rsvg-convert -w 1000 dist/logo/vrx_stacked.svg -o dist/logo/vrx_stacked.png
ls dist/splash dist/logo | tr '\n' ' '

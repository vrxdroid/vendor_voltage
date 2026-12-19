#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p dist
for s in "1280 720 1280" "1920 1080 1920" "2560 1440 2560" "720sq 720 720"; do
  set -- $s; bash render.sh "$1" "$2" "$3" "$PWD/dist"
done

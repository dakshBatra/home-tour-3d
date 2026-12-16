#!/bin/zsh
# Builds the tour with the real street around the house: packed/ with the street files from packed_real/ laid over it.
# packed_real/ (s_*, pano_*, night_*) comes from spack.py and pconv.py run on the real street; it is not in git.
# Usage: ./build_real.sh [output.html]   (default: ../../../real-street/index.html)
cd "$(dirname "$0")"; [[ -d packed_real ]] || { echo "no packed_real/ folder: bake and pack the real street first"; exit 1; }
K=$(mktemp -d); for f in packed/*; do ln -s "$PWD/$f" "$K/${f:t}"; done; for f in packed_real/*; do ln -sf "$PWD/$f" "$K/${f:t}"; done
O="${1:-../../../real-street/index.html}"; mkdir -p "${O:h}"; python3 viewer/build.py "$K" packed_extras.json three.module.min.js "$O"; rm -rf "$K"

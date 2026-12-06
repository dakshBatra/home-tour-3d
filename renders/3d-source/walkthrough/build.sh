#!/bin/zsh
# Rebuilds index.html from the packed model and the viewer code. No downloads, no Blender needed.
# Usage: ./build.sh [output.html]   (default: ./index.html in this folder)
cd "$(dirname "$0")"; python3 viewer/build.py packed packed_extras.json three.module.min.js "${1:-index.html}"

#!/bin/zsh
# Builds the online version (for Vercel) into web/. index.html from build.sh is the offline one, in a single file.
# Usage: ./build_web.sh [output folder]   (default: ./web, which is not in git)
cd "$(dirname "$0")"; python3 viewer/build_web.py packed packed_extras.json three.bundle.js packed_web "${1:-web}"

#!/bin/zsh
# Re-renders the whole house (about 1 hour). Output goes to ./out next to this file.
# One view only:  zsh run.sh living_1      One room:  zsh run.sh kitchen
cd "$(dirname "$0")"; mkdir -p out; B=/Applications/Blender.app/Contents/MacOS/Blender
if [ -n "$1" ]; then "$B" -b -P house.py -- "$PWD/out" 2560 160 "$1"
else "$B" -b -P plan.py -- "$PWD/out" 2560 160 persp,top; "$B" -b -P house.py -- "$PWD/out" 2560 160 all; fi

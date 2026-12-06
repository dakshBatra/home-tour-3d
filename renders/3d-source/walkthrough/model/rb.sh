#!/bin/zsh
S=/private/tmp/claude-501/-Users-sirdakshbatra-Downloads-Website-building-Home-Tour/e0258330-0427-49d0-a975-179f6dc3b16c/scratchpad; cd $S/web; B=/Applications/Blender.app/Contents/MacOS/Blender
rm -f dead.json; $B -b -P bake.py -- $S/w2 8 32 lamp,sky 2>&1 | grep --line-buffered "BAKED\|rror\|tris\|texels"
$B -b -P dead.py -- $S/w2 $S/web/dead.json 2>&1 | grep -i "dead\|rror\|area"
date; ./fullbake.sh $S/b2 192 400; date

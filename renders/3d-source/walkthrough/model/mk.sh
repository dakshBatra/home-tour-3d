#!/bin/zsh
# mk.sh bakedir outdir [extras]  -> packs and builds test.html
THREE="${0:A:h:h}/three.module.min.js"
S=/private/tmp/claude-501/-Users-sirdakshbatra-Downloads-Website-building-Home-Tour/e0258330-0427-49d0-a975-179f6dc3b16c/scratchpad; B=/Applications/Blender.app/Contents/MacOS/Blender; cd $S/web
if [[ -n $3 ]]; then $B -b -P extras.py -- $S/w2 2>&1 | grep "caps\|rror"; fi
if [[ $1 != - ]]; then rm -rf $S/$2; $B -b -P pack.py -- $S/$1 $S/t2 $S/p1 $S/lut $S/$2 2>&1 | grep -v "Deprec\|use_nodes\|^$\|quit\|MEAN" | cut -c1-400; fi
python3 viewer/build.py $S/$2 $S/w2/extras.json "$THREE" $S/test.html

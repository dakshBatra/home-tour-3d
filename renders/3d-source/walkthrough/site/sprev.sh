#!/bin/zsh
S=/private/tmp/claude-501/s/113142626573/scratchpad; cd $S/web/site; /Applications/Blender.app/Contents/MacOS/Blender -b -P sprev.py -- $S/shots $1 ${2:-dusk} 2>&1 | grep "^R \|rror\|line" ; python3 grid.py $S/shots s_all.jpg 960 2 $(for k in ${(s:,:)1}; do echo s_$k.png; done)

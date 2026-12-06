#!/bin/zsh
cd $(dirname $0); S=/private/tmp/claude-501/s/113142626573/scratchpad; /Applications/Blender.app/Contents/MacOS/Blender -b -P cartest.py -- $S/shots $1 2>&1 | grep -v "^Fra\|Saved\|^$\|Deprec\|use_nodes\|quit" | tail -30

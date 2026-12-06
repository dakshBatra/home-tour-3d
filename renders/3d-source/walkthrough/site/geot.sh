#!/bin/zsh
cd /private/tmp/claude-501/s/113142626573/scratchpad/web/site; /Applications/Blender.app/Contents/MacOS/Blender -b -P sgeo.py -- ../../sb 2>&1 | grep -v "Deprec\|use_nodes\|^$\|quit" | tail -${1:-30}

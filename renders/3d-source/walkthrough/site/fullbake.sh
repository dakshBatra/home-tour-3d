#!/bin/zsh
# fullbake.sh lm_spp vc_spp  (out: scratch/sb)
cd "$(dirname $0)"; S=/private/tmp/claude-501/s/113142626573/scratchpad; B=/Applications/Blender.app/Contents/MacOS/Blender
$B -b -P sbake.py -- $S/sb $1 $2 2>&1 | grep --line-buffered "BAKED\|rror\|tris\|texels\|line"
python3 - <<'P'
P
$B -b -P sden.py -- $S/sb lamp_lm0 sky_lm0 west_lm0 east_lm0 2>&1 | grep "diff\|rror\|line"
echo ALLDONE

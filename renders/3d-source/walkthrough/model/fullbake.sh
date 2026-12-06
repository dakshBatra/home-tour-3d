#!/bin/zsh
# fullbake.sh outdir lm_spp vc_spp
cd "$(dirname $0)"; B=/Applications/Blender.app/Contents/MacOS/Blender
$B -b -P bake.py -- $1 $2 $3 2>&1 | grep --line-buffered "BAKED\|rror\|tris\|texels"
$B -b -P den.py -- $1 lamp_lm0 lamp_lm1 sky_lm0 sky_lm1 west_lm0 west_lm1 east_lm0 east_lm1 2>&1 | grep "diff\|rror"
echo ALLDONE

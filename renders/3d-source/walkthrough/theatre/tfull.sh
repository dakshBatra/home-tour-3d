#!/bin/zsh
# tfull.sh outdir lm_spp vc_spp : light bake of the 4th floor (theatre and the open living area)
cd "$(dirname $0)"; B=/Applications/Blender.app/Contents/MacOS/Blender
$B -b -P tbake.py -- $1 $2 $3 2>&1 | grep --line-buffered "BAKED\|rror\|tris\|texels\|charts\|line"
$B -b -P ../model/den.py -- $1 lamp_lm0 lamp_lm1 sky_lm0 sky_lm1 west_lm0 west_lm1 east_lm0 east_lm1 2>&1 | grep "diff\|rror"
echo ALLDONE

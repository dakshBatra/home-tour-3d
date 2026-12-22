#!/bin/zsh
# Fetches another version of three.js from npm and bundles only the parts the viewer uses into three.bundle.js,
# a plain script that also works when the page is opened from disk. Needs Node and internet; build.sh needs neither.
# Usage: ./update-three.sh 0.188.0      Read three.js's migration guide first, and compare pictures afterwards.
set -e
version=${1:?which version, for example 0.188.0}; here=$(cd "$(dirname "$0")" && pwd); work=$(mktemp -d); cd "$work"
npm pack "three@$version" --ignore-scripts --silent > /dev/null; tar xzf three-*.tgz
names=$(cat "$here"/viewer/src/*.js | grep -oE 'THREE\.[A-Za-z0-9]+' | cut -c7- | sort -u | paste -sd, -)
echo "export{$names} from './package/build/three.module.js';" > entry.js
npx --yes esbuild@0.28.2 entry.js --bundle --minify --format=iife --global-name=THREE --target=es2022 --legal-comments=inline \
  --banner:js="/* three.js $version, MIT licence, https://threejs.org. Only the parts this viewer uses (update-three.sh). */" --outfile="$here/three.bundle.js"

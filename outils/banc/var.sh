#!/bin/bash
# var.sh port sortie "cadrage json" "recherche" "remplacement" : essaie une variante du shader nature sans recharger
cd /tmp/claude-0/s/766091449422/scratchpad/bench
node -e '
const [,p,o,A,a,b]=process.argv;const pre=`if(!window.__v){window.__v=1;const oc=nmat.onBeforeCompile;nmat.onBeforeCompile=s=>{oc(s);const f=s.fragmentShader;s.fragmentShader=f.replace(${JSON.stringify(a)},${JSON.stringify(b)});if(f===s.fragmentShader)console.error("variante sans effet")};nmat.customProgramCacheKey=()=>"v"+Math.random();nmat.needsUpdate=true}`;
console.log(JSON.stringify({shot:o,a:{...JSON.parse("{"+A+"}"),pre}}))' "$1" "$2" "$3" "$4" "$5" > /tmp/claude-0/s/766091449422/scratchpad/dev/v$1.json
timeout 100 ./c.sh $1 "$(cat ../dev/v$1.json)" | cut -c1-300
timeout 20 ./c.sh $1 '{"js":"window.__v=0"}' >/dev/null

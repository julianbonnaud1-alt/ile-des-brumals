#!/bin/bash
# survey.sh port prefixe "scenes…" extra-json
P=$1;O=$2;L=$3;X=${4:-"{}"}
for s in $L;do J=$(node -e 'const s=JSON.parse(require("fs").readFileSync("/tmp/claude-0/s/766091449422/scratchpad/bench/scenes.json"));const x=JSON.parse(process.argv[2]);console.log(JSON.stringify({shot:process.argv[3],a:{qm:1,n:9,...s[process.argv[1]],...x}}))' $s "$X" /tmp/claude-0/s/766091449422/scratchpad/out/${O}_$s.jpg);echo "$s $(/tmp/claude-0/s/766091449422/scratchpad/bench/c.sh $P "$J")";done

#!/bin/bash
# ciel.sh sortie "yaw:el:t[:w] …" : jusqu'a trois vues en parallele puis planche
cd /tmp/claude-0/s/766091449422/scratchpad/bench;O=../out/$1;P=(9200 9210 9220);i=0;F=();for v in $2;do IFS=: read y e t w <<<"$v";F+=(${O}_$i.jpg);timeout 110 node ciel.mjs ${P[i%3]} ${O}_$i.jpg $y $e $t $w & i=$((i+1));done;wait;python3 ../photos/sheet.py $O.jpg 1 1280 720 ${F[@]}

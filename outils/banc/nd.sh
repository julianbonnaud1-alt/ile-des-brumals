#!/bin/bash
# nd.sh prefixe "type:recul:hauteurvisee[:ni[:na[:extra]]] ..." : une vue par objet, reparties sur les ports de travail
cd /tmp/claude-0/s/766091449422/scratchpad/bench;O=$1;L=($2);P=(9200 9210 9220);for i in 0 1 2;do (for((k=i;k<${#L[@]};k+=3));do IFS=: read t r h ni na x <<<"${L[k]}";timeout 150 ./c.sh ${P[i]} "{\"shot\":\"/tmp/claude-0/s/766091449422/scratchpad/out/${O}_$t.jpg\",\"a\":{\"nd\":\"$t\",\"t\":${T:-0.4},\"qm\":1,\"n\":${N:-6},\"nr\":$r,\"nt\":$h,\"ni\":${ni:-0},\"na\":${na:-0.6}$x}}" | sed 's/"warning[^"]*",\?//g' | grep -v '"log":\[\]\|net::ERR_FAILED"\]'| cut -c1-500;done) & done;wait
T=$(for q in "${L[@]}";do echo ../out/${O}_${q%%:*}.jpg;done);python3 ../photos/sheet.py ../out/$O.jpg ${C:-3} ${W:-640} ${H:-360} $T

#!/bin/bash
# essai.sh sortie "a json" "recherche1" "remplacement1" ... : variante du jeu dans ../essai (port 9230), sans toucher au jeu
cd /tmp/claude-0/s/766091449422/scratchpad/bench;O=$1;A=$2;shift 2
python3 - "$@" <<'P'
import sys
s=open('/home/user/ile-des-brumals/ile-des-brumals/index.html').read();r=sys.argv[1:]
for a,b in zip(r[::2],r[1::2]):
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
open('/tmp/claude-0/s/766091449422/scratchpad/essai/index.html','w').write(s)
P
[ $? = 0 ] || exit 1
./c.sh 9230 '{"open":1}' | grep -o 'PAGEERR[^"]*\|ERROR: [^"]*' | head -5
./c.sh 9230 "{\"shot\":\"/tmp/claude-0/s/766091449422/scratchpad/out/$O.jpg\",\"a\":{$A}}" | grep -o 'PAGEERR[^"]*\|ERROR: [^"]*\|"ms":[0-9]*' | head

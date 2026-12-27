#!/bin/bash
# ser.sh port scene prefixe json : série d'images consécutives (seq) pour flick.py
cd /tmp/claude-0/s/766091449422/scratchpad/bench; rm -f ../out/$3_0*
./c.sh $1 "$(python3 -c "
import json,sys;d=json.load(open('scenes.json'))[sys.argv[1]];d.update(json.loads(sys.argv[3]));print(json.dumps({'shot':'/tmp/claude-0/s/766091449422/scratchpad/out/'+sys.argv[2]+'.jpg','a':d}))" "$2" "$3" "$4")" | cut -c1-160

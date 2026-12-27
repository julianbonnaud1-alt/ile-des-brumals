#!/bin/bash
# compare la rive de foret avec et sans eau
cd /tmp/claude-0/s/766091449422/scratchpad/bench
f(){ ./c.sh $1 "$(python3 -c "
import json,sys;d=json.load(open('scenes.json'))[sys.argv[1]];d.update(json.loads(sys.argv[3]));print(json.dumps({'shot':'/tmp/claude-0/s/766091449422/scratchpad/out/'+sys.argv[2]+'.jpg','a':d}))" $2 $3 "$4")" | cut -c1-200; }
( ./c.sh 9200 '{"js":"water.visible=false;1"}' >/dev/null; f 9200 foret W0 '{"n":6}'; ./c.sh 9200 '{"js":"water.visible=true;1"}'>/dev/null ) & f 9210 foret W1 '{"n":6}' & wait

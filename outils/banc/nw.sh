#!/bin/bash
# nw.sh port nom js : exécute puis capture la page
cd /tmp/claude-0/s/766091449422/scratchpad/bench; ./c.sh $1 "$(node -e 'console.log(JSON.stringify({js:process.argv[1]}))' "$3")" | cut -c1-500; ./c.sh $1 "{\"page\":\"/tmp/claude-0/s/766091449422/scratchpad/out/$2.png\"}" >/dev/null

#!/bin/bash
# cmpt.sh : temps d'image, publiée puis nouvelle, une machine à la fois ; cmpt.sh "[x,z,cy]"
cd /tmp/claude-0/s/766091449422/scratchpad/bench; J=$(node -e 'console.log(JSON.stringify({js:require("fs").readFileSync("../dev/chrono.js","utf8")}))')
for p in 9320 9300; do curl -s 127.0.0.1:$p -d "{\"js\":\"window.__s=$1;1\"}" >/dev/null; curl -s -m 100 127.0.0.1:$p -d "$J" | tr -d '\\' | grep -o '"px.*' | cut -c1-900; done

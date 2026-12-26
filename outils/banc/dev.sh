#!/bin/bash
# dev.sh : reconstruit et recharge les navigateurs de travail
cd /tmp/claude-0/s/766091449422/scratchpad/dev && python3 build.py && python3 check.py && cd ../bench && for p in ${@:-9200 9210 9220};do ./c.sh $p '{"open":1}' | sed 's/"warning[^"]*",\?//g' | cut -c1-2500 & done;wait

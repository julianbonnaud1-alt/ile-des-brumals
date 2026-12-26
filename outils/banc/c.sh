#!/bin/bash
# c.sh port json
curl -s --noproxy '*' -m 580 -X POST --data-binary "$2" http://127.0.0.1:$1/; echo

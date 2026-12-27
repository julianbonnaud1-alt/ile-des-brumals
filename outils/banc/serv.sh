#!/bin/bash
# (re)lance les serveurs du banc : serv.sh 9200 9210 9220 [9100]
cd /tmp/claude-0/s/766091449422/scratchpad/bench
for p in "$@"; do D=/home/user/ile-des-brumals/ile-des-brumals; [ $p = 9100 ] && D=../live; [ $p = 9230 ] && D=../essai; EX=""; [ $p = 9240 ] && EX="844 390 t"
 pid=$(pgrep -f "srv.mjs $p " ); [ -n "$pid" ] && kill -9 $pid; setsid nohup node srv.mjs $p $D $EX > srv$p.log 2>&1 < /dev/null & done; sleep 3; tail -qn1 $(for p in "$@"; do echo srv$p.log; done)

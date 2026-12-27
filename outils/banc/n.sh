#!/bin/bash
# sapin de Noël de nuit, barque du ponton, lagon à coraux
cd /tmp/claude-0/s/766091449422/scratchpad/bench; O=../out
./nw.sh 9210 N2 "__deb();tod=.79;P.x=36;P.z=228;P.y=getH(36,228);__av(3,0);tod=.79;P.x=XM.x+1;P.z=XM.z+8;P.y=getH(P.x,P.z);cy=PI;cp=-.05;__av(.5,8)" &
./nw.sh 9220 N3 "__deb();tod=.42;const c=nodes.filter(n=>n.t=='corail').sort((a,b)=>hypot(a.x-1400,a.z)-hypot(b.x-1400,b.z))[0];P.x=c.x*.985;P.z=c.z*.985;P.y=0;cy=atan2(-(c.x-P.x),-(c.z-P.z))+PI;cy=atan2(c.x-P.x,c.z-P.z);cp=-.35;[c.x,c.z,c.y].join()+__av(1.2,8)" &
wait

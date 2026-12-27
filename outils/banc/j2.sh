#!/bin/bash
cd /tmp/claude-0/s/766091449422/scratchpad/bench; O=/tmp/claude-0/s/766091449422/scratchpad/out
j(){ ./c.sh $1 "$(node -e 'console.log(JSON.stringify({js:process.argv[1]}))' "$2")" | cut -c1-420; }
p(){ ./c.sh $1 "{\"page\":\"$O/$2.png\"}" >/dev/null; }
A="__deb();"
F="const pr=f=>nodes.filter(n=>!n.dead&&!inCave(n.x)&&f(n)).sort((a,b)=>hypot(a.x-P.x,a.z-P.z)-hypot(b.x-P.x,b.z-P.z))[0];const va=(n,r)=>{P.x=n.x;P.z=n.z+r;P.y=getH(P.x,P.z);cy=PI;cp=-.14;window.__n=n};"
( j 9200 "$A;tod=.36;cy+=2.2;__k('KeyW');__av(3,7)"; p 9200 J1b; j 9200 "__k('ShiftLeft');__av(2.5,7)+__r('KeyW')+__r('ShiftLeft')"; p 9200 J1c ) &
( j 9210 "$A tod=.4;$F va(pr(n=>NT[n.t].tool=='hache'&&NT[n.t].hp>=5),1.6);__n.t+__av(.6,6)"; p 9210 J2a; j 9210 "const h0=__n.hp;const L=[];for(let i=0;i<5;i++){act();__av(.7,i==4?6:0);L.push(__n.hp)}JSON.stringify([h0,L,P.inv,__n.dead])"; p 9210 J2b ) &
( j 9220 "$A tod=.45;cp=-.15;__k('KeyW');__av(2,7)"; p 9220 J3b; j 9220 "tod=.42;const c=nodes.filter(n=>n.t=='corail').map(n=>[n,nodes.filter(m=>m.t=='corail'&&hypot(m.x-n.x,m.z-n.z)<25).length]).sort((a,b)=>b[1]-a[1])[0][0];P.x=c.x+7;P.z=c.z+4;P.y=getH(P.x,P.z);cy=atan2(c.x-P.x,c.z-P.z);cp=-.12;[c.x,c.z].join()+__av(1.5,8)"; p 9220 J3c ) &
wait; python3 ../photos/sheet.py $O/J.jpg 2 960 540 $O/J{1b,1c,2a,2b,3b,3c}.png

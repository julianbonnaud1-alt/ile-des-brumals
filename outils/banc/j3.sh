#!/bin/bash
cd /tmp/claude-0/s/766091449422/scratchpad/bench; O=/tmp/claude-0/s/766091449422/scratchpad/out
j(){ ./c.sh $1 "$(node -e 'console.log(JSON.stringify({js:process.argv[1]}))' "$2")" | cut -c1-420; }
p(){ ./c.sh $1 "{\"page\":\"$O/$2.png\"}" >/dev/null; }
F="const pr=f=>nodes.filter(n=>!n.dead&&!inCave(n.x)&&f(n)).sort((a,b)=>hypot(a.x-P.x,a.z-P.z)-hypot(b.x-P.x,b.z-P.z))[0];const va=(n,r)=>{P.x=n.x;P.z=n.z+r;P.y=getH(P.x,P.z);cy=PI;cp=-.14;window.__n=n};"
( j 9200 "__deb();tod=.42;P.x=1400;P.z=-40;P.y=getH(P.x,P.z);cy=1.9;cp=-.12;__k('KeyW');__av(3,6)"; p 9200 K1; j 9200 "__av(3,6)"; p 9200 K2 ) &
( j 9210 "__deb();tod=.4;$F va(pr(n=>NT[n.t].tool=='pioche'&&n.t!='stalag'),2.2);__n.t+__av(.6,6)"; p 9210 K3; j 9210 "const L=[__n.hp];for(let i=0;i<5;i++){act();__av(.7,i==2?6:0);L.push(__n.hp)}JSON.stringify([L,P.inv,__n.dead])"; p 9210 K4 ) &
( j 9220 "__deb();tod=.45;P.x=225;P.z=180;P.y=getH(225,180);const w=[];for(let a=0;a<6.3;a+=.2)for(let d=4;d<200;d+=4){const x=225+cos(a)*d,z=180+sin(a)*d;if(getH(x,z)<-2){w.push([d,x,z]);break}}w.sort((a,b)=>a[0]-b[0]);const q=w[0];P.x=q[1];P.z=q[2];P.y=0;cy=1;cp=-.2;q.join()+__av(1.5,6)"; p 9220 K5; j 9220 "cp=-.45;__k('KeyC');__av(1.6,6)+__r('KeyC')"; p 9220 K6 ) &
wait; python3 ../photos/sheet.py $O/K.jpg 2 960 540 $O/K{1,2,3,4,5,6}.png

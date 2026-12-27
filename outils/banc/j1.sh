#!/bin/bash
# test de jeu : trois parties en parallèle, interface affichée
cd /tmp/claude-0/s/766091449422/scratchpad/bench; O=/tmp/claude-0/s/766091449422/scratchpad/out
j(){ ./c.sh $1 "$(node -e 'console.log(JSON.stringify({js:process.argv[1]}))' "$2")" | cut -c1-420; }
p(){ ./c.sh $1 "{\"page\":\"$O/$2.png\"}" >/dev/null; }
( j 9200 "startGame(0);WX.on=0;tod=.36;__av(1.5,10)"; p 9200 J1a; j 9200 "cy+=2.2;__k('KeyW');__av(4,10)"; p 9200 J1b; j 9200 "__k('ShiftLeft');__av(3,8)+__r('KeyW')+__r('ShiftLeft')"; p 9200 J1c ) &
( j 9210 "startGame(0);WX.on=0;tod=.4;(()=>{const n=nodes.filter(n=>n.t=='arbre'&&!n.dead).sort((a,b)=>hypot(a.x-P.x,a.z-P.z)-hypot(b.x-P.x,b.z-P.z))[0];P.x=n.x;P.z=n.z+1.5;P.y=getH(P.x,P.z);cy=PI;cp=-.1;window.__n=n;return n.t+n.x})()+__av(1,8)"; p 9210 J2a; j 9210 "let h0=__n.hp;for(let i=0;i<4;i++){press('atk');__av(.5,0);relAct?.('atk')}JSON.stringify([h0,__n.hp,P.inv])+__av(.4,8)"; p 9210 J2b ) &
( j 9220 "startGame(0);WX.on=0;tod=.45;(()=>{let b=null;for(let r=5;r<400&&!b;r+=4)for(let a=0;a<6.28;a+=.1){const x=P.x+cos(a)*r,z=P.z+sin(a)*r;if(getH(x,z)<-1.6){b=[x,z,a];break}}P.x=b[0];P.z=b[1];P.y=0;cy=b[2];cp=-.15;return b.join()})()+__av(2,8)"; p 9220 J3a; j 9220 "__k('KeyW');__av(2,8)"; p 9220 J3b; j 9220 "cp=-.9;__k('ControlLeft');__k('KeyC');__av(2.5,8)"; p 9220 J3c ) &
wait

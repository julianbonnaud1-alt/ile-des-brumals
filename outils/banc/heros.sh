#!/bin/bash
# heros.sh port nom angle recul hOeil hVisee : gros plan du personnage en jeu
cd /tmp/claude-0/s/766091449422/scratchpad/bench
./c.sh $1 '{"lib":1}' >/dev/null
./nw.sh $1 $2 "(()=>{if(!window.__hz){__av(.4,2);window.__hz=1}const h=hero,a=h.rotation.y+$3;for(let i=0;i<${N:-8};i++){cam.position.set(h.position.x+Math.sin(a)*$4+(i%2)*1e-4,h.position.y+$5,h.position.z+Math.cos(a)*$4);cam.lookAt(h.position.x,h.position.y+$6,h.position.z);cam.updateMatrixWorld();FX.render()}document.querySelectorAll('body>*:not(canvas)').forEach(e=>e.style.visibility='hidden');return h.visible})()"

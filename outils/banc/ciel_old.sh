#!/bin/bash
# ciel.sh port sortie yaw elevation heure [w] : essaie dev/nuage.glsl sans recharger, ne dessine que le ciel
cd /tmp/claude-0/s/766091449422/scratchpad/bench
node -e '
const [,p,o,yaw,el,t,w]=process.argv,fs=require("fs");const g=fs.readFileSync("../dev/nuage.glsl","utf8");
const js=`(()=>{SKY.taille(512,320);const G=${JSON.stringify(g)};if(!playing)startGame(0);$("hud").style.display="none";const y=${yaw},e=${el},w=${w||0};
 tod=${t};WX.on=w?1:0;if(w){WX.b=[secB(60,215)];WX.w=1;WX.left=999}P.x=60;P.z=215;P.y=getH(60,215);step(1/60);tod=${t};if(w)WX.w=1;step(1/60);
 SKY.cm.fragmentShader="varying vec2 v;"+AIRF+G;SKY.cm.needsUpdate=true;
 SKY.taille(+('${process.env.PW||2048}'),+('${process.env.PH||512}'));const vis=[];scene.traverseVisible(o=>{if(o!==scene&&o!==sky&&o.isMesh||o.isPoints||o.isLineSegments)vis.push(o)});vis.forEach(o=>o.visible=false);
 cam.position.set(0,30,0);cam.lookAt(sin(y)*cos(e),30+sin(e),cos(y)*cos(e));cam.fov=62;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 const ac=ren.autoClear;ren.autoClear=false;const NT=SKY.pan.width/32;const ca=Math.atan2(cos(y),sin(y))/6.28318*NT;for(let k=0;k<${process.env.K||3};k++)for(let i=-NT*.19|0;i<NT*.19;i++){const j=((Math.floor(ca)+i)%NT+NT)%NT;SKY.peins(j,1/(k+1))}ren.autoClear=ac;
 const bs=sun.castShadow;FX.render();FX.render();FX.render();const r=cv.toDataURL("image/jpeg",.95);vis.forEach(o=>o.visible=true);return r})()`;
console.log(JSON.stringify({js,out:o}))' "$@" > ../dev/ciel$1.json
timeout 110 ./c.sh $1 "$(cat ../dev/ciel$1.json)" > ../dev/ciel$1.out; node -e '
const r=JSON.parse(require("fs").readFileSync("../dev/ciel'$1'.out","utf8"));if(r.r&&r.r.startsWith("data"))require("fs").writeFileSync("'$2'",Buffer.from(r.r.split(",")[1],"base64"));console.log(r.err||"",JSON.stringify(r.log).slice(0,1500))'

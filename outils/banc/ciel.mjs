// ciel.mjs port sortie yaw elevation heure [w] : essaie dev/nuage.glsl sans recharger, ne dessine que le ciel. PW, PH, K (passes) en variables
import fs from 'fs';import http from 'http';const [,,p,o,yaw,el,t,w]=process.argv,D='/tmp/claude-0/s/766091449422/scratchpad/dev/',g=fs.readFileSync(D+'nuage.glsl','utf8'),E=process.env;
const js=`(()=>{const G=${JSON.stringify(g)};SKY.taille(512,320);if(!playing)startGame(0);$('hud').style.display='none';const y=${yaw},e=${el},w=${w||0};
 tod=${t};WX.on=w?1:0;if(w){WX.b=[secB(60,215)];WX.w=1;WX.left=999}P.x=60;P.z=215;P.y=getH(60,215);step(1/60);tod=${t};if(w)WX.w=1;step(1/60);
 SKY.cm.fragmentShader='varying vec2 v;'+AIRF+G;SKY.cm.needsUpdate=true;SKY.taille(${E.PW||2048},${E.PH||512});
 const vis=[];scene.traverseVisible(o=>{if(o!==scene&&o!==sky&&o.isMesh||o.isPoints||o.isLineSegments)vis.push(o)});vis.forEach(o=>o.visible=false);
 cam.position.set(0,30,0);cam.lookAt(sin(y)*cos(e),30+sin(e),cos(y)*cos(e));cam.fov=62;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 const ac=ren.autoClear;ren.autoClear=false;const NT=SKY.pan.width/32,ca=Math.atan2(cos(y),sin(y))/6.28318*NT,m=floor(NT*.17);for(let k=0;k<${E.K||3};k++)for(let i=-m;i<=m;i++)SKY.peins(((floor(ca)+i)%NT+NT)%NT,1/(k+1));ren.autoClear=ac;
 FX.render();FX.render();const r=cv.toDataURL('image/jpeg',.95);vis.forEach(o=>o.visible=true);SKY.taille(512,320);return r})()`;
const T0=Date.now(),q=http.request({port:p,method:'POST'},r=>{let b='';r.on('data',c=>b+=c).on('end',()=>{const j=JSON.parse(b);if(j.r?.startsWith?.('data'))fs.writeFileSync(o,Buffer.from(j.r.split(',')[1],'base64'));console.log(j.err||'',JSON.stringify(j.log).slice(0,1500),Date.now()-T0)})});q.end(JSON.stringify({js}));

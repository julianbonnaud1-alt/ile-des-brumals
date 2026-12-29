(()=>{qm=2;setQ();if(!playing)startGame(0);WX.on=0;P.s.avd=1;P.s.sta=1;menu=null;const W=window.__s||[60,217,.6];P.x=W[0];P.z=W[1];P.y=getH(P.x,P.z)+.02;cy=W[2];cp=-.12;tod=.45;lod(P.x,P.z,true);
const sps=['broussin','crabosse','cendrillard','echassif'];if(!window.__b8){window.__b8=1;for(let i=0;i<8;i++)try{spawn(sps[i%4],3,P.x+Math.sin(cy)*-6+i*1.2-4,P.z-8-i)}catch(e){}}
for(let i=0;i<8;i++){step(1/60);FX.render()}cam.updateMatrixWorld();
const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse)),S=new THREE.Sphere(),m=new THREE.Matrix4(),R={};
const add=(k,tri,vu,ins,insin,idx)=>{const r=R[k]??={appels:0,tri:0,tri_vus:0,som:0,inst:0,index:0};r.appels++;r.tri+=tri*ins;r.tri_vus+=tri*insin;r.som+=vu*ins;r.inst+=ins;r.index+=idx};
const zs=new Map();for(const G_ of ZG.values())for(const z of G_.userData.l){zs.set(z,z);if(z.userData.L_){zs.set(z.userData.L_.a,z);zs.set(z.userData.L_.b,z)}}
const cr=new Set();for(const c of cs)c.o&&c.o.traverse(o=>cr.add(o));const he=new Set();hero.traverse(o=>he.add(o));const ch=new Set([...chunks].map(c=>c[0]));
const vis=(o,f)=>{if(!o.visible)return;f(o);for(const c of o.children)vis(c,f)};
vis(scene,o=>{if(!o.isMesh&&!o.isPoints&&!o.isLine)return;if(o.frustumCulled&&!fr.intersectsObject(o))return;const g=o.geometry,ix=g.index,n=ix?ix.count:g.attributes.position?.count||0,u=g.attributes.position?.count||0;let c=o.isInstancedMesh?o.count:g.isInstancedBufferGeometry?min(g.instanceCount,1e6):1,ci=c;
if(o.isInstancedMesh){if(!g.boundingSphere)g.computeBoundingSphere();ci=0;for(let i=0;i<c;i++){o.getMatrixAt(i,m);S.copy(g.boundingSphere).applyMatrix4(m);if(fr.intersectsSphere(S))ci++}}
const z=zs.get(o);let k=z?'zone '+(z.userData.tr?'arbres':'autres')+(o===z?' loin':z.userData.L?.a===o?' pres':' moyen'):cr.has(o)?'creatures':he.has(o)?'heros':ch.has(o)?'terrain':o===grass?'herbe':o===water?'eau':farL.includes(o)||o===farT||o.parent===farT?'lointain':'divers '+(o.name||o.material.type+' '+(n/3|0));if(o.isPoints)k='points';add(k,o.isPoints?0:n/3,ix?u:n,c,ci,ix?1:0)});
for(const k in R){const r=R[k];for(const q of['tri','tri_vus','som'])r[q]=Math.round(r[q]/100)/10}
return JSON.stringify({q:cs.filter(c=>hypot(c.x-P.x,c.z-P.z)<40).length,R:Object.entries(R).sort((a,b)=>b[1].som-a[1].som).slice(0,22).map(([k,r])=>k+' '+Object.entries(r).map(([a,b])=>a+':'+b).join(' '))})})()

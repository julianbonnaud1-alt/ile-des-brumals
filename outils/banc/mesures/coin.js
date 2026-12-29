/* touffes et arbres proches réellement à l'écran mais absents des listes, caméra en rotation rapide puis en course */
(()=>{qm=2;setQ();WX.on=0;menu=null;P.x=535;P.z=186;P.y=getH(P.x,P.z)+.02;tod=.45;cy=0;cp=-.1;lod(P.x,P.z,true);for(let i=0;i<3;i++)step(1/60);
const q=v3(),fr=new THREE.Frustum(),pm=new THREE.Matrix4();const cle=(a,i)=>a[i*3]+','+a[i*3+1];let R=[];
const mesure=()=>{cam.updateMatrixWorld();pm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse.copy(cam.matrixWorld).invert());const X=P.x,Z=P.z,S=new Set();for(const m of[HTRI.pr,HTRI.lo]){const a=m.geometry.attributes.aO.array;for(let i=0;i<m.geometry.instanceCount;i++)S.add(cle(a,i))}
let vu=0,mq=0;const A=gg.attributes.aO.array;for(let i=0;i<gg.instanceCount;i++){let x=(A[i*3]-X)%96,z=(A[i*3+1]-Z)%96;if(x<0)x+=96;if(z<0)z+=96;x+=X-48;z+=Z-48;const D=hypot(x-X,z-Z);if(D>45)continue;q.set(x,getH(x,z)+.2,z).applyMatrix4(pm);if(abs(q.x)>1||abs(q.y)>1||q.z>1)continue;const u=clamp((x+HF)/CS,0,N-.01),v=clamp((z+HF)/CS,0,N-.01),o=(floor(v)*W1+floor(u))*4,dn=max(htx[o+1],htx[o+5],htx[o+W1*4+1],htx[o+W1*4+5]);if(dn<=.05)continue;vu++;if(!S.has(cle(A,i)))mq++}
let av=0,am=0;for(const G_ of ZG.values())if(G_.visible)for(const z of G_.userData.l){const L=z.userData.L;if(!L||!z.visible)continue;av++}return[vu,mq,av]};
for(const pas of[.02,.1,.35,.9]){let v=0,m=0,mx=0;for(let i=0;i<8;i++){cy+=pas;step(1/60);const r=mesure();v+=r[0];m+=r[1];mx=max(mx,r[1])}R.push(['rot '+round(pas*57)+'°/image',v,m,mx])}
{let v=0,m=0;P.s.avd=1;for(let i=0;i<20;i++){P.x+=.4;P.z+=.2;P.y=getH(P.x,P.z)+.02;step(1/60);const r=mesure();v+=r[0];m+=r[1]}R.push(['course',v,m])}
return JSON.stringify(R)})()

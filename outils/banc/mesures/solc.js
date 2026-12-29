(()=>{qm=2;setQ();if(!playing)startGame(0);WX.on=0;const W=window.__s||[60,217,.6];P.x=W[0];P.z=W[1];P.y=getH(P.x,P.z)+.02;cy=W[2];cp=-.12;tod=.42;lod(P.x,P.z,true);for(let i=0;i<6;i++){step(1/60);FX.render()}
const g=ren.getContext(),b=new Uint8Array(4),sy=()=>{const f=g.getParameter(g.READ_FRAMEBUFFER_BINDING);g.bindFramebuffer(g.READ_FRAMEBUFFER,null);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);g.bindFramebuffer(g.READ_FRAMEBUFFER,f)};
const A=new THREE.WebGLRenderTarget(1088,612,{type:THREE.HalfFloatType});ren.shadowMap.autoUpdate=false;const vis=[];scene.children.forEach(o=>{if(!o.isLight){vis.push([o,o.visible]);o.visible=false}});for(const[m]of chunks)m.visible=true;
cam.position.set(P.x,P.y+9,P.z);cam.lookAt(P.x+7,P.y,P.z+7);cam.updateMatrixWorld();
const o0=tmat.onBeforeCompile,k0=tmat.customProgramCacheKey;let V=null,vi=0;tmat.onBeforeCompile=s=>{o0(s);if(V)for(const[a,c]of V){if(!s.fragmentShader.includes(a)){R.push('ABSENT '+a.slice(0,40));continue}s.fragmentShader=s.fragmentShader.replaceAll(a,c)}};tmat.customProgramCacheKey=()=>k0()+'v'+vi;
const R=[],t=()=>{let m=1e9;for(let i=0;i<6;i++){ren.setRenderTarget(A);sy();const a=performance.now();ren.render(scene,cam);sy();m=min(m,performance.now()-a)}return m};
const go=(n,v)=>{V=v;vi++;tmat.needsUpdate=true;t();R.push([n,+t().toFixed(1)])};
go('tout',null);
{const s0=tmat.onBeforeCompile;}
go('ibl const',[['iblIrradiance += getIBLIrradiance( geometryNormal );','iblIrradiance+=vec3(.6);']]);
go('sans BRDF soleil',[['RE_Direct(directLight,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight);','reflectedLight.directDiffuse+=saturate(dot(geometryNormal,directLight.direction))*directLight.color*BRDF_Lambert(material.diffuseColor);']]);
go('sans indirect spec',[['#include <lights_fragment_end>','RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );']]);
go('a b M',[['vec4 a=texture2D(nT,vW.xz*.19),b=texture2D(nT,vW.xz*.031),M_=texture2D(nT,vW.zx*.0067+.21);','vec4 a=vec4(.5),b=a,M_=a;']]);
go('sans TERF',[['float ro=.9,ha=.5;vec3 dl=vec3(0.),cs_=k,Ng=N;vec4 gr=vec4(0.,1.,1.,0.);','float ro=.9,ha=.5;vec3 dl=vec3(0.),cs_=k,Ng=N;vec4 gr=vec4(0.,1.,1.,0.);rk=0.;'],['if(rk<.995){','if(rk<-.995){']]);
go('nuage',[['float ck=texture2D(aN,(vAW.xz+uSd.xz/max(uSd.y,.25)*60.)*.0016+vec2(aT*.0021,aT*.0009)).r;','float ck=.5;']]);
go('sans pierre',[['if(rk>.005){vec3 c=rc','if(rk>9.){vec3 c=rc'],['if(ile&&rk>.02){','if(ile&&rk>9.){']]);
V=null;tmat.onBeforeCompile=o0;tmat.customProgramCacheKey=k0;tmat.needsUpdate=true;for(const[o,v]of vis)o.visible=v;ren.shadowMap.autoUpdate=true;ren.setRenderTarget(null);A.dispose();return JSON.stringify(R)})()

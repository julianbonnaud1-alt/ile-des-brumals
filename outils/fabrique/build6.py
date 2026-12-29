# ===================== troisième volet : ce que le test de fluidité sur puce intégrée a montré =====================
# --- ombres coupées sans recompiler : changer castShadow recompilait toutes les matières (12 s de gel sur puce Intel)
rep("const sh=lv>0;if(sun.castShadow!==sh)sun.castShadow=sun2.castShadow=sh;","SHO.off=lv<1?1:0;")
rep("const atmU={","/* ombres éteintes : 1. Un simple réglage lu par les matières, jamais une recompilation */\nconst SHO={off:0},uShO={value:1};const atmU={uShO,")
rep("if(receiveShadow&&dot(directLight.color,vec3(1.))>.001){","if(receiveShadow&&uShO>.5&&dot(directLight.color,vec3(1.))>.001){")
rep("if(i===1)sun.castShadow=false;","if(i===1)SHO.off=1;")
rep("const sa=ren.shadowMap.autoUpdate;ren.shadowMap.autoUpdate=false;","const sa=ren.shadowMap.autoUpdate,so_=SHO.off?0:1;ren.shadowMap.autoUpdate=false;if(uShO.value!==so_){uShO.value=so_;sun.shadow.intensity=so_;f2p.set(1e9,0,0)}")
rep("if(lv>2||nh===1||rst)ren.shadowMap.needsUpdate=true;","if(so_&&(lv>2||nh===1||rst))ren.shadowMap.needsUpdate=true;")
rep("if(sun.castShadow&&ph){ld.copy","if(so_&&ph){ld.copy")

# --- herbe et fleurs en éco : seules les touffes devant la caméra partent vers la carte graphique, et les lointaines ont trois brins au lieu de cinq
rep("/* une seconde nappe, plus serrée, tout près du joueur */","""/* en éco, tri des touffes par le processeur : refait quand la caméra a assez tourné ou avancé */
const HTRI=(()=>{const mk=(g,mat)=>{const q=new THREE.InstancedBufferGeometry();q.setIndex(g.index);q.setAttribute('position',g.attributes.position);q.setAttribute('normal',g.attributes.normal);const a=new THREE.InstancedBufferAttribute(new Float32Array(g.attributes.aO.count*3),3);a.setUsage(THREE.DynamicDrawUsage);q.setAttribute('aO',a);q.instanceCount=0;const m=new THREE.Mesh(q,mat);m.frustumCulled=false;m.receiveShadow=true;m.visible=false;return m};
 const pr=mk(gg,grass.material),lo=mk(gg,grass.material),fl=mk(fg,flow.material);lo.geometry.setDrawRange(0,27);scene.add(pr,lo,fl);
 const lp=v3(1e9),ld=v3(),d=v3(),pj=new THREE.Matrix4(),vi=new THREE.Matrix4(),pl=[new THREE.Vector4(),new THREE.Vector4()];let on=0,ln=0,lx=1e9,lz=0,lf=0;
 const dens=(x,z)=>{const u=clamp((x+HF)/CS,0,N-.01),v=clamp((z+HF)/CS,0,N-.01),o=(floor(v)*W1+floor(u))*4;return max(htx[o+1],htx[o+5],htx[o+W1*4+1],htx[o+W1*4+5])},ht=(x,z)=>htx[(floor(clamp((z+HF)/CS,0,N-.01))*W1+floor(clamp((x+HF)/CS,0,N-.01)))*4];
 /* plans gauche et droit de la vue, élargis : ils restent bons tant que la caméra n'a pas tourné de 8° */
 const plans=()=>{const t=Math.tan(cam.fov*PI/360)*cam.aspect,a=min(1.45,Math.atan(t)+.17),c=cos(a),s=sin(a),e=cam.matrixWorld.elements;for(const[i,k]of[[0,1],[1,-1]]){/* normale vers l'intérieur : axe x de la caméra et axe -z */const x=k*c*e[0]-s*e[8],y=k*c*e[1]-s*e[9],z=k*c*e[2]-s*e[10];pl[i].set(x,y,z,-(x*e[12]+y*e[13]+z*e[14]))}};
 const vu=(x,y,z,r)=>pl[0].x*x+pl[0].y*y+pl[0].z*z+pl[0].w>-r&&pl[1].x*x+pl[1].y*y+pl[1].z*z+pl[1].w>-r;
 const tri=()=>{const X=P.x,Z=P.z,G=96;for(const[src,n,dst,far]of[[gg,gg.instanceCount,pr,lo],[fg,fg.instanceCount,fl,null]]){const A=src.attributes.aO.array,B=dst.geometry.attributes.aO,C=far&&far.geometry.attributes.aO;let b=0,c=0;for(let i=0;i<n;i++){const o=i*3;let x=(A[o]-X)%G,z=(A[o+1]-Z)%G;if(x<0)x+=G;if(z<0)z+=G;x+=X-48;z+=Z-48;const D=(x-X)*(x-X)+(z-Z)*(z-Z);if(D>2450||!vu(x,ht(x,z)+.4,z,4))continue;if(dens(x,z)<=.05)continue;if(!far&&sin(x*.11+1)*sin(z*.13)+sin(x*.043-z*.05)<-.5)continue;if(!far||D<500){B.array[b]=A[o];B.array[b+1]=A[o+1];B.array[b+2]=A[o+2];b+=3}else{C.array[c]=A[o];C.array[c+1]=A[o+1];C.array[c+2]=A[o+2];c+=3}}
  for(const[a,m,k]of far?[[B,dst,b],[C,far,c]]:[[B,dst,b]]){m.geometry.instanceCount=k/3;m.visible=k>0;if(k){a.clearUpdateRanges();a.addUpdateRange(0,k);a.needsUpdate=true}}}};
 return{plans,vu,pr,lo,fl,/* rend vrai quand la vue a changé : les arbres proches se trient au même moment */maj(){const e=ECO.on;if(!e){if(on){on=0;pr.visible=lo.visible=fl.visible=false;grass.layers.enable(0);flow.layers.enable(0);lp.set(1e9,0,0);return true}return false}
  cam.getWorldDirection(d);const n=gg.instanceCount,ok=grass.visible||flow.visible,ch=!on||n!==ln||lp.distanceToSquared(cam.position)>2.2||ld.dot(d)<.9903||abs(cam.fov-lf)>2||hypot(P.x-lx,P.z-lz)>1.5;on=1;grass.layers.disable(0);flow.layers.disable(0);if(ch){lp.copy(cam.position);ld.copy(d);ln=n;lx=P.x;lz=P.z;lf=cam.fov;plans();if(ok)tri()}pr.visible=grass.visible&&pr.geometry.instanceCount>0;lo.visible=grass.visible&&lo.geometry.instanceCount>0;fl.visible=flow.visible&&fl.geometry.instanceCount>0;return ch},refais(){lp.set(1e9,0,0)}}})();
/* une seconde nappe, plus serrée, tout près du joueur */""")
rep("transformed.xz=R*transformed.xz;gs*=tf_","""
  #ifdef ECO
  ${fl||GR!==48?'':'{float bi=floor((normal.z-2.*floor(normal.z*.5+.25))*7.+.5),lk=smoothstep(14.,20.5,D);if(bi>2.5)gs*=1.-lk;else transformed.xz+=normal.xy*1.1*lk;}'}
  #endif
  transformed.xz=R*transformed.xz;gs*=tf_""")
rep("gc.value.set(P.x,P.z);","gc.value.set(P.x,P.z);if(HTRI.maj())zVue();")

# --- arbres et buissons proches : ceux qui sont derrière la caméra ne sont plus envoyés (leurs ombres, si)
rep("const o=i*16,D=hypot(M[o+12]-px,M[o+14]-pz);let T,k;","const o=i*16,D=hypot(M[o+12]-px,M[o+14]-pz);if(vt&&!HTRI.vu(M[o+12],M[o+13],M[o+14],R_*hypot(M[o],M[o+1],M[o+2])+2.5))continue;let T,k;")
rep("let c0=0,c1=0,c2=0;const A=L.a","let c0=0,c1=0,c2=0;const vt=ECO.on&&zVu,R_=vt?(U.rv??=(()=>{const g=U.hi;if(!g.boundingBox)g.computeBoundingBox();const b=g.boundingBox;return hypot(max(-b.min.x,b.max.x),b.max.y,max(-b.min.z,b.max.z))})()):0;const A=L.a")
rep("function zOff(z){","let zVu=0;/* 0 : aucun tri par la vue */function zVue(){zVu=1;for(const G_ of ZG.values())if(G_.visible)for(const z of G_.userData.l)if(z.userData.L)zSplit(z)}\nfunction zOff(z){")

# --- sapin de Noël : 230 000 sommets près du point de départ. Sommets partagés, formes allégées avec la distance
rep("ex.position.set(0,9.3,0);g.add(ex);scene.add(g);return{g,L:L_,st:st_,ex}}","ex.position.set(0,9.3,0);g.add(ex);scene.add(g);const lod=[];g.traverse(o=>{if(!o.isMesh||o===ex||o===st_||o.geometry.attributes.position.count<1500)return;const h=o.geometry=packG(o.geometry);lod.push([o,h,lowG(h,70),lowG(h,34)])});return{g,L:L_,st:st_,ex,lod}}")
rep("XM.g.visible=!off&&D<320;if(!XM.g.visible)return;","XM.g.visible=!off&&D<320;if(!XM.g.visible)return;{const k=D<(ECO.on?9:26)?1:D<(ECO.on?45:90)?2:3;if(XM.lk!==k){XM.lk=k;for(const l of XM.lod)l[0].geometry=l[k]}}")

# --- lissage en éco : historique sur 32 bits au lieu de 64, moins de lectures, pas de carte de vitesse quand elle n'est pas dessinée
rep("const VEL='uniform mat4 iv,cv,pv;uniform sampler2D vT;vec2 vel(vec2 u,float z){vec4 o=texture2D(vT,u);if(o.a>.5)return o.xy;","const vk_={value:0},enc_={value:0},ENCF='vec3 Dq(vec3 c){c*=c;return c/max(1.-max(c.r,max(c.g,c.b)),.004);}';const VEL='uniform mat4 iv,cv,pv;uniform float vk;uniform sampler2D vT;vec2 vel(vec2 u,float z){if(vk>.5){vec4 o=texture2D(vT,u);if(o.a>.5)return o.xy;}")
rep("const taaM=M({t,d:dT,h:hT,o:aT_,vT,iv,","const taaM=M({t,d:dT,h:hT,o:aT_,vT,vk:vk_,iv,")
rep("const U={t,d:dT,vT,iv,cv:cv_,pv,","const U={t,d:dT,vT,vk:vk_,enc:enc_,iv,cv:cv_,pv,")
rep("cu/=cw;m1/=9.;m2=sqrt(max(m2/9.-m1*m1,0.));vec2 ve=vel(zu,zm),hu=v-ve;float ao=1.,z0=texture2D(d,(c)/rs).r;if(ak>.5&&z0<.99999){","""cu/=cw;m1/=9.;m2=sqrt(max(m2/9.-m1*m1,0.));vec2 ve=vel(zu,zm),hu=v-ve;float ao=1.;
  #ifdef ECO
  float bl0;
  #endif
  if(ak>.5&&texture2D(d,(c)/rs).r<.99999){""")
rep("if(ok<.5||hu.x<0.||hu.x>1.||hu.y<0.||hu.y>1.){gl_FragColor=vec4(Un(Rg(cu))*ao,1.);return;}","""
  #ifdef ECO
  /* image gardée en racine carrée, sur dix bits, avec un grain d'un demi-cran : aucune bande, moitié moins de mémoire à lire et à écrire */
  float gn=(fract(52.9829*fract(dot(gl_FragCoord.xy+jt*9173.,vec2(.06711,.005837))))-.5)/1023.;
  if(ok<.5||hu.x<0.||hu.x>1.||hu.y<0.||hu.y>1.){vec3 r=max(Rg(cu),0.);if(ak>.5)r=Tn(Un(r)*ao);gl_FragColor=vec4(sqrt(r)+gn,1.);return;}
  vec3 hq=cub(hu);hq*=hq;if(ak>.5)hq=Tn(Un(hq)/max(ao,.12));vec3 hy=Yc(hq);vec3 ce=(lo+hi)*.5,ex=(hi-lo)*.5+1e-4,dd=hy-ce,aa=abs(dd/ex);float mm=max(aa.x,max(aa.y,aa.z));if(mm>1.)hy=ce+dd/mm;
  float sp=length(ve*os),bl=mix(.075,.2,clamp(sp*.05,0.,1.))*mix(.55,1.3,exp(-dot(df,df)*2.));vec3 r=max(Rg(mix(hy,cu,bl)),0.);if(ak>.5)r=Tn(Un(r)*ao);gl_FragColor=vec4(sqrt(r)+gn,1.);}
  #else
  if(ok<.5||hu.x<0.||hu.x>1.||hu.y<0.||hu.y>1.){gl_FragColor=vec4(Un(Rg(cu))*ao,1.);return;}""")
rep("gl_FragColor=vec4(max(Un(Rg(mix(hy,cu,bl))),0.)*ao,1.);}`);","gl_FragColor=vec4(max(Un(Rg(mix(hy,cu,bl))),0.)*ao,1.);}\n  #endif\n  `);")
rep("  #ifdef ECO\n  float bl0;\n  #endif\n","")
rep("const b0=M({t,px},'uniform sampler2D t;uniform vec2 px;vec4 S(vec2 o){vec3 c=min(texture2D(t,v+o*px).rgb,vec3(14.));","const b0=M({t,px,enc:enc_},ENCF+'uniform sampler2D t;uniform vec2 px;uniform float enc;vec4 S(vec2 o){vec3 c=texture2D(t,v+o*px).rgb;if(enc>.5)c=Dq(c);c=min(c,vec3(14.));")
rep("const out=M(U,VEL+`uniform sampler2D t,d,b,g,e;","const out=M(U,VEL+ENCF+`uniform float enc;uniform sampler2D t,d,b,g,e;")
rep("c=mix(c,texture2D(b,v).rgb,.085)+texture2D(b,v).rgb*.05;","if(enc>.5)c=Dq(c);{vec3 bv=texture2D(b,v).rgb;c=mix(c,bv,.085)+bv*.05;}")
rep("taaM.uniforms.ak.value=lv>1?1:0;","taaM.uniforms.ak.value=lv>1?1:0;vk_.value=lv>1?1:0;enc_.value=taa&&ECO.on?1:0;if(hE!==ECO.on){hE=ECO.on;for(const r of H){r.dispose();r.texture.type=hE?'UNSIGNED_INT_2_10_10_10_REV':HT;r.texture.internalFormat=hE?'RGB10_A2':null}ok.value=0;rst=1}")
rep("let fN=1,cur=0,","let hE=false,fN=1,cur=0,")

# --- nuages : une bande une image sur deux en éco
rep("const n=warm<2||fl>0?NT_:hw>0?8:warm<5?4:1;","const n=warm<2||fl>0?NT_:hw>0?8:warm<5?4:ECO.on&&(al^=1)?0:1;")

# --- définition de sortie : 1280 points de large au départ sur puce intégrée, 1600 dès que la machine suit
rep("const dprM=()=>qm===2&&!touch?min(devicePixelRatio||1,1,max(.5,1600/innerWidth)):","let eW=1280;const qMn=()=>eW>1280||!GPUF?.5:.56;const dprM=()=>qm===2&&!touch?min(devicePixelRatio||1,1,max(.5,(GPUF?eW:1600)/innerWidth)):")
rep("if(!touch&&!eqI){eqI=true;q_=.68;qcap=1}q_=touch?clamp(q_,.5,1):clamp(q_,.5,.8)}","if(!touch&&!eqI){eqI=true;q_=.68;qcap=1;eW=1280}q_=touch?clamp(q_,.5,1):clamp(q_,qMn(),eW>1280||!GPUF?.8:.92)}")
rep("if(fps<52&&q_>.5){if(++mou>1){mou=0;qcap=max(.5,q_-.02);q_=max(.5,q_-(fps<36?.1:.05));good=0;setQ()}}else if(q_<=.5)lower();else{mou=0;if(fps>58&&++good>10&&q_+.04<min(.8,qcap)){q_+=.04;good=0;setQ()}}return}","""if(fps<52&&q_>qMn()){if(++mou>1){mou=0;qcap=max(qMn(),q_-.02);q_=max(qMn(),q_-(fps<36?.1:.05));good=0;setQ()}}else if(fps<52)lower();else{mou=0;slow=0;const mx=eW>1280||!GPUF?.8:.92;if(fps>58&&++good>10){if(q_+.04<min(mx,qcap)){q_+=.04;good=0;setQ()}else if(GPUF&&eW<1600&&q_>.86){eW=1600;q_=.72;good=0;setQ()}}}return}""")
rep("function lower(){if(fps>=(touch?38:44)||","function lower(){if(fps>=(touch?38:qm===2?52:44)||")

# --- compilation des matières : en parallèle et derrière l'écran de chargement, plus jamais en pleine partie
rep("const F={ecoM:[taaM,out],","const F={rt:R[0],tm:null,ecoM:[taaM,out],")
rep("for(const m of[water.material,SKY.cm,...FX.ecoM])if(m){m.defines={...m.defines};if(on)m.defines.ECO=1;else delete m.defines.ECO;m.needsUpdate=true}","for(const m of[water.material,SKY.cm,...FX.ecoM])if(m){m.defines={...m.defines};if(on)m.defines.ECO=1;else delete m.defines.ECO;m.needsUpdate=true}if(playing){/* changement en cours de partie : le jeu attend, page vivante, que tout soit prêt */pzC=1;preC().finally(()=>{pzC=0})}")
rep("function ecoSet(on){","let pzC=0;const preC=()=>{const t=ren.getRenderTarget();ren.setRenderTarget(FX.rt);const q=ren.compileAsync(scene,cam);ren.setRenderTarget(t);return Promise.race([q.catch(()=>{}),new Promise(r=>setTimeout(r,20000))])};\n/* un exemplaire minuscule de chaque sorte d'objet, ombre comprise : tout est dessiné une fois avant le début */\nasync function chauffe(){try{await preC();const G_=new THREE.Group(),S=new Set(),pr=ren.properties,l=[];scene.traverse(o=>{if(!o.isMesh||!o.material||o.geometry.isInstancedBufferGeometry||Array.isArray(o.material))return;const p=pr.get(o.material).currentProgram;if(!p)return;const k=[p.id,+!!o.isInstancedMesh,+!!o.instanceColor,o.castShadow?o.customDepthMaterial?.uuid||'s'+o.material.side:''].join();if(!S.has(k)){S.add(k);l.push(o)}});for(const o of l){const c=o.isInstancedMesh?new THREE.InstancedMesh(o.geometry,o.material,1):new THREE.Mesh(o.geometry,o.material);c.customDepthMaterial=o.customDepthMaterial;c.castShadow=o.castShadow;c.receiveShadow=o.receiveShadow;c.frustumCulled=false;if(o.isInstancedMesh){c.setMatrixAt(0,m4.identity());if(o.instanceColor)c.setColorAt(0,new THREE.Color(1,1,1))}c.scale.setScalar(1e-5);G_.add(c)}{/* pièces à bâtir et ronds dans l'eau : ils n'existent pas encore */const g=merge([B('#ffffff',0,0,0,.1,.1,.1)]),M_=new Map([[toon,g]]);for(const k in IT)if(IT[k].p){const m=matOf(k);if(!M_.has(m))M_.set(m,geoOf(k))}const q=[new THREE.Mesh(g,toon)];for(const[m,h]of M_)q.push(new THREE.InstancedMesh(h,m,1));for(const c of q){c.castShadow=c.receiveShadow=true;if(c.isInstancedMesh)c.setMatrixAt(0,m4.identity())}q.push(new THREE.Mesh(ondG,ondM));for(const c of q){c.frustumCulled=false;c.scale.setScalar(1e-5);G_.add(c)}}G_.position.set(P.x,getH(P.x,P.z)+1,P.z);scene.add(G_);FX.reset();FX.render();FX.render();scene.remove(G_);for(const c of G_.children)c.isInstancedMesh&&c.dispose()}catch(e){}}\nfunction ecoSet(on){")
rep("rgLoad();\n$('bedq').onclick","rgLoad();await chauffe();\n$('bedq').onclick")
rep("const raw=(t-last)/1000||0;last=t;","const raw=(t-last)/1000||0;last=t;if(pzC)return;")

# --- test de fluidité : temps de la carte graphique étape par étape
rep("render(){const lv=this.lv,taa=lv>0,n=performance.now(),","render(){const tm=F.tm;tm&&tm(0);const lv=this.lv,taa=lv>0,n=performance.now(),")
rep("ren.setRenderTarget(C);ren.render(scene,cam);","ren.setRenderTarget(C);tm&&tm(1);ren.render(scene,cam);tm&&tm(3);")
rep("taaM.uniforms.ak.value=lv>1?1:0;vk_","tm&&tm(3.5);taaM.uniforms.ak.value=lv>1?1:0;vk_")
rep("t.value=im.texture;px.value.set(1/BD_[0].width","tm&&tm(4);t.value=im.texture;px.value.set(1/BD_[0].width")
rep("U.sh.value=taa?.8:.3;pass(out,null);","U.sh.value=taa?.8:.3;tm&&tm(5);pass(out,null);tm&&tm(6);")
rep("function bnStart(){","""/* une seule étape mesurée par image, à tour de rôle : 0 ciel, 1 ombres, 2 décor, 3 lissage, 4 halos, 5 écran */
{const S=ren.shadowMap,r0=S.render;S.render=function(){const v=r0.apply(this,arguments);if(FX.tm&&tmO===1)FX.tm(2);return v}}let tmO=0,tmQ=null;
const bnTm=k=>{const B_=BNC;if(!B_)return;tmO=k;const s=B_.sg;if(k===s){const g=ren.getContext();tmQ=g.createQuery();g.beginQuery(gQ.x.TIME_ELAPSED_EXT,tmQ)}else if(tmQ&&k===s+1){ren.getContext().endQuery(gQ.x.TIME_ELAPSED_EXT);gQ.q.push([tmQ,B_.i,s]);tmQ=null}};
function bnStart(){""")
rep("else{const q=gpuA(),I=ren.info;","else{BNC.sf=(BNC.sf|0)+1;const st=BNC.i===0&&gQ.x&&gQ.q.length<5&&BNC.sf%8>1,q=st?null:gpuA(),I=ren.info;BNC.sg=BNC.sf%8-2;FX.tm=st?bnTm:null;")
rep("gpuB(q);bnTick(","FX.tm=null;gpuB(q);bnTick(")
rep("const[o,i]=gQ.q.shift(),","const[o,i,s]=gQ.q.shift(),")
rep("BNC.g.push(v)}}","(s===undefined?BNC.g:(BNC.st??={})[s]??=[]).push(v)}}")
rep("B_.k=cs.filter(c=>dist(c,P)<60).length}","B_.k=cs.filter(c=>dist(c,P)<60).length;B_.sd=['ciel','ombres','décor','lissage','halos','écran'].map((n,i)=>{const v=B_.st?.[i];return v?n+' '+(v.reduce((a,b)=>a+b,0)/v.length).toFixed(1):''}).filter(Boolean).join(', ')}")
rep("tr:round(ren.info.render.frame?bnT[0]/1e3:0),dr:bnT[1]});","tr:round(ren.info.render.frame?bnT[0]/1e3:0),dr:bnT[1],nm:ren.info.programs.length-B_.pn});B_.pn=ren.info.programs.length;")
rep("BNC={i:-1,t:0,r:[],e,q:q_,qm};","BNC={i:-1,t:0,r:[],e,q:q_,qm,pn:ren.info.programs.length};")
rep("${r.tr} k triangles, ${r.dr} dessins`).join('\\n')","${r.tr} k triangles, ${r.dr} dessins${r.nm>0?`, ${r.nm} matières compilées`:''}`).join('\\n')+(B_.sd?`\\nÉtapes de la carte graphique, en ms : ${B_.sd}`:'')")
rep("uniform float uMi,uMh,uCs,aT,uWt;uniform sampler2D aN;float gSh=1.;","uniform float uMi,uMh,uCs,aT,uWt,uShO;uniform sampler2D aN;float gSh=1.;")
# --- arbres lointains : quatre sommets par arbre au lieu de six
rep("g.setAttribute('position',new THREE.Float32BufferAttribute([-1,0,0,1,0,0,1,1,0,-1,0,0,1,1,0,-1,1,0],3));const p=new Float32Array(l.length*4)","g.setIndex([0,1,2,0,2,3]);g.setAttribute('position',new THREE.Float32BufferAttribute([-1,0,0,1,0,0,1,1,0,-1,1,0],3));const p=new Float32Array(l.length*4)")
# --- vitesse des pixels : deux produits de matrices au lieu de trois
rep("vec4 q=iv*vec4(u*2.-1.,z*2.-1.,1.);q/=q.w;vec4 a=cv*q,b=pv*q;return(a.xy/a.w-b.xy/b.w)*.5;}';","vec4 q=vec4(u*2.-1.,z*2.-1.,1.),a=mA*q,b=mB*q;return(a.xy/a.w-b.xy/b.w)*.5;}';")
rep("const VEL='uniform mat4 iv,cv,pv;","const mA={value:new THREE.Matrix4()},mB={value:new THREE.Matrix4()},VEL='uniform mat4 mA,mB;")
rep("vk:vk_,iv,cv:cv_,pv,rs,","vk:vk_,mA,mB,rs,")
rep("vk:vk_,enc:enc_,iv,cv:cv_,pv,","vk:vk_,enc:enc_,mA,mB,")
rep("tm&&tm(3.5);taaM","tm&&tm(3.5);mA.value.multiplyMatrices(cv_.value,iv.value);mB.value.multiplyMatrices(pv.value,iv.value);taaM")
rep("if(H_>720){x>>=1;y>>=1}","if(H_>=720){x>>=1;y>>=1}")

# --- halos et faisceaux à double face : une passe au lieu de deux (résultat identique, et plus de recherche de matière à chaque image)
rep("const toon=pbr(0),","Object.defineProperty(THREE.MeshBasicMaterial.prototype,'forceSinglePass',{get(){return this.blending===THREE.AdditiveBlending||!this.depthWrite},set(){}});\nconst toon=pbr(0),")
# --- réglage automatique : après un ralentissement passager, tout remonte par petits essais, de plus en plus espacés quand ils échouent
rep("let slow=0;/* images trop lentes","let wT=15,trY=99;/* secondes fluides avant un essai de remontée ; secondes depuis le dernier essai */const rate=()=>{if(trY<14)wT=min(240,wT*2);trY=99;good=0};\nlet slow=0;/* images trop lentes")
rep("if(++slow>2){slow=0;if(eG<3)eG++;","if(++slow>2){slow=0;rate();if(eG<3)eG++;")
rep("if(fps<52&&q_>qMn()){if(++mou>1){mou=0;qcap=","trY++;if(fps<52&&eW>1280&&GPUF&&q_<=.6){if(++mou>1){mou=0;rate();eW=1280;q_=.68;qcap=.7;setQ()}}else if(fps<52&&q_>qMn()||fps<56&&q_>.6){if(++mou>1){mou=0;rate();qcap=")
rep("if(fps>58&&++good>10){if(q_+.04<min(mx,qcap)){q_+=.04;good=0;setQ()}else if(GPUF&&eW<1600&&q_>.86){eW=1600;q_=.72;good=0;setQ()}}","if(fps>58){good++;if(good>10&&!eG&&!lvD&&q_+.04<min(mx,qcap)){q_+=.04;good=0;trY=0;setQ()}else if(good>10&&GPUF&&eW<1600&&q_>.86){eW=1600;q_=.72;good=0;trY=0;setQ()}else if(good>wT&&(lvD||eG||qcap<1)){good=0;trY=0;if(lvD)lvD--;else if(eG)eG--;else qcap=min(1,qcap+.07);setQ()}}")

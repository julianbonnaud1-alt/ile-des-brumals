# ===== deuxième passe, après la critique =====
# --- ombres portées : les monuments, ruines et entrées de grotte utilisaient la découpe des feuilles et disparaissaient de la carte d'ombre
rep("w.castShadow=w.receiveShadow=true;scene.add(w)}const m=","w.castShadow=w.receiveShadow=true;w.customDepthMaterial=ombN;scene.add(w)}const m=")
rep("m.geometry.computeBoundingSphere();m.castShadow=m.receiveShadow=true;scene.add(m);m.visible=false;chunks.push([m,r.x,r.z]);r.m=","m.geometry.computeBoundingSphere();m.castShadow=m.receiveShadow=true;m.customDepthMaterial=ombN;scene.add(m);m.visible=false;chunks.push([m,r.x,r.z]);r.m=")
rep("m=new THREE.Mesh(g.g,nmat);m.castShadow=m.receiveShadow=true;m.position.set(x,y,z)","m=new THREE.Mesh(g.g,nmat);m.castShadow=m.receiveShadow=true;m.customDepthMaterial=ombN;m.position.set(x,y,z)")
rep("m=new THREE.Mesh(plG[0],nmat);m.castShadow=true;","m=new THREE.Mesh(plG[0],nmat);m.castShadow=true;m.customDepthMaterial=ombN;")
rep("const m=new THREE.Mesh(mergeN(b),nmat);m.castShadow=m.receiveShadow=true;g.add(m);const lm=","const m=new THREE.Mesh(mergeN(b),nmat);m.castShadow=m.receiveShadow=true;m.customDepthMaterial=ombN;g.add(m);const lm=")

# --- rochers : un pied large qui descend dans le sol, pour qu'aucun bloc ne flotte sur une pente
rep("const RK=(...a)=>{const h=roc(8,...a),l=roc(3,...a);","const RK=(...a)=>{const P=[...a,...Array(9-a.length).fill(undefined)].slice(0,9);P[8]??=1;P.push(1);const h=roc(8,...P),l=roc(3,...P);")
rep("roc=(dt,c,x,y,z,sx,sy,sz,top,seed=1)=>{","roc=(dt,c,x,y,z,sx,sy,sz,top,seed=1,pied=0)=>{const pd_=pied&&y-sy*.5<.1;")
rep("p.setXYZ(i,X*f*sx,Y_*f*sy,Z*f*sz)}smoo(g);","{const b=pd_&&Y_<0?-Y_:0,e=1+b*b*(1/sqrt(max(.16,1-b*b))-1)*.9;p.setXYZ(i,X*f*sx*e,Y_*f*sy*(1+.8*b),Z*f*sz*e)}}smoo(g);")

# --- arbres : chaque sujet a son port (penché, étiré, houppier déjeté), sans géométrie de plus
rep("p.xz+=vec2(cos(h*6.28),sin(h*6.28))*y*y*.004;return p;","p.xz+=vec2(cos(h*6.28),sin(h*6.28))*y*y*(.002+.009*f*f);float k_=smoothstep(1.6,4.2,y);p+=vec3(sin(p.y*.72+g*17.+p.z*.35),sin(p.x*.62+f*23.)*.55+sin(p.z*.7+h*31.)*.45,sin(p.y*.66+h*29.+p.x*.4))*k_*(.16+.34*g);return p;")

# --- brume : l'air proche reste clair, les troncs ne bleuissent plus à cinquante mètres
rep("exp(-max(D-25.,0.)*uAx.y*hz","exp(-max(D-55.,0.)*uAx.y*hz")
rep("*(1.-exp(-D*.0085));c=mix(c,S*.92","*(1.-exp(-max(D-45.,0.)*.0085));c=mix(c,S*.92")
rep("+skyA(uSd)*mix(vec3(1.),vec3(1.24,1.2,1.05),lf)*(.5+.3*n.y)","+skyA(uSd)*mix(vec3(1.02,.82,.62),vec3(1.24,1.2,1.05),lf)*(.5+.3*n.y)")

# --- eau : presque plus d'écume sur un lac, horizon lisible en mer
rep("*la*mix(.16,1.,mer);","*la*mix(.045,1.,mer);")
rep(" c=airF(c,w,fc,nf,sd,uSc,uMi,uMh);gl_FragColor=vec4(c,mix("," {vec3 c0=c;c=airF(c,w,fc,nf,sd,uSc,uMi,uMh);c=mix(c,c0*.55+c*.38,.5*mer*smoothstep(120.,900.,D)*step(.5,uAx.x)*(1.-uOv));}gl_FragColor=vec4(c,mix(")
# ondes du nageur : deux cercles fins qui s'effacent, au lieu d'un disque
rep("fx(Q_('ring',fmt('#e8fbff',.5,1)),r?1:1.5,(x=>(o,u)=>{o.rotation.x=PI/2;o.position.set(x[0],.05,x[1]);o.scale.set(.4+u*1.7,.4+u*1.7,.2);o.material.opacity=.45*(1-u)})([P.x,P.z]))",
 "fx(new THREE.Mesh(ondG,ondM.clone()),r?1.2:1.8,(x=>(o,u)=>{o.rotation.x=-PI/2;o.position.set(x[0],.04,x[1]);const k=.5+u*1.5;o.scale.set(k,k,1);o.material.opacity=.34*(1-u)*(1-u)})([P.x,P.z]))")
rep("const fxs=[],fmt=","""const ondG=new THREE.PlaneGeometry(2,2),ondM=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),I=g.createImageData(256,256);for(let y=0;y<256;y++)for(let x=0;x<256;x++){const X=(x-127.5)/127.5,Y=(y-127.5)/127.5,r=hypot(X,Y),a=atan2(Y,X),q=r+.012*sin(a*3+1)+.008*sin(a*7),w=[.93,.8,.68].reduce((s,R,i)=>s+exp(-pow_((q-R)/(.018+.006*i),2))*(1-.32*i),0)*(.55+.45*sin(a*2+q*9));I.data.set([232,246,250,clamp(w,0,1)*255*(r<.99?1:0)],(y*256+x)*4)}g.putImageData(I,0,0);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,side:THREE.DoubleSide})})();
const fxs=[],fmt=""")
s=s.replace("exp(-pow_((q-R)/(.018+.006*i),2))","Math.exp(-Math.pow((q-R)/(.018+.006*i),2))")

# --- pluie : flaques sur le plat seulement, ciel couvert sans ombre franche
s_="pu=uWt*(1.-rk)*smoothstep(.5,.4,b.r+.25*ha)*(1.-sno)";assert s.count(s_)>=1
s=s.replace(s_,s_+"*smoothstep(.9945,.9988,N.y)")
rep("sun.intensity=si*(ph?3.1:1.78);","sun.intensity=si*(ph?3.1*(1-.72*w*(1-skyU.ng.value)):1.78);")

# --- colonnes de lumière : dégradé doux, bords fondus, pas de coupure au sommet
rep("a.beam=new THREE.Mesh(new THREE.CylinderGeometry(1.1,2.2,130,12,1,true),new THREE.MeshBasicMaterial({color:a.col,transparent:true,opacity:.3,","a.beam=new THREE.Mesh(new THREE.CylinderGeometry(1.5,2.6,130,20,1,true),faisc({color:a.col,transparent:true,opacity:.62,")
rep("const ondG=","""function faisc(o){const m=new THREE.MeshBasicMaterial(o);m.onBeforeCompile=s=>{s.vertexShader='varying vec3 vBn,vBp;varying float vBh;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvBn=normalMatrix*normal;vBh=uv.y;').replace('#include <project_vertex>','#include <project_vertex>\\nvBp=mvPosition.xyz;');s.fragmentShader='varying vec3 vBn,vBp;varying float vBh;\\n'+s.fragmentShader.replace('#include <opaque_fragment>','{float q=abs(dot(normalize(vBn),normalize(vBp)));diffuseColor.a*=pow(q,2.6)*pow(1.-vBh,1.7)*smoothstep(0.,.02,vBh);}\\n#include <opaque_fragment>')};m.customProgramCacheKey=()=>'faisc';return m}
const ondG=""")
rep("b=new THREE.Mesh(CYL,fmt(c,.28,1.4));b.scale.set(r,50,r);b.position.y=25;","b=new THREE.Mesh(evCy||=new THREE.CylinderGeometry(1,1,1,20,1,true),faisc({color:new THREE.Color(c).multiplyScalar(1.5),transparent:true,opacity:.6,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));b.scale.set(r*1.3,50,r*1.3);b.position.y=25;")
rep("const ondG=","let evCy;const ondG=")

# --- fleurs des prés : trois têtes par pied, plus petites, en coupe, avec tige et feuilles
a=s.index("const petals=[-.008");b=s.index("const gg=patch(",a)
s=s[:a]+"""const petals=[],petK=[];{const T_=(k,...v)=>{for(const q of v){petals.push(...q);petK.push(0,0,k)}};for(const[x,z,h,r,ti]of[[0,0,.4,.034,.5],[.09,.05,.31,.028,-.6],[-.07,.08,.25,.03,.35]]){const w=.0045;T_(0,[x*.3-w,0,z*.3],[x*.3+w,0,z*.3],[x,h,z]);T_(0,[x*.3,0,z*.3-w],[x*.3,0,z*.3+w],[x,h,z]);for(const[v,q,L]of[[.12,ti*4,.085],[.34,ti*4+2.6,.06]]){/* feuille lancéolée : monte, s'évase puis retombe */const m=.3+v*.7,X=x*m,Z=z*m,Y=h*v,c=cos(q),d=sin(q),e=L*.13,A=[X,Y,Z],B=[X+c*L*.4-d*e,Y+L*.42,Z+d*L*.4+c*e],D=[X+c*L*.4+d*e,Y+L*.42,Z+d*L*.4-c*e];T_(0,A,B,D);T_(0,B,[X+c*L,Y+L*.5,Z+d*L],D)}
 const P=(a,q,y)=>{const X=cos(a)*q,Z=sin(a)*q;return[x+X*cos(ti)-y*sin(ti),h+X*sin(ti)+y*cos(ti),z+Z]};for(let k=0;k<5;k++){const a=k*1.2566,l=P(a-.47,r*.78,.012),m=P(a+.47,r*.78,.012),u=P(a-.2,r*1.17,.017),n=P(a+.2,r*1.2,.017);T_(2,P(a,0,0),l,m);T_(2,l,u,m);T_(2,u,n,m)}for(let k=0;k<4;k++){const a=k*1.571;T_(1,P(a,r*.3,.012),P(a+1.571,r*.3,.012),P(0,0,.022))}}}
"""+s[b:]
rep("fg=patch(petals,FLN);","fg=patch(petals,FLN,48,petK);")
rep("vG=position.y<.4?vec3(.12,.34,.07):position.y<.415?vec3(1.,.6,.08):pc;","vG=normal.z<.5?vec3(.1,.2,.045):normal.z<1.5?vec3(.85,.5,.05):pc*.82;")
rep("(.8+rd*.5)*(1.-smoothstep(${GR*.66},${GR-2}.,D));`","(.85+rd*.6)*(1.-smoothstep(${GR*.66},${GR-2}.,D));`")
rep("transformed.xz+=normal.xy*(1.+2.6*smoothstep(5.,40.,D))*mix(.62,1.,vert);","transformed.xz+=normal.xy*(1.+2.6*smoothstep(5.,40.,D))*mix(.5,1.,vert);")

# --- herbes sèches : en touffes, la base fondue dans le sable
rep("vec4 t=hAt(w);vec3 gT=","vec4 t=hAt(w);float tf_=1.;if(t.g>.05&&t.g<.72){vec2 c_=floor(w/1.55),h_=fract(sin(vec2(dot(c_,vec2(127.1,311.7)),dot(c_,vec2(269.5,183.3))))*43758.5);float k_=fract(h_.x*17.3+h_.y*7.1);w=mix(w,(c_+h_*1.3-.15)*1.55,.5+.3*k_);t=hAt(w);tf_=mix(1.,smoothstep(.28,.5,k_)*(.6+.8*fract(k_*5.3)),smoothstep(.72,.5,t.g));}vec3 gT=")

# --- fruits des buissons : plus petits, plus nombreux, enfoncés dans le feuillage
rep("[.05,.98,.15],[-.55,.5,-.1]].map(p=>Ed(BER[t][1],p[0],p[1]*.92,p[2],.075))]}","[.05,.98,.15],[-.55,.5,-.1]].flatMap((p,i)=>[0,1,2].map(j=>{const a=i*1.7+j*2.1,q=.052+.012*hash(i,j);return Eb(BER[t][1],p[0]*.9+cos(a)*.062*(j?1:.4),p[1]*.88-j*.045,p[2]*.9+sin(a)*.062*(j?1:.4),q)}))]}")
rep("[-.3,.66,-.42]].map(p=>Ed('#e8456b',...p,.07))]","[-.3,.66,-.42]].flatMap((p,i)=>[0,1,2].map(j=>{const a=i*1.7+j*2.1;return Eb('#c93a58',p[0]*.92+cos(a)*.058*(j?1:.4),p[1]*.95-j*.042,p[2]*.92+sin(a)*.058*(j?1:.4),.046+.012*hash(i,j))}))]")

# --- mousse des rochers : plus terne, bord irrégulier
rep("c=mix(c,mix(g,g*vec3(.55,.62,.4),ve)*(.6+.8*r.a),k*.92);","{vec3 mg=mix(g,g*vec3(.55,.58,.4),ve);mg=mix(vec3(dot(mg,vec3(.3,.6,.1))),mg,mix(1.,.66,ve));c=mix(c,mg*(.45+.95*r.a),k*(.55+.4*smoothstep(.35,.6,r.a+(y-.5)*.8)));}")
rep("c*=1.-.45*smoothstep(.48,.72,co)*(1.-a.y);","c*=1.-.3*smoothstep(.48,.72,co)*(1.-a.y)*(1.-a.y);")

# --- grain des nuits : couleurs assourdies et bleutées, comme les voit l'œil
rep("vec3(1.07));c=mix(c,(c*.55","vec3(1.07));c=mix(c,vec3(dot(c,vec3(.2,.62,.28)))*vec3(.8,.96,1.3),nt*smoothstep(.34,.02,l));c=mix(c,(c*.55")
rep("uniform float ko,asp,sat,uw,uT,mb,sh;","uniform float ko,asp,sat,uw,uT,mb,sh,nt;")
rep("mb:{value:0},sh:{value:.5},uT};","mb:{value:0},sh:{value:.5},nt:{value:0},uT};")
rep("envUp();scene.environmentIntensity=","U.nt.value=ph?.52*skyU.ng.value:0;envUp();scene.environmentIntensity=")

# --- feuillage tout près de la caméra : il s'efface plus tôt
rep("nf=1.-smoothstep(.9,2.8,length(q));","nf=1.-smoothstep(1.5,3.5,length(q));")

rep("transformed*=gs;${fl?'':","gs*=tf_;transformed*=gs;${fl?'':")
rep("c=mix(vec3(lu)*vec3(1.02,1.,.96),c,.45+z)","c=mix(vec3(lu)*vec3(1.02,1.,.96),c,.3+.85*z)")
# --- reflets de l'eau : plus d'affinage au point touché, le grain disparaît
rep("float lo=s0,hi=s;for(int j=0;j<4;j++)","float lo=s0,hi=s;for(int j=0;j<6;j++)")
rep("if(hh>p.y+.1){for(int j=0;j<3;j++)","if(hh>p.y+.1){for(int j=0;j<6;j++)")
# --- trois silhouettes par essence : l'arbre de référence, un sujet étalé et penché, un sujet élancé ; elles changent d'un bosquet à l'autre
rep("const lists={};const add=","const TRV={chene:[{g:12,h:2.1,cy:4.35,rx:3.35,ry:1.75,lean:2.6,a0:1.25,br:2,n:27,am:6,ser:.37,r:.38},{g:19,h:3.7,cy:6.5,rx:2.15,ry:2.75,a0:1.9,br:3,n:27,am:6,ser:.36,r:.31}],geant:[{g:24,h:5.4,cy:8.6,rx:4.5,ry:2.9,a0:3.2,br:3,am:7,ser:.36},{g:29,h:7.6,cy:11.2,rx:3,ry:3.9,a0:4.4,br:3,am:7}],erable:[{g:98,h:2,cy:4.5,rx:3.2,ry:1.9,lean:2.2,a0:1.2,br:2,am:6,ser:.36},{g:94,h:3.4,cy:6.3,rx:2,ry:2.8,a0:1.7,br:3,n:27,am:6}],cerisier:[{g:72,h:1.35,cy:3.2,rx:3.1,ry:1.25,lean:3,a0:.85,am:5,ser:.36},{g:75,h:2.4,cy:4.6,rx:2,ry:1.9,a0:1.3,br:1,am:5}],bouleau:[{g:102,h:4.3,cy:4.1,rx:1.2,ry:2,a0:1.7,n:18},{g:103,h:6.6,cy:6,rx:1.75,ry:3,a0:2.8,n:27,lean:2}],acacia:[{g:80,h:2.3,cy:4,rx:2.5,ry:.7,a0:1.4,n:18,lean:2.4},{g:82,h:3.7,cy:6.1,rx:3.5,ry:1,a0:2.3,n:28}],fromager:[{g:62,h:7.4,cy:9.8,rx:4.9,ry:2.2,a0:5.4,am:6,ser:.36}],voltier:[{g:48,h:1.6,cy:3.2,rx:2.2,ry:1.1,lean:2.4},{g:49,h:2.7,cy:4.7,rx:1.4,ry:1.7}],mangrove:[{g:54,h:2.2,cy:3.8,rx:3,ry:1.2,a0:1.3,am:5}]};const lists={};const add=")
rep("(RKV.includes(t)&&!inCave(x)?'~'+(RKB[getB(x,z)]||''):'')","(RKV.includes(t)&&!inCave(x)?'~'+(RKB[getB(x,z)]||''):TRV[t]?['','~v1','~v2'][floor(hash(floor(x/23)+t.length*31,floor(z/23))*(TRV[t].length+1))]:'')")
rep("if(vr){geos[tk]||=rkTint(geos[t],vr);geoL[tk]||=rkTint(geoL[t],vr)}","if(vr&&TRV[t]){if(!geos[tk]){const g=NT[t].g.map(e=>e.opt?arbre({...e.opt,...TRV[t][vr[1]-1]}):e);geos[tk]=packG(mergeN(g,0));geoL[tk]=packG(mergeN(g,1));geoS[tk]=packG(mergeN(g,2))}}else if(vr){geos[tk]||=rkTint(geos[t],vr);geoL[tk]||=rkTint(geoL[t],vr)}")
rep("new THREE.InstancedMesh(arbT(t)?geoS[t]:lowG(geoS[t],15),nmat,N_)","new THREE.InstancedMesh(arbT(t)?geoS[G1]||geoS[t]:lowG(geoS[t],15),nmat,N_)")
# --- temps de pluie : moins de soleil, plus de ciel
rep("scene.environmentIntensity=ph?1+.7*skyU.ng.value:","scene.environmentIntensity=ph?1+.7*skyU.ng.value+.7*w*(1-skyU.ng.value):")
rep("*uIa*mix(2.4,1.,smoothstep(-.1,.04,uSd.y))","*uIa*mix(3.6,1.,smoothstep(-.1,.04,uSd.y))")
# --- la carte d'ombre lointaine rendait « sans ombre » tout ce qui passait par elle, monuments compris
rep("for(const[m]of chunks)if(m.visible)on.push(m);","for(const[m]of chunks)if(m.visible&&!m.castShadow)on.push(m);")
# --- moulin : crépi moins blanc, porte encadrée de pierre, fenêtres, vraies ailes à lattis entoilées
rep("mel(tnt('#cfc5ae'),tnt('#8f8875'),sst(.52,.6,q+(i>13?.12:0)))","mel(tnt('#b3a88f'),tnt('#7d7664'),sst(.5,.58,q+(i>12?.14:0)))")
a=s.index("B(WD2,0,.95,2.3,1.15,2.1,.3),B('#2b2420',0,.95,2.42,.85,1.8,.12)");b=s.index("brk(2.9,.1,1.6,.9,.5,.7,.5)",a)
s=s[:a]+"""[0,1,2,3].map(i=>B(['#6e4d33','#7d5a3c','#64462e','#76553a'][i],-.42+i*.28,.92,2.5,.265,1.95,.07)),[.4,1.45].map(y=>B(WD3,0,y,2.555,1.1,.13,.05)),E('#3a3a3e',.38,.95,2.57,.045,.045,.04),
 two_(k=>[0,1,2,3,4].map(j=>pave('#a39b88','#8d8674',.34+.08*(j%2),.4,.44,1,j*7+(k>0?3:0)+40,3).translate(k*(.78+.03*(j%2)),.12+j*.4,2.36))),pave('#a39b88','#8d8674',2.05,.38,.5,1,61,3).translate(0,2.2,2.3),pave('#8d8674','#7d7664',1.7,.24,.8,1,62,3).translate(0,-.1,2.85),
 [[.42,4.55],[-.95,3.3],[2.35,3.7],[2.9,5],[-2.2,4.5]].map(([f,y],i)=>{const r=1.44+(6.2-y)*.1426;return[B('#14110e',0,0,-.02,.5,.72,.2),two_(k=>pave('#a39b88','#8d8674',.17,.82,.26,1,70+i*3+(k>0?1:0),3).translate(k*.33,0,.02)),pave('#a39b88','#8d8674',.98,.2,.3,1,90+i,3).translate(0,.5,.02),pave('#a39b88','#8d8674',1.02,.15,.38,1,95+i,3).translate(0,-.48,.05),B(WD2,0,0,.09,.045,.72,.045),B(WD2,0,.05,.09,.5,.045,.045)].flat(3).map(g=>g.translate(0,y,r).rotateY(f))}),
 L(WD2,[0,5.9,1.2],[0,5.9,2.85],.19),Y(WD3,0,5.9,2.62,.36,.3,.36,PI/2),Y('#4a4a50',0,5.9,2.84,.2,.08,.2,PI/2),[0,1,2,3].map(i=>{const a=i*1.571+.4,u=cos(a),v=sin(a),P=(q,w,d=0)=>[u*q-v*w,5.9+v*q+u*w,2.62+d],N_=i===2?5:10,R1=.95+N_*.31;return[L(WD2,P(0,0),P(i===2?2.7:4.15,0),.095,.05),[.5,.98].map((w,j)=>L(WD,P(.95,w,-.04*j),P(R1-(i===2?j*.5:0),w,-.05*j),.026)),L(WD,P(.95,-.16),P(R1,-.16),.022),[...Array(N_+1)].map((_,k)=>(i===2?k===3:hash(i,k+31)<.1)?0:L(WD,P(.95+k*.31,-.2,.01),P(.95+k*.31,1.02,-.04),.022)),i===2?0:nappe((U,V)=>{const q=.97+V*(i===0?2.95:i===1?1.75:2.4)*(1-.12*sin(U*5+i)*V),w=.04+U*.92,z=.05+.05*sin(U*PI)*(1+.5*sin(V*9))-.03*U;return P(q,w,z)},8,14,(U,V)=>tnt('#c9bd9f',(V>.93||U<.05||U>.95?.78:1)*(.8+.3*vn(U*3+i*4,V*6))))]}),
 """+s[b:]
# --- cabane : les pans du toit étaient posés à l'envers
rep("-2.4+i*.95,3.35,-1,.9,.1,2.7,.55,0,","-2.4+i*.95,3.3,-1.08,.92,.09,2.75,-.5,0,")
rep("[0,1].map(i=>B('#7d5a3c',-2.2+i*.95,3.3,1,.9,.1,2.5,-.55))","[0,1,4].map(i=>B(i?'#6e4d33':'#7d5a3c',-2.3+i*.95,3.3,1.05,.92,.09,i>1?1.9:2.6,.5,0,i>1?.05:0)),[-1.9,-.2,1.6].map(x=>two_(k=>L(WD2,[x,3.8,0],[x,2.35,k*2.35],.055))),[-2.45,2.4].map(x=>L(WD2,[x,-.3,0],[x,3.95,.02],.09)),L(WD2,[-2.5,2.45,2],[2.5,2.42,2],.06)")
# --- arbres de verre : un tronc d'un seul tenant qui se divise, écorce et racines
a=s.index("cristarbre:{n:_T('Arbre de verre'),g:[")+len("cristarbre:{n:_T('Arbre de verre'),g:[");b=s.index("[[1,3.3,.2],[.62,2.75,.35]",a)
s=s[:a]+"""tige([[0,-.6,0,.36],[0,0,0,.31],[.02,.7,.03,.24],[.07,1.5,.02,.19],[.1,2.05,.03,.15],[.07,2.6,.17,.095],[.05,3.05,.32,.065],[.12,3.55,.42,.045],[.2,4,.5,.025]],10,'#5d5880',{ev:.9,nc:5}),[[[.1,1.7,.01,.13],[.24,2.1,.03,.11],[.48,2.55,.08,.085],[.78,2.98,.14,.06],[1,3.4,.2,.028]],[[.09,1.6,0,.13],[-.1,2.05,-.04,.11],[-.38,2.5,-.1,.085],[-.62,3,-.2,.06],[-.8,3.5,-.3,.028]],[[.42,2.45,.07,.06],[.72,2.62,-.14,.045],[1.15,3,-.25,.022]],[[-.33,2.4,-.09,.06],[-.72,2.6,-.02,.045],[-1.05,2.95,.05,.022]],[[.3,2.2,.04,.05],[.5,2.4,.24,.04],[.62,2.8,.35,.02]],[[-.3,2.35,-.08,.05],[-.44,2.6,-.26,.036],[-.52,2.95,-.4,.02]]].map(l=>tige(l,7,'#666090',{})),"""+s[b:]
# --- écran titre : aucune bête sauvage collée à l'objectif ni plantée derrière une tête
rep("hero.visible=true;vm.visible=vB.visible=false;for(const c of [...cs])updC(c,dt)}","hero.visible=true;vm.visible=vB.visible=false;for(const c of [...cs])updC(c,dt);for(const c of cs)if(hypot(c.x-cam.position.x,c.z-cam.position.z)<hypot(P.x-cam.position.x,P.z-cam.position.z)*.82||hypot(c.x-P.x,c.z-P.z)<3)c.o.visible=false}")
# --- cape : des plis qui se creusent vers le bas, avec leur ombre ; l'épaulette se pose sur la manche au lieu de s'y noyer ; peau moins blanche
rep("CT=new THREE.Color(t),sg=18,","CT=new THREE.Color(t),sg=30,pl=u=>.017*sin(u*8.6+.7)+.011*sin(u*15.5+2.1)*(.6+.4*u),")
rep("return[x,(r?-.245:0)+e,-.022-(1-u*u)*lerp(.034,.075,fl)*(mo===2?.4:1)+cos(u*11)*.009*fl]},","const am=(mo===2?.5:1.25)*fl*(1-.55*q**6),kz=lerp(.034,.075,fl)*(mo===2?.4:1),Z=u=>-.022-(1-u*u)*kz+pl(u)*am;return[x,(r?-.245:0)+e+(last&&r?pl(u)*.7:0),Z(u),(Z(u+.01)-Z(u-.01))/.02/d*(sd?2:1),1-clamp(pl(u)*am*17,-.12,.4)]},")
rep("p_.push(...v);n_.push(v[0]*3*(s<0?1:-1)/1.2,.12,(s<0?-1:1)*.9);k_.push(c_.r,c_.g,c_.b)}","p_.push(v[0],v[1],v[2]);n_.push(v[3]*(s<0?1:-1),.12,s<0?-1:1);const m=s<0?v[4]:2-v[4];k_.push(c_.r*m,c_.g*m,c_.b*m)}")
rep("return O(t,u*d,y,-.034-(1-u*u)*lerp(.034,.075,i/4),.013,.018,.004)}","return O(t,u*d,y,pt(u,-y/.245)[2]-.004,.013,.018,.005)}")
rep("[[1.478-j*.02,.006,.03,-.135-j*.014,-.004],[1.468-j*.022,.03,.05,-.152-j*.014,-.004],[1.44-j*.026,.05,.06,-.168-j*.01,-.004],[1.415-j*.03,.054,.061,-.174-j*.008,-.004]],{a:[PI*.98,PI*2.02],sg:10}","[[1.494-j*.014,.012,.05,-.132-j*.014,-.004],[1.482-j*.017,.042,.07,-.15-j*.013,-.004],[1.452-j*.023,.066,.079,-.166-j*.01,-.004],[1.42-j*.028,.073,.081,-.172-j*.008,-.004]],{a:[PI*.94,PI*2.06],sg:14,f:(u,k)=>u>.99?-.006*(floor(k*14)%2):0}")
rep("'outgoingLight*=vec3(1.3,1.24,1.25);'","'outgoingLight*=vec3(1.2,1.09,1.05);'")
rep("SKT=['#ffe9dc','#ffdcc6',","SKT=['#ffe3d2','#fed7bf',")
rep("loft(j%2?t:mxC(t,'#fff',.25),[[1.494","loft(j%2?mxC(t,'#7a4a18',.42):mxC(t,'#c98a2a',.25),[[1.494")

rep("c:[2.35,7.6,2.3,0,1.1,0],j:.31}","c:[2.42,4.9,1.55,.0,1.02,0],j:.31}")
rep("c:[2.55,6.6,1.9,1.1,1.1,1],j:.71}","c:[2.55,6.4,1.7,.75,1.02,.8],j:.71}")
# --- berges des lacs : l'herbe rase descend jusqu'au bord au lieu de s'arrêter net à deux mètres
rep("h>2&&GRS[b]&&ar>26?(1-rk)*GRS[b]:0","GRS[b]&&ar>26&&(h>2||h>.35&&!sea(i*CS-HF,k*CS-HF))?(1-rk)*GRS[b]*(h>2?1:lerp(.45,.9,(h-.35)/1.65)):0")
rep("GRS[Bm[o>>2]]*255*(h>1.2?1:0)","GRS[Bm[o>>2]]*255*(h>1.2?1:h>.2&&!sea(i*CS-HF,k*CS-HF)?.8:0)")
# --- reflets : plus de tirage au hasard (il faisait un grain qui vibre). De près on suit le rayon ; de loin on vise puis on corrige la distance jusqu'à tomber juste
rep("float s=.22+.22*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583)))+uT*37.),s0=0.;for(int i=0;i<24;i++){","float s=.3,s0=0.;for(int i=0;i<19;i++){")
rep("s0=s;s*=1.27;}}","s0=s;s*=1.27;}\n   if(hit<.5){float t=260.,z=0.;vec4 q;vec2 u=vec2(0.);bool ok=true;for(int j=0;j<8;j++){q=uPV*vec4(w+rr*t,1.);u=q.xy/q.w*.5+.5;if(q.w<.2||u.x<0.||u.x>1.||u.y<0.||u.y>1.){ok=false;break;}z=lz(texture2D(tQ,u).r);t=clamp(t*mix(1.,z/q.w,.85),14.,1300.);}\n    if(ok&&z<1100.&&t>18.){float er=abs(q.w-z)/z;vec2 ed=smoothstep(vec2(0.),vec2(.08),u)*smoothstep(vec2(0.),vec2(.08),1.-u);float h2=ed.x*ed.y*(1.-smoothstep(.05,.16,er));R=mix(R,min(texture2D(tP,u).rgb,vec3(3.)),h2*(1.-hit));hit=max(hit,h2);}}}")
rep("float s=1.1+.9*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583)))+uT*23.),s0=0.;for(int i=0;i<16;i++){","float s=1.5,s0=0.;for(int i=0;i<18;i++){")
rep("s0=s;s*=1.34;}}","s0=s;s*=1.31;}}")
rep("R=mix(mix(texture2D(uM,(p.xz+${HF}.+${CS/2}.)/${W1*CS}.).rgb*(.24+.16*up)*li,","vec3 tm=texture2D(uM,(p.xz+${HF}.+${CS/2}.)/${W1*CS}.).rgb;tm=solC(tm,vec4(.5),vec4(.5));tm=mix(vec3(dot(tm,vec3(.3,.6,.1))),tm,.72);R=mix(mix(tm*(.3+.17*up)*li,")
rep("fragmentShader:HG+BSP+AIRF+`uniform float uT,uL,ng,uSi","fragmentShader:HG+BSP+AIRF+SOLC+`uniform float uT,uL,ng,uSi")
# --- un tronc collé à la caméra, ou planté entre elle et le héros, s'efface aussi
rep("float nf=0.;if(isC>.5){vec3 q=-vViewPosition;nf=1.-smoothstep(1.5,3.5,length(q));","float nf=0.;{vec3 q=-vViewPosition;nf=isC>.5?1.-smoothstep(1.5,3.5,length(q)):1.-smoothstep(.7,2.,length(q));")
rep("transformed.xz=R*transformed.xz;gs*=tf_;","transformed.xz=R*transformed.xz;gs*=tf_*mix(.5,1.,smoothstep(.5,2.6,t.r));")
# --- le sapin éclaire la nuit : un halo autour de chaque lampe, une lueur chaude dans les branches et sur l'herbe
rep("const L_=lt.map(l=>{const q=new THREE.Mesh(merge(l),lm);g.add(q);return q})","""const cg=document.createElement('canvas');cg.width=cg.height=64;{const q=cg.getContext('2d'),r=q.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.18,'rgba(255,255,255,.42)');r.addColorStop(.5,'rgba(255,255,255,.1)');r.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=r;q.fillRect(0,0,64,64)}
   const ht_=new THREE.CanvasTexture(cg),add_=(o={})=>({map:ht_,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false,...o}),nuit=m=>{m.onBeforeRender=()=>{m.material.opacity=m.userData.o*sst(.25,.8,skyU.ng.value)};return m},
   L_=lt.map(l=>{const q=new THREE.Mesh(merge(l),lm);g.add(q);const p=[],k=[],c=new THREE.Color();for(const e of l){e.computeBoundingSphere();const b=e.boundingSphere.center,a=e.attributes.color;p.push(b.x*1.03,b.y,b.z*1.03);c.setRGB(a.getX(0),a.getY(0),a.getZ(0));k.push(c.r,c.g,c.b)}const h=new THREE.Points(new THREE.BufferGeometry(),new THREE.PointsMaterial(add_({size:1.15,vertexColors:true,sizeAttenuation:true})));h.geometry.setAttribute('position',new THREE.Float32BufferAttribute(p,3));h.geometry.setAttribute('color',new THREE.Float32BufferAttribute(k,3));h.userData.o=.95;q.add(nuit(h));return q});
   {const so=new THREE.Mesh(new THREE.PlaneGeometry(17,17).rotateX(-PI/2),new THREE.MeshBasicMaterial(add_({color:0xff9a4a,depthTest:true})));so.position.y=.55;so.userData.o=.17;g.add(nuit(so));const co=new THREE.Sprite(new THREE.SpriteMaterial(add_({color:0xffa860})));co.scale.set(9,12,1);co.position.y=4;co.userData.o=.13;g.add(nuit(co));const et=new THREE.Sprite(new THREE.SpriteMaterial(add_({color:0xffc860})));et.scale.set(3.4,3.4,1);et.position.y=8.42;et.userData.o=.8;g.add(nuit(et))}
   const""")
s=s.replace("g.add(nuit(et))}\n   const,st_=new THREE.Mesh(etoile(","g.add(nuit(et))}\n   const st_=new THREE.Mesh(etoile(")
# --- épave : une vraie carcasse, membrures courbes, bordé arraché, étrave et mât brisé, couchée dans le sable selon la pente
cut("mk:()=>({p:[L(WD2,[-5,.1,0],[4.4,.35,0],.24,.18)","plk(5,.5,-2.6,1.55,0,2.8,0,.3),E('#e6d9b8',2,-.05,2.6,1.6,.25,1)],c:[[-4,0,1.1]","mk:()=>({p:coque_(),c:[[-4,0,1.1]",True)
rep("const LT={","""const coque_=()=>{plk(5,.5,-2.6,1.55,0,2.8,0,.3);/* mêmes tirages au sort qu'avant : la place des monuments en dépend */const l=5.3,W=u=>1.95*(1-abs(u)**(u>0?2.1:4.5))**.6*(u<0?.84+.16*(1-u*u):1),S=u=>1.75+.45*u*u+(u>0?.75*u**3:.35*u*u),
 pt=(u,t,s,e=0)=>{const b=t*PI/2;return[u*l*(1+.05*t),.06+(1-cos(b))**.85*S(u),s*(W(u)*sin(b)**.78+e)]},o=[],bois=['#8d7458','#7a6249','#9a8468','#6c5641'];
 o.push(tige([-1,-.6,-.2,.2,.6,.86].map((u,i)=>[u*l,.02+.03*(i%2),0,.17]),6,'#5b4836',{m:2}),tige([[.84*l,.03,0,.17],[.95*l,.3,0,.16],[1.02*l,1,0,.15],[1.05*l,1.9,0,.14],[1.06*l,2.75,.03,.11]],6,'#5b4836',{m:2}),tige([[-.98*l,.02,0,.15],[-1.02*l,1,0,.14],[-1.04*l,2.05,0,.11]],6,'#5b4836',{m:2}));
 for(let i=0;i<13;i++){const u=-.9+i*.148;for(const s of[-1,1]){const h=hash(i*7+3,s+5),T=s<0?.86+.2*h:i>2&&i<6?.34+.2*h:.55+.42*h;if(s>0&&i===8)continue;const n=9,q=[];for(let k=0;k<=n;k++){const t=min(1.02,T)*k/n,p=pt(u,t,s,-.055);p.push(.085*(1-.4*k/n));q.push(p)}if(T>1.02)q.push([q[n][0],q[n][1]+.35+.25*h,q[n][2],.045]);o.push(tige(q,5,bois[(i+(s>0?1:0))%4],{m:2}))}}
 const NB_=9;for(const s of[-1,1])for(let p=0;p<NB_;p++){const h=hash(p*13+1,s+9),seg=s<0?(p<6?[[-.985,.97]]:p<8?[[-.985,-.35+.3*h],[.1+.25*h,.95]]:[[-.98,-.62+.2*h]]):p<3?[[-.985,.96]]:p<5?[[-.985,-.5+.2*h],[.18+.2*h,.95]]:p<7?[[-.98,-.72+.12*h]]:[];
  for(const[a,b]of seg){const t0=(p+.04)/NB_,t1=(p+.97)/NB_,c=bois[(p*2+(s>0?1:0))%4];o.push(nappe((U,V)=>{const u=lerp(a,b,clamp(U,0,1)),bord=min(U,1-U),e=.02*sin(U*9+p*2)+(bord<.08&&(a>-.9||b<.9)?(.08-bord)*(1+h):0),q=pt(u,lerp(t0,t1,V),s,e);return q},22,2,(U,V)=>tnt(c,(V<.12||V>.9?.55:1)*(.72+.42*vn(U*13+p*3,p*2.3+V*2))*(1-.22*(1-p/NB_))),{m:2,ep:s>0?.03:-.03}))}}
 for(const s of[-1,1])o.push(tige([...Array(s<0?15:7)].map((_,i)=>{const u=lerp(-.985,s<0?.98:-.45,i/(s<0?14:6)),q=pt(u,1,s,.03);q[1]+=.02;q.push(.075);return q}),5,'#5b4836',{m:2}));
 for(const[u,d]of[[-.78,0],[-.62,.1],[-.46,-.12],[.3,.06]])o.push(L(WD2,pt(u,.74,-1,-.08),pt(u+d*.4,.7+d,1,-.08),.075));
 for(let i=0;i<7;i++){const z=-1.25+i*.4,h=hash(i,31);if(i===4)continue;o.push(B(i%2?WD:WD3,-3.75+h*.3,1.36+.012*i,z,2.1+h*.9,.05,.34,0,(h-.5)*.06,(h-.5)*.05))}
 o.push(tige([[-.6,.1,0,.19],[-.3,1.6,.12,.18],[.15,3.4,.3,.155],[.5,4.75,.45,.13]],7,'#6f5a44',{m:2}));for(let i=0;i<5;i++){const a=i*1.26;o.push(L(WD3,[.5+cos(a)*.06,4.65,.45+sin(a)*.06],[.56+cos(a)*.1,4.95+.35*hash(i,8),.48+sin(a)*.1],.035,.004))}
 o.push(tige([[.55,4.7,.55,.1],[1.7,3.1,1.7,.1],[2.9,1.35,2.85,.09],[3.9,.12,3.8,.06]],6,'#6f5a44',{m:2}),tige([[-1.15,3.35,-1.5,.055],[.12,3.5,.42,.07],[1.35,3.3,2.3,.05]],5,'#6b553f',{m:2}));
 o.push(nappe((U,V)=>{const u=U,g=V*(1.9-.9*u+.35*sin(u*7)+.14*sin(u*31));return[lerp(-1.05,.3,u)+.2*sin(V*3+u*4)*V,3.36+.12*u-g,lerp(-1.4,.6,u)+.16*sin(V*4+u*9)*V]},18,12,(U,V)=>tnt('#b3aa97',(abs(U*5%1-.5)>.46?.76:1)*(.7+.38*vn(U*7,V*6))*(1-.42*sst(.5,1,V)))));
 for(const[x,y,z,X,Y_,Z]of[[-1.1,3.3,-1.45,-2.6,1.75,-1.7],[.5,4.6,.45,4.9,2.3,.1],[.45,4.5,.4,-3.9,2.1,-1.5]]){const q=[];for(let i=0;i<=8;i++){const t=i/8;q.push([lerp(x,X,t),lerp(y,Y_,t)-.5*sin(t*PI),lerp(z,Z,t),.017])}o.push(tige(q,3,'#4d4030',{m:2}))}
 o.push(B(WD,-1.6,.1,3.1,2.2,.05,.24,.5,.03,.05),B(WD3,2.3,.08,-2.9,1.7,.05,.22,-.4,.02,-.04),Y('#7d5f42',-2.9,.28,2.7,.3,.68,.3));return o};
const LT={""")
rep("m.customDepthMaterial=ombN;m.position.set(x,y,z);m.rotation.y=ry;","m.customDepthMaterial=ombN;m.position.set(x,y,z);m.rotation.y=ry;if(k==='epave'){const n=v3(getH(x-4,z)-getH(x+4,z),8,getH(x,z-4)-getH(x,z+4)).normalize();m.quaternion.setFromUnitVectors(v3(0,1,0),n).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(-.2,ry,.03,'YXZ')));m.position.y-=.3}")
# --- la barque flotte : la coque trempe, le plancher reste au sec
rep("barque(4.3,.17,2),","barque(4.3,.01,2),B('#8f7350',4.25,.035,2,1.75,.03,.62),")
rep("two_(k=>[L(WD3,[3.9,.42,2+k*.12],[5,.5,2+k*.95],.022),E(WD3,5.12,.51,2+k*1.05,.2,.02,.08)])","two_(k=>[L(WD3,[3.55,.37,2+k*.1],[4.95,.36,2+k*.42],.022),B(WD3,5.18,.35,2+k*.475,.5,.025,.13,-k*.23)])")
rep("[L(WD,[3.4,.62,2],[5.6,.35,2.5],.02)]","0")
# --- lumière au fond de l'eau : une vraie caustique (rayons réfractés par des vagues, comptés au fond), au lieu de veines de bruit
rep("tmat.onBeforeCompile=s=>{s.uniforms.nT={value:noiT};","""/* 260 000 rayons traversent une surface de 24 vagues ; là où ils se rejoignent, le fond brille. Motif sans couture */
const cauT=(()=>{const N=256,M=512,D=new Float32Array(N*N),gx=new Float32Array(M*M),gy=new Float32Array(M*M),T=6.283185;let sg=4711;const R_=()=>(sg=sg*16807%2147483647)/2147483647;
 for(let w=0;w<24;w++){const k=3.6+9*R_()**1.4,a=R_()*T,kx=round(k*cos(a))||3,ky=round(k*sin(a)),p=R_()*T,A=1/hypot(kx,ky)**1.6,cx=new Float32Array(M),sx=new Float32Array(M);for(let i=0;i<M;i++){const t=T*kx*(i+.5)/M+p;cx[i]=cos(t);sx[i]=sin(t)}for(let j=0,o=0;j<M;j++){const t=T*ky*(j+.5)/M,c=cos(t)*A,s=sin(t)*A;for(let i=0;i<M;i++,o++){const v=cx[i]*c-sx[i]*s;gx[o]+=kx*v;gy[o]+=ky*v}}}
 let q=0;for(let o=0;o<M*M;o++)q+=gx[o]*gx[o]+gy[o]*gy[o];const f=.0152/Math.sqrt(q/(M*M))*N;
 for(let j=0,o=0;j<M;j++)for(let i=0;i<M;i++,o++){const x=(i+.5)/M*N+gx[o]*f-.5+N,y=(j+.5)/M*N+gy[o]*f-.5+N,X=floor(x),Y=floor(y),u=x-X,v=y-Y,a=X%N,b=(X+1)%N,c=Y%N*N,d=(Y+1)%N*N;D[c+a]+=(1-u)*(1-v);D[c+b]+=u*(1-v);D[d+a]+=(1-u)*v;D[d+b]+=u*v}
 const B=new Uint8Array(N*N*4);for(let o=0;o<N*N;o++){const v=min(255,D[o]*.25*52);B[o*4]=B[o*4+1]=B[o*4+2]=v;B[o*4+3]=255}
 const t=new THREE.DataTexture(B,N,N);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;return t})();
tmat.onBeforeCompile=s=>{s.uniforms.cT={value:cauT};s.uniforms.nT={value:noiT};""")
rep("s.fragmentShader='varying vec3 vW,vN;uniform sampler2D nT,uR;uniform float uT;\\n'+SOLC","s.fragmentShader='varying vec3 vW,vN;uniform sampler2D nT,uR,cT;uniform float uT;\\n'+SOLC")
cut("if(vW.y<0.){vec2 q=vW.xz+(texture2D(nT,vW.xz*.05+uT*.006)","vec3(.05,.075,.065)*c;}","""if(vW.y<.02){float D=length(vViewPosition),pf=clamp(-vW.y,0.,8.);vec2 o_=(texture2D(nT,vW.xz*.045+uT*.011).rg-.5)*.7+(texture2D(nT,vW.zx*.16-uT*.017).gb-.5)*.16,q=vW.xz+o_+uSd.xz/max(uSd.y,.3)*vW.y*.35;
  /* deux nappes qui glissent l'une sur l'autre : le filet se noue et se dénoue. Il se brouille avec le fond */
  float lb=pf*.22,k1=texture2D(cT,q*.17+uT*vec2(.0125,.0085),lb).r,k2=texture2D(cT,vec2(q.y*.94+q.x*.34,q.x*.94-q.y*.34)*.139+.37-uT*vec2(.0095,-.0125),lb).r,c=sqrt(k1*k2)*4.9;
  c=mix(1.,c,smoothstep(-.02,.35,pf)*exp(-pf*.2)*(1.-smoothstep(22.,85.,D)*.9)*(uAx.x>.5?1.:.8));diffuseColor.rgb*=mix(.5+.56*c,c,.3);}""",True)
rep("vec3 tr=exp(-ph*mix(vec3(1.05,.52,.6),vec3(.95,.3,.22),mer));","vec3 tr=exp(-ph*mix(vec3(.98,.42,.43),vec3(.95,.3,.22),mer));")
# --- pierre taillée des monuments : relief plus fin que la roche brute, avec des traces d'outil
rep("float ao=vMapUv.y;c*=ao*gr.y*gr.z;dl+=(Ng-dN)*.8;","""
  #ifndef USE_INSTANCING
  {vec2 tq=abs(dN.y)>.7?vDP.xz:vec2(vDP.x+vDP.z,vDP.y);vec3 tm=texture2D(aN,tq*vec2(2.3,1.1)).rgb-.5;dl=dl*.42+(tm.g*vec3(.34,.0,.34)+tm.b*vec3(0.,.3,0.))*(1.-smoothstep(8.,30.,length(vViewPosition)));c*=1.+.22*tm.r;}
  #endif
  float ao=vMapUv.y;c*=ao*gr.y*gr.z;dl+=(Ng-dN)*.8;""")
# --- lanternes : une cage de fer, un anneau, un verre ambré ou vide
rep("i%3?[Y('#3a332c',x+t+.35,1.4,z,.13,.05,.13),E(i%2?'#ffe0a0':'#8f8a78',x+t+.35,1.22,z,.09,.14,.09),Y('#3a332c',x+t+.35,1.04,z,.11,.04,.11)]:0","i%3?[tour([[.015,.2],[.05,.17],[.13,.08],[.135,.05],[.1,.045]],8,()=>tnt('#3a332c'),{x:x+t+.35,y:1.29,z,m:2}),E(i%2?'#ffd27a':'#7f8780',x+t+.35,1.2,z,.066,.125,.066),[0,1,2,3].map(j=>L('#332d27',[x+t+.35+.1*cos(j*PI/2+.78),1.06,z+.1*sin(j*PI/2+.78)],[x+t+.35+.1*cos(j*PI/2+.78),1.35,z+.1*sin(j*PI/2+.78)],.011)),L('#332d27',[x+t+.35,1.47,z],[x+t+.35,1.56,z],.012),Y('#3a332c',x+t+.35,1.04,z,.115,.04,.115)]:0")
# --- aqueduc : du lierre plaqué sur la pierre, au lieu de trois rubans verts
rep("[0,1,2].map(i=>L('#5a9a48',[-5.4+i*1.9,6.5,.86],[-5.3+i*1.9,4.2-i*.4,.95],.05,.02))","[0,1,2].map(i=>{const x=-5.4+i*1.9,b=4.3-i*.45,X=t=>x+.14*sin(t*5+i*2),Y=t=>lerp(6.55,b,t);return[tige([...Array(8)].map((_,j)=>{const t=j/7;return[X(t),Y(t),.87+.05*sin(t*3+i),.026*(1-.6*t)]}),5,'#4a3f28',{m:2}),[...Array(6)].map((_,j)=>{const t=(j+.4)/6.2;return tapis(5,'#2f5a22','#6a9440',7-(j>>1),.34-.035*j,.42,0,.1).rotateX(PI/2).rotateZ(j*2.1).translate(X(t),Y(t),.9)})]})")
# --- à la nage, le corps est couché : la cape reste posée sur le dos et ondule, au lieu de se dresser hors de l'eau
rep("let cv_=0;function cloth(dt,run){","let cv_=0,csw=0;function cloth(dt,run){csw=lerp(csw,P.sw&&!P.mount?1:0,1-exp(-6*dt));")
rep("g.rotation.x=(i?.05+cv_*.22:cv_*.42+cur.lean*.55+(P.ck||0)*.2)+sin(t*(2.2+cv_*6)-i*.9)*w;","g.rotation.x=(i?.05+cv_*.22:cv_*.42+cur.lean*.55+(P.ck||0)*.2)*(1-csw)+csw*(i?.02:.1)+sin(t*(2.2+cv_*6*(1-csw*.6))-i*.9)*w*(1-csw*.35);")
# --- herbe à l'ombre : la lumière du ciel et celle qui rebondit d'un brin à l'autre l'éclairent davantage
rep("(skyA(uSd)*1.75+uSun*.034*max(uSd.y,0.)*vec3(.9,1.,.5))","(skyA(uSd)*2.25+uSun*.05*max(uSd.y,0.)*vec3(.9,1.,.5))")
# --- cailloux et feuilles mortes posés SUR le sol : ils gardent leur propre matière, contour irrégulier, bombé, mouillés sous la pluie
rep("const SOLF=`{vec4 rm=","const SOLF=`float cA=0.,cR=.8;vec3 cC=vec3(0.),cN=vec3(0.,1.,0.);{vec4 rm=")
rep("diffuseColor.rgb=mix(diffuseColor.rgb,cc,cv*nn);","cA=cv*nn*.8;cC=cc;cR=.72;")
rep("f-=(h.yz-.5)*.5;float R=.09+.13*h.z,l=length(f*vec2(1.,1.+.5*h.y))/R,k=1.-smoothstep(.85,1.,l);","f-=(h.yz-.5)*.5;float cw=cos(h.y*40.),sw_=sin(h.y*40.);vec2 fr=mat2(cw,-sw_,sw_,cw)*f*vec2(1.,1.25+.5*h.y);float an=atan(fr.y,fr.x),R=(.075+.13*h.z*h.z)*(1.+.13*sin(an*2.+h.z*9.)+.09*sin(an*3.+h.y*20.)+.05*sin(an*5.+h.z*31.)),l=length(fr)/R,k=1.-smoothstep(1.-.02*vd-.03,1.,l);")
cut("diffuseColor.rgb=mix(diffuseColor.rgb*(1.-.45*(1.-smoothstep(1.,1.5,l))*nn),","*.9*k*nn);}","diffuseColor.rgb*=1.-.6*(1.-smoothstep(.95,1.5,l))*nn;float kk=k*nn;vec3 cp=mix(mix(vec3(.17,.155,.135),vec3(.33,.315,.29),h.y),vec3(.24,.17,.12),step(.8,h.z)*.7)*(.62+.6*texture(tD,vec3(vW.xz*1.3+h.xy,1.)).a);if(kk>0.){cA=max(kk,cA*(1.-kk));cC=mix(cC,cp,kk);cR=.78;float d2=min(l*l,1.);cN=normalize(mix(cN,vec3(f.x/R*d2*1.1,.62,f.y/R*d2*1.1),kk));}}",1)
rep("ws=max(ws,max(uWt*.55*(1.-sno),pu));diffuseColor.rgb*=1.-.52*ws;","if(cA>.004){float ca=cA*(1.-.8*pu);diffuseColor.rgb=mix(diffuseColor.rgb,cC,ca);roughnessFactor=mix(roughnessFactor,cR,ca);normal=normalize(mix(normal,(viewMatrix*vec4(normalize(cN+vec3(dl.x,0.,dl.z)*.12+vec3(N.x,0.,N.z)),0.)).xyz,ca));}ws=max(ws,max(uWt*.55*(1.-sno),pu));diffuseColor.rgb*=1.-.52*ws;")
# --- page des ruines : du papier éclairé par le jour, pas un panneau lumineux
cut("{const docG=merge([B('#fff4d2',0,0,0,.46,.6,.03),",";","{const docY=y=>.05*sin(y*8.5),docG=merge([[...Array(9)].map((_,i)=>{const y=-.268+i*.067;return B(i%4===0?'#d9bf86':i%2?'#e2cb95':'#dcc48d',0,y,docY(y),.46-(i===3?.02:0),.074,.012,atan2(-.05*8.5*cos(y*8.5),1)*-1)}),[-1,1].map(k=>[Y('#cdb074',0,k*.315,docY(k*.3)-.01*k,.036,.47,.036,0,0,PI/2),Y('#b8975a',0,k*.315,docY(k*.3)-.01*k,.018,.474,.018,0,0,PI/2)]),[0,1,2,3,4].map(k=>B('#6e5130',(k%2-.5)*.03,.18-k*.09,docY(.18-k*.09)+.009,.32-(k%3)*.05,.013,.004,atan2(-.05*8.5*cos((.18-k*.09)*8.5),1)*-1)),[0,1,2,3,4].map(k=>B('#6e5130',(k%2-.5)*-.03,.18-k*.09,docY(.18-k*.09)-.009,.3-(k%2)*.05,.013,.004,atan2(-.05*8.5*cos((.18-k*.09)*8.5),1)*-1))].flat(3)),docM=pbr(0,{roughness:.85,emissive:'#ffc46a',emissiveIntensity:.16});",1)
rep("r.d=new THREE.Mesh(docG,basic);","r.d=new THREE.Mesh(docG,docM);r.d.castShadow=true;")
# --- héros : doigts détendus, gants de cuir lisibles, bottes à semelle
rep("scu(A.e,[L(b,[0,-.25,0],[0,-.275,.002],.0215,.022),E(b,0,-.292,.004,.0145,.032,.0285),","const gl_=mxC(iv,m,.16),gd_=mxC(iv,m,.34);scu(A.e,[L(gd_,[0,-.236,0],[0,-.27,.002],.0245,.0225),E(gl_,0,-.291,.0045,.0152,.031,.0305)],lerp(1,Ba,.32));an_(A.e,[")
cut("[-1.5,-.5,.5,1.5].map(j=>{const z=.004+j*.0138,l=1.08-abs(j-.3)*.1;",",.0078,.0058)]","[-1.5,-.5,.5,1.5].map(j=>{const z=.0045+j*.0158,l=1.12-abs(j-.3)*.12,u=.55-j*.1;return[L(gl_,[k*.001,-.314,z],[-k*.005,-.314-.027*l,z+.002],.0083,.0079),L(gl_,[-k*.005,-.314-.027*l,z+.002],[-k*(.012+.012*u),-.314-.049*l,z+.003],.0078,.0072),L(gl_,[-k*(.012+.012*u),-.314-.049*l,z+.003],[-k*(.026+.014*u),-.314-.062*l,z+.003],.0071,.0058)]}),L(gl_,[-k*.004,-.278,.022],[-k*.014,-.303,.0415],.0098,.0086),L(gl_,[-k*.014,-.303,.0415],[-k*.024,-.325,.0405],.0085,.0062)]",1)
rep("lo.push(E(m,0,-.428,.042,.0375,.03,.052),E(m,0,-.436,.098,.034,.024,.05),E(b,0,-.4565,.075,.036,.009,.078),L(b,[0,-.42,-.028],[0,-.466,-.032],.0265,.021),","const se_=mxC(m,'#c9a06a',.5);lo.push(E(m,0,-.424,.044,.041,.035,.058),E(m,0,-.434,.106,.0385,.028,.055),E(se_,0,-.4565,.082,.0425,.0085,.088),E(se_,0,-.4565,.0,.033,.0085,.045),L(se_,[0,-.432,-.026],[0,-.466,-.028],.027,.026),L(m,[0,-.40,-.018],[0,-.44,-.026],.031,.029),")
rep("E(t,0,-.44,.144,.017,.014,.008));an_(L0.e,lo","E(t,0,-.437,.146,.027,.02,.018));an_(L0.e,lo")
# --- les baies s'effacent en même temps que leur feuillage devant la caméra
rep("nf=isC>.5?1.-smoothstep(1.5,3.5,length(q)):1.-smoothstep(.7,2.,length(q));","nf=isC>.5||abs(vMapUv.x-2.5)<.2?1.-smoothstep(1.5,3.5,length(q)):1.-smoothstep(.7,2.,length(q));")
rep(",.0085,.0062)],lerp(1,Ba,.32))});",",.0085,.0062)],0,0,0,{s:[lerp(1,Ba,.32),lerp(1,Ba,.32)]})});")
# --- brins à deux segments : la courbure part de la base, plus de coude cassé au milieu
rep("const brin_=L=>{","const brin_=(L,e=2)=>{")
rep("P.push(ox+lx*u*u*.23,h*u*(1-u*.1),oz+lz*u*u*.23);","{const q=u**e*.23;P.push(ox+lx*q,h*u*(1-u*.1),oz+lz*q)}")
rep("brin_([[0,.8],[.5,1],[1.1,0]])","brin_([[0,.8],[.47,1],[1.1,0]],1.28)")
rep("BF=brin_([[0,.75],[.4,1],[.78,.72],[1.12,0]])","BF=brin_([[0,.75],[.33,1],[.72,.76],[1.12,0]],1.42)")
# --- allègement : baies rondes de près, simples de loin, absentes des ombres ; feuillage au pied des fromagers réservé au premier plan
rep("Yd=V(ni(new THREE.CylinderGeometry(1,1,1,9)));","Yd=V(ni(new THREE.CylinderGeometry(1,1,1,9))),Eb1=V(ni(new THREE.SphereGeometry(1,8,6))),Eb0=V(ni(new THREE.SphereGeometry(1,5,3))),Eb=(...a)=>[1,0].map(H=>{const g=(H?Eb1:Eb0)(...a);g.userData[H?'hi':'lo']=1;g.userData.ns=1;g.userData.m=2.5;return g}),presO=l=>l.flat(9).filter(Boolean).map(g=>(g.userData.hi=1,g));")
rep(":!u.hi&&(u.sh||!u.card||!os)});",":!u.hi&&!u.ns&&(u.sh||!u.card||!os)});")
# --- vert de l'herbe : jamais émeraude pur, une vraie prairie contient du jaune
rep("c0.b=min(c0.b,c0.g*.36);","c0.b=min(c0.b,c0.g*.36);c0.r=max(c0.r,c0.g*.56);")
rep("hi.b=min(hi.b,mix(hi.b,hi.g*.36,vert));","hi.b=min(hi.b,mix(hi.b,hi.g*.36,vert));hi.r=max(hi.r,hi.g*.56*vert);")
# --- objets pleins : ne s'effacent que s'ils cachent vraiment le héros
rep("nf=max(nf,.88*smoothstep(1.25,.55,length(cross(q,h)))","nf=max(nf,.88*smoothstep(fe?1.25:.68,fe?.55:.42,length(cross(q,h)))")
rep("nf=isC>.5||abs(vMapUv.x-2.5)<.2?","bool fe=isC>.5||abs(vMapUv.x-2.5)<.2;nf=fe?")
# --- chargement : rochers calculés sur leurs sommets uniques (six fois moins), sphères de départ gardées en mémoire ; même forme au bit près
a=s.index("const smoo=");b=s.index("\n",a)
s=s[:a]+"""const smoo=(g,id)=>{const p=g.attributes.position,c=p.count;g.computeVertexNormals();if(!id){const M=new Map(),k=v=>Math.round(v*500)+65536;id=new Uint32Array(c);for(let i=0;i<c;i++){const q=(k(p.getX(i))*131072+k(p.getY(i)))*131072+k(p.getZ(i));let v=M.get(q);if(v===undefined)M.set(q,v=M.size);id[i]=v}}const A=g.attributes.normal.array,S=new Float64Array(c*3);for(let i=0;i<c;i++){const j=id[i]*3;S[j]+=A[i*3];S[j+1]+=A[i*3+1];S[j+2]+=A[i*3+2]}for(let i=0;i<c;i++){const j=id[i]*3,x=S[j],y=S[j+1],z=S[j+2],l=hypot(x,y,z)||1;A[i*3]=x/l;A[i*3+1]=y/l;A[i*3+2]=z/l}};
/* sphères de départ des rochers, gardées en mémoire avec la liste de leurs sommets confondus */
const icoM={},icoU=d=>icoM[d]??=(()=>{const g=new THREE.IcosahedronGeometry(1,d),p=g.attributes.position,M=new Map(),id=new Uint32Array(p.count),U=[];for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>Math.round(v*1e5)).join();let v=M.get(k);if(v===undefined){M.set(k,v=U.length);U.push(i)}id[i]=v}return{g,id,U}})();"""+s[b:]
rep("const g=new THREE.IcosahedronGeometry(1,dt>4?a_(dt,sx)-(sx<.7?1:0):a_(dt+1,sx)),p=g.attributes.position,","const ic=icoU(dt>4?a_(dt,sx)-(sx<.7?1:0):a_(dt+1,sx)),g=ic.g.clone(),p=g.attributes.position,U_=ic.U,N_=new Float32Array(U_.length*3),")
rep("\n for(let i=0;i<p.count;i++){const X=p.getX(i),Y_=p.getY(i),Z=p.getZ(i);let s=Math.pow(","\n for(let u=0;u<U_.length;u++){const i=U_[u],X=p.getX(i),Y_=p.getY(i),Z=p.getZ(i);let s=Math.pow(")
rep("p.setXYZ(i,X*f*sx*e,Y_*f*sy*(1+.8*b),Z*f*sz*e)}}smoo(g);","N_[u*3]=X*f*sx*e;N_[u*3+1]=Y_*f*sy*(1+.8*b);N_[u*3+2]=Z*f*sz*e}}for(let i=0;i<p.count;i++){const u=ic.id[i]*3;p.setXYZ(i,N_[u],N_[u+1],N_[u+2])}smoo(g,ic.id);")
# --- mémoire : grottes, ruines et monuments passent aussi par le compacteur du jeu (sommets partagés)
rep("const g=mergeN(Q),w=new THREE.Mesh(g,nmat);","const g=packG(mergeN(Q)),w=new THREE.Mesh(g,nmat);")
rep("const m=new THREE.Mesh(mergeN(o),nmat);m.geometry.applyMatrix4(","const m=new THREE.Mesh(packG(mergeN(o)),nmat);m.geometry.applyMatrix4(")
rep("return{g:mergeN(q.p),c:q.c}","return{g:packG(mergeN(q.p)),c:q.c}")
# --- griffes de pierre : quatre crocs courbes d'un seul tenant, stries en long, pointe usée et plus claire (avant : cylindre + cône mal joints)
rep("[0,1,2,3].map(i=>{const x=(i-1.5)*.95,h=2.4+(i%2)*.9;return[L('#3a3052',[x,-.4,0],[x*1.1,h*.6,.25],.34,.24),L('#4a3f66',[x*1.1,h*.6,.25],[x*1.05,h,1.05],.24,.03)]})","""[0,1,2,3].map(i=>lv_(H=>{const x=(i-1.5)*.92+(hash(i,4)-.5)*.16,h=2.45+(i%2)*.85+hash(i,9)*.2,n=H?12:6,sp=(i-1.5)*.16;return tige([...Array(n)].map((_,k)=>{const t=k/(n-1),a=t*1.75;return[x+sp*sin(t*2.2),-.45+(h+.45)*sin(a*.9)/sin(1.575),-.12+1.35*t**2.4,.36*(1-t)**.62*(1-.18*t)+.012]}),H?12:7,'#3d3357',{m:4,c2:'#7d7096',nc:7,ct:.13})}))""")
# --- tonneau de l'épave : douves bombées, cercles de fer, couché dans le sable (avant : un cylindre)
rep("Y('#7d5f42',-2.9,.28,2.7,.3,.68,.3));return o};","""tonneau_(.335,.8).rotateZ(1.42).rotateY(.55).translate(-2.9,.27,2.75));return o};""")
rep("const coque_=()=>{","""const tonneau_=(R_,h)=>{const P=[],F=[],rr=y=>R_*(1-.17*(y/h*2)**2),ad=(r,y,k)=>{P.push([r,y]);F.push(k)};ad(0,h*.45,2);ad(rr(h/2)-.035,h*.45,2);ad(rr(h/2)-.03,h*.5,1);for(const[y,k]of[[.5,0],[.455,0],[.45,3],[.375,3],[.37,0],[.24,0],[.235,3],[.17,3],[.165,0],[0,0],[-.165,0],[-.17,3],[-.235,3],[-.24,0],[-.37,0],[-.375,3],[-.45,3],[-.455,0],[-.5,0]])ad(rr(y*h)+(k===3?.011:0),y*h,k);ad(rr(h/2)-.03,-h*.5,1);ad(rr(h/2)-.035,-h*.45,2);ad(0,-h*.45,2);
 return tour(P,48,(a,i,j)=>F[i]===3?tnt('#4c4a49',.8+.35*hash(j>>1,i)):tnt(['#8a6a4a','#7b5c3f','#94734f'][floor(hash(j>>2,F[i]===2?7:3)*3)],(j%4?1:.42)*(F[i]===2?.72:1)*(.86+.24*hash(j>>2,i))),{m:2})};
const coque_=()=>{""")
# --- pied des champignons prolongé sous terre : plus de base visible au-dessus du vide sur les pentes
rep("const o=[...cap,tige([0,.05,.14,.3,.5,.7,.86,1].map(","const o=[...cap,tige([[x,y-min(1.3,h*.27),z,s*1.35]].concat([0,.05,.14,.3,.5,.7,.86,1].map(")
rep("s*(1+.75*exp(-t*9)-.22*t+.06*sin(t*9+ph))]),12,pc,","s*(1+.75*exp(-t*9)-.22*t+.06*sin(t*9+ph))])),12,pc,")
# --- pied des champignons terni au ras du sol
rep("co:t=>.72+.34*sst(0,.3,t)-.3*sst(.8,1,t)})]","co:t=>.3+.76*sst(.12,.5,t)-.3*sst(.82,1,t)})]")

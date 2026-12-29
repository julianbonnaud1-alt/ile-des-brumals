# ===================== fluidité : une vraie qualité économique =====================
def cnt(a): return s.count(a)
# --- interrupteur : les nuanceurs allégés (ECO) servent en qualité économique, sur une puce intégrée en automatique, et quand le jeu a déjà dû s'alléger
rep("function atm(s){Object.assign(s.uniforms,atmU,{uSd:skyU.sd,aN:{value:noiT},aT:uT});","""const ECO={on:false,mats:new Set(),tex:[],tG:{value:null},k:()=>ECO.on?'E':''};
/* l'éco change le programme de chaque matière : le même objet garde ses deux versions, prêtes à resservir */
function ecoSet(on){if(ECO.on===on)return;ECO.on=on;if(on&&!ECO.tG.value)ECO.tG.value=celT();const g=ren.getContext(),fa=ren.capabilities.getMaxAnisotropy(),S=new Set();scene.traverse(o=>{for(const m of[].concat(o.material||[]))S.add(m)});for(const m of[...S,nmat,tmatA,toon,skin,herM,hairM])if(m.isMeshStandardMaterial||m.isMeshLambertMaterial)m.needsUpdate=true;for(const m of[water.material,SKY.cm,...FX.ecoM])if(m){m.defines={...m.defines};if(on)m.defines.ECO=1;else delete m.defines.ECO;m.needsUpdate=true}
 /* lecture plus simple des textures vues en biais */for(const[t,a]of[[noiT,8],[detT,4],[FEU,4],[cauT,4]]){t.anisotropy=on?1:a;const q=ren.properties.get(t);if(q.__webglTexture&&fa>1){const ty=t.isDataArrayTexture?g.TEXTURE_2D_ARRAY:g.TEXTURE_2D,x=ren.extensions.get('EXT_texture_filter_anisotropic');ren.state.bindTexture(ty,q.__webglTexture);if(x)g.texParameterf(ty,x.TEXTURE_MAX_ANISOTROPY_EXT,min(t.anisotropy,fa));if(t===noiT)g.texParameteri(ty,g.TEXTURE_MIN_FILTER,on?g.LINEAR_MIPMAP_NEAREST:g.LINEAR_MIPMAP_LINEAR);ren.state.unbindTexture()}}}
/* blocs de roche précalculés pour l'éco : r = distance au joint, g b a = tirage de chaque bloc. Motif de 8 blocs, sans couture */
const celT=()=>{const Z=512,K=8,d=new Uint8Array(Z*Z*4),fr=v=>v-floor(v),pt=[];for(let y=0;y<K;y++)for(let x=0;x<K;x++){const h=q=>fr(sin(x*127.1+y*311.7+q*74.7)*43758.5453);pt.push([.12+.76*h(1),.12+.76*h(2),h(3)*255,h(1)*255,h(2)*255])}
 for(let j=0,o=0;j<Z;j++)for(let i=0;i<Z;i++,o+=4){const X=(i+.5)/Z*K,Y=(j+.5)/Z*K,cx=floor(X),cy_=floor(Y);let a=99,b=99,q=null;for(let v=-1;v<2;v++)for(let u=-1;u<2;u++){const p=pt[((cy_+v+K)%K)*K+(cx+u+K)%K],dx=cx+u+p[0]-X,dy=cy_+v+p[1]-Y,l=dx*dx+dy*dy;if(l<a){b=a;a=l;q=p}else if(l<b)b=l}d[o]=min(255,(sqrt(b)-sqrt(a))*1020);d[o+1]=q[2];d[o+2]=q[3];d[o+3]=q[4]}
 const t=new THREE.DataTexture(d,Z,Z);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.needsUpdate=true;return t};
function atm(s){Object.assign(s.uniforms,atmU,{uSd:skyU.sd,aN:{value:noiT},aT:uT,uJ:treJ,tG:ECO.tG});""")
rep(" s.fragmentShader='varying vec3 vAW;uniform vec3 uSd,uSc,uSe;"," s.fragmentShader=(ECO.on?'#define ECO 1\\n':'')+'varying vec3 vAW;uniform vec3 uSd,uSc,uSe;uniform float uJ;")
for a in ["'pbr'+K","'flora'+fl","'nat'+(tree","'omb'+(tree","'ani'+(o.map"]:
    rep("customProgramCacheKey=()=>"+a,"customProgramCacheKey=()=>ECO.k()+"+a)
rep("detV(s);atm(s)};\n/* herbe par secteur","detV(s);atm(s)};tmat.customProgramCacheKey=()=>ECO.k()+'sol';\n/* herbe par secteur")
rep("detV(s);atm(s)};\n for(let tk=0;","detV(s);atm(s)};m.customProgramCacheKey=()=>ECO.k()+'loin';\n for(let tk=0;")
# --- matière : une seule lecture, tirée au sort entre les faces ; le lissage temporel fond le grain
rep("vec4 dTap(int i,float l,","""#ifdef ECO
vec4 det(vec3 P,vec3 Nn,float l,float f,out vec3 dl){vec3 p=P*f,gx=dFdx(p),gy=dFdy(p),n=Nn*Nn;n*=n*n;float r=fract(52.9829189*fract(dot(gl_FragCoord.xy+uJ,vec2(.06711056,.00583715))))*(n.x+n.y+n.z),ld=.25*log2(max(dot(gx,gx)*dot(gy,gy),1e-20))+8.8;
 vec2 u,g;vec4 t;if(r<n.y){t=textureLod(tD,vec3(p.xz,l),ld);g=t.xy*2.-1.;dl=vec3(g.x,0.,g.y);}else if(r<n.y+n.x){t=textureLod(tD,vec3(p.zy,l),ld);g=t.xy*2.-1.;dl=vec3(0.,g.y,g.x);}else{t=textureLod(tD,vec3(p.xy,l),ld);g=t.xy*2.-1.;dl=vec3(g.x,g.y,0.);}return t;}
#else
vec4 dTap(int i,float l,""")
rep("d1=mix(d1,d2,w);}dl=d1;return A;}\n","d1=mix(d1,d2,w);}dl=d1;return A;}\n#endif\n")
# --- gradins : blocs lus dans une image au lieu d'être cherchés un par un
rep("void gradin(vec3 P,float H,float am,inout vec3 N,inout vec4 g){float w1=","""#ifdef ECO
uniform sampler2D tG;
void gradin(vec3 P,float H,float am,inout vec3 N,inout vec4 g){float w1=textureLod(aN,P.xz*.0113+H,3.).r;vec3 w3=textureLod(aN,P.xz*.151+P.y*.09,1.6).rgb-.5;float y=(P.y+P.x*.07-P.z*.045)/H+(w1-.5)*2.6+w3.r*.2*min(1.,1.9/H);y+=.3*sin(y*1.93);
 float e=fwidth(y),k=am*(1.-smoothstep(.3,.8,e));if(k<.02)return;float i=floor(y),f=y-i,s=length(N.xz),T=clamp(1.-s/max(N.y,.05)/2.5,.05,.72);vec2 o=N.xz/max(s,1e-3);
 vec4 ce=textureLod(tG,((P.xz+w3.gb*.55)/(H*1.2)+h3_(vec2(i,H)).xy*7.)*.125,0.);vec3 id=ce.gba;float j=ce.r*.25;
 T=clamp(T+(id.y-.5)*.34+w3.g*.28,.03,.88)*(id.x<.2?.2:1.);float m=max(e*1.2,.025),t=smoothstep(m,0.,f-T)*smoothstep(0.,m,f),jo=(1.-smoothstep(.01,.01+max(.055,e*1.5),j))*(1.-.75*t)*smoothstep(-.06,.1,w3.b+id.y*.12);
 float an=(id.z-.5)*1.5,cs=cos(an),sn=sin(an);vec2 or=mat2(cs,sn,-sn,cs)*o;vec3 up=normalize(vec3(o*.16+(id.xy-.5)*.5,1.).xzy),mu=normalize(vec3(or.x,.16+.4*id.y,or.y)),n=normalize(mix(mu,up,t));
 float cr=t*smoothstep(T*.3,T,f)*.5+(1.-t)*(1.-smoothstep(T,mix(T,1.,.6),f))*.5;
 N=normalize(mix(N,n,k*.86));g.x=mix(g.x,t,k);g.y*=1.-k*clamp(cr+jo*.62,0.,.85);g.z*=mix(1.,.74+.52*id.z,k);g.w=max(g.w,jo*k);}
#else
void gradin(vec3 P,float H,float am,inout vec3 N,inout vec4 g){float w1=""")
rep("g.z*=mix(1.,.74+.52*id.z,k);g.w=max(g.w,jo*k);}\n/* pierre :","g.z*=mix(1.,.74+.52*id.z,k);g.w=max(g.w,jo*k);}\n#endif\n/* pierre :")
# --- pierre : deux reliefs au lieu de trois, cinq lectures au lieu de quinze
rep("float pierre(vec3 P,vec3 N,float ly,inout vec3 c,float m,out vec3 d){","""#ifdef ECO
float pierre(vec3 P,vec3 N,float ly,inout vec3 c,float m,out vec3 d){vec3 d1=vec3(0.),d2;float L=distance(vAW,cameraPosition),h;vec4 r=vec4(.5);if(L<90.)r=det(P,N,ly,.34,d1);
 if(L<9.){vec4 q=det(P.zxy+vec3(.7,2.3,1.9),N.zxy,ly,1.35,d2);float f=smoothstep(9.,4.,L);h=r.a*.5+.25+(q.a-.5)*.42*f;r.a+=(q.a-.5)*.3*f;d=(d1*(1.-.25*f)+d2.yzx*.62*f)*1.7;}
 else{vec4 R=det(P+vec3(3.1,1.7,5.3),N,ly,.083,d2);float lo=smoothstep(9.,20.,L);h=r.a*.5+mix(.25,R.a*.5,lo);d=d1*1.7+d2*lo*mix(1.5,2.2,smoothstep(20.,120.,L));}
 vec2 wq=P.xz+P.y*vec2(.71,-.53);float z=texture2D(aN,wq*.083).r,y=texture2D(aN,wq*.47+.4).r;vec3 n=normalize(N+d*.9);float lu=dot(c,vec3(.3,.6,.1));
 c=mix(vec3(lu)*vec3(1.02,1.,.96),c,.3+.85*z)*mix(vec3(1.07,1.,.91),vec3(.965,1.,1.035),smoothstep(.3,.7,y));c*=(.3+1.25*h)*(.72+.56*z);
 vec4 G=texture2D(uGc,solU_(P.xz+(z-.5)*6.));vec3 g=G.rgb*G.rgb;float ve=clamp((g.g-max(g.r*.95,g.b*1.04))*14.,0.,1.)*step(P.x,1800.)*(1.-smoothstep(.2,.4,min(g.r,g.b)));
 float li=smoothstep(.0,.1,y*.62+z*.42-.56+(r.a-.5)*.5)*(.2+.5*ve);c=mix(c,vec3(.33,.34,.29)*(.55+.9*r.a),li*.5);
 float k=m*step(P.x,1800.)*smoothstep(.5,.72,n.y*1.+(z-.5)*.7+(y-.5)*.45+(.5-h)*.4-.2);{vec3 mg=mix(g,g*vec3(.55,.58,.4),ve);mg=mix(vec3(dot(mg,vec3(.3,.6,.1))),mg,mix(1.,.66,ve));c=mix(c,mg*(.45+.95*r.a),k*(.55+.4*smoothstep(.35,.6,r.a+(y-.5)*.8)));}d=mix(d,d*.55,k);return .88-.2*r.a+.08*k;}
#else
float pierre(vec3 P,vec3 N,float ly,inout vec3 c,float m,out vec3 d){""")
rep("d=mix(d,d*.55,k);return .88-.2*r.a+.08*k;}\n`;","d=mix(d,d*.55,k);return .88-.2*r.a+.08*k;}\n#endif\n`;")
# --- rochers posés : gradins de près seulement
rep("c*=.84;if(vWs>.5)gradin(","""c*=.84;
  #ifdef ECO
  if(vWs>.5&&length(vViewPosition)<45.)gradin(vDP+vec3(0.,3.7,0.),1.55,.62*(1.-smoothstep(25.,45.,length(vViewPosition))),Ng,gr);
  #else
  if(vWs>.5)gradin(""")
rep("Ng,gr);\n  #endif\n  ro=pierre(vDP,dN","Ng,gr);\n  #endif\n  #endif\n  ro=pierre(vDP,dN")
# --- parois : le petit gradin s'arrête plus tôt
rep("if(L<130.)gradin(vW,1.9,.95*smoothstep(.02,.5,rk)*(1.-smoothstep(70.,130.,L)),Ng,gr);","""
  #ifdef ECO
  if(L<70.)gradin(vW,1.9,.95*smoothstep(.02,.5,rk)*(1.-smoothstep(35.,70.,L)),Ng,gr);
  #else
  if(L<130.)gradin(vW,1.9,.95*smoothstep(.02,.5,rk)*(1.-smoothstep(70.,130.,L)),Ng,gr);
  #endif
  """)
# --- ombres : trois lectures de près, deux au loin ; reflets du ciel réservés à ce qui brille
rep("#if NUM_DIR_LIGHTS > 0\n {DirectionalLight dL=","""#if NUM_DIR_LIGHTS > 0
 {DirectionalLight dL=""")
rep("if(k0>0.)gSh=getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,1.,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]);","""
 #ifdef ECO
 if(k0>0.){vec2 tx=1./directionalLightShadows[0].shadowMapSize;float ja=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))+directionalLightShadows[0].shadowRadius)*6.2832;gSh=0.;for(int i=0;i<3;i++){float t=ja+float(i)*2.0944;gSh+=texture2DCompare(directionalShadowMap[0],c0.xy+vec2(cos(t),sin(t))*tx*(.6+.7*float(i)),c0.z+directionalLightShadows[0].shadowBias);}gSh/=3.;}
 #else
 if(k0>0.)gSh=getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,1.,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]);
 #endif
 """)
rep("s1=0.;for(int i=0;i<4;i++){float t=ja+float(i)*1.5708;","""s1=0.;
 #ifdef ECO
 for(int i=0;i<2;i++){float t=ja+float(i)*3.1416;s1+=2.*texture2DCompare(directionalShadowMap[1],c1.xy+vec2(cos(t),sin(t))*tx*(.5+.6*float(i)),c1.z-.0012);}
 #else
 for(int i=0;i<4;i++){float t=ja+float(i)*1.5708;""")
rep("*tx*(.35+.35*float(i)),c1.z-.0012);}s1=mix(","*tx*(.35+.35*float(i)),c1.z-.0012);}\n #endif\n s1=mix(")
rep("'if(material.roughness>.74)radiance+=iblIrradiance*.3183;else radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness);'","""`
#ifdef ECO
if(material.roughness>.42)radiance+=iblIrradiance*.3183;else radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness);
#else
if(material.roughness>.74)radiance+=iblIrradiance*.3183;else radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness);
#endif
`""")
# --- eau : relief lu une fois par pas, pas plus longs
rep("for(int i=0;i<18;i++){vec3 p=w+rr*s;if(abs(p.x)>${HF-6}.||abs(p.z)>${HF-6}.)break;float hh=bsp(uNm,p.xz).z;if(hh>p.y+.1){for(int j=0;j<6;j++){float m=(s0+s)*.5;if(bsp(uNm,(w+rr*m).xz).z>w.y+rr.y*m+.1)s=m;else s0=m;}","for(int i=0;i<NPM;i++){vec3 p=w+rr*s;if(abs(p.x)>${HF-6}.||abs(p.z)>${HF-6}.)break;float hh=HREL(p.xz);if(hh>p.y+.1){for(int j=0;j<NDI;j++){float m=(s0+s)*.5;if(HREL((w+rr*m).xz)>w.y+rr.y*m+.1)s=m;else s0=m;}")
rep("break;}s0=s;s*=1.31;}}","break;}s0=s;s*=KPM;}}")
rep("float lz(float d){return uPr.x/(d*2.-1.+uPr.y);}\n","""float lz(float d){return uPr.x/(d*2.-1.+uPr.y);}
#ifdef ECO
#define HREL(q) textureLod(uNm,solU_(q),0.).z
#define NPM 10
#define NDI 3
#define KPM 1.68
#else
#define HREL(q) bsp(uNm,q).z
#define NPM 18
#define NDI 6
#define KPM 1.31
#endif
""")
# --- nuages : pas plus longs, trois lectures de lumière au lieu de cinq
rep("D=max((t1-t0)/34.,.09),F=max(D*.22,.03+t0*.0012)","D=max((t1-t0)/NGP,.09),F=max(D*.22,.03+t0*.0012)*KFI")
rep("for(int i=0;i<104;i++){if(t>t1||T<.015)break;","for(int i=0;i<NNU;i++){if(t>t1||T<.015)break;")
rep("for(int n=0;n<5;n++){lp+=L*st;","for(int n=0;n<NLU;n++){lp+=L*st;")
rep("od+=dn(lp,lh,l+1.7,n<2)*st;st*=1.95;}","od+=dn(lp,lh,l+1.7,n<2)*st;st*=KLU;}")
rep("const cm=M(cu,AIRF+`precision highp sampler3D;","""const cm=M(cu,AIRF+`
#ifdef ECO
#define NGP 26.
#define KFI 1.45
#define NNU 60
#define NLU 3
#define KLU 3.
#else
#define NGP 34.
#define KFI 1.
#define NNU 104
#define NLU 5
#define KLU 1.95
#endif
precision highp sampler3D;""")
# --- lissage temporel : voisinage en croix
rep("vec2 g=vec2(x,y),u=(c+g)/rs;vec3 k=Yc(","""
  #ifdef ECO
  if(x*y!=0)continue;
  #endif
  vec2 g=vec2(x,y),u=(c+g)/rs;vec3 k=Yc(""")
rep("if(x*y!=0||x==y){float z=texture2D(d,u).r;if(z<zm){zm=z;zu=u;}}}","""
  #ifndef ECO
  if(x*y!=0||x==y)
  #endif
  {float z=texture2D(d,u).r;if(z<zm){zm=z;zu=u;}}}
  #ifdef ECO
  m1*=1.8;m2*=1.8;
  #endif
  """)
rep("vec3 G_=vec3(0.);for(int i=0;i<9;i++)G_+=texture2D(g,v+gp*vec2(float(i%3)-1.,float(i/3)-1.)).rgb;c+=G_/9.*sc*sp.z*.3;","""vec3 G_=vec3(0.);
  #ifdef ECO
  for(int i=0;i<4;i++)G_+=texture2D(g,v+gp*(vec2(float(i&1),float(i>>1))*2.-1.)*.66).rgb;c+=G_*.25*sc*sp.z*.3;
  #else
  for(int i=0;i<9;i++)G_+=texture2D(g,v+gp*vec2(float(i%3)-1.,float(i/3)-1.)).rgb;c+=G_/9.*sc*sp.z*.3;
  #endif
  """)
rep("const F={on:true,hf,ao:true,","const F={ecoM:[taaM,out],on:true,hf,ao:true,")
# --- herbe : une touffe hors de l'image ne coûte presque plus rien (toutes qualités)
rep("float tf_=1.;if(t.g>.05&&t.g<.72){","{mat4 vp_=projectionMatrix*viewMatrix;vec4 q_=vp_*vec4(w.x,t.r+.3,w.y,1.);if(t.g<=.05&&t.r>1.||abs(q_.x)>q_.w+3.*projectionMatrix[0][0]||abs(q_.y)>q_.w+3.5*projectionMatrix[1][1]){gl_Position=vec4(2.,2.,2.,1.);return;}}float tf_=1.;if(t.g>.05&&t.g<.72){")
# --- ordre de dessin : ce qui cache d'abord, le sol ensuite, le ciel en dernier et seulement où l'on voit le ciel (toutes qualités)
rep("sky.renderOrder=-1;","sky.renderOrder=9;")
rep("side:THREE.BackSide,depthWrite:false,depthTest:false,uniforms:skyU,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}'","side:THREE.BackSide,depthWrite:false,uniforms:skyU,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_Position.z=gl_Position.w;}'")
rep("const m=new THREE.Mesh(g,tmat);m.receiveShadow=true;m.matrixAutoUpdate=false;","const m=new THREE.Mesh(g,tmat);m.renderOrder=3;m.receiveShadow=true;m.matrixAutoUpdate=false;")
rep("q.matrixAutoUpdate=false;q.receiveShadow=false;scene.add(q);farL.push(q)","q.matrixAutoUpdate=false;q.renderOrder=4;q.receiveShadow=false;scene.add(q);farL.push(q)")
rep("m.matrixAutoUpdate=false;farT.add(m)}","m.matrixAutoUpdate=false;m.renderOrder=5;farT.add(m)}")
# ===================== deuxième volet : réglages, niveaux de détail, ombres, à-coups =====================
# --- niveau de détail arbre par arbre dans les zones proches : avant, toute une zone de 83 m passait en détail complet
rep("im.castShadow=true;im.receiveShadow=NT[t].hp>4;im.computeBoundingSphere();","im.castShadow=true;im.receiveShadow=NT[t].hp>4;im.computeBoundingSphere();im.userData.M=im.instanceMatrix;im.userData.N=l.length;im.userData.L=null;")
rep("n.im.setMatrixAt(n.i,m4);n.im.instanceMatrix.needsUpdate=true;","{const U=n.im.userData,M=U.M||n.im.instanceMatrix;m4.toArray(M.array,n.i*16);M.needsUpdate=true;if(U.L)zSplit(n.im)}")
rep("function lod(px,pz,eco){","""/* une zone proche se partage entre trois maillages : tout près le modèle complet, puis l'allégé, puis le lointain. Les matrices d'origine restent dans U.M */
const zPx=[0,0,8,26];function zSplit(z){const U=z.userData,M=U.M.array,n=U.N,L=U.L,[px,pz,r0,r1]=zPx;let c0=0,c1=0,c2=0;const A=L.a.instanceMatrix.array,B=L.b.instanceMatrix.array,C=L.r.array;for(let i=0;i<n;i++){const o=i*16,D=hypot(M[o+12]-px,M[o+14]-pz);let T,k;if(D<r0){T=A;k=c0++*16}else if(D<r1||!L.f){T=B;k=c1++*16}else{T=C;k=c2++*16}for(let e=0;e<16;e++)T[k+e]=M[o+e]}
 L.a.count=c0;L.a.visible=c0>0;L.b.count=c1;L.b.visible=c1>0;z.count=c2;z.visible=c2>0;if(c0)L.a.instanceMatrix.needsUpdate=true;if(c1)L.b.instanceMatrix.needsUpdate=true;if(c2)L.r.needsUpdate=true}
function zOff(z){const U=z.userData,L=U.L;if(!L)return;U.L=null;U.L_=L;L.a.visible=L.b.visible=false;z.instanceMatrix=U.M;z.count=U.N}
function zOn(z,hi,lo,f){const U=z.userData;let L=U.L;if(!L){L=U.L_;if(!L){const mk=()=>{const m=new THREE.InstancedMesh(hi,z.material,U.N);m.boundingSphere=z.boundingSphere;m.receiveShadow=z.receiveShadow;m.matrixAutoUpdate=false;m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);z.parent.add(m);return m};L=U.L_={a:mk(),b:mk(),r:new THREE.InstancedBufferAttribute(new Float32Array(U.N*16),16)};L.r.setUsage(THREE.DynamicDrawUsage)}U.L=L;z.instanceMatrix=L.r}L.a.geometry=hi;L.b.geometry=lo;L.f=f!==lo;if(L.f)z.geometry=f;zSplit(z)}
function lod(px,pz,eco){const lt=ECO.on,rh=FX.lv>1?eco?16:26:8,rl=eco?26:60;zPx[0]=px;zPx[1]=pz;zPx[2]=rh;zPx[3]=rl;""")
rep("if(!z.visible){U.sm.visible=false;continue}const g=D<(FX.lv>1?eco?16:26:6)?U.hi:D<(eco?26:60)?U.lo:D<165?U.f1:U.f2;if(z.geometry!==g)z.geometry=g;U.sm.visible=D<70}}","""if(!z.visible){U.sm.visible=false;zOff(z);continue}U.sm.visible=D<70;
  const f1=lt?U.e1??=lowG(U.lo,9):U.f1,f2=lt?U.e2??=lowG(U.lo,5):U.f2;if(lt!==!!U.sl&&!U.tr){U.sl=lt;U.s0??=U.sm.geometry;U.sm.geometry=lt?f1:U.s0}
  if(D<max(rl,r0)&&U.N>1&&(D<rh&&U.hi!==U.lo||U.lo!==f1)){zOn(z,U.hi,U.lo,f1);continue}zOff(z);const g=D<rh?U.hi:D<rl?U.lo:D<(lt?100:165)?f1:f2;if(z.geometry!==g)z.geometry=g}}""")
# --- réglages
rep("let qPC=0,q_=1,","""/* puce graphique intégrée au processeur : le mode automatique part tout de suite sur la version légère */
const GPUN=(()=>{try{const g=ren.getContext(),x=g.getExtension('WEBGL_debug_renderer_info');return x?String(g.getParameter(x.UNMASKED_RENDERER_WEBGL)):''}catch(e){return''}})(),GPUF=/Intel(?!.*\\bArc\\b)|Microsoft Basic|SwiftShader|llvmpipe|Radeon\\(TM\\) (R[2-7] )?Graphics|Vega [3-8]\\b/i.test(GPUN);
let qf=0,eqI=false,mou=0;/* qf : définition imposée par le test de fluidité */
let qPC=0,q_=1,""")
rep("const dprM=()=>min(devicePixelRatio||1,qm===1||touch?2:1.5)*(touch&&qm===2?.8:1);","const dprM=()=>qm===2&&!touch?min(devicePixelRatio||1,1,max(.5,1600/innerWidth)):min(devicePixelRatio||1,qm===1||touch?2:1.5)*(touch&&qm===2?.8:1);")
rep("if(qm===2)q_=touch?clamp(q_,.5,1):.6;","if(qm===2){if(!touch&&!eqI){eqI=true;q_=.68;qcap=1}q_=touch?clamp(q_,.5,1):clamp(q_,.5,.8)}else eqI=false;ecoSet(qm===2||qm===0&&(GPUF||eG>1));")
rep("FX.size(W*q_,H*q_,W,H);","FX.size(W*(qf||q_),H*(qf||q_),W,H);{const e=ECO.on?125:180,c=sun2.shadow.camera;if(c.right!==e){c.left=c.bottom=-e;c.right=c.top=e;c.updateProjectionMatrix();FX.loin()}}")
rep("slow=0;if(eG<3)eG++;else lvD++;q_=max(q_,.65);setQ()","slow=0;if(eG<3)eG++;else lvD++;q_=max(q_,qm===2&&!touch?.56:.65);setQ()")
rep("if(qm!==0)return;if(fps<56&&q_>.4)","""if(qm===2){/* sur ordinateur aussi, l'économique s'adapte ; deux secondes lentes de suite avant de bouger */if(fps<52&&q_>.5){if(++mou>1){mou=0;qcap=max(.5,q_-.02);q_=max(.5,q_-(fps<36?.1:.05));good=0;setQ()}}else if(q_<=.5)lower();else{mou=0;if(fps>58&&++good>10&&q_+.04<min(.8,qcap)){q_+=.04;good=0;setQ()}}return}
 if(qm!==0)return;if(fps<56&&q_>.4)""")
# --- ombre lointaine : moins large, plus légère et bien plus rare en éco ; refaite d'un coup, elle donnait un à-coup toutes les deux secondes
rep("-b.radius<190){m.visible=true;sh.push(m)}","-b.radius<(ECO.on?130:190)){if(ECO.on&&!z.userData.tr&&z.userData.e2){gs.push([m,m.geometry]);m.geometry=z.userData.e2}if(!m.visible){m.visible=true;sh.push(m)}}")
rep("m=z.userData.sm;if(!m.visible&&z.userData.far>200&&","m=z.userData.sm;if(z.userData.far>200&&")
rep("const on=[],off=[];const sh=[],px=P.x,pz=P.z;","const on=[],off=[],gs=[];const sh=[],px=P.x,pz=P.z;")
rep("return()=>{for(const m of sh)m.visible=false;","return()=>{for(const m of sh)m.visible=false;for(const[m,g]of gs)m.geometry=g;")
rep("(f2p.distanceToSquared(T)>200||f2d.distanceToSquared(ld)>1e-4||n-f2t>5000)","(f2p.distanceToSquared(T)>(ECO.on?700:400)||f2d.distanceToSquared(ld)>(ECO.on?1.2e-3:3e-4)||n-f2t>(ECO.on?15000:8000))")
rep("reset(){rst=1},size(","reset(){rst=1},loin(){f2p.set(1e9,0,0)},size(")
# --- test de fluidité : chaque essai agit vraiment, dans toutes les qualités ; temps de la carte graphique et charge ajoutés au résumé
rep("function bnSet(i){const B_=BNC;q_=i===4?B_.q*.5:B_.q;setQ();","function bnSet(i){const B_=BNC;q_=B_.q;qf=i===4?B_.q*.5:0;setQ();")
rep("if(i===3)FX.lv=min(FX.lv,1);","if(i===3)FX.lv=FX.lv>1?1:0;")
rep("BNC=null;B_.e.remove();q_=B_.q;","BNC=null;B_.e.remove();q_=B_.q;qf=0;")
# --- portraits : gardés d'une partie à l'autre, et relus sans bloquer l'image. Avant, chacun figeait le jeu un instant, toutes les 0,9 s pendant les premières minutes
a=s.index(" {const l=Object.keys(SP);let t0=0;const f=()=>{if(!l.length)return;");b=s.index("\n",a)
s=s[:a]+""" {let l=Object.keys(SP),bd=null;const ver=[1,l.length,document.lastModified].join('|'),fix=(k,v)=>Object.defineProperty(IC,k,{value:v,writable:true,configurable:true,enumerable:true}),lz=k=>!!Object.getOwnPropertyDescriptor(IC,k)?.get;
 /* lecture différée : la carte graphique remplit un tampon, on ne le lit qu'une fois prêt */const g=r.getContext(),pb=g.createBuffer(),Z=112,px=new Uint8Array(Z*Z*4),c2=document.createElement('canvas');c2.width=c2.height=Z;const x2=c2.getContext('2d',{willReadFrequently:true});
 const doux=(k,fin)=>{const v0=r.domElement.toDataURL;r.domElement.toDataURL=()=>'';try{shot(model(k,0,1),.55,.15)}finally{delete r.domElement.toDataURL}if(r.domElement.width!==Z)return fin(null);g.bindBuffer(g.PIXEL_PACK_BUFFER,pb);g.bufferData(g.PIXEL_PACK_BUFFER,px.length,g.STREAM_READ);g.readPixels(0,0,Z,Z,g.RGBA,g.UNSIGNED_BYTE,0);g.bindBuffer(g.PIXEL_PACK_BUFFER,null);const sy=g.fenceSync(g.SYNC_GPU_COMMANDS_COMPLETE,0);g.flush();let n=0;const w=()=>{const q=g.clientWaitSync(sy,0,0);if(q===g.TIMEOUT_EXPIRED&&++n<60)return void setTimeout(w,30);g.deleteSync(sy);if(q!==g.ALREADY_SIGNALED&&q!==g.CONDITION_SATISFIED)return fin(null);g.bindBuffer(g.PIXEL_PACK_BUFFER,pb);g.getBufferSubData(g.PIXEL_PACK_BUFFER,0,px);g.bindBuffer(g.PIXEL_PACK_BUFFER,null);const D=x2.createImageData(Z,Z),d=D.data;for(let y=0;y<Z;y++)for(let x=0;x<Z;x++){const i=(y*Z+x)*4,j=((Z-1-y)*Z+x)*4,a=px[i+3],f=a?255/a:0;d[j]=px[i]*f;d[j+1]=px[i+1]*f;d[j+2]=px[i+2]*f;d[j+3]=a}x2.putImageData(D,0,0);fin(c2.toDataURL())};setTimeout(w,40)};
 const f=()=>{while(l.length&&!lz(l[0]))l.shift();if(!l.length)return;const k=l[0],T=playing?ECO.on?1600:900:50;if(ready(k,0)){l.shift();doux(k,v=>{if(v&&lz(k)){fix(k,v);try{bd?.transaction('p','readwrite').objectStore('p').put(v,k)}catch(e){}}trimC();setTimeout(f,T)});return}want(k,0,1);setTimeout(f,T)};
 const go=()=>setTimeout(f,2500);try{const q=indexedDB.open('brumals-portraits',1);q.onupgradeneeded=()=>q.result.createObjectStore('p');q.onerror=go;q.onsuccess=()=>{const b=q.result,t=b.transaction('p','readwrite').objectStore('p'),v=t.get('v');v.onerror=()=>go();v.onsuccess=()=>{if(v.result!==ver){t.clear();t.put(ver,'v');bd=b;return go()}const A=t.getAll(),K=t.getAllKeys();K.onerror=()=>go();K.onsuccess=()=>{K.result.forEach((k,i)=>{if(k!=='v'&&k in SP&&lz(k)&&A.result[i])fix(k,A.result[i])});bd=b;go()}}}}catch(e){go()}}"""+s[b:]
# --- préparation des modèles : petite part par image en éco quand on se déplace
rep("prep(playing?touch?3:4:7);","prep(playing?ECO.on&&P.moving&&!menu?1.6:touch?3:4:7);")
# --- temps de la carte graphique, mesuré quand le navigateur le permet
rep("function bnStart(){if(BNC)return;","""const gQ={x:null,q:[],n:0};function gpuA(){const g=ren.getContext();gQ.x??=g.getExtension('EXT_disjoint_timer_query_webgl2')||0;if(!gQ.x||gQ.q.length>5)return null;const q=g.createQuery();g.beginQuery(gQ.x.TIME_ELAPSED_EXT,q);return q}
function gpuB(q){const g=ren.getContext();if(q){g.endQuery(gQ.x.TIME_ELAPSED_EXT);gQ.q.push([q,BNC?.i])}while(gQ.q.length&&g.getQueryParameter(gQ.q[0][0],g.QUERY_RESULT_AVAILABLE)){const[o,i]=gQ.q.shift(),v=g.getQueryParameter(o,g.QUERY_RESULT)/1e6;g.deleteQuery(o);if(BNC&&i===BNC.i&&BNC.t>1&&!g.getParameter(gQ.x.GPU_DISJOINT_EXT))BNC.g.push(v)}}
function bnStart(){if(BNC)return;""")
rep("B_.f=[];B_.j=[];","B_.f=[];B_.j=[];B_.g=[];")
rep("h:f.filter(v=>v>50).length});","h:f.filter(v=>v>50).length,g:B_.g.length?bnQ(B_.g.sort((a,b)=>a-b),.5).toFixed(1):'?',tr:round(ren.info.render.frame?bnT[0]/1e3:0),dr:bnT[1]});")
rep("updAmb(min(raw,.05));FX.render();if(BNC)bnTick(raw,performance.now()-j)}","updAmb(min(raw,.05));if(!BNC)FX.render();else{const q=gpuA(),I=ren.info;I.autoReset=false;I.reset();FX.render();bnT[0]=I.render.triangles;bnT[1]=I.render.calls;I.autoReset=true;gpuB(q);bnTick(raw,performance.now()-j)}}")
rep("let BNC=null,bnR='';","let BNC=null,bnR='';const bnT=[0,0];")
rep(", allègement ${eG}\\nLieu",", allègement ${eG}${ECO.on?', version légère':''}\\nLieu")
rep("calcul ${r.js} ms (max ${r.jx})`","calcul ${r.js} ms (max ${r.jx}), carte graphique ${r.g} ms, ${r.tr} k triangles, ${r.dr} dessins`")
rep("définition ${round(B_.q*100)} %","définition ${round(B_.q*100)} %")
# --- grands arbres : gardent leur modèle complet un peu plus loin (lianes, tronc arrondi)
rep("const zPx=[0,0,8,26];function zSplit(z){const U=z.userData,M=U.M.array,n=U.N,L=U.L,[px,pz,r0,r1]=zPx;","const zPx=[0,0,8,26],zR=U=>{if(!U.tr)return 0;const h=U.h_??=(U.hi.boundingBox||(U.hi.computeBoundingBox(),U.hi.boundingBox)).max.y;return ECO.on?clamp(h*4.5,12,30):clamp(h*9,26,48)};function zSplit(z){const U=z.userData,M=U.M.array,n=U.N,L=U.L,[px,pz,r_,r1]=zPx,r0=max(r_,zR(U));")
rep("if(D<max(rl,r0)&&U.N>1&&(D<rh&&U.hi!==U.lo||U.lo!==f1)){zOn(z,U.hi,U.lo,f1);continue}zOff(z);const g=D<rh?U.hi:","const r0=max(rh,zR(U));if(D<max(rl,r0)&&U.N>1&&(D<r0&&U.hi!==U.lo||U.lo!==f1)){zOn(z,U.hi,U.lo,f1);continue}zOff(z);const g=D<r0?U.hi:")
rep("[[noiT,8],[detT,4],[FEU,4],[cauT,4]]){t.anisotropy=on?1:a;","[[noiT,8,1],[detT,4,2],[FEU,4,1],[cauT,4,1]]){t.anisotropy=on?e:a;if(t===noiT)t.minFilter=on?THREE.LinearMipmapNearestFilter:THREE.LinearMipmapLinearFilter;")
rep("for(const[t,a]of[[noiT,8,1]","for(const[t,a,e]of[[noiT,8,1]")
# --- entrées de grottes : seize rochers détaillés d'un bloc, allégés dès qu'on s'éloigne
rep("w.customDepthMaterial=ombN;scene.add(w)}const m=mesh(","w.customDepthMaterial=ombN;scene.add(w);GRE_.push([w,g,x,z])}const m=mesh(")
rep("const mouth=(c,x,y,z,ry,out)=>{","const GRE_=[],mouth=(c,x,y,z,ry,out)=>{")
rep("chunks.forEach(([m,x,z],i)=>{m.visible=","for(const[w,g,x,z]of GRE_){const D=hypot(x-px,z-pz);w.visible=D<VD+30;const q=D<(eco?14:40)?g:D<(eco?60:140)?lowG(g,34):lowG(g,18);if(w.visible&&w.geometry!==q)w.geometry=q}chunks.forEach(([m,x,z],i)=>{m.visible=")
# formes allégées préparées d'avance : rien à calculer en marchant
rep("GRE_.push([w,g,x,z])","lowG(g,34);lowG(g,18);GRE_.push([w,g,x,z])")
rep("if(on&&!ECO.tG.value)ECO.tG.value=celT();","if(on&&!ECO.tG.value){ECO.tG.value=celT();for(const z of zoneMs){const U=z.userData;U.e1??=lowG(U.lo,9);U.e2??=lowG(U.lo,5)}}")
# --- lampes : une lampe éteinte ou trop loin ne coûte plus rien (toutes qualités, même image)
rep("const SUNF=THREE.ShaderChunk.lights_fragment_begin.replace(","const SUNF=THREE.ShaderChunk.lights_fragment_begin.replace('RE_Direct( directLight, geometryPosition','if(directLight.visible)RE_Direct( directLight, geometryPosition').replace(")
# --- sol en éco : sur le plat, pas de recherche de pierre ; détails posés au sol jusqu'à 30 m ; scintillement réservé au sable et à la neige
rep("vec2 wq=vW.xz+vW.y*vec2(.62,-.47);vec4 a_=texture2D(nT,wq*.19),b_=texture2D(nT,wq*.031);vec2 nw=texture2D(uNm,solU_(vW.xz+(a_.gb-.5)*3.+(b_.gb-.5)*6.)).xy;float rk=smoothstep(.15,.25,1.-1./sqrt(1.+dot(nw,nw))+(b_.r-.5)*.13+(a_.r-.5)*.12),fl=1.-rk;","""vec4 a_=vec4(.5),b_=vec4(.5);float rk=0.;
 #ifdef ECO
 if(!ile||N.y<.988){float lo_=log2(max(length(vViewPosition)*.1,1.));vec2 wq=vW.xz+vW.y*vec2(.62,-.47);a_=textureLod(nT,wq*.19,lo_);b_=textureLod(nT,wq*.031,max(lo_-2.6,0.));vec2 nw=textureLod(uNm,solU_(vW.xz+(a_.gb-.5)*3.+(b_.gb-.5)*6.),0.).xy;rk=smoothstep(.15,.25,1.-1./sqrt(1.+dot(nw,nw))+(b_.r-.5)*.13+(a_.r-.5)*.12);}
 #else
 vec2 wq=vW.xz+vW.y*vec2(.62,-.47);a_=texture2D(nT,wq*.19);b_=texture2D(nT,wq*.031);vec2 nw=texture2D(uNm,solU_(vW.xz+(a_.gb-.5)*3.+(b_.gb-.5)*6.)).xy;rk=smoothstep(.15,.25,1.-1./sqrt(1.+dot(nw,nw))+(b_.r-.5)*.13+(a_.r-.5)*.12);
 #endif
 float fl=1.-rk;""")
rep("{float wa=dot(diffuseColor.rgb,vec3(.33));vec3 vd=","{float wa=dot(diffuseColor.rgb,vec3(.33));if(wa>.42&&fl>0.){vec3 vd=")
rep("*1.4*fl;}\n {/* saisons","*1.4*fl;}}\n {/* saisons")
rep("nn=1.-smoothstep(14.,46.,vd);","""
#ifdef ECO
 nn=1.-smoothstep(9.,30.,vd);
#else
 nn=1.-smoothstep(14.,46.,vd);
#endif
""")
rep("float cv=0.;vec3 cc=lc;for(int i=0;i<2;i++){","float cv=0.;vec3 cc=lc;if(lt*.85+pw*.05>.004)for(int i=0;i<2;i++){")

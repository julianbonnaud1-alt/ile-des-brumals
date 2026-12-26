/* sol commun : relief adouci (r, g pente, b hauteur, a creux), couleur du sol (a : densité d'herbe) et couleur de la roche, lus par le terrain, les rochers et l'eau */
const solU={uNm:{value:null},uGc:{value:null},uRc:{value:null}};
/* projection selon les deux faces dominantes : aucune forme du jeu n'a besoin de coordonnées de texture */
const BSP=`uniform sampler2D uNm;uniform sampler2D uGc,uRc;
/* lecture adoucie sur seize points : ni facettes ni arêtes entre les mailles du terrain */
vec4 bsp(sampler2D t,vec2 w){vec2 p=(w+${HF}.)/${CS}.,c=floor(p),f=p-c,q=1.-f,w0=q*q*q/6.,w1=(4.-6.*f*f+3.*f*f*f)/6.,w2=(4.-6.*q*q+3.*q*q*q)/6.,w3=f*f*f/6.,a=w0+w1,b=w2+w3;vec2 u=(c-.5+w1/a)/${W1}.,v=(c+1.5+w3/b)/${W1}.;return (texture2D(t,u)*a.x+texture2D(t,vec2(v.x,u.y))*b.x)*a.y+(texture2D(t,vec2(u.x,v.y))*a.x+texture2D(t,v)*b.x)*b.y;}
vec2 solU_(vec2 w){return (w+${HF+CS/2}.)/${W1*CS}.;}
`;
const DETF=BSP+`uniform highp sampler2DArray tD;uniform mat3 normalMatrix;varying vec3 vDP,vDN;varying float vWs;
vec4 dTap(int i,float l,vec3 p,vec3 gx,vec3 gy,out vec3 dl){vec2 u,a,b;if(i==0){u=p.zy;a=gx.zy;b=gy.zy;}else if(i==1){u=p.xz;a=gx.xz;b=gy.xz;}else{u=p.xy;a=gx.xy;b=gy.xy;}vec4 t=textureGrad(tD,vec3(u,l),a,b);vec2 g=t.xy*2.-1.;dl=i==0?vec3(0.,g.y,g.x):i==1?vec3(g.x,0.,g.y):vec3(g.x,g.y,0.);return t;}
vec4 det(vec3 P,vec3 Nn,float l,float f,out vec3 dl){vec3 p=P*f,gx=dFdx(p),gy=dFdy(p),n=abs(Nn);int a=n.x>n.y?(n.x>n.z?0:2):(n.y>n.z?1:2);float m1=a==0?n.x:a==1?n.y:n.z;vec3 q=n;if(a==0)q.x=-1.;else if(a==1)q.y=-1.;else q.z=-1.;int b=q.x>q.y?(q.x>q.z?0:2):(q.y>q.z?1:2);float m2=max(q.x,max(q.y,q.z)),w=pow(m2/m1,5.);w=w/(1.+w);
 vec3 d1,d2=vec3(0.);vec4 A=dTap(a,l,p,gx,gy,d1);if(w>.04){vec4 B=dTap(b,l,p,gx,gy,d2);A=mix(A,B,w);d1=mix(d1,d2,w);}dl=d1;return A;}
/* pierre : grandes cassures et grain, teintes mêlées, coulures sombres, lichens, et la couleur du sol voisin posée sur ce qui regarde le ciel.
   P, N dans le repère du monde ; ly la couche ; c la teinte ; m la part de mousse ; d reçoit la pente ; rend la rugosité */
float pierre(vec3 P,vec3 N,float ly,inout vec3 c,float m,out vec3 d){vec3 d1,d2,a=abs(N);a*=a;a/=a.x+a.y+a.z;vec4 r=det(P,N,ly,.34,d1),R=det(P+vec3(3.1,1.7,5.3),N,ly,.083,d2);float L=distance(vAW,cameraPosition),lo=smoothstep(3.,16.,L);R=mix(vec4(.5),R,.35+.65*lo);d2*=lo;float h=r.a*.5+R.a*.5;
 float z=texture2D(aN,P.zy*.083).r*a.x+texture2D(aN,P.xz*.083).r*a.y+texture2D(aN,P.xy*.083).r*a.z,y=texture2D(aN,P.zy*.47+.4).r*a.x+texture2D(aN,P.xz*.47+.4).r*a.y+texture2D(aN,P.xy*.47+.4).r*a.z;
 d=d1*1.7+d2*mix(1.5,2.2,smoothstep(20.,120.,L));vec3 n=normalize(N+d*.9);float lu=dot(c,vec3(.3,.6,.1));
 c=mix(vec3(lu)*vec3(1.02,1.,.96),c,.45+z)*mix(vec3(1.1,1.,.87),vec3(.93,1.,1.07),smoothstep(.35,.65,y));c*=(.3+1.25*h)*(.72+.56*z);
 float co=(texture2D(aN,vec2(P.z*.17,P.y*.013+.3)).r*a.x+texture2D(aN,vec2(P.x*.17,P.y*.013+.7)).r*a.z)/(a.x+a.z+.01);c*=1.-.45*smoothstep(.48,.72,co)*(1.-a.y);
 vec4 G=texture2D(uGc,solU_(P.xz+(z-.5)*6.));vec3 g=G.rgb*G.rgb;float ve=clamp((g.g-max(g.r*.95,g.b*1.04))*14.,0.,1.)*step(P.x,1800.)*(1.-smoothstep(.2,.4,min(g.r,g.b)));
 float gr=(r.a-.5)*.34+(r.b-.5)*.2,li=smoothstep(.0,.1,y*.62+z*.42-.56+gr)*(.2+.5*ve);c=mix(c,vec3(.33,.34,.29)*(.55+.9*r.a),li*.5);float oc=smoothstep(.0,.09,y*.7+(1.-z)*.32-.6+gr)*ve*smoothstep(-.2,.5,n.y);c=mix(c,vec3(.3,.19,.05)*(.55+.9*r.a),oc*.42);
 float k=m*step(P.x,1800.)*smoothstep(.5,.72,n.y*1.+(z-.5)*.7+(y-.5)*.45+(.5-h)*.4-.2);c=mix(c,mix(g,g*vec3(.55,.62,.4),ve)*(.6+.8*r.a),k*.92);d=mix(d,d*.55,k);return .88-.2*r.a+.08*k;}
`;
/* matériau physique commun. K : 0 objets et bâtiments, 1 nature, 2 créatures, 3 héros. Hors du décor naturel, la matière se lit dans la couleur : bois, or, acier, pierre, cristal, feuille… */
const DETM=`{vec3 k=diffuseColor.rgb;float mx=max(k.r,max(k.g,k.b)),mn=min(k.r,min(k.g,k.b)),sa=(mx-mn)/(mx+1e-4),ly=1.,fq=.5,ro=.84,me=0.,na=1.;
 bool wd=sa>.42&&k.r>k.g*1.05&&k.g>k.b*1.02&&mx<.5,gr=k.g>max(k.r,k.b)*1.04;vec3 dN=normalize(vDN),dl=vec3(0.);
 #if KND==1
 float id=floor(vMapUv.x+.02);
 if(isC>.5){float fc=1.-smoothstep(4.,16.,length(vViewPosition));roughnessFactor=mix(.72,.5+.2*(1.-lf.r),fc);metalnessFactor=0.;}
 else if(id>3.5){vec3 c=k;ro=pierre(vDP,dN,1.,c,fract(vMapUv.x+.02)*2.,dl);float ao=vMapUv.y;c*=ao;diffuseColor.rgb=c;normal=normalize(normal+(vWs>.5?(viewMatrix*vec4(dl,0.)).xyz:normalMatrix*dl));roughnessFactor=ro;metalnessFactor=0.;}
 else{if(id>2.5){ly=8.;fq=1.15;ro=.88;na=1.1;}
 else{na=1.;fq=.42;if(wd){ly=4.;fq=.7;ro=.8;}else if(gr){ly=3.;fq=1.3;ro=.6;na=.4;}else if(k.b>k.r*1.12&&sa>.18&&mx>.42){ly=3.;fq=.3;ro=.16;na=.22;}else if(mn>.62){ly=3.;fq=.5;ro=.5;na=.8;}else if(sa>.5){ly=3.;fq=1.2;ro=.52;na=.4;}}
 #else
 {
 #if KND==0
 ly=7.;na=.35;ro=.7;fq=.9;
 if(wd){ly=4.;fq=.62;ro=.66;na=1.;}else if(sa>.7&&k.r>k.g&&k.g>k.b*2.2&&mx>.5&&mx<.86&&k.g>k.r*.52&&k.g<k.r*.86){ly=6.;ro=.24;me=1.;na=.5;}else if(sa>.7&&mx>.86&&k.r>k.b*2.4&&k.g>k.b*1.3){totalEmissiveRadiance+=k*1.5;na=.1;}else if(sa<.45&&k.b>k.r*1.08&&mx<.78){ly=6.;ro=.3;me=.92;na=.6;}else if(sa<.4&&mx<.6){ly=1.;fq=.55;ro=.8;na=.8;}else if(gr){ro=.6;ly=5.;}
 #elif KND==2
 ly=5.;fq=1.5;ro=.62;na=.62;if(mx<.013){ro=.09;na=0.;}else if(mn>.9){ro=.2;na=0.;}else if(sa<.3&&k.b>k.r*1.03&&mx<.6){ly=1.;ro=.5;fq=1.2;}
 #elif KND==4
 ly=5.;fq=2.1;ro=.58;na=.75;
 #else
 ly=7.;fq=1.9;ro=.72;na=.6;if(sa>.7&&k.r>k.g&&k.g>k.b*2.&&mx>.6&&k.g>k.r*.52&&k.g<k.r*.86){ly=6.;ro=.26;me=1.;fq=2.;}else if(wd&&mx<.2){ly=1.;fq=2.4;ro=.5;na=.45;}else if(mx<.016){ro=.1;na=0.;}else if(k.r>.7&&sa>.3&&sa<.75){na=.12;ro=.5;}
 #endif
 #endif
 #ifndef USE_ENVMAP
 me=0.;
 #endif
 vec4 t=det(ly>7.5?vDP*vec3(1.,.52,1.):vDP,dN,ly,fq,dl);vec3 dv=vWs>.5?(viewMatrix*vec4(dl,0.)).xyz:(normalMatrix*dl)/max(length(normalMatrix*dN),1e-4);normal=normalize(normal+dv*na*1.5);
 diffuseColor.rgb*=mix(1.,.42+1.16*t.a,na*.8);roughnessFactor=clamp(ro+(t.b-.5)*.55*max(na,.3),.05,1.);metalnessFactor=me;
 #if KND==1
 if(id>2.5){/* mousse au pied des troncs, surtout sur la face nord */float q=texture2D(aN,vDP.xy*.31+vDP.zz*.23).r;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.045,.066,.018)*(.5+t.a),smoothstep(.55,.95,q*.55+1.15*(1.-vMapUv.y)+.12*dN.z)*.8*step(vDP.x,1800.)*step(k.b,.3));}
 diffuseColor.rgb*=vMapUv.y;
 #endif
 }
 {vec3 wn=inverseTransformDirection(normal,viewMatrix);float wt=uWt*smoothstep(-.2,.7,wn.y);diffuseColor.rgb*=1.-.35*wt*(1.-metalnessFactor);roughnessFactor=mix(roughnessFactor,.16,wt*.75);}
 }`;
const detV=s=>{s.uniforms.tD={value:detT};Object.assign(s.uniforms,solU);s.vertexShader='varying vec3 vDP,vDN;varying float vWs;\n'+s.vertexShader.replace('#include <fog_vertex>','{\n#ifdef USE_INSTANCING\nvDP=(instanceMatrix*vec4(position,1.)).xyz;vDN=mat3(instanceMatrix)*normal;vWs=1.;\n#else\nvDP=position;vDN=normal;vWs=0.;\n#endif\n}\n#include <fog_vertex>');s.fragmentShader=DETF+s.fragmentShader};
const pbr=(K,o={},f)=>{const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.8,metalness:0,...o});m.defines={...m.defines,KND:K};m.onBeforeCompile=s=>{f?.(s);detV(s);s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_maps>',DETM);if(K>1)s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight+=reflectedLight.indirectDiffuse*.7;\n#include <opaque_fragment>');atm(s)};m.customProgramCacheKey=()=>'pbr'+K+(f?'f':'');return m};

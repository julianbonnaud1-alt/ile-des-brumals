const TERF=` {/* deux matières par pixel : le sol (herbe, terre et gravier, sable ou neige) et la pierre, qui perce quand la pente se raidit */
 vec3 k=diffuseColor.rgb;float mx=max(k.r,max(k.g,k.b)),mn=min(k.r,min(k.g,k.b)),L=length(vViewPosition),sno=smoothstep(.42,.6,mn),san=(1.-sno)*smoothstep(.03,.16,(k.r-k.g)/(mx+1e-4))*smoothstep(.16,.3,mx),ly=!ile?1.:sno>.5?3.:san>.5?2.:gd+(b.r-.5)*.5+(a.r-.5)*.3>.34?0.:10.;
 float ro=.9,ha=.5;vec3 dl=vec3(0.),cs_=k,Ng=N;vec4 gr=vec4(0.,1.,1.,0.);
 if(ile&&rk>.02){gradin(vW,7.4,.5*rk,Ng,gr);if(L<130.)gradin(vW,1.9,.95*smoothstep(.02,.5,rk)*(1.-smoothstep(70.,130.,L)),Ng,gr);normal=normalize(normal+(viewMatrix*vec4(Ng-N,0.)).xyz);
  /* ce qui tombe se dépose sur les replats : terre, herbe rase, sable ou neige */float u_=textureLod(nT,vW.xz*.037+.6,2.).r;float dp=smoothstep(.25,1.1,gr.x*(.1+1.35*u_)*smoothstep(.55,.95,Ng.y)+(a_.b-.5)*.7*gr.x)*smoothstep(.0,.35,N.y);k=mix(k,rc*(.7+.35*b_.g),dp*(1.-sno)*(gd>.4?.6:.74));cs_=k;rk*=1.-.8*dp;if(dp>.3&&sno<.5)ly=10.;}
 if(rk<.995){float f=ly<.5?.58:ly>9.?.42:.46;vec3 dv=vec3(0.);vec4 t,t2;if(ile&&rk>.02||N.y<.75){vec3 d_;t=det(vW,N,ly,f,dv);t2=det(vW.zyx+.31,N.zyx,ly,.083,d_);t.xy=vec2(.5);}else{t=texture(tD,vec3(vW.xz*f,ly));t2=texture(tD,vec3(vW.zx*.083+.31,ly));}vec4 g_=mix(t2,t,mix(.45,.72,smoothstep(60.,10.,L)));vec2 dg=g_.xy*2.-1.;dl=(vec3(dg.x,0.,dg.y)+dv*.7)*(ly<.5?mix(.5,1.05,smoothstep(2.,9.,L)):ly>9.?1.5:2.1);ro=(ly==3.?.5:ly==2.?.82:.92)+(g_.b-.5)*.4;ha=g_.a;
  /* entre les brins, la terre ; sur les brins, la lumière */
  if(ly<.5){float so=1.-smoothstep(.2,.5,g_.a+(b.g-.5)*.5),li=dot(k,vec3(.3,.6,.1));cs_=mix(k*(.55+.8*g_.a),vec3(.34,.25,.16)*(li*.8+.03),so*.45);}else if(ly>9.)cs_=mix(k,vec3(dot(k,vec3(.3,.6,.1)))*vec3(1.12,1.,.86),.35*smoothstep(.45,.6,g_.a))*(.4+1.25*g_.a);else cs_=k*(.42+1.1*g_.a);}
 if(rk>.005){vec3 c=rc,dr;float r2=pierre(vW,N,ile?9.:1.,c,ile?.45:0.,dr),m=clamp((rk-.5)*2.6+.5+(.5-ha)*.7*(1.-abs(rk*2.-1.)),0.,1.);m=m*m*(3.-2.*m);cs_=mix(cs_,c,m);dl=mix(dl,dr,m);ro=mix(ro,r2,m);}
 diffuseColor.rgb=cs_*mix(1.,.72,clamp(ev,0.,1.))*gr.y*mix(1.,gr.z,rk);normal=normalize(normal+(viewMatrix*vec4(dl,0.)).xyz);roughnessFactor=clamp(ro,.1,1.);
 /* rivage mouillé, puis flaques quand il pleut */
 float ws=(1.-smoothstep(.1,.62,hS+(b.r-.5)*.5+(a.r-.5)*.22))*mix(.45,1.,smoothstep(-3.2,-.35,hS)),pu=uWt*(1.-rk)*smoothstep(.5,.4,b.r+.25*ha)*(1.-sno);if(!ile)ws=0.;ws=max(ws,max(uWt*.55*(1.-sno),pu));diffuseColor.rgb*=1.-.52*ws;roughnessFactor=mix(roughnessFactor,mix(.3,.03,pu),ws);normal=normalize(mix(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz,max(pu*.94,ws*.3)));}
`;
/* teintes du paysage, communes au sol proche, aux lointains et à l'herbe : plaques sèches, plaques grasses, terre battue */
const SOLC=`vec3 solC(vec3 c,vec4 b,vec4 M_){float ge=clamp((c.g-max(c.r*1.02,c.b*1.05))*8.,0.,1.)*(1.-smoothstep(.22,.42,min(c.r,c.b))),lu=dot(c,vec3(.3,.6,.1));vec3 c0=mix(vec3(lu),c,.9)*vec3(.6,.48,.42);c0.b=min(c0.b,c0.g*.36);
 float s=M_.r*.6+b.r*.45;c0=mix(c0,vec3(.6,.47,.2)*lu,smoothstep(.5,.8,s)*.72);c0*=mix(vec3(1.),vec3(.62,.8,.62),smoothstep(.52,.28,s)*.85);return mix(mix(vec3(lu),c,.8)*.92,c0,ge);}
`;
tmat.onBeforeCompile=s=>{s.uniforms.nT={value:noiT};s.uniforms.uT=uT;s.uniforms.uR={value:rtex};s.vertexShader='varying vec3 vW,vN;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvW=position;vN=normal;');
 s.fragmentShader='varying vec3 vW,vN;uniform sampler2D nT,uR;uniform float uT;\n'+SOLC+s.fragmentShader.replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
 vec3 N=normalize(vN),rc=diffuseColor.rgb;bool ile=vW.x<1800.;float hS=vW.y,ev=0.,gd=0.,nr=1.-smoothstep(25.,110.,length(vViewPosition));
 vec4 a=texture2D(nT,vW.xz*.19),b=texture2D(nT,vW.xz*.031),M_=texture2D(nT,vW.zx*.0067+.21);
 if(ile){vec4 q=bsp(uNm,vW.xz);N=normalize(vec3(q.x,1.,q.y));hS=q.z;ev=q.w;vec2 j=solU_(vW.xz+(a.gb-.5)*2.6+(b.gb-.5)*11.);vec4 g=texture2D(uGc,j);diffuseColor.rgb=g.rgb*g.rgb;gd=g.a;rc=texture2D(uRc,j).rgb;rc*=rc;}
 normal=normalize((viewMatrix*vec4(N,0.)).xyz);
 /* la pierre affleure dans les pentes, en taches */
 /* le bruit suit la pente au lieu de couler dessus */vec2 wq=vW.xz+vW.y*vec2(.62,-.47);vec4 a_=texture2D(nT,wq*.19),b_=texture2D(nT,wq*.031);vec2 nw=texture2D(uNm,solU_(vW.xz+(a_.gb-.5)*3.+(b_.gb-.5)*6.)).xy;float rk=smoothstep(.15,.25,1.-1./sqrt(1.+dot(nw,nw))+(b_.r-.5)*.13+(a_.r-.5)*.12),fl=1.-rk;if(!ile)rk=1.;
 diffuseColor.rgb=solC(diffuseColor.rgb*(.8+.4*b.r),b,M_);
 vec2 d=((b.gb-.5)*1.1+(a.gb-.5)*nr*.7)*(1.-rk*.6);normal=normalize(normal+(viewMatrix*vec4(d.x,0.,d.y,0.)).xyz*.9);
 {float wa=dot(diffuseColor.rgb,vec3(.33));vec3 vd=normalize(cameraPosition-vW);vec2 cg=floor(vW.xz*11.);float hs=fract(sin(dot(cg,vec2(12.99,78.23)))*43758.5);float tw=fract(hs*17.+dot(vd,vec3(7.,3.,5.))*2.2);diffuseColor.rgb+=vec3(.9,1.,1.15)*step(.965,hs)*smoothstep(.86,1.,tw)*smoothstep(.42,.75,wa)*(1.-smoothstep(5.,42.,length(vViewPosition)))*1.4*fl;}
 {/* saisons : verts qui virent à l'or, neige sur le plat, prairies plus vives */float ge=clamp((diffuseColor.g-max(diffuseColor.r*.93,diffuseColor.b*1.04))*9.,0.,1.),lu=dot(diffuseColor.rgb,vec3(.3,.6,.1));diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(1.55,.85,.22),vec3(1.5,.55,.2),b.g)*lu*1.05,ge*uSe.x*.8);diffuseColor.rgb*=1.+uSe.z*ge*vec3(.1,.16,-.02);float sn=uSe.y*smoothstep(.6,.86,N.y)*smoothstep(.12,.5,b.r+.35*uSe.y)*smoothstep(.9,2.4,vW.y);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.91,1.)*(.82+.3*a.r),sn*.94);rk*=1.-sn*.8;}
 `+SOLF+(`
 /* lumière focalisée par les vagues : un filet fin, plus serré près du bord, qui s'efface avec la profondeur et la distance */
 if(vW.y<0.){vec2 q=vW.xz+(texture2D(nT,vW.xz*.05+uT*.006).rg-.5)*1.6;float z1=abs(texture2D(nT,q*.19+uT*.013).r-texture2D(nT,q.yx*.173+.4-uT*.012).r),z2=abs(texture2D(nT,q.yx*.37-uT*.019).r-texture2D(nT,q*.41+.7+uT*.017).r),c1=pow(1.-min(z1*3.4,1.),7.),c2=pow(1.-min(z2*3.,1.),6.),D=length(vViewPosition);float c=(c1*.75+c2*.55+c1*c2*1.6)*smoothstep(-6.,-.5,vW.y)*smoothstep(-.04,-.5,vW.y)*(1.-smoothstep(18.,75.,D)*.85);diffuseColor.rgb=diffuseColor.rgb*(.9+1.9*c)+vec3(.05,.075,.065)*c;}`)+TERF);detV(s);atm(s)};

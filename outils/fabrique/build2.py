# --- arbres lointains photographiés
rep("uniforms:{map:{value:leafT},md},vertexShader:'attribute vec3 color;varying vec3 c,n;varying vec2 u;void main(){c=color;n=normal;u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D map;uniform float md;varying vec3 c,n;varying vec2 u;void main(){vec4 t=texture2D(map,u);if(t.a<.42)discard;gl_FragColor=vec4(md<.5?sqrt(c*t.rgb):normalize(n)*.5+.5,1.);}'})",
"""uniforms:{map:{value:FEU},md,nT:{value:noiT}},vertexShader:'attribute vec3 color;varying vec3 c,n,p;varying vec2 u;void main(){c=color;n=normal;u=uv;p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`uniform sampler2D map,nT;uniform float md;varying vec3 c,n,p;varying vec2 u;void main(){vec3 k=c;float f=step(u.x,1.5);
  if(f>.5){vec4 t=texture2D(map,u,-1.);if(t.a<.5)discard;float sap=step(u.x,.25)*step(.75,u.y);k*=(.14+1.16*t.r*t.r)*mix(vec3(1.2,1.04,.66),vec3(.82,.97,1.14),t.g);k=mix(k,mix(vec3(.1,.07,.045)*(.5+t.r),vec3(.8,.87,.95),sap),t.b*mix(1.,smoothstep(-.1,.5,n.y),sap));}
  else k*=u.y*(.62+.66*texture2D(nT,p.xy*vec2(.5,.2)).r);
  /* r, g, b : couleur ou relief ; dans l'image du relief, a = 1 feuille, .7 pierre à mousse, .4 autre */gl_FragColor=md<.5?vec4(sqrt(k),1.):vec4(normalize(n)*.5+.5,f>.5?1.:u.x>4.3?.7:.4);}`})""")
rep("c.setClearColor","c.setClearColor",0) if False else None
rep("uv.x<.5","uv.x<.5",0)
# le lointain : mêmes proportions, mêmes teintes, même lumière que de près
rep("fu={...atmU,uFr:treR,","fu={...atmU,...solU,uFr:treR,")
rep("fragmentShader:AIRF+`uniform vec3 uSd,uSc,uSe,fc;uniform vec2 nf;uniform float uMi,uMh;uniform sampler2D uA,uN,nT;varying vec2 u;varying vec3 vW,vR;varying float vH;void main(){vec4 a=texture2D(uA,u);if(a.a<.34)discard;vec3 c=a.rgb*a.rgb,n=texture2D(uN,u).xyz*2.-1.;vec3 f=vec3(-vR.z,0.,vR.x);n=normalize(vR*n.x+vec3(0.,n.y,0.)+f*n.z);",
"fragmentShader:AIRF+BSP+`uniform float uFj;uniform vec3 uSd,uSc,uSe,fc;uniform vec2 nf;uniform float uMi,uMh;uniform sampler2D uA,uN,nT;varying vec2 u;varying vec3 vW,vR;varying float vH,vFd;void main(){vec4 a=texture2D(uA,u),nn=texture2D(uN,u);float ig=fract(52.9829189*fract(dot(gl_FragCoord.xy+uFj,vec2(.06711056,.00583715))));if(a.a<.42+(ig-.5)*.25||ig>=vFd)discard;vec3 c=a.rgb*a.rgb/max(a.a*a.a,.2),n=nn.xyz/max(a.a,.4)*2.-1.;float lf=smoothstep(.75,.9,nn.a/max(a.a,.4)),mo=smoothstep(.5,.6,nn.a)*(1.-smoothstep(.75,.85,nn.a));vec3 f=vec3(-vR.z,0.,vR.x);n=normalize(vR*n.x+vec3(0.,n.y,0.)+f*n.z);")
i=s.index("{float q=ge*smoothstep(.22,.45,sa);c*=mix(vec3(1.),vec3(1.2,.95,.55),q);");j=s.index("gl_FragColor=vec4(airF(c,vW,fc,nf,uSd,uSc,uMi,uMh),1.);}`});",i)
s=s[:i]+"""if(lf>.5)c*=vec3(.8+.4*vH,.9+.2*fract(vH*7.),.8+.34*fract(vH*13.));else{c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,mix(.62,1.,mo))*mix(1.18,1.,mo);c*=.85+.3*fract(vH*7.);vec4 G=texture2D(uGc,solU_(vW.xz));c=mix(c,G.rgb*G.rgb*.8,mo*smoothstep(.45,.75,n.y));}
  c=mix(c,mix(vec3(2.6,1.25,.2),vec3(2.4,.6,.2),step(.5,vH))*lu,ge*uSe.x*.88);c=mix(c,vec3(.8,.87,.95)*(.35+lu*2.),(ge*.62+.12)*uSe.y);c=mix(c,vec3(1.9,1.2,1.5)*(lu*1.2+.2),ge*uSe.z*.92*step(.5,vH));
  vec3 L=uSd.y>-.05?uSd:-uSd,v=normalize(vW-cameraPosition);float d=max(dot(n,L),0.),bl=(pow(max(dot(v,uSd),0.),4.)*.85+max(-dot(n,uSd),0.)*.22+.06)*lf*step(0.,uSd.y);c*=uSun*.318*(d*mix(.95,.7,lf)+bl*mix(vec3(1.),vec3(1.25,1.2,.4),step(c.r,c.g))*.75)+skyA(uSd)*mix(vec3(1.),vec3(1.24,1.2,1.05),lf)*(.5+.3*n.y)*uIa*mix(2.4,1.,smoothstep(-.1,.04,uSd.y));"""+s[j:]
rep("varying vec2 u;varying vec3 vW,vR;varying float vH;void main(){vec2 z=floor(","varying vec2 u;varying vec3 vW,vR;varying float vH,vFd;void main(){vFd=1.;vec2 z=floor(")
rep("(ft>.1?hid>.5:dh<uFr)","(ft>.1?hid>.5:dh<uFr-6.)")
rep("vec3 r=normalize(vec3(b.z,0.,-b.x));int k=int(aK.x+.5);vec2 s=sz[k]*aP.w;","vec3 r=normalize(vec3(b.z,0.,-b.x));int k=int(aK.x+.5);vec2 s=sz[k]*aP.w;float h_=fract(sin(dot(aP.xz,vec2(12.9,78.2)))*43758.5);if(ft<.1){vFd=smoothstep(uFr-6.,uFr,dh);s*=vec2(.9+.24*fract(h_*57.31),.9+.26*fract(h_*193.7));}")
rep("vW=p;vR=r;vH=aK.y;vec2 t=vec2((aK.y>.5?","vW=p;vR=r;vH=h_;vec2 t=vec2((h_>.5?")
rep("GT=8,TS=192","GT=8,TS=innerWidth<900?192:256")
rep("const lf=sp.map(([x,z])=>leafs('#3f8c46','#6fc45c',[[x,.42,z,.26],[x+.1,.28,z,.18]]));","const lf=sp.map(([x,z],i)=>arbre({g:60+i,h:.12,r:.018,nt:2,nr:4,ev:0,a0:-1,cy:.3,rx:.24,ry:.26,n:6,nc:6,pr:.15,L:.27,c:[6,7],bas:-.2,k1:'#35581f',k2:'#6d9238',b1:'#4f6a2c'}).map(g=>g.translate(x,0,z)));")

rep("uniform vec2 nf;uniform float uMi,uMh;uniform sampler2D uA,uN,nT;","uniform vec2 nf;uniform float uMi,uMh,uIa;uniform sampler2D uA,uN,nT;")
rep("fu={...atmU,...solU,uFr:treR,","fu={...atmU,...solU,uIa:{value:.8},uFr:treR,uFj:treJ,")

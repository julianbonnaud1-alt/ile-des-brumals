# --- herbe
rep("s.uniforms.uNz={value:noiT};s.vertexShader=s.vertexShader.replace('#include <beginnormal_vertex>'","s.uniforms.uNz={value:noiT};Object.assign(s.uniforms,solU);s.vertexShader=s.vertexShader.replace('#include <beginnormal_vertex>'")
rep("varying vec3 vG;varying float vGt;'+HG+'\\n'+s.vertexShader.replace(","varying vec3 vG;varying float vGt;'+HG+BSP+SOLC+'\\n'+s.vertexShader.replace(")
rep("'vec3 hi=gT*vec3(.56,.52,.5),lo=gT*vec3(.12,.15,.13);float ma=texture2D(uNz,w.yx*.0067+.21).r*.6+texture2D(uNz,w*.031).r*.45,gLu=dot(gT,vec3(.3,.6,.1));hi=mix(hi,vec3(.95,.74,.3)*gLu,smoothstep(.5,.85,ma)*.6*step(gT.r,gT.g));float br=fract(rd*5.+normal.z*3.7);hi.b=min(hi.b,hi.g*.42);vG=mix(lo,hi*1.12,smoothstep(0.,.5,position.y))*(.66+.6*br)*(1.+.13*cl+.25*gu*gu*position.y);vG=mix(vG,vec3(.98,.8,.4)*gLu*(.35+position.y),step(.86,br)*.7);",
"""'vec4 nb=texture2D(uNz,w*.031),nm=texture2D(uNz,w.yx*.0067+.21);vec3 sg=texture2D(uGc,solU_(w)).rgb;sg*=sg;float br_=fract(rd*7.31),gLu=dot(gT,vec3(.3,.6,.1));sg=solC(sg*(.8+.4*nb.r),nb,nm);vec3 pai=mix(vec3(.4,.335,.165),vec3(.27,.3,.12),smoothstep(.35,.7,br_))*clamp(gLu*1.5+.16,.16,.85);vec3 hi=mix(mix(pai,gT*.5,.3),gT*vec3(.5,.47,.42),vert);hi.b=min(hi.b,mix(hi.b,hi.g*.36,vert));hi=mix(hi,sg*1.55,.42*mix(.25,1.,vert));float ma=nm.r*.6+nb.r*.45,br=fract(rd*5.+normal.z*3.7);hi=mix(hi,vec3(.8,.62,.28)*gLu,smoothstep(.5,.85,ma)*.55*vert);vec3 lo=mix(mix(sg,pai,.5)*.5,sg*.42,vert);vG=mix(lo,hi,smoothstep(0.,.5,position.y))*(.66+.6*br)*(1.+.13*cl+.25*gu*gu*position.y);vG=mix(vG,vec3(.82,.66,.36)*gLu*(.35+position.y),step(.86,br)*.65);""")
rep("outgoingLight+=(uAx.x>.5?diffuseColor.rgb*skyA(uSd):reflectedLight.indirectDiffuse*3.1)*mix(.3,1.15,smoothstep(0.,.5,vGt));","outgoingLight+=(uAx.x>.5?diffuseColor.rgb*(skyA(uSd)*1.75+uSun*.034*max(uSd.y,0.)*vec3(.9,1.,.5)):reflectedLight.indirectDiffuse*3.1)*mix(.55,1.2,smoothstep(0.,.45,vGt));")
rep("outgoingLight+=uSc*pow(max(hv.y,0.),24.)*.14*","outgoingLight+=uSc*pow(max(hv.y,0.),24.)*.09*")
# --- air et étalonnage
rep("uAx.value.set(ph?1:0,lerp(.00115,","uAx.value.set(ph?1:0,lerp(.00078,")
rep("c=max(mix(vec3(l),c,1.09*sat-ko*.95),0.)*gr;c=.18*pow(c/.18,vec3(1.13));","c=max(mix(vec3(l),c,.97*sat-ko*.95),0.)*gr;c=.18*pow(c/.18,vec3(1.07));")
rep("c=mix(vec3(l),c,1.1);c*=mix(vec3(.95,1.,1.07),vec3(1.035,1.,.955)","c=mix(vec3(l),c,1.04);c*=mix(vec3(.965,1.,1.05),vec3(1.03,1.,.965)")
# --- nuages : reconstruits (dev/nuage.glsl), panorama plus fin, taille selon la qualité
a=s.index("const cm=M(cu,AIRF+`");b=s.index("`,{transparent:true,blending:THREE.CustomBlending",a)
s=s[:a]+"const cm=M(cu,AIRF+`"+rd('nuage.glsl').rstrip('\n')+s[b:]
rep("PW=1536,PH=320,NT_=48,pan=","HTT=touch,pan=") if False else None
rep("PW=1536,PH=320,NT_=48,pan=new THREE.WebGLRenderTarget(PW,PH,{type:HT,depthBuffer:false})","LB=32,pan=new THREE.WebGLRenderTarget(4096,640,{type:HT,depthBuffer:false})")
rep(" const sd={value:new THREE.Vector3(0,1,0)},ng={value:0},nh="," let PW=4096,PH=640,NT_=PW/LB;const sd={value:new THREE.Vector3(0,1,0)},ng={value:0},nh=")
rep("fj:{value:0},...atmU};","fj:{value:0},px:{value:402.1/PW},...atmU};")
rep("return 1.-clamp(sqrt(d),0.,1.);}","return 1.-clamp(d*1.1,0.,1.);}")
rep("/* repeint tout le ciel d'un coup, après un saut dans le temps ou l'espace */chaud(k=1){fl=k},","/* repeint tout le ciel d'un coup, après un saut dans le temps ou l'espace */chaud(k=1){fl=k},taille(w,h){if(w===PW)return;PW=w;PH=h;NT_=w/LB;pan.setSize(w,h);cu.px.value=402.1/w;ti=0;warm=0;fl=2},cm,peins(i,k){pan.scissor.set(i*LB,0,LB,PH);cm.blendAlpha=k;cu.fj.value=np++*.618%1;run(cm,pan)},")
rep("const n=warm<3||fl>0?NT_:hw>0?4:(al^=1);fl=max(0,fl-1);for(let i=0;i<n;i++){const W=PW/NT_;pan.scissor.set(ti*W,0,W,PH);","const n=warm<2||fl>0?NT_:hw>0?8:warm<5?4:1;fl=max(0,fl-1);for(let i=0;i<n;i++){pan.scissor.set(ti*LB,0,LB,PH);")
rep("o=vec2(.7/1536.,.7/320.);k=(texture2D(uPan,p+o)+texture2D(uPan,p-o)+texture2D(uPan,p+vec2(o.x,-o.y))+texture2D(uPan,p+vec2(-o.x,o.y)))*.25;}","o=uPx*.5;k=(texture2D(uPan,p+o)+texture2D(uPan,p-o)+texture2D(uPan,p+vec2(o.x,-o.y))+texture2D(uPan,p+vec2(-o.x,o.y)))*.25;}")
# --- eau
rep("uniforms:{uH:{value:htex},uM:{value:ctex},...atmU,","uniforms:{uH:{value:htex},uM:{value:ctex},...atmU,...solU,")
rep(" fragmentShader:HG+AIRF+`uniform float uT,uL,ng,"," fragmentShader:HG+BSP+AIRF+`uniform float uT,uL,ng,")
a=s.index("void main(){float d=abs(w.x)<${HF-1}.&&abs(w.z)<${HF-1}.?-hAt(w.xz).r:15.;");b=s.index(" vec3 R=textureCube(envC,r).rgb;float hit=0.;",a)
s=s[:a]+"""void main(){bool il=abs(w.x)<${HF-3}.&&abs(w.z)<${HF-3}.;float d=il?-bsp(uNm,w.xz).z:15.,mer=il?texture2D(uRc,solU_(w.xz)).a:1.,D=distance(w,cameraPosition);
 vec4 a=texture2D(nT,w.xz*.045+vec2(uT*.011,uT*.007)),b=texture2D(nT,w.zx*.09-vec2(uT*.014,-uT*.009)),e=texture2D(nT,w.xz*.31+uT*.02),e2=texture2D(nT,w.zx*.83-uT*.031);
 /* risées : la surface alterne plaques lisses et plaques ridées */
 float ri=mix(.22,1.,smoothstep(.38,.62,texture2D(nT,w.xz*.0051+vec2(uT*.0016,-uT*.0011)).r))*mix(.62,1.15,mer),nr=1.-smoothstep(10.,70.,D);vec2 g=((a.gb+b.gb-1.)*.42+(e.gb-.5)*.34*nr+(e2.gb-.5)*.24*nr*nr)*ri;g*=mix(1.,.4,smoothstep(20.,160.,D));
 vec3 n=normalize(vec3(g.x,1.,g.y)),v=normalize(cameraPosition-w);float nv=max(dot(n,v),.02),F=.02+.9*pow(1.-nv,5.);vec3 LL=ng>.5?-sd:sd,li=uAx.x>.5?uSun*.318*clamp(LL.y*1.1+.05,0.,1.)+skyA(sd):vec3(uL*2.1);vec3 r=reflect(-v,n);r.y=abs(r.y)+.01;r=normalize(r);
 /* absorption dans l'épaisseur d'eau traversée (loi de Beer-Lambert) : un lac est plus sombre et plus vert que la mer */
 float ph=max(d,0.)*(1.+.7*(1.-v.y));vec3 tr=exp(-ph*mix(vec3(1.05,.52,.6),vec3(.95,.3,.22),mer));vec3 body=mix(mix(vec3(.03,.058,.03),vec3(.007,.02,.019),smoothstep(0.,4.,d)),mix(vec3(.016,.15,.14),vec3(.003,.036,.058),smoothstep(0.,7.,d)),mer)*li*(.75+.5*a.r);
 {vec3 L=LL;body+=mix(vec3(.012,.03,.012),vec3(.012,.075,.058),mer)*li*pow(max(dot(-v,normalize(vec3(L.x,0.,L.z))),0.),3.)*smoothstep(.5,.75,a.r+b.r*.3)*(1.-ng*.8);}
"""+s[b:]
a=s.index(" float sh=d-(a.r-.5)*.9,wv=fract(sh*.9-uT*.13);");b=s.index(" c=airF(c,w,fc,nf,sd,uSc,uMi,uMh);gl_FragColor=vec4(c,mix(clamp(A,.05,1.),1.,smoothstep(90.,300.,D)));",a)
s=s[:a]+""" /* bord : un film d'eau qui va et vient, une dentelle d'écume en mer, presque rien sur un lac */
 float sw=.07*sin(uT*.7+a.r*9.+w.x*.11)*mix(.3,1.,mer),sh=d+sw+(e.r-.5)*.1,la=smoothstep(.42,.6,e.r*.55+e2.r*.45+(b.r-.5)*.5),wv=fract((sh-(a.r-.5)*.7)*.62-uT*.085),f=(smoothstep(.2,.05,abs(sh-.13))*.85+smoothstep(.72,.97,wv)*smoothstep(1.,.97,wv)*smoothstep(2.,.35,sh)*.7)*la*mix(.16,1.,mer);f+=smoothstep(.93,1.,wv)*smoothstep(1.7,.4,sh)*.22*mer*smoothstep(.35,.6,e.r);f=clamp(f,0.,.9);
 float bo=smoothstep(.0,.24,sh),op=(1.-dot(tr,vec3(.33)))*bo;F*=smoothstep(-.02,.2,sh);float A=1.-(1.-op)*(1.-F)*(1.-f);vec3 c=body*op*(1.-F)*(1.-f)+R*F*(1.-f)+gl*bo+vec3(.4,.43,.43)*li*f;c/=max(A,.04);if(A<.004)discard;
"""+s[b:]
rep("gl_FragColor=vec4(c,mix(clamp(A,.05,1.),1.,smoothstep(90.,300.,D)));","gl_FragColor=vec4(c,mix(clamp(A,0.,1.),1.,smoothstep(90.,300.,D)*bo));")
# mer ou lac : gardé avec la teinte des roches
rep("rc[o+3]=255}","rc[o+3]=h<3&&sea(i*CS-HF,k*CS-HF)?255:0}")
# --- cailloux : pas de pastilles sombres sur la neige
rep("h=fract(sin(vec3(dot(c,vec2(157.1,113.7)),dot(c,vec2(69.5,283.3)),dot(c,vec2(219.2,71.9))))*43758.5);float eg=pw*(1.-pw)*3.;if(h.x<(.035+eg*.4+pw*.1)*up){","h=fract(sin(vec3(dot(c,vec2(157.1,113.7)),dot(c,vec2(69.5,283.3)),dot(c,vec2(219.2,71.9))))*43758.5);float eg=pw*(1.-pw)*3.;if(h.x<(.02+eg*.4+pw*.1)*up*(1.-smoothstep(.3,.5,min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b))))){")
rep("fragmentShader:AIRF+`uniform vec3 top,fc,sd,uSc;uniform float ng,uT,wt,au;uniform sampler2D uPan,nT;varying vec3 d;","fragmentShader:AIRF+`uniform vec2 uPx;uniform vec3 top,fc,sd,uSc;uniform float ng,uT,wt,au;uniform sampler2D uPan,nT;varying vec3 d;")
rep("uPan:{value:SKY.pan.texture},nT:","uPan:{value:SKY.pan.texture},uPx:SKY.uPx,nT:")
rep("return{lut,pan,cu,reset()","const uPx={value:new THREE.Vector2(1/PW,1/PH)};return{lut,pan,cu,uPx,reset()")
rep("cu.px.value=402.1/w;","cu.px.value=402.1/w;uPx.value.set(1/w,1/h);")
rep("{rst=1;SKY.chaud(2)}","{rst=1;SKY.chaud(1)}")
rep("if(qm===2)q_=touch?clamp(q_,.5,1):.6;","if(qm===2)q_=touch?clamp(q_,.5,1):.6;if(qm===2||eG>1)SKY.taille(touch?2048:1536,320);else SKY.taille(4096,640);")
rep("(smoothstep(.99955,.99972,s)*60.","(smoothstep(.99972,.99984,s)*80.")

# sur le sable, des touffes clairsemées 
rep("'gs*=1.+.34*cl;gs*=step(rd,.08+t.g*.92)*.92;'","'gs*=1.+.34*cl;{float sb=smoothstep(.3,.55,dot(gT,vec3(.3,.6,.1)))*(1.-clamp((gT.g-max(gT.r*1.02,gT.b*1.05))*8.,0.,1.)),bq=texture2D(uNz,w*.021+.6).r;gs*=step(rd,(.08+t.g*.92)*mix(1.,smoothstep(.45,.75,bq)*.6,sb))*.92*mix(1.2,1.,vert);}'")
rep("float D=distance(w,uC),rd=fract(aO.z*37.);","float D=distance(w,uC),rd=fract(aO.z*37.),vert=clamp((gT.g-max(gT.r*1.02,gT.b*1.05))*8.,0.,1.);")
rep("transformed.xz+=normal.xy*(1.+2.6*smoothstep(5.,40.,D));","transformed.xz+=normal.xy*(1.+2.6*smoothstep(5.,40.,D))*mix(.62,1.,vert);${GR===22?'gs*=step(.35,vert);':''}")

# --- brins plus fins, pliés sur leur nervure ; près du joueur, un cran de courbure en plus
a=s.index("const blades=[],bladeN=[],bladeI=[];");b=s.index("const petals=",a)
s=s[:a]+"""const brin_=L=>{const P=[],Q=[],I=[];for(let b=0;b<7;b++){const a=b*2.4+.4,w=.0128+b%2*.0032,r=.05+b*.034,ox=cos(a*1.7)*r,oz=sin(a*1.7)*r,h=.3+b*3%7*.055,lx=sin(a),lz=-cos(a),o=P.length/3,n=L.length;L.forEach(([u,k],i)=>{for(const s of k?[-1,1]:[0]){P.push(ox+lx*u*u*.23,h*u*(1-u*.1),oz+lz*u*u*.23);Q.push(cos(a)*w*s*k,sin(a)*w*s*k,b/7+2*s)}if(i<n-2)I.push(o+i*2,o+i*2+1,o+i*2+3,o+i*2,o+i*2+3,o+i*2+2);else if(i<n-1)I.push(o+i*2,o+i*2+1,o+i*2+2)})}return[P,Q,I]},[blades,bladeN,bladeI]=brin_([[0,.8],[.5,1],[1.1,0]]),BF=brin_([[0,.75],[.4,1],[.78,.72],[1.12,0]]);
"""+s[b:]
rep("gg2=patch(blades,GN2,17,bladeN,bladeI)","gg2=patch(BF[0],GN2,17,BF[1],BF[2])")
rep("varying vec3 vG;varying float vGt;'+HG+BSP","varying vec3 vG;varying float vGt,vGs;'+HG+BSP")
rep("s.fragmentShader='varying vec3 vG;varying float vGt;\\n'","s.fragmentShader='varying vec3 vG;varying float vGt,vGs;\\n'")
rep("transformed+=vec3(w.x,t.r-.03,w.y);vGt=position.y;","transformed+=vec3(w.x,t.r-.03,w.y);vGt=position.y;vGs=floor(normal.z*.5+.25);float nz_=normal.z-2.*vGs;")
rep("br=fract(rd*5.+normal.z*3.7);","br=fract(rd*5.+nz_*3.7);")
rep("vec4 diffuseColor = vec4( vG, 1. );","vec4 diffuseColor = vec4( vG*(1.+.24*vGs)*(1.-.3*smoothstep(.3,0.,abs(vGs))), 1. );")

rep("fr.value=fN*.618%1;","fr.value=fN*.618%1;treJ.value=taa?fN%64*5.588238:0;{const c=cam.matrixWorldInverse;treH.value.set(P.x,P.y+1.1,P.z).applyMatrix4(c);if(!playing||!hero.visible||treH.value.z>-1||treH.value.z<-14)treH.value.set(0,0,0)}")
rep("if(sp.z>0.)c+=texture2D(g,v).rgb*sc*sp.z*.3;","if(sp.z>0.){/* neuf lectures : le grain des rayons s'annule */vec2 gp=1./vec2(textureSize(g,0));vec3 G_=vec3(0.);for(int i=0;i<9;i++)G_+=texture2D(g,v+gp*vec2(float(i%3)-1.,float(i/3)-1.)).rgb;c+=G_/9.*sc*sp.z*.3;}")
# --- étoiles : beaucoup de faibles, quelques brillantes ; elles attendent la vraie nuit
rep("x*=smoothstep(.3,.95,ng)*(1.-uOv);}","x*=smoothstep(.62,1.,ng)*(1.-uOv);}")
rep("*smoothstep(i<1?.2:.26,.0,z)*(i<1?1.7:.62)*(.7+.5*sin(uT*2.4+a*90.))","*smoothstep(i<1?.13:.2,.0,z)*(i<1?.75+5.*pow(h(c0+11.),8.):.24+.9*pow(h(c0+11.),4.))*(.8+.35*sin(uT*2.4+a*90.))")

# --- modèles remodelés : seule la liste des formes change, jamais les règles du jeu
def geo(k,g):
    global s
    i=s.index("\n "+k+":{n:");i=s.index("g:[",i)+2;assert s.find("\n",i)>i;d=0;j=i
    while True:
        ch=s[j]
        if ch in "[(":d+=1
        if ch in "])":
            d-=1
            if d==0:break
        j+=1
    s=s[:i]+"["+g.strip().replace("\n","")+"]"+s[j+1:]
geo("mycele","""champ({y:-.45,h:4.9,r:2.15,s:.3,hk:.72,f:'cloche',c:'#5b43a0',c2:'#8a6ad2',p:'#d9cfe6',g:'#d9c8ef',e:'#9ffbe6',ne:15,lx:.12,lz:.1,sd:3}),champ({x:1,z:.45,y:-.3,h:2.1,r:.72,s:.12,hk:.8,f:'cloche',c:'#6f55b8',c2:'#9d80de',p:'#d9cfe6',g:'#d9c8ef',e:'#9ffbe6',ne:7,lx:.22,lz:.05,sd:8}),champ({x:-.62,z:.55,y:-.2,h:.95,r:.34,s:.07,f:'cloche',c:'#6f55b8',c2:'#a48ae2',p:'#d9cfe6',g:'#d9c8ef',lx:-.1,col:0,sd:5})""")
geo("champg","""champ({y:-.25,h:2.68,r:1.25,s:.25,hk:.95,c:'#a8281f',c2:'#d0453a',p:'#efe4d0',g:'#f1e6d2',e:'#fff2dc',ne:16,lx:.15,sd:2}),champ({x:1.15,z:.65,y:-.25,h:1.45,r:.68,s:.15,f:'plat',c:'#b9572a',c2:'#dd7d45',p:'#efe4d0',g:'#f3e2c4',lx:.1,lz:.08,sd:6}),champ({x:-.85,z:.7,y:-.2,h:.75,r:.33,s:.09,c:'#a8281f',c2:'#d0453a',e:'#fff2dc',ne:6,lx:-.08,col:0,sd:9})""")
geo("champi","""champ({y:-.2,h:1.36,r:.62,s:.115,hk:.75,c:'#3fbfb4',c2:'#a5fff0',p:'#d8cfe0',g:'#c9fff6',e:'#d9fff8',ne:8,lx:.08,sd:4}),champ({x:.46,z:.28,y:-.2,h:.72,r:.29,s:.065,hk:.8,c:'#3fbfb4',c2:'#8ff0e4',p:'#d8cfe0',g:'#c9fff6',lx:.06,col:0,sd:7}),champ({x:-.36,z:.3,y:-.2,h:.52,r:.19,s:.05,c:'#3fbfb4',c2:'#8ff0e4',p:'#d8cfe0',g:'#c9fff6',lx:-.05,col:0,sd:11})""")
geo("cristal","""RK('#5a5978',0,.05,0,1.15,.5,1.15,0,5),crs([['#2b98ab','#a5f8f0',0,0,.3,2.08,0],['#37b0b8','#bdfff5',.42,.2,.21,1.45],['#2a8bb0','#92e8f6',-.4,.15,.2,1.35],['#37b0b8','#c8fff7',.06,-.42,.19,1.15],['#329fb2','#a8f7f0',.62,-.24,.12,.72],['#329fb2','#a8f7f0',-.4,-.42,.13,.78],['#37b0b8','#bdfff5',-.12,.56,.12,.7],['#2a8bb0','#92e8f6',.3,.52,.08,.5]],1)""")
geo("diam","""RK('#3d3f55',0,.1,0,1.1,.6,1.1,0,7),crs([['#9fc8ec','#ffffff',0,0,.25,1.34,0],['#a8dcff','#ffffff',.45,.3,.17,.92],['#9fc8ec','#f4fcff',-.42,.15,.18,1],['#a8dcff','#ffffff',.05,-.5,.16,.84],['#9fc8ec','#ffffff',-.2,.5,.1,.62],['#a8dcff','#f4fcff',.55,-.2,.1,.6]],2)""")
geo("cristarbre","""cor('#6c6798',[[0,-.4,0],[.02,.7,.03],[.1,2.05,0]],.27,.16,8),cor('#7d78ac',[[.1,1.8,0],[.45,2.5,.08],[1,3.4,.2]],.13,.04,6),cor('#7d78ac',[[.1,1.7,0],[-.4,2.5,-.1],[-.8,3.5,-.3]],.13,.04,6),cor('#7d78ac',[[.1,2,0],[.05,3,.3],[.2,4,.5]],.11,.03,6),cor('#7d78ac',[[.4,2.4,.07],[.75,2.6,-.2],[1.15,3,-.25]],.07,.03,5),cor('#7d78ac',[[-.35,2.4,-.1],[-.75,2.6,0],[-1.05,2.95,.05]],.07,.03,5),[[1,3.3,.2],[.62,2.75,.35],[-.8,3.4,-.3],[-.52,2.9,-.4],[.2,3.9,.5],[.32,3.3,.05],[-.05,3.45,.45],[1.13,2.9,-.25],[-1.03,2.85,.05]].map(([x,y,z],i)=>{const l=hypot(x,z)||1,c=[['#8f78dc','#e2d8ff'],['#5fb8d2','#c4f5ff'],['#cf86c8','#ffe0fa']][i%3];return[0,1,2].map(k=>cri(c[0],c[1],x,y-.04,z,.13-k*.025,(k?.5:.85)-k*.04,x/l*.4+sin(i*2+k*2.1)*(k?.75:0),z/l*.4+cos(i*2+k*2.1)*(k?.75:0),i*3+k,.45,1.15))})""")
geo("prisme","""cri('#7468cc','#dcd2ff',.1,-.4,0,1.05,7.4,.1,-.12,3,.8,.82),cri('#58b4d8','#c4f3ff',1.1,-.3,.45,.52,3.9,.32,.1,4,.7),cri('#cc7cc4','#ffdcfa',-1,-.3,-.35,.45,3.3,-.38,-.1,5,.68),cri('#8f78dc','#e2d8ff',.25,-.3,1.15,.38,2.5,.05,.4,6),cri('#58b4d8','#c4f3ff',-.8,-.3,.75,.27,1.7,-.35,.35,7),cri('#8f78dc','#e2d8ff',.9,-.3,-.9,.3,2,.3,-.3,8),RK('#6f6aa6',0,-.1,0,1.9,.6,1.8,0,71)""")
geo("geode","""RK('#6b6780',0,.35,0,1.1,.9,.9,0,72),Ed('#3a2c66',0,.55,.45,.75,.62,.5),[...Array(17)].map((_,i)=>{const a=i*2.39996,d=sqrt((i+.4)/17),x=cos(a)*d*.55,y=.55+sin(a)*d*.44;return cri(i%2?'#8a4fc8':'#4f9ed0',i%2?'#f0dcff':'#d4f8ff',x,y,.93-d*d*.42,.095,.3-d*.08,x*1.6,3+sin(i),i,.55)})""")
geo("pics","""[[0,0,.5,3.2,0],[.8,.3,.34,2.1,.25],[-.7,.4,.33,1.8,-.28],[.2,-.8,.3,1.5,.08],[-.4,-.6,.25,1.2,-.2],[.45,.75,.18,.9,.15],[-.2,.8,.15,.7,-.1]].map(([x,z,r,h,t],i)=>cri(i%2?'#6fb8d8':'#8fcfe8','#f2fdff',x,-.2,z,r,h+.12,t,z*.22,i+20,.3,.6))""")
geo("stalag","""[[0,0,.5,2.4,1],[.55,.2,.28,1.15,2],[-.42,.35,.25,.95,3],[.1,-.5,.2,.7,4]].map(([x,z,r,h,k])=>tige([...Array(11)].map((_,i)=>{const t=i/10;return[x+.05*sin(i*1.3+k),-.3+h*t,z+.05*cos(i*1.7+k),r*max(.05,Math.pow(1-t,.8)*(1+.13*sin(i*2.2+k*3))+.03)]}),10,k%2?'#8a8490':'#7a7482',{m:4,ct:.05,nc:5,ph:k}))""")
geo("corail","""buis(['#e8696e','#f0935c','#e2608a','#ee7d58'],['#ffd3cc','#ffe3c2','#ffd0e2','#ffdcb8'],5,1.36,.078,5)""")
geo("arbrec","""buis(['#ea5f70','#f0835a','#dd5796'],['#ffd8d8','#ffe2cc','#ffd2ea'],4,3.17,.19,9)""")
geo("fleurs","""[...Array(15)].map((_,i)=>{const a=i*2.4,q=.16+i*.066,h=.4+i%4*.13+i%3*.04,c=['#f29ac4','#ffd968','#a78fff','#fbf7ff','#ff8a66'][i%5],X=cos(a)*q,Z=sin(a)*q,r=.1+i%3*.018,tx=(hash(i,3)-.5)*.9,tz=(hash(i,7)-.5)*.9;return[tige([[X,-.05,Z,.013],[X*1.04,h*.55,Z*1.02,.011],[X*1.1,h,Z*1.1,.009]],4,'#4f8a35',{m:2}),fleur(c,X*1.1,h+.01,Z*1.1,r,[7,5,8,9,6][i%5],i%5===1?'#d98a1f':'#ffc93c',tx,tz)]}),brins('#3f7a2c','#7fb650',[...Array(30)].map((_,i)=>{const a=i*2.4,q=.08+i*.032;return[cos(a)*q,sin(a)*q,.22+hash(i,5)*.26,a+hash(i,9)*2,.1+hash(i,2)*.14,.035]}))""")
geo("nenuph","""[[0,0,.55],[.95,.35,.42],[-.7,.75,.46],[.25,-.95,.38],[-.95,-.45,.34],[.75,-.55,.24],[-.1,.85,.22]].map(([x,z,r],i)=>[nenu(i%2?'#3f8240':'#58a048',x,z,r,i*1.9),i%3||i>5?0:[fleur('#f28fba',x+.05,.06,z,.19,9,'#ffd35c',0,0,.42),fleur('#fde3ee',x+.05,.075,z,.13,7,'#ffd35c',0,0,.75)]].flat().filter(Boolean))""")
geo("citrouille","""[[0,0,.42],[.8,.35,.3],[-.5,.6,.25]].map(([x,z,r],j)=>[tour([[0,.62],[.25,.72],[.55,.7],[.82,.5],[.98,.2],[1,-.08],[.88,-.42],[.6,-.62],[.2,-.68]].map(([a,b])=>[a*r*1.12,b*r*1.05]),32,(a,i,q)=>tnt('#e27a20',(q%4===0?.5:q%2?.98:1.12)*(i>5?.75:1)),{x,y:r*.68,z,f:(r0,h0,a,i,q)=>[r0*(q%4===0?.9:q%2?1:1.05),h0-(q%4===0?.04*r:0)]}),tige([[x,r*1.25,z,.06*r/.42],[x+.02,r*1.55,z,.045*r/.42],[x+.09,r*1.85,z+.03,.05*r/.42]],6,'#6d7a3c',{m:3,ct:.15,nc:3})]),cor('#5f8a3a',[[.2,.05,.1],[.5,.1,.05],[.8,.05,.35]],.028,.02,5),tapis(5,'#4f7f34','#6d9a45',9,1.15,.62,.1,.1)""")

geo("filon","""(q=>[q,veine(q,0,.35,0,[[.75,.55,.3],[2.35,.35,.27],[-.6,.5,.27],[1.55,.95,.26],[-2.2,.55,.27],[3.6,.2,.22]],'#a5552c','#e59a62',3)])(RK('#75686b',0,.35,0,1.25,1.15,1.15,0,4))""")
geo("orn","""(q=>[q,veine(q,0,.35,0,[[.75,.55,.27],[2.35,.35,.25],[-.6,.5,.24],[1.55,.95,.25],[-2.2,.55,.25],[3.6,.2,.2],[.1,.05,.2]],'#d9952a','#ffd75a',9)])(RK('#5d5a63',0,.35,0,1.2,1.1,1.1,0,6))""")
geo("anemone","""[[0,0,1],[.7,.4,.7],[-.6,.5,.75]].map(([x,z,s],j)=>{const c=['#c84458','#d98a2a','#7550c8'][j],l=['#ffc2c8','#ffe6b0','#dccaff'][j];return[tour([[.1,.31],[.2,.35],[.27,.33],[.25,.22],[.21,.1],[.27,-.02],[.3,-.12]].map(([a,b])=>[a*s,b*s]),12,(a,i,q)=>tnt(c,(q%2?.86:1.05)*lerp(1.15,.7,i/6)),{x,z}),[...Array(17)].map((_,i)=>{const a=i*2.39996,e=.3+.7*sqrt((i+.5)/17),b=.19*e*s,o=(.12+.4*e)*s,h=(.72-.16*e)*s;return cor(c,[[x+cos(a)*b,.3*s,z+sin(a)*b],[x+cos(a)*(b+o*.35),.3*s+h*.6,z+sin(a)*(b+o*.35)],[x+cos(a+.25)*(b+o),.3*s+h*(1-.25*e),z+sin(a+.25)*(b+o)]],.036*s,.02*s,5,l)})]})""")
geo("eventail","""(o=>{const R_=LCG(77),B=(x,y,a,l,r,d)=>{const x2=x+sin(a)*l,y2=y+cos(a)*l,m=a+(R_()-.5)*.5;o.push(cor(d>2?'#b84ac4':'#c65ad0',[[x,y,(R_()-.5)*.04],[x+sin(m)*l*.5,y+cos(m)*l*.5,(R_()-.5)*.1],[x2,y2,(R_()-.5)*.08]],r,r*.68,d>1?5:4,d>1?'#d774da':'#f3b0f2'));if(d>0){B(x2,y2,a-.18-R_()*.22-abs(a)*.05,l*(.74+R_()*.12),r*.68,d-1);B(x2,y2,a+.18+R_()*.22+abs(a)*.05,l*(.74+R_()*.12),r*.68,d-1);if(d===3)B(x2,y2,a,l*.85,r*.6,1)}};B(0,-.1,-.42,.5,.055,3);B(0,-.1,.38,.52,.055,3);B(0,-.1,0,.55,.05,3);return o})([])""")
geo("glacons","""[[0,.05,.62,.24],[1.02,.32,.5,.2],[-.86,.62,.52,.22],[.22,1.12,.4,.17],[-.6,-.78,.5,.2],[.68,-.86,.44,.18],[-1.25,-.2,.26,.13],[1.3,-.4,.22,.12],[-.2,.72,.16,.1]].map(([x,z,r,h],i)=>dalle(i%2?'#eef9fd':'#d9f0f9','#5fb0d6',x,.02,z,r,h,i+2,sin(i*2.3)*.12,cos(i*1.7)*.12))""")
geo("vesse","""[[0,0,.42],[.6,.25,.28],[-.45,.4,.3],[.15,-.55,.24],[-.2,.72,.14]].map(([x,z,r],i)=>tour([[.05,.9],[.12,.97],[.2,.93],[.55,.82],[.86,.52],[1,.12],[.93,-.28],[.62,-.6],[.4,-.85]].map(([a,b])=>[a*r,b*r*.95]),20,(a,k,j)=>k<2?tnt('#8ff5e0',k?1:.7):tnt(i%2?'#cfe4da':'#eadff5',(.9+.16*vn(a*3+i,k*1.3))*(k>6?.72:1)),{x,y:r*.72,z,f:(r0,h0,a)=>[r0*(1+.035*sin(a*4+i)),h0]}))""")
geo("geode","""(M_=>{const q=g=>g.applyMatrix4(M_),R_=LCG(5),J=[...Array(24)].map(()=>.93+.13*R_());return[q(tour([[.0,-.98],[.4,-.92],[.72,-.7],[.95,-.32],[1.03,.02],[.98,.2],[.9,.245],[.84,.235],[.79,.2],[.74,.05],[.62,-.26],[.38,-.52],[0,-.62]],24,(a,i,j)=>i<6?tnt('#6b6780',(.8+.4*vn(a*2.5,i*1.1))):i===6?tnt('#cfd6ea'):i===7?tnt('#7fa7d6'):i===8?tnt('#e9ddf7'):tnt('#5b3a9c',lerp(.95,.4,(i-9)/3)),{m:[4,4,4,4,4,2,2,2,2,2,2,2,2],creux:[.6,.7,.8,.9,1,1,1,1,.95,.8,.6,.5,.45],f:(r0,h0,a,i,j)=>i<6?[r0*J[(j+i*5)%24]*(1+.04*sin(a*3)),h0*J[(j*3+i)%24]]:[r0*(1+.03*sin(a*3)),h0+.03*sin(a*4)]})),[...Array(34)].map((_,i)=>{const a=i*2.39996,d=sqrt((i+.4)/34),x=cos(a)*d*.72,z=sin(a)*d*.72,y=-.62+.62*Math.pow(d,2.2);return q(cri(i%3?'#6d38b8':'#3f86c4',i%3?'#ecd4ff':'#cdf4ff',x,y,z,.07+.03*hash(i,1),.24+.16*hash(i,2)-d*.06,-x*.75,-z*.75,i,.55))})]})(new THREE.Matrix4().compose(v3(0,.62,0),new THREE.Quaternion().setFromEuler(new THREE.Euler(.95,.15,0)),v3(1.08,1,1.02))),RK('#6b6780',.75,-.1,-.45,.55,.4,.45,0,72)""")

# --- occlusion : le grain suit une trame de 4 par 4 que le flou efface exactement (avant : rayures visibles sur les surfaces unies)
rep("o=0.,g=fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.005837)))+fr),j=g*6.283;","o=0.,g;{ivec2 q=ivec2(gl_FragCoord.xy)&3;int m=q.x^q.y;g=fract((float(((m&1)<<3)|((q.y&1)<<2)|(m&2)|((q.y&2)>>1))+.5)/16.+fr);}float j=g*6.283;")
rep("float k=exp(-float(i*i)*.22)*step(abs(P_(u).z-z),-.05*z+.08)+1e-4;","float k=(i*i==4?.5:1.)*step(abs(P_(u).z-z),-.05*z+.08)+1e-4;")
# la profondeur se lit au centre d'un pixel, jamais entre deux ; les plis doux du terrain ne comptent plus comme des creux
rep("vec3 P_(vec2 u){vec4 q=ip*vec4(u*2.-1.,texture2D(d,u).r*2.-1.,1.);return q.xyz/q.w;}","vec3 P_(vec2 u){vec2 s=vec2(textureSize(d,0));u=(floor(u*s+.25)+.5)/s;vec4 q=ip*vec4(u*2.-1.,texture2D(d,u).r*2.-1.,1.);return q.xyz/q.w;}")
rep("o+=max(dot(s,n)/(l+1e-4)-.1,0.)","o+=max(dot(s,n)/(l+1e-4)-.26,0.)*1.2")
# reflets dans l'eau : pas plus fins, départ changé à chaque image, et le reflet s'éteint en douceur là où la profondeur ne concorde plus
rep("float s=.35+.35*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583)))),s0=0.;for(int i=0;i<15;i++){vec3 p=w+rr*s;","float s=.22+.22*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583)))+uT*37.),s0=0.;for(int i=0;i<24;i++){vec3 p=w+rr*s;")
rep("vec2 ed=smoothstep(vec2(0.),vec2(.08),u)*smoothstep(vec2(0.),vec2(.08),1.-u);hit=ed.x*ed.y;","vec2 ed=smoothstep(vec2(0.),vec2(.08),u)*smoothstep(vec2(0.),vec2(.08),1.-u);hit=ed.x*ed.y*(1.-smoothstep(.12,.5+.06*s,abs(q.w-lz(texture2D(tQ,u).r))));")
rep("break;}s0=s;s*=1.42;}}","break;}s0=s;s*=1.27;}}")
rep("float s=1.6;for(int i=0;i<13;i++){vec3 p=w+rr*s;if(abs(p.x)>${HF-6}.||abs(p.z)>${HF-6}.)break;float hh=texelFetch(uH,ivec2((p.xz+${HF}.)/${CS}.+.5),0).r;if(hh>p.y+.1){","float s=1.1+.9*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583)))+uT*23.),s0=0.;for(int i=0;i<16;i++){vec3 p=w+rr*s;if(abs(p.x)>${HF-6}.||abs(p.z)>${HF-6}.)break;float hh=bsp(uNm,p.xz).z;if(hh>p.y+.1){for(int j=0;j<3;j++){float m=(s0+s)*.5;if(bsp(uNm,(w+rr*m).xz).z>w.y+rr.y*m+.1)s=m;else s0=m;}p=w+rr*s;hh=max(p.y,0.);")
rep("R,hit*2.);break;}s*=1.42;}}","R,hit*2.);break;}s0=s;s*=1.34;}}")
# --- entrées de grotte : de vrais blocs, dans la même pierre que les rochers
rep("o.push(rock(1,rc,cos(a)*3,sin(a)*3.6-.2,(i%2)*.4,1.35,1.3,1.5,out?'#7c9a5a':0,i+3))}","const e=hash(i,3)*.35;Q.push(roc(6,rc,cos(a)*(3+e*.3),sin(a)*(3.6+e*.4)-.2,(i%2)*.4-e*.5,(1.3+e)*(out?1:.82),(1.25+hash(i,8)*.4)*(out?1:.86),1.5+hash(i,5)*.4,out?'#7c9a5a':0,i+3))}")
rep("o.push(rock(1,rc,cos(a)*3.2,sin(a)*3-.3,-2.6,2.1,2,2,'#7c9a5a',i+20))}const m=mesh([o,","Q.push(roc(6,rc,cos(a)*3.2,sin(a)*3-.3,-2.6,2.1+hash(i,2)*.4,2,2+hash(i,4)*.5,'#7c9a5a',i+20))}{const g=mergeN(Q),w=new THREE.Mesh(g,nmat);g.applyMatrix4(m4.compose(v3(x,y,z),q4.setFromEuler(eu.set(0,ry,0)),v3(1,1,1)));g.computeBoundingSphere();w.castShadow=w.receiveShadow=true;scene.add(w)}const m=mesh([")
rep("const mouth=(c,x,y,z,ry,out)=>{const o=[],rc=c.c[0];","const mouth=(c,x,y,z,ry,out)=>{const Q=[],rc=c.c[0];")
# --- ruines : blocs usés et tambours cannelés, dans la pierre des rochers
rep("{const g=rock(1,hash(sd_,3)>.5?c1:c2,0,0,0,a*.62,b*.62,c*.62,tp,++sd_);","{const g=roc(4,hash(sd_,3)>.5?c1:c2,0,0,0,a*.62,b*.62,c*.62,tp,++sd_);")
rep("bx=(x,y,z,a,b,c,ry=0,tz=0)=>o.push(B(hash(++sd_,5)>.5?c1:c2,x,gy(x,z)+y,z,a,b,c,(hash(sd_,8)-.5)*.05,ry,tz+(hash(sd_,9)-.5)*.05))","bx=(x,y,z,a,b,c,ry=0,tz=0)=>{++sd_;o.push(pave(c1,c2,a*1.02,b*1.02,c*1.02,tp,sd_).applyMatrix4(m4.compose(v3(x,gy(x,z)+y,z),q4.setFromEuler(eu.set((hash(sd_,8)-.5)*.05,ry,tz+(hash(sd_,9)-.5)*.05)),v3(1,1,1))))}")
rep("o.push(Y(k%2?c1:c2,x+(hash(sd_,k)-.5)*.05,gy(x,z)+k*.7+.25,z,R_-(k%2)*.03,.68,R_-(k%2)*.03));","o.push(tamb(c1,c2,x+(hash(sd_,k)-.5)*.07,gy(x,z)+k*.7+.25,z,R_-(k%2)*.012,.7,tp,sd_*3+k+floor(x*7)));")
rep("o.push(B(c1,0,gy(0,0)+1.1,.02,.95,.14,.75,.35));col_.push([0,0,.55]);\n const m=mesh(o);m.position.set(r.x,r.y,r.z);m.rotation.y=r.ry;scene.add(m);m.visible=false;chunks.push([m,r.x,r.z]);r.m=m;","o.push(pave(c1,c1,.95,.14,.75,0,r.i+3).applyMatrix4(m4.compose(v3(0,gy(0,0)+1.1,.02),q4.setFromEuler(eu.set(.35,0,0)),v3(1,1,1))));col_.push([0,0,.55]);\n const m=new THREE.Mesh(mergeN(o),nmat);m.geometry.applyMatrix4(m4.compose(v3(r.x,r.y,r.z),q4.setFromEuler(eu.set(0,r.ry,0)),v3(1,1,1)));m.geometry.computeBoundingSphere();m.castShadow=m.receiveShadow=true;scene.add(m);m.visible=false;chunks.push([m,r.x,r.z]);r.m=m;")
# --- monuments : mêmes tirages au hasard (trois par bloc), donc mêmes emplacements ; blocs usés, statue drapée, moulin crépi, mousse en feuilles
rep("brk=(x,y,z,a,b,c,ry=0,tz=0)=>B(lr()>.5?SN1:SN2,x,y,z,a,b,c,(lr()-.5)*.05,ry,tz+(lr()-.5)*.04)","brk=(x,y,z,a,b,c,ry=0,tz=0)=>{const q=lr()>.5?1:0,u=(lr()-.5)*.05,w=(lr()-.5)*.04;return pave(q?SN1:SN2,q?'#959486':'#8d8d80',a,b,c,1,floor(ls_%9973),3).applyMatrix4(m4.compose(v3(x,y,z),q4.setFromEuler(eu.set(u,ry,tz+w)),v3(1,1,1)))},mous=(x,y,z,R_,n=8)=>tapis(5,'#3a6428','#6f9a42',n,R_,.5,0,.12).translate(x,y,z)")
rep("return{g:merge(q.p),c:q.c}})()),m=new THREE.Mesh(g.g,toon);","return{g:mergeN(q.p),c:q.c}})()),m=new THREE.Mesh(g.g,nmat);")
rep("E(MO,-1,3.5,-1.6,.8,.12,.5)]","mous(-1.1,3.2,-1.5,.8,9)]")
rep("E(MO,-1.9,.3,1.4,.6,.3,.6)]","mous(-2.2,.15,1.7,.8,9)]")
rep("E(MO,.3,.92,1.05,.8,.1,.35),E(MO,.3,5.6,-.1,.2,.06,.25)]","mous(.5,.95,1.05,.6,9),mous(1.6,.32,1.1,.5,6)]")
rep("E(MO,-4,7.7,.2,1.6,.12,.5)","mous(-4.4,7.2,.1,.9,9),mous(-2.4,7.2,-.1,.7,7)")
rep("K('#8d8f86',0,2.7,0,1.05,3.8,.95),Y('#9a9c92',0,4.1,0,.6,1,.5),E('#a5a79c',0,4.95,.05,.38,.44,.4),K('#8d8f86',0,5.25,-.06,.52,.9,.55,-.15),L('#9a9c92',[-.5,4.4,.1],[-1.05,5,.7],.17,.14),L('#9a9c92',[-1.05,5,.7],[-1.1,5.7,1.05],.14,.1)","""tour([[0,4.78],[.26,4.76],[.5,4.62],[.62,4.36],[.6,4.05],[.55,3.7],[.6,3.2],[.72,2.5],[.86,1.8],[.98,1.25],[1.05,.98],[1.02,.84]],44,(a,i,j)=>tnt('#94968b',.86+.2*vn(a*2,i*.6)),{m:4.45,creux:[1,1,1,1,1,1,1,1,1,.95,.8,.6],f:(r0,h0,a,i)=>{const k=sst(2,9,i);return[r0*(1+k*(.075*sin(a*11+i*.25)+.05*sin(a*5+1.3+i*.4))-(i>2&&i<6?.05*max(0,cos(a*2)):0)),h0-k*.05*sin(a*11)]}}),tour([[0,5.86],[.1,5.74],[.24,5.5],[.38,5.2],[.44,4.92],[.43,4.68],[.5,4.5],[.58,4.38],[.5,4.3]],32,(a,i,j)=>tnt('#8a8c82',.88+.18*vn(a*2+4,i*.7)),{m:4.45,tz:.05,f:(r0,h0,a,i)=>{const d=abs(((a+PI)%(PI*2))-PI),o=i>1&&i<6?sst(.95,.3,d):0;return[r0*(1-.42*o+.03*sin(a*7)),h0]}}),E('#4a4a44',0,4.92,.12,.24,.3,.2),tige([[-.42,4.5,.02,.23],[-.72,4.62,.3,.2],[-1,4.95,.65,.17],[-1.08,5.3,.92,.2],[-1.1,5.5,1.02,.13],[-1.1,5.72,1.06,.1]],9,'#94968b',{m:4,ct:.1,nc:4,cf:.12})""")
rep("L('#9a9c92',[.5,4.3,.1],[.75,3.3,.5],.16,.12)","tige([[.42,4.48,.02,.23],[.68,4.1,.12,.21],[.8,3.6,.3,.2],[.76,3.3,.5,.22],[.74,3.22,.58,.1],[.73,3.1,.66,.09]],9,'#94968b',{m:4,ct:.1,nc:4,cf:.12})")
rep("[0,1,2,3,4,5,6,7,8].map(j=>Y(j%2?'#d8cfba':'#c5bba4',0,-.8+j*.85,0,2.5-j*.13,.86,2.5-j*.13)),K('#7d4f3c',.15,7.5,0,1.9,1.7,1.9,.08)","""tour([[1.35,6.75],[1.62,6.72],[1.64,6.56],[1.42,6.44],...[...Array(14)].map((_,i)=>[1.46+i*.077,6.2-i*.54]),[2.78,-1.1]],40,(a,i,j)=>{const q=vn(a*1.9+3,i*.62)*.7+vn(a*6,i*1.9)*.3;return mel(tnt('#cfc5ae'),tnt('#8f8875'),sst(.52,.6,q+(i>13?.12:0))).map(v=>v*(.92+.14*hash(j,i)))},{m:4,creux:[1,1,.8,.6],f:(r0,h0,a,i,j)=>[r0*(1+.012*sin(a*5+i)+(i>4?.012*(hash(j,i)-.5):0)),h0]}),tour([...Array(17)].flatMap((_,i)=>{const t=i/17,R_=2.06*(1-t)**.92;return i>15?[[.05,8.42]]:[[max(.05,R_-.13),6.62+t*1.75+.1],[R_,6.62+t*1.75]]}).reverse(),30,(a,i,j)=>tnt('#6f4431',.62+.75*hash(j>>1,(33-i)>>1)),{x:.05,tx:.06,m:2,f:(r0,h0,a,i,j)=>[r0*(1+.03*(hash(j>>1,(33-i)>>1)-.5)),h0]})""")
rep("two_(k=>B('#7d5a3c',0,2.75,k*.55,2.7,.08,1.25,k*.55))","two_(k=>[...Array(8)].map((_,i)=>hash(i,k+3)<.06?0:B(['#7d5a3c','#8a6644','#6e4d33'][floor(hash(i,k+7)*3)],-1.19+i*.34,2.75+(hash(i,k+5)-.5)*.03,k*.55,.325,.06,1.25+hash(i,k+9)*.12,k*.55+(hash(i,k+2)-.5)*.04)))")
# --- campements : toiles tendues, foyer en pierres, caisses à lattes, drapeau qui flotte
rep("[[[-2,-.8,.4,'#b0a07c'],[1.9,-1.2,-.5,'#8f9a86']].map(([x,z,r,c],i)=>{const u=cos(r),w=sin(r),g=(a,b)=>[x+a*u+b*w,z-a*w+b*u];return[two_(k=>{const[q,s]=g(k*.62,0);return i&&k>0?B(c,q+.2,.2,s,1.6,.05,2.3,.1,r,.1):B(c,q,.85,s,.06,2,2.4,0,r,k*.62)}),L(","[[[-2,-.8,.4,'#b5ab93'],[1.9,-1.2,-.5,'#98a08f']].map(([x,z,r,c],i)=>{const u=cos(r),w=sin(r),g=(a,b)=>[x+a*u+b*w,z-a*w+b*u],h=(a,y,b)=>{const q=g(a,b);return[q[0],y,q[1]]},f=i?1.1:1.66;return[two_(k=>i&&k>0?nappe((U,V)=>{const e=.12+V*1.75,b=(U-.5)*2.3+.1*sin(V*5),q=g(e,b);return[q[0],.1+.95*max(0,1-V)**2.4*(1-U*.45)+.1*(.5+.5*sin(U*13+V*4))*(.5+.5*sin(V*9+U*3))+.06*sin(U*7),q[1]]},14,14,(U,V)=>tnt(c,(abs(U-.5)<.05||V>.95?.8:1)*(.82+.25*vn(U*4,V*4)))):pan(h(k*.02,1.68,-1.28),h(k*.02,f,1.28),h(k*1.22,.02,-1.2),h(k*1.22,.02,1.2),c,.13,i*3+k+2)),two_(k=>i&&k>0?0:two_(e=>[L(WD2,h(k*1.18,0,e*1.24),h(-k*.14,(e<0?1.68:f)+.2,e*1.24),.035),L('#b9a888',h(k*1.2,.05,e*1.1),h(k*1.75,-.02,e*1.3),.012),L(WD2,h(k*1.72,-.1,e*1.29),h(k*1.8,.16,e*1.31),.025)])),L(")
rep("R(SN2,cos(i*.785)*.62,.08,1.4+sin(i*.785)*.62,.18)","roc(3,SN2,cos(i*.785)*.62,.05,1.4+sin(i*.785)*.62,.2+.05*hash(i,3),.16,.17,0,i+31)")
rep("B(WD3,2.2,.3,1.6,.85,.6,.6,0,.4),B(WD3,2.6,.25,2.4,.6,.5,.55,.4,1)","caisse(2.2,.3,1.6,.85,.6,.6,0,.4,3),caisse(2.65,.3,2.45,.6,.5,.55,.3,1,5)")
rep("B('#c8553a',-2.75,2.2,1.6,.9,.6,.03,0,.2,-.1)","nappe((U,V)=>[-3.21+U*.95,2.52-V*.6-U*.12-.05*sin(U*6)*U,1.6-U*.22+.1*sin(U*7.5+V)*U],12,4,(U,V)=>tnt('#b8482f',.8+.25*vn(U*5,V*3)))")
rep("B(WD3,-2.4,.95,-.4,.6,.55,.5,0,.3)","caisse(-2.4,.95,-.4,.6,.55,.5,0,.3,8)")
# --- lumière renvoyée par le sol : elle suit la région où l'on marche, sans rester bloquée sur la précédente, et reste peu saturée
rep("atmU.uAx.value.x*2,skyU.wt.value,skyDm],n=performance.now();","atmU.uAx.value.x*2,skyU.wt.value,skyDm,...solC()],n=performance.now();")
rep("const gb=getB(P.x,P.z);gd.value.copy(PAL[gb]||PAL[1]).multiply(","gd.value.setRGB(solK[0],solK[1],solK[2]).multiply(")
rep(" const envUp=()=>{const sf=scene.fog.color,"," const solK=[],solC=()=>{const c=PAL[getB(P.x,P.z)]||PAL[1],m=(c.r+c.g+c.b)/3*.45,q=[c.r*.55+m,c.g*.55+m,c.b*.55+m];if(!solK.length)solK.push(...q);const w=hypot(P.x-solK.x,P.z-solK.z)<30?.03:1;solK.x=P.x;solK.z=P.z;for(let i=0;i<3;i++)solK[i]=lerp(solK[i],q[i],w);return[solK[0]*2,solK[1]*2,solK[2]*2]};\n const envUp=()=>{const sf=scene.fog.color,")
# --- ponton et épave : barque creuse, voile qui pend
rep("E(WD2,4.3,.16,2,1.25,.28,.55),E('#3a2c20',4.3,.33,2,1.05,.16,.4),two_(k=>L(WD3,[4.1,.45,2+k*.1],[4.9,.4,2+k*1.1],.03))","barque(4.3,.17,2),two_(k=>[L(WD3,[3.9,.42,2+k*.12],[5,.5,2+k*.95],.022),E(WD3,5.12,.51,2+k*1.05,.2,.02,.08)])")
rep("B('#cfc3a5',.35,3.7,.95,.05,1.5,2.1,.15,0,-.24)","nappe((U,V)=>[.62-V*.42+.22*sin(V*3+U*2)*sin(U*PI),4.42-V*(1.7+.5*sin(U*5+1)*U+.12*sin(U*23))-.12*sin(U*PI),-.05+U*2.15],14,10,(U,V)=>tnt('#b9b19c',(abs(U*4%1-.5)>.46?.78:1)*(.75+.35*vn(U*6,V*5))*(1-.35*sst(.6,1,V))))")
rep("K(SN1,k*1.1,2.4,4,.42,.6,.42)","tour([[.02,.62],[.12,.55],[.17,.42],[.13,.3],[.2,.24],[.38,.12],[.42,.04],[.42,-.06],[.34,-.12]],14,(a,i,j)=>tnt(SN1,.85+.2*hash(i,j)),{x:k*1.1,y:2.2,z:4,m:4.45,creux:[1,1,1,.8,.8,1,1,.8,.6]})")
# --- écran titre : l'heure du « Serveur en ligne » recule de vingt minutes, au soleil couchant plutôt qu'en pleine nuit
rep("c:[2.45,9.6,1.5,-.6,2.1,.8],j:.765,","c:[2.45,9.6,1.5,-.6,2.1,.8],j:.738,")
# --- Noël : un vrai épicéa enneigé, guirlande en spirale, boules brillantes au bout des branches, étoile en relief
rep("b=[Y('#6b4630',0,.7,0,.36,1.8,.36)],lt=[[],[],[]];","b=[],lt=[[],[],[]],gl=[],SH=8.2,SW=2.75,rs=y=>lerp(SW,.12,Math.pow(clamp((y-.95)/(SH-.95),0,1),.86));")
a=s.index("const T_=[[1.9,2.9,2.7]");b=s.index("  [[1.5,.6,.55,'#e8456b','#ffe08a']",a)
s=s[:a]+"""{const sp=sapin({g:77,h:SH,r:.24,w:SW*1.02,y0:.95,e:30,k1:'#143d2a',k2:'#2f6f46'}).filter(q=>q.userData.hi),q=new THREE.Mesh(mergeN(sp,0),nmat);q.castShadow=q.receiveShadow=true;q.customDepthMaterial=ombN;g.add(q);
   /* guirlande dorée et petites lampes : même spirale */const sr=t=>{const y=lerp(SH-.7,1.25,t),a=t*PI*13,R_=rs(y)*.8+.05*sin(t*160);return[cos(a)*R_,y+.05*sin(t*160+1),sin(a)*R_]};b.push(tige([...Array(150)].map((_,i)=>[...sr(i/149),.028+.02*(i%2)]),4,'#d9a93a',{m:2}));for(let i=0;i<74;i++){const[x,y,z]=sr((i+.5)/74);lt[i%3].push(E(XC[i*2%5],x*1.05,y-.05,z*1.05,.078,.095,.078))}
   for(let i=0;i<58;i++){const t=Math.pow((i+.5)/58,.72),y=lerp(SH-1,1.05,t),a=i*2.39996,R_=rs(y)*(.9+.1*hash(i,5)),z=.1+.055*hash(i,3);gl.push(E(['#c8202f','#d99a24','#2f6fb8','#c9d2da','#a3263c'][floor(hash(i,8)*5)],cos(a)*R_,y-z*1.2-.05,sin(a)*R_,z,z,z),Y('#d9b45a',cos(a)*R_,y-z*.2-.05,sin(a)*R_,z*.28,z*.3,z*.28))}
   const bm=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.16,metalness:.55});bm.onBeforeCompile=q=>atm(q);const gm=new THREE.Mesh(merge(gl),bm);gm.castShadow=true;g.add(gm)}
"""+s[b:]
rep("const m=mesh(b);g.add(m);const L_=lt.map(","const m=new THREE.Mesh(mergeN(b),nmat);m.castShadow=m.receiveShadow=true;g.add(m);const L_=lt.map(")
rep("st_=new THREE.Mesh(merge([0,1,2,3,4].map(i=>K('#ffe680',sin(i*1.2566)*.3,cos(i*1.2566)*.3,0,.17,.55,.1,0,0,-i*1.2566))),basic);st_.position.y=8.25;","st_=new THREE.Mesh(etoile('#ffcf4a',.52,.22,.13),new THREE.MeshStandardMaterial({vertexColors:true,roughness:.25,metalness:.6,emissive:0xffa820,emissiveIntensity:.55}));st_.material.onBeforeCompile=q=>atm(q);st_.position.y=8.42;")
rep("const L_=lt.map(l=>{const q=new THREE.Mesh(merge(l),basic);","const lm=new THREE.MeshBasicMaterial({vertexColors:true});lm.color.setScalar(3.2);const L_=lt.map(l=>{const q=new THREE.Mesh(merge(l),lm);")
# --- nuits un peu moins noires : on doit voir où l'on marche
rep("scene.environmentIntensity=ph?1:","scene.environmentIntensity=ph?1+.7*skyU.ng.value:")

precision highp sampler3D;uniform sampler3D n3;uniform sampler2D nT;uniform vec3 sd,sc;uniform float uT,wt,ng,fj,px;
 /* couche de cumulus entre 1,4 et 4,4 km. Chaque nuage est un dôme à base plate, gonflé de gros lobes, puis creusé de bourgeons de plus en plus fins */
 const float A0=1.4,A1=4.4,R=700.;/* planète rapetissée : les nuages plongent derrière l'horizon */
 float cov(vec2 p){float a=textureLod(nT,p*.021+vec2(uT*.00012,0.),0.).r,b=textureLod(nT,p.yx*.0083+.37,0.).r;return smoothstep(.665-wt*.54,1.06-wt*.45,a*.74+b*.42);}
 float gr(vec3 w,float c,float h,float l){float s=textureLod(n3,w*.17,max(l-2.5,0.)).r;return (c*1.3-h*1.-.2-.36*(1.-smoothstep(.08,.3,c))*(1.-wt)+(s-.52)*smoothstep(-.02,.26,c))*2.-(1.-smoothstep(0.,.05,h-.05*s-(.05+.1*wt)*(textureLod(nT,w.xz*.09+.3,0.).r-.35)))*3.4;}
 float dt(vec3 w,float d,float l){float e=textureLod(n3,w*.61+.3,max(l-.7,0.)).g*.65+textureLod(n3,w*1.63,max(l+.7,0.)).g*.25+textureLod(n3,w*4.1,max(l+2.,0.)).g*.1;d-=(1.06-e)*.8*(1.-smoothstep(.4,1.3,d));return clamp(d*8.,0.,1.);}
 float dn(vec3 p,float h,float l,bool f){float c=cov(p.xz);if(c<.01)return 0.;vec3 w=p+vec3(uT*.0045,0.,uT*.0016);float d=gr(w,c,h,l);if(d<=0.)return 0.;return f?dt(w,d,l):clamp((d-.2)*1.7,0.,1.);}
 float hg(float m,float g){return .0796*(1.-g*g)/pow(1.+g*g-2.*g*m,1.5);}
 void main(){float a=v.x*6.28318530718,y=v.y*v.y,cy=sqrt(max(1.-y*y,0.));vec3 d=vec3(cos(a)*cy,y,sin(a)*cy),L=ng>.5?-sd:sd;
 float b=R*y,t0=-b+sqrt(b*b+2.*R*A0+A0*A0),t1=min(-b+sqrt(b*b+2.*R*A1+A1*A1),t0+13.);vec3 C=vec3(0.);float T=1.,tc=t0;
 float mu=dot(d,L);/* soleil bas : là-haut l'air est mince, les nuages restent éclairés bien après le sol, et l'horizon embrasé les colore par-dessous */
 float lo=smoothstep(.36,.03,sd.y)*(1.-ng);vec3 S=sc*(1.-.45*ng)*(1.+2.4*lo),am=skyL(vec3(-sd.x,.55,-sd.z),sd)*(1.05+.5*lo)+skyL(vec3(sd.x,.03,sd.z),sd)*(.12+.2*lo);am=mix(am,vec3(dot(am,vec3(.25,.55,.2))),.42*(1.-ng))+S*.034*(1.-wt*.8)*(1.-ng);float ph0=hg(mu,.72)*.5+hg(mu,-.12)*.5,ph1=hg(mu,.35),ph2=.0796;
 if(t0<70.){float j=fract(52.9829189*fract(dot(gl_FragCoord.xy+floor(fj*64.)*5.588238,vec2(.06711056,.00583715)))),D=max((t1-t0)/34.,.09),F=max(D*.22,.03+t0*.0012),t=t0+j*D,got=0.;int fin=0,vide=0;
  for(int i=0;i<104;i++){if(t>t1||T<.015)break;vec3 p=d*t;float l=log2(max(t*px,1.)),al=length(p+vec3(0.,R,0.))-R,h=clamp((al-A0)/(A1-A0),0.,1.);
   /* grands pas dans le vide, petits pas dès qu'un nuage est proche */
   vec3 w=p+vec3(uT*.0045,0.,uT*.0016);float c=cov(p.xz),g=c<.01?-1.:gr(w,c,h,l);if(fin<1){if(g<-.06){t+=D;continue;}t=max(t-D*.8,t0);fin=1;vide=0;continue;}
   if(g<0.){if(++vide>5)fin=0;t+=F;continue;}vide=0;float k=dt(w,g,l);if(k<.004){t+=F;continue;}if(got<.5){got=1.;tc=t;}
   float od=0.,st=.05;vec3 lp=p;for(int n=0;n<5;n++){lp+=L*st;float lh=(length(lp+vec3(0.,R,0.))-R-A0)/(A1-A0);if(lh>1.)break;od+=dn(lp,lh,l+1.7,n<2)*st;st*=1.95;}od*=mix(5.,15.,smoothstep(.02,.42,c));/* bords minces : la lumière passe */
   /* sous un nuage, la lumière tombée d'en haut varie avec ce qu'il y a au-dessus : mamelons clairs et sombres */
   float ep=textureLod(nT,w.xz*.047+h*.05,0.).r*.6+textureLod(nT,w.zx*.17+h*.2,0.).r*.4,bs=mix(1.,mix(.72+.56*smoothstep(.34,.66,ep),.54+1.02*smoothstep(.32,.7,ep),wt),1.-smoothstep(.1,.42,h));
   vec3 J=(S*(exp(-od)*ph0*1.5+.62*exp(-od*.24)*ph1+.36*exp(-od*.09)*ph2)*1.12+am*(.58+.42*h)*(.58+.42*exp(-od*.2))*.78)*bs;float e=k*24.*F,Tk=exp(-e);C+=T*J*(1.-Tk);T*=Tk;t+=F*(1.+.6*(1.-T));}}
 T=max(T-.02,0.)/.98;
 /* voile de cirrus, très haut */
 {float tt=(-b+sqrt(b*b+2.*R*9.+81.));vec2 p=d.xz*tt;float n=texture2D(nT,p*vec2(.006,.017)+vec2(uT*.00008,0.)).r,m=texture2D(nT,p*vec2(.021,.05)+n*.08).r,m2=texture2D(nT,p*vec2(.05,.19)+m*.06).r,k=smoothstep(.55,1.05,n*.7+m*.34+m2*.18)*.4*smoothstep(.02,.2,y)*(1.-wt);C+=T*k*(S*(hg(mu,.55)*.5+.05)+am*.4);T*=1.-k*.55;}
 /* l'air voile aussi les nuages lointains */
 vec3 H=skyL(vec3(d.x,y,d.z),sd);float x=1.-exp(-tc*.026);C=mix(C,H*(1.-T),x);float f=smoothstep(.0004,.012,y);gl_FragColor=vec4(C*f,(1.-T)*f);}

/* ===== matière : cartes de relief, de rugosité et de creux, calculées par la carte graphique au chargement =====
   Une couche par matière : 0 herbe et terre, 1 pierre, 2 sable, 3 neige, 4 bois, 5 pelage, 6 métal, 7 tissu, 8 écorce, 9 falaise, 10 terre et gravier.
   r, g = pente, b = rugosité, a = hauteur */
const detT=(()=>{const Z=512,NL=11,rt=new THREE.WebGLRenderTarget(Z,Z,{depthBuffer:false}),o=new THREE.OrthographicCamera(-1,1,1,-1,0,1),s=new THREE.Scene(),l={value:0};
 const m=new THREE.ShaderMaterial({uniforms:{l},depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform float l;
 float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
 float n(vec2 u,vec2 p){u*=p;vec2 i=floor(u),f=fract(u);f=f*f*f*(f*(f*6.-15.)+10.);vec2 a=mod(i,p)+p*1.7,b=mod(i+1.,p)+p*1.7;return mix(mix(h1(a),h1(vec2(b.x,a.y)),f.x),mix(h1(vec2(a.x,b.y)),h1(b),f.x),f.y);}
 float fb(vec2 u,vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=n(u,p)*a;a*=.52;p*=2.;}return s;}
 float rd(vec2 u,vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=(1.-abs(n(u,p)*2.-1.))*a;a*=.5;p*=2.;}return s;}
 vec2 vo(vec2 u,vec2 p){u*=p;vec2 i=floor(u),f=fract(u);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y),c=mod(i+g,p)+p*2.3,q=g+vec2(h1(c),h1(c+71.7))-f;float d=dot(q,q);if(d<a){b=a;a=d;}else b=min(b,d);}return sqrt(vec2(a,b));}
 /* cassures : des pans plats, chacun incliné à sa façon, qui se rejoignent en arêtes */
 float pan(vec2 u,vec2 p,float k,float t){u*=p;vec2 i=floor(u),f=fract(u);float s=0.,w=0.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y),c=mod(i+g,p)+p*2.3,q=f-g-vec2(h1(c),h1(c+71.7));float e=exp(-k*dot(q,q));s+=e*(h1(c+13.1)+dot(q,vec2(h1(c+5.3),h1(c+9.1))-.5)*t);w+=e;}return s/w;}
 /* fissure : la ligne où un bruit passe par sa moitié, présente par endroits seulement */
 float fis(vec2 u,vec2 p,float w){vec2 z=u+.1*vec2(n(u+.13,vec2(5.)),n(u+.71,vec2(5.)))+.035*vec2(n(u,vec2(17.)),n(u+.4,vec2(17.)));vec2 c=vo(z,p);return (1.-smoothstep(0.,w,c.y-c.x))*smoothstep(.45,.62,n(u+.61,vec2(6.)));}
 float H(vec2 u){vec2 w=u+.03*vec2(n(u,vec2(6.)),n(u+.37,vec2(6.)));
  if(l<.5){/* brins couchés les uns sur les autres, sur une terre grumeleuse */float hh=fb(w,vec2(14.))*.3+n(u,vec2(150.))*.06;for(int q=0;q<4;q++){float P=q<2?34.:50.;vec2 z=u*P+float(q)*.37,i0=floor(z);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 c=i0+vec2(x,y),m=mod(c,P)+float(q)*41.3,o=c+vec2(h1(m),h1(m+17.1)),d=z-o;float a=h1(m+5.7)*6.2832;vec2 e=vec2(cos(a),sin(a));float L=dot(d,e),b=dot(d,vec2(-e.y,e.x))+L*L*(h1(m+9.)-.5)*.9,W=.08*(1.-abs(L)*.95);if(abs(L)<.95&&abs(b)<W){float r=1.-b*b/(W*W);hh=max(hh,.34+.42*h1(m+3.3)+.2*r-abs(L)*.12);}}}return hh;}
  if(l<1.5){vec2 z=u+.022*vec2(fb(u,vec2(9.)),fb(u+.5,vec2(9.)));vec2 g=vo(z,vec2(38.));return .4*pan(z,vec2(4.),24.,2.6)+.2*pan(z+.31,vec2(11.),22.,2.4)+.2*fb(z*1.+.2,vec2(13.))+.1*n(z,vec2(97.))+.06*n(z+.2,vec2(190.))-.16*fis(u,vec2(3.),.05)-.08*fis(u+.2,vec2(8.),.06)-.09*(1.-smoothstep(.0,.34,g.x))*step(.6,h1(floor(z*38.)))+.1;}
  if(l<2.5){float q=u.y*9.+(fb(u,vec2(3.))-.5)*3.4+(n(u+.3,vec2(7.))-.5)*.8,s=fract(q);s=s<.68?s/.68:(1.-s)/.32;return .3+.26*s*s*(3.-2.*s)*(.5+.9*n(u+.7,vec2(5.)))+.2*fb(w,vec2(12.))+.17*n(u,vec2(230.));}
  if(l<3.5)return .75*fb(w,vec2(5.))+.16*n(u,vec2(150.))+.1*n(u,vec2(70.));
  if(l<4.5){float g=n(u,vec2(3.,2.))*.09;vec2 k=vec2(u.x+g,u.y);return .5*rd(k,vec2(16.,2.))+.3*n(k,vec2(90.,5.))+.25*fb(k,vec2(34.,3.));}
  if(l<5.5){float g=(n(u,vec2(5.))-.5)*.11;return .5*n(vec2(u.x+g,u.y),vec2(110.,13.))+.34*n(vec2(u.x-g*.6,u.y+.4),vec2(64.,9.))+.3*fb(u,vec2(9.));}
  if(l<6.5)return .5*fb(w,vec2(7.))+.12*n(u,vec2(4.,190.))+.06*n(u,vec2(210.,6.));
  if(l<7.5){vec2 q=u*64.;float k=mod(floor(q.x)+floor(q.y),2.);vec2 f=abs(fract(q)-.5)*2.;return .35+.4*(k>.5?1.-f.x*f.x:1.-f.y*f.y)+.3*fb(u,vec2(10.));}
  if(l<8.5){/* écorce : plaques allongées séparées par des sillons */vec2 k=vec2(u.x+.05*n(u,vec2(4.,3.))+.018*n(u,vec2(13.,9.)),u.y);vec2 c=vo(k,vec2(13.,4.)),e=vo(k+.4,vec2(24.,7.));return .5*smoothstep(.02,.42,c.y-c.x)+.2*smoothstep(0.,.35,e.y-e.x)+.2*fb(k,vec2(38.,7.))+.1*n(u,vec2(120.,40.));}
  if(l<9.5){/* falaise : bancs superposés, découpés en blocs aux joints décalés, puis éclatés en pans */vec2 z=u+.034*(vec2(fb(u,vec2(5.)),fb(u+.5,vec2(5.)))-.5)+.007*(vec2(n(u,vec2(31.)),n(u+.4,vec2(31.)))-.5);
   float q=z.y*7.+(fb(u,vec2(2.,3.))-.5)*1.5,i=mod(floor(q),7.),f=fract(q),P=3.+floor(h1(vec2(i,4.))*5.),x=z.x*P+h1(vec2(i,9.))+(f-.5)*(h1(vec2(i,6.))-.5)*.5,j=mod(floor(x),P),e=fract(x);vec2 B=vec2(j+i*11.,i+2.);
   float gx=min(e,1.-e)/P,gy=min(f,1.-f)/7.,jo=smoothstep(.55,.35,n(u+.23,vec2(7.)));gx=mix(gx,.05,jo*.8);
   return .2+.26*h1(B)+.22*((e-.5)*(h1(B+3.1)-.5)+(f-.5)*(h1(B+7.7)-.3))+.19*pan(z,vec2(9.,13.),26.,2.8)+.1*pan(z+.37,vec2(23.,31.),24.,2.6)+.2*fb(z+.3,vec2(11.,15.))+.07*n(z,vec2(140.))-.17*(1.-smoothstep(.0,.011+.012*n(u,vec2(19.)),gy))-.13*(1.-smoothstep(.0,.008+.01*n(u+.6,vec2(23.)),gx))-.05*fis(u+.3,vec2(5.,7.),.045);}
  /* terre : grumeaux et graviers à demi enfoncés */
  float hh=.4*fb(w,vec2(9.))+.1*n(u,vec2(120.));for(int q=0;q<3;q++){float P=q<1?15.:q<2?29.:53.;vec2 z=u*P+float(q)*.43,i0=floor(z);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 c=i0+vec2(x,y),m=mod(c,P)+float(q)*37.7;if(h1(m+2.9)>(q<1?.3:.55))continue;vec2 d=z-c-vec2(h1(m),h1(m+17.1));float a=h1(m+5.7)*6.2832,R=.2+.24*h1(m+8.8);d=vec2(dot(d,vec2(cos(a),sin(a))),dot(d,vec2(-sin(a),cos(a)))*1.45)/R;float k=dot(d,d)+.25*(n(u,vec2(P*3.))-.5);if(k<1.)hh=max(hh,.3+.42*sqrt(1.-max(k,0.))*(.6+.4*h1(m+1.1)));}}return hh;}
 void main(){float e=1./512.,h=H(v),k=l<.5?1.35:l<1.5?3.4:l<2.5?3.:l<3.5?3.4:l<4.5?3.2:l<5.5?2.6:l<6.5?1.6:l<7.5?1.8:l<8.5?2.6:l<9.5?3.8:2.4;vec2 d=vec2(H(v-vec2(e,0.))-H(v+vec2(e,0.)),H(v-vec2(0.,e))-H(v+vec2(0.,e)))*k;
  /* roche : les pans inclinés portent la lumière, les fissures n'en sont que le bord. On lit la pente sur trois texels, puis on relève les faibles et on contient les fortes */
  if(l>.5&&l<1.5||l>8.5&&l<9.5){float E=3.*e;vec2 w=vec2(H(v-vec2(E,0.))-H(v+vec2(E,0.)),H(v-vec2(0.,E))-H(v+vec2(0.,E)))*k/3.;d=w*3.4/(1.+5.*length(w))+.3*(d-w);}
  float r=l<2.5&&l>1.5||l<.5?.5+(n(v,vec2(90.))-.5)*.7:l>5.5&&l<6.5?.35+.6*fb(v,vec2(9.)):.85-.7*h;gl_FragColor=vec4(clamp(d*.5+.5,0.,1.),clamp(r,0.,1.),clamp(h,0.,1.));}`}),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;s.add(q);
 const d=new Uint8Array(Z*Z*4*NL),b=new Uint8Array(Z*Z*4);for(let i=0;i<NL;i++){l.value=i;ren.setRenderTarget(rt);ren.render(s,o);ren.readRenderTargetPixels(rt,0,0,Z,Z,b);d.set(b,i*Z*Z*4)}ren.setRenderTarget(null);rt.dispose();m.dispose();
 const t=new THREE.DataArrayTexture(d,Z,Z,NL);t.format=THREE.RGBAFormat;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;return t})();

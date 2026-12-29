import subprocess,re,json
R='/home/user/ile-des-brumals';D='/tmp/claude-0/s/766091449422/scratchpad/dev/'
s=subprocess.run(['git','-C',R,'show','be7b166:ile-des-brumals/index.html'],capture_output=True,check=True).stdout.decode()
rd=lambda f:open(D+f).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:140]);s=s.replace(a,b)
def cut(a,b,new,inc=False):
    """remplace de l'ancre a (incluse) à l'ancre b (exclue sauf inc)"""
    global s
    assert s.count(a)==1,(s.count(a),a[:120]);i=s.index(a);j=s.index(b,i+1)
    if inc:j+=len(b)
    s=s[:i]+new+s[j:]
# --- matières
cut("/* ===== matière : cartes de relief","/* projection selon les deux faces dominantes",rd('det.js'))
cut("/* projection selon les deux faces dominantes","const toon=pbr(0)",rd('mat.js'))
# --- terrain
cut("const TERF=","/* herbe par secteur : densité",rd('terr.js'))
rep("TC=new Float32Array(W1*W1*3);","TC=new Float32Array(W1*W1*3),GCf=new Float32Array(W1*W1*3),tg=new THREE.Color();")
rep("tc.multiplyScalar(.86+.28*fbm(x*.05,z*.05,2)).lerp(ROC[b],rk);","tc.multiplyScalar(.86+.28*fbm(x*.05,z*.05,2));tg.copy(tc);tc.lerp(ROC[b],rk);")
rep("tc.multiplyScalar(clamp(1-av*.05,.66,1.12))}\n  if(h<2.6&&(b<3||b===7||b===8||b>11&&b!==18&&b!==21))tc.lerp(SAB,sst(2.6,1.2,h)||(h<1.2?1:0));if(h<0)tc.lerp(FON,sst(0,-7,h)||(h<-7?1:0));","tc.multiplyScalar(clamp(1-av*.05,.66,1.12))}\n  for(const q of[tc,tg]){if(h<2.6&&(b<3||b===7||b===8||b>11&&b!==18&&b!==21))q.lerp(SAB,sst(2.6,1.2,h)||(h<1.2?1:0));if(h<0)q.lerp(FON,sst(0,-7,h)||(h<-7?1:0))}")
rep("if(ar<24)tc.lerp(ROC[b],.45);\n","if(ar<24){tc.lerp(ROC[b],.45);tg.lerp(ROC[b],.45)}tg.toArray(GCf,o*3);\n")
rep("/* la vérification bloquante de chaque effet",rd('terr2.js')+"/* la vérification bloquante de chaque effet")
cut("  s.fragmentShader='varying vec3 vW;uniform sampler2D uCh,nT;","\n for(let tk=0;",rd('terr3.js').rstrip('\n'))
# --- végétation
cut("const leafT=(()=>{","/* version allégée d'une forme",rd('atlas.js')+rd('veg.js')+rd('orne.js'))
rep("const p=g.attributes.position,q=g.attributes.normal,ix=g.index?.array,n=ix?ix.length:p.count;if(n<900||!q)return m[N]=g;","const p=g.attributes.position,q=g.attributes.normal,uA=g.attributes.uv,ix=g.index?.array,n=ix?ix.length:p.count;if(n<900||!q||g.userData.cd)return m[N]=g;")
rep("+floor((p.getZ(i)-b.min.z)/s))*6+d;let v=M.get(k);","+floor((p.getZ(i)-b.min.z)/s))*6+d+(uA?floor(uA.getX(i)+.02)*2e6:0);let v=M.get(k);")
cut("function mergeN(l,lo,cd){","const two_=f=>","""/* une espèce en un seul maillage. lv : 0 de près, 1 allégé, 2 pour les ombres */
function mergeN(l,lv=0){l=l.flat(8).filter(Boolean);const os=l.some(q=>q.userData.sh);l=l.filter(q=>{const u=q.userData;return lv===0?!u.lo&&!u.sh:lv===1?!u.hi&&!u.sh:!u.hi&&(u.sh||!u.card||!os)});const g=merge(l),u=[];let cd=0;for(const q of l){const w=q.attributes.uv;cd|=q.userData.card?1:0;if(w&&(q.userData.card||w.getX(0)>1.5))for(const e of w.array)u.push(e);else for(let i=0,n=q.attributes.position.count;i<n;i++)u.push(q.userData.m||2,1)}g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.userData.cd=cd;return g}
""")
rep("const NT={\n","/* buisson : quelques tiges et des bouquets serrés jusqu'au sol */\nconst BUI=(k1,k2)=>arbre({g:73,h:.2,r:.045,nt:2,nr:5,ev:0,cy:.36,rx:.62,ry:.42,n:13,nc:9,pr:.26,L:.4,c:[4,5],k1,k2,b1:'#4a3a28',a0:-1,bas:-.25,creux:.55,dr:.1});\nconst NT={\n")
for l in rd('nt.js').splitlines():
    k=l.strip().split(':')[0];m=re.findall(r'^ '+k+r':\{n:.*$',s,re.M);assert len(m)==1,(k,len(m));s=s.replace(m[0],l)
rep("g:[leafs(t==='sylve'?'#2f6b3a':'#3f8c46',t==='sylve'?'#417f45':'#56a34d',[[0,.4,0,.62],[.45,.3,.2,.42],[-.4,.32,-.15,.45]]),","g:[t==='sylve'?BUI('#24421f','#446228'):BUI('#2f4d1f','#5a7a30'),")
rep("[-.55,.5,-.1]].map(p=>E(BER[t][1],...p,.1))]}","[-.55,.5,-.1]].map(p=>Ed(BER[t][1],p[0],p[1]*.92,p[2],.075))]}")
# physique : hauteurs d'origine
tops=json.loads(json.loads(rd('../bench/tops.txt'))['r']);T={k:v[0] for k,v in tops.items()}
rep("const ZN=36,","/* les formes ont changé, pas le monde : la suite du hasard et les hauteurs où l'on se pose restent celles d'avant */\nsd=-1481890821;const TOPS="+json.dumps(T,separators=(',',':')).replace('"','')+";\nconst ZN=36,")
rep("(()=>{const g=n.im.userData.hi;if(!g.boundingBox)g.computeBoundingBox();return n.y+g.boundingBox.max.y*n.s*","(()=>{const g=n.im.userData.hi;if(!g.boundingBox)g.computeBoundingBox();return n.y+(TOPS[n.t]??g.boundingBox.max.y)*n.s*")
a=" const geos={},geoL={},geoC={},geoF={};for(const t in NT){";i=s.index(a);j=s.index("\n",i)
s=s[:i]+""" const geos={},geoL={},geoS={};for(const t in NT){const G_=[0,1,2].map(v=>mergeN(NT[t].g,v));/* un rocher garde exactement la hauteur sur laquelle on marche */if(TOPS[t]&&NT[t].r&&NT[t].tool!=='hache'){G_[0].computeBoundingBox();const k=TOPS[t]/G_[0].boundingBox.max.y;if(k>.6&&k<1.6)for(const g of G_){const p=g.attributes.position;for(let i=0;i<p.count;i++)if(p.getY(i)>0)p.setY(i,p.getY(i)*k);g.boundingBox=null}}[geos[t],geoL[t]]=G_.map(packG);geoS[t]=G_[2].userData.cd?packG(G_[2]):lowG(packG(G_[2]),17)}"""+s[j:]
rep("im.userData.f1=geoF[G1]||lowG(geoL[G1],13);im.userData.f2=lowG(geoC[G1]||geoL[G1],geoC[G1]?12:8);","im.userData.f1=lowG(geoL[G1],13);im.userData.f2=lowG(geoL[G1],8);")
rep("sm=new THREE.InstancedMesh(lowG(geoC[G1]||geoL[G1],17),nmat,N_);","sm=new THREE.InstancedMesh(arbT(t)?geoS[t]:lowG(geoS[t],15),nmat,N_);sm.customDepthMaterial=arbT(t)?ombA:ombN;")
exec(rd('build2.py'))
exec(rd('build3.py'))
exec(rd('build4.py'))
exec(rd('build5.py'))
exec(rd('build6.py'))
open(R+'/ile-des-brumals/index.html','w').write(s);print('ok',len(s))

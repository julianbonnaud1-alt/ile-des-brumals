(async()=>{qm=2;setQ();if(!playing)startGame(0);P.s.avd=1;P.s.sta=1;menu=null;tod=.42;const pr=ren.properties,seen=new Set(ren.info.programs.map(p=>p.cacheKey)),R=[];
const who=k=>{for(const root of [scene]){let f=null;root.traverse(o=>{if(f||!o.material)return;for(const m of [].concat(o.material)){const pp=pr.get(m).programs;if(pp&&pp.has(k)){let n=[],q=o;for(let i=0;i<4&&q;i++,q=q.parent)n.push(q.name||q.type);f=o.type+(o.isInstancedMesh?'I':'')+' '+m.type+' '+Object.keys(o.geometry.attributes).join(',')+' side'+m.side+' tr'+(+m.transparent)+' rs'+(+o.receiveShadow)+' << '+n.join('/')}}});if(f)return f}return '?'};
const go=(k,f)=>{try{f()}catch(e){R.push([k,'ERR '+e.message])}step(1/60);FX.render();step(1/60);FX.render();for(const p of ren.info.programs)if(!seen.has(p.cacheKey)){seen.add(p.cacheKey);{const w=who(p.cacheKey);if(k!=='pos')R.push([k,p.name,w,w==='?'?p.cacheKey.slice(0,24)+' … '+p.cacheKey.slice(-40):''])}}};
const at=(x,z)=>{P.x=x;P.z=z;P.y=getH(x,z)+.02;lod(x,z,true)};
go('pos',()=>at(60,217));go('rendu',()=>{});
const V=[['creatures',()=>{let k=0;for(const n of Object.keys(SP).slice(0,6)){const c=spawn(n,3,P.x-3+k++,P.z+6);}}],
['effets',()=>{const y=P.y+1;burst(P.x,y,P.z+3,'#fff',8);puff(P.x,y,P.z+3,'#fff');spark(P.x,y,P.z+3,'#fff');flash(P.x,y,P.z+3,'#fff')}],
['pluie',()=>{WX.w=1;WX.on=1}],['nuit',()=>{WX.w=0;WX.on=0;tod=.95}],['jour',()=>{tod=.42}],
['pieces',()=>{let i=0;for(const k in IT)if(IT[k].p){try{addS({t:k,x:P.x-10+i%10*2,y:getH(P.x-10+i%10*2,P.z+4+(i/10|0)*2),z:P.z+4+(i/10|0)*2,r:0});i++}catch(e){R.push(['p '+k,e.message])}}}],
['outils',()=>{let i=0;for(const k in IT)if(!IT[k].p&&i<1){}}],
['main',()=>{P.fp=true;}],['main2',()=>{P.fp=false}],
['cible',()=>{const c=cs.find(c=>c.team!==1);if(c){c.tgt=P;P.hp=99}}],
['village',()=>{const h=HBV[0];at(h.x+4,h.z+4)}],['mer',()=>{at(-1400,0)}],['iles',()=>{P.y=getH(P.x,P.z)+60}],
['jungle',()=>at(-535,186)],['neige',()=>{const n=nodes.find(n=>n.t==='sapin'||n.t==='pin');if(n)at(n.x+3,n.z)}],
['grotte',()=>{const c=CVA[0];at(c.rooms[1].x,c.rooms[1].z)}],['sortie',()=>at(60,217)],['donjon',()=>{dunEnter(0)}]];
for(const[k,f]of V)go(k,f);return JSON.stringify([ren.info.programs.length,R])})()
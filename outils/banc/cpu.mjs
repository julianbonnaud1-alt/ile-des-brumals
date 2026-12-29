// cpu.mjs port qm n : profil CPU d'une marche (hors chargement)
import{createRequire}from'module';const {chromium}=createRequire(import.meta.url)('playwright');
const p=+process.argv[2],Q=+(process.argv[3]??2),N_=+(process.argv[4]??150),S='/tmp/claude-0/s/766091449422/scratchpad';
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const ctx=await br.newContext({viewport:{width:200,height:112},locale:'fr-FR'});const pg=await ctx.newPage();
await pg.route('**/*',async rt=>{const u=rt.request().url();if(u.startsWith('http://127.0.0.1:'))return rt.continue();if(/three\.module\.min\.js/.test(u))return rt.fulfill({path:S+'/npm/three/package/build/three.module.min.js',contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}});return rt.abort()});
await pg.addInitScript(()=>{window.WebSocket=class extends EventTarget{constructor(u){super();this.readyState=0}send(){}close(){}}});
await pg.goto(`http://127.0.0.1:${p+1}/index.html#dev`);while(!await pg.evaluate(()=>!!window.__ev))await new Promise(r=>setTimeout(r,200));
await pg.evaluate(Q=>__ev(`qm=${Q};setQ();startGame(0);WX.on=0;P.s.avd=1;P.s.sta=1;menu=null;P.x=60;P.z=217;P.y=getH(60,217)+.02;cy=.6;cp=-.12;tod=.42;lod(P.x,P.z,true);for(let i=0;i<10;i++){step(1/30);FX.render()}`),Q);
await pg.evaluate(()=>{__ev("noLock=true;if(menu)open('')");dispatchEvent(new KeyboardEvent('keydown',{code:'KeyW',key:'KeyW',bubbles:true}))});
const c=await ctx.newCDPSession(pg);await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{interval:500});await c.send('Profiler.start');
const r=await pg.evaluate(async n=>{window.__F=__ev("(()=>{const a=performance.now();step(1/30);const b=performance.now();FX.render();return[b-a,performance.now()-b]})");const A=[],B=[];const x0=__ev('[P.x,P.z]');for(let i=0;i<n;i++){const[a,b]=__F();A.push(a);B.push(b);await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)))}const m=a=>{a=[...a].sort((x,y)=>x-y);return['méd',a[a.length>>1],'95%',a[Math.floor(a.length*.95)],'max',a.at(-1)].map(v=>v.toFixed?+v.toFixed(1):v).join(' ')};return{logique:m(A),rendu:m(B),de:x0,a:__ev('[P.x,P.z]'),menu:__ev('menu')}},N_);
const{profile}=await c.send('Profiler.stop');await br.close();console.log(p,'qm',Q,JSON.stringify(r));
const N=new Map(profile.nodes.map(n=>[n.id,n])),self=new Map();profile.samples.forEach((s,i)=>self.set(s,(self.get(s)||0)+profile.timeDeltas[i]/1e3));
const par=new Map();for(const n of profile.nodes)for(const k of n.children||[])par.set(k,n.id);
const nm=n=>`${n.callFrame.functionName||'(anon)'}@${n.callFrame.url.split('/').pop().slice(0,9)}:${n.callFrame.lineNumber+1}:${n.callFrame.columnNumber}`;
const A=new Map(),B=new Map();for(const[id,ms]of self){const n=N.get(id);A.set(nm(n),(A.get(nm(n))||0)+ms);const seen=new Set();for(let q=id;q;q=par.get(q)){const k=nm(N.get(q));if(!seen.has(k)){seen.add(k);B.set(k,(B.get(k)||0)+ms)}}}
const top=(M,k)=>[...M].sort((a,b)=>b[1]-a[1]).slice(0,k).map(([a,b])=>`${(b/N_).toFixed(2)} ${a}`).join('\n');console.log('SOI ms/image\n'+top(A,26));console.log('CUMUL\n'+top(B,44));

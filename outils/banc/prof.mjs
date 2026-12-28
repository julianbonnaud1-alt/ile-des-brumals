// prof.mjs port : profil CPU du chargement
import{createRequire}from'module';const {chromium}=createRequire(import.meta.url)('playwright');import fs from'fs';
const p=+process.argv[2],S='/tmp/claude-0/s/766091449422/scratchpad';
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const ctx=await br.newContext({viewport:{width:1280,height:720},locale:'fr-FR'});const pg=await ctx.newPage();
await pg.route('**/*',async rt=>{const u=rt.request().url();if(u.startsWith('http://127.0.0.1:'))return rt.continue();if(/three\.module\.min\.js/.test(u))return rt.fulfill({path:S+'/npm/three/package/build/three.module.min.js',contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}});return rt.abort()});
await pg.addInitScript(()=>{window.WebSocket=class extends EventTarget{constructor(u){super();this.readyState=0}send(){}close(){}}});
const c=await ctx.newCDPSession(pg);await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{interval:2000});await c.send('Profiler.start');const t=Date.now();
await pg.goto(`http://127.0.0.1:${p+1}/index.html#dev`);while(!await pg.evaluate(()=>!!window.__ev))await new Promise(r=>setTimeout(r,200));console.log(p,'chargement',(Date.now()-t)/1000);
const{profile}=await c.send('Profiler.stop');await br.close();
const N=new Map(profile.nodes.map(n=>[n.id,n])),self=new Map();profile.samples.forEach((s,i)=>self.set(s,(self.get(s)||0)+profile.timeDeltas[i]/1e3));
const par=new Map();for(const n of profile.nodes)for(const k of n.children||[])par.set(k,n.id);
const nm=n=>`${n.callFrame.functionName||'(anon)'}@${n.callFrame.url.split('/').pop().slice(0,14)}:${n.callFrame.lineNumber+1}`;
const A=new Map(),B=new Map();for(const[id,ms]of self){const n=N.get(id);A.set(nm(n),(A.get(nm(n))||0)+ms);const seen=new Set();for(let q=id;q;q=par.get(q)){const k=nm(N.get(q));if(!seen.has(k)){seen.add(k);B.set(k,(B.get(k)||0)+ms)}}}
const top=(M,k)=>[...M].sort((a,b)=>b[1]-a[1]).slice(0,k).map(([a,b])=>`${(b/1e3).toFixed(2)}s ${a}`).join('\n');console.log('SOI\n'+top(A,22));console.log('CUMUL\n'+top(B,40));

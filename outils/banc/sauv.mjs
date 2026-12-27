import{createRequire}from'module';const require=createRequire('/tmp/');let pw;try{pw=require('playwright')}catch(e){pw=createRequire('/usr/lib/node_modules/')('playwright')}
const q=(p,js)=>fetch('http://127.0.0.1:'+p,{method:'POST',body:JSON.stringify({js})}).then(r=>r.json());
const sv=(await q(9100,'localStorage.getItem("brumals1")')).r;console.log('sauvegarde',sv.length);
const br=await pw.chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const ctx=await br.newContext({viewport:{width:1280,height:720},locale:'fr-FR'});const pg=await ctx.newPage();const log=[];pg.on('pageerror',e=>log.push('ERR '+e.message));pg.on('console',m=>{if(m.type()=='error')log.push(m.text().slice(0,200))});
await pg.route('**/*',async rt=>{const u=rt.request().url();if(u.startsWith('http://127.0.0.1:'))return rt.continue();if(/three\.module\.min\.js/.test(u))return rt.fulfill({path:'/tmp/claude-0/s/766091449422/scratchpad/npm/three/package/build/three.module.min.js',contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}});return rt.abort()});
await pg.addInitScript(()=>{window.WebSocket=class extends EventTarget{constructor(u){super();this.url=u;this.readyState=0}send(){}close(){this.readyState=3}}});
await pg.addInitScript(s=>localStorage.setItem('brumals1',s),sv);await pg.goto('http://127.0.0.1:9201/index.html#dev');await pg.waitForFunction(()=>!!window.__ev,null,{timeout:90000});
const S=JSON.parse(sv);console.log('attendu',JSON.stringify({x:S.P?.x??S.x,z:S.P?.z??S.z,inv:S.P?.inv??S.inv}).slice(0,300));
console.log(await pg.evaluate(()=>__ev("(()=>{startGame(0);const a=[P.x.toFixed(1),P.z.toFixed(1),JSON.stringify(P.inv),tod.toFixed(3)];for(let i=0;i<600;i++)step(1/30);return JSON.stringify([a,'apres 20 s',P.x.toFixed(1),P.z.toFixed(1),(P.y-getH(P.x,P.z)).toFixed(2),P.hp,cs.length])})()")));
console.log('journal',log.join(' | ')||'vide');await br.close();

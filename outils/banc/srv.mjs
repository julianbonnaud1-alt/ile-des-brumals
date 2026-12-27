// banc de prises de vue : garde le jeu ouvert et execute des commandes. node srv.mjs <port> <dossier du jeu> [w] [h]
import http from 'http';import fs from 'fs';import path from 'path';import {createRequire} from 'module';
const require=createRequire(import.meta.url);const {chromium}=require('playwright');
const [,,port,dir,W='1280',H='720',touch='']=process.argv,root=path.resolve(dir),S='/tmp/claude-0/s/766091449422/scratchpad';
const mime={html:'text/html;charset=utf-8',js:'text/javascript',png:'image/png',jpg:'image/jpeg',webmanifest:'application/json'};
const web=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split(/[?#]/)[0]);if(p==='/')p='/index.html';const f=path.join(root,p);if(!f.startsWith(root)||!fs.existsSync(f)){r.writeHead(404);return r.end()}
 let b=fs.readFileSync(f);if(p==='/index.html'){let s=b.toString();const k='requestAnimationFrame(loop);cInit();';if(!s.includes(k))throw 'hook';b=s.replace(k,'window.__ev=s=>eval(s);window.devHold=1;'+k).replace("navigator.serviceWorker","navigator.__sw")}
 r.writeHead(200,{'content-type':mime[p.split('.').pop()]||'application/octet-stream','cache-control':'no-store'});r.end(b)}).listen(+port+1);
const LA={args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-gpu-vsync','--autoplay-policy=no-user-gesture-required']};let br=await chromium.launch(LA);
let ctx,page,log=[];
async function open(){if(!br.isConnected()){br=await chromium.launch(LA);ctx=null}if(ctx)await ctx.close();log=[];ctx=await br.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:1,hasTouch:!!touch,isMobile:!!touch,locale:'fr-FR'});page=await ctx.newPage();
 page.on('console',m=>{if(['error','warning'].includes(m.type()))log.push(m.type()+': '+m.text().slice(0,1500))});page.on('pageerror',e=>log.push('PAGEERR '+(e.stack||e.message).slice(0,900)));
 await page.route('**/*',async rt=>{const u=rt.request().url();if(u.startsWith('http://127.0.0.1:'))return rt.continue();if(/three\.module\.min\.js/.test(u))return rt.fulfill({path:S+'/npm/three/package/build/three.module.min.js',contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}});return rt.abort()});
 // jamais de vrai serveur de jeu depuis le banc
 await page.addInitScript(()=>{window.WebSocket=class extends EventTarget{constructor(u){super();this.url=u;this.readyState=0}send(){}close(){this.readyState=3}}});
 // hasard rejouable
 await page.addInitScript(()=>{let s=12345;Math.random=()=>{s=Math.imul(s^s>>>15,1|s)+0x6D2B79F5|0;let t=s;t=Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};window.__seed=v=>{s=v}});
 const t0=Date.now();await page.goto(`http://127.0.0.1:${+port+1}/index.html#dev`);for(let i=0;;i++){if(await page.evaluate(()=>!!window.__ev))break;if(log.some(l=>l.startsWith('PAGEERR'))||i>300)throw new Error('chargement');await new Promise(r=>setTimeout(r,200))}
 await page.evaluate(fs.readFileSync(S+'/bench/lib.js','utf8'));return (Date.now()-t0)/1000}
http.createServer(async(q,r)=>{let b='';for await(const c of q)b+=c;let o;try{const c=JSON.parse(b||'{}');
 if(c.open)o={load:await open(),log};else if(c.lib){await page.evaluate(fs.readFileSync(S+'/bench/lib.js','utf8'));o='ok'}
 else if(c.js!==undefined)o={r:await page.evaluate(s=>window.__ev(s),c.js),log:log.splice(0)};
 else if(c.shot){const t0=Date.now();const d=await page.evaluate(async a=>await window.__shot(a),c.a||{});for(const[i,u]of (Array.isArray(d)?d:[d]).entries())fs.writeFileSync(Array.isArray(d)?c.shot.replace(/(\.\w+)$/,'_'+String(i).padStart(3,'0')+'$1'):c.shot,Buffer.from(u.split(',')[1],'base64'));o={ms:Date.now()-t0,log:log.splice(0)}}
 else if(c.page){await page.screenshot({path:c.page,timeout:50000,animations:'disabled'});o='ok'}}catch(e){o={err:String(e.stack||e).slice(0,3000),log}}r.end(JSON.stringify(o))}).listen(+port);
console.log('ready');

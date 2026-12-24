/* Le jeu reste jouable sans internet : on prend toujours la version en ligne d'abord, la copie gardée ensuite. */
const C='brumals-1',OK=u=>u.origin===location.origin||/^(cdn\.jsdelivr\.net|unpkg\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)$/.test(u.hostname);
self.addEventListener('install',e=>{self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(l=>Promise.all(l.filter(k=>k!==C&&k.startsWith('brumals-')).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(!OK(u))return;const own=u.origin===location.origin,k=own?u.origin+u.pathname:r.url;
  e.respondWith((async()=>{const c=await caches.open(C);if(!own){const h=await c.match(k);if(h)return h}try{const n=await fetch(r);if(n.ok||n.type==='opaque')e.waitUntil(c.put(k,n.clone()));return n}catch(x){const h=await c.match(k);if(h)return h;throw x}})())});

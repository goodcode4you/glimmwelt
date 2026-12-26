const C='glimmwelt-v217';
// Bilder bekommen bei jeder Änderung einen neuen Namen: einmal geladen, bleiben sie für immer da (kein Warten im Kampf)
const A='glimm-bilder-1';
const FILES=['./','./index.html','./manifest.webmanifest','./icon-v2-192.png','./icon-v2-512.png','./icon-v2-maskable-192.png','./icon-v2-maskable-512.png','./apple-touch-icon-v2.png','./favicon-v2-48.png','./config.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==A).map(k=>caches.delete(k)))));self.clients.claim()});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin&&u.hostname!=='cdn.jsdelivr.net')return;if(u.pathname.includes('/musik/'))return;
  if(u.origin===location.origin&&u.pathname.includes('/art/')){e.respondWith(caches.open(A).then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{if(n.ok&&n.status===200)c.put(e.request,n.clone());return n}))));return}
  e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});

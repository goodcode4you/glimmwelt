const C='glimmwelt-vv140v139';
const FILES=['./','./index.html','./manifest.webmanifest','./icon-v2-192.png','./icon-v2-512.png','./icon-v2-maskable-192.png','./icon-v2-maskable-512.png','./apple-touch-icon-v2.png','./favicon-v2-48.png','./config.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))));self.clients.claim()});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin&&u.hostname!=='cdn.jsdelivr.net')return;if(u.pathname.includes('/musik/'))return;
  e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});

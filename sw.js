const C='glimmwelt-v235';
// Bilder bekommen bei jeder Änderung einen neuen Namen: einmal geladen, bleiben sie für immer da (kein Warten im Kampf).
// „Ohne Internet spielen“ (Konto) füllt denselben Speicher mit allen Bildern und der Musik aus offline.json.
const A='glimm-bilder-1';
const FILES=['./','./index.html','./wiki.html','./manifest.webmanifest','./icon-v2-192.png','./icon-v2-512.png','./icon-v2-maskable-192.png','./icon-v2-maskable-512.png','./apple-touch-icon-v2.png','./favicon-v2-48.png','./config.js','./lib/supabase-2.121.0.js','./lib/schrift.css','./lib/nunito.woff2','./lib/fredoka.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==A).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
// Musik: Safari und Chrome fragen nach Teilstücken (Range), der Speicher kennt nur ganze Dateien
async function stueck(r,range){const m=/^bytes=(\d*)-(\d*)$/.exec(range||'');if(!m||!m[1]&&!m[2])return r;
  const b=await r.blob(),n=b.size,a=m[1]?+m[1]:Math.max(0,n-m[2]),z=m[1]&&m[2]?Math.min(+m[2],n-1):n-1;
  if(a>z)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+n}});
  return new Response(b.slice(a,z+1),{status:206,headers:{'Content-Type':r.headers.get('Content-Type')||'audio/mpeg','Accept-Ranges':'bytes','Content-Length':String(z-a+1),'Content-Range':`bytes ${a}-${z}/${n}`}})}
async function kunst(q,musik){const c=await caches.open(A),r=await c.match(q.url,{ignoreVary:true});if(r)return musik?stueck(r,q.headers.get('range')):r;
  const n=await fetch(q);if(!musik&&n.ok&&n.status===200)c.put(q.url,n.clone()).catch(()=>{});return n}
// Spiel selbst: zuerst aus dem Netz (neuste Version), ohne oder mit sehr langsamem Netz aus dem Speicher
async function spiel(e,q,u){const da=()=>caches.match(q,{ignoreSearch:true,ignoreVary:true});
  const netz=fetch(q).then(async r=>{if(!r.ok)return await da()||r;if(!u.search){const cp=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(q,cp)).catch(()=>{}))}return r});
  const spaet=new Promise(f=>setTimeout(f,5000)).then(da);
  try{return await Promise.race([netz,spaet.then(r=>r||netz)])}catch(x){const r=await da();if(r)return r;throw x}}
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);if(u.origin!==location.origin)return;
  if(u.pathname.endsWith('/offline.json')||u.searchParams.has('o'))return;
  e.respondWith(u.pathname.includes('/art/')?kunst(q,u.pathname.includes('/musik/')):spiel(e,q,u))});

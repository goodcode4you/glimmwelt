// C und PR schreibt build.py (Prüfsummen des Spiels). Nach jeder Änderung build.py laufen lassen, sonst merkt kein Gerät, dass es Neues gibt.
const C='glimmwelt-v239-fc3b7de0';
const PR={"index.html":"3db3199eee","offline.json":"c7deb5a47c","wiki.html":"1b94b552d0","manifest.webmanifest":"380c84e1ff","icon-v2-192.png":"62fcb9f61b","icon-v2-512.png":"5430f119c5","icon-v2-maskable-192.png":"68c4198c34","icon-v2-maskable-512.png":"d9951d4945","apple-touch-icon-v2.png":"1284ba3985","favicon-v2-48.png":"fd86b82811","config.js":"3851ff3420","lib/supabase-2.121.0.js":"57ae09c690","lib/schrift.css":"6916a523de","lib/nunito.woff2":"c5510c3dc3","lib/fredoka.woff2":"3a61ba2362"};
// Bilder bekommen bei jeder Änderung einen neuen Namen: einmal geladen, bleiben sie für immer da (kein Warten im Kampf).
// „Ohne Internet spielen“ (Konto) füllt denselben Speicher mit allen Bildern und der Musik aus offline.json.
const A='glimm-bilder-1',MERK='offline-merkliste';
const FILES=['index.html','offline.json','wiki.html','manifest.webmanifest','icon-v2-192.png','icon-v2-512.png','icon-v2-maskable-192.png','icon-v2-maskable-512.png','apple-touch-icon-v2.png','favicon-v2-48.png','config.js','lib/supabase-2.121.0.js','lib/schrift.css','lib/nunito.woff2','lib/fredoka.woff2'];
const url=p=>new URL(p,self.registration.scope).href;
const summe=async b=>[...new Uint8Array(await crypto.subtle.digest('SHA-1',b))].map(x=>x.toString(16).padStart(2,'0')).join('').slice(0,10);
// Neue Version ganz im Hintergrund holen. Klappt etwas nicht, bleibt die alte vollständig da und der Browser versucht es später wieder.
async function holen(){const c=await caches.open(C);
  await Promise.all(FILES.map(async f=>{const r=await fetch(url(f)+'?o='+(PR[f]||C),{cache:'reload'});if(!r.ok)throw Error(f);const b=await r.arrayBuffer();
    if(PR[f]&&await summe(b)!==PR[f])throw Error(f+' ist noch nicht die neue Fassung');
    const h={'Content-Type':r.headers.get('Content-Type')||''};await c.put(url(f),new Response(b,{headers:h}));if(f==='index.html')await c.put(url('./'),new Response(b,{headers:h}))}));
  // Wer alles für unterwegs geladen hat: auch die neuen Bilder, bevor gewechselt wird
  const a=await caches.open(A),m=await a.match(url(MERK));if(!m)return;
  const merk=await m.json(),L=await(await c.match(url('offline.json'))).json(),da=new Set((await a.keys()).map(q=>q.url)),R=L.filter(([p,,h])=>!da.has(url(p))||merk[p]&&merk[p]!==h);
  const n=self.navigator.connection;if(R.reduce((s,x)=>s+x[1],0)>1e7&&n&&n.type==='cellular')return;
  const eins=async()=>{while(R.length){const[p,,h]=R.shift(),r=await fetch(url(p)+'?o='+h);if(r.status!==200)throw Error(p);await a.put(url(p),new Response(await r.blob(),{headers:{'Content-Type':r.headers.get('Content-Type')||''}}));merk[p]=h}};
  try{await Promise.all([1,2,3,4,5,6].map(eins))}finally{await a.put(url(MERK),new Response(JSON.stringify(merk),{headers:{'Content-Type':'application/json'}}))}}
self.addEventListener('install',e=>e.waitUntil(holen()));
// Gewechselt wird erst, wenn das Spiel „los“ sagt (Startbild) oder alle Fenster zu waren, nie mitten im Kampf
self.addEventListener('message',e=>{if(e.data==='los')self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==A).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
// Musik: Safari und Chrome fragen nach Teilstücken (Range), der Speicher kennt nur ganze Dateien
async function stueck(r,range){const m=/^bytes=(\d*)-(\d*)$/.exec(range||'');if(!m||!m[1]&&!m[2])return r;
  const b=await r.blob(),n=b.size,a=m[1]?+m[1]:Math.max(0,n-m[2]),z=m[1]&&m[2]?Math.min(+m[2],n-1):n-1;
  if(a>z)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+n}});
  return new Response(b.slice(a,z+1),{status:206,headers:{'Content-Type':r.headers.get('Content-Type')||'audio/mpeg','Accept-Ranges':'bytes','Content-Length':String(z-a+1),'Content-Range':`bytes ${a}-${z}/${n}`}})}
async function kunst(q,musik){const c=await caches.open(A),r=await c.match(q.url,{ignoreVary:true});if(r)return musik?stueck(r,q.headers.get('range')):r;
  const n=await fetch(q);if(!musik&&n.ok&&n.status===200)c.put(q.url,n.clone()).catch(()=>{});return n}
// Spiel selbst: sofort vom Gerät. Neues holt der Browser über sw.js und wechselt dann als Ganzes.
async function spiel(q){const c=await caches.open(C);return await c.match(q.url,{ignoreSearch:true,ignoreVary:true})||fetch(q)}
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);if(u.origin!==location.origin||u.searchParams.has('o'))return;
  e.respondWith(u.pathname.includes('/art/')?kunst(q,u.pathname.includes('/musik/')):spiel(q))});
